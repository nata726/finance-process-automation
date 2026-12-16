import json
import os
import threading
from pathlib import Path

import pytest

os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(Path.home() / "hermes-ensayo-t4/navegadores"))

from acceso import leer_millas
from portal_millas import CLAVE, CODIGO, USUARIO, crear_portal

ACCESO = {"usuario": USUARIO, "clave": CLAVE}
DATOS = {"saldo": 12345, "calificables_totales": 6500, "calificables_con_la_aerolinea": 8000}


@pytest.fixture
def entrar(tmp_path):
    abiertos = []

    def hacer(situacion="normal", **opciones):
        portal = crear_portal(situacion)
        abiertos.append(portal)
        threading.Thread(target=portal.serve_forever, daemon=True).start()
        hacer.portal, hacer.captura = portal, tmp_path / "x.png"
        return leer_millas(f"http://127.0.0.1:{portal.server_port}", hacer.captura, espera=opciones.pop("espera", 5), **opciones)
    yield hacer
    for portal in abiertos:
        portal.shutdown()


def persona(pagina, que):
    if que == "clave":
        pagina.locator('[data-prueba="usuario"]').fill(USUARIO)
        pagina.locator('[data-prueba="clave"]').fill(CLAVE)
    else:
        pagina.locator('[data-prueba="codigo"]').fill(CODIGO)
    pagina.locator("button").click()


def test_la_persona_escribe_clave_y_codigo(entrar):
    resultado = entrar(al_pedir=persona)
    assert resultado["datos"] == DATOS, "los dos progresos no se confunden"
    assert entrar.captura.stat().st_size > 1000


def test_acceso_guardado_y_codigo_de_la_persona(entrar):
    pedidos = []
    resultado = entrar(acceso=ACCESO, al_pedir=lambda p, que: (pedidos.append(que), persona(p, que)))
    assert resultado["datos"] == DATOS and pedidos == ["codigo"]
    assert not any(secreto in json.dumps(resultado) for secreto in (CLAVE, CODIGO, USUARIO))


def test_acceso_guardado_sin_codigo_no_necesita_a_nadie(entrar):
    assert entrar("sin_codigo", acceso=ACCESO)["datos"] == DATOS


def test_si_nadie_escribe_el_codigo_espera_y_avisa(entrar):
    resultado = entrar(acceso=ACCESO, espera=1)
    assert resultado["estado"] == "requiere_persona" and "codigo" in resultado["motivo"]


def test_clave_equivocada_se_intenta_una_sola_vez(entrar):
    assert entrar(acceso={**ACCESO, "clave": "otra"})["estado"] == "detenido"
    assert entrar.portal.intentos == 1


@pytest.mark.parametrize("situacion, estado", [("bloqueado", "bloqueado"), ("pagina_cambiada", "detenido"),
                                               ("dato_ilegible", "detenido"), ("otro_formulario", "detenido")])
def test_ante_lo_inesperado_se_detiene(entrar, situacion, estado):
    resultado = entrar(situacion, acceso=ACCESO, al_pedir=persona)
    assert resultado["estado"] == estado and "datos" not in resultado
    assert not entrar.captura.exists()


def test_la_sesion_no_se_guarda_entre_usos(entrar):
    pedidos = []
    for _ in range(2):
        entrar(acceso=ACCESO, al_pedir=lambda p, que: (pedidos.append(que), persona(p, que)))
    assert pedidos == ["codigo", "codigo"]


def test_solo_este_equipo(tmp_path):
    assert leer_millas("https://ejemplo.invalid", tmp_path / "x.png")["estado"] == "detenido"
