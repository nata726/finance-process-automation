"""Lee los datos de una factura con reglas fijas, sin modelo. Lo que no se encuentra queda en None.

El texto puede venir del PDF (la etiqueta pegada después del valor) o de un OCR (primero la etiqueta, y la tabla
en celdas). Las reglas aceptan las dos formas. Lo leído pasa después por `validar_factura.validar`.
"""

import re
import unicodedata
from datetime import datetime

from control_saldos import numero

_NUMERO = r"\d[\d.,]*"
# Una línea de producto: código, descripción, cantidad «EA» y entre cuatro y seis valores seguidos. No depende de que
# empiece el renglón: un OCR puede entregar toda la tabla corrida.
_LINEA = re.compile(r"(?<![\d.,])\d{6,}[ \t|]+(?P<descripcion>(?:(?!\d{6,})[^\n])+?)[ \t|]+(?P<cantidad>\d+)[ \t|]*EA\b"
                    r"(?P<resto>(?:[ \t|]+\(?\d[\d.,]*\)?%?){4,6})")
_VALOR = re.compile(r"\(?\d[\d.,]*\)?%?")


# El código de pedido de Adobe: dos letras, varios dígitos y dos a cuatro letras. Un OCR puede separarlo de su
# etiqueta (lee las dos columnas del encabezado mezcladas); por su forma se reconoce igual.
_PEDIDO = PEDIDO_ADOBE = r"[A-Z]{2}\d{8,}[A-Z]{2,4}"


def _uno(patron, texto):
    hallado = re.search(patron, texto)
    return hallado.group(1) if hallado else None


def _fecha(texto):
    try:
        return datetime.strptime(texto.title(), "%d-%b-%Y").date()
    except (ValueError, AttributeError):
        return None


def _campo(etiqueta, valor, texto):
    """El valor de una etiqueta: pegado antes en la misma línea, después en la misma línea, o en la línea anterior."""
    for patron in (rf"({valor})[ \t]*{etiqueta}", rf"{etiqueta}[ \t|:]*({valor})", rf"({valor})\s*\n\s*{etiqueta}"):
        hallado = re.search(patron, texto)
        if hallado:
            return hallado.group(1)
    return None


def _lineas(texto):
    """Cada producto: cantidad, precio, descuento si lo hay, valor, impuestos y total de la línea."""
    lineas = []
    for hallada in _LINEA.finditer(texto):
        valores = [v for v in _VALOR.findall(hallada["resto"]) if not v.endswith("%")]
        descuento = None
        if len(valores) == 5 and valores[1].startswith("("):
            descuento = abs(numero(valores.pop(1)))
        if len(valores) != 4:
            continue
        precio, neto, impuestos, total = (numero(v) for v in valores)
        lineas.append({"descripcion": hallada["descripcion"].strip(" |"), "cantidad": numero(hallada["cantidad"]),
                       "precio": precio, "descuento": descuento, "neto": neto, "impuestos": impuestos, "total": total})
    return lineas


_DINERO = r"\$[ \t]*(\d[\d,]*\.\d{2})"
_FECHA_LARGA = r"([A-Z][a-z]+ \d{1,2}, \d{4})"
_FIN_DEL_NOMBRE = re.compile(r"\b(?:Sold by|Supplied by|Condition:|Business Price|Seller Credentials)")


def _fecha_larga(texto):
    try:
        return datetime.strptime(texto, "%B %d, %Y").date()
    except (ValueError, TypeError):
        return None


def _monto(etiqueta, texto):
    return numero(_uno(rf"{etiqueta}:\s*{_DINERO}", texto))


def _articulos(texto):
    """Cada «2 of: artículo … $10.00». Con cero o varios valores no se adivina el precio: queda en None."""
    partes = re.split(r"(?m)^[ \t]*(\d+) of:[ \t]*", re.split(r"Shipping Address:|Item\(s\) Subtotal:", texto)[0])
    articulos = []
    for cantidad, cuerpo in zip(partes[1::2], partes[2::2], strict=True):
        precios = re.findall(_DINERO, cuerpo)
        nombre = _FIN_DEL_NOMBRE.split(re.sub(_DINERO, " ", cuerpo))[0]
        articulos.append({"cantidad": int(cantidad), "descripcion": " ".join(nombre.split()),
                          "precio": numero(precios[0]) if len(precios) == 1 else None})
    return articulos


def leer_amazon(texto):
    """La factura de un pedido de Amazon, separada por envíos. `pendiente`: todavía falta despachar algo."""
    texto = unicodedata.normalize("NFKC", texto)  # el PDF junta algunas letras en una sola («ﬁ»)
    pedido = _uno(r"order number:\s*(\d{3}-\d{7}-\d{7})", texto) or _uno(r"Order #\s*(\d{3}-\d{7}-\d{7})", texto)
    partes = re.split(rf"Shipped on {_FECHA_LARGA}", texto.split("Payment information")[0])
    envios = [{"fecha": _fecha_larga(dia), "articulos": _articulos(cuerpo), "subtotal": _monto(r"Item\(s\) Subtotal", cuerpo),
               "neto": _monto("Total before tax", cuerpo), "impuestos": _monto("(?:Sales|Estimated) Tax", cuerpo),
               "total": _monto("Total for This Shipment", cuerpo)} for dia, cuerpo in zip(partes[1::2], partes[2::2], strict=True)]
    suma = lambda campo: sum(e[campo] for e in envios) if envios and all(e[campo] is not None for e in envios) else None  # noqa: E731
    total = _monto("(?:Order|Grand) Total", texto)
    return {"numero": pedido, "fecha": _fecha_larga(_uno(rf"Order Placed:\s*{_FECHA_LARGA}", texto)), "desde": None, "hasta": None,
            "pedido": pedido, "moneda": "USD" if total is not None else None, "total": total, "neto": suma("neto"),
            "impuestos": suma("impuestos"), "lineas": [], "envios": envios,
            "pendiente": bool(re.search(r"Not Yet Shipped|Preparing for Shipment|Shipping now", texto, re.I))}


def leer_adobe(texto):
    """Factura de Adobe. Las fechas vienen como 23-NOV-2026."""
    periodo = re.search(r"Service Term:\s*(\S+)\s+to\s+(\S+)", texto)
    total = re.search(rf"GRAND TOTAL \((\w{{3}})\)[\s|]*({_NUMERO})", texto)
    neto = re.search(rf"NET AMOUNT \(\w{{3}}\)[\s|]*({_NUMERO})", texto)
    impuestos = re.search(rf"IMPUESTOS[^\n\d]*({_NUMERO})", texto)
    return {"numero": _campo("N[uú]mero de factura", r"\d{6,}", texto),
            "fecha": _fecha(_campo("Fecha de la factura", r"\d{2}-[A-Za-z]{3}-\d{4}", texto)),
            "desde": _fecha(periodo.group(1)) if periodo else None,
            "hasta": _fecha(periodo.group(2)) if periodo else None,
            "pedido": _campo("Orden de compra", _PEDIDO, texto) or _uno(rf"\b({_PEDIDO})\b", texto),
            "moneda": total.group(1) if total else None,
            "total": numero(total.group(2)) if total else None,
            "neto": numero(neto.group(1)) if neto else None,
            "impuestos": numero(impuestos.group(1)) if impuestos else None,
            "lineas": _lineas(texto)}
