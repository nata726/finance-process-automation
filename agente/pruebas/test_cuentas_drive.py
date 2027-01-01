"""Subir a Drive las facturas bajadas, por el webhook de n8n: una vez cada una, con la clave del servicio."""

import hashlib
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from integraciones.cuentas.drive import subir_pendientes
from integraciones.cuentas.factura_pdf import leer_adobe
from integraciones.cuentas.registro import Registro

CLAVE = "clave-de-prueba-que-no-sirve-fuera"


@pytest.fixture
def n8n():
    vistos = {"pedidos": [], "falla": False}

    class Manejador(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_POST(self):
            cuerpo = self.rfile.read(int(self.headers["Content-Length"]))
            vistos["pedidos"].append((self.headers.get("Authorization"), self.headers.get("Content-Type", ""), cuerpo))
            if vistos["falla"]:
                self.send_response(500)
                self.end_headers()
                return
            datos = json.dumps({"enlace": f"https://drive.ejemplo/{len(vistos['pedidos'])}", "huella": hashlib.sha256(
                cuerpo.split(b"application/pdf\r\n\r\n")[1].split(b"\r\n--")[0]).hexdigest()}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(datos)))
            self.end_headers()
            self.wfile.write(datos)

    servidor = ThreadingHTTPServer(("127.0.0.1", 0), Manejador)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    vistos["url"] = f"http://127.0.0.1:{servidor.server_address[1]}/webhook/finanzas-facturas"
    yield vistos
    servidor.shutdown()
    servidor.server_close()


@pytest.fixture
def bajadas(tmp_path):
    registro, carpeta = Registro(tmp_path / "facturas.sqlite"), tmp_path / "adobe"
    carpeta.mkdir()
    for n in (1, 2):
        (carpeta / f"adobe-{n}.pdf").write_bytes(b"%PDF-1.4 inventado " + bytes([48 + n]))
        registro.guardar("adobe", "ab…@ejemplo.com", f"c{n}", leer_adobe(""), f"adobe-{n}.pdf")
    return registro, carpeta


def test_sube_cada_factura_con_la_clave_y_anota_el_enlace(n8n, bajadas):
    registro, carpeta = bajadas
    r = subir_pendientes(registro, "adobe", carpeta, n8n["url"], CLAVE)
    assert r == {"drive": "subidas", "subidas": 2, "pendientes": 0}
    assert all(cabecera == f"Bearer {CLAVE}" for cabecera, _, _ in n8n["pedidos"])
    assert all(tipo.startswith("multipart/form-data") and b"%PDF-1.4" in cuerpo and b'filename="adobe-' in cuerpo
               for _, tipo, cuerpo in n8n["pedidos"])
    assert sorted(f["enlace"] for f in registro.listar("adobe")) == ["https://drive.ejemplo/1", "https://drive.ejemplo/2"]


def test_no_sube_dos_veces_la_misma(n8n, bajadas):
    registro, carpeta = bajadas
    subir_pendientes(registro, "adobe", carpeta, n8n["url"], CLAVE)
    r = subir_pendientes(registro, "adobe", carpeta, n8n["url"], CLAVE)
    assert r == {"drive": "subidas", "subidas": 0, "pendientes": 0}
    assert len(n8n["pedidos"]) == 2


def test_si_n8n_falla_queda_pendiente_y_se_puede_reintentar(n8n, bajadas):
    registro, carpeta = bajadas
    n8n["falla"] = True
    r = subir_pendientes(registro, "adobe", carpeta, n8n["url"], CLAVE)
    assert r["drive"] == "falló" and r["pendientes"] == 2
    n8n["falla"] = False
    assert subir_pendientes(registro, "adobe", carpeta, n8n["url"], CLAVE)["subidas"] == 2


def test_sin_direccion_lo_dice_y_no_falla(bajadas):
    registro, carpeta = bajadas
    assert subir_pendientes(registro, "adobe", carpeta, "", CLAVE) == {"drive": "pendiente", "subidas": 0, "pendientes": 2}
