#!/bin/bash
# Instala el supervisor como tarea del Mac (launchd), cada 15 minutos. Es independiente de n8n.
#   ./instalar-supervisor.sh [archivo de entorno]    instala o reinstala
#   ./instalar-supervisor.sh --quitar                lo apaga y lo quita
# Ojo: macOS no deja que una tarea de launchd lea ~/Documents sin «Acceso total al disco». Si el código está ahí,
# o se le da ese acceso a /bin/bash, o se deja vigilando desde una terminal: uv run python supervisor.py vigilar --env …
# En el servidor de Tecnología, el mismo ciclo va en cron o systemd.
set -euo pipefail
cd "$(dirname "$0")"
NOMBRE="com.inflight.finanzas.supervisor"
PLIST="$HOME/Library/LaunchAgents/$NOMBRE.plist"
launchctl bootout "gui/$(id -u)/$NOMBRE" 2>/dev/null || true
if [ "${1:-}" = "--quitar" ]; then rm -f "$PLIST"; echo "Supervisor apagado."; exit 0; fi
mkdir -p datos
cat > "$PLIST" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$NOMBRE</string>
  <key>ProgramArguments</key><array><string>$PWD/supervisar.sh</string><string>${1:-.env}</string></array>
  <key>StartInterval</key><integer>900</integer>
  <key>RunAtLoad</key><true/>
  <key>StandardOutPath</key><string>$PWD/datos/supervisor.log</string>
  <key>StandardErrorPath</key><string>$PWD/datos/supervisor.log</string>
</dict></plist>
PLIST
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "Supervisor instalado: cada 15 minutos. Registro en cerebro/datos/supervisor.log."
