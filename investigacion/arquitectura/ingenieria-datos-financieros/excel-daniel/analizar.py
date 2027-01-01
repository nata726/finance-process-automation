"""Excel del Project Manager. Inspección de estructura sin copiar transacciones ni fórmulas."""
import argparse
import csv
import hashlib
from collections import Counter
from pathlib import Path
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'postgresql-local'))
from perfil_libro import perfil, load_workbook
from piloto import DEMO, PILOTO, exigir, json_sql, modelo, sql, verificar

CC, CH = 'CC - Bank T', 'ChK - Bank Transactions'
# Orden físico. Los valores se mantienen en la fuente protegida.
CAMPOS = {
    CC: ('pic_ref tarjeta_ref operacion contabilizacion descripcion_ref categoria_banco tipo '
         'importe tipo2 categoria subcategoria proveedor_ref pais descripcion3_ref notas_ref '
         'receipt activo codigo_pu pedido accion puntos').split(),
    CH: ('pic_ref tarjeta_ref detalle_ref contabilizacion descripcion_ref importe tipo saldo '
         'tipo2 categoria subcategoria proveedor_ref descripcion3_ref notas_ref lugar pedido').split()
}
AUX = 'mpo proyecto ciudad fila_mpo otros mes cuenta'.split()
CLAS = set('tipo2 categoria subcategoria proveedor_ref pais descripcion3_ref notas_ref receipt '
           'activo codigo_pu pedido accion puntos lugar'.split())
for hoja in CAMPOS:
    CAMPOS[hoja] += AUX if hoja == CC else AUX[4:] + AUX[:4]


def filas(carpeta, nombre):
    with (carpeta / nombre).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def control_mes(libro, hoja):
    from datetime import date
    from decimal import Decimal
    from openpyxl.utils.datetime import from_excel
    importe, fecha, cache = (7,2,26) if hoja == CC else (5,3,17)
    control = Counter()
    for fila in libro[hoja].iter_rows(min_row=2, max_col=cache+1, values_only=True):
        if type(fila[importe]) not in (int, float, Decimal):
            if fila[importe] is not None:
                control['importe_no_numerico'] += 1
            continue
        control['con_importe'] += 1
        dia, mes = fila[fecha], fila[cache]
        if type(mes) in (int, float) and 1 <= mes < 2958466:
            mes = from_excel(mes, libro.epoch)
        if not isinstance(dia, date) or not isinstance(fila[3], date):
            control['fecha_invalida'] += 1
        elif not isinstance(mes, date):
            control['mes_sin_fecha'] += 1
        elif (dia.year,dia.month,1) != (mes.year,mes.month,mes.day):
            control['revisar_mes'] += 1
        else:
            control['mes_coincidente'] += 1
        if hoja == CC and isinstance(dia,date) and isinstance(fila[3],date):
            if (dia.year,dia.month) != (fila[3].year,fila[3].month):
                control['operacion_y_posteo_en_meses_distintos'] += 1
    print(hoja, dict(control))


def inspeccion(ruta, carpeta):
    huella, n, _, _ = perfil(ruta)
    inventario = filas(carpeta, '01-inventario-hojas.csv')
    nombres = [i['hoja'] for i in inventario]
    dic = filas(carpeta, '02-diccionario-y-destinos.csv')
    exigir(len(nombres) == n == 20 and len(dic) == 51, 'Revisar el contrato del libro')
    libro = load_workbook(ruta, read_only=True, data_only=False, keep_links=False)
    try:
        exigir(libro.sheetnames == nombres, 'Cambió el orden de las hojas')
        for hoja, campos in CAMPOS.items():
            titulos = next(libro[hoja].iter_rows(max_row=1, max_col=len(campos), values_only=True))
            exigir(list(titulos) == [c['encabezado'] for c in dic if c['hoja'] == hoja],
                   'Revisar encabezados')
    finally:
        libro.close()
    cache = load_workbook(ruta, read_only=True, data_only=True, keep_links=False)
    try:
        for hoja in CAMPOS:
            control_mes(cache, hoja)
    finally:
        cache.close()
    hojas, columnas, errores = [], [], []
    aristas, formulas = Counter(), Counter()
    refs = re.compile(r"'((?:[^']|'')+)'!|(?<![\w.\]])([\w.]+)!")
    with ZipFile(ruta) as z:
        rutas = {x.get('Id'): posixpath.normpath(posixpath.join('xl', x.get('Target'))).lstrip('/')
                 for x in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
        tabs = ET.fromstring(z.read('xl/workbook.xml')).find('{*}sheets')
        for idx, (tab, inv) in enumerate(zip(tabs, inventario, strict=True), 1):
            nombre = inv['hoja']
            rid = next(v for k,v in tab.attrib.items() if k.endswith('}id'))
            raiz = ET.fromstring(z.read(rutas[rid]))
            rango = raiz.find('{*}dimension').get('ref')
            celdas = raiz.findall('./{*}sheetData/{*}row/{*}c')
            total = 0
            for celda in celdas:
                addr = celda.get('r')
                f = celda.find('{*}f')
                if f is not None:
                    total += 1
                    formulas[nombre, addr.rstrip('0123456789')] += 1
                    # Una fórmula explícita cuenta una vez por hoja referenciada.
                    expr = re.sub(r'"(?:[^"]|"")*"', '', f.text or '')
                    for dest in {(x or y).replace("''","'") for x,y in refs.findall(expr)}:
                        if dest in nombres and dest != nombre:
                            aristas[nombre, dest] += 1
                if celda.get('t') == 'e':
                    errores.append(dict(hoja=nombre, celda=addr, error=celda.findtext('{*}v'),
                                        formula=f is not None))
            exigir((rango,len(celdas),total) == (inv['rango_declarado'],
                    int(inv['celdas_serializadas']), int(inv['formulas'])), 'Cambió el inventario')
            hojas.append(dict(hoja=nombre, orden=idx, rango=rango, celdas=len(celdas), formulas=total))
    prev = {(x['hoja'],x['celda'],x['error_guardado'],x['tiene_formula'])
            for x in filas(carpeta, '06-errores-guardados.csv')}
    exigir(prev == {(x['hoja'],x['celda'],x['error'],str(x['formula'])) for x in errores},
           'Cambió el mapa de errores')
    for nombre, campos in CAMPOS.items():
        for pos, (col, campo) in enumerate(zip([x for x in dic if x['hoja']==nombre], campos,
                                               strict=True),1):
            letra = chr(64+pos) if pos <= 26 else 'A'+chr(38+pos)
            nf = formulas[nombre,letra]
            exigir(letra == col['columna'] and nf == int(col['celdas_formula']), 'Cambió una columna')
            tabla = 'auxiliares' if campo in AUX else 'clasificacion' if campo in CLAS else 'apuntes'
            columnas.append(dict(hoja=nombre, letra=letra, orden=pos, titulo=col['encabezado'],
                                 tabla=tabla, campo=campo, formulas=nf))
    antes = {(a['origen'],a['depende_de']):int(a['formulas_explicitas_con_referencia'])
             for a in filas(carpeta, '04-dependencias.csv')}
    exigir(antes == aristas, 'Revisar dependencias explícitas')
    dependencias = [dict(origen=o, destino=d, formulas=f) for (o,d),f in sorted(aristas.items())]
    exigir(hashlib.sha256(ruta.read_bytes()).hexdigest() == huella, 'Cambió el original')
    print('Hojas, columnas, fórmulas, auxiliares, errores, dependencias:', n, len(columnas),
          sum(h['formulas'] for h in hojas), sum(c['formulas'] for c in columnas),
          len(errores), len(dependencias))
    return dict(huella=huella, hojas=hojas, columnas=columnas, errores=errores,
                dependencias=dependencias)


def preparar(db, datos=None):
    entorno = {DEMO:'demo', PILOTO:'desarrollo'}[db]
    exigir((datos is None) == (db == DEMO), 'Carga fuera de alcance')
    verificar()
    exigir(sql(db,'select huella from piloto.version;') == modelo()[1]
           and sql(db,'select name from ingest.environment;') == entorno, 'Revisar piloto')
    ddl = (HERE / '01-modelo.sql').read_text()
    version = hashlib.sha256(ddl.encode()).hexdigest()
    inicio = rf"""begin;
    set local role ifc_propietario;
    select pg_advisory_xact_lock(619, 11);
    do $$ begin
      if to_regnamespace('excel') is not null and to_regclass('excel.version') is null
      then raise exception 'Esquema desconocido'; end if;
    end $$;
    select to_regnamespace('excel') is null as instalar \gset
    \if :instalar
    {ddl}
    insert into excel.version(huella) values('{version}');
    \endif
    do $$ begin
     if (select huella from excel.version) is distinct from '{version}'
     then raise exception 'Se requiere migración'; end if;
    end $$;
    """
    if db == DEMO:
        prueba = (HERE / '02-pruebas.sql').read_text()
        sql(db, inicio + prueba + '\nrollback;')
        print('Pruebas en demo correctas. Transacción revertida.')
        return
    carga = f"""create temporary table entrada on commit drop as
        select {json_sql(datos)} as j;
    do $$ declare h text; begin
      select j->>'huella' into strict h from entrada;
      if not exists(select from piloto.perfil_maestro_v1 where huella=h and hojas=20)
      then raise exception 'No corresponde al perfil registrado'; end if;
      if not exists(select from excel.libros where huella=h) then
        insert into excel.libros(huella) values(h);
        {''.join(f"""insert into excel.{tabla}
        select r.* from entrada, lateral jsonb_populate_recordset(null::excel.{tabla},
           (select jsonb_agg(x || jsonb_build_object('huella',h))
            from jsonb_array_elements(j->'{tabla}') x)) r;
        """ for tabla in ('hojas','columnas','errores','dependencias'))}
      end if;
      if exists(select from excel.columnas c where c.huella=h and not exists(
        select from information_schema.columns i where i.table_schema='excel'
          and i.table_name=c.tabla and i.column_name=c.campo))
      then raise exception 'Falta destino relacional'; end if;
    end $$;
    """
    for tabla in ('hojas','columnas','errores','dependencias'):
        carga += f"""do $$ begin
         if exists(with a as (select x from entrada,jsonb_array_elements(j->'{tabla}') x),
           b as (select to_jsonb(t)-'huella' x from excel.{tabla} t,entrada where t.huella=(j->>'huella'))
           (select * from a except all select * from b) union all
           (select * from b except all select * from a))
         then raise exception 'Descuadre en {tabla}'; end if; end $$;
        """
    print('Libros, hojas, columnas, dependencias, errores y apuntes del libro:',
          sql(db, inicio + carga + """select count(distinct huella),
             (select count(*) from excel.hojas where huella=(j->>'huella')),
             (select count(*) from excel.columnas where huella=(j->>'huella')),
             (select count(*) from excel.dependencias where huella=(j->>'huella')),
             (select count(*) from excel.errores where huella=(j->>'huella')),
             (select count(*) from excel.apuntes where huella=(j->>'huella'))
             from entrada,excel.libros where huella=(j->>'huella') group by j;
             commit;"""))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('modo', choices=['leer','probar','registrar'])
    parser.add_argument('--libro', type=Path, help='Ruta privada del libro')
    parser.add_argument('--inventario', type=Path, help='Carpeta privada con el inventario previo')
    opciones = parser.parse_args()
    modo = opciones.modo
    if modo != 'probar' and not (opciones.libro and opciones.inventario):
        parser.error('leer y registrar necesitan --libro y --inventario')
    if modo == 'probar':
        preparar(DEMO)
    else:
        datos = inspeccion(opciones.libro, opciones.inventario)
        if modo == 'registrar':
            preparar(DEMO)
            preparar(PILOTO, datos)
