"""El reporte de los gastos del módulo por tarjeta y por mes: qué tiene cada uno y qué le falta. Sin modelo.

Por cada gasto importan tres cosas: el recibo, la categoría y el PO, que es lo que permite adjudicarlo a un proyecto.
`reportar` solo cuenta: no trae importes ni nombres de personas. El detalle va en el archivo que se exporta aparte.
`pendientes_por_titular` sí trae nombres: es para el archivo de trabajo, nunca para el modelo.
"""

from collections import Counter
from datetime import date

REVISAR = ("importe_distinto", "por_revisar")  # el ERP no pudo cerrarlos: los mira una persona

CUENTAS = ("gastos", "con_recibo", "sin_recibo", "espera_cargo", "con_po", "sin_po", "con_categoria", "sin_categoria")


def _sumar(celda, gasto):
    celda["gastos"] += 1
    celda["con_recibo"] += gasto["recibo"] == "tiene"
    celda["sin_recibo"] += gasto["recibo"] == "falta"
    celda["espera_cargo"] += gasto["recibo"] == "espera_cargo"
    celda["con_po" if gasto.get("po") else "sin_po"] += 1
    celda["con_categoria" if gasto.get("categoria") else "sin_categoria"] += 1


def _situaciones(gastos):
    """Los cargos que no son pendientes ni resueltos, según lo que dice el módulo."""
    tratos = Counter(g.get("trato") for g in gastos)
    return {"por_revisar": {t: tratos[t] for t in REVISAR if tratos[t]}, "confirmados_sin_recibo": tratos["sin_recibo_aceptado"],
            "otros_estados": sum(1 for g in gastos if g["recibo"] == "otro" and not g.get("trato"))}


def en_rango(gastos, desde, hasta):
    return [g for g in gastos if desde <= date.fromisoformat(g["fecha"]) <= hasta]


def reportar(gastos, desde, hasta, comercios=10):
    propios = en_rango(gastos, desde, hasta)
    vivos = [g for g in propios if g["recibo"] != "descartado"]
    celdas, total = {}, dict.fromkeys(CUENTAS, 0)
    for gasto in vivos:
        clave = (gasto["tarjeta"], gasto["fecha"][:7])
        celda = celdas.setdefault(clave, {"tarjeta": clave[0], "mes": clave[1], **dict.fromkeys(CUENTAS, 0)})
        _sumar(celda, gasto)
        _sumar(total, gasto)
    sin_recibo = Counter(g["comercio"] for g in vivos if g["recibo"] == "falta")
    situaciones = _situaciones(vivos)
    return {"desde": desde.isoformat(), "hasta": hasta.isoformat(), "total": total,
            "descartados": len(propios) - len(vivos), **situaciones, "por_revisar": sum(situaciones["por_revisar"].values()),
            "por_tarjeta_y_mes": [celdas[k] for k in sorted(celdas)],
            "comercios_sin_recibo": [{"comercio": c, "gastos": n} for c, n in sin_recibo.most_common(comercios)]}


def nombre_del_titular(persona):
    """El nombre como se muestra. Para agrupar se compara sin distinguir mayúsculas."""
    return " ".join(str(persona or "").split())


def clave_del_titular(persona, tarjeta):
    """Con qué se agrupa: la persona o, si la tarjeta no tiene persona, la tarjeta."""
    nombre = nombre_del_titular(persona).casefold()
    return nombre, "" if nombre else str(tarjeta or "")


def pendientes_por_titular(gastos, con_recibo=(), reabiertos=()):
    """Los cargos que siguen sin recibo y de quién son: la primera pregunta del correo del Gerente.

    Es «a hoy»: cuenta todo lo que trae la exportación, sin rango de fechas. Una persona con dos tarjetas cuenta una
    vez. Lo que no es un pendiente claro no se suma: un recibo que espera su cargo va aparte, y un cargo sin titular
    no se le adjudica a nadie y se separa por tarjeta. `con_recibo` son los cargos cuyo recibo ya se bajó de la cuenta
    del proveedor. `reabiertos` son los que ya estaban resueltos y volvieron a faltar: van a revisión, no al total.
    `aparte` dice cuántos de los pendientes parecen un pago de tarjeta, un interés o un reembolso. Siguen en el total
    hasta que el Project Manager confirme que salen (P-64).

    Dice lo que dice el módulo, que todavía marca como pendientes recibos que el libro del Project Manager ya tiene.
    El resultado trae nombres de personas: es para el archivo de trabajo, nunca para el modelo.
    """
    con_recibo, reabiertos, aparte, vuelven, grupos = set(con_recibo), set(reabiertos), Counter(), 0, {}
    for gasto in gastos:
        if gasto["recibo"] not in ("falta", "espera_cargo"):
            continue
        if gasto["recibo"] == "falta" and gasto["id"] in reabiertos:
            vuelven += 1
            continue
        nombre = nombre_del_titular(gasto.get("persona"))
        grupo = grupos.setdefault(clave_del_titular(nombre, gasto.get("tarjeta")), {"titular": nombre, "tarjetas": set(), "sin_recibo": 0,
                                                      "con_recibo_bajado": 0, "espera_cargo": 0, "por_mes": Counter()})
        if gasto.get("tarjeta"):
            grupo["tarjetas"].add(gasto["tarjeta"])
        if gasto["recibo"] == "espera_cargo":
            grupo["espera_cargo"] += 1
            continue
        grupo["sin_recibo"] += 1
        if gasto.get("tipo", "cargo") != "cargo":
            aparte[gasto["tipo"]] += 1
        grupo["con_recibo_bajado"] += gasto["id"] in con_recibo
        grupo["por_mes"][gasto["fecha"][:7]] += 1
    titulares = sorted(({**g, "tarjetas": sorted(g["tarjetas"]), "por_mes": dict(sorted(g["por_mes"].items()))}
                        for g in grupos.values()), key=lambda g: (-g["sin_recibo"], g["titular"].casefold()))
    por_mes = Counter()
    for grupo in titulares:
        por_mes.update(grupo["por_mes"])
    situaciones = _situaciones(gastos)
    if vuelven:
        situaciones["por_revisar"]["reabierto"] = vuelven
    return {"titulares": titulares,
            "total": {"titulares": sum(1 for g in titulares if g["titular"] and g["sin_recibo"]),
                      "sin_recibo": sum(g["sin_recibo"] for g in titulares),
                      "espera_cargo": sum(g["espera_cargo"] for g in titulares),
                      "con_recibo_bajado": sum(g["con_recibo_bajado"] for g in titulares)},
            "por_mes": dict(sorted(por_mes.items())),
            "sin_titular": sum(g["sin_recibo"] for g in titulares if not g["titular"]),
            "aparte": dict(sorted(aparte.items())), **situaciones}
