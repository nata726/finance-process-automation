"""El código de Amazon que llega por correo, y la traza de cada corrida. Todo inventado: ni n8n ni Amazon reales."""

import json
import sqlite3
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest
from openpyxl import load_workbook

from integraciones.cuentas import codigo_correo, portal_amazon
from integraciones.cuentas import correr as corrida
from integraciones.cuentas.registro import Registro

CLAVE, CODIGO = "clave-inventada-de-n8n", "918273"


class N8nInventado:
    """Responde como el flujo «Códigos de Amazon»: `respuestas` en orden; la última se repite."""

    def __init__(self, *respuestas):
        self.pedidos, este, cola = [], self, list(respuestas)

        class Manejador(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def do_POST(self):
                este.pedidos.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                estado, cuerpo = cola.pop(0) if len(cola) > 1 else cola[0]
                if self.headers.get("Authorization") != f"Bearer {CLAVE}":
                    estado, cuerpo = 403, {}
                self.send_response(estado)
                self.end_headers()
                self.wfile.write(json.dumps(cuerpo).encode())
        self.servidor = HTTPServer(("127.0.0.1", 0), Manejador)
        self.url = f"http://127.0.0.1:{self.servidor.server_address[1]}/webhook/x"
        threading.Thread(target=self.servidor.serve_forever, daemon=True).start()


NO, SI = (200, {"estado": "sin_codigo", "codigo": "", "ejecucion": "71"}), (200, {"estado": "listo", "codigo": CODIGO, "ejecucion": "72"})


@pytest.fixture
def n8n():
    abiertos = []

    def abrir(*respuestas):
        abiertos.append(N8nInventado(*respuestas))
        return abiertos[-1]
    yield abrir
    for a in abiertos:
        a.servidor.shutdown()
        a.servidor.server_close()


class Reloj:
    ahora = 0.0

    def __call__(self):
        return self.ahora


def cliente(url, clave=CLAVE, **mas):
    reloj, avisos = Reloj(), []
    return codigo_correo.CodigoDelCorreo(url, clave, decir=avisos.append, reloj=reloj, **mas), reloj, avisos


def test_pregunta_cada_15_segundos_y_entrega_el_codigo_una_vez(n8n):
    servidor = n8n(NO, SI)
    pedir, reloj, _ = cliente(servidor.url)
    assert pedir() is None and pedir() is None and len(servidor.pedidos) == 1  # todavía no toca preguntar otra vez
    reloj.ahora = 15
    assert pedir() == CODIGO and pedir() is None
    assert len(servidor.pedidos) == 2 and servidor.pedidos[0]["desde"] == servidor.pedidos[1]["desde"]
    assert pedir.traza() == {"entregado": True, "ejecucion": "72", "motivo": "", "segundos": 15}


def test_si_no_llega_en_90_segundos_se_lo_deja_a_la_persona(n8n):
    servidor = n8n(NO)
    pedir, reloj, avisos = cliente(servidor.url)
    for reloj.ahora in range(0, 200, 5):
        assert pedir() is None
    assert len(servidor.pedidos) == 6 and sum("Escríbelo tú" in a for a in avisos) == 1
    assert pedir.traza() == {"entregado": False, "ejecucion": "71", "motivo": "no_llego", "segundos": 90}


@pytest.mark.parametrize("respuesta, clave, motivo", [
    ((500, {}), CLAVE, "n8n_no_responde"), (SI, "otra-clave", "n8n_no_acepta_la_clave"),
    ((200, {"estado": "listo", "codigo": "12a", "ejecucion": "9"}), CLAVE, "no_llego")])
def test_si_n8n_falla_no_se_cae_y_dice_por_que(n8n, respuesta, clave, motivo):
    pedir, reloj, avisos = cliente(n8n(respuesta).url, clave)
    for reloj.ahora in range(0, 100, 15):
        assert pedir() is None
    assert pedir.traza()["motivo"] == motivo and not [a for a in avisos if clave in a]


def test_con_la_clave_rechazada_no_insiste(n8n):
    servidor = n8n(SI)
    pedir, reloj, _ = cliente(servidor.url, "otra-clave")
    for reloj.ahora in range(0, 100, 15):
        pedir()
    assert len(servidor.pedidos) == 1


def test_solo_llama_a_direcciones_seguras():
    for mala in ("http://ejemplo.test/webhook/x", "file:///etc/hosts", ""):
        with pytest.raises(ValueError):
            codigo_correo.CodigoDelCorreo(mala, CLAVE)


# --- De punta a punta, con el portal inventado --------------------------------------------------------------------

@pytest.fixture
def entorno(tmp_path, monkeypatch):
    for nombre, valor in {"FACTURAS_PRACTICA": "1", "FACTURAS_PRACTICA_OCULTA": "1", "FACTURAS_PRACTICA_BASE": str(tmp_path)}.items():
        monkeypatch.setenv(nombre, valor)
    monkeypatch.delenv("FACTURAS_DIAS", raising=False)
    return tmp_path / "amazon"


def test_n8n_entrega_el_codigo_y_la_corrida_queda_anotada(entorno, monkeypatch, n8n):
    # Usa playwright.
    servidor, avisos = n8n(NO, SI), []
    monkeypatch.setenv("FACTURAS_PRACTICA_CODIGO", "n8n")
    monkeypatch.setattr(corrida, "_codigo_nuevo", lambda: CODIGO)
    monkeypatch.setattr(corrida, "codigo_del_correo", lambda nombre, decir, **mas: codigo_correo.CodigoDelCorreo(
        servidor.url, CLAVE, decir, cada=0.5, **mas))
    r = corrida.correr("practica:amazon", decir=avisos.append)
    assert (r["estado"], r["nuevas"]) == ("completado", 3)
    assert servidor.pedidos[0]["codigo_simulado"] == CODIGO and "codigo_simulado" not in servidor.pedidos[1]  # un solo correo
    fila = Registro(entorno.parent / "facturas.sqlite").corridas()[0]
    assert (fila["estado"], fila["codigo_por"], fila["ejecucion"], fila["vistos"], fila["nuevas"]) == ("completado", "n8n", "72", 12, 3)
    assert fila["corrida"] == r["corrida"] and fila["fin"] >= fila["inicio"] and "@" in fila["cuenta"]
    assert "codigo" in fila["pantallas"] and fila["comprobacion"] == "no"
    # Cada factura dice en qué corrida entró, y ni la clave ni el código quedan en ningún lado.
    with sqlite3.connect(entorno.parent / "facturas.sqlite") as c:
        assert {x[0] for x in c.execute("SELECT corrida FROM facturas")} == {r["corrida"]}
    todo = str(r) + str(avisos) + str(fila)
    assert not [s for s in (CLAVE, CODIGO, portal_amazon.CLAVE, portal_amazon.USUARIO) if s in todo]
    assert CODIGO.encode() not in (entorno.parent / "facturas.sqlite").read_bytes()


def test_una_cuenta_sin_pedidos_pasa_y_deja_el_excel_con_titulos(entorno, monkeypatch):
    # Usa playwright.
    monkeypatch.setattr(portal_amazon.Portal, "_lista", lambda *_: "<h1>Your Orders</h1><p>0 orders placed in the past 3 months</p>")
    r = corrida.correr("practica:amazon", decir=lambda *_: None)
    assert (r["estado"], r["vistos"], r["nuevas"], r["mensaje"]) == ("completado", 0, 0, "Sin pedidos en el periodo.")
    libro = load_workbook(r["excel"])
    assert libro["Pedidos"].max_row == 1 and libro["Corridas"].max_row == 2


def test_una_corrida_que_se_cae_tambien_queda(tmp_path):
    registro = Registro(tmp_path / "f.sqlite")

    def falla(_):
        raise RuntimeError("detalle con datos")
    with pytest.raises(RuntimeError):
        corrida.con_traza(registro, "amazon", falla)
    fila = registro.corridas()[0]
    assert (fila["estado"], fila["codigo_por"]) == ("fallo", "no_lo_pidio") and fila["fin"] and "detalle" not in str(fila)


@pytest.mark.parametrize("pantallas, estado, por, comprobacion", [
    (["correo", "clave", "codigo", "dentro"], "completado", "persona", "no"),
    (["correo", "clave", "codigo"], "falta_codigo", "nadie", "no"),
    (["captcha", "correo", "dentro"], "completado", "no_lo_pidio", "la_paso_una_persona"),
    (["captcha"], "captcha", "no_lo_pidio", "quedo_pendiente")])
def test_dice_quien_resolvio_cada_cosa(tmp_path, pantallas, estado, por, comprobacion):
    registro = Registro(tmp_path / "f.sqlite")
    corrida.con_traza(registro, "amazon", lambda _: {"estado": estado, "pantallas": pantallas})
    fila = registro.corridas()[0]
    assert (fila["codigo_por"], fila["comprobacion"]) == (por, comprobacion)


def test_un_registro_viejo_se_abre_y_gana_la_columna(tmp_path):
    ruta = tmp_path / "f.sqlite"
    with sqlite3.connect(ruta) as c:
        c.execute("CREATE TABLE facturas (proveedor TEXT NOT NULL, clave TEXT NOT NULL, cuenta TEXT, fecha TEXT, numero TEXT, pedido TEXT, "
                  "desde TEXT, hasta TEXT, moneda TEXT, total TEXT, archivo TEXT, bajada TEXT, PRIMARY KEY (proveedor, clave))")
        c.execute("INSERT INTO facturas (proveedor, clave) VALUES ('adobe', 'x')")
    registro = Registro(ruta)
    assert registro.tiene("adobe", "x") and registro.corridas() == []
