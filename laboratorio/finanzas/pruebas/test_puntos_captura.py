"""Entrar a un programa de práctica, leer su actividad y llevarla al comprobador."""

import json
import os
import threading
from pathlib import Path

import pytest

os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(Path.home() / "hermes-ensayo-t4/navegadores"))

from acceso import leer_millas
from capturar import PAGINA, ejemplo, leer_actividad
from portal_millas import CLAVE, CODIGO, USUARIO, crear_portal
from test_acceso import persona
from test_puntos import ESPERADO


@pytest.fixture
def capturar(tmp_path):
    abiertos = []

    def hacer(filas, situacion="normal"):
        portal = crear_portal(situacion, filas)
        abiertos.append(portal)
        threading.Thread(target=portal.serve_forever, daemon=True).start()
        return leer_millas(f"http://127.0.0.1:{portal.server_port}", tmp_path / "x.png", espera=5, al_pedir=persona,
                           leer=leer_actividad)
    yield hacer
    for portal in abiertos:
        portal.shutdown()


def test_lo_capturado_da_el_mismo_resultado_que_el_ejemplo(capturar):
    datos = ejemplo()
    for cuenta in datos["cuentas"]:
        leido = capturar(cuenta["filas"])
        assert leido["estado"] == "leido" and leido["datos"] == cuenta["filas"]
        assert not any(secreto in json.dumps(leido) for secreto in (CLAVE, CODIGO, USUARIO))
        cuenta["filas"] = leido["datos"]
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        pagina = navegador.new_page()
        pagina.goto(PAGINA.as_uri())
        salida = pagina.evaluate("""d => Comprobador.evaluar(Comprobador.leerVuelos(d.vuelos.join('\\n'), 'dm').vuelos,
            d.cuentas.map(c => ({...c, ...Comprobador.leerActividad(c.filas.join('\\n'), 'dm')})),
            {hoy: d.hoy, programas: {lifemiles: {espera: 8, meses: 12, empresa: false}, aadvantage: {espera: 5, meses: 12, empresa: true}}})
            .map(r => [r.id, Comprobador.RESULTADOS[r.resultado]])""", datos)
        navegador.close()
    assert dict(salida) == ESPERADO


@pytest.mark.parametrize("situacion, estado", [("bloqueado", "bloqueado"), ("pagina_cambiada", "detenido")])
def test_si_la_pagina_bloquea_o_cambia_no_entrega_datos(capturar, situacion, estado):
    leido = capturar(["Fecha;Millas", "2026-12-03;410"], situacion)
    assert leido["estado"] == estado and "datos" not in leido


def test_una_cuenta_sin_tabla_de_actividad_se_detiene(capturar):
    assert capturar(None)["estado"] == "detenido"


def test_el_texto_de_la_cuenta_no_es_codigo_para_el_portal(capturar):
    malo = "2026-12-03;<script>alert(1)</script>;;;410"
    assert capturar(["Fecha;Concepto;Ruta;Tiquete;Millas", malo])["datos"][1] == malo
