"""Enciende el agente: python -m servicio

    AGENTE_CLAVE   la clave que n8n manda en cada llamada (obligatoria)
    AGENTE_DATOS   carpeta del caso, la base y las versiones (por omisión, salidas/agente)
    AGENTE_HOST    127.0.0.1 en el equipo; 0.0.0.0 dentro de Docker
    AGENTE_PUERTO  8780
    AGENTE_AVISOS  sitios a los que puede avisar, separados por comas (la instancia de n8n)
    AGENTE_MILLAS_MODO  practica o lifemiles; si falta, el de los ajustes del lector de puntos
"""

import os

import uvicorn

from . import RAIZ
from .app import crear_app


def main():
    base = os.environ.get("AGENTE_DATOS") or str(RAIZ / "salidas" / "agente")
    app = crear_app(base, os.environ.get("AGENTE_CLAVE", ""))
    uvicorn.run(app, host=os.environ.get("AGENTE_HOST", "127.0.0.1"),
                port=int(os.environ.get("AGENTE_PUERTO", "8780")), proxy_headers=False)


if __name__ == "__main__":
    main()
