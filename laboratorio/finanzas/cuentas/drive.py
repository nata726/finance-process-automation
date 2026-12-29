"""Sube a Drive las facturas bajadas, por el webhook de n8n «Finanzas · Facturas a Drive». Una vez cada una.

n8n guarda el archivo en la carpeta Facturas y responde con el enlace, que queda anotado en el registro. Si la
subida falla, la factura sigue pendiente y se reintenta en la siguiente corrida.
"""

import json
import urllib.error
import urllib.request
import uuid
from pathlib import Path


def _enviar(ruta, url, clave):
    borde = uuid.uuid4().hex
    cuerpo = (f'--{borde}\r\nContent-Disposition: form-data; name="archivo"; filename="{ruta.name}"\r\n'
              "Content-Type: application/pdf\r\n\r\n").encode() + ruta.read_bytes() + f"\r\n--{borde}--\r\n".encode()
    pedido = urllib.request.Request(url, data=cuerpo, method="POST", headers={
        "Authorization": f"Bearer {clave}", "Content-Type": f"multipart/form-data; boundary={borde}"})
    with urllib.request.urlopen(pedido, timeout=90) as respuesta:  # noqa: S310 - la dirección es la de n8n, configurada
        return json.loads(respuesta.read().decode() or "{}").get("enlace") or ""


def subir_pendientes(registro, proveedor, carpeta, url, clave):
    pendientes = registro.sin_subir(proveedor)
    if not url:
        return {"drive": "pendiente", "subidas": 0, "pendientes": len(pendientes)}
    subidas = 0
    for factura in pendientes:
        try:
            enlace = _enviar(Path(carpeta) / factura["archivo"], url, clave)
        except (urllib.error.URLError, OSError, ValueError):
            return {"drive": "falló", "subidas": subidas, "pendientes": len(pendientes) - subidas}
        if not enlace:
            return {"drive": "falló", "subidas": subidas, "pendientes": len(pendientes) - subidas}
        registro.anotar_enlace(proveedor, factura["clave"], enlace)
        subidas += 1
    return {"drive": "subidas", "subidas": subidas, "pendientes": 0}
