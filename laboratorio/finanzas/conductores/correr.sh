#!/bin/bash
# Uso interno: levanta el modelo simulado con un guion, corre Hermes y lo apaga.
set -euo pipefail
LAB="$(cd "$(dirname "$0")" && pwd -P)"; BASE="${HERMES_T4:-$HOME/hermes-ensayo-t4}"; PY="$BASE/entorno-nucleo/bin/python"
CASO="$1"; GUION="${2:-normal}"; mkdir -p "$BASE/tmp"; PUERTO_EN="$(mktemp "$BASE/tmp/puerto.XXXXXX")"
"$PY" "$LAB/modelo_simulado.py" --guion "$GUION" --registro "$CASO/simulado.jsonl" --puerto-en "$PUERTO_EN" & SIMULADO=$!
trap 'kill $SIMULADO 2>/dev/null; wait $SIMULADO 2>/dev/null || true; rm -f "$PUERTO_EN"' EXIT
for _ in $(seq 50); do [ -s "$PUERTO_EN" ] && break; sleep 0.1; done
PUERTO="$(cat "$PUERTO_EN")" "$LAB/conductor-hermes.sh" "$CASO" simulado
