"""Arma el lote semanal para llevar a QuickBooks la categoría que cada gasto tiene en el módulo de gastos. Sin modelo.

El módulo tiene el recibo y, con él, la categoría correcta; QuickBooks tiene la contabilidad. Las dos partes usan
las mismas cuentas contables, con el mismo número. Cada gasto del módulo se empareja con su registro de QuickBooks
por valor, tarjeta y fecha (con un margen de días), y se compara el número de la cuenta.

Cada fila del lote queda en un estado:
- `cambiar`: QuickBooks tiene otra cuenta. Es lo único que se escribirá, y solo si una persona aprueba el lote.
- `ya_igual`: no hay nada que hacer.
- `sin_categoria`: el gasto todavía no tiene cuenta en el módulo.
- `cuenta_desconocida`: la cuenta del módulo no existe en QuickBooks.
- `sin_par`: QuickBooks no tiene un registro que corresponda.
- `ambiguo`: hay más de un registro posible, o más de un gasto para el mismo registro. No se adivina.

La regla es una propuesta por validar con el Project Manager.
"""

import hashlib
import json
from collections import Counter
from datetime import date

from control_saldos import numero

MARGEN = 3  # días entre la fecha del módulo y la de QuickBooks


def _valor(importe):
    leido = numero(importe)
    return None if leido is None else abs(leido)


def _dia(fecha):
    try:
        return date.fromisoformat(str(fecha)[:10])
    except ValueError:
        return None


def _fila(gasto, estado, motivo, registro=None, cuenta_id=None):
    registro = registro or {}
    return {"gasto": gasto.get("id"), "estado": estado, "motivo": motivo, "fecha": str(gasto.get("fecha") or "")[:10],
            "comercio": gasto.get("comercio"), "tarjeta": str(gasto.get("tarjeta") or ""), "importe": gasto.get("importe"),
            "categoria": gasto.get("categoria"), "cuenta_nueva": gasto.get("cuenta") or None, "cuenta_nueva_id": cuenta_id,
            "qb": registro.get("id"), "version": registro.get("version"), "cuenta_actual": registro.get("cuenta")}


def armar_lote(gastos, registros, cuentas, margen_dias=MARGEN):
    """`gastos`: los del módulo. `registros`: los de QuickBooks. `cuentas`: el plan de cuentas de QuickBooks."""
    por_numero = {str(c["numero"]): str(c["id"]) for c in cuentas}
    posibles, filas = {}, {}
    for gasto in gastos:
        cuenta, valor, dia = str(gasto.get("cuenta") or ""), _valor(gasto.get("importe")), _dia(gasto.get("fecha"))
        if not cuenta:
            filas[gasto["id"]] = _fila(gasto, "sin_categoria", "El gasto todavía no tiene cuenta en el módulo.")
        elif cuenta not in por_numero:
            filas[gasto["id"]] = _fila(gasto, "cuenta_desconocida", "La cuenta del módulo no existe en QuickBooks.")
        elif valor is None or dia is None:
            filas[gasto["id"]] = _fila(gasto, "sin_par", "Al gasto le falta el valor o la fecha.")
        else:
            posibles[gasto["id"]] = [
                r for r in registros
                if _valor(r.get("importe")) == valor and _dia(r.get("fecha")) is not None
                and abs((dia - _dia(r.get("fecha"))).days) <= margen_dias
                and (not gasto.get("tarjeta") or not r.get("tarjeta") or str(gasto["tarjeta"]) == str(r["tarjeta"]))]
    pedidos = Counter(r["id"] for lista in posibles.values() for r in lista)
    for gasto in gastos:
        if gasto["id"] not in posibles:
            continue
        lista = posibles[gasto["id"]]
        if not lista:
            fila = _fila(gasto, "sin_par", "QuickBooks no tiene un registro con ese valor, tarjeta y fecha.")
        elif len(lista) > 1:
            fila = _fila(gasto, "ambiguo", "Hay más de un registro posible en QuickBooks.")
        elif pedidos[lista[0]["id"]] > 1:
            fila = _fila(gasto, "ambiguo", "Hay más de un gasto del módulo para el mismo registro de QuickBooks.")
        elif str(lista[0].get("cuenta") or "") == str(gasto["cuenta"]):
            fila = _fila(gasto, "ya_igual", "QuickBooks ya tiene esa cuenta.", lista[0])
        else:
            fila = _fila(gasto, "cambiar", "QuickBooks tiene otra cuenta.", lista[0], por_numero[str(gasto["cuenta"])])
        filas[gasto["id"]] = fila
    salida = [filas[g["id"]] for g in gastos]
    a_escribir = sorted((f["qb"], f["version"], f["cuenta_nueva_id"]) for f in salida if f["estado"] == "cambiar")
    return {"filas": salida, "resumen": dict(sorted(Counter(f["estado"] for f in salida).items())),
            "solo_en_quickbooks": sum(1 for r in registros if r["id"] not in pedidos),
            "huella": hashlib.sha256(json.dumps(a_escribir).encode()).hexdigest()[:16]}
