"""El reporte de los gastos del módulo por tarjeta y por mes: qué tiene cada uno y qué le falta. Sin modelo.

Por cada gasto importan tres cosas: el recibo, la categoría y el PO, que es lo que permite adjudicarlo a un proyecto.
El reporte solo cuenta: no trae importes ni nombres de personas. El detalle va en el archivo que se exporta aparte.
"""

from collections import Counter
from datetime import date

CUENTAS = ("gastos", "con_recibo", "sin_recibo", "espera_cargo", "con_po", "sin_po", "con_categoria", "sin_categoria")


def _sumar(celda, gasto):
    celda["gastos"] += 1
    celda["con_recibo"] += gasto["recibo"] == "tiene"
    celda["sin_recibo"] += gasto["recibo"] == "falta"
    celda["espera_cargo"] += gasto["recibo"] == "espera_cargo"
    celda["con_po" if gasto.get("po") else "sin_po"] += 1
    celda["con_categoria" if gasto.get("categoria") else "sin_categoria"] += 1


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
    return {"desde": desde.isoformat(), "hasta": hasta.isoformat(), "total": total,
            "descartados": len(propios) - len(vivos), "otros_estados": sum(1 for g in vivos if g["recibo"] == "otro"),
            "por_tarjeta_y_mes": [celdas[k] for k in sorted(celdas)],
            "comercios_sin_recibo": [{"comercio": c, "gastos": n} for c, n in sin_recibo.most_common(comercios)]}
