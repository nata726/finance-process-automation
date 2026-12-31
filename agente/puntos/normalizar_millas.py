"""Normaliza los movimientos de millas: cada movimiento queda en columnas fijas, limpias y comparables.

Entra lo que guardó la memoria (fecha, concepto, ruta, tiquete, millas) y sale una fila por movimiento con:
tipo (vuelo, aliado, redención, reverso u otro), aerolínea, vuelo, origen, destino, tiquete, referencia (PNR o
actividad), aliado, fechas, millas con signo y su naturaleza. No suma, no borra y no cambia cifras: las líneas
repetidas de un mismo tiquete y tramo se marcan para revisar.

Uso: python normalizar_millas.py [carpeta]   → escribe millas-normalizadas.csv con la memoria de LifeMiles.
"""

import csv
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

COLUMNAS = ["fecha", "fecha_exacta", "mes", "tipo", "naturaleza", "descripcion", "aerolinea", "vuelo", "origen",
            "destino", "tiquete", "referencia", "aliado", "fecha_referida", "millas", "lineas_mismo_tramo", "nota"]
MESES_EN = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "oct": 10,
            "nov": 11, "dec": 12, "ene": 1, "abr": 4, "ago": 8, "dic": 12}
VUELO = re.compile(r"^([a-z0-9]{2})\s*(\d{1,4})$")
REDENCION = re.compile(r"^redencion\b(?:.*?\baerea\s+([a-z0-9]{2})\b)?.*?\bpnr\s+([a-z0-9]{5,8})\b")
REVERSO = re.compile(r"^cancelacion de acumulacion con (.+?)\s*-\s*(\d{1,2})-([a-z]{3})-(\d{4})(?:.*?actividad\s+(act\d+))?")
SIN_FECHA = " (sin fecha en la pagina)"


def _llano(texto):
    sin_tildes = unicodedata.normalize("NFKD", str(texto or "")).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", sin_tildes).strip().lower()


def _ruta(ruta):
    if not ruta:
        return "", ""
    partes = ruta if isinstance(ruta, (list, tuple)) else re.split(r"[\s\-–>/]+", str(ruta))
    partes = [p.strip().upper() for p in partes if p and p.strip()]
    return (partes[0], partes[-1]) if len(partes) >= 2 else (partes[0] if partes else "", "")


def _nombre(texto):
    return " ".join(p.capitalize() for p in texto.split())


def normalizar(fila):
    concepto, millas = _llano(fila.get("concepto")), int(fila["millas"])
    origen, destino = _ruta(fila.get("ruta"))
    salida = dict.fromkeys(COLUMNAS, "")
    salida.update(fecha=str(fila["fecha"])[:10], fecha_exacta="sí", mes=str(fila["fecha"])[:7], millas=millas,
                  tiquete=re.sub(r"\D", "", str(fila.get("tiquete") or "")), origen=origen, destino=destino,
                  naturaleza="acumulación" if millas >= 0 else "redención", lineas_mismo_tramo=1)
    if (vuelo := VUELO.match(concepto)) and origen:
        salida.update(tipo="vuelo", aerolinea=vuelo.group(1).upper(), vuelo=vuelo.group(2),
                      descripcion=f"Vuelo {vuelo.group(1).upper()} {vuelo.group(2)} {origen}-{destino}")
    elif concepto.endswith(SIN_FECHA.strip()) or concepto.endswith(SIN_FECHA):
        aliado = _nombre(concepto.replace(SIN_FECHA.strip(), "").strip())
        salida.update(tipo="aliado", aliado=aliado, fecha_exacta="no", descripcion=f"Acumulación con {aliado}")
    elif redencion := REDENCION.match(concepto):
        aerolinea = (redencion.group(1) or "").upper()
        salida.update(tipo="redención", aerolinea=aerolinea, referencia=redencion.group(2).upper(), naturaleza="redención",
                      descripcion=f"Redención aérea {aerolinea} PNR {redencion.group(2).upper()}".replace("  ", " "))
    elif reverso := REVERSO.match(concepto):
        aliado, dia, mes, anio, actividad = reverso.groups()
        referida = f"{anio}-{MESES_EN.get(mes, 0):02d}-{int(dia):02d}" if MESES_EN.get(mes) else ""
        salida.update(tipo="reverso", aliado=_nombre(aliado), referencia=(actividad or "").upper(), naturaleza="reverso",
                      fecha_referida=referida, descripcion=f"Reverso de la acumulación con {_nombre(aliado)} del {referida}")
    else:
        salida.update(tipo="otro", descripcion=str(fila.get("concepto") or ""))
    return salida


def normalizar_todo(filas):
    """Normaliza, ordena por fecha y marca las líneas de un mismo tiquete y tramo, sin borrar ninguna."""
    normales = sorted((normalizar(f) for f in filas), key=lambda f: (f["fecha"], f["tipo"], f["descripcion"]))
    tramo = lambda f: (f["tiquete"], f["origen"], f["destino"])  # noqa: E731
    cuenta = Counter(tramo(f) for f in normales if f["tipo"] == "vuelo" and f["tiquete"])
    for f in normales:
        if f["tipo"] == "vuelo" and f["tiquete"] and cuenta[tramo(f)] > 1:
            f["lineas_mismo_tramo"] = cuenta[tramo(f)]
            f["nota"] = "El mismo tiquete y tramo aparece en varias líneas: revisar si es un bono o un duplicado."
    return normales


def escribir_csv(filas, ruta):
    with open(ruta, "w", encoding="utf-8-sig", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=COLUMNAS)
        escritor.writeheader()
        escritor.writerows(filas)
    return ruta


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from memoria import Memoria
    memoria = Memoria(Path.home() / "hermes-lifemiles/datos/memoria-millas.sqlite")
    carpeta = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Documents/Finanzas/Millas"
    carpeta.mkdir(parents=True, exist_ok=True)
    filas = normalizar_todo(memoria.movimientos("lifemiles"))
    print(escribir_csv(filas, carpeta / "millas-normalizadas.csv"), f"({len(filas)} movimientos)")
