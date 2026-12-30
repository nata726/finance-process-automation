"""Entra a un programa de millas y lee tres datos. Solo lee, y no improvisa.

Empieza siempre en la dirección exacta de entrada. La clave la escribe la persona en la
ventana, o la toma este código de un acceso guardado; el código de verificación siempre
lo escribe la persona. Un modelo nunca recibe la clave, el código ni la página: solo el
resultado. Ante un bloqueo se detiene: no lo elude.
"""

import re
import time
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from playwright.sync_api import Error, sync_playwright

DATOS = {"saldo": "saldo", "calificables_totales": "calificables-totales",
         "calificables_con_la_aerolinea": "calificables-aerolinea"}
NUMERO = re.compile(r"\d{1,3}(,\d{3})*")


def _sitio(url):
    partes = urlsplit(url)
    return partes.scheme, partes.hostname, partes.port


def _hay(pagina, nombre):
    return pagina.locator(f'[data-prueba="{nombre}"]').count() == 1


def _entrar_con_acceso(pagina, portal, acceso):
    """Rellena la clave solo si la página y el destino del formulario son del sitio esperado."""
    destino = pagina.locator('[data-prueba="clave"]').evaluate("e => e.form.action")
    if _sitio(pagina.url) != _sitio(portal) or _sitio(urljoin(pagina.url, destino)) != _sitio(portal):
        return False
    pagina.locator('[data-prueba="usuario"]').fill(acceso["usuario"])
    pagina.locator('[data-prueba="clave"]').fill(acceso["clave"])
    pagina.locator('[data-prueba="entrar"]').click()
    return True


def _leer(pagina):
    leidos = {}
    for nombre, marca in DATOS.items():
        texto = pagina.locator(f'[data-prueba="{marca}"]').inner_text().strip() if _hay(pagina, marca) else ""
        if not NUMERO.fullmatch(texto):
            return None
        leidos[nombre] = int(texto.replace(",", ""))
    return leidos


def leer_millas(portal, captura, acceso=None, visible=False, espera=180, al_pedir=lambda pagina, que: None,
                leer=_leer, video=None):
    """`espera` son los segundos que se da a la persona. `al_pedir` la representa en las pruebas.

    `leer` saca los datos de la cuenta abierta y `video` es la carpeta donde se graba la pantalla."""
    if urlsplit(portal).hostname != "127.0.0.1":
        return {"estado": "detenido", "motivo": "el ensayo solo admite un portal de este equipo"}
    try:
        with sync_playwright() as pw:
            navegador = pw.chromium.launch(headless=not visible, **({"channel": "chrome"} if visible else {}))
            try:
                # Contexto nuevo: no usa el perfil de la persona ni guarda la sesión.
                contexto = navegador.new_context(service_workers="block", record_video_dir=video)
                contexto.route("**/*", lambda ruta: ruta.continue_()
                               if _sitio(ruta.request.url) == _sitio(portal) else ruta.abort())
                pagina = contexto.new_page()
                pagina.set_default_timeout(5000)
                respuesta = pagina.goto(f"{portal}/entrar")
                if respuesta is None or respuesta.status in (401, 403, 429):
                    return {"estado": "bloqueado", "motivo": "el sitio no admite este navegador; no se insiste"}
                uso_acceso, pedidos, limite = False, set(), time.monotonic() + espera
                while not _hay(pagina, "cuenta"):
                    if _hay(pagina, "rechazado"):
                        return {"estado": "detenido", "motivo": "el sitio rechazó el acceso; no se reintenta"}
                    falta = next((m for m in ("clave", "codigo") if _hay(pagina, m)), None)
                    if falta is None:
                        pagina.wait_for_timeout(300)
                        if any(_hay(pagina, m) for m in ("cuenta", "clave", "codigo", "rechazado")):
                            continue
                        return {"estado": "detenido", "motivo": "la página cambió y no se improvisa"}
                    if falta == "clave" and acceso and not uso_acceso:
                        uso_acceso = True
                        if not _entrar_con_acceso(pagina, portal, acceso):
                            return {"estado": "detenido", "motivo": "el formulario envía la clave a otro sitio"}
                        continue
                    if falta not in pedidos:
                        pedidos.add(falta)
                        al_pedir(pagina, falta)
                    if time.monotonic() > limite:
                        return {"estado": "requiere_persona", "motivo": f"falta que la persona escriba: {falta}"}
                    pagina.wait_for_timeout(200)
                datos = leer(pagina)
                if datos is None:
                    return {"estado": "detenido", "motivo": "un dato no se pudo leer; no se adivina"}
                pagina.screenshot(path=str(captura))
                return {"estado": "leido", "datos": datos, "captura": Path(captura).name}
            finally:
                for abierto in navegador.contexts:  # sin esto, el video queda a medias
                    abierto.close()
                navegador.close()
    except Error as error:
        return {"estado": "detenido", "motivo": f"el navegador se cerró o falló ({type(error).__name__})"}


if __name__ == "__main__":
    import threading

    from portal_millas import CLAVE, CODIGO, USUARIO, crear_portal

    servidor = crear_portal()
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    carpeta = Path(__file__).resolve().parent / "salidas"
    carpeta.mkdir(exist_ok=True)
    print(f"Se abre una ventana. Escribe tú estos datos inventados:\n  Usuario: {USUARIO}\n  Clave:   {CLAVE}\n"
          f"  Código:  {CODIGO}\nTienes tres minutos.")
    resultado = leer_millas(f"http://127.0.0.1:{servidor.server_port}", carpeta / "login.png", visible=True)
    print(f"\n{resultado['estado'].upper()}: {resultado.get('datos') or resultado['motivo']}")
    if "captura" in resultado:
        print(f"Captura para comprobarlo: {carpeta / resultado['captura']}")
