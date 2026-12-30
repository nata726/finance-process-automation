"""Los gastos del módulo, en el servicio: reporte por tarjeta y mes, detalle exportado y cargos para el cruce.

La fuente es la exportación en CSV del módulo de gastos (`GASTOS_CSV`: una carpeta fuera del repositorio; se toma
el archivo más reciente). Cuando Tecnología dé la lectura por API, cambia solo `_leidos`.

- `reporte`: solo recuentos. Sin importes y sin nombres de personas: es lo que puede ver el agente.
- `exportar`: el detalle, con importes y personas, en CSV y Excel, en una carpeta del equipo. No pasa por el modelo.
- `cargos`: los gastos que esperan recibo, para emparejarlos con las facturas bajadas.
- `pendientes`: los recibos pendientes por titular, a la fecha de la exportación. Solo recuentos; cada titular va
  por su número de fila, sin nombre.
- `exportar_pendientes`: el Excel de trabajo, con el resumen por titular, los recibos ya bajados que se pueden
  subir y el detalle. Con nombres e importes: no pasa por el modelo.
"""

import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

from cruce_facturas import ALIAS
from gastos_csv import leer, mas_reciente
from openpyxl import Workbook
from reporte_gastos import en_rango, nombre_del_titular, pendientes_por_titular, reportar

from .origen import REAL, SIN_FUENTE

DETALLE = ("id", "fecha", "comercio", "tarjeta", "persona", "categoria", "po", "importe", "moneda", "estado", "falta",
           "cruce", "factura", "cuenta_proveedor", "enlace")
RESUMEN = ("#", "Titular", "Tarjetas", "Sin recibo", "Con recibo ya bajado", "Espera cargo")
LISTOS = ("Titular", "Fecha del cargo", "Comercio", "Tarjeta", "Importe", "Moneda", "Proveedor", "Cuenta del proveedor",
          "Factura", "Fecha de la factura", "Enlace")
PENDIENTES = ("Titular", "Fecha", "Comercio", "Tarjeta", "Importe", "Moneda", "PO", "Categoría", "Estado en el módulo",
              "Qué falta", "Recibo bajado", "Factura")
SIN_TITULAR = "El archivo no trae la columna del titular: los pendientes no se pueden repartir por persona."
AVISOS = {"repetidos": "Filas repetidas del mismo cargo: se contó una vez, con el estado más pendiente.",
          "iguales_sin_id": "Cargos iguales sin identificador: se contaron todos; revisar si alguno está duplicado.",
          "ids_en_conflicto": "Identificadores que el módulo usa en cargos distintos: se contaron todos.",
          "otros_estados": "Cargos con un estado que no se reconoce: no se contaron como pendientes; revisarlos."}
SIN_EXPORTACION = ("No hay una exportación del módulo de gastos. En el módulo, con las fechas que se quieren y sin "
                   "filtros, usar «Export CSV» y dejar el archivo en la carpeta de gastos del equipo.")


def _sin_leer(archivo, leido):
    """Por qué no hay nada que contar, o `None` si el archivo se leyó."""
    if archivo is None:
        return {"estado": "sin_exportacion", "mensaje": SIN_EXPORTACION}
    if not leido["gastos"] and leido["faltan"]:
        return {"estado": "archivo_no_reconocido", "archivo": archivo.name, "columnas": leido["columnas"],
                "faltan": leido["faltan"], "mensaje": "El archivo no trae las columnas de fecha y valor que se esperan."}
    return None


def _avisos(leido):
    return {k: leido[k] for k in ("repetidos", "iguales_sin_id", "ids_en_conflicto")}


class Gastos:
    def __init__(self, ruta, carpeta):
        self._ruta, self._carpeta, self._cruce = (Path(ruta) if ruta else None), Path(carpeta), None

    def conectar(self, cruce):
        self._cruce = cruce

    @property
    def configurado(self):
        return self._ruta is not None

    def archivo(self):
        """La exportación más reciente, o `None`."""
        return mas_reciente(self._ruta) if self._ruta else None

    def fuente(self):
        """Si hay una exportación que leer y de cuándo es. Sin importes ni nombres de personas."""
        archivo = self.archivo()
        if archivo is None:
            return {"estado": SIN_FUENTE, "mensaje": SIN_EXPORTACION}
        return {"estado": REAL, "archivo": archivo.name,
                "exportado": datetime.fromtimestamp(archivo.stat().st_mtime).isoformat(timespec="minutes")}

    def _leidos(self):
        archivo = self.archivo()
        return (archivo, leer(archivo)) if archivo else (None, None)

    def cargos(self):
        """Los gastos que esperan recibo, como los pide el cruce."""
        _, leido = self._leidos()
        return [g for g in (leido or {"gastos": []})["gastos"] if g["recibo"] == "falta"]

    def _del_cruce(self):
        """Cada cargo emparejable con su fila del cruce, por proveedor conocido."""
        filas, resumen = {}, {}
        for proveedor in ALIAS:
            propias = [f for f in self._cruce.filas(proveedor) if f["tipo"] == "cargo"]
            if propias:
                resumen[proveedor] = dict(sorted(Counter(f["estado"] for f in propias).items()))
            filas.update({f["cargo"]: f for f in propias})
        return filas, resumen

    def cruzado(self):
        """Cuántos cargos hay en cada estado del cruce, por proveedor."""
        return self._del_cruce()[1]

    def reporte(self, desde, hasta):
        archivo, leido = self._leidos()
        if fallo := _sin_leer(archivo, leido):
            return fallo
        _, cruce = self._del_cruce()
        return {"estado": "listo", "archivo": archivo.name,
                "exportado": datetime.fromtimestamp(archivo.stat().st_mtime).isoformat(timespec="minutes"),
                "ilegibles": leido["ilegibles"], "columnas_sin_reconocer": leido["sin_reconocer"],
                "columnas_que_faltan": leido["faltan"], **_avisos(leido), **reportar(leido["gastos"], desde, hasta), "cruce": cruce}

    def exportar(self, desde, hasta, ahora=None):
        archivo, leido = self._leidos()
        if archivo is None:
            return {"estado": "sin_exportacion", "mensaje": SIN_EXPORTACION}
        del_cruce, _ = self._del_cruce()
        tabla = []
        for gasto in en_rango(leido["gastos"], desde, hasta):
            cruce = del_cruce.get(gasto["id"], {})
            falta = [nombre for nombre, si in (("cargo", gasto["recibo"] == "espera_cargo"), ("recibo", gasto["recibo"] == "falta"),
                                               ("categoría", not gasto["categoria"]), ("PO", not gasto["po"])) if si]
            fila = {**gasto, "importe": gasto["importe"].lstrip("-"), "falta": ", ".join(falta),
                    "cruce": cruce.get("estado", ""), "factura": cruce.get("numero") or "",
                    "cuenta_proveedor": cruce.get("cuenta") or cruce.get("cuenta_sugerida") or "",
                    "enlace": cruce.get("enlace") or ""}
            tabla.append([fila[c] for c in DETALLE])
        self._carpeta.mkdir(parents=True, exist_ok=True)
        base = self._carpeta / f"gastos-{desde.isoformat()}-a-{hasta.isoformat()}-{(ahora or datetime.now()).strftime('%Y-%m-%d-%H%M')}"
        with open(base.with_suffix(".csv"), "w", encoding="utf-8-sig", newline="") as salida:
            csv.writer(salida).writerows([DETALLE, *tabla])
        libro = Workbook()
        hoja = libro.active
        hoja.title = "Gastos"
        for fila in [list(DETALLE), *tabla]:
            hoja.append(fila)
        libro.save(base.with_suffix(".xlsx"))
        return {"estado": "listo", "filas": len(tabla), "csv": str(base.with_suffix(".csv")),
                "excel": str(base.with_suffix(".xlsx"))}

    # --- Los recibos pendientes por titular, a hoy ----------------------------------------------------------------

    def _pendientes(self):
        """La exportación leída, los cargos cuyo recibo ya se bajó y el recuento por titular."""
        archivo, leido = self._leidos()
        if _sin_leer(archivo, leido):
            return archivo, leido, {}, None
        listos = {}
        for proveedor in ALIAS:
            listos.update({f["cargo"]: {**f, "proveedor": proveedor} for f in self._cruce.filas(proveedor)
                           if f["tipo"] == "cargo" and f["estado"] == "emparejado"})
        return archivo, leido, listos, pendientes_por_titular(leido["gastos"], con_recibo=set(listos))

    def pendientes(self):
        archivo, leido, _, cuenta = self._pendientes()
        if fallo := _sin_leer(archivo, leido):
            return fallo
        con_nombre = [t for t in cuenta["titulares"] if t["titular"]]
        salida = {"estado": "listo", "archivo": archivo.name,
                  "exportado": datetime.fromtimestamp(archivo.stat().st_mtime).isoformat(timespec="minutes"),
                  "ilegibles": leido["ilegibles"], "columnas_que_faltan": leido["faltan"], "total": cuenta["total"],
                  "titulares": [{"titular": f"Titular {i}", "tarjetas": len(t["tarjetas"]),
                                 **{k: t[k] for k in ("sin_recibo", "con_recibo_bajado", "espera_cargo", "por_mes")}}
                                for i, t in enumerate(con_nombre, 1)],
                  "por_mes": cuenta["por_mes"], "sin_titular": cuenta["sin_titular"],
                  "otros_estados": cuenta["otros_estados"], **_avisos(leido)}
        if "persona" in leido["faltan"]:
            salida["aviso"] = SIN_TITULAR
        return salida

    def exportar_pendientes(self, ahora=None, corrida=None):
        archivo, leido, listos, cuenta = self._pendientes()
        if fallo := _sin_leer(archivo, leido):
            return fallo
        del_cruce, _ = self._del_cruce()
        meses, total = list(cuenta["por_mes"]), cuenta["total"]
        con_nombre = [t for t in cuenta["titulares"] if t["titular"]]
        sin_nombre = [t for t in cuenta["titulares"] if not t["titular"]]

        def del_titular(numero, titular, nombre):
            return [numero, nombre, ", ".join(titular["tarjetas"]), titular["sin_recibo"], titular["con_recibo_bajado"],
                    titular["espera_cargo"], *[titular["por_mes"].get(m, 0) for m in meses]]
        resumen = [[*RESUMEN, *meses], *[del_titular(i, t, t["titular"]) for i, t in enumerate(con_nombre, 1)],
                   *[del_titular(None, t, "Sin titular") for t in sin_nombre],
                   [None, "Total", None, total["sin_recibo"], total["con_recibo_bajado"], total["espera_cargo"],
                    *[cuenta["por_mes"][m] for m in meses]]]

        orden = {t["titular"].casefold(): (i, t["titular"] or "Sin titular") for i, t in enumerate(con_nombre + sin_nombre)}
        propios = sorted((g for g in leido["gastos"] if g["recibo"] in ("falta", "espera_cargo")),
                         key=lambda g: (orden[nombre_del_titular(g["persona"]).casefold()][0], g["fecha"]))
        tabla_listos, detalle = [list(LISTOS)], [list(PENDIENTES)]
        for gasto in propios:
            nombre = orden[nombre_del_titular(gasto["persona"]).casefold()][1]
            comun = [nombre, gasto["fecha"], gasto["comercio"], gasto["tarjeta"], gasto["importe"].lstrip("-"), gasto["moneda"]]
            cruce = del_cruce.get(gasto["id"], {}) if gasto["recibo"] == "falta" else {}
            detalle.append([*comun, gasto["po"], gasto["categoria"], gasto["estado"],
                            "recibo" if gasto["recibo"] == "falta" else "cargo", cruce.get("estado", ""),
                            str(cruce.get("numero") or "")])
            if gasto["id"] in listos and gasto["recibo"] == "falta":
                factura = listos[gasto["id"]]
                tabla_listos.append([*comun, factura["proveedor"], factura.get("cuenta"), str(factura.get("numero") or ""),
                                     str(factura.get("fecha_factura") or "")[:10], factura.get("enlace")])

        libro = Workbook()
        hojas = [("Por titular", resumen), ("Listos para subir", tabla_listos), ("Detalle", detalle)]
        avisos = {**_avisos(leido), "otros_estados": cuenta["otros_estados"]}
        if any(avisos.values()):
            hojas.append(("Avisos", [["Qué revisar", "Cuántos"], *[[AVISOS[k], n] for k, n in avisos.items() if n]]))
        for i, (titulo, tabla) in enumerate(hojas):
            hoja = libro.active if i == 0 else libro.create_sheet()
            hoja.title = titulo
            for fila in tabla:
                hoja.append(fila)
        self._carpeta.mkdir(parents=True, exist_ok=True)
        sello = "-".join(p for p in ((ahora or datetime.now()).strftime("%Y-%m-%d-%H%M"), corrida) if p)
        ruta = self._carpeta / f"recibos-pendientes-por-titular-{sello}.xlsx"
        libro.save(ruta)
        return {"estado": "listo", "excel": str(ruta), "titulares": total["titulares"], "sin_recibo": total["sin_recibo"],
                "listos_para_subir": len(tabla_listos) - 1}

