"""Comprueba un paquete P1 ya normalizado sin insertar ni mostrar sus filas."""
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

from piloto import PILOTO, exigir, json_sql, modelo, sql, verificar


def control(datos, ambito):
    for campo in ("company", "org", "currency", "scale", "start", "end", "cutoff"):
        exigir(datos[campo] == ambito[campo], "Ámbito distinto")
    exigir(datos["environment"] == "desarrollo" and datos["version"] == "v1", "Entorno incorrecto")
    exigir(datetime.fromisoformat(datos["cutoff"]).tzinfo is not None, "Falta zona horaria")
    inicio, fin = (date.fromisoformat(datos[k]) for k in ("start", "end"))
    exigir(inicio <= fin, "Periodo inválido")
    for k in ("company", "org", "autorizacion", "responsable"):
        exigir(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._:-]{0,119}", ambito[k]), "Falta referencia")
    exigir(re.fullmatch("[A-Z]{3}", datos["currency"]) and type(datos["scale"]) is int
           and 0 <= datos["scale"] <= 4, "Moneda o escala inválida")
    for nombre in ("ERP", "DANIEL", "ADOBE"):
        fuente = datos["lots"][nombre]
        exigir(fuente["ref"] == ambito["fuentes"][nombre], "Referencia de fuente distinta")
        exigir(fuente["complete"] is True, "Cobertura incompleta")


def simular(datos, ambito):
    control(datos, ambito)
    verificar()
    exigir(sql(PILOTO, "select huella from piloto.version;") == modelo()[1], "Versión distinta")
    return _ensayar(PILOTO, datos)


def _ensayar(db, datos):
    # Las correspondencias solo existen durante la transacción de prueba.
    # Una secuencia de auditoría puede consumir números aun con rollback.
    resultado = sql(db, f"""begin;
       set local role ifc_propietario;
       create temporary table paquete on commit drop as select {json_sql(datos)} as j;
       insert into core.companies select j->>'company',j->>'org',null from paquete
         on conflict(company) do nothing;
       insert into core.currencies select j->>'currency',(j->>'scale')::smallint from paquete
         on conflict(currency) do nothing;
       select ingest.load_p1(j) from paquete;
       select code,case when defects>0 then 'revisar' else 'ok' end from quality.results,paquete
        where pub=(j->>'batch') and run_id='ingesta-v1' order by code;
       rollback;""")
    exigir(len(resultado.splitlines()) == 7, "Evaluación incompleta")
    return resultado


def leer(ruta):
    exigir(ruta.is_file() and not ruta.is_symlink() and ruta.stat().st_uid == os.getuid()
           and not ruta.stat().st_mode & 0o077, "Archivos privados requeridos")
    return ruta.read_bytes()


def main():
    ruta = Path.home() / "Documents/Finanzas/Gastos"
    if not all((ruta/f).exists() for f in ("alcance.json", "p1.json")):
        sys.exit("Sin paquete de corte. No se abrió una transacción financiera.")
    ambito = json.loads(leer(ruta/"alcance.json"))
    paquete = leer(ruta/"p1.json")
    exigir(hashlib.sha256(paquete).hexdigest() == ambito["sha256_p1"], "Huella distinta")
    print(simular(json.loads(paquete), ambito))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, RuntimeError, OSError, subprocess.SubprocessError):
        sys.exit("Prevalidación interrumpida. Revisar paquete, alcance y controles en el equipo local.")
