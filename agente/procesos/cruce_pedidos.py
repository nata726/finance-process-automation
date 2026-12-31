"""Une cada cargo de Amazon con su pedido y propone las filas del inventario. Sin modelo.

Un pedido se puede cobrar entero, por envío o en grupos de envíos: el cargo tiene que ser igual a alguna de esas sumas
y caer cerca de la fecha de salida. Lo que no es claro no se adivina:
- `emparejado`: un solo pedido posible, y los cargos que se le asignan no pasan de lo que costó.
- `ambiguo`: varios pedidos posibles, o más cargos de los que ese pedido explica. Decide una persona.
- `sin_pedido`: ningún pedido bajado corresponde.
- `por_revisar`: al cargo le falta el valor o la fecha.

El margen de días es una propuesta, por validar con el Project Manager. Igual que en `cruce_facturas`, no se usa el
signo del importe: una devolución queda ambigua o sin pedido, y la mira una persona.

El inventario lleva una fila por unidad. Subcategoría, estado, ubicación y serial van vacíos: los decide una persona.
"""

import re
from decimal import Decimal
from itertools import combinations

from cruce_facturas import ANTES, _dia, _valor

MARGEN = 5   # días entre la salida del pedido y el cargo
MAXIMO_DE_ENVIOS = 10  # con más, solo se prueba el total y cada envío: las combinaciones crecen demasiado
ALIAS = ("amazon", "amzn")
# Las cuentas contables de compra de equipo (tabla A del modelo de inventario).
CUENTAS_DE_EQUIPO = ("5130", "5210", "5220", "5230", "5240", "5260", "6223")
_PAQUETE = re.compile(r"\b(\d+\s*-?\s*(pack|pcs|pieces|count)|(pack|set|box) of\s*\d+)\b", re.I)


def confiable(pedido):
    return pedido.get("validacion") in (None, "consistente") and pedido.get("lectura") in (None, "texto")


def _corresponde(valor, dia, pedido, margen):
    """¿Algún envío, grupo de envíos o el total del pedido vale lo mismo y salió cerca de ese día?"""
    envios = [(_valor(e.get("total")), _dia(e.get("fecha")) or _dia(pedido.get("fecha"))) for e in pedido.get("envios") or []]
    if not envios or any(v is None or f is None for v, f in envios):
        envios = [(_valor(pedido.get("total")), _dia(pedido.get("fecha")))]
        if None in envios[0]:
            return False
    tamanos = range(1, len(envios) + 1) if len(envios) <= MAXIMO_DE_ENVIOS else (1, len(envios))
    return any(sum(v for v, _ in grupo) == valor and any(-ANTES <= (dia - f).days <= margen for _, f in grupo)
               for n in tamanos for grupo in combinations(envios, n))


def _fila(cargo, estado, motivo, pedido=None, candidatos=()):
    return {"tipo": "cargo", "estado": estado, "motivo": motivo, "cargo": cargo.get("id"), "fecha_cargo": str(cargo.get("fecha") or "")[:10],
            "comercio": cargo.get("comercio"), "tarjeta": str(cargo.get("tarjeta") or ""), "importe": cargo.get("importe"),
            "moneda": cargo.get("moneda"), "categoria": cargo.get("categoria"), "pedido": pedido, "candidatos": list(candidatos)}


def cruzar_pedidos(cargos, pedidos, margen_dias=MARGEN):
    propios = [c for c in cargos if any(a in str(c.get("comercio") or "").lower() for a in ALIAS)]
    buenos = {p["pedido"]: p for p in pedidos if confiable(p)}
    posibles = []
    for cargo in propios:
        valor, dia = _valor(cargo.get("importe")), _dia(cargo.get("fecha"))
        posibles.append(None if valor is None or dia is None else [
            n for n, p in buenos.items() if cargo.get("moneda") in (None, "", p.get("moneda")) and _corresponde(valor, dia, p, margen_dias)])
    asignado = {}
    for cargo, lista in zip(propios, posibles, strict=True):
        if lista and len(lista) == 1:
            asignado[lista[0]] = asignado.get(lista[0], Decimal(0)) + _valor(cargo["importe"])
    salida = []
    for cargo, lista in zip(propios, posibles, strict=True):
        if lista is None:
            fila = _fila(cargo, "por_revisar", "Al cargo le falta el valor o la fecha.")
        elif not lista:
            fila = _fila(cargo, "sin_pedido", "Ningún pedido bajado corresponde: es de otra cuenta, es anterior a lo bajado o su factura pide revisión.")
        elif len(lista) > 1:
            fila = _fila(cargo, "ambiguo", "Varios pedidos tienen ese valor y fechas cercanas.", candidatos=lista)
        elif asignado[lista[0]] > _valor(buenos[lista[0]]["total"]):
            fila = _fila(cargo, "ambiguo", "Hay más cargos de los que explica ese pedido: puede haber una devolución o un cobro repetido.", candidatos=lista)
        else:
            fila = _fila(cargo, "emparejado", "Mismo valor que el pedido o que sus envíos, y fecha dentro del margen.", lista[0])
        salida.append(fila)
    con_cargo = {n for f in salida for n in (f["pedido"], *f["candidatos"]) if n}
    for pedido in pedidos:
        if pedido["pedido"] not in con_cargo:
            motivo = "Ningún cargo leído lo pide." if confiable(pedido) else "Su factura no cuadra o no se leyó bien: hay que mirarla."
            salida.append({"tipo": "pedido", "estado": "sin_cargo" if confiable(pedido) else "factura_por_revisar", "motivo": motivo, "cargo": None,
                           "pedido": pedido["pedido"], "candidatos": [], "importe": pedido.get("total"), "moneda": pedido.get("moneda")})
    return salida


def _cuenta(categoria):
    hallada = re.search(r"\b\d{4}\b", str(categoria or ""))
    return hallada.group(0) if hallada else ""


def filas_inventario(pedidos, cruce):
    """Las filas propuestas, siempre con la misma clave. Se deja fuera el pedido cuyos cargos son todos de otra cuenta contable."""
    cuentas = {}
    for fila in cruce:
        if fila["estado"] == "emparejado":
            cuentas.setdefault(fila["pedido"], set()).add(_cuenta(fila.get("categoria")))
    salida = []
    for pedido in pedidos:
        de_este = cuentas.get(pedido["pedido"], {""})
        if "" not in de_este and not de_este & set(CUENTAS_DE_EQUIPO):
            continue
        general = [] if confiable(pedido) else ["La factura no cuadra o no se leyó bien."]
        if not de_este <= set(CUENTAS_DE_EQUIPO):
            general.append("No se sabe si es compra de equipo: falta la cuenta contable de su cargo, o tiene varias.")
        for articulo in pedido.get("articulos") or []:
            cantidad, dudas = articulo.get("cantidad"), list(general)
            if _PAQUETE.search(articulo.get("descripcion") or ""):
                dudas.append("Viene en paquete: decidir si entra por unidad o por paquete.")
            if not cantidad:
                dudas.append("No se leyó la cantidad.")
            if articulo.get("precio") is None:
                dudas.append("No se leyó el precio.")
            unidades = 1 if not cantidad or _PAQUETE.search(articulo.get("descripcion") or "") else int(cantidad)
            for unidad in range(1, unidades + 1):
                salida.append({"clave": f"{pedido['pedido']}-{articulo['linea']}-{unidad}", "pedido": pedido["pedido"], "comercio": "Amazon",
                               "fecha": pedido.get("fecha"), "articulo": articulo.get("descripcion"),
                               "cantidad": 1 if unidades > 1 else cantidad, "costo_unitario": articulo.get("precio"), "moneda": pedido.get("moneda"),
                               "cuenta_contable": ", ".join(sorted(c for c in de_este if c)), "subcategoria": "", "estado": "", "ubicacion": "",
                               "serial": "", "revisar": " ".join(dudas)})
    return salida
