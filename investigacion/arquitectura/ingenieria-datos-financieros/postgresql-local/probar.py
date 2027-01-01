"""Ensayo de integración. Los únicos INSERT de prueba van a ifcore_pruebas."""
from piloto import (AQUI, DEMO, PILOTO, cargar, exigir, instalar, json_sql, sql, verificar)
from prevalidar import control, _ensayar
import json
import subprocess
import sys
import uuid


def denegado(db, consulta):
    try:
        sql(db, "\\set VERBOSITY sqlstate\nbegin;\n" + consulta + "\nrollback;")
    except subprocess.CalledProcessError as error:
        exigir("42501" in error.stderr, "Error distinto de permiso denegado")
    else:
        raise RuntimeError("Permiso excesivo")


def main():
    verificar()
    instalar()
    for db in (DEMO, PILOTO):
        denegado(db, "set role ifc_lector; select * from raw.records;")
        denegado(db, "set role ifc_documentos; select * from piloto.adobe;")
        denegado(db, "set role ifc_revision; insert into automation.seals(pub,run_id) values('X','Y');")
        denegado(db, "set role ifc_ingesta; insert into finance.transactions values('X','Y');")
    denegado(PILOTO, "set role ifc_ingesta; select ingest.load_p1('{}');")
    denegado(PILOTO, "set role ifc_ingesta; select ingest.load_qb('{}');")
    ejemplo = AQUI.parent / "conectores-ingesta/pruebas/ejemplo.py"
    repo = AQUI.parents[3] if len(sys.argv) == 1 else sys.argv[1]
    muestra = json.loads(subprocess.check_output([sys.executable, "-B", str(ejemplo), str(repo)]))
    p1 = muestra["p1"]
    ambito = {k: p1[k] for k in ("company", "org", "currency", "scale", "start", "end", "cutoff")}
    ambito.update(autorizacion="demo", responsable="demo", fuentes={k:v["ref"] for k,v in p1["lots"].items()})
    control(dict(p1, environment="desarrollo"), ambito)
    try:
        control(dict(p1, environment="desarrollo", org="OTRA"), ambito)
    except RuntimeError:
        pass
    else:
        raise RuntimeError("Se admitió otra organización")
    exigir(_ensayar(DEMO, p1).endswith("Q06|revisar"), "Prevalidación financiera")
    # Solo datos sintéticos. Esta transacción no deja cortes al finalizar.
    salida = sql(DEMO, f"""begin;
       set local role ifc_ingesta;
       select ingest.load_p1({json_sql(muestra['p1'])});
       select ingest.load_p1({json_sql(muestra['p1'])});
       select ingest.load_qb({json_sql(muestra['qb'])});
       reset role;
       set local role ifc_revision;
       select code from quality.results where defects>0;
       reset role;
       set local role ifc_lector;
       select count(*) from reporting.vw_by_holder;
       rollback;""")
    exigir(salida.splitlines() == ["candidato","repetido","contable","Q06","0"], "Control financiero")
    datos = [dict(mes=m, facturas=2, recibos=1, facturas_entregadas=1, recibos_entregados=1,
                  pares=1, cuentas_con_par_completo=1, cuentas_segun_entregas=1)
             for m in ["2026-11-01","2026-12-01"]]
    etiqueta = "ensayo-" + uuid.uuid4().hex
    exigir(cargar(DEMO, etiqueta, lambda: datos) == "nuevo", "Inserción inicial")
    exigir(cargar(DEMO, etiqueta, lambda: datos) == "repetido", "Reenvío")
    for lote, filas in [(etiqueta, [dict(datos[0], facturas=3), datos[1]]),
                        (etiqueta+"x", [datos[0], dict(datos[1], pares=3)])]:
        try:
            cargar(DEMO, lote, lambda filas=filas: filas)
        except subprocess.CalledProcessError:
            pass
        else:
            raise RuntimeError("Debería rechazar el lote")
    exigir(sql(DEMO, f"""select count(*) from piloto.adobe where lote like '{etiqueta}%';
       select count(*) from piloto.intento where lote like '{etiqueta}%' and resultado='rechazado';""")
       == "2\n2", "Rechazo incompleto o sin traza")
    print("OK · permisos, P1, QB, Q06, carga, repetición, rechazo y atomicidad")


if __name__ == "__main__":
    main()
