#!/bin/bash
# Demostración con credenciales de ejemplo y sitios inventados. Con --grabar hace el video.
B="${HERMES_T4:-$HOME/hermes-ensayo-t4}"
export PLAYWRIGHT_BROWSERS_PATH="${PLAYWRIGHT_BROWSERS_PATH:-$B/navegadores}"
PYTHONDONTWRITEBYTECODE=1 exec "$B/entorno-nucleo/bin/python" "$(cd "$(dirname "$0")" && pwd -P)/capturar.py" "$@"
