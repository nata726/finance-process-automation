"""El cruce de cargos con facturas, en el servicio: de qué cuenta del proveedor es cada cargo sin recibo.

- `ver`: calcula el cruce y lo devuelve sin importes. No anota nada.
- `confirmar`: una persona da por buenos los emparejados. Recién ahí la factura queda con su cargo y el registro
  aprende en qué tarjeta y qué día cobra cada cuenta.
- `exportar`: el archivo de trabajo del Project Manager, en CSV y Excel, con importes. No pasa por el modelo.

Los cargos llegan por `leer_cargos`: hoy, la exportación del módulo de gastos. Sin exportación responde
`sin_fuente`. El ERP inventado solo se usa en el modo de práctica, y la respuesta lo dice (`origen.py`).
"""

import csv
import sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path

from cruce_facturas import ALIAS, MARGEN, cruzar
from openpyxl import Workbook

from .origen import REAL, SIN_FUENTE, marca

FALTA_FUENTE = ("No hay cargos con qué cruzar: falta la exportación del módulo de gastos. En el módulo, usar «Export "
                "CSV» y dejar el archivo en la carpeta de gastos del equipo.")
VISIBLES = ("tipo", "estado", "motivo", "cargo", "fecha_cargo", "comercio", "tarjeta", "cuenta", "numero",
            "fecha_factura", "enlace", "candidatas", "cuenta_sugerida")
COLUMNAS = ("fecha_cargo", "comercio", "tarjeta", "importe", "moneda", "estado", "cuenta", "numero", "fecha_factura",
            "enlace", "cuenta_sugerida", "candidatas", "motivo")


def leer_cargos_ficticios(ruta):
    """Los cargos que esperan recibo, del ERP inventado, con el cliente MCP de solo lectura del laboratorio."""
    conectores = str(Path(__file__).resolve().parents[1] / "conectores")
    if conectores not in sys.path:
        sys.path.insert(0, conectores)
    import mcp_lectura
    gastos = mcp_lectura.leer(sys.executable, [str(Path(conectores) / "erp_ficticio.py"), str(ruta)], "listar_gastos",
                              {"listar_gastos"})
    return [g for g in gastos if g.get("recibo", "falta") == "falta"]


def _ultimos4(tarjeta):
    return str(tarjeta or "")[-4:]


class Cruce:
    def __init__(self, registro, leer_cargos, carpeta, margen_dias=MARGEN, origen=lambda: REAL):
        self.origen = origen
        self._registro, self._leer_cargos, self._carpeta, self._margen = registro, leer_cargos, Path(carpeta), margen_dias

    @staticmethod
    def conoce(proveedor):
        return proveedor in ALIAS

    def _calcular(self, proveedor):
        registro = self._registro()
        cargos = [{**c, "tarjeta": _ultimos4(c.get("tarjeta"))} for c in self._leer_cargos()]
        return registro, cruzar(proveedor, cargos, registro.para_cruce(proveedor), self._margen,
                                registro.conocidas(proveedor))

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
        except Exception as error:  # noqa: BLE001 - si el módulo de gastos no responde, se dice; no se inventa
            return {"proveedor": proveedor, "estado": "sin_erp", "resumen": {}, "filas": [],
                    "mensaje": f"No se pudieron leer los cargos del módulo de gastos ({type(error).__name__})."}
        visibles = [{k: (f"••{f[k]}" if k == "tarjeta" and f.get(k) else f.get(k)) for k in VISIBLES} for f in filas]
        # Las huellas «fila-…» dependían del orden del archivo: ya no coinciden con ningún cargo. Se avisan, no se borran.
        antiguos = sum(1 for f in registro.para_cruce(proveedor) if str(f.get("cargo") or "").startswith("fila-"))
        return {"proveedor": proveedor, "estado": "listo", "margen_dias": self._margen, "vinculos_antiguos": antiguos,
                "resumen": dict(sorted(Counter(f["estado"] for f in filas).items())), "filas": visibles}

    def confirmar(self, proveedor):
        registro, filas = self._calcular(proveedor)
        confirmados = 0
        for f in filas:
            if f["tipo"] == "cargo" and f["estado"] == "emparejado" and f.get("clave"):
                dia = date.fromisoformat(f["fecha_cargo"]).day
                confirmados += registro.anotar_cruce(proveedor, f["clave"], f["cargo"], f["tarjeta"], dia)
        return {"proveedor": proveedor, "confirmados": confirmados}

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
