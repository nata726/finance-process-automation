#!/bin/bash
# Instala el agente en ~/AgenteFinanzas, con un caso ficticio. Se puede repetir: actualiza el programa y conserva los datos.
#   ./instalar-local.sh              instala o actualiza
#   ./instalar-local.sh desinstalar  quita el programa y el arranque; conserva caso/ y bandeja/
set -euo pipefail
LAB="$(cd "$(dirname "$0")" && pwd -P)"; DEST="${AGENTE_FINANZAS:-$HOME/AgenteFinanzas}"
if [ "${1:-}" = desinstalar ]; then
  [ -x "$DEST/finanzas" ] || { echo "No está instalado en $DEST"; exit 1; }
  "$DEST/finanzas" apagar; "$DEST/finanzas" desconectar-correo
  rm -rf "$DEST/programa" "$DEST/motor" "$DEST/navegador" "$DEST/finanzas" "$DEST/.avisado"
  echo "Desinstalado. Tus datos siguen en $DEST/caso y $DEST/bandeja"; exit 0
fi
for falta in git uv; do command -v "$falta" >/dev/null || { echo "Falta instalar $falta" >&2; exit 1; }; done
ENCENDIDO=""
if [ -x "$DEST/finanzas" ] && "$DEST/finanzas" estado 2>/dev/null | grep -q '^Encendido'; then ENCENDIDO=si; "$DEST/finanzas" apagar; fi
[ ${#DEST} -le 50 ] || { echo "La carpeta tiene una ruta demasiado larga: el motor no podría encenderse" >&2; exit 1; }
umask 077
mkdir -p "$DEST/bandeja" "$DEST/motor"
echo "1/4 Programa"
rm -rf "$DEST/programa.nuevo"; mkdir "$DEST/programa.nuevo"
# Primero lo común, que vive en agente/, y encima este ciclo: instalado queda todo en una sola carpeta.
for origen in "$LAB/../../agente" "$LAB"; do
  (cd "$origen" && { git ls-files -z --cached --others --exclude-standard . 2>/dev/null || find . -type f -print0; } \
    | tar --null -T - -cf -) | tar -xf - -C "$DEST/programa.nuevo"
done
rm -rf "$DEST/programa"; mv "$DEST/programa.nuevo" "$DEST/programa"
echo "2/4 Motor (la primera vez descarga cerca de 1 GB)"
HERMES_T4="$DEST/motor" "$DEST/programa/instalar.sh" >/dev/null
(cd "$DEST/programa" && UV_PROJECT_ENVIRONMENT="$DEST/motor/entorno-nucleo" uv sync -q --frozen --no-dev)
echo "3/4 Caso ficticio"
PY="$DEST/motor/entorno-nucleo/bin/python"; export PYTHONDONTWRITEBYTECODE=1
if [ ! -e "$DEST/caso" ]; then
  "$PY" "$DEST/programa/comun/caso_llc.py" "$DEST/caso" --vacio >/dev/null
  "$PY" - "$DEST" <<'PY'
import json, sys
from datetime import date, timedelta
from pathlib import Path
base = Path(sys.argv[1])
sys.path[:0] = [str(base / "programa" / c) for c in ("comun", "procesos", "integraciones/conectores")]
from caso_llc import extractos
politica = json.loads((base / "programa/conductores/politica.json").read_text(encoding="utf-8"))
politica["version"] = "local-ficticia-1"
politica["fuentes"].update(servidor_de_correo="mx.google.com", portal=False)
(base / "caso/politica-ciclo.json").write_text(json.dumps(politica, ensure_ascii=False, indent=2), encoding="utf-8")
fichas = json.loads((base / "programa/integraciones/conectores/accesos.ejemplo.json").read_text(encoding="utf-8"))
for f in fichas:
    f["vence"] = (date.today() + timedelta(days=90)).isoformat()
(base / "caso/accesos.json").write_text(json.dumps(fichas, ensure_ascii=False, indent=2), encoding="utf-8")
for cuenta, texto in extractos(date.today()).items():
    (base / f"bandeja/Ejemplo_{cuenta}.csv").write_text(texto, encoding="utf-8")
PY
fi
echo "4/4 Orden «finanzas»"
cat > "$DEST/finanzas" <<SH
#!/bin/bash
${AGENTE_FINANZAS:+export AGENTE_FINANZAS="$DEST"}
export PYTHONDONTWRITEBYTECODE=1
exec "$PY" "$DEST/programa/finanzas_local.py" "\$@"
SH
chmod 700 "$DEST/finanzas"
[ -z "$ENCENDIDO" ] || "$DEST/finanzas" encender
"$DEST/finanzas" revisar || true
echo; echo "Instalado. Empieza con: $DEST/finanzas ahora"
