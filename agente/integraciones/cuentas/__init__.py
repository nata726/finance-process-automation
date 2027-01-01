"""Habilidad «obtener facturas de una cuenta»: entra a la cuenta de un proveedor, baja cada factura y la registra.

Lo que hoy hace a mano el Project Manager con los recibos que no llegan por correo. Solo para cuentas bajo
autoridad documentada y sitios cuyas condiciones de uso lo permiten.
"""

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
for _carpeta in ("procesos", "integraciones/puntos"):
    if str(RAIZ / _carpeta) not in sys.path:
        sys.path.insert(0, str(RAIZ / _carpeta))
