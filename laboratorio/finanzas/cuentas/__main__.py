"""Baja las facturas nuevas de una cuenta:  uv run python -m cuentas adobe   (o adobe:teamadmin)

Varias a la vez:  FACTURAS_CUENTAS="adobe:uno, adobe:dos" uv run python -m cuentas adobe:todas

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
    if len(sys.argv) > 1 and sys.argv[1] == "revalidar":  # uv run python -m cuentas revalidar adobe
        from .correr import revalidar

        print(json.dumps(revalidar(sys.argv[2] if len(sys.argv) > 2 else "adobe"), ensure_ascii=False))
        sys.exit(0)
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "adobe"))
