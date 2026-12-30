"""Un portal inventado para probar el agente de cuentas: correo, aviso de código, código, clave y facturas en PDF.

Imita el recorrido de una cuenta real sin salir del equipo. Solo para pruebas: usuario, clave, código y facturas
son inventados.
"""

import threading
import uuid
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

from .agente import Proveedor
from .factura_pdf import leer_adobe

USUARIO, CLAVE, CODIGO = "persona@practica.test", "clave-inventada-1", "246810"
FACTURAS = [("23 dic 2026", "23-DEC-2026", "22-JAN-2027", "9990000004"),  # solo aparece con `extra`
            ("23 nov 2026", "23-NOV-2026", "22-DEC-2026", "9990000003"),
            ("23 oct 2026", "23-OCT-2026", "22-NOV-2026", "9990000002"),
            ("23 sept 2026", "23-SEP-2026", "22-OCT-2026", "9990000001")]
PEDIDO = "AB00000000000CUS"


def _numero(numero, serie):
    return str(int(numero) + serie * 100)


def _pedido(serie):
    return f"{PEDIDO[:2]}{serie:02d}{PEDIDO[4:]}"


def _pdf(indice, serie=0):
    from fpdf import FPDF  # solo para pruebas

    _, fecha, hasta, numero = FACTURAS[indice]
    numero = _numero(numero, serie)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=10)
    for linea in ("INVOICE", f"Service Term: {fecha} to {hasta}", f"{numero}Número de factura",
                  f"{fecha}Fecha de la factura", f"{_pedido(serie)}Orden de compra",
                  "65000001 Plan de practica 1 EA 10.00 10.00 7.00% 0.70 10.70", "NET AMOUNT (USD)          10.00",
                  "IMPUESTOS (VER LOS TIPOS)           0.70", "GRAND TOTAL (USD) 10.70"):
        pdf.cell(0, 6, linea, new_x="LMARGIN", new_y="NEXT")
    return bytes(pdf.output())


def _pagina(cuerpo):
    return f"<!doctype html><html lang=es><meta charset=utf-8><title>Portal de práctica</title><body>{cuerpo}</body></html>"


class Portal:
    def __init__(self, codigo=CODIGO, serie=0, reconocida=False):
        self.serie, self.reconocida = serie, reconocida  # otra cuenta inventada; `reconocida` no pide código
        self.codigo = codigo  # el que el portal «manda por correo»; en la simulación cambia en cada corrida
        self.captcha, self.intentos_de_clave, self.tarjetas, self.extra = False, 0, False, False
        self._pasos, self._dentro, self._confianza = {}, set(), set()
        portal = self

        class Manejador(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def _sesion(self):
                galleta = SimpleCookie(self.headers.get("Cookie", ""))
                return galleta["sid"].value if "sid" in galleta else None

            def _responder(self, cuerpo, tipo="text/html; charset=utf-8", extra=()):
                datos = cuerpo if isinstance(cuerpo, bytes) else cuerpo.encode()
                self.send_response(200)
                self.send_header("Content-Type", tipo)
                self.send_header("Content-Length", str(len(datos)))
                for nombre, valor in extra:
                    self.send_header(nombre, valor)
                self.end_headers()
                self.wfile.write(datos)

            def _ir(self, ruta, sid=None):
                self.send_response(303)
                self.send_header("Location", ruta)
                if sid:
                    self.send_header("Set-Cookie", f"sid={sid}; Path=/")
                self.end_headers()

            def do_GET(self):
                sid = self._sesion()
                if self.path == "/":
                    return self._ir("/cuenta/facturas" if sid in portal._dentro else "/login")
                if self.path == "/login":
                    if not sid:
                        return self._ir("/login", uuid.uuid4().hex)
                    return self._responder(_pagina(portal._login(sid)))
                if sid not in portal._dentro:
                    return self._ir("/login")
                if self.path == "/cuenta/facturas":
                    return self._responder(_pagina(portal._facturas()))
                if self.path.startswith("/pdf/"):
                    return self._responder(_pdf(int(self.path.rsplit("/", 1)[1]), portal.serie), "application/pdf",
                                           [("Content-Disposition", 'attachment; filename="invoice.pdf"')])
                self.send_error(404)

            def do_POST(self):
                sid = self._sesion() or uuid.uuid4().hex
                largo = int(self.headers.get("Content-Length") or 0)
                campos = {k: v[0] for k, v in parse_qs(self.rfile.read(largo).decode()).items()}
                paso = self.path.rsplit("/", 1)[1]
                if paso == "correo":
                    portal._pasos[sid] = "clave" if portal.reconocida or sid in portal._confianza else "aviso"
                elif paso == "enviar":
                    portal._pasos[sid] = "codigo"
                elif paso == "codigo" and campos.get("codigo") == portal.codigo:
                    portal._confianza.add(sid)
                    portal._pasos[sid] = "clave"
                elif paso == "clave":
                    portal.intentos_de_clave += 1
                    if campos.get("clave") == CLAVE:
                        portal._dentro.add(sid)
                        return self._ir("/cuenta/facturas", sid)
                return self._ir("/login", sid)

        self._servidor = ThreadingHTTPServer(("127.0.0.1", 0), Manejador)
        self.base = f"http://127.0.0.1:{self._servidor.server_address[1]}"
        self.proveedor = Proveedor("practica", f"{self.base}/", f"{self.base}/cuenta/facturas", ("/login",),
                                   f"{self.base}/cuenta", leer_adobe)
        threading.Thread(target=self._servidor.serve_forever, daemon=True).start()

    def _login(self, sid):
        reto = '<iframe title="captcha" src="about:blank" width=200 height=60></iframe>' if self.captcha else ""
        paso = self._pasos.get(sid, "correo")
        if paso == "aviso":
            return (reto + "<h1>Verifica tu identidad</h1><p>Para confirmar tu identidad te enviaremos un código de "
                    "verificación a tu correo.</p><form method=post action=/login/enviar><button>Continuar</button></form>")
        if paso == "codigo":
            return (reto + "<h1>Verifica tu identidad</h1><form method=post action=/login/codigo>"
                    "<input name=codigo autocomplete=one-time-code inputmode=numeric></form>")
        if paso == "clave":
            return (reto + "<h1>Introduce tu contraseña</h1><form method=post action=/login/clave>"
                    "<input type=password name=clave><button>Continuar</button></form>")
        return (reto + "<h1>Inicia sesión</h1><form method=post action=/login/correo>"
                "<input type=email name=username><button>Continuar</button></form>")

    def _facturas(self):
        visibles = list(enumerate(FACTURAS))[0 if self.extra else 1:]
        if self.tarjetas:
            filas = "".join(
                f"<section><p>{visible}</p><div><b>Factura</b><br>Order number: {_pedido(self.serie)}<br>Plan de práctica<br>US$10.70</div>"
                f"<button aria-label='Descargar PDF' onclick=\"location.href='/pdf/{i}'\">↓</button></section>"
                for i, (visible, *_resto) in visibles)
            return f"<h1>Factura e historial de facturación</h1><main>{filas}</main>"
        filas = "".join(
            f"<div role=row><div role=gridcell>{visible}</div><div role=gridcell>Factura</div>"
            f"<div role=gridcell>{_pedido(self.serie)}</div><div role=gridcell>Plan de práctica</div><div role=gridcell>US$10.70</div>"
            f"<div role=gridcell><button aria-label='Descargar PDF' onclick=\"location.href='/pdf/{i}'\">↓</button></div></div>"
            for i, (visible, *_resto) in visibles)
        return f"<h1>Factura e historial de facturación</h1><div role=grid>{filas}</div>"

    def apagar(self):
        self._servidor.shutdown()
        self._servidor.server_close()


def encender(codigo=CODIGO, serie=0, reconocida=False):
    return Portal(codigo, serie, reconocida)
