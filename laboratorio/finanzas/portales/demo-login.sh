#!/bin/bash
# Prueba de inicio de sesión con una persona, en un sitio inventado.
B="${HERMES_T4:-$HOME/hermes-ensayo-t4}"
PYTHONDONTWRITEBYTECODE=1 exec "$B/entorno-nucleo/bin/python" "$(cd "$(dirname "$0")" && pwd -P)/acceso.py"
