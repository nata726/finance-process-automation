"""Las cinco órdenes del agente, con una ventana y una cuenta de práctica propias de la prueba."""

import json
import os
import socket
import stat
import subprocess
import sys
from pathlib import Path

import pytest

os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(Path.home() / "hermes-ensayo-t4/navegadores"))

import agente_millas as agente
from playwright.sync_api import sync_playwright
from portal_millas import CLAVE, CODIGO, USUARIO


def _libre():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture
def base(tmp_path, monkeypatch):
    ejecutable = next(Path(os.environ["PLAYWRIGHT_BROWSERS_PATH"]).glob("chromium_headless_shell-*/*/chrome-headless-shell"))
    (tmp_path / "datos").mkdir()
    opciones = {"modo": "practica", "puerto": _libre(), "puerto_practica": _libre(), "navegador": [str(ejecutable)],
                "abrir_archivos": False}
    (tmp_path / "datos/ajustes.json").write_text(json.dumps(opciones))
    monkeypatch.setattr(agente, "BASE", tmp_path)
    monkeypatch.setenv("PUNTOS_BASE", str(tmp_path))
    yield tmp_path, opciones
    agente.ejecutar("cerrar")


def en_la_ventana(opciones, hacer):
    """Lo que haría la persona, fuera del agente."""
    with sync_playwright() as pw:
        navegador = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{opciones['puerto']}")
        return hacer(navegador.contexts[0].pages[-1])


def entrar(pagina):
    pagina.locator('[data-prueba="usuario"]').fill(USUARIO)
    pagina.locator('[data-prueba="clave"]').fill(CLAVE)
    pagina.locator("button").click()
    pagina.locator('[data-prueba="codigo"]').fill(CODIGO)
    pagina.locator("button").click()
    pagina.locator('[data-prueba="actividad"]').wait_for()


def modo(base, opciones, **cambios):
    (base / "datos/ajustes.json").write_text(json.dumps({**opciones, **cambios}))


def test_recorrido_completo(base):
    carpeta, opciones = base
    assert "Entra tú" in agente.ejecutar("abrir")
    assert "Falta iniciar sesión" in agente.ejecutar("puntos")
    en_la_ventana(opciones, entrar)
    salida = agente.ejecutar("puntos")
    assert salida.startswith("2 de 6 vuelos tienen sus puntos registrados.")
    assert "NO REGISTRADO  2026-11-12  BOG-CTG" in salida and "hasta el 2027-11-12" in salida
    assert "NO SE PUEDE SABER  2026-09-10  BOG-LIM" in salida
    assert "Leí 3 movimientos" in agente.ejecutar("leer")
    guardado = carpeta / "datos/actividad-practica.json"
    assert stat.S_IMODE(guardado.stat().st_mode) == 0o600
    assert not any(s in guardado.read_text() for s in (CLAVE, CODIGO, USUARIO))
    assert "cerrada" in agente.ejecutar("cerrar")
    assert "No hay una ventana abierta" in agente.ejecutar("puntos")
    assert "No había ninguna" in agente.ejecutar("cerrar")


def test_explorar_describe_sin_mostrar_datos(base):
    carpeta, opciones = base
    agente.ejecutar("abrir")
    en_la_ventana(opciones, entrar)
    en_la_ventana(opciones, lambda p: p.evaluate("""() => document.body.insertAdjacentHTML('beforeend',
        '<h2>Hola, Fulana Detal 998877</h2><button>Canjear 5.000 millas de Fulana</button><button aria-expanded="false">Octubre 2026</button>')"""))
    salida = agente.ejecutar("explorar")
    todo = salida + (carpeta / "datos/exploracion.json").read_text(encoding="utf-8")
    for dato in ("Fulana", "Detal", "998877", "5.000", "12,345", "1340000000001", "BOG", "2026-12-03", "410", USUARIO):
        assert dato not in todo
    assert "Columnas: Fecha, Concepto, Ruta, Tiquete, Millas" in salida
    assert "Secciones sin desplegar: 1" in salida and "Fechas: 3" in salida


def test_no_lee_otros_sitios_y_explica_american(base):
    _, opciones = base
    agente.ejecutar("abrir")
    ir = lambda url: lambda p: (p.route("**/*", lambda r: r.fulfill(body="<h1>Actividad</h1>", content_type="text/html")), p.goto(url))
    en_la_ventana(opciones, ir("https://www.ejemplo.invalid/"))
    assert "otra página" in agente.ejecutar("leer")
    en_la_ventana(opciones, ir("https://www.aa.com/loyalty"))
    for orden in ("leer", "explorar", "puntos"):
        assert "American no se lee" in agente.ejecutar(orden)


@pytest.mark.parametrize("url, vale", [
    ("https://www.lifemiles.com/account", True), ("https://lifemiles.com/", True), ("http://www.lifemiles.com/", False),
    ("https://lifemiles.com.malo.invalid/", False), ("https://malolifemiles.com/", False), ("https://www.aa.com/", False)])
def test_sitios_permitidos(url, vale):
    assert agente._permitida(url, {"modo": "lifemiles"}) is vale


@pytest.mark.parametrize("cuerpo, esperado", [
    ("<h1>Access Denied</h1>", "bloqueó"), ("<h1>Estrenamos página</h1>", "no reconozco ningún movimiento"), ("", "vacía")])
def test_ante_lo_inesperado_se_detiene(base, cuerpo, esperado):
    carpeta, opciones = base
    agente.ejecutar("abrir")
    en_la_ventana(opciones, entrar)
    en_la_ventana(opciones, lambda p: p.evaluate("h => { document.body.innerHTML = h }", cuerpo))
    assert esperado in agente.ejecutar("puntos")
    assert not (carpeta / "datos/actividad-practica.json").exists()


def test_vuelos_de_la_persona(base):
    carpeta, opciones = base
    modo(carpeta, opciones, modo="lifemiles")
    assert "Faltan tus vuelos" in agente.ejecutar("puntos")
    (carpeta / "vuelos-lifemiles.csv").write_text("fecha;ruta;tiquete\n2026-12-03;BOG-MDE;\n")
    assert agente._vuelos({"modo": "lifemiles"}).splitlines()[1] == "LifeMiles;Titular;2026-12-03;BOG-MDE;"


def test_no_usa_una_ventana_ajena(base):
    _, opciones = base
    with socket.create_server(("127.0.0.1", opciones["puerto"])):
        assert "Otra ventana de Chrome" in agente.ejecutar("leer")
        assert "No había ninguna" in agente.ejecutar("cerrar")


def test_por_la_linea_de_ordenes(base):
    orden = [sys.executable, agente.__file__]
    assert "No hay una ventana" in subprocess.run([*orden, "puntos"], capture_output=True, text=True).stdout
    assert subprocess.run([*orden, "borrar"], capture_output=True).returncode != 0


def test_el_modelo_no_recibe_el_resultado():
    from acciones import sin_detalle
    assert sin_detalle("1 de 3 vuelos tienen sus puntos registrados.\n\nNO REGISTRADO  2026-11-12  BOG-CTG") == \
        "Revisión hecha. El resultado se ve escribiendo /puntos."
    assert sin_detalle("Leí 3 movimientos, desde el 2026-09-01.") == "Lectura hecha. El resumen se ve escribiendo /leer."
    assert sin_detalle("Falta iniciar sesión.") == "Falta iniciar sesión."


def _cerrar_pestanas(opciones):
    import urllib.request
    raiz = f"http://127.0.0.1:{opciones['puerto']}/json"
    for hoja in json.load(urllib.request.urlopen(raiz + "/list")):
        if hoja["type"] == "page":
            urllib.request.urlopen(f"{raiz}/close/{hoja['id']}").read()


def test_si_cierran_la_ventana_se_puede_abrir_otra(base):
    """En Mac, el navegador sigue vivo sin ventanas y así no admite conexiones."""
    _, opciones = base
    agente.ejecutar("abrir")
    _cerrar_pestanas(opciones)
    assert "No hay una ventana abierta" in agente.ejecutar("puntos")
    assert "Entra tú" in agente.ejecutar("abrir")
    en_la_ventana(opciones, entrar)
    assert agente.ejecutar("puntos").startswith("2 de 6")
    _cerrar_pestanas(opciones)
    assert "cerrada" in agente.ejecutar("cerrar")


def test_no_confunde_otro_programa_con_la_cuenta_de_practica(base):
    _, opciones = base
    with socket.create_server(("127.0.0.1", opciones["puerto_practica"])):
        assert "ocupado por otro programa" in agente.ejecutar("abrir")


def test_un_fallo_dice_la_causa_y_queda_anotado(base, monkeypatch):
    carpeta, _ = base
    def romper(a):
        raise agente.Error("Causa de prueba\nCall log: detalle")
    monkeypatch.setitem(agente.ORDENES, "abrir", romper)
    assert "Causa de prueba" in agente.ejecutar("abrir") and "Call log" not in agente.ejecutar("abrir")
    assert "detalle" in (carpeta / "datos/errores.log").read_text()
