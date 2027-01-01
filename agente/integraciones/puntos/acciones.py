"""Las cinco órdenes como herramientas de Hermes (MCP local). Ninguna recibe datos: solo se elige cuál.

El modelo no recibe el resultado: al contarlo cambiaba rutas, fechas y cantidades. El
resultado exacto lo muestra la orden /puntos, que no pasa por el modelo.
"""

import re
import subprocess
import sys
from pathlib import Path

from mcp.server.fastmcp import FastMCP

AGENTE = Path(__file__).resolve().parent / "agente_millas.py"
servidor = FastMCP("puntos")


def _pedir(orden):
    hecho = subprocess.run([sys.executable, str(AGENTE), orden], capture_output=True, text=True, timeout=90, stdin=subprocess.DEVNULL)
    return hecho.stdout.strip() or "La orden falló. Escribe /abrir y vuelve a intentarlo."


def sin_detalle(texto):
    """Si hubo resultado, no se lo da al modelo: lo cambiaba al contarlo. Los avisos sí pasan."""
    if re.match(r"\d+ de \d+ vuelos", texto):
        return "Revisión hecha. El resultado se ve escribiendo /puntos."
    if re.match(r"Leí \d+ movimientos", texto):
        return "Lectura hecha. El resumen se ve escribiendo /leer."
    return texto


@servidor.tool()
def revisar_puntos() -> str:
    """Revisa si cada vuelo tiene sus puntos o millas, cuáles faltan y hasta cuándo se reclaman. Lee la cuenta y compara."""
    return sin_detalle(_pedir("puntos"))


@servidor.tool()
def leer_movimientos() -> str:
    """Solo lee y guarda los movimientos de la cuenta abierta, sin comparar con los vuelos."""
    return sin_detalle(_pedir("leer"))


@servidor.tool()
def explorar_pagina() -> str:
    """Describe qué hay en la página abierta: secciones, tablas, columnas y botones."""
    return _pedir("explorar")


@servidor.tool()
def abrir_cuenta() -> str:
    """Abre la ventana del navegador en la página de la cuenta, para que la persona inicie sesión."""
    return _pedir("abrir")


@servidor.tool()
def cerrar_ventana() -> str:
    """Cierra la ventana del navegador de la cuenta."""
    return _pedir("cerrar")


if __name__ == "__main__":
    servidor.run()
