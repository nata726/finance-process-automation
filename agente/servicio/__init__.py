"""El agente que llama n8n: recibe un archivo de movimientos, lo lleva a una copia de Excel y espera la aprobación."""

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
for _carpeta in ("comun", "procesos", "integraciones/puntos", "integraciones/portales"):
    if str(RAIZ / _carpeta) not in sys.path:
        sys.path.insert(0, str(RAIZ / _carpeta))
