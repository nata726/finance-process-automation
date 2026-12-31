"""Convierte las páginas de la lista de gastos del ERP en un corte, igual a una exportación. Sin modelo y sin conexión.

Quien lea el ERP entrega cada página ya con nuestros nombres de campo: `{"gastos": [...], "total": N}`. Aquí solo se
comprueba que la lectura esté completa y se escribe el CSV que ya entiende `gastos_csv`. Lo demás no cambia.

- Un gasto que sale en dos páginas cuenta una vez.
- Si el total anunciado no es el que llegó, o la lista cambió mientras se leía, no se escribe nada: sigue el corte anterior.
- Esta lectura trae el importe siempre en positivo y no dice si es cargo o abono (P-74). Queda declarado y el reporte lo avisa.
"""

import csv
import json
import os
from datetime import datetime
from pathlib import Path

from gastos_csv import DECLARACION

COLUMNAS = {"id": "ID", "fecha": "Date", "comercio": "Expense", "tarjeta": "Account", "persona": "Person", "categoria": "Category",
            "po": "PO", "importe": "Amount", "moneda": "Currency", "estado": "Status", "origen": "Source"}
NECESARIOS = ("id", "fecha", "comercio", "tarjeta", "importe", "moneda", "estado")  # la persona y el PO pueden faltar


def _incompleta(mensaje):
    return {"estado": "incompleta", "mensaje": f"{mensaje} No se publicó: sigue el corte anterior."}


def _reemplazar(ruta, escribir):
    """Escribe aparte y cambia el nombre al final: quien lee la carpeta nunca ve un archivo a medias."""
    paso = ruta.with_name(f".{ruta.name}.parcial")
    try:
        with open(paso, "w", encoding="utf-8", newline="") as archivo:
            escribir(archivo)
        os.replace(paso, ruta)
    finally:
        paso.unlink(missing_ok=True)


def publicar(paginas, carpeta, compania, ahora=None):
    """Deja el corte en `carpeta` si la lectura está completa. La respuesta no lleva importes ni nombres."""
    if not paginas:
        return _incompleta("No llegó ninguna página.")
    if len({p["total"] for p in paginas}) > 1:
        return _incompleta("La lista cambió mientras se leía: el total no es el mismo en todas las páginas.")
    gastos, repetidos = {}, 0
    for gasto in (g for p in paginas for g in p["gastos"]):
        if faltan := [c for c in NECESARIOS if gasto.get(c) in (None, "")]:
            return _incompleta(f"Hay un gasto sin {', '.join(faltan)}.")
        if gastos.setdefault(gasto["id"], gasto) != gasto:
            return _incompleta("La lista cambió mientras se leía: un gasto llegó de dos formas distintas.")
        repetidos += gastos[gasto["id"]] is not gasto
    if len(gastos) != paginas[0]["total"]:
        return _incompleta(f"El ERP anunció {paginas[0]['total']} gastos y llegaron {len(gastos)}.")

    carpeta = Path(carpeta)
    declarado = {"compania": compania, "signo_del_cargo": "positivo", "distingue_abonos": False}
    dice = carpeta / DECLARACION
    if dice.is_file() and json.loads(dice.read_text(encoding="utf-8")) != declarado:
        return {"estado": "otra_fuente", "mensaje": "Esa carpeta ya tiene cortes de otra compañía o de otra fuente. Usa una carpeta aparte."}
    carpeta.mkdir(parents=True, exist_ok=True)
    _reemplazar(dice, lambda a: json.dump(declarado, a, ensure_ascii=False))
    ruta = carpeta / f"erp-{(ahora or datetime.now()).strftime('%Y-%m-%d-%H%M%S')}.csv"
    _reemplazar(ruta, lambda a: csv.writer(a).writerows(
        [COLUMNAS.values(), *([str(g.get(c) or "") for c in COLUMNAS] for g in gastos.values())]))
    return {"estado": "listo", "archivo": ruta.name, "gastos": len(gastos), "repetidos": repetidos}
