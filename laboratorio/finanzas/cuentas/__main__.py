"""Baja las facturas nuevas de una cuenta:  uv run python -m cuentas adobe   (o adobe:teamadmin)

Usa una ventana de Chrome propia, que queda abierta y conserva la sesión: así el sitio casi nunca pide código.
Si lo pide, la persona lo escribe en esa ventana. El acceso sale del Llavero del Mac.
"""

import json
import sys

from .agente import PROVEEDORES
from .correr import correr, valido


def main(nombre):
    if not valido(nombre):
        raise SystemExit(f"Proveedor desconocido: {nombre}. Hay: {', '.join(PROVEEDORES)}, y otra cuenta va como adobe:<nombre>.")
    resultado = correr(nombre)
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    return 0 if resultado["estado"] == "completado" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "adobe"))
