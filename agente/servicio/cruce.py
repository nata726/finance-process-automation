"""El cruce de cargos con facturas, en el servicio: de qué cuenta del proveedor es cada cargo sin recibo.

- `ver`: calcula el cruce y lo devuelve sin importes, con la `huella` de las parejas que propone.
- `confirmar`: una persona da por buenas las parejas que vio, y solo esas: hace falta su `huella`. Recién ahí la factura
  queda con su cargo y el registro aprende en qué tarjeta y qué día cobra cada cuenta.
- `rechazar`: una persona descarta una pareja con su motivo. No se vuelve a proponer mientras no cambie.
- Lo decidido vale en los cortes siguientes. Si el cargo o la factura cambian, vuelve a revisión (`decisiones.py`).
- `exportar`: el archivo de trabajo del Project Manager, en CSV y Excel, con importes. No pasa por el modelo.

Los cargos llegan por `leer_cargos`: hoy, la exportación del módulo de gastos. Sin exportación responde
`sin_fuente`. El ERP inventado solo se usa en el modo de práctica, y la respuesta lo dice (`origen.py`).
"""

import csv
import sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path

from control_saldos import numero
from cruce_facturas import ALIAS, MARGEN, cruzar
from openpyxl import Workbook

from .decisiones import CONFIRMADA, RECHAZADA, huella
from .gastos import FaltaDeclarar
from .origen import REAL, SIN_FUENTE, marca

FALTA_FUENTE = ("No hay cargos con qué cruzar: falta la exportación del módulo de gastos. En el módulo, usar «Export "
                "CSV» y dejar el archivo en la carpeta de gastos del equipo.")
VISIBLES = ("tipo", "estado", "motivo", "cargo", "fecha_cargo", "comercio", "tarjeta", "cuenta", "numero",
            "fecha_factura", "enlace", "candidatas", "cuenta_sugerida", "confirmado", "quien", "decidido")
ANTIGUOS = ("fila-", "huella-")  # identificadores que ya no se calculan igual
CAMBIO = "El cargo o la factura cambiaron después de confirmarse: hay que revisarlo otra vez."
COLUMNAS = ("fecha_cargo", "comercio", "tarjeta", "importe", "moneda", "estado", "cuenta", "numero", "fecha_factura",
            "enlace", "cuenta_sugerida", "candidatas", "motivo")


def leer_cargos_ficticios(ruta):
    """Los cargos que esperan recibo, del ERP inventado, con el cliente MCP de solo lectura del laboratorio."""
    conectores = str(Path(__file__).resolve().parents[1] / "integraciones" / "conectores")
    if conectores not in sys.path:
        sys.path.insert(0, conectores)
    import mcp_lectura
    gastos = mcp_lectura.leer(sys.executable, [str(Path(conectores) / "erp_ficticio.py"), str(ruta)], "listar_gastos",
                              {"listar_gastos"})
    return [g for g in gastos if g.get("recibo", "falta") == "falta"]


def _ultimos4(tarjeta):
    return str(tarjeta or "")[-4:]


def _pareja(cargo, factura):
    """La huella de lo que hace válida una pareja: si algo de esto cambia, la decisión ya no es sobre lo mismo."""
    return huella(*(str(x or "") for x in (
        cargo.get("id"), str(cargo.get("fecha") or "")[:10], numero(cargo.get("importe")), cargo.get("moneda"), cargo.get("tarjeta"),
        factura.get("clave"), str(factura.get("fecha") or "")[:10], numero(factura.get("total")), factura.get("moneda"))))


def _propuestas(filas):
    """Las parejas que esperan a una persona, por cargo."""
    return {f["cargo"]: f for f in filas if f["tipo"] == "cargo" and f["estado"] == "emparejado" and not f["confirmado"]}


class Cruce:
    def __init__(self, registro, leer_cargos, carpeta, decisiones, margen_dias=MARGEN, origen=lambda: REAL):
        self.origen, self._decisiones = origen, decisiones
        self._registro, self._leer_cargos, self._carpeta, self._margen = registro, leer_cargos, Path(carpeta), margen_dias

    @staticmethod
    def conoce(proveedor):
        return proveedor in ALIAS

    def _calcular(self, proveedor):
        registro = self._registro()
        cargos = {c.get("id"): {**c, "tarjeta": _ultimos4(c.get("tarjeta"))} for c in self._leer_cargos()}
        facturas = {f["clave"]: f for f in registro.para_cruce(proveedor)}
        decididas, rechazadas, vencidas = self._decisiones.ultimas(proveedor), {}, set()
        for (cargo, clave), d in decididas.items():
            if cargo not in cargos or clave not in facturas:
                continue  # el cargo ya no espera recibo: no hay nada que volver a mirar
            vale = d["huella"] == _pareja(cargos[cargo], facturas[clave])
            if d["decision"] == RECHAZADA and vale:
                rechazadas[cargo, clave] = d["motivo"]
            elif d["decision"] == CONFIRMADA and not vale and facturas[clave]["cargo"] == cargo:
                facturas[clave] = {**facturas[clave], "cargo": None}
                vencidas.add(cargo)
        filas = cruzar(proveedor, list(cargos.values()), list(facturas.values()), self._margen, registro.conocidas(proveedor),
                       rechazadas)
        for f in filas:
            if f["tipo"] != "cargo":
                continue
            if f["clave"]:
                f["pareja"] = _pareja(cargos[f["cargo"]], facturas[f["clave"]])
            if f["confirmado"] and (d := decididas.get((f["cargo"], f["clave"]))):
                f.update(quien=d["quien"], decidido=d["hora"])
            elif f["cargo"] in vencidas:
                f.update(motivo=CAMBIO, estado="por_revisar" if f["estado"] == "sin_factura" else f["estado"])
            elif motivos := [m for (cargo, _), m in rechazadas.items() if cargo == f["cargo"]]:
                f["motivo"] += f" Ya se descartó una pareja: {'; '.join(motivos)}"
        return registro, filas

    def filas(self, proveedor):
        """Las filas completas del cruce, con importes: para el detalle exportado, nunca para el modelo."""
        return self._calcular(proveedor)[1]

    def ver(self, proveedor):
        origen = self.origen()
        if origen == SIN_FUENTE:
            return {"proveedor": proveedor, "estado": "sin_fuente", "resumen": {}, "filas": [], "mensaje": FALTA_FUENTE,
                    **marca(origen)}
        return {**self._ver(proveedor), **marca(origen)}

    def _ver(self, proveedor):
        try:
            registro, filas = self._calcular(proveedor)
        except FaltaDeclarar as error:
            return {"proveedor": proveedor, "estado": "falta_declarar", "resumen": {}, "filas": [], "mensaje": str(error)}
        except Exception as error:  # noqa: BLE001 - si el módulo de gastos no responde, se dice; no se inventa
            return {"proveedor": proveedor, "estado": "sin_erp", "resumen": {}, "filas": [],
                    "mensaje": f"No se pudieron leer los cargos del módulo de gastos ({type(error).__name__})."}
        visibles = [{k: (f"••{f[k]}" if k == "tarjeta" and f.get(k) else f.get(k)) for k in VISIBLES} for f in filas]
        # Las «fila-…» dependían del orden del archivo y las «huella-…» no llevaban moneda. Se avisan, no se borran.
        antiguos = sum(1 for f in registro.para_cruce(proveedor) if str(f.get("cargo") or "").startswith(ANTIGUOS))
        return {"proveedor": proveedor, "estado": "listo", "margen_dias": self._margen, "vinculos_antiguos": antiguos,
                "huella": self._decisiones.mostrar(proveedor, {c: f["pareja"] for c, f in _propuestas(filas).items()}),
                "resumen": dict(sorted(Counter(f["estado"] for f in filas).items())), "filas": visibles}

    def _vistas(self, proveedor, una):
        """Lo que la persona vio y lo que hay ahora, o el motivo por el que no se puede decidir."""
        if not una:
            return None, (422, {"error": "falta la huella del cruce que la persona vio"})
        vistas = self._decisiones.vista(proveedor, str(una))
        if vistas is None:
            return None, (409, {"error": "esa huella no es de un cruce que se haya mostrado: hay que verlo antes de decidir"})
        try:
            return (vistas, *self._calcular(proveedor)), None
        except FaltaDeclarar as error:
            return None, (409, {"error": str(error)})

    def confirmar(self, proveedor, una, quien=""):
        visto, no = self._vistas(proveedor, una)
        if no:
            return no
        vistas, registro, filas = visto
        propuestas, hechas = _propuestas(filas), {f["cargo"]: f.get("pareja") for f in filas if f["tipo"] == "cargo" and f["confirmado"]}
        confirmados = 0
        for cargo, pareja in vistas.items():
            f = propuestas.get(cargo)
            if f is None or f["pareja"] != pareja:
                continue
            registro.soltar_cruce(proveedor, f["clave"], cargo)  # por si traía un vínculo que dejó de valer
            if registro.anotar_cruce(proveedor, f["clave"], cargo, f["tarjeta"], date.fromisoformat(f["fecha_cargo"]).day):
                self._decisiones.anotar(proveedor, cargo, f["clave"], CONFIRMADA, pareja, quien)
                confirmados += 1
        ya = sum(1 for cargo, pareja in vistas.items() if hechas.get(cargo) == pareja)
        return 200, {"proveedor": proveedor, "confirmados": confirmados, "ya_confirmados": ya,
                     "cambiaron": len(vistas) - confirmados - ya, "nuevos": len(set(propuestas) - set(vistas))}

    def rechazar(self, proveedor, una, cargo, motivo, quien=""):
        if not str(motivo or "").strip():
            return 422, {"error": "para rechazar hace falta el motivo"}
        visto, no = self._vistas(proveedor, una)
        if no:
            return no
        vistas, _, filas = visto
        f = _propuestas(filas).get(cargo)
        if f is None or vistas.get(cargo) != f["pareja"]:
            return 409, {"error": "esa pareja no está en lo que se vio, o cambió: hay que ver el cruce otra vez"}
        self._decisiones.anotar(proveedor, cargo, f["clave"], RECHAZADA, f["pareja"], quien, motivo)
        return 200, {"proveedor": proveedor, "rechazados": 1}

    def exportar(self, proveedor, ahora=None):
        _, filas = self._calcular(proveedor)
        self._carpeta.mkdir(parents=True, exist_ok=True)
        base = self._carpeta / f"cruce-{proveedor}-{(ahora or datetime.now()).strftime('%Y-%m-%d-%H%M')}"

        def celda(fila, columna):
            valor = fila.get(columna)
            if columna == "importe" and valor is not None:
                return str(valor).lstrip("-")
            if columna == "candidatas":
                return "; ".join(f"{c['cuenta']} · {c['numero']}" for c in valor or [])
            return "" if valor is None else str(valor)
        tabla = [[celda(f, c) for c in COLUMNAS] for f in filas]
        with open(base.with_suffix(".csv"), "w", encoding="utf-8-sig", newline="") as archivo:
            csv.writer(archivo).writerows([COLUMNAS, *tabla])
        libro = Workbook()
        hoja = libro.active
        hoja.title = "Cruce"
        for fila in [list(COLUMNAS), *tabla]:
            hoja.append(fila)
        libro.save(base.with_suffix(".xlsx"))
        return {"proveedor": proveedor, "filas": len(tabla), "csv": str(base.with_suffix(".csv")),
                "excel": str(base.with_suffix(".xlsx"))}
