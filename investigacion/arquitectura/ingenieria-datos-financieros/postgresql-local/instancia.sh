#!/bin/bash
# Instancia privada para macOS. Solo gestiona el clúster creado aquí.
set -euo pipefail
umask 077
export PATH="/Library/PostgreSQL/18/bin:/usr/bin:/bin"
unset PGHOST PGHOSTADDR PGPORT PGDATABASE PGUSER PGPASSWORD PGSERVICE PGSERVICEFILE PGOPTIONS PGDATA PGCONFIG
home="$HOME/Library/Application Support/IFCORE-619"
data="$home/pg18"
sock="$home/socket"
marker="$home/creado-por-ifcore-619"
cd "$HOME"
[[ ! -L "$home" && ! -L "$data" && ! -L "$sock" ]] || exit 2
if [[ ${1:-} == iniciar && ! -e "$home" ]]; then
  mkdir -m 700 "$home"
  mkdir -m 700 "$sock" "$home/copias"
  initdb -D "$data" --auth-local=peer --auth-host=reject --encoding=UTF8 --locale=C --no-instructions
  cat >> "$data/postgresql.conf" <<'CONF'
listen_addresses = ''
port = 56190
unix_socket_permissions = 0700
max_connections = 15
shared_buffers = '32MB'
timezone = 'UTC'
log_statement = 'none'
log_min_error_statement = 'panic'
log_parameter_max_length_on_error = 0
CONF
  printf "unix_socket_directories = '%s'\n" "$sock" >> "$data/postgresql.conf"
  printf 'IFCORE-619\n' > "$marker"
fi
[[ -O "$home" && -O "$marker" && -O "$data" && -O "$sock" && $(cat "$marker") == IFCORE-619 ]] || exit 3
case "${1:-}" in
  iniciar)
    if ! pg_ctl -D "$data" status >/dev/null; then
      pg_ctl -D "$data" -l "$home/servidor.log" -w start
    fi
    pg_isready -h "$sock" -p 56190 -d postgres ;;
  estado) pg_ctl -D "$data" status ;;
  detener) pg_ctl -D "$data" -m smart -w stop ;;
  *) echo 'Uso: bash instancia.sh iniciar|estado|detener' >&2; exit 2 ;;
esac
