"""Lee los datos de una factura en PDF con reglas fijas, sin modelo. Lo que no se encuentra queda en None."""

import re
from datetime import datetime

from control_saldos import numero


def _fecha(texto):
    try:
        return datetime.strptime(texto.title(), "%d-%b-%Y").date()
    except (ValueError, AttributeError):
        return None


def _uno(patron, texto):
    hallado = re.search(patron, texto)
    return hallado.group(1) if hallado else None


def leer_adobe(texto):
    """Factura de Adobe: la etiqueta va pegada después del valor, y las fechas vienen como 23-NOV-2026."""
    periodo = re.search(r"Service Term:\s*(\S+)\s+to\s+(\S+)", texto)
    total = re.search(r"GRAND TOTAL \((\w{3})\)\s*([\d.,]+)", texto)
    return {"numero": _uno(r"(\d{6,})\s*Número de factura", texto),
            "fecha": _fecha(_uno(r"(\d{2}-[A-Za-z]{3}-\d{4})\s*Fecha de la factura", texto)),
            "desde": _fecha(periodo.group(1)) if periodo else None,
            "hasta": _fecha(periodo.group(2)) if periodo else None,
            "pedido": _uno(r"(\S+?)\s*Orden de compra", texto),
            "moneda": total.group(1) if total else None,
            "total": numero(total.group(2)) if total else None}
