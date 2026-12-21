"""El agente de cuentas contra un portal inventado: entra, maneja el código, baja las facturas y no repite.

Usa un navegador real (playwright) y un portal de práctica en un puerto local. Nada sale a internet.
"""

import pytest
from playwright.sync_api import sync_playwright

from cuentas import portal_practica
from cuentas.agente import obtener
from cuentas.registro import Registro


@pytest.fixture
def practica(tmp_path):
    portal = portal_practica.encender()
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        pagina = navegador.new_context(accept_downloads=True).new_page()
        yield {"portal": portal, "pagina": pagina, "registro": Registro(tmp_path / "facturas.sqlite"),
               "carpeta": tmp_path / "facturas"}
        navegador.close()
    portal.apagar()


def correr(p, **cambios):
    opciones = {"acceso": (portal_practica.USUARIO, portal_practica.CLAVE), "pedir_codigo": lambda: portal_practica.CODIGO,
                "limite": 20, "pausa": 200, "decir": lambda *_: None, **cambios}
    return obtener(p["pagina"], p["portal"].proveedor, registro=p["registro"], carpeta=p["carpeta"], **opciones)


def test_entra_con_codigo_y_baja_las_facturas(practica):
    r = correr(practica)
    assert (r["estado"], r["nuevas"], r["ya_estaban"]) == ("completado", 3, 0)
    assert sorted(a.name for a in practica["carpeta"].iterdir()) == [
        "practica-2026-09-23-9990000001.pdf", "practica-2026-10-23-9990000002.pdf", "practica-2026-11-23-9990000003.pdf"]
    assert "codigo" in r["pantallas"] and "clave" in r["pantallas"]


def test_la_segunda_vez_no_repite_lo_ya_bajado(practica):
    correr(practica)
    r = correr(practica)
    assert (r["estado"], r["nuevas"], r["ya_estaban"]) == ("completado", 0, 3)
    assert "codigo" not in r["pantallas"]  # la ventana ya es de confianza: no pide código otra vez


def test_sin_codigo_queda_esperando_y_no_baja_nada(practica):
    r = correr(practica, pedir_codigo=lambda: None, limite=4)
    assert r["estado"] == "falta_codigo" and r["nuevas"] == 0


def test_una_clave_que_el_sitio_no_acepta_no_se_reintenta(practica):
    r = correr(practica, acceso=(portal_practica.USUARIO, "otra-clave"))
    assert r["estado"] == "clave_rechazada"
    assert practica["portal"].intentos_de_clave == 1


def test_ante_un_captcha_se_detiene(practica):
    practica["portal"].captcha = True
    r = correr(practica)
    assert r["estado"] == "captcha" and r["nuevas"] == 0


def test_el_resultado_no_trae_la_clave_el_codigo_ni_importes(practica):
    r = str(correr(practica))
    for secreto in (portal_practica.CLAVE, portal_practica.CODIGO, "10.70"):
        assert secreto not in r


def test_si_el_sitio_cambia_de_tabla_a_tarjetas_sigue_bajando_sin_repetir(practica):
    # En una ventana angosta el sitio real muestra tarjetas en lugar de filas, y antepone «Order number:».
    correr(practica)
    practica["portal"].tarjetas = True
    practica["portal"].extra = True  # aparece una factura nueva
    r = correr(practica)
    assert (r["estado"], r["nuevas"], r["ya_estaban"]) == ("completado", 1, 3)


def test_la_corrida_de_practica_usa_un_codigo_nuevo_y_baja_las_facturas(tmp_path, monkeypatch):
    from cuentas import correr as corrida

    monkeypatch.setenv("FACTURAS_PRACTICA", "1")
    monkeypatch.setenv("FACTURAS_PRACTICA_OCULTA", "1")
    monkeypatch.setenv("FACTURAS_PRACTICA_BASE", str(tmp_path))
    vistos = []

    def pedir_codigo(simulado=None):
        vistos.append(simulado)
        return simulado  # como si el correo hubiera llegado enseguida
    r = corrida.correr("practica", pedir_codigo, decir=lambda *_: None)
    assert (r["estado"], r["nuevas"]) == ("completado", 3) and "drive" not in r
    assert vistos and vistos[0] != portal_practica.CODIGO and len(vistos[0]) == 6 and vistos[0].isdigit()
    assert vistos[0] not in str(r)
