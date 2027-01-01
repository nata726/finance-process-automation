#!/bin/bash
# Instala el entorno del ensayo en una carpeta propia, fuera de la bóveda. No cambia nada del sistema.
set -euo pipefail
LAB="$(cd "$(dirname "$0")" && pwd -P)"; [ -f "$LAB/pyproject.toml" ] || LAB="$(cd "$LAB/../../agente" && pwd -P)"  # en el repositorio, las dependencias están en agente/
BASE="${HERMES_T4:-$HOME/hermes-ensayo-t4}"
VERSION=v1.0.4; COMMIT=3158e0779add50282a6fa69e16e4eb2a26a9a623
[ ! -e "$BASE/hermes-$VERSION" ] || { echo "Ya está instalado en $BASE"; exit 0; }
mkdir -p "$BASE/hogar" "$BASE/tmp"
git clone -q --depth 1 --branch "$VERSION" https://github.com/NousResearch/hermes-agent "$BASE/descarga"
[ "$(git -C "$BASE/descarga" rev-parse HEAD)" = "$COMMIT" ] || { echo "El código no es el de la versión revisada" >&2; exit 1; }
mv "$BASE/descarga" "$BASE/hermes-$VERSION"
UV="$(command -v uv)"
(cd "$BASE/hermes-$VERSION" && env -i HOME="$BASE/hogar" PATH="$(dirname "$UV"):/usr/bin:/bin" UV_NO_CONFIG=1 UV_CACHE_DIR="$BASE/cache-uv" \
  UV_PYTHON_INSTALL_DIR="$BASE/python" UV_MANAGED_PYTHON=1 uv sync --frozen --no-dev --python 3.14 --extra mcp ${EXTRA_HERMES:+--extra "$EXTRA_HERMES"})
(cd "$LAB" && UV_PROJECT_ENVIRONMENT="$BASE/entorno-nucleo" uv sync --frozen)
PLAYWRIGHT_BROWSERS_PATH="$BASE/navegadores" "$BASE/entorno-nucleo/bin/python" -m playwright install --only-shell chromium
echo "Listo. Prueba: $LAB/procesos/demo/finanzas.sh demo"
