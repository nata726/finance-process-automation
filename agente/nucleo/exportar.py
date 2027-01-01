"""Entrega las millas en CSV y Excel, en una carpeta del equipo y, si está configurado, en Drive por n8n.

Todo sale de la memoria de millas y del resultado del servicio, tal cual: el modelo no copia ni toca cifras.
"""

import csv
import os
import re
import sqlite3
import subprocess
import sys
import zipfile
from datetime import datetime
from pathlib import Path

import httpx
from openpyxl import Workbook

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "integraciones" / "puntos"))
from normalizar_millas import COLUMNAS as NORMALIZADAS  # noqa: E402
from normalizar_millas import normalizar_todo

CARPETA = Path(os.environ.get("EXPORTES_MILLAS", Path.home() / "Documents/Finanzas/Millas"))
COLUMNAS = {
    "movimientos": NORMALIZADAS,
    "vuelos": ["vuelo", "resultado", "motivo"],
    "resumen": ["trabajo", "estado", "mensaje", "vuelos", "registrados", "leidas", "nuevas", "meses_completos"],
}
TEXTO = {"tiquete", "trabajo", "vuelo", "meses_completos", "fecha", "mes", "fecha_referida", "referencia", "aerolinea"}


def leer_memoria(ruta, programa="lifemiles"):
    """Movimientos de un programa y meses leídos completos, en solo lectura."""
    with sqlite3.connect(f"file:{ruta}?mode=ro", uri=True) as c:
        filas = c.execute("SELECT fecha, concepto, ruta, tiquete, millas FROM movimientos WHERE programa = ? "
                          "ORDER BY fecha, clave", (programa,)).fetchall()
        meses = [m for (m,) in c.execute("SELECT mes FROM meses WHERE programa = ? ORDER BY mes", (programa,))]
    return [dict(zip(("fecha", "concepto", "ruta", "tiquete", "millas"), f)) for f in filas], meses


def ultimo_trabajo(ruta, programa=None):
    """El último trabajo de millas completado, de la tabla del servicio (de un programa, si se indica)."""
    with sqlite3.connect(f"file:{ruta}?mode=ro", uri=True) as c:
        fila = c.execute("SELECT trabajo FROM trabajos WHERE estado = 'completado' AND (? IS NULL OR programa = ?) "
                         "ORDER BY creado DESC LIMIT 1", (programa, programa)).fetchone()
    return fila[0] if fila else None


def _tablas(sobre, movimientos, meses):
    resumen = sobre.get("resumen") or {}
    return {
        "movimientos": normalizar_todo(movimientos),
        "vuelos": [{k: v.get(k, "") for k in COLUMNAS["vuelos"]} for v in sobre.get("resultados") or []],
        "resumen": [{"trabajo": sobre.get("trabajo", ""), "estado": sobre.get("estado", ""), "mensaje": sobre.get("mensaje", ""),
                     "vuelos": resumen.get("vuelos", ""), "registrados": resumen.get("registrados", ""),
                     "leidas": resumen.get("leidas", ""), "nuevas": resumen.get("nuevas", ""),
                     "meses_completos": ";".join(meses)}],
    }


def _csv(ruta, nombre, filas):
    with open(ruta, "w", encoding="utf-8-sig", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=COLUMNAS[nombre])
        escritor.writeheader()
        escritor.writerows(filas)


def _hoja(libro, nombre, filas):
    hoja = libro.create_sheet(nombre.capitalize())
    hoja.append(COLUMNAS[nombre])
    for fila in filas:
        hoja.append([str(fila[c]) if c in TEXTO and fila[c] != "" else fila[c] for c in COLUMNAS[nombre]])
    for columna, titulo in zip(hoja.columns, COLUMNAS[nombre]):
        if titulo in TEXTO:
            for celda in columna:
                celda.number_format = "@"
        hoja.column_dimensions[columna[0].column_letter].width = 48 if titulo in ("descripcion", "motivo", "nota") else 15


def _sin_hora(ruta):
    """Quita del Excel la hora en que se escribió: con los mismos datos sale el mismo archivo, y en Drive no se repite."""
    with zipfile.ZipFile(ruta) as z:
        partes = {n: z.read(n) for n in z.namelist()}
    with zipfile.ZipFile(ruta, "w", zipfile.ZIP_DEFLATED) as z:
        for nombre, dato in partes.items():
            if nombre == "docProps/core.xml":
                dato = re.sub(rb"20\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ", b"2000-01-01T00:00:00Z", dato)
            z.writestr(zipfile.ZipInfo(nombre, (2000, 1, 1, 0, 0, 0)), dato, zipfile.ZIP_DEFLATED)


def para_drive(carpeta, movimientos, ahora=None):
    """El CSV y el Excel que van a la carpeta compartida: solo los movimientos leídos de la cuenta de LifeMiles."""
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    base, filas, libro = f"LifeMiles-{(ahora or datetime.now()).strftime('%Y-%m-%d-%H%M')}", normalizar_todo(movimientos), Workbook()
    _csv(carpeta / f"{base}.csv", "movimientos", filas)
    libro.remove(libro.active)
    _hoja(libro, "movimientos", filas)
    libro.save(carpeta / f"{base}.xlsx")
    _sin_hora(carpeta / f"{base}.xlsx")
    return [str(carpeta / f"{base}.csv"), str(carpeta / f"{base}.xlsx")]


def escribir(carpeta, sobre, movimientos, meses, ahora=None, programa="lifemiles"):
    """Escribe tres CSV (UTF-8 con marca, para Excel) y un Excel con tres pestañas. Devuelve las rutas."""
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    base = f"millas-{'' if programa == 'lifemiles' else programa + '-'}{(ahora or datetime.now()).strftime('%Y-%m-%d-%H%M')}"
    tablas, rutas, libro = _tablas(sobre, movimientos, meses), {}, Workbook()
    libro.remove(libro.active)
    for nombre, filas in tablas.items():
        ruta = carpeta / f"{base}-{nombre}.csv"
        _csv(ruta, nombre, filas)
        rutas[nombre] = str(ruta)
        _hoja(libro, nombre, filas)
    rutas["excel"] = str(carpeta / f"{base}.xlsx")
    libro.save(rutas["excel"])
    return rutas


def abrir_en_finder(ruta):
    subprocess.run(["open", "-R", ruta], capture_output=True)


def subir(rutas, url, clave, transporte=None):
    """Sube cada archivo al webhook de n8n, que lo guarda en Drive. Sin dirección, lo deja pendiente."""
    if not url:
        return {"drive": "pendiente"}
    subidos = []
    with httpx.Client(timeout=60, transport=transporte, headers={"Authorization": f"Bearer {clave}"}) as cliente:
        for ruta in [rutas["excel"], *[v for k, v in rutas.items() if k != "excel"]]:
            with open(ruta, "rb") as archivo:
                respuesta = cliente.post(url, files={"archivo": (Path(ruta).name, archivo)})
            if respuesta.status_code >= 400:
                return {"drive": "falló", "detalle": f"n8n respondió {respuesta.status_code}", "subidos": subidos}
            try:
                enlace = respuesta.json().get("enlace", "")
            except ValueError:
                enlace = ""
            subidos.append({"archivo": Path(ruta).name, "enlace": enlace})
    return {"drive": subidos}
