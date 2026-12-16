"""Lee las tablas de entrada de T9 y T6 con un contrato estricto: lo que no se reconoce, se detiene."""

import csv
import re
from datetime import date
from decimal import Decimal

ID = re.compile(r"[A-Za-z0-9-]{1,30}")
IMPORTE = re.compile(r"\d{1,12}\.\d{2}")


class TablaNoReconocida(ValueError):
    pass


def leer_tabla(ruta, columnas):
    """`columnas`: nombre → None (texto), conjunto de valores admitidos, "fecha", "importe" o "id"."""
    if not ruta.exists():
        return []
    filas = []
    with open(ruta, encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo, strict=True)
        if lector.fieldnames != list(columnas):
            raise TablaNoReconocida(f"{ruta.name}: las columnas no son las esperadas")
        for numero, cruda in enumerate(lector, start=2):
            if None in cruda or None in cruda.values():
                raise TablaNoReconocida(f"{ruta.name}, línea {numero}: número de columnas distinto")
            try:
                filas.append({c: _valor(cruda[c].strip(), tipo) for c, tipo in columnas.items()})
            except ValueError as error:
                raise TablaNoReconocida(f"{ruta.name}, línea {numero}: valor no reconocido") from error
    return filas


def _valor(texto, tipo):
    if tipo is None:
        return texto
    if tipo == "fecha":
        return date.fromisoformat(texto)
    if tipo == "importe":
        if texto and not IMPORTE.fullmatch(texto):
            raise ValueError
        return Decimal(texto) if texto else None
    if tipo == "id":
        if not ID.fullmatch(texto):
            raise ValueError
        return texto
    if texto not in tipo:
        raise ValueError
    return texto


DECISIONES = {"proceso": {"t4", "t9", "t6"}, "id": "id", "decision": {"confirmar", "cerrar"}, "referencia": None,
              "motivo": None, "quien": None}


def decisiones_de(decisiones, proceso):
    """La última decisión de cada caso."""
    return {d["id"]: d for d in decisiones if d["proceso"] == proceso}
