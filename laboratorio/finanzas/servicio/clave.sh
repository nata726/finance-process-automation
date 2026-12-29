#!/bin/bash
# Crea la clave del agente en servicio/.env, si no existe, y la copia al portapapeles para pegarla en n8n.
# Nunca la muestra en pantalla.
set -euo pipefail
cd "$(dirname "$0")"
if [ ! -f .env ]; then
  umask 077
  printf 'AGENTE_CLAVE=%s\n' "$(openssl rand -hex 32)" > .env
  echo "Clave creada en servicio/.env"
fi
sed -n 's/^AGENTE_CLAVE=//p' .env | tr -d '\n' | pbcopy
echo "La clave quedó copiada. En n8n, pégala como valor de la credencial: Bearer y la clave, separados por un espacio."
