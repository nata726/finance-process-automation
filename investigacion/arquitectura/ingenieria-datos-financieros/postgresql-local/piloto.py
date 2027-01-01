"""Administración exclusiva de la instancia de instancia.sh. Sin conexiones externas."""
import argparse
import base64
import hashlib
import json
import os
import re
import sqlite3
import subprocess
import sys
import uuid
from contextlib import closing
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CASA = Path.home() / "Library/Application Support/IFCORE-619"
BIN = Path("/Library/PostgreSQL/18/bin")
PILOTO, DEMO = "ifcore_piloto", "ifcore_pruebas"
ROLES = ("ifc_propietario", "ifc_documentos", "ifc_lector", "ifc_revision", "ifc_ingesta")
ARCHIVOS = ("base-central/sql/01-modelo.sql", "base-central/sql/02-control.sql",
            "conectores-ingesta/sql/01-ingesta.sql")


def exigir(ok, motivo):
    if not ok:
        raise RuntimeError(motivo)


def ejecutar(programa, db, args, entrada=""):
    env = {"HOME": str(Path.home()), "PATH": "/usr/bin:/bin", "LC_ALL": "C",
           "PGCLIENTENCODING": "UTF8", "PGCONNECT_TIMEOUT": "4",
           "PGOPTIONS": "-c lock_timeout=5000 -c statement_timeout=60000"}
    cmd = [str(BIN / programa), "-h", str(CASA / "socket"), "-p", "56190", "-w", "-d", db, *args]
    return subprocess.run(cmd, input=entrada, env=env, text=True, capture_output=True,
                          check=True, timeout=100).stdout.strip()


def sql(db, texto):
    return ejecutar("psql", db, ["-X", "-qAt", "-v", "ON_ERROR_STOP=1", "-f", "-"], texto)


def verificar():
    for p in (CASA, CASA / "socket", CASA / "pg18", CASA / "copias"):
        exigir(not p.is_symlink() and p.stat().st_uid == os.getuid() and not p.stat().st_mode & 0o077,
               "Directorio del piloto no privado")
    exigir((CASA / "creado-por-ifcore-619").read_text().strip() == "IFCORE-619", "Falta marcador")
    salida = sql("postgres", """select current_setting('data_directory')
        where current_setting('listen_addresses')='' and inet_server_addr() is null
        and current_setting('server_version_num')::int between 180000 and 189999;""")
    exigir(salida == str(CASA / "pg18"), "Destino distinto del piloto")


def modelo():
    textos = []
    for archivo in ARCHIVOS:
        original = (AQUI.parent / archivo).read_text()
        cuerpo, n = re.subn(r"(?m)^(begin|commit);[ \t]*$", "", original)
        exigir(n == 2, "Revisar cambio de transacciones en SQL")
        textos.append(cuerpo)
    textos.append((AQUI / "01-piloto.sql").read_text())
    textos.append((AQUI / "control_adobe.sql").read_text())
    return "\n".join(textos[:-1]), hashlib.sha256("\n".join(textos).encode()).hexdigest()


def instalar():
    cuerpo, huella = modelo()
    roles = "\n".join(f"""do $$ begin
      if not exists(select 1 from pg_roles where rolname='{r}') then create role {r} nologin;
      elsif exists(select 1 from pg_roles where rolname='{r}' and
       (rolcanlogin or rolsuper or rolcreaterole or rolcreatedb or rolreplication or rolbypassrls))
       then raise exception 'Rol inesperado'; end if; end $$;""" for r in ROLES)
    sql("postgres", "begin;\n" + roles + "\ncommit;")
    for db, entorno in [(DEMO, "demo"), (PILOTO, "desarrollo")]:
        if sql("postgres", f"select 1 from pg_database where datname='{db}';") != "1":
            sql("postgres", f"create database {db} owner ifc_propietario template template0;")
        if sql(db, "select to_regclass('piloto.version') is not null;") == "t":
            exigir(sql(db, "select huella from piloto.version;") == huella, "Cambió el esquema, requiere migración")
            exigir(sql(db, "select name from ingest.environment;") == entorno, "Ambiente incorrecto")
            print(db, "ya instalado")
            continue
        permisos = ""
        if db == DEMO:
            permisos = """grant usage on schema ingest to ifc_ingesta;
            grant execute on function ingest.load_p1(jsonb),ingest.load_qb(jsonb) to ifc_ingesta;
            insert into core.companies values ('A','ORG-A','REALM-A');
            insert into core.currencies values ('USD',2);"""
        sql(db, f"""begin;
          revoke all on database {db} from public;
          revoke all on schema public from public;
          set local role ifc_propietario;
          alter default privileges revoke execute on functions from public;
          {cuerpo}
          insert into ingest.environment(name) values ('{entorno}');
          insert into piloto.version(huella) values ('{huella}');
          {permisos}
          commit;""")
        print(db, "instalado")


def json_sql(obj):
    # Literal de alfabeto cerrado, sin parámetros sensibles en los argumentos de proceso.
    b = base64.b64encode(json.dumps(obj, allow_nan=False).encode()).decode("ascii")
    return f"convert_from(decode('{b}','base64'),'UTF8')::jsonb"


def extraer():
    ruta = Path.home() / "Documents/Finanzas/Facturas/facturas.sqlite"
    exigir(ruta.is_file() and not ruta.is_symlink(), "Registro local no disponible")
    with closing(sqlite3.connect(ruta.as_uri()+"?mode=ro", uri=True, timeout=4)) as origen:
        origen.row_factory = sqlite3.Row
        origen.executescript("pragma query_only=on; pragma trusted_schema=off; begin;")
        filas = [dict(r) for r in origen.execute((AQUI / "control_adobe.sql").read_text())]
        for fila in filas:
            n, unicas = origen.execute("""select count(*),count(distinct clave) from facturas
              where proveedor='adobe' and substr(fecha,1,7)=?""", (fila["mes"][:7],)).fetchone()
            exigir(n == unicas == fila["facturas"], "Cobertura o unicidad inválida")
        exigir(len(filas) == 2, "Falta un mes. No interpretar como cero")
        return filas


def cargar(db, lote, obtener):
    exigir(re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", lote), "Lote inválido")
    op = str(uuid.uuid4())
    prefijo = "set role ifc_documentos; "
    def marcar(estado):
        sql(db, prefijo + f"select piloto.marcar('{op}','{lote}','{estado}');")
    marcar("inicio")
    try:
        datos = obtener()
        salida = sql(db, prefijo + f"select piloto.cargar('{op}','{lote}',{json_sql(datos)});")
    except Exception:
        # Si se perdió la respuesta tras confirmar, el índice impide dos desenlaces.
        marcar("rechazado")
        raise
    leido = sql(db, f"""set role ifc_lector;
      select jsonb_agg(to_jsonb(v)-'lote'-'recibida'-'sin_par_entregado'-'coincide_recuento' order by mes)
      from reporting.vw_control_adobe v where lote='{lote}';""")
    exigir(json.loads(leido) == datos, "Fallo de lectura posterior. Verificar lote antes de reintentar")
    return salida


def estado():
    print(sql(PILOTO, """set role ifc_lector;
      select lote,mes,facturas,recibos,pares,sin_par_entregado,coincide_recuento
      from reporting.vw_control_adobe order by recibida,mes;
      reset role; set role ifc_revision;
      select resultado,count(*) from piloto.intento group by 1 order by 1;"""))


def instantanea(db):
    perfil = ""
    if sql(db, "select to_regclass('piloto.perfil_maestro_v1') is not null;") == "t":
        perfil = sql(db, "select row_to_json(p) from piloto.perfil_maestro_v1 p order by huella;")
    excel = []
    if sql(db, "select to_regclass('excel.version') is not null;") == "t":
        for tabla in ("version", "libros", "hojas", "columnas", "dependencias", "errores",
                      "apuntes", "clasificacion", "auxiliares", "enlaces"):
            # Una huella por tabla. El contenido de las filas no sale del servidor.
            excel.append(sql(db, f"""select count(*),encode(sha256(convert_to(
                coalesce(string_agg(firma,'' order by firma),''),'UTF8')),'hex')
                from (select encode(sha256(convert_to(to_jsonb(t)::text,'UTF8')),'hex')
                      as firma from excel.{tabla} t) firmas;"""))
    return perfil, excel, sql(db, """select huella from piloto.version;
       select row_to_json(v) from reporting.vw_control_adobe v order by lote,mes;
       select row_to_json(c) from piloto.captura c order by lote;
       select row_to_json(i) from piloto.intento i order by id;
       select count(*) from automation.publications;
       select count(*) from ingest.intakes;""")


def respaldo():
    sufijo = uuid.uuid4().hex
    ensayo = "ifc_restauracion_" + sufijo
    destino = CASA / "copias" / (sufijo + ".dump")
    antes = instantanea(PILOTO)
    ejecutar("pg_dump", PILOTO, ["-Fc", "-f", str(destino)])
    sql("postgres", f"create database {ensayo} owner ifc_propietario template template0;")
    # Solo la base transitoria recién creada en este proceso.
    try:
        sql("postgres", f"revoke all on database {ensayo} from public;")
        ejecutar("pg_restore", ensayo, ["--single-transaction", "--exit-on-error", str(destino)])
        exigir(antes == instantanea(ensayo), "La restauración no reproduce el control")
        print("Copia restaurada y contrastada", destino.name)
    finally:
        sql("postgres", f"drop database {ensayo};")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("accion", choices=["instalar", "verificar", "adobe", "estado", "respaldo"])
    parser.add_argument("--lote", default="adobe-202611-202612-r1")
    args = parser.parse_args()
    os.umask(0o077)
    verificar()
    if args.accion == "instalar":
        instalar()
        return
    for db in [DEMO, PILOTO]:
        exigir(sql(db, "select huella from piloto.version;") == modelo()[1], "Versión distinta")
    if args.accion == "adobe":
        print(cargar(PILOTO, args.lote, extraer))
    elif args.accion == "estado":
        estado()
    elif args.accion == "respaldo":
        respaldo()
    else:
        print("Instancia y versiones comprobadas")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        print("Fallo PostgreSQL. Revisar localmente el paso. Código", e.returncode, file=sys.stderr)
        sys.exit(1)
    except (OSError, sqlite3.Error, subprocess.TimeoutExpired):
        sys.exit("Origen, directorio o servidor no disponible. Revisar localmente.")
