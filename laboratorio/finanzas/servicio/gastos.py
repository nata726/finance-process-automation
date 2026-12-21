"""Los gastos del módulo, en el servicio: reporte por tarjeta y mes, detalle exportado y cargos para el cruce.

La fuente es la exportación en CSV del módulo de gastos (`GASTOS_CSV`: una carpeta fuera del repositorio; se toma
el archivo más reciente). Cuando Tecnología dé la lectura por API, cambia solo `_leidos`.

- `reporte`: solo recuentos. Sin importes y sin nombres de personas: es lo que puede ver el agente.
- `exportar`: el detalle, con importes y personas, en CSV y Excel, en una carpeta del equipo. No pasa por el modelo.
- `cargos`: los gastos que esperan recibo, para emparejarlos con las facturas bajadas.
"""

import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

from cruce_facturas import ALIAS
from gastos_csv import leer, mas_reciente
from openpyxl import Workbook
from reporte_gastos import en_rango, reportar

DETALLE = ("id", "fecha", "comercio", "tarjeta", "persona", "categoria", "po", "importe", "moneda", "estado", "falta",
           "cruce", "factura", "cuenta_proveedor", "enlace")
SIN_EXPORTACION = ("No hay una exportación del módulo de gastos. En el módulo, con las fechas que se quieren y sin "
                   "filtros, usar «Export CSV» y dejar el archivo en la carpeta de gastos del equipo.")


class Gastos:
    def __init__(self, ruta, carpeta):
        self._ruta, self._carpeta, self._cruce = (Path(ruta) if ruta else None), Path(carpeta), None

    def conectar(self, cruce):
        self._cruce = cruce

    @property
    def configurado(self):
        return self._ruta is not None

    def _leidos(self):
        archivo = mas_reciente(self._ruta) if self._ruta else None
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

    def reporte(self, desde, hasta):
        archivo, leido = self._leidos()
        if archivo is None:
            return {"estado": "sin_exportacion", "mensaje": SIN_EXPORTACION}
        if not leido["gastos"] and leido["faltan"]:
            return {"estado": "archivo_no_reconocido", "archivo": archivo.name, "columnas": leido["columnas"],
                    "faltan": leido["faltan"], "mensaje": "El archivo no trae las columnas de fecha y valor que se esperan."}
        _, cruce = self._del_cruce()
        return {"estado": "listo", "archivo": archivo.name,
                "exportado": datetime.fromtimestamp(archivo.stat().st_mtime).isoformat(timespec="minutes"),
                "ilegibles": leido["ilegibles"], "columnas_sin_reconocer": leido["sin_reconocer"],
                "columnas_que_faltan": leido["faltan"], **reportar(leido["gastos"], desde, hasta), "cruce": cruce}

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
