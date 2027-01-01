"""Un Amazon inventado para practicar: ingreso con código, lista de pedidos en dos páginas y factura de cada pedido.

Imita la forma de las páginas reales sin salir del equipo. Personas, artículos, números y valores son inventados.
"""

import threading
import uuid
from dataclasses import replace
from datetime import date, timedelta
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

from . import amazon
from .navegacion import AMAZON

USUARIO, CLAVE, CODIGO = "compras@practica.test", "clave-inventada-2", "135790"
RAIZ_PEDIDO = "000-0000001-000000"


def _dia(hace):
    return date.today() - timedelta(days=hace)


# Pedido, hace cuántos días se hizo, y sus envíos: hace cuántos días salió y qué trae (cantidad, artículo, centavos).
PEDIDOS = (
    ("5", 2, (("en camino", ((1, "Camara inventada para reuniones", 5000),)),)),
    ("1", 10, ((10, ((2, "Teclado inventado con cable, modelo de prueba, Negro", 1000),)),
               (8, ((1, "Monitor inventado de 24 pulgadas", 4000),)))),
    ("2", 20, ((19, ((3, "Silla inventada para oficina", 3000), (1, "Cable inventado de red, 10-Pack", 1500))),)),
    ("3", 30, ((29, ((1, "Papel inventado para impresora", 700),)),)),
    ("4", 80, ((79, ((1, "Lampara inventada", 900),)),)),
)
IMPUESTO = 7  # por ciento


def _plata(centavos):
    return f"${centavos // 100:,}.{centavos % 100:02d}"


def _total(articulos):
    neto = sum(cantidad * precio for cantidad, _, precio in articulos)
    return neto, neto * IMPUESTO // 100, neto + neto * IMPUESTO // 100


def cargos():
    """Los cargos inventados de la tarjeta para estos pedidos: uno por envío, otro sin pedido y otro que no es Amazon."""
    def cargo(ident, hace, centavos, categoria, comercio="AMAZON MKTPL*000"):
        return {"id": ident, "fecha": _dia(hace).isoformat(), "comercio": comercio, "tarjeta": "1111",
                "importe": f"-{centavos / 100:.2f}", "moneda": "USD", "categoria": categoria}
    envios = {numero: [_total(articulos)[2] for _, articulos in partes] for numero, _, partes in PEDIDOS}
    return [cargo("z-1", 9, envios["1"][0], "5220"), cargo("z-2", 7, envios["1"][1], "5220"),
            cargo("z-3", 18, envios["2"][0], "5240"), cargo("z-4", 28, envios["3"][0], "6100"),
            cargo("z-5", 5, 1234, "5220"), cargo("z-6", 5, 800, "6100", "CAFETERIA INVENTADA")]


def _fecha(dia):
    return f"{dia:%B} {dia.day}, {dia.year}"


def _pagina(cuerpo):
    return f"<!doctype html><html lang=en><meta charset=utf-8><title>Práctica</title><body>{cuerpo}</body></html>"


class Portal:
    def __init__(self, codigo=CODIGO):
        self.codigo = codigo
        self.llave_de_acceso = self.elige_como_entrar = False
        self.captcha = self.lista_rara = self.cierra_en_factura = self.despachado = False
        self.intentos_de_clave, self.compras, self.envios_fuera_del_ingreso = 0, 0, []
        self._pasos, self._dentro = {}, set()
        portal = self

        class Manejador(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def _sesion(self):
                galleta = SimpleCookie(self.headers.get("Cookie", ""))
                return galleta["sid"].value if "sid" in galleta else None

            def _responder(self, cuerpo):
                datos = _pagina(cuerpo).encode()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(datos)))
                self.end_headers()
                self.wfile.write(datos)

            def _ir(self, ruta, sid=None):
                self.send_response(303)
                self.send_header("Location", ruta)
                if sid:
                    self.send_header("Set-Cookie", f"sid={sid}; Path=/")
                self.end_headers()

            def do_GET(self):
                sid, partes = self._sesion(), urlsplit(self.path)
                consulta = {k: v[0] for k, v in parse_qs(partes.query).items()}
                if portal.captcha:
                    return self._responder("<form action=/errors/validateCaptcha><h4>Enter the characters you see below</h4>"
                                           "<input id=captchacharacters name=field-keywords></form>")
                if partes.path == "/ap/signin":
                    return self._ir("/ap/signin", uuid.uuid4().hex) if not sid else self._responder(portal._login(sid))
                if sid not in portal._dentro:
                    return self._ir("/ap/signin")
                if partes.path == "/your-orders/orders":
                    return self._responder(portal._lista(int(consulta.get("startIndex", 0))))
                if partes.path == "/factura":
                    if portal.cierra_en_factura:
                        portal._dentro.discard(sid)
                        return self._ir("/ap/signin")
                    return self._responder(portal._factura(consulta.get("orderID", "")))
                if partes.path == "/comprar":
                    portal.compras += 1
                self.send_error(404)

            def do_POST(self):
                sid = self._sesion() or uuid.uuid4().hex
                campos = {k: v[0] for k, v in parse_qs(self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode()).items()}
                if not self.path.startswith("/ap/"):
                    portal.envios_fuera_del_ingreso.append(self.path)
                    return self.send_error(404)
                if "email" in campos:
                    portal._pasos[sid] = "clave"
                elif "password" in campos:
                    portal.intentos_de_clave += 1
                    if campos["password"] == CLAVE:
                        portal._pasos[sid] = "codigo"
                elif campos.get("otpCode") == portal.codigo:
                    portal._dentro.add(sid)
                    return self._ir("/your-orders/orders", sid)
                return self._ir("/ap/signin", sid)

        self._servidor = ThreadingHTTPServer(("127.0.0.1", 0), Manejador)
        base = f"http://127.0.0.1:{self._servidor.server_address[1]}"
        self.proveedor = replace(AMAZON, entrada=f"{base}/your-orders/orders", facturas=f"{base}/your-orders/orders?timeFilter=months-3",
                                 cuenta=f"{base}/your-orders", factura=base + "/factura?orderID={pedido}")
        threading.Thread(target=self._servidor.serve_forever, daemon=True).start()

    def _login(self, sid):
        clave = "<form method=post action=/ap/signin><input type=password name=password id=ap_password><button>Sign in</button></form>"
        if self.llave_de_acceso and self._pasos.get(sid) == "clave":  # solo sigue si la persona cancela, como el sitio real
            return ("<h1>Sign in</h1><div id=x></div><script>navigator.credentials.get({publicKey: {challenge: new Uint8Array(16)}})"
                    f".catch(e => {{ if (e.name === 'NotAllowedError') document.getElementById('x').innerHTML = '{clave}' }})</script>")
        if self.elige_como_entrar and self._pasos.get(sid) == "clave":
            return (f"<h1>Sign in</h1><div id=x><a href=# onclick=\"document.getElementById('x').innerHTML='{clave}'\">"
                    "Sign in with your password</a></div>")
        campo = {"clave": "<input type=password name=password id=ap_password>",
                 "codigo": "<input type=tel name=otpCode id=auth-mfa-otpcode>"}.get(
                     self._pasos.get(sid), "<input type=text name=email id=ap_email_login>")  # como la página real, vista el 2026-12-30
        return f"<h1>Sign in</h1><form method=post action=/ap/signin>{campo}<button>Continue</button></form>"

    def _lista(self, inicio):
        if self.lista_rara:
            return "<h1>Your Orders</h1><p>Something new here</p>"
        relleno = [(None, 40 + i, ()) for i in range(8)]  # pedidos digitales, sin factura de este tipo
        todos = sorted((*PEDIDOS, *relleno), key=lambda p: p[1])
        orden = [p for p in todos if p[0]][:2] + [p for p in todos if not p[0]] + [p for p in todos if p[0]][2:]
        tarjetas = "".join(
            f"<div><div>Order placed</div><div>{_fecha(_dia(hace))}</div><div>Total</div><div>$1.00</div>"
            f"<div>Order # <bdi>{RAIZ_PEDIDO + numero if numero else f'D01-{hace:07d}-0000000'}</bdi></div>"
            "<a href=/comprar>Buy it again</a></div>" for numero, hace, _ in orden[inicio:inicio + amazon.POR_PAGINA])
        return f"<h1>Your Orders</h1>{tarjetas}"

    def _factura(self, pedido):
        numero, hace, envios = next(p for p in PEDIDOS if RAIZ_PEDIDO + p[0] == pedido)
        cuerpo, total = "", 0
        for salio, articulos in envios:
            if salio == "en camino" and self.despachado:
                salio = 1
            neto, impuesto, suma = _total(articulos)
            total += suma
            filas = "".join(f"<tr><td>{c} of: <i>{texto}</i><br>Sold by: Tienda inventada (<a href=#>seller profile</a>)<br>"
                            f"Condition: New<br></td><td align=right valign=top>{_plata(precio)}</td></tr>" for c, texto, precio in articulos)
            titulo = "Not Yet Shipped" if salio == "en camino" else f"Shipped on {_fecha(_dia(salio))}"
            cuerpo += (f"<table width=100% border=1><tr><td><b><center>{titulo}</center></b></td></tr><tr><td><table width=100%>"
                       f"<tr><td><b>Items Ordered</b></td><td align=right><b>Price</b></td></tr>{filas}</table></td></tr><tr><td>"
                       "<table width=100%><tr><td valign=top><b>Shipping Address:</b><br>Persona inventada<br>Calle 1<br></td><td align=right>"
                       f"<table><tr><td>Item(s) Subtotal:</td><td>{_plata(neto)}</td></tr><tr><td>Shipping &amp; Handling:</td><td>$0.00</td></tr>"
                       f"<tr><td>Total before tax:</td><td>{_plata(neto)}</td></tr><tr><td>Sales Tax:</td><td>{_plata(impuesto)}</td></tr>"
                       f"<tr><td><b>Total for This Shipment:</b></td><td><b>{_plata(suma)}</b></td></tr></table></td></tr></table></td></tr></table><br>")
        return (f"<h2>Final Details for Order #{pedido}</h2><p><b>Order Placed:</b> {_fecha(_dia(hace))}<br><b>Amazon.com order number:</b> "
                f"{pedido}<br><b>Order Total: {_plata(total)}</b></p>{cuerpo}<p><b>Payment information</b></p><p>Grand Total: {_plata(total)}</p>")

    def apagar(self):
        self._servidor.shutdown()
        self._servidor.server_close()


def encender(codigo=CODIGO):
    return Portal(codigo)
