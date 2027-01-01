"""Censo estructural del libro maestro. Solo se conservan metadatos en el piloto."""
import argparse
from datetime import date, datetime
from pathlib import Path
import hashlib
import os
import re
import sys

from openpyxl import load_workbook
from piloto import PILOTO, exigir, modelo, sql, verificar

COLUMNAS = {1:"PIC",2:"Card",3:"Transaction Date",4:"Post Date",5:"Description",
            8:"Amount",12:"Vendor",15:"Notes",16:"Receipt",19:"PO#"}


def perfil(ruta):
    exigir(ruta.is_file() and not ruta.is_symlink(), "Falta el libro esperado")
    huella = hashlib.sha256(ruta.read_bytes()).hexdigest()
    libro = load_workbook(ruta, read_only=True, data_only=True, keep_links=False)
    try:
        hojas = len(libro.sheetnames)
        exigir(not any(re.search(r"missing[ _-]*receipt|recibos? pendientes?", h, re.I)
                       for h in libro.sheetnames), "Cambió el alcance. Revisar pestañas")
        hoja = libro["CC - Bank T"]
        cabecera = next(hoja.iter_rows(max_row=1, max_col=19, values_only=True))
        exigir(all(cabecera[k-1] == v for k, v in COLUMNAS.items()), "Revisar columnas")
        fechas = []
        for (valor,) in hoja.iter_rows(min_row=2, min_col=3, max_col=3, values_only=True):
            if isinstance(valor, datetime):
                valor = valor.date()
            if isinstance(valor, date):
                fechas.append(valor)
        exigir(fechas, "Sin fechas reconocidas")
    finally:
        libro.close()
    exigir(huella == hashlib.sha256(ruta.read_bytes()).hexdigest(), "Cambió el original")
    return huella, hojas, min(fechas).isoformat(), max(fechas).isoformat()


def main(ruta):
    verificar()
    exigir(sql(PILOTO, "select huella from piloto.version;") == modelo()[1], "Versión incorrecta")
    h, n, desde, hasta = perfil(ruta)
    # Solo huella calculada, entero e ISO generados localmente. Sin texto de celdas.
    resultado = sql(PILOTO, f"""begin;
      set local role ifc_propietario;
      create table if not exists piloto.perfil_maestro_v1(
        huella text primary key, registrado timestamptz not null default clock_timestamp(),
        actor text not null default session_user, hojas int not null check(hojas>0),
        primera_fecha date not null, ultima_fecha date not null check(ultima_fecha>=primera_fecha),
        clase text not null default 'maestro_trial' check(clase='maestro_trial')
      );
      do $$ begin
        if not exists(select from pg_trigger where tgrelid='piloto.perfil_maestro_v1'::regclass
                      and tgname='immutable') then
         create trigger immutable before update or delete on piloto.perfil_maestro_v1
          for each row execute function automation.deny_change();
        end if;
      end $$;
      with nuevas as (
        insert into piloto.perfil_maestro_v1(huella,hojas,primera_fecha,ultima_fecha)
        values ('{h}',{n},'{desde}','{hasta}') on conflict(huella) do nothing returning huella
      ) select count(*) from nuevas;
      select hojas,primera_fecha,ultima_fecha from piloto.perfil_maestro_v1 where huella='{h}';
      commit;""")
    alta, lectura = resultado.splitlines()
    exigir(lectura == f"{n}|{desde}|{hasta}", "Revisar la huella")
    print("Perfil registrado" if alta == "1" else "Perfil existente", lectura)


if __name__ == "__main__":
    lector = argparse.ArgumentParser(description=__doc__)
    lector.add_argument("libro", type=Path, help="Ruta privada del libro. No se guarda en el repositorio.")
    libro = lector.parse_args().libro
    os.umask(0o077)
    try:
        main(libro)
    except Exception as error:
        sys.exit("Perfil interrumpido. " + type(error).__name__)
