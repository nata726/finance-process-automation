"""Consulta directa de una única compañía de prueba y carga contable aislada."""
import argparse
import os
import re
import sys
from datetime import date, datetime, timezone

from piloto import AQUI, exigir, json_sql, modelo, sql, verificar

DB = "ifcore_qb_desarrollo"


def preparar(realm):
    exigir(re.fullmatch(r"[0-9]{1,25}", realm), "Referencia inesperada")
    cuerpo, huella = modelo()
    if sql("postgres", f"select 1 from pg_database where datname='{DB}';") != "1":
        sql("postgres", f"create database {DB} owner ifc_propietario template template0;")
    exigir(sql(DB, "select pg_get_userbyid(datdba) from pg_database where datname=current_database();")
           == "ifc_propietario", "Destino inesperado")
    if sql(DB, "select to_regclass('piloto.version') is not null;") != "t":
        exigir(not sql(DB, "select 1 from pg_namespace where nspname !~ '^pg_' and nspname not in ('public','information_schema');"),
               "Base ajena")
        sql(DB, f"""begin;
            revoke all on database {DB} from public;
            revoke all on schema public from public;
            set local role ifc_propietario;
            alter default privileges revoke execute on functions from public;
            {cuerpo}
            insert into ingest.environment(name) values ('desarrollo');
            insert into piloto.version(huella) values ('{huella}');
            insert into core.companies values ('QB-DEMO','SIN-ERP-DEMO','{realm}');
            revoke all on schema piloto from ifc_documentos;
            grant usage on schema ingest to ifc_ingesta;
            grant execute on function ingest.load_qb(jsonb) to ifc_ingesta;
            commit;""")
    exigir(sql(DB, f"""select huella from piloto.version where
            (select name from ingest.environment)='desarrollo'
            and exists(select 1 from core.companies where company='QB-DEMO' and qb_realm='{realm}')
            and not has_function_privilege('ifc_ingesta','ingest.load_p1(jsonb)','execute');""")
           == huella, "Revisar versión y entorno")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--desde", type=date.fromisoformat, required=True)
    parser.add_argument("--hasta", type=date.fromisoformat, required=True)
    parser.add_argument("--lote", required=True)
    args = parser.parse_args()
    exigir(args.desde <= args.hasta and re.fullmatch(r"QB-DEV-[A-Za-z0-9_-]{1,70}", args.lote),
           "Fechas o referencia inválidas")
    verificar()
    sys.path[:0] = [str(AQUI.parents[3] / "agente"), str(AQUI.parent / "conectores-ingesta")]
    from integraciones.conectores.quickbooks_api import QuickBooks, conectadas
    from adaptadores import leer_qb

    ids = conectadas("desarrollo")
    exigir(len(ids) == 1, "Se necesita una única compañía en desarrollo")
    realm = next(iter(ids))
    preparar(realm)
    previamente = sql(DB, f"""select since_day,until_day from ingest.qb_snapshot
                                 where batch='{args.lote}';""")
    if previamente:
        exigir(previamente == f"{args.desde}|{args.hasta}", "Lote de otro periodo")
        print("Lote existente. Se omite la consulta a Intuit.")
    else:
        cliente = QuickBooks("desarrollo", realm)
        exigir(cliente.compania()["nombre"] == ids[realm], "La identidad requiere revisión")
        informe = leer_qb(cliente, args.desde.isoformat(), args.hasta.isoformat())
        # Intuit usa tipos de varias palabras. El contrato SQL acepta códigos sin espacios.
        for cuenta in informe["accounts"]:
            tipo = cuenta["type"]
            exigir(re.fullmatch(r"[A-Za-z0-9]+(?: [A-Za-z0-9]+)*", tipo), "Tipo de cuenta inesperado")
            cuenta["type"] = tipo.replace(" ", "_")
        mensaje = dict(informe, realm=realm, version="v1", environment="desarrollo",
                       batch=args.lote, company="QB-DEMO", evidence="API-" + args.lote,
                       observed=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        estado = sql(DB, f"""begin;
             set local role ifc_ingesta;
             select ingest.load_qb({json_sql(mensaje)});
             select ingest.load_qb({json_sql(mensaje)});
             commit;""")
        exigir(estado.splitlines() == ["contable", "repetido"], "Revisar resultado del lote")
        print("API de prueba leída. Segunda entrega reconocida sin duplicar.")
    salida = sql(DB, f"""set role ifc_lector;
        select catalog_size,count(*),sum(posted_count),total,bool_and(bank_pending is null)
        from reporting.vw_qb_posted_snapshot where batch='{args.lote}'
        group by catalog_size,total;""")
    catalogo, cuentas, suma, total, sin_banco = salida.split("|")
    exigir(suma == total and sin_banco == "t", "Control contable fallido")
    print("Catálogo", catalogo, "candidatas", cuentas, "filas del mayor", total, "banco sin medir")


if __name__ == "__main__":
    os.umask(0o077)
    try:
        main()
    except Exception as error:
        sys.exit("Carga interrumpida. Revisar conexión y lote local. " + type(error).__name__)
