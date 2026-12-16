"""Lee los dos CSV que exporta Chase: tarjeta y cuenta corriente. Si algo no se reconoce, detiene el lote.

Las columnas se dedujeron de otra guía (HD-01): hay que confirmarlas con un archivo real.
"""

import csv
import hashlib
import io
import re
from collections import Counter
from datetime import datetime
from decimal import Decimal
from pathlib import Path

from t4 import LoteDetenido

COLUMNAS = {
    "tarjeta": ["Card", "Transaction Date", "Post Date", "Description", "Category", "Type", "Amount", "Memo"],
    "corriente": ["Details", "Posting Date", "Description", "Amount", "Type", "Balance", "Check or Slip #"],
}
HOJAS = {"tarjeta": "CC", "corriente": "ChK"}
_NUMERO = re.compile(r"-?\d{1,12}(\.\d{1,2})?")


def _importe(texto):
    """R-002: lo vacío y lo que no es un número no tienen importe todavía."""
    return Decimal(texto).quantize(Decimal("0.01")) if _NUMERO.fullmatch(texto.strip()) else None


def _fecha(texto, donde):
    try:
        return datetime.strptime(texto.strip(), "%m/%d/%Y").date()
    except ValueError:
        raise LoteDetenido(f"{donde}: fecha no reconocida [R-099]") from None


def identificar(filas):
    """Chase no da un identificador: se forma con el contenido y el número de copia entre filas idénticas."""
    vistas = Counter()
    for f in filas:
        contenido = (f["cuenta"], f["fecha"].isoformat(), f["descripcion"], str(f["importe"]))
        vistas[contenido] += 1
        resumen = hashlib.sha256("|".join([*contenido, str(vistas[contenido])]).encode()).hexdigest()[:6]
        f["id"] = f"{HOJAS[f['cuenta']]}-{f['fecha']:%Y%m%d}-{resumen}"
    return filas


def leer_csv(ruta, cuenta):
    texto = Path(ruta).read_bytes().decode("utf-8-sig")
    lineas = [l for l in csv.reader(io.StringIO(texto), strict=True) if l]
    columnas = COLUMNAS[cuenta]
    if not lineas or [c.strip() for c in lineas[0]] != columnas:
        raise LoteDetenido(f"{cuenta}: las columnas no son las de Chase [R-099]")
    filas = []
    for numero, cruda in enumerate(lineas[1:], start=2):
        donde = f"{cuenta}, línea {numero}"
        if len(cruda) == len(columnas) + 1 and not cruda[-1].strip():
            cruda = cruda[:-1]  # la cuenta corriente puede traer una coma de más al final
        if len(cruda) != len(columnas):
            raise LoteDetenido(f"{donde}: número de columnas distinto [R-099]")
        c = dict(zip(columnas, cruda))
        importe = _importe(c["Amount"])
        contable = c["Post Date" if cuenta == "tarjeta" else "Posting Date"]
        if cuenta == "tarjeta":
            compra = _fecha(c["Transaction Date"], donde)
            fecha = compra if importe is None and not contable.strip() else _fecha(contable, donde)
            propias = {"tarjeta": c["Card"].strip(), "compra": compra, "banco": c["Category"].strip(), "saldo": None}
        else:
            fecha, saldo = _fecha(contable, donde), _importe(c["Balance"])
            if importe is not None and saldo is None:
                raise LoteDetenido(f"{donde}: falta el saldo [R-099]")
            propias = {"tarjeta": "", "compra": fecha, "banco": "", "saldo": saldo, "detalle": c["Details"].strip()}
        if not c["Description"].strip():
            raise LoteDetenido(f"{donde}: falta la descripción [R-099]")
        filas.append({"cuenta": cuenta, "fecha": fecha, "descripcion": c["Description"], "importe": importe,
                      "tipo": c["Type"].strip(), **propias})
    return identificar(filas)


def comprobar_saldos(filas, saldo_del_corte=None, corte=None):
    """I-3: por día, no por fila. El saldo de cierre anterior más lo del día da el cierre del día."""
    cuentan = [f for f in filas if f["importe"] is not None]
    if not cuentan:
        return
    fechas = [f["fecha"] for f in cuentan]
    if fechas == sorted(fechas, reverse=True):
        cuentan.reverse()  # Chase pone lo más reciente arriba
    elif fechas != sorted(fechas):
        raise LoteDetenido("corriente: las fechas no están en orden y el saldo no se puede comprobar [I-3]")
    if len(set(fechas)) == 1:
        # Con un solo día no se sabe en qué orden vienen: basta con que encadene en uno de los dos.
        if not any(_encadena(c) for c in (cuentan, cuentan[::-1])):
            raise LoteDetenido("corriente: el saldo no encadena [I-3]")
        return
    cierre, anterior = {}, None
    sumas = Counter()
    for f in cuentan:
        cierre[f["fecha"]] = f["saldo"]
        sumas[f["fecha"]] += f["importe"]
    for dia in cierre:
        if anterior is not None and anterior + sumas[dia] != cierre[dia]:
            raise LoteDetenido(f"corriente: el saldo no encadena el {dia} [I-3]")
        anterior = cierre[dia]
    if corte in cierre and saldo_del_corte is not None and cierre[corte] != saldo_del_corte:
        raise LoteDetenido(f"corriente: el saldo del libro no es el del banco el {corte} [I-3]")


def _encadena(filas):
    return all(a["saldo"] + b["importe"] == b["saldo"] for a, b in zip(filas, filas[1:]))
