#!/bin/bash
# AAdvantage paso a paso: la persona entra a su cuenta y copia su actividad; el script la procesa.
# El script NO controla, no escribe y no lee la página de American (sus condiciones exigen un permiso escrito
# para usar programas en su sitio). Solo abre el enlace en el navegador normal y toma lo que la persona copió.
# Uso: ./aadvantage_paso_a_paso.sh
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
FINANZAS="$(cd "$AQUI/../.." && pwd)"
CARPETA="$HOME/Documents/Finanzas/Millas/AAdvantage"
SERVICIO="${SERVICIO_URL:-http://127.0.0.1:8780}"
ENLACE="https://www.aa.com/aadvantage-program/profile/account-summary"

clave="$(grep '^AGENTE_CLAVE=' "$FINANZAS/servicio/.env" | cut -d= -f2- | tr -d '"')"
curl -s -o /dev/null "$SERVICIO/salud" || { echo "El servicio de Finanzas no responde en $SERVICIO. Enciéndelo y vuelve a correr esto."; exit 1; }
if ! grep -q '[0-9]' "$HOME/hermes-lifemiles/vuelos-aadvantage.csv" 2>/dev/null; then
  printf 'fecha;ruta;tiquete\n' > "$HOME/hermes-lifemiles/vuelos-aadvantage.csv"; chmod 600 "$HOME/hermes-lifemiles/vuelos-aadvantage.csv"
  open -t "$HOME/hermes-lifemiles/vuelos-aadvantage.csv"
  echo "Primero tus vuelos de American: te abrí el archivo. Escribe uno por línea (ej. 2026-12-02;MIA-DFW;0010000000001),"
  read -r -p "guárdalo y presiona Enter. " _
fi

echo; echo "Paso 1. Te abro AAdvantage en tu navegador. Entra tú con tu cuenta y tu código."
open "$ENLACE"
read -r -p "Paso 2. Ve a tu actividad (Activity / Account activity) y muestra todos los movimientos. Luego presiona Enter. " _
read -r -p "Paso 3. En esa página: Cmd+A para seleccionar todo y Cmd+C para copiar. Luego presiona Enter. " _

mkdir -p "$CARPETA"; chmod 700 "$CARPETA"
archivo="$CARPETA/actividad-$(date +%Y-%m-%d-%H%M).txt"
pbpaste > "$archivo"; chmod 600 "$archivo"
if [ "$(wc -c < "$archivo")" -lt 50 ]; then echo "Lo copiado está casi vacío. Vuelve al paso 3 y corre el script otra vez."; exit 1; fi
echo "Paso 4. Guardado: $archivo"

echo "Paso 5. Procesando (normalizar, guardar sin duplicados y comparar con tus vuelos)…"
respuesta="$(curl -s -H "Authorization: Bearer $clave" -F ruta=millas -F programa=aadvantage -F "archivo=@$archivo" "$SERVICIO/trabajos")"
printf '%s' "$respuesta" | python3 -c '
import json, sys
d = json.load(sys.stdin)
print("\n" + d.get("estado", "?") + ": " + (d.get("mensaje") or ""))
for r in d.get("resultados") or []:
    print("  -", r["vuelo"], "|", r["resultado"], "|", r["motivo"])
print("Resumen:", d.get("resumen"))'

echo; echo "Paso 6. Exporto CSV y Excel y te abro la carpeta…"
cd "$FINANZAS/nucleo" && uv run python -c '
import json, herramientas
d = json.loads(herramientas.exportar_millas.invoke({"programa": "aadvantage"}))
print("Archivos en:", d.get("carpeta"), "| Drive:", d.get("drive"))'
