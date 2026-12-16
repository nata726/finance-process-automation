"""Trae el extracto del portal con un recorrido fijo. No improvisa y no ve claves.

El conductor solo puede pedir «trae el extracto»: no elige direcciones ni acciones.
"""

import os
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import Error, TimeoutError, sync_playwright

LIMITE = 2 * 1024 * 1024


def _mismo_sitio(url, portal):
    a, b = urlsplit(url), urlsplit(portal)
    return (a.scheme, a.hostname, a.port) == (b.scheme, b.hostname, b.port) and not a.username


def traer_extracto(portal, destino, trabajo):
    """Descarga el CSV a `destino`. Ante cualquier cosa inesperada, se detiene y lo dice."""
    if urlsplit(portal).hostname not in ("127.0.0.1", "localhost"):
        return {"estado": "detenido", "motivo": "el ensayo solo admite un portal de este equipo"}
    destino, parcial = Path(destino), Path(trabajo) / ".extracto-descargado"
    parcial.parent.mkdir(parents=True, exist_ok=True)
    try:
        with sync_playwright() as pw:
            navegador = pw.chromium.launch(headless=True)
            try:
                contexto = navegador.new_context(accept_downloads=False, service_workers="block")
                contexto.route("**/*", lambda ruta: ruta.continue_() if _mismo_sitio(ruta.request.url, portal)
                               and ruta.request.method == "GET" else ruta.abort())
                pagina = contexto.new_page()
                pagina.set_default_timeout(5000)
                pagina.goto(f"{portal}/sesion-de-la-persona")
                if pagina.locator('[data-prueba="pide-codigo"]').count():
                    return {"estado": "requiere_persona", "motivo": "el portal pide un código; lo pone el titular"}
                enlace = pagina.locator('[data-prueba="descargar"]')
                if enlace.count() != 1:
                    return {"estado": "detenido", "motivo": "la página cambió y no se improvisa"}
                direccion = enlace.evaluate("e => e.href")
                if not _mismo_sitio(direccion, portal):
                    return {"estado": "detenido", "motivo": "la descarga apunta a otro sitio"}
                # Misma sesión, sin redirecciones y sin que el navegador escriba en el disco.
                respuesta = contexto.request.get(direccion, max_redirects=0, timeout=5000)
                if respuesta.status != 200 or "text/csv" not in respuesta.headers.get("content-type", ""):
                    return {"estado": "detenido", "motivo": "la descarga no es el extracto esperado"}
                contenido = respuesta.body()
            finally:
                navegador.close()
    except TimeoutError:
        return {"estado": "detenido", "motivo": "el portal no respondió a tiempo"}
    except Error as error:
        return {"estado": "detenido", "motivo": f"el navegador falló: {str(error).splitlines()[0][:120]}"}
    if not 0 < len(contenido) <= LIMITE:
        return {"estado": "detenido", "motivo": "el archivo está vacío o es demasiado grande"}
    parcial.write_bytes(contenido)
    os.replace(parcial, destino)
    return {"estado": "descargado"}
