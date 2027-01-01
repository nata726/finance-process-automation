"""Un portal inventado para probar el agente de cuentas: correo, aviso de código, código, clave y facturas en PDF.

Imita el recorrido de una cuenta real sin salir del equipo. Solo para pruebas: usuario, clave, código y facturas
son inventados.
"""

import threading
import uuid
from datetime import datetime
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

from .factura_pdf import leer_adobe
from .navegacion import Proveedor

USUARIO, CLAVE, CODIGO = "persona@practica.test", "clave-inventada-1", "246810"
FACTURAS = [("23 dic 2026", "23-DEC-2026", "22-JAN-2027", "9990000004"),  # solo aparece con `extra`
            ("23 nov 2026", "23-NOV-2026", "22-DEC-2026", "9990000003"),
            ("23 oct 2026", "23-OCT-2026", "22-NOV-2026", "9990000002"),
            ("23 sept 2026", "23-SEP-2026", "22-OCT-2026", "9990000001")]
PEDIDO = "AB00000000000CUS"
VENTANA = "<div role=dialog style=position:fixed;inset:0;background:white>"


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


def _recibo_pdf(indice, serie=0, otro=False, sin_numero=False):
    from fpdf import FPDF  # solo para pruebas

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=10)
    numero = f"Order number {_pedido(serie)}" if sin_numero else f"Invoice number {'5550000001' if otro else _numero(FACTURAS[indice][3], serie)}"
    for linea in ("RECEIPT", numero, "Amount paid US$10.70", f"Payment date: {FACTURAS[indice][1]}",
                  f"Service term {FACTURAS[indice][1]} to {FACTURAS[indice][2]}", "Visa ending in 4242"):
        pdf.cell(0, 6, linea, new_x="LMARGIN", new_y="NEXT")
    return bytes(pdf.output())


def _pagina(cuerpo):
    return f"<!doctype html><html lang=es><meta charset=utf-8><title>Portal de práctica</title><body>{cuerpo}<p id=letrero></p></body></html>"


class Portal:
    def __init__(self, codigo=CODIGO, serie=0, reconocida=False):
        self.serie, self.reconocida = serie, reconocida  # otra cuenta inventada; `reconocida` no pide código
        self.titular = None  # el correo que muestra la página ya adentro, si lo muestra
        self.codigo = codigo  # el que el portal «manda por correo»; en la simulación cambia en cada corrida
        self.captcha, self.intentos_de_clave, self.tarjetas, self.extra = False, 0, False, False
        self.boton_en = "Descargar PDF"  # el sitio real en inglés dice «Download PDF»
        self.ingles, self.descargas = False, 0  # `ingles`: la misma lista en otro idioma
        self.solo_una = False  # una lista con una sola factura; con un texto, el de la fila: otra distribución
        # `en_gris`: facturas con el recibo desactivado; `solo_al_pasar`: el botón no tiene nombre, lo dice al pasar el cursor;
        # `recibo_de`: entrega siempre el de esa factura; `recibo_sin_numero`: solo trae el pedido, que es igual en todas
        self.en_gris, self.solo_al_pasar, self.recibo_de, self.recibo_sin_numero = set(), False, None, False
        # `recibo`: cómo lo entrega el portal (descarga, pestana, pagina, misma, encima, encima_boton) o None; `sin_recibo`: facturas que no lo tienen
        self.recibo, self.sin_recibo, self.recibo_ajeno, self.recibos_bajados = None, set(), False, 0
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
                    de = f"<p id=titular>{portal.titular}</p>" if portal.titular else ""
                    return self._responder(_pagina(de + portal._facturas()))
                if self.path.startswith("/pdf/"):
                    portal.descargas += 1
                    return self._responder(_pdf(int(self.path.rsplit("/", 1)[1]), portal.serie), "application/pdf",
                                           [("Content-Disposition", 'attachment; filename="invoice.pdf"')])
                if self.path.startswith("/recibo/"):
                    portal.recibos_bajados += 1
                    i = int(self.path.rsplit("/", 1)[1]) if portal.recibo_de is None else portal.recibo_de
                    if portal.recibo in ("pagina", "misma"):
                        return self._responder(_pagina(f"<h1>Receipt</h1><p>Invoice number {_numero(FACTURAS[i][3], portal.serie)}</p>"
                                                       "<p>Amount paid US$10.70</p>"))
                    extra = [("Content-Disposition", 'attachment; filename="receipt.pdf"')] if portal.recibo in ("descarga", "encima_boton") else []
                    return self._responder(_recibo_pdf(i, portal.serie, portal.recibo_ajeno, portal.recibo_sin_numero), "application/pdf", extra)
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

    def _boton_recibo(self, i):
        if not self.recibo or i in self.sin_recibo:
            return ""
        dentro = f"<iframe src=/recibo/{i}></iframe>" if self.recibo == "encima" else f"<a href=/recibo/{i}>Descargar</a><button>Cerrar</button>"
        abrir = (f"window.open('/recibo/{i}')" if self.recibo in ("pestana", "pagina") else f"location.href='/recibo/{i}'"
                 if not self.recibo.startswith("encima") else f"document.body.insertAdjacentHTML('beforeend', '{VENTANA}{dentro}</div>')")
        nombre = "View receipt" if self.ingles else "Ver recibo"
        # Como en el sitio: cuatro íconos por fila y el nombre en un letrero que solo se ve al pasar el cursor.
        letrero = lambda x: (f"onmouseenter=\"letrero.textContent='{x}'\" onmouseleave=\"letrero.textContent=''\"")  # noqa: E731
        como = lambda x: letrero(x) if self.solo_al_pasar else f"aria-label='{x}'"  # noqa: E731
        return (f"<button {como('Ver factura')}>o</button><button {como('Enviar por correo')}>m</button>"
                f"<button {como(nombre)} {'disabled' if i in self.en_gris else ''} onclick=\"{abrir}\">r</button>")

    def _facturas(self):
        visibles = list(enumerate(FACTURAS))[0 if self.extra else 1:2 if self.solo_una else None]
        if isinstance(self.solo_una, str):
            return (f"<h1>Planes a pago</h1><p>Historial de facturas</p><p>Buscar</p><main><section><div><b>Plan de práctica</b></div>"
                    f"<div>{self.solo_una}</div><button aria-label='Descargar PDF' onclick=\"location.href='/pdf/1'\">↓</button>"
                    f"{self._boton_recibo(1)}</section></main>")
        if self.ingles:
            en = [(i, datetime.strptime(fecha.title(), "%d-%b-%Y").strftime("%b %d, %Y")) for i, (_, fecha, *_resto) in visibles]
            filas = "".join(f"<div role=row><div role=gridcell>{dia}</div><div role=gridcell>Invoice</div><div role=gridcell>{_pedido(self.serie)}"
                            f"</div><div role=gridcell><button aria-label='{self.boton_en}' onclick=\"location.href='/pdf/{i}'\">↓</button>{self._boton_recibo(i)}</div></div>"
                            for i, dia in en)
            return f"<h1>Billing history</h1><div role=grid>{filas}</div>"
        if self.tarjetas:
            filas = "".join(
                f"<section><p>{visible}</p><div><b>Factura</b><br>Order number: {_pedido(self.serie)}<br>Plan de práctica<br>US$10.70</div>"
                f"<button aria-label='Descargar PDF' onclick=\"location.href='/pdf/{i}'\">↓</button></section>"
                for i, (visible, *_resto) in visibles)
            return f"<h1>Factura e historial de facturación</h1><main>{filas}</main>"
        filas = "".join(
            f"<div role=row><div role=gridcell>{visible}</div><div role=gridcell>Factura</div>"
            f"<div role=gridcell>{_pedido(self.serie)}</div><div role=gridcell>Plan de práctica</div><div role=gridcell>US$10.70</div>"
            f"<div role=gridcell><button aria-label='Descargar PDF' onclick=\"location.href='/pdf/{i}'\">↓</button>{self._boton_recibo(i)}</div></div>"
            for i, (visible, *_resto) in visibles)
        return f"<h1>Factura e historial de facturación</h1><div role=grid>{filas}</div>"

    def apagar(self):
        self._servidor.shutdown()
        self._servidor.server_close()


def encender(codigo=CODIGO, serie=0, reconocida=False):
    return Portal(codigo, serie, reconocida)
