"""Filtro del servidor del asistente: solo atiende al propio equipo.

El servidor no pide clave, así que cualquier página abierta en el navegador podría hablarle. Este filtro rechaza
toda petición que traiga el origen de una página que no sea el panel o el chat locales, y toda la que llegue con
otro nombre de equipo. Los programas del equipo (chat, panel, supervisor) llaman sin origen y pasan.

En un servidor compartido esto no basta: ahí hace falta identificar a quien llama.
"""

from urllib.parse import urlsplit

from starlette.applications import Starlette
from starlette.responses import PlainTextResponse

EQUIPO = {"127.0.0.1", "localhost", "::1"}
# Las páginas del panel y del chat. La misma lista va en `http.cors.allow_origins` de los dos `langgraph.json`.
ORIGENES = ("http://127.0.0.1:8791", "http://localhost:8791", "http://127.0.0.1:3000", "http://localhost:3000")


def permitido(equipo, origen):
    """¿Se atiende esta petición? `equipo` y `origen` son sus cabeceras Host y Origin."""
    try:
        nombre = urlsplit(f"//{equipo}").hostname if equipo else None
    except ValueError:
        return False
    return nombre in EQUIPO and (origen is None or origen in ORIGENES)


class SoloEsteEquipo:
    """Va delante de todas las rutas del servidor, sin tocar las respuestas que sí pasan."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            cabeceras = {nombre.decode("latin-1"): valor.decode("latin-1") for nombre, valor in scope["headers"]}
            if not permitido(cabeceras.get("host", ""), cabeceras.get("origin")):
                rechazo = PlainTextResponse("El asistente solo atiende al propio equipo.", status_code=403)
                await rechazo(scope, receive, send)
                return
        await self.app(scope, receive, send)


app = Starlette()
app.add_middleware(SoloEsteEquipo)
