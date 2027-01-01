"""Ayudas para probar en Excel la vista de Adobe. No entra a cuentas ni cambia el registro.

  python procesos/analitica/adobe_excel.py consultas --salida CARPETA         deja las consultas listas para pegar
  python procesos/analitica/adobe_excel.py libro --salida CARPETA             crea el libro con las consultas adentro
  python procesos/analitica/adobe_excel.py ensayo 1 --salida CARPETA          publica un corte inventado (después, el 2)
  python procesos/analitica/adobe_excel.py comprobar LIBRO --salida CARPETA   compara el libro guardado con el corte
"""

import argparse
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

import openpyxl

sys.path[:0] = [r for r in (str(Path(__file__).resolve().parents[1]),) if r not in sys.path]

from analitica import libro_powerquery  # noqa: E402
from analitica.adobe_csv import ControlError, normalize, publish, publish_accounts, read_csv  # noqa: E402

INVENTADAS = (("demo-1", "na…@ejemplo.test", "2026-11-05", "12.50"), ("demo-2", "ot…@ejemplo.test", "2026-12-05", "20.00"),
              ("demo-3", "na…@ejemplo.test", "2026-12-05", "12.50"))
COLUMNAS = ("mes", "moneda", "Facturas", "Facturacion")
ENLACES = ("Con enlace registrado", "Sin enlace registrado")


def consultas(salida):
    """Las consultas con las rutas ya puestas. El nombre de cada archivo es el que debe tener la consulta."""
    salida = Path(salida).resolve()
    carpeta = salida / "consultas"
    carpeta.mkdir(parents=True, exist_ok=True)
    for consulta in sorted((Path(__file__).parent / "powerquery").glob("*.pq")):
        texto = consulta.read_text(encoding="utf-8")
        for parametro, archivo in (("pRutaAdobe", "actual.csv"), ("pRutaCuentas", "cuentas.csv")):
            ruta = str(salida / archivo).replace('"', '""')
            texto = texto.replace(f"File.Contents({parametro})", f'File.Contents("{ruta}")')
        lineas = [x for x in texto.splitlines() if not x.startswith("//")]
        (carpeta / f"{consulta.stem}.txt").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return carpeta


def libro_con_consultas(salida):
    """Un libro nuevo con las cinco consultas adentro. Sale vacío: los datos los trae Excel al actualizar."""
    ruta = Path(salida).resolve() / "Adobe en Excel.xlsx"
    if ruta.exists():
        raise ControlError("ya existe «Adobe en Excel.xlsx»; hay que moverlo antes de crear otro")
    textos = {a.stem: a.read_text(encoding="utf-8") for a in sorted(consultas(salida).glob("*.txt"))}
    hojas = [("Por mes", "04_ReporteMensual", (*COLUMNAS, *ENLACES)),
             ("Por cuenta", "04_ReportePorCuenta", ("cuenta", *COLUMNAS[1:], *ENLACES)),
             ("Controles", "05_Controles", ("Indicador", "Valor"))]
    ruta.write_bytes(libro_powerquery.crear(textos, hojas))
    return ruta


formulas_del_libro = libro_powerquery.formulas


def ensayo(salida, numero):
    """El corte 2 trae las facturas del 1 y una nueva. Solo datos inventados, en una carpeta aparte."""
    filas = [dict(proveedor="adobe", clave=n, cuenta=cuenta, numero=n, fecha=fecha, desde=fecha, hasta=fecha,
                  moneda="USD", total=total, archivo=f"{n}.pdf", bajada="2026-12-28T12:00:00+00:00", enlace="", cargo="",
                  validacion="consistente") for n, cuenta, fecha, total in INVENTADAS[:numero + 1]]
    hecho = publish(normalize(filas, lambda _: "a" * 64), Path(salida))
    publish_accounts([f["cuenta"] for f in filas], Path(salida))
    return hecho


def por_mes(salida):
    """Lo que debe mostrar 04_ReporteMensual: mes, moneda, facturas y total."""
    grupos = defaultdict(lambda: [0, Decimal(0)])
    for fila in read_csv(Path(salida) / "actual.csv"):
        grupo = grupos[fila["mes"], fila["moneda"]]
        grupo[0] += 1
        grupo[1] += Decimal(fila["importe"])
    return [[mes, moneda, n, total] for (mes, moneda), (n, total) in sorted(grupos.items())]


def _tabla(libro):
    wb = openpyxl.load_workbook(libro, read_only=True, data_only=True)
    try:
        for hoja in wb:
            lugar, filas = None, []
            for fila in hoja.iter_rows(values_only=True):
                if lugar is None:
                    if set(COLUMNAS) <= set(fila):
                        lugar = [fila.index(c) for c in COLUMNAS]
                elif fila[lugar[0]] is None:
                    break
                else:
                    filas.append([fila[i] for i in lugar])
            if lugar is not None:
                return filas
    finally:
        wb.close()
    return None


def comprobar(libro, salida):
    """Diferencias entre el libro guardado y el corte publicado. Dice dónde, nunca los importes."""
    filas = _tabla(libro)
    if filas is None:
        return ["no se encontró la tabla de 04_ReporteMensual; hay que cargarla en una hoja y guardar"]
    visto, esperado = {}, {(f[0], f[1]): f[2:] for f in por_mes(salida)}
    for mes, moneda, facturas, total in filas:
        if (mes, moneda) in visto:
            return [f"{mes} {moneda}: aparece dos veces en el libro"]
        try:
            visto[mes, moneda] = [int(facturas), Decimal(str(total)).quantize(Decimal("0.001"))]
        except (TypeError, ValueError, InvalidOperation):
            return [f"{mes} {moneda}: hay un valor que no es un número"]
    salida = []
    for clave in sorted(visto.keys() | esperado.keys(), key=str):
        lugar = " ".join(map(str, clave))
        if clave not in visto or clave not in esperado:
            salida.append(f"{lugar}: solo está en el {'corte' if clave in esperado else 'libro'}")
        elif visto[clave][0] != esperado[clave][0]:
            salida.append(f"{lugar}: el libro tiene {visto[clave][0]} facturas y el corte {esperado[clave][0]}")
        elif visto[clave][1] != esperado[clave][1]:
            salida.append(f"{lugar}: el total no coincide")
    return salida


def main(argumentos=None):
    opciones = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ordenes = opciones.add_subparsers(dest="orden", required=True)
    ordenes.add_parser("consultas")
    ordenes.add_parser("libro")
    ordenes.add_parser("ensayo").add_argument("numero", type=int, choices=(1, 2))
    ordenes.add_parser("comprobar").add_argument("libro", type=Path)
    for orden in ordenes.choices.values():
        orden.add_argument("--salida", type=Path, required=True)
    o = opciones.parse_args(argumentos)
    try:
        if o.orden == "consultas":
            print(f"Consultas listas en {consultas(o.salida)}")
        elif o.orden == "libro":
            print(f"Libro listo en {libro_con_consultas(o.salida)}")
        elif o.orden == "ensayo":
            print(ensayo(o.salida, o.numero))
        else:
            diferencias = comprobar(o.libro, o.salida)
            print("\n".join(["NO COINCIDE", *diferencias]) if diferencias else "COINCIDE: el libro y el corte dicen lo mismo.")
            return int(bool(diferencias))
    except ControlError as error:
        print(f"No se hizo: {error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
