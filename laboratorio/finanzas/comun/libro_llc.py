"""Las pestañas CC y ChK del libro de Inflight LLC: cómo se leen y qué lleva cada columna nueva.

La posición de cada columna se busca por su encabezado en cada ejecución, como hace hoy el proceso.
Los nombres de los encabezados se tomaron de la guía: falta contrastarlos con el libro (P-27).
"""

from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_EVEN

from comparar import evaluar, rellenos_de
from escritores import _columna, insertar_con_edicion_localizada
from inventario import leer_hoja
from t4 import DIA_CERO, LoteDetenido, no_pasan

NARANJA, AZUL, AMARILLO = "FFC000", "BDD7EE", "FFFF00"
CC = ["PIC", "Card", "Txn Date", "Post Date", "Description", "Category", "Type", "Amount", "Type2", "New category", "Sub-Cat",
      "Vendor", "Country", "Description3", "Notes", "Receipt", "Asset Registry", "ID PU Code", "PO#", "Action", "Points & Rewards",
      "MPO#", "PROJECT", "City", "MPO# match", "Other G&A Check", "MonthKey", "Acct"]
CHK = ["PIC", "Card", "Details", "Posting Date", "Description", "Amount", "Type", "Balance", "Type2", "New category", "Sub-Cat",
       "Vendor", "Description3", "Notes", "Country/City", "PO#", "Others", "MonthKey", "Acct", "MPO#", "PROJECT", "City", "MPO# match"]
PESTANAS = {"tarjeta": ("CC", CC, "Post Date", 19), "corriente": ("ChK", CHK, "Posting Date", 16)}  # la banda de color: A–S y A–P


def _dia(fecha):
    return (fecha - DIA_CERO).days


def columnas(datos, cuenta):
    """Encabezado → letra. Si falta uno, sobra o se repite, no se adivina."""
    hoja, esperadas, *_ = PESTANAS[cuenta]
    letras = {}
    for letra, nombre in datos.get(1, {}).items():
        if nombre in letras:
            raise LoteDetenido(f"{hoja}: el encabezado «{nombre}» está repetido")
        letras[nombre] = letra
    if set(letras) != set(esperadas):
        raise LoteDetenido(f"{hoja}: los encabezados no son los esperados")
    return letras


def leer_libro(ruta, identificar):
    filas = []
    for cuenta, (hoja, _, contable, _) in PESTANAS.items():
        datos, colores = leer_hoja(ruta, hoja).filas, rellenos_de(ruta, hoja)
        letra = columnas(datos, cuenta)
        for n in sorted(n for n in datos if n > 1):
            c = {nombre: datos[n].get(l) for nombre, l in letra.items()}
            if not isinstance(c[contable], float) or not isinstance(c["Amount"], float):
                raise LoteDetenido(f"{hoja}, fila {n}: fecha o importe que no es un número")
            filas.append({"cuenta": cuenta, "fila": n, "fecha": DIA_CERO + timedelta(days=int(c[contable])),
                          "descripcion": c["Description"] or "", "importe": _dinero(c["Amount"]),
                          "J": c["New category"] or "", "K": c["Sub-Cat"] or "", "L": c["Vendor"] or "",
                          "categoria": c["New category"] or "", "po": c["PO#"] or "",
                          "saldo": _dinero(c["Balance"]) if isinstance(c.get("Balance"), float) else None,
                          "amarilla": colores.get((n, letra["Description"])) == AMARILLO})
    return identificar(filas)


def _dinero(valor):
    return Decimal(repr(valor)).quantize(Decimal("0.01"), ROUND_HALF_EVEN)


def _valores(f, conf):
    mes = _dia(f["fecha"].replace(day=1))  # con la fecha contable: cuál se usa está por confirmar (HD-07)
    comunes = {"PIC": f["titular"], "Description": f["descripcion"], "Amount": float(f["importe"]), "Type": f["tipo"],
               "Type2": f["I"], "New category": f["J"], "Sub-Cat": f["K"], "Vendor": f["L"], "Description3": f["M"],
               "Notes": f["nota"] or f["N"], "PO#": f["po"], "MonthKey": mes, **dict.fromkeys(("MPO#", "PROJECT", "City"), f["auxiliares"])}
    if f["cuenta"] == "tarjeta":
        return {**comunes, "Card": f["tarjeta"], "Txn Date": _dia(f["compra"]), "Post Date": _dia(f["fecha"]), "Category": f["banco"],
                "Country": f["unidad"], "Receipt": f["recibo"], "Acct": f"{f['titular']} # {f['tarjeta']}" if f["titular"] else ""}
    corriente = conf.cruda["corriente"]
    return {**comunes, "Card": corriente["tarjeta"], "Details": f["detalle"], "Posting Date": _dia(f["fecha"]),
            "Balance": float(f["saldo"]), "Country/City": f["unidad"], "Acct": corriente["cuenta"]}


def escribir(origen, destino, nuevas, conf, trabajo):
    """Inserta las filas en cada pestaña y devuelve lo que no pasó la comprobación. No toca nada más."""
    actual, fallas = origen, []
    for cuenta, (hoja, _, _, banda) in PESTANAS.items():
        suyas = [f for f in nuevas if f["cuenta"] == cuenta]
        if not suyas:
            continue
        letra = columnas(leer_hoja(actual, hoja).filas, cuenta)
        nombre = {l: n for n, l in letra.items()}
        ancho = max(_numero(l) for l in nombre) + 1
        valores = [[_valores(f, conf).get(nombre.get(_columna(j))) or None for j in range(ancho)] for f in suyas]
        colores = [{_columna(j): AZUL if f["color"] == "azul" else NARANJA for j in range(banda)} for f in suyas]
        paso = trabajo / f".paso-{hoja}.xlsx"
        insertar_con_edicion_localizada(actual, paso, hoja, valores, colores)
        fallas += [f"{hoja}: {x}" for x in no_pasan(evaluar(actual, paso, hoja, valores, colores))]
        if actual != origen:
            actual.unlink()
        actual = paso
    actual.replace(destino)
    return fallas


def _numero(letra):
    n = 0
    for c in letra:
        n = n * 26 + ord(c) - 64
    return n - 1


def cuadre_mensual(uno, otro):
    """I-4: número de filas y suma por cuenta y mes. Sirve para comparar la copia con el archivo principal."""
    def sumar(filas):
        meses = {}
        for f in filas:
            n, total = meses.get((f["cuenta"], f"{f['fecha']:%Y-%m}"), (0, Decimal(0)))
            meses[f["cuenta"], f"{f['fecha']:%Y-%m}"] = n + 1, total + f["importe"]
        return meses
    a, b = sumar(uno), sumar(otro)
    return sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))


def crear_libro_ficticio(ruta, filas):
    """Un libro inventado con las dos pestañas y un resumen. Lo genera una biblioteca: no sustituye a uno hecho en Excel."""
    from openpyxl import Workbook
    from openpyxl.styles import PatternFill
    libro = Workbook()
    libro.remove(libro.active)
    for cuenta, (nombre, encabezados, contable, _) in PESTANAS.items():
        hoja = libro.create_sheet(nombre)
        hoja.append(encabezados)
        suyas = [f for f in filas if f["cuenta"] == cuenta]
        for f in suyas:
            dia = date.fromisoformat(f["fecha"])
            datos = {contable: dia, "Txn Date": dia, "MonthKey": _dia(dia.replace(day=1)), "Description": f["descripcion"], "Amount": f["importe"],
                     "Balance": f.get("saldo"), "New category": f.get("J"), "Sub-Cat": f.get("K"), "Vendor": f.get("L"),
                     "PIC": f.get("titular", "TC"), "Card": f.get("tarjeta", "0303"), "PO#": f.get("po")}
            hoja.append([datos.get(e) for e in encabezados])
            for celda in hoja[hoja.max_row] if f.get("color") else ():
                celda.fill = PatternFill("solid", fgColor=f["color"])
        hoja.auto_filter.ref = f"A1:{_columna(len(encabezados) - 1)}{len(suyas) + 1}"
    resumen = libro.create_sheet("P&L")
    resumen.append(["Cuenta", "Tarjeta", "Corriente"])
    for n, cuenta in enumerate(sorted({f["J"] for f in filas if f.get("J")}), start=2):
        resumen.append([cuenta, f"=SUMIFS(CC!H:H,CC!J:J,A{n})", f"=SUMIFS(ChK!F:F,ChK!J:J,A{n})"])
    libro.save(ruta)
