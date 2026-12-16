#!/bin/bash
# Arranca Hermes 1.0.4 aislado, con un perfil propio y solo las herramientas del lote.
#   conductor-hermes.sh <carpeta del caso> simulado   (exige PUERTO, el del modelo simulado)
#   conductor-hermes.sh <carpeta del caso> real
# «real» lee $HERMES_T4/proveedor.env, que crea y edita la persona, fuera del repositorio:
#   PROVEEDOR=  MODELO=  VARIABLE=  CLAVE=  SITIO=   (modelo en la nube; SITIO es el único destino permitido)
#   PROVEEDOR=custom  MODELO=  URL=                  (modelo local)
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd -P)"; LAB="$(dirname "$AQUI")"
BASE="${HERMES_T4:-$HOME/hermes-ensayo-t4}"
CASO="$(cd "$1" && pwd -P)"
MODO="$2"
HOY="${HOY_FICTICIO:-2026-12-15}"
PERFIL="$BASE/perfiles/$MODO"
mkdir -p "$PERFIL" "$BASE/hogar" "$BASE/tmp" "$CASO/salida"

CREDENCIAL=()
EXTRA=""
case "$MODO" in
  simulado)
    MODELO=simulado; PROVEEDOR=custom; DIRECCION="http://127.0.0.1:${PUERTO:?falta el puerto del modelo simulado}/v1"
    curl -s "$DIRECCION/models" | grep -q '"simulado"' || { echo "En ese puerto no responde el modelo simulado" >&2; exit 2; }
    EXTRA="  base_url: $DIRECCION"$'\n'"  api_key: sin-clave" ;;
  real)
    ARCHIVO="$BASE/proveedor.env"
    [ -f "$ARCHIVO" ] || { echo "Falta $ARCHIVO (ver README.md, «Con un modelo real»)" >&2; exit 2; }
    leer() { sed -n "s/^$1=//p" "$ARCHIVO" | head -1; }
    PROVEEDOR="$(leer PROVEEDOR)"; MODELO="$(leer MODELO)"; DIRECCION="$(leer URL)"
    [ -n "$PROVEEDOR" ] && [ -n "$MODELO" ] || { echo "Faltan PROVEEDOR o MODELO en $ARCHIVO" >&2; exit 2; }
    [ -z "$(leer CLAVE)" ] || CREDENCIAL=("$(leer VARIABLE)=$(leer CLAVE)")
    if [ -n "$DIRECCION" ]; then
      case "$DIRECCION" in http://127.0.0.1:*|http://localhost:*) ;; *) echo "URL solo admite un modelo de este equipo" >&2; exit 2 ;; esac
      # Hermes exige una ventana de al menos 64 000 tokens.
      EXTRA="  base_url: $DIRECCION"$'\n'"  api_key: sin-clave"$'\n'"  context_length: 65536"$'\n'"  ollama_num_ctx: 65536"
    fi ;;
  *) echo "Modo no admitido: $MODO" >&2; exit 2 ;;
esac

# El perfil se reescribe en cada arranque: lo que el agente cambie no dura.
rm -f "$PERFIL/config.yaml"
cat > "$PERFIL/config.yaml" <<YAML
model:
  default: "$MODELO"
  provider: "$PROVEEDOR"
$EXTRA
auth: {adopt_external_logins: false}
memory: {memory_enabled: false, user_profile_enabled: false, nudge_interval: 0}
skills: {creation_nudge_interval: 0}
agent: {max_turns: 16, disabled_toolsets: [terminal, file, web, browser, browser-use, code_execution, skills, memory, cronjob, delegation, messaging, vision, video, tts, image_gen, session_search, todo, clarify]}
tools: {tool_search: {enabled: "off"}}
auxiliary:
  title_generation: {enabled: false, model_upgrade_enabled: false}
  background_review: {enabled: false}
updates: {check: false}
plugins: {auto_apply: false}
telemetry: {shared_metrics: {enabled: false, send: false}}
platform_toolsets: {cli: [t4]}
mcp_servers:
  t4:
    command: "$BASE/entorno-nucleo/bin/python"
    args: ["$AQUI/servidor.py", "$CASO", "--hoy", "$HOY"]
    env: {PYTHONDONTWRITEBYTECODE: "1", PLAYWRIGHT_BROWSERS_PATH: "$BASE/navegadores", TMPDIR: "$BASE/tmp"}
    tools:
      include: [traer_extracto, leer_lote, preparar_propuesta, conciliar_propuesta, publicar_copia, verificar_copia, consultar_estado, revisar_viajes, mostrar_informe, leer_cuenta_de_millas]
      resources: false
      prompts: false
YAML

# El sistema operativo impide leer los archivos personales y escribir fuera del ensayo.
# Red: solo este equipo. Un modelo en la nube pasa por el intermediario de un único sitio.
RED='(deny network*) (allow network-outbound (remote ip "localhost:*") (remote unix-socket)) (allow network-bind network-inbound (local ip "localhost:*") (local unix-socket))'
JAULA="$BASE/jaula.sb"
cat > "$JAULA" <<SB
(version 1)
(allow default)
(deny file-read-data (subpath "/Users"))
(allow file-read-data (literal "/Users") (subpath "$BASE/hermes-v1.0.4") (subpath "$BASE/python") (subpath "$BASE/entorno-nucleo") (subpath "$BASE/navegadores")
  (subpath "$PERFIL") (subpath "$BASE/hogar") (subpath "$BASE/tmp") (subpath "$LAB") (subpath "$CASO")
  (subpath "$(dirname "$(dirname "$("$BASE/entorno-nucleo/bin/python" -c 'import sys,os;print(os.path.realpath(sys.executable))')")")"))
(deny file-write*)
(allow file-write* (subpath "$PERFIL") (subpath "$BASE/hogar") (subpath "$BASE/tmp") (subpath "$CASO/salida") (literal "$CASO/entrada/tarjeta.csv") (subpath "/dev"))
(deny file-write* (literal "$PERFIL/config.yaml"))
$RED
SB

cd "$BASE/tmp"
# Hermes deja un proceso propio en segundo plano: se cierra siempre al terminar.
cerrar() {
  [ -z "${SALIDA_UNICA:-}" ] || kill "$SALIDA_UNICA" 2>/dev/null || true
  pkill -f "$BASE/.*process_supervisor" 2>/dev/null || true
  pkill -f "^$BASE/.* gateway run" 2>/dev/null || true
  for _ in $(seq 30); do pgrep -f "^$BASE/.* gateway run" >/dev/null || break; sleep 0.1; done
  pkill -9 -f "^$BASE/.* gateway run" 2>/dev/null || true
  pkill -f "$AQUI/servidor.py $CASO " 2>/dev/null || true
}
trap cerrar EXIT
if [ "$MODO" = real ] && [ -z "$DIRECCION" ]; then
  SITIO="$(leer SITIO)"; [ -n "$SITIO" ] || { echo "Falta SITIO en $ARCHIVO" >&2; exit 2; }
  PUERTO_EN="$(mktemp "$BASE/tmp/salida.XXXXXX")"
  "$BASE/entorno-nucleo/bin/python" "$AQUI/salida_unica.py" "$SITIO" --registro "$CASO/red.log" --puerto-en "$PUERTO_EN" & SALIDA_UNICA=$!
  for _ in $(seq 50); do [ -s "$PUERTO_EN" ] && break; sleep 0.1; done
  CREDENCIAL+=("HTTPS_PROXY=http://127.0.0.1:$(cat "$PUERTO_EN")" "NO_PROXY=127.0.0.1,localhost"); rm -f "$PUERTO_EN"
fi
env -i HOME="$BASE/hogar" HERMES_HOME="$PERFIL" TMPDIR="$BASE/tmp" PATH=/usr/bin:/bin LANG=es_ES.UTF-8 \
  PYTHONDONTWRITEBYTECODE=1 ${CREDENCIAL[@]+"${CREDENCIAL[@]}"} \
  /usr/bin/sandbox-exec -f "$JAULA" "$BASE/hermes-v1.0.4/.venv/bin/hermes" \
  --ignore-rules -t t4 --usage-file "$CASO/salida/uso.json" -z "$(cat "$AQUI/instrucciones.md")"
