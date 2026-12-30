"""Prueba de concepto de recibos pendientes: de la exportación del módulo a un corte y un Excel. Datos inventados.

Dos órdenes, siempre en una carpeta fuera del repositorio:

- `corte 1` y `corte 2`: crean una exportación inventada y la publican. El segundo trae cargos nuevos y recibos que llegaron.
  Para repetir la prueba: `corte 1 --desde-cero`.
- `comprobar LIBRO`: compara el libro que actualizó Power Query con el corte publicado.

La lectura y el recuento son los del laboratorio (`gastos_csv` y `reporte_gastos`): aquí no hay reglas nuevas. Un corte
vacío, ilegible o que pierde cargos no reemplaza al anterior. Los días se cuentan hasta la fecha del corte, no hasta hoy.
"""

import argparse
import csv
import hashlib
import json
import os
import random
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

LAB = Path(__file__).resolve().parents[2]
REPO = LAB.parents[1]
sys.path[:0] = [str(LAB / "procesos")]

from gastos_csv import leer  # noqa: E402
from openpyxl import Workbook, load_workbook  # noqa: E402
from openpyxl.styles import Alignment, Font, PatternFill  # noqa: E402
from openpyxl.utils import get_column_letter  # noqa: E402
from openpyxl.worksheet.table import Table, TableStyleInfo  # noqa: E402
from reporte_gastos import pendientes_por_titular  # noqa: E402

SALIDA = Path.home() / "PruebaRecibos"
FECHAS = {1: date(2026, 12, 21), 2: date(2026, 12, 28)}
ENCABEZADOS = ("ID", "Date", "Expense", "Account", "Person", "Category", "PO", "Amount", "Currency", "Status", "Source")
FALTA, TIENE, ESPERA = "Waiting for the receipt", "Matched", "Waiting for the charge"
SITUACION = {"falta": "Falta el recibo", "tiene": "Tiene recibo", "espera_cargo": "Espera el cargo", "descartado": "Descartado",
             "otro": "Por revisar"}
CAMPOS = ("id", "fecha", "mes", "titular", "tarjeta", "comercio", "po", "importe", "moneda", "situacion", "dias", "antiguedad",
          "fecha_corte", "corte_id", "esperadas", "pendientes")
TRAMOS = ("0 a 30 días", "31 a 60 días", "Más de 60 días")


class CorteRechazado(Exception):
    """El corte no se publica y queda el anterior."""


# --- Los datos inventados --------------------------------------------------------------------------------------

def exportacion(numero):
    """Las filas de una exportación inventada. El corte 2 es el 1 con seis cargos nuevos y cinco recibos que llegaron."""
    azar = random.Random(619)
    personas = [(f"Persona {n}", f"{i}" * 4) for i, n in enumerate(("Uno", "Dos", "Tres", "Cuatro", "Cinco", "Seis"), 1)]
    comercios = ("CAFETERIA INVENTADA", "HOTEL DE PRUEBA", "TAXI DE PRUEBA", "PAPELERIA INVENTADA", "SOFTWARE DE PRUEBA")

    def cargo(n, dia, estado):
        persona, tarjeta = azar.choice(personas)
        return [f"p-{n:03}", dia.isoformat(), azar.choice(comercios), f"Banco Prueba ••{tarjeta}", persona, "",
                f"PO-{azar.randint(1, 9):04}" if azar.random() < 0.8 else "", f"-{azar.randint(500, 20000) / 100:.2f}", "USD",
                estado, "Bank charge"]

    filas = [cargo(n, FECHAS[1] - timedelta(days=azar.randint(1, 100)), FALTA if azar.random() < 0.35 else TIENE)
             for n in range(1, 61)]
    igual = ["", "2026-12-10", "TAXI DE PRUEBA", "Banco Prueba ••1111", "Persona Uno", "", "", "-12.00", "USD", FALTA, "Bank charge"]
    filas += [igual, list(igual)]  # dos compras iguales y sin identificador: son dos
    filas += [cargo(61, date(2026, 12, 12), ESPERA), cargo(62, date(2026, 12, 13), "Dismissed"),
              cargo(63, date(2026, 12, 14), "Estado desconocido")]
    if numero == 2:
        for fila in [f for f in filas if f[0] and f[9] == FALTA][:5]:
            fila[9] = TIENE
        filas += [cargo(n, FECHAS[2] - timedelta(days=azar.randint(0, 5)), FALTA if n % 2 else TIENE) for n in range(64, 70)]
    return filas


# --- El corte ----------------------------------------------------------------------------------------------------

def preparar(ruta, dia):
    """Las filas del corte, comprobadas. Lo que no se entiende se señala o detiene; nunca se convierte en pendiente."""
    leido = leer(ruta)
    if leido["faltan"]:
        raise CorteRechazado(f"faltan columnas: {', '.join(leido['faltan'])}")
    if leido["ilegibles"]:
        raise CorteRechazado(f"hay {leido['ilegibles']} filas sin fecha o sin importe legible")
    if not leido["gastos"]:
        raise CorteRechazado("la exportación no trae cargos")
    filas = []
    for g in sorted(leido["gastos"], key=lambda g: (g["fecha"], g["id"])):
        dias = (dia - date.fromisoformat(g["fecha"])).days
        if dias < 0:
            raise CorteRechazado(f"el cargo {g['id']} es posterior a la fecha del corte")
        filas.append({"id": g["id"], "fecha": g["fecha"], "mes": g["fecha"][:7], "titular": g["persona"] or "Sin titular",
                      "tarjeta": g["tarjeta"], "comercio": g["comercio"], "po": g["po"], "importe": g["importe"].lstrip("-"),
                      "moneda": g["moneda"], "situacion": SITUACION[g["recibo"]], "dias": dias,
                      "antiguedad": TRAMOS[0 if dias <= 30 else 1 if dias <= 60 else 2], "fecha_corte": dia.isoformat()})
    huella = hashlib.sha256(json.dumps(filas, sort_keys=True).encode()).hexdigest()[:12]
    pendientes = pendientes_por_titular(leido["gastos"])["total"]["sin_recibo"]
    if pendientes != sum(f["situacion"] == SITUACION["falta"] for f in filas):
        raise CorteRechazado("el recuento del laboratorio no coincide con las filas del corte")
    return [{**f, "corte_id": huella, "esperadas": len(filas), "pendientes": pendientes} for f in filas]


def leer_corte(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as archivo:
        return list(csv.DictReader(archivo))


def _reemplazar(ruta, escribir):
    """Escribe aparte y cambia el archivo de una sola vez: quien lo lee nunca ve uno a medias."""
    paso = ruta.with_name(f".paso-{ruta.name}")
    try:
        escribir(paso)
        os.replace(paso, ruta)
    finally:
        paso.unlink(missing_ok=True)


def publicar(ruta, dia, salida):
    salida = Path(salida).resolve()
    if salida == REPO or REPO in salida.parents:
        raise CorteRechazado("la carpeta de salida debe quedar fuera del repositorio")
    filas, actual = preparar(ruta, dia), salida / "actual.csv"
    anteriores = {f["id"]: f for f in leer_corte(actual)} if actual.exists() else {}
    if perdidos := anteriores.keys() - {f["id"] for f in filas}:
        raise CorteRechazado(f"se perdieron {len(perdidos)} cargos que estaban en el corte anterior")
    if anteriores and dia.isoformat() < next(iter(anteriores.values()))["fecha_corte"]:
        raise CorteRechazado("el corte es más viejo que el publicado")

    def csv_nuevo(paso):
        with open(paso, "w", encoding="utf-8-sig", newline="") as archivo:
            hoja = csv.DictWriter(archivo, CAMPOS)
            hoja.writeheader()
            hoja.writerows(filas)
    salida.mkdir(parents=True, exist_ok=True)
    _reemplazar(salida / "Reporte de recibos pendientes.xlsx", lambda paso: crear_excel(filas, paso))
    _reemplazar(actual, csv_nuevo)
    falta = SITUACION["falta"]
    llegaron = sum(1 for f in filas if f["situacion"] == SITUACION["tiene"] and anteriores.get(f["id"], {}).get("situacion") == falta)
    return {"cargos": len(filas), "pendientes": filas[0]["pendientes"], "nuevos": len(filas) - len(anteriores),
            "recibos_que_llegaron": llegaron}


# --- El Excel ----------------------------------------------------------------------------------------------------

AZUL, SUAVE = PatternFill("solid", fgColor="1F4E78"), PatternFill("solid", fgColor="DDEBF7")


def por_titular(filas):
    """Titular → pendientes por antigüedad. Es lo mismo que agrupa Power Query."""
    cuenta = {}
    for f in filas:
        if f["situacion"] == SITUACION["falta"]:
            cuenta.setdefault(f["titular"], Counter())[f["antiguedad"]] += 1
    return dict(sorted(cuenta.items(), key=lambda x: (-sum(x[1].values()), x[0])))


def _tabla(hoja, desde, encabezados, filas, total=False):
    for i, fila in enumerate([encabezados, *filas]):
        for j, valor in enumerate(fila, 1):
            celda = hoja.cell(desde + i, j, valor)
            if i == 0:
                celda.font, celda.fill = Font(name="Arial", bold=True, color="FFFFFF"), AZUL
                celda.alignment = Alignment(wrap_text=True, vertical="center")
            else:
                celda.font = Font(name="Arial", bold=total and i == len(filas))
                if total and i == len(filas):
                    celda.fill = SUAVE
    return desde + len(filas) + 2


def crear_excel(filas, ruta):
    """El reporte final: valores ya calculados, sin fórmulas, para que se vea igual en cualquier programa."""
    libro, falta = Workbook(), SITUACION["falta"]
    resumen, detalle, control = libro.active, libro.create_sheet("Detalle"), libro.create_sheet("Control")
    resumen.title = "Resumen"
    titulares, pendientes = por_titular(filas), [f for f in filas if f["situacion"] == falta]
    resumen["A1"], resumen["A1"].font = "Recibos pendientes por titular", Font(name="Arial", bold=True, size=16)
    resumen["A2"] = f"Datos inventados · Corte del {filas[0]['fecha_corte']} · {len(pendientes)} pendientes"
    resumen["A2"].font = Font(name="Arial", color="595959")
    cuerpo = [[t, sum(c.values()), *[c[x] for x in TRAMOS]] for t, c in titulares.items()]
    cuerpo.append(["Total", *[sum(f[j] for f in cuerpo) for j in range(1, 5)]])
    sigue = _tabla(resumen, 4, ["Titular", "Pendientes", *TRAMOS], cuerpo, total=True)
    meses = sorted(Counter(f["mes"] for f in pendientes).items())
    _tabla(resumen, sigue, ["Mes del cargo", "Pendientes"], [*map(list, meses), ["Total", len(pendientes)]], total=True)

    columnas = ("Titular", "Fecha", "Comercio", "Tarjeta", "Importe", "Moneda", "PO", "Situación", "Días", "Antigüedad", "ID")
    orden = {t: i for i, t in enumerate(titulares)}
    propias = sorted(pendientes, key=lambda f: (orden[f["titular"]], f["fecha"], f["id"]))
    _tabla(detalle, 1, columnas, [[f["titular"], date.fromisoformat(f["fecha"]), f["comercio"], f["tarjeta"], float(f["importe"]),
                                   f["moneda"], f["po"] or None, f["situacion"], f["dias"], f["antiguedad"], f["id"]] for f in propias])
    for n in range(2, len(propias) + 2):
        detalle.cell(n, 2).number_format, detalle.cell(n, 5).number_format = "yyyy-mm-dd", "#,##0.00"
    if propias:
        tabla = Table(displayName="Recibos", ref=f"A1:{get_column_letter(len(columnas))}{len(propias) + 1}")
        tabla.tableStyleInfo = TableStyleInfo(name="TableStyleLight9", showRowStripes=True)
        detalle.add_table(tabla)

    situaciones = Counter(f["situacion"] for f in filas)
    _tabla(control, 1, ["Control", "Valor"], [
        ["Fecha del corte", filas[0]["fecha_corte"]], ["Identificador del corte", filas[0]["corte_id"]], ["Cargos leídos", len(filas)],
        *[[s, situaciones[s]] for s in SITUACION.values()],
        ["Pendientes en Resumen y en Detalle", "Coinciden" if cuerpo[-1][1] == len(propias) == filas[0]["pendientes"] else "NO COINCIDEN"]])
    for hoja, anchos in ((resumen, (24, 13, 13, 13, 16)), (detalle, (18, 12, 26, 10, 12, 10, 11, 18, 8, 17, 24)), (control, (38, 20))):
        for j, ancho in enumerate(anchos, 1):
            hoja.column_dimensions[get_column_letter(j)].width = ancho
        hoja.sheet_view.showGridLines = False
    detalle.freeze_panes = "A2"
    libro.save(ruta)


# --- La comprobación del libro de Power Query -----------------------------------------------------------------

def comprobar(libro, salida):
    """Compara la tabla que cargó Power Query con el corte. Devuelve las diferencias: vacío es que coincide."""
    esperado = {t: sum(c.values()) for t, c in por_titular(leer_corte(Path(salida) / "actual.csv")).items()}
    for hoja in load_workbook(libro, data_only=True, read_only=True):
        filas = list(hoja.iter_rows(values_only=True))
        for n, fila in enumerate(filas):
            if "titular" in fila and "Pendientes" in fila:
                t, p = fila.index("titular"), fila.index("Pendientes")
                visto = [(f[t], f[p]) for f in filas[n + 1:] if f[t] and f[t] != "Total"]
                if len({x for x, _ in visto}) != len(visto):
                    return ["hay titulares repetidos"]
                visto = dict(visto)
                return [f"{x}: el libro dice {visto.get(x, 0)} y el corte {esperado.get(x, 0)}"
                        for x in sorted(visto.keys() | esperado.keys()) if visto.get(x, 0) != esperado.get(x, 0)]
    return ["no se encontró la tabla de Power Query con las columnas «titular» y «Pendientes»"]


def consultas_para_pegar(salida):
    """Las dos consultas con la ruta ya puesta: se copian y se pegan en el editor avanzado de Power Query."""
    ruta = str(Path(salida).resolve() / "actual.csv").replace('"', '""')
    carpeta = Path(salida) / "consultas"
    carpeta.mkdir(exist_ok=True)
    for consulta in sorted(Path(__file__).parent.glob("*.pq")):
        texto = consulta.read_text(encoding="utf-8").replace("File.Contents(pRutaRecibos)", f'File.Contents("{ruta}")')
        lineas = [x for x in texto.splitlines() if not x.startswith("//")]
        (carpeta / f"{consulta.stem}.txt").write_text("\n".join(lineas) + "\n", encoding="utf-8")


def main(argumentos=None):
    opciones = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    opciones.add_argument("--salida", type=Path, default=SALIDA)
    ordenes = opciones.add_subparsers(dest="orden", required=True)
    corte = ordenes.add_parser("corte")
    corte.add_argument("numero", type=int, choices=(1, 2))
    corte.add_argument("--desde-cero", action="store_true", help="olvida el corte publicado y empieza otra vez")
    ordenes.add_parser("comprobar").add_argument("libro", type=Path)
    o = opciones.parse_args(argumentos)
    try:
        if o.orden == "comprobar":
            diferencias = comprobar(o.libro, o.salida)
            print("\n".join(["NO COINCIDE", *diferencias]) if diferencias else "COINCIDE: el libro y el corte dicen lo mismo.")
            return int(bool(diferencias))
        origen = o.salida / "exportaciones" / f"exportacion-{o.numero}.csv"
        if REPO in origen.resolve().parents:
            raise CorteRechazado("la carpeta de salida debe quedar fuera del repositorio")
        origen.parent.mkdir(parents=True, exist_ok=True)
        with open(origen, "w", encoding="utf-8-sig", newline="") as archivo:
            csv.writer(archivo).writerows([ENCABEZADOS, *exportacion(o.numero)])
        if o.desde_cero:
            (o.salida / "actual.csv").unlink(missing_ok=True)
        r = publicar(origen, FECHAS[o.numero], o.salida)
        consultas_para_pegar(o.salida)
    except (CorteRechazado, OSError) as error:
        print(f"NO SE PUBLICÓ: {error}. Queda el corte anterior.")
        return 1
    print(f"Corte {o.numero} publicado en {o.salida}\nCargos: {r['cargos']} · Pendientes: {r['pendientes']} · "
          f"Nuevos: {r['nuevos']} · Recibos que llegaron: {r['recibos_que_llegaron']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
