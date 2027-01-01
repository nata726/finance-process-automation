#!/bin/bash
# El agente persistente. Queda encendido y corre el ciclo en el horario de politica-ciclo.json.
#   ./agente.sh preparar CARPETA   crea un caso ficticio con su política, en modo sombra
#   ./agente.sh iniciar CARPETA    enciende (CADA="every 1m" cambia el horario, solo para ensayar)
#   ./agente.sh ahora CARPETA      corre un ciclo ya, con los mismos límites
#   ./agente.sh estado CARPETA     si está encendido y qué ha hecho
#   ./agente.sh detener            apaga
#   ./agente.sh ensayar            todo el ensayo de persistencia, en unos diez minutos
set -euo pipefail
LAB="$(cd "$(dirname "$0")" && pwd -P)"; BASE="${HERMES_T4:-$HOME/hermes-ensayo-t4}"; PY="$BASE/entorno-nucleo/bin/python"
# Las piezas comunes viven en agente/. Instalado con instalar-local.sh, todo queda en una sola carpeta.
AGENTE="$LAB"; [ -d "$LAB/procesos" ] || AGENTE="$(cd "$LAB/../../agente" && pwd -P)"
export PYTHONDONTWRITEBYTECODE=1
PATRON="^$BASE/.* gateway run --quiet$"
ORDEN="${1:-}"; CASO="${2:-}"
encendido() { pgrep -f "$PATRON" | head -1; }
[ "$ORDEN" = detener ] || [ "$ORDEN" = preparar ] || [ "$ORDEN" = ensayar ] || [ -d "$CASO" ] || { sed -n '2,9p' "$0"; exit 2; }
case "$ORDEN" in
  preparar)
    (cd "$AGENTE" && PYTHONPATH=comun:procesos "$PY" comun/datos_ficticios.py "$CASO" completo)
    cp "$LAB/conductores/politica.json" "$CASO/politica-ciclo.json"; mkdir -p "$CASO/entrada/correos"
    cp "$AGENTE/integraciones/conectores/accesos.ejemplo.json" "$CASO/accesos.json"; cp "$AGENTE/datos/erp-ficticio.json" "$CASO/"
    mv "$CASO/entrada/tarjeta.csv" "$CASO/extracto-por-llegar.csv"
    head -1 "$CASO/extracto-por-llegar.csv" > "$CASO/entrada/tarjeta.csv" ;;
  ensayar)
    exec "$PY" "$LAB/conductores/ensayar.py" "${CASO:-$LAB/salidas/ensayo-$(date +%Y%m%d-%H%M%S)}" ;;
  iniciar)
    [ -z "$(encendido)" ] || { echo "Ya está encendido"; exit 1; }
    "$PY" "$LAB/conductores/ciclo.py" "$CASO" --comprobar-politica >/dev/null
    mkdir -p "$CASO/salida"
    nohup "$LAB/conductores/conductor-hermes.sh" "$CASO" agente > "$CASO/salida/agente.log" 2>&1 < /dev/null &
    for _ in $(seq 100); do [ -n "$(encendido)" ] && { echo "Encendido"; exit 0; }; sleep 0.2; done
    echo "No encendió:"; tail -5 "$CASO/salida/agente.log"; exit 1 ;;
  ahora)
    [ -f "$BASE/jaula-agente.sb" ] || { echo "Primero: ./agente.sh iniciar"; exit 1; }
    env -i HOME="$BASE/hogar" TMPDIR="$BASE/tmp" PATH=/usr/bin:/bin LANG=es_ES.UTF-8 \
      /usr/bin/sandbox-exec -f "$BASE/jaula-agente.sb" /bin/bash "$BASE/perfiles/agente/scripts/ciclo.sh" ;;
  estado)
    [ -n "$(encendido)" ] && echo "Encendido" || echo "Apagado"
    [ ! -f "$CASO/salida/registro/INDICE.md" ] || cat "$CASO/salida/registro/INDICE.md" ;;
  detener)
    for pid in $(pgrep -f "$PATRON"); do
      pkill -f "process_supervisor.sh $pid" 2>/dev/null || true; kill "$pid" 2>/dev/null || true
    done
    for _ in $(seq 100); do [ -z "$(encendido)" ] && { echo "Apagado"; exit 0; }; sleep 0.2; done
    pkill -9 -f "$PATRON"; echo "Apagado a la fuerza" ;;
  *) sed -n '2,9p' "$0"; exit 2 ;;
esac
