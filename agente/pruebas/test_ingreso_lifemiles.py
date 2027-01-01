"""Entrar a LifeMiles cuando la ventana quedó en otra página del sitio, por ejemplo la de inicio.

Pasó el 2026-12-18: la pestaña estaba en www.lifemiles.com y el enlace «Correo o número Lifemiles» no
respondía al clic, así que la revisión se detuvo. Navegador falso: no abre ningún sitio.
"""

import sys
from pathlib import Path

from playwright.sync_api import Error

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "integraciones" / "puntos"))
import agente_millas as agente  # noqa: E402

INICIO = "https://www.lifemiles.com/"
ACTIVIDAD = "https://www.lifemiles.com/account/activity"
SSO = "https://sso.lifemiles.com/auth/realms/lifemiles/protocol/openid-connect/auth"


class Elemento:
    def __init__(self, pagina, nombre):
        self.pagina, self.nombre = pagina, nombre
        self.first = self

    def count(self):
        return 1 if self.pagina.hay(self.nombre) else 0

    def is_visible(self):
        return self.pagina.hay(self.nombre)

    def fill(self, _texto):
        self.pagina.escrito.append(self.nombre)

    def click(self, timeout=None):
        self.pagina.clics.append(self.nombre)
        self.pagina.pulsar(self.nombre)


class Pagina:
    """Imita lo justo de LifeMiles: inicio con un enlace que no responde, ingreso y actividad."""

    def __init__(self, url):
        self.url, self.visitas, self.clics, self.escrito = url, [], [], []
        self.frames = [self]
        self.formulario = False

    def hay(self, nombre):
        en_sso = self.url.startswith(SSO)
        return {"#username": en_sso and self.formulario, "#password": en_sso and self.formulario,
                "#login-button": en_sso and self.formulario,
                "Correo o número Lifemiles": self.url in (INICIO, SSO) and not self.formulario}.get(nombre, False)

    def pulsar(self, nombre):
        if nombre == "Correo o número Lifemiles":
            if self.url == INICIO:
                raise Error("Locator.click: Timeout 30000ms exceeded.")
            self.formulario = True
        elif nombre == "#login-button":
            self.url = ACTIVIDAD

    def locator(self, selector):
        return Elemento(self, selector)

    def get_by_text(self, texto, exact=False):
        return Elemento(self, texto)

    def goto(self, url, **_):
        self.visitas.append(url)
        self.url = SSO if url == ACTIVIDAD else url

    def wait_for_timeout(self, _ms):
        pass

    def bring_to_front(self):
        pass


class Contexto:
    def __init__(self, pagina):
        self.pages = [pagina]


class Navegador:
    def __init__(self, pagina):
        self.contexts = [Contexto(pagina)]


class Playwright:
    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


def _preparar(monkeypatch, pagina):
    monkeypatch.setattr(agente, "sync_playwright", lambda: Playwright())
    monkeypatch.setattr(agente, "_conectar", lambda pw, a: Navegador(pagina))


def test_si_la_ventana_quedo_en_el_inicio_va_a_la_cuenta_y_entra(monkeypatch):
    pagina = Pagina(INICIO)
    _preparar(monkeypatch, pagina)
    resultado = agente.ingresar({"modo": "lifemiles"}, ("usuario-de-prueba", "clave-de-prueba"), espera=5)
    assert resultado == "lista"
    assert pagina.visitas == [ACTIVIDAD]
    assert pagina.escrito == ["#username", "#password"]


def test_si_el_enlace_no_responde_no_tumba_la_revision(monkeypatch):
    pagina = Pagina(SSO)
    pagina.pulsar = lambda nombre: (_ for _ in ()).throw(Error("Locator.click: Timeout 3000ms exceeded."))
    _preparar(monkeypatch, pagina)
    try:
        agente.ingresar({"modo": "lifemiles"}, ("usuario-de-prueba", "clave-de-prueba"), espera=0.01)
    except agente.Alto as alto:
        assert "formulario de ingreso" in str(alto)
    else:
        raise AssertionError("debía detenerse con un motivo claro")
