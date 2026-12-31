"""Sube a Drive las facturas bajadas, por el webhook de n8n «Finanzas · Facturas a Drive». Una vez cada una.

Cada PDF viaja con su huella: n8n la busca en Drive antes de guardar, así un corte no deja dos copias. La factura queda
«en Drive» solo si la huella de lo guardado es la misma.

n8n guarda el archivo en la carpeta Facturas y responde con el enlace, que queda anotado en el registro. Si la
subida falla, la factura sigue pendiente y se reintenta en la siguiente corrida.
"""

import hashlib
import json
import urllib.error
import urllib.request
import uuid
from pathlib import Path


def _enviar(ruta, url, clave):
    contenido = ruta.read_bytes()
    huella = hashlib.sha256(contenido).hexdigest()
    borde = uuid.uuid4().hex
    cuerpo = (f'--{borde}\r\nContent-Disposition: form-data; name="archivo"; filename="{ruta.name}"\r\n'
              "Content-Type: application/pdf\r\n\r\n").encode() + contenido + f"\r\n--{borde}--\r\n".encode()
    pedido = urllib.request.Request(url, data=cuerpo, method="POST", headers={
        "Authorization": f"Bearer {clave}", "X-Huella": huella, "Content-Type": f"multipart/form-data; boundary={borde}"})
    with urllib.request.urlopen(pedido, timeout=90) as respuesta:  # noqa: S310 - la dirección es la de n8n, configurada
        dato = json.loads(respuesta.read().decode() or "{}")
    return dato.get("enlace") if dato.get("huella") == huella else ""


def subir_pendientes(registro, proveedor, carpeta, url, clave):
    pendientes = registro.sin_subir(proveedor)
    if not url:
        return {"drive": "pendiente", "subidas": 0, "pendientes": len(pendientes)}
    subidas, sin_archivo = 0, 0
    for factura in pendientes:
        if not (Path(carpeta) / (factura["archivo"] or "")).is_file():
            sin_archivo += 1  # se vuelve a bajar en la siguiente corrida; no frena a las demás
            continue
        try:
            enlace = _enviar(Path(carpeta) / factura["archivo"], url, clave)
        except (urllib.error.URLError, OSError, ValueError):
            return {"drive": "falló", "subidas": subidas, "pendientes": len(pendientes) - subidas}
        if not enlace:
            return {"drive": "falló", "subidas": subidas, "pendientes": len(pendientes) - subidas}
        registro.anotar_enlace(proveedor, factura["clave"], enlace)
        subidas += 1
    if sin_archivo:
        return {"drive": "incompleto", "subidas": subidas, "pendientes": sin_archivo, "sin_archivo": sin_archivo}
    return {"drive": "subidas", "subidas": subidas, "pendientes": 0}


class Destino:
    """La carpeta compartida, por el flujo «Finanzas · Suscripciones a Drive»: proveedor / mes / cuenta. Solo agrega."""

    def __init__(self, url, clave):
        self._url, self._clave = url, clave

    def _pedir(self, campos, archivo=None):
        borde = uuid.uuid4().hex
        cuerpo = b"".join(f'--{borde}\r\nContent-Disposition: form-data; name="{c}"\r\n\r\n{v}\r\n'.encode() for c, v in campos.items())
        if archivo is not None:
            cuerpo += (f'--{borde}\r\nContent-Disposition: form-data; name="archivo"; filename="{campos["nombre"]}"\r\n'
                       "Content-Type: application/pdf\r\n\r\n").encode() + archivo + b"\r\n"
        pedido = urllib.request.Request(self._url, data=cuerpo + f"--{borde}--\r\n".encode(), method="POST", headers={
            "Authorization": f"Bearer {self._clave}", "Content-Type": f"multipart/form-data; boundary={borde}"})
        with urllib.request.urlopen(pedido, timeout=120) as respuesta:  # noqa: S310 - la dirección es la de n8n, configurada
            return json.loads(respuesta.read().decode() or "{}")

    def comprobar(self):
        """None si se puede guardar, o el motivo. Se pregunta antes de entrar a ninguna cuenta."""
        if not self._url or not self._clave:
            return "Falta configurar la dirección o la clave del flujo de Drive."
        try:
            return None if self._pedir({"accion": "comprobar"}).get("puede_guardar") is True else "n8n no puede guardar en la carpeta compartida."
        except urllib.error.HTTPError as error:
            return "n8n no aceptó la clave." if error.code in (401, 403) else f"El flujo de Drive no respondió bien ({error.code})."
        except (OSError, ValueError):
            return "No se pudo hablar con n8n."

    def guardar(self, ruta, proveedor, mes, cuenta, nombre):
        """El enlace del documento en su carpeta, o None. Solo vale si lo guardado es idéntico."""
        contenido = Path(ruta).read_bytes()
        huella = hashlib.sha256(contenido).hexdigest()
        try:
            dato = self._pedir({"accion": "guardar", "proveedor": proveedor, "mes": mes, "cuenta": cuenta, "nombre": nombre, "huella": huella}, contenido)
        except (OSError, ValueError):
            return None
        return dato.get("enlace") if dato.get("huella") == huella else None
