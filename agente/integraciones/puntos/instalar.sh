#!/bin/bash
# Deja el agente de puntos listo para usarse desde la terminal, en una carpeta propia.
#   puntos/instalar.sh [carpeta] [puerto del navegador] [puerto de la práctica; si falta, busca uno libre]
# No cambia ningún otro Hermes: usa su propia carpeta, con un modelo de este equipo.
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd -P)"
BASE="${1:-$HOME/hermes-lifemiles}"; PUERTO="${2:-9222}"; PRACTICA="${3:-}"
MOTOR="${HERMES_T4:-$HOME/hermes-ensayo-t4}"
PY="$MOTOR/entorno-nucleo/bin/python"
MODELO="${MODELO_LOCAL:-qwen3.5-t4}"
command -v hermes >/dev/null || { echo "Falta Hermes en la terminal" >&2; exit 2; }
[ -x "$PY" ] || { echo "Falta el entorno de Python en $MOTOR" >&2; exit 2; }
curl -s -m 5 http://127.0.0.1:11434/api/tags | grep -q "\"$MODELO" || { echo "Falta el modelo local $MODELO, o Ollama está apagado" >&2; exit 2; }

mkdir -p -m 700 "$BASE" "$BASE/datos"
BASE="$(cd "$BASE" && pwd -P)"
# Hermes deja un proceso de fondo con la versión anterior. Se cierra solo el de esta carpeta.
for PID in $(pgrep -f gateway || true); do
  ps eww -o command= -p "$PID" | tr ' ' '\n' | grep -qx "HERMES_HOME=$BASE" && kill "$PID" 2>/dev/null || true
done
for _ in $(seq 20); do [ -S "$BASE/gateway.sock" ] || break; sleep 0.3; done
rm -rf "$BASE/programa"; mkdir -p "$BASE/programa/puntos" "$BASE/programa/portales"
cp "$AQUI"/{agente_millas.py,acciones.py,explorar.js,capturar.py,comprobador.html} "$BASE/programa/puntos/"
cp "$AQUI"/../portales/{portal_millas.py,acceso.py} "$BASE/programa/portales/"

if [ -z "$PRACTICA" ]; then
  for PRACTICA in $(seq 8790 8830); do lsof -nP -iTCP:"$PRACTICA" -sTCP:LISTEN >/dev/null 2>&1 || break; done
fi

cat > "$BASE/orden" <<SH
#!/bin/bash
export PUNTOS_BASE="$BASE" PLAYWRIGHT_BROWSERS_PATH="$MOTOR/navegadores" PYTHONDONTWRITEBYTECODE=1
exec "$PY" "$BASE/programa/puntos/agente_millas.py" "\$1"
SH
cat > "$BASE/puntos" <<SH
#!/bin/bash
# Abre el agente.  puntos            cuenta de práctica, con datos inventados
#                  puntos lifemiles  tu cuenta de LifeMiles
case "\${1:-practica}" in practica|lifemiles) ;; *) echo "Usa: puntos, o puntos lifemiles" >&2; exit 2 ;; esac
printf '{"modo": "%s", "puerto": $PUERTO, "puerto_practica": $PRACTICA}\n' "\${1:-practica}" > "$BASE/datos/ajustes.json"
echo "Cuenta: \${1:-practica}. Órdenes: /abrir  /explorar  /leer  /puntos  /cerrar"
cd "$BASE/datos" && HERMES_HOME="$BASE" exec hermes chat --cli
SH
chmod 700 "$BASE/orden" "$BASE/puntos"
printf '{"modo": "practica", "puerto": %s, "puerto_practica": %s}\n' "$PUERTO" "$PRACTICA" > "$BASE/datos/ajustes.json"

cat > "$BASE/SOUL.md" <<'MD'
Eres el agente que revisa puntos y millas de vuelos. Respondes en español, corto y claro.
Tienes cinco herramientas y no recibes datos para usarlas: elige la que corresponde y llámala.
Llama una sola herramienta por mensaje y repite su respuesta tal cual, en una o dos frases. No agregues nada.
Nunca digas qué vuelos tienen puntos ni cuántos son: no lo sabes. Eso solo lo muestra la orden /puntos.
Si mencionan American o AAdvantage, di que no se lee: exige un permiso escrito.
Si la herramienta dice que falta iniciar sesión, que hay un bloqueo o que algo no se puede saber, dilo así y detente.
Nunca pidas usuarios, claves ni códigos. Si te los escriben, di que se escriben solo en la ventana.
MD

cat > "$BASE/config.yaml" <<YAML
model:
  default: $MODELO
  provider: custom
  base_url: http://127.0.0.1:11434/v1
  api_mode: chat_completions
  ollama_num_ctx: 65536
  context_length: 65536
quick_commands:
  abrir: {type: exec, command: "'$BASE/orden' abrir"}
  explorar: {type: exec, command: "'$BASE/orden' explorar"}
  leer: {type: exec, command: "'$BASE/orden' leer"}
  puntos: {type: exec, command: "'$BASE/orden' puntos"}
  cerrar: {type: exec, command: "'$BASE/orden' cerrar"}
mcp_servers:
  puntos:
    command: "$PY"
    args: ["$BASE/programa/puntos/acciones.py"]
    env: {PUNTOS_BASE: "$BASE", PLAYWRIGHT_BROWSERS_PATH: "$MOTOR/navegadores", PYTHONDONTWRITEBYTECODE: "1"}
    tools: {resources: false, prompts: false}
platform_toolsets: {cli: [puntos]}
agent: {max_turns: 4, disabled_toolsets: [terminal, file, web, browser, browser-use, code_execution, skills, memory, cronjob, delegation, messaging, vision, video, tts, image_gen, session_search, todo, clarify]}
tools: {tool_search: {enabled: "off"}}
memory: {memory_enabled: false, user_profile_enabled: false, nudge_interval: 0}
skills: {creation_nudge_interval: 0}
auxiliary:
  title_generation: {enabled: false, model_upgrade_enabled: false}
  background_review: {enabled: false}
auth: {adopt_external_logins: false}
updates: {check: false}
plugins: {auto_apply: false}
telemetry: {shared_metrics: {enabled: false, send: false, offer_version: 2}}
YAML
chmod 600 "$BASE/config.yaml"
echo "Listo. Ábrelo con:  $BASE/puntos"
