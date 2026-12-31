#!/bin/bash
# Arranca Hermes 1.0.4 aislado, con un perfil propio y solo las herramientas del lote.
#   conductor-hermes.sh <carpeta del caso> simulado   (exige PUERTO, el del modelo simulado)
#   conductor-hermes.sh <carpeta del caso> real
#   conductor-hermes.sh <carpeta del caso> agente    (lo usa agente.sh: queda encendido y corre el ciclo)
# «real» lee $HERMES_T4/proveedor.env, que crea y edita la persona, fuera del repositorio:
#   PROVEEDOR=  MODELO=  VARIABLE=  CLAVE=  SITIO=   (modelo en la nube; SITIO es el único destino permitido)
#   PROVEEDOR=custom  MODELO=  URL=                  (modelo local)
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd -P)"; LAB="$(dirname "$AQUI")"
# Las piezas comunes viven en agente/. Instalado con instalar-local.sh, todo queda en una sola carpeta.
AGENTE="$LAB"; [ -d "$LAB/procesos" ] || AGENTE="$(cd "$LAB/../../agente" && pwd -P)"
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
  agente)
    # Solo el programador: sin proveedor, sin clave y sin gasto.
    MODELO=ninguno; PROVEEDOR=custom; DIRECCION="http://127.0.0.1:9/v1"
    EXTRA="  base_url: $DIRECCION"$'\n'"  api_key: sin-clave" ;;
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
approvals: {mode: manual, cron_mode: deny, single_query_mode: deny}
security: {redact_secrets: true}
cron: {catch_up_missed: true, allow_agent_scheduling: false, script_timeout_seconds: 1900, wrap_response: false}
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
JAULA="$BASE/jaula-$MODO.sb"
cat > "$JAULA" <<SB
(version 1)
(allow default)
(deny file-read-data (subpath "/Users"))
(allow file-read-data (literal "/Users") (subpath "$BASE/hermes-v1.0.4") (subpath "$BASE/python") (subpath "$BASE/entorno-nucleo") (subpath "$BASE/navegadores")
  (subpath "$PERFIL") (subpath "$BASE/hogar") (subpath "$BASE/tmp") (subpath "$LAB") (subpath "$AGENTE") (subpath "$CASO")
  (subpath "$(dirname "$(dirname "$("$BASE/entorno-nucleo/bin/python" -c 'import sys,os;print(os.path.realpath(sys.executable))')")")"))
(deny file-write*)
(allow file-write* (subpath "$PERFIL") (subpath "$BASE/hogar") (subpath "$BASE/tmp") (subpath "$CASO/salida") (literal "$CASO/entrada/tarjeta.csv") (literal "$CASO/entrada/corriente.csv") (subpath "/dev"))
(deny file-write* (literal "$PERFIL/config.yaml") (subpath "$PERFIL/scripts"))
$RED
SB

cd "$BASE/tmp"
dentro() {
  env -i HOME="$BASE/hogar" HERMES_HOME="$PERFIL" TMPDIR="$BASE/tmp" PATH=/usr/bin:/bin LANG=es_ES.UTF-8 \
    PYTHONDONTWRITEBYTECODE=1 ${CREDENCIAL[@]+"${CREDENCIAL[@]}"} /usr/bin/sandbox-exec -f "$JAULA" "$@"
}
HERMES="$BASE/hermes-v1.0.4/.venv/bin/hermes"

if [ "$MODO" = agente ]; then
  # El programa del ciclo queda fuera del alcance del agente: puede correrlo, no cambiarlo.
  mkdir -p "$PERFIL/scripts"
  printf '#!/bin/bash\nexport PLAYWRIGHT_BROWSERS_PATH=%q PYTHONDONTWRITEBYTECODE=1\nexec %q %q %q%s\n' "$BASE/navegadores" \
    "$BASE/entorno-nucleo/bin/python" "$AQUI/ciclo.py" "$CASO" "${HOY_FICTICIO:+ --hoy $HOY_FICTICIO}" > "$PERFIL/scripts/ciclo.sh"
  IFS='|' read -r HORARIO ZONA _ <<< "$("$BASE/entorno-nucleo/bin/python" "$AQUI/ciclo.py" "$CASO" --comprobar-politica)"
  [ -n "$HORARIO" ] || exit 2
  [ "${3:-}" != preparar ] || exit 0   # deja listos la jaula y el programa, sin encender
  HORARIO="${CADA:-$HORARIO}"
  if [ "$(cat "$PERFIL/horario" 2>/dev/null)" != "$HORARIO|$ZONA|$CASO" ]; then
    rm -rf "$PERFIL/cron"
    RECUPERAR=(--catch-up on); [ -n "${CADA:-}" ] || RECUPERAR+=(--grace-minutes 1440)
    dentro "$HERMES" cron create "$HORARIO" --name ciclo-finanzas --script ciclo.sh --no-agent --deliver local \
      --timezone "$ZONA" "${RECUPERAR[@]}" >&2
    echo "$HORARIO|$ZONA|$CASO" > "$PERFIL/horario"
  fi
  # Hermes no repite un ciclo que se cortó: esperaría al siguiente horario. Si quedó uno a medias, se retoma ya.
  [ ! -e "$CASO/salida/.en-curso" ] || dentro /bin/bash "$PERFIL/scripts/ciclo.sh" >&2 || true
  exec env -i HOME="$BASE/hogar" HERMES_HOME="$PERFIL" TMPDIR="$BASE/tmp" PATH=/usr/bin:/bin LANG=es_ES.UTF-8 \
    PYTHONDONTWRITEBYTECODE=1 /usr/bin/sandbox-exec -f "$JAULA" "$HERMES" gateway run --quiet
fi

# En el modo de una orden, Hermes deja un proceso propio: se cierra al terminar, sin tocar al agente encendido.
cerrar() {
  [ -z "${SALIDA_UNICA:-}" ] || kill "$SALIDA_UNICA" 2>/dev/null || true
  local temporal="^$BASE/.* gateway run --quiet --idle-exit" pid
  for pid in $(pgrep -f "$temporal"); do pkill -f "process_supervisor.sh $pid" 2>/dev/null || true; done
  pkill -f "$temporal" 2>/dev/null || true
  for _ in $(seq 30); do pgrep -f "$temporal" >/dev/null || break; sleep 0.1; done
  pkill -9 -f "$temporal" 2>/dev/null || true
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
dentro "$HERMES" --ignore-rules -t t4 --usage-file "$CASO/salida/uso.json" -z "$(cat "$AQUI/instrucciones.md")"
