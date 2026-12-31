#!/bin/bash
# Un ciclo del supervisor. Lo lanza el programador del Mac (launchd) cada 15 minutos, sin depender de n8n.
# Uso: ./supervisar.sh [archivo de entorno, relativo a esta carpeta]   (por defecto .env; en prueba, configuracion/practica/.env.prueba)
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
exec uv run python supervisor.py ciclo --env "${1:-.env}"
