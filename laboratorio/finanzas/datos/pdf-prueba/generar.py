"""Crea los PDF inventados de la prueba de extractos, en esta carpeta.

    uv run python datos/pdf-prueba/generar.py
"""

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
for carpeta in ("comun", "procesos"):
    sys.path.insert(0, str(RAIZ / carpeta))

from datos_ficticios import EXTRACTO_PDF, crear_extracto_pdf  # noqa: E402

NO_CUADRA = [*EXTRACTO_PDF["filas"][:2], ("13/12/2026", "CAFE FARO FICTICIO", "-3,25", "1.080,00")]

ARCHIVOS = {
    "extracto-corriente-diciembre.pdf": {},
    "extracto-corriente-no-cuadra.pdf": {"filas": NO_CUADRA, "final": "1.080,00"},
    "extracto-corriente-otro-banco.pdf": {"banco": "OTRO BANCO FICTICIO"},
}

if __name__ == "__main__":
    for nombre, opciones in ARCHIVOS.items():
        crear_extracto_pdf(AQUI / nombre, **opciones)
        print(AQUI / nombre)
