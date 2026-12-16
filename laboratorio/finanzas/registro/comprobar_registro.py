"""Comprueba el registro del agente sin cambiar nada. Solo usa la biblioteca estándar.

    python3 comprobar_registro.py CARPETA [--desde HUELLA]

Cada cierre guarda la huella del anterior. HUELLA es la del último cierre que ya se había
leído: con ella se sabe qué es nuevo y si alguien reescribió o quitó algo después.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path


def _huella(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def comprobar(registro, desde=None):
    problemas, anterior, huellas, cierres = [], "", [], []
    carpetas = sorted(p for p in Path(registro).iterdir() if p.is_dir() and not p.name.startswith("."))
    for esperado, carpeta in enumerate(carpetas, start=1):
        ruta = carpeta / "cierre.json"
        try:
            cierre = json.loads(ruta.read_text(encoding="utf-8"))
            if cierre["numero"] != esperado:
                problemas.append(f"se esperaba el ciclo {esperado} y está el {cierre['numero']}")
            if cierre["anterior"] != anterior:
                problemas.append(f"el ciclo {cierre['numero']} no continúa el anterior")
            for nombre, huella in cierre["archivos"].items():
                if _huella(carpeta / nombre) != huella:
                    problemas.append(f"{carpeta.name}/{nombre} cambió después del cierre")
        except (OSError, ValueError, KeyError, TypeError) as error:
            problemas.append(f"{carpeta.name}: no se puede leer ({type(error).__name__})")
            break
        anterior = _huella(ruta)
        huellas.append(anterior)
        cierres.append(carpeta.name)
    if desde and desde not in huellas:
        problemas.append("no aparece el último cierre que ya se había leído")
    nuevos = cierres[huellas.index(desde) + 1:] if desde in huellas else cierres
    return {"estado": "alterado" if problemas else "integro", "ciclos": len(cierres), "nuevos": nuevos,
            "ultima_huella": anterior, "problemas": problemas}


if __name__ == "__main__":
    lector = argparse.ArgumentParser()
    lector.add_argument("registro")
    lector.add_argument("--desde")
    opciones = lector.parse_args()
    resultado = comprobar(opciones.registro, opciones.desde)
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    sys.exit(0 if resultado["estado"] == "integro" else 1)
