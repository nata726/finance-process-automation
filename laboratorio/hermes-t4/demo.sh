#!/bin/bash
# La demostración completa: ./demo.sh [simulado|real]
set -euo pipefail
LAB="$(cd "$(dirname "$0")" && pwd -P)"; BASE="${HERMES_T4:-$HOME/hermes-ensayo-t4}"; PY="$BASE/entorno-nucleo/bin/python"
export PLAYWRIGHT_BROWSERS_PATH="$BASE/navegadores" PYTHONDONTWRITEBYTECODE=1
MODO="${1:-simulado}"; CASO="$LAB/salidas/demo-$(date +%Y%m%d-%H%M%S)"
"$PY" "$LAB/nucleo/datos_ficticios.py" "$CASO" demo >/dev/null

# El banco ficticio tiene el extracto completo; la carpeta empieza solo con el encabezado.
mv "$CASO/entrada/tarjeta.csv" "$CASO/en-el-banco.csv"
head -1 "$CASO/en-el-banco.csv" > "$CASO/entrada/tarjeta.csv"
mkdir -p "$BASE/tmp"; PUERTO_EN="$(mktemp "$BASE/tmp/portal.XXXXXX")"
"$PY" "$LAB/portal_ficticio.py" "$CASO/en-el-banco.csv" --puerto-en "$PUERTO_EN" & PORTAL=$!
trap 'kill $PORTAL 2>/dev/null; wait $PORTAL 2>/dev/null || true; rm -f "$PUERTO_EN"' EXIT
for _ in $(seq 50); do [ -s "$PUERTO_EN" ] && break; sleep 0.1; done
echo "{\"url\": \"http://127.0.0.1:$(cat "$PUERTO_EN")\"}" > "$CASO/portal.json"

correr() {
  echo "--- $1"
  if [ "$MODO" = simulado ]; then "$LAB/correr.sh" "$CASO"; else "$LAB/conductor-hermes.sh" "$CASO" real; fi
  cp "$CASO/salida/uso.json" "$CASO/uso-$2.json"
  shasum -a 256 "$CASO/salida/copia.xlsx" | cut -c1-16
}
UNO="$(correr "Primera vez: Hermes trae el extracto y procesa el lote" 1 | tee /dev/stderr | tail -1)"
DOS="$(correr "El mismo lote otra vez, con Hermes reiniciado y sin memoria de lo anterior" 2 | tee /dev/stderr | tail -1)"
[ "$UNO" = "$DOS" ] && echo "--- La copia no cambió en la segunda vuelta: no hay duplicados" || { echo "--- LA COPIA CAMBIÓ"; exit 1; }
"$PY" "$LAB/mostrar.py" "$CASO" || BIEN=no
"$PY" "$LAB/revisar_conductor.py" "$CASO" "$MODO" || BIEN=no
echo "Archivos del caso: $CASO"
[ "${BIEN:-si}" = si ]
