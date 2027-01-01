#!/bin/bash
# La única orden del paquete:
#   ./procesos/demo/finanzas.sh demo [directo|hermes]     todo el recorrido, con un caso ficticio nuevo
#   ./procesos/demo/finanzas.sh catalogo                  qué existe y qué falta
#   ./procesos/demo/finanzas.sh correr todo --caso CARPETA
#   ./procesos/demo/finanzas.sh decidir t9 V-02 confirmar --referencia A-01 --quien Daniel --caso CARPETA
#   ./procesos/demo/finanzas.sh login                     prueba de inicio de sesión en un sitio inventado
set -euo pipefail
LAB="$(cd "$(dirname "$0")/../.." && pwd -P)"; BASE="${HERMES_T4:-$HOME/hermes-ensayo-t4}"; PY="$BASE/entorno-nucleo/bin/python"
export PLAYWRIGHT_BROWSERS_PATH="$BASE/navegadores" PYTHONDONTWRITEBYTECODE=1
[ "${1:-}" != login ] || exec "$LAB/integraciones/portales/demo-login.sh"
[ "${1:-}" = demo ] || exec "$PY" "$LAB/procesos/demo/finanzas.py" "$@"

CONDUCTOR="${2:-directo}"; HOY=2026-12-15; CASO="$LAB/salidas/demo-$(date +%Y%m%d-%H%M%S)-$CONDUCTOR"
(cd "$LAB" && PYTHONPATH=comun:procesos "$PY" comun/datos_ficticios.py "$CASO" completo >/dev/null)
# El banco ficticio tiene el extracto; la carpeta empieza solo con el encabezado.
mv "$CASO/entrada/tarjeta.csv" "$CASO/en-el-banco.csv"; head -1 "$CASO/en-el-banco.csv" > "$CASO/entrada/tarjeta.csv"
mkdir -p "$BASE/tmp"; PUERTO_EN="$(mktemp "$BASE/tmp/portal.XXXXXX")"
"$PY" "$LAB/integraciones/portales/portal_ficticio.py" "$CASO/en-el-banco.csv" --puerto-en "$PUERTO_EN" & PORTAL=$!
trap 'kill $PORTAL 2>/dev/null; wait $PORTAL 2>/dev/null || true; rm -f "$PUERTO_EN"' EXIT
for _ in $(seq 50); do [ -s "$PUERTO_EN" ] && break; sleep 0.1; done
echo "{\"url\": \"http://127.0.0.1:$(cat "$PUERTO_EN")\"}" > "$CASO/portal.json"

vuelta() {
  if [ "$CONDUCTOR" = directo ]; then
    "$PY" "$LAB/procesos/demo/directo.py" "$CASO" --hoy "$HOY"
  else
    "$LAB/../laboratorio/ciclo-anterior/conductores/correr.sh" "$CASO" normal
  fi
  shasum -a 256 "$CASO/salida/copia.xlsx" | cut -c1-16 > "$CASO/huella-$1"
}
echo "--- Primera vuelta, con el conductor ${CONDUCTOR}"; vuelta 1; cp "$CASO/salida/INFORME.md" "$CASO/INFORME-1.md"
echo "--- Segunda vuelta, con lo mismo"; vuelta 2
cmp -s "$CASO/huella-1" "$CASO/huella-2" && echo "--- La copia no cambió: no hay duplicados" || { echo "--- LA COPIA CAMBIÓ"; exit 1; }
echo; cat "$CASO/INFORME-1.md"; echo "Archivos: $CASO"
