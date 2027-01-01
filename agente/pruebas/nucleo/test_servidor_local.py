"""El servidor del asistente solo atiende al propio equipo (panel, chat y supervisor), no a cualquier sitio web."""

import json
from pathlib import Path

import pytest
import servidor_local
from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

AQUI = Path(__file__).resolve().parents[2] / "nucleo"
AJENA = "https://pagina-ajena.invalid"


@pytest.mark.parametrize(("archivo", "ruta"), [("langgraph.json", "./servidor_local.py:app"),
                                               ("configuracion/practica/langgraph.json", "../../servidor_local.py:app")])
def test_la_configuracion_pone_el_filtro_y_no_abre_a_cualquier_origen(archivo, ruta):
    http = json.loads((AQUI / archivo).read_text(encoding="utf-8")).get("http", {})
    assert http.get("app") == ruta
    assert sorted(http["cors"]["allow_origins"]) == sorted(servidor_local.ORIGENES)
    assert "allow_origin_regex" not in http["cors"]
    assert http.get("disable_mcp") is True and http.get("disable_a2a") is True


@pytest.mark.parametrize(("equipo", "origen", "pasa"), [
    ("127.0.0.1:2024", None, True),                      # el chat, el panel y el supervisor llaman sin origen
    ("localhost:2025", "http://localhost:3000", True),   # la página del chat
    ("127.0.0.1:2024", "http://127.0.0.1:8791", True),   # la página del panel
    ("127.0.0.1:2024", AJENA, False),                    # una página cualquiera abierta en el navegador
    ("127.0.0.1:2024", "null", False),
    ("pagina-ajena.invalid:2024", None, False),          # otro nombre que apunta a este equipo
    ("", None, False),
])
def test_solo_pasa_lo_que_viene_del_propio_equipo(equipo, origen, pasa):
    assert servidor_local.permitido(equipo, origen) is pasa


def test_una_pagina_ajena_no_puede_escribir_ni_a_ciegas():
    recibidas = []

    async def anotar(peticion):
        recibidas.append(await peticion.body())
        return PlainTextResponse("hecho")

    aplicacion = Starlette(routes=[Route("/threads", anotar, methods=["POST"])],
                           middleware=[Middleware(servidor_local.SoloEsteEquipo)])
    cliente = TestClient(aplicacion, base_url="http://127.0.0.1:2024")
    ajena = cliente.post("/threads", content="{}", headers={"Origin": AJENA, "Content-Type": "text/plain"})
    assert ajena.status_code == 403 and recibidas == []
    assert cliente.post("/threads", content="{}").status_code == 200 and recibidas == [b"{}"]
