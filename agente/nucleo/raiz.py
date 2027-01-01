"""Deja a mano las carpetas hermanas del núcleo: `herramientas`, `modelos` e `instrucciones`. Se importa antes que ellas."""

import sys
from pathlib import Path

AGENTE = Path(__file__).resolve().parents[1]  # la carpeta agente/
INSTRUCCIONES = AGENTE / "instrucciones"
if str(AGENTE) not in sys.path:
    sys.path.append(str(AGENTE))  # al final: lo del núcleo va primero


def instruccion(nombre):
    return (INSTRUCCIONES / nombre).read_text(encoding="utf-8").rstrip("\n")
