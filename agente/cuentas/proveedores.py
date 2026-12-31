"""Qué se puede hacer hoy con cada proveedor. La lógica mensual de Adobe no se aplica a los demás: cada uno dice su unidad.

- `estado`: «operación» (con entrega real), «prueba» (solo con páginas inventadas), «supervisado» (entra una persona), «manual» (la
  persona trae el archivo), «propuesto» o «por confirmar». Estar en la lista no es tener acceso.
- `destino`: la carpeta autorizada para sus documentos. Sin ella no sale nada: nómina y viajes necesitan su propia decisión.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Politica:
    nombre: str
    estado: str
    unidad: str  # qué es un documento que se debe: lo que se cuenta y se busca
    documentos: tuple
    destino: str | None = None


CATALOGO = {
    "adobe": Politica("Adobe", "operación", "cuenta y mes", ("factura", "recibo"), "suscripciones"),
    "amazon": Politica("Amazon", "prueba", "pedido", ("factura",)),
    "amazon-business": Politica("Amazon Business", "por confirmar", "organización y pedido", ("factura", "nota de crédito")),
    "uber": Politica("Uber", "propuesto", "viaje", ("recibo",)),
    "lyft": Politica("Lyft", "propuesto", "viaje", ("recibo",)),
    "gusto": Politica("Gusto", "propuesto", "corrida de nómina", ("resumen",)),
    "lifemiles": Politica("LifeMiles", "supervisado", "movimiento", ("movimientos",), "fidelidad"),
    "aadvantage": Politica("AAdvantage", "manual", "movimiento", ("movimientos",)),
    "expedia": Politica("Expedia", "propuesto", "reserva", ("comprobante",)),
    "airbnb": Politica("Airbnb", "propuesto", "reserva", ("comprobante",)),
    "booking": Politica("Booking", "por confirmar", "reserva", ("comprobante",)),
    "avianca": Politica("Avianca", "por confirmar", "trayecto", ()),
    "iberia": Politica("Iberia", "por confirmar", "trayecto", ()),
    "practica": Politica("Práctica", "prueba", "cuenta y mes", ("factura", "recibo"), "suscripciones"),
}


def exigir_destino(proveedor, destino, tipo):
    """Lanza ValueError si ese documento no tiene autorizada esa carpeta."""
    politica = CATALOGO.get(proveedor)
    if not politica or not politica.destino or politica.destino != destino or tipo not in politica.documentos:
        raise ValueError(f"No hay una carpeta autorizada para {tipo} de {proveedor}.")
