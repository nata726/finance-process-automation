"""El agente de cuentas contra un portal inventado: entra, maneja el código, baja las facturas y no repite.

Usa un navegador real (playwright) y un portal de práctica en un puerto local. Nada sale a internet.
"""

import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
from playwright.sync_api import sync_playwright

from integraciones.cuentas import portal_practica
from integraciones.cuentas.factura_pdf import leer_adobe
from integraciones.cuentas.navegacion import Proveedor, obtener
from integraciones.cuentas.registro import Registro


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
    from integraciones.cuentas import correr as corrida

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


# --- El acceso solo se escribe en el sitio del proveedor, y un fallo al escribir no lo delata -----------------

FORMULARIO = ("<!doctype html><html lang=es><meta charset=utf-8><title>Ingreso</title><body>"
              "<form method=post action=/recibe><input type=email name=username>"
              "<input type=password name=clave {extra}><button>Entrar</button></form></body></html>")


class _Sitio(BaseHTTPRequestHandler):
    """Un sitio de prueba. Pedido como «localhost» redirige a «127.0.0.1»: para el navegador es otro sitio."""
    recibido = []

    def do_GET(self):
        if self.path == "/" and self.headers.get("Host", "").startswith("localhost"):
            self.send_response(302)
            self.send_header("Location", f"http://127.0.0.1:{self.server.server_port}/ingreso")
            self.end_headers()
            return
        cuerpo = FORMULARIO.format(extra="disabled" if self.path == "/apagado" else "").encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_POST(self):
        type(self).recibido.append(self.rfile.read(int(self.headers.get("Content-Length") or 0)))
        self.send_response(200)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *_):
        pass


@pytest.fixture
def sitio():
    _Sitio.recibido = []
    servidor = ThreadingHTTPServer(("127.0.0.1", 0), _Sitio)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    yield servidor.server_port
    servidor.shutdown()
    servidor.server_close()


def _entrar(p, base, entrada="/"):
    proveedor = Proveedor("prueba", f"{base}{entrada}", f"{base}/facturas", ("/login",), f"{base}/cuenta", leer_adobe)
    return obtener(p["pagina"], proveedor, (portal_practica.USUARIO, portal_practica.CLAVE), p["registro"],
                   p["carpeta"], limite=6, pausa=200, decir=lambda *_: None)


def test_no_escribe_el_acceso_en_un_sitio_que_no_es_el_del_proveedor(practica, sitio):
    r = _entrar(practica, f"http://localhost:{sitio}")
    assert r["estado"] == "otro_sitio"
    assert _Sitio.recibido == []
    assert practica["pagina"].locator("input[type=email]").input_value() == ""
    assert practica["pagina"].locator("input[type=password]").input_value() == ""


def test_si_no_puede_escribir_se_detiene_sin_delatar_la_clave(practica, sitio):
    practica["pagina"].set_default_timeout(1500)
    r = _entrar(practica, f"http://127.0.0.1:{sitio}", entrada="/apagado")
    assert r["estado"] == "no_se_pudo_escribir"
    assert portal_practica.CLAVE not in str(r)
