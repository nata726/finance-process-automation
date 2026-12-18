#!/bin/bash
# Enciende el agente profundo (servidor local en 2024) y su panel (8791). El servicio de Finanzas (8780) va aparte.
# Uso: ./encender.sh     Para apagar: Ctrl+C
set -euo pipefail
cd "$(dirname "$0")"
if [ ! -f .env ]; then echo "Falta cerebro/.env (modelo y ajustes). Ver README."; exit 1; fi
curl -s -o /dev/null http://127.0.0.1:8780/salud || echo "Aviso: el servicio de Finanzas (8780) no responde; las herramientas fallarán."
uv run langgraph dev --no-browser --port 2024 &
servidor=$!
trap 'kill $servidor 2>/dev/null' EXIT
for _ in $(seq 1 60); do curl -s -o /dev/null http://127.0.0.1:2024/ok && break; sleep 1; done
echo "Panel: http://127.0.0.1:8791   ·   Studio: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024"
uv run python panel.py
