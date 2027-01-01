"""La entrada del agente de Finanzas. No trae lógica: llama a lo que ya existe.

    uv run python principal.py encender       enciende el agente con las cuentas reales
    uv run python principal.py conversar      habla con él, desde la terminal
    uv run python principal.py salud          comprueba que todo responda
    uv run python principal.py apagar         lo apaga
    uv run python principal.py cuentas …      una cuenta desde la terminal, sin el agente: «cuentas resumen», «cuentas adobe:ana»
    uv run python principal.py demo           todo el recorrido con un caso inventado

Son las mismas órdenes de `make real`, `make conversar`, `make salud-real`, `make apagar-real` y `make demo`.
"""

import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ORDENES = {
    "encender": ["make", "real"],
    "conversar": ["make", "conversar"],
    "salud": ["make", "salud-real"],
    "apagar": ["make", "apagar-real"],
    "cuentas": [sys.executable, "-m", "integraciones.cuentas"],
    "demo": ["make", "demo"],
}


def orden(argumentos):
    """Lo que se va a correr, o None si no se entiende. Solo «cuentas» recibe algo más."""
    nombre, *resto = argumentos or [""]
    if nombre not in ORDENES or (resto and nombre != "cuentas"):
        return None
    return [*ORDENES[nombre], *resto]


def main(argumentos=None):
    correr = orden(sys.argv[1:] if argumentos is None else argumentos)
    if correr is None:
        raise SystemExit(__doc__)
    os.chdir(AQUI)
    os.execvp(correr[0], correr)


if __name__ == "__main__":
    main()
