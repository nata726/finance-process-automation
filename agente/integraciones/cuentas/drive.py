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
from dataclasses import dataclass
from http.client import HTTPException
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


TIPOS = {".pdf": "application/pdf", ".csv": "text/csv", ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"}
CARPETAS = {"lifemiles": "LifeMiles"}  # las que no se llaman igual que el proveedor con mayúscula


@dataclass(frozen=True)
class Recibido:
    """Qué dijo Drive de una entrega: confirmada, por_verificar, conflicto o fallida. `origen`: quién calculó la huella."""
    estado: str
    enlace: str = ""
    remoto: str = ""
    origen: str = ""
    creado: bool = False
    motivo: str = ""


class Destino:
    """La carpeta compartida, por el flujo «Finanzas · Suscripciones a Drive»: proveedor / mes / cuenta. Solo agrega."""

    def __init__(self, url, clave):
        self._url, self._clave, self.contrato = url, clave, 1

    def _pedir(self, campos, archivo=None):
        borde = uuid.uuid4().hex
        cuerpo = b"".join(f'--{borde}\r\nContent-Disposition: form-data; name="{c}"\r\n\r\n{v}\r\n'.encode() for c, v in campos.items())
        if archivo is not None:
            cuerpo += (f'--{borde}\r\nContent-Disposition: form-data; name="archivo"; filename="{campos["nombre"]}"\r\n'
                       f"Content-Type: {TIPOS[Path(campos['nombre']).suffix]}\r\n\r\n").encode() + archivo + b"\r\n"
        pedido = urllib.request.Request(self._url, data=cuerpo + f"--{borde}--\r\n".encode(), method="POST", headers={
            "Authorization": f"Bearer {self._clave}", "Content-Type": f"multipart/form-data; boundary={borde}"})
        with urllib.request.urlopen(pedido, timeout=120) as respuesta:  # noqa: S310 - la dirección es la de n8n, configurada
            return json.loads(respuesta.read().decode() or "{}")

    def comprobar(self):
        """None si se puede guardar, o el motivo. Se pregunta antes de entrar a ninguna cuenta. También dice qué contrato habla el flujo."""
        if not self._url or not self._clave:
            return "Falta configurar la dirección o la clave del flujo de Drive."
        try:
            dato = self._pedir({"accion": "comprobar"})
        except urllib.error.HTTPError as error:
            return "n8n no aceptó la clave." if error.code in (401, 403) else f"El flujo de Drive no respondió bien ({error.code})."
        except (OSError, ValueError, HTTPException):
            return "No se pudo hablar con n8n."
        self.contrato = 2 if dato.get("contrato") == 2 else 1
        return None if dato.get("puede_guardar") is True else "n8n no puede guardar en la carpeta compartida."

    @staticmethod
    def _campos(fila, accion):
        """Lo que identifica la entrega. Sin correos ni importes. El flujo anterior solo mira los que conoce."""
        campos = {"accion": accion, "contrato": 2, "entrega": fila["entrega"], "destino": fila["destino"], "trabajo": fila["trabajo"], "corrida": fila["corrida"],
                  "empresa": fila["empresa"], "proveedor": CARPETAS.get(fila["proveedor"], fila["proveedor"].capitalize()), "cuenta_interna": fila["cuenta"], "cuenta": fila["carpeta"],
                  "mes": fila["periodo"], "tipo": fila["tipo"], "referencia": fila["referencia"], "version": fila["version"], "nombre": fila["nombre"],
                  "tipo_contenido": TIPOS[Path(fila["nombre"]).suffix], "huella": fila["huella"]}
        return {c: "" if v is None else v for c, v in campos.items()}

    def buscar(self, fila):
        """¿Ya está en Drive? Sirve cuando se perdió la respuesta: no manda el archivo. None si no está.

        El flujo anterior no sabe buscar. Ahí también se devuelve None: al recibirlo otra vez, compara el contenido y no lo repite."""
        if self.contrato < 2:
            return None
        return self._entender(fila, lambda: self._pedir(self._campos(fila, "consultar")))

    def entregar(self, fila, ruta):
        return self._entender(fila, lambda: self._pedir(self._campos(fila, "guardar"), Path(ruta).read_bytes()))

    def _entender(self, fila, pedir):
        """La respuesta, en un `Recibido`. Solo está confirmada si la huella la calculó Drive y es la del archivo."""
        try:
            dato = pedir()
        except urllib.error.HTTPError as error:  # con un 5xx pudo alcanzar a guardarlo; con un 4xx no lo aceptó
            return Recibido("por_verificar", motivo="sin_respuesta") if error.code >= 500 else Recibido("fallida", motivo="no_aceptada")
        except (OSError, ValueError, HTTPException) as error:
            nunca_salio = isinstance(getattr(error, "reason", error), ConnectionRefusedError)
            return Recibido("fallida" if nunca_salio else "por_verificar", motivo="sin_conexion" if nunca_salio else "sin_respuesta")
        enlace = str(dato.get("enlace") or "")
        if dato.get("contrato") == 2:
            resultado = dato.get("resultado")
            if resultado in ("conflicto", "destino_ambiguo"):
                return Recibido("conflicto", motivo=resultado)
            if resultado == "no_esta" and dato.get("entrega") == fila["entrega"]:
                return None
            bien = resultado in ("creado", "ya_estaba") and dato.get("entrega") == fila["entrega"] and dato.get("huella_remota") == fila["huella"]
            return Recibido("confirmada", enlace, str(dato.get("id") or ""), "drive", resultado == "creado") if bien and enlace else Recibido(
                "por_verificar", motivo="sin_prueba")
        # El flujo publicado compara con la huella que calcula Drive y lo dice con `ya_estaba`. Sin eso, solo devolvió lo que recibió.
        if enlace and dato.get("huella") == fila["huella"] and isinstance(dato.get("ya_estaba"), bool):
            return Recibido("confirmada", enlace, enlace.partition("/d/")[2].partition("/")[0], "contrato_1", not dato["ya_estaba"])
        return Recibido("por_verificar", motivo="sin_prueba")
