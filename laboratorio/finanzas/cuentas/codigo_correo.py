"""Le pregunta a n8n si ya llegó al correo el código que pidió el sitio («Finanzas · Códigos de Amazon»).

n8n busca una vez y responde en la misma llamada; aquí se repite la pregunta cada 15 segundos, hasta 90. Así nadie
tiene que llamar a este equipo desde internet. Si no llega, o n8n falla, la persona lo escribe en la ventana.
El código y la clave no se imprimen, no se guardan y no van en la traza.
"""

import json
import re
import time
import urllib.error
import urllib.request
from datetime import UTC, datetime
from urllib.parse import urlsplit

A_MANO = {"no_llego": "El código no llegó al correo que lee n8n.", "n8n_no_responde": "n8n no respondió.",
          "n8n_no_acepta_la_clave": "n8n no aceptó la clave guardada en el Llavero."}


class _SinDesvios(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *_):
        return None  # la clave va en la llamada: no se sigue a otra dirección


class CodigoDelCorreo:
    def __init__(self, url, clave, decir=print, cada=15, hasta=90, reloj=time.monotonic, simulado=None):
        """`simulado`: el código del portal inventado; n8n lo manda por correo una vez y después lo lee."""
        partes = urlsplit(url)
        if not (partes.scheme == "https" and partes.hostname or partes.scheme == "http" and partes.hostname == "127.0.0.1"):
            raise ValueError("la dirección del flujo de códigos tiene que ser https")
        self._url, self._clave, self._decir, self._cada, self._hasta = url, clave, decir, cada, hasta
        self._reloj, self._simulado, self._practica = reloj, simulado, simulado is not None
        self._desde = self._inicio = self._ultima = None
        self._cerrado, self._traza = False, {"entregado": False, "ejecucion": "", "motivo": "", "segundos": None}

    def traza(self):
        return dict(self._traza)

    def _dejar(self, motivo):
        self._cerrado, self._traza["motivo"] = True, motivo
        self._decir(f"{A_MANO[motivo]} Escríbelo tú en la ventana.")

    def __call__(self):
        """Lo llama el agente mientras ve la pantalla del código. Devuelve el código una vez, o None."""
        if self._cerrado:
            return None
        ahora = self._reloj()
        if self._inicio is not None:
            self._traza["segundos"] = round(ahora - self._inicio)  # cuánto se lleva esperando el código
        if self._inicio is None:
            self._inicio, self._desde = ahora, datetime.now(UTC).isoformat(timespec="seconds")
            self._decir("El sitio pidió un código. n8n lo busca en el correo; si lo tienes a mano, escríbelo en la ventana.")
        if ahora - self._inicio >= self._hasta:
            return self._dejar(self._traza["motivo"] or "no_llego")
        if self._ultima is not None and ahora - self._ultima < self._cada:
            return None
        self._ultima = ahora
        cuerpo = {"desde": self._desde, "simulacion": self._practica}
        if self._simulado:
            cuerpo["codigo_simulado"], self._simulado = self._simulado, None
        pedido = urllib.request.Request(self._url, data=json.dumps(cuerpo).encode(), method="POST", headers={
            "Authorization": f"Bearer {self._clave}", "Content-Type": "application/json"})
        try:
            with urllib.request.build_opener(_SinDesvios).open(pedido, timeout=20) as respuesta:
                dato = json.loads(respuesta.read().decode())
            codigo, ejecucion = str(dato.get("codigo") or ""), str(dato.get("ejecucion") or "")
        except urllib.error.HTTPError as error:
            if error.code in (401, 403):
                return self._dejar("n8n_no_acepta_la_clave")
            self._traza["motivo"] = "n8n_no_responde"
            return None
        except (OSError, ValueError, AttributeError):
            self._traza["motivo"] = "n8n_no_responde"
            return None
        self._traza["motivo"], self._traza["ejecucion"] = "", ejecucion[:40] if ejecucion.isalnum() else ""
        if not re.fullmatch(r"[0-9]{6}", codigo):
            return None
        self._cerrado, self._traza["entregado"] = True, True
        self._decir("n8n encontró el código en el correo.")
        return codigo
