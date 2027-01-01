"""Un programa de millas inventado, en este equipo: usuario, clave, código y cuenta.

Situaciones: normal, sin_codigo, bloqueado, pagina_cambiada, dato_ilegible y otro_formulario
(el formulario envía la clave a otro sitio). Con `actividad` (líneas separadas por punto y
coma, la primera con los títulos), la cuenta muestra además esa tabla. Todo es ficticio.
"""

import secrets
from html import escape
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

USUARIO, CLAVE, CODIGO = "persona@ejemplo.invalid", "clave-ficticia", "246810"


class Portal(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def _pagina(self, cuerpo, codigo=200, **cabeceras):
        datos = ('<!doctype html><html lang="es"><meta charset="utf-8"><title>Millas ficticias</title>'
                 "<style>body{font:18px system-ui;max-width:640px;margin:60px auto}input,button{font:inherit;"
                 "display:block;margin:8px 0 18px;padding:10px;width:100%;box-sizing:border-box}"
                 f"</style><p>Sitio de prueba: todo es inventado. {escape(self.server.nombre)}</p>{cuerpo}").encode()
        self.send_response(codigo)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(datos)))
        for nombre, valor in cabeceras.items():
            self.send_header(nombre.replace("_", "-"), valor)
        self.end_headers()
        self.wfile.write(datos)

    def _tabla(self):
        if not self.server.actividad:
            return ""
        filas = "".join("<tr>" + "".join(f"<td>{escape(c)}</td>" for c in linea.split(";")) + "</tr>"
                        for linea in self.server.actividad)
        return f'<h2>Actividad</h2><table data-prueba="actividad" cellpadding="6">{filas}</table>'

    def _ir(self, destino, sesion=None):
        extra = {"Set_Cookie": f"sesion={sesion}; HttpOnly; SameSite=Strict; Path=/"} if sesion else {}
        self._pagina("", 303, Location=destino, **extra)

    def _etapa(self):
        galleta = SimpleCookie(self.headers.get("Cookie", "")).get("sesion")
        return self.server.sesiones.get(galleta.value if galleta else None), galleta and galleta.value

    def do_GET(self):
        situacion, (etapa, _) = self.server.situacion, self._etapa()
        if situacion == "bloqueado":
            return self._pagina("<h1>Access Denied</h1>", 403)
        if self.path == "/cuenta":
            if etapa != "dentro":
                return self._ir("/entrar")
            if situacion == "pagina_cambiada":
                return self._pagina("<h1>Estrenamos página</h1>")
            saldo = "muchas" if situacion == "dato_ilegible" else "12,345"
            return self._pagina(
                f'<h1 data-prueba="cuenta">Tu cuenta</h1><p>Saldo <b data-prueba="saldo">{saldo}</b></p>'
                '<p>Millas calificables totales <b data-prueba="calificables-totales">6,500</b> de 20,000</p>'
                '<p>Millas calificables con la aerolínea <b data-prueba="calificables-aerolinea">8,000</b> de 8,000</p>'
                + self._tabla())
        if self.path == "/codigo" and etapa == "codigo":
            return self._pagina('<h1>Escribe el código</h1><form method="post" action="/codigo">'
                                '<label>Código<input name="codigo" data-prueba="codigo" autofocus></label>'
                                "<button>Continuar</button></form>")
        destino = "http://localhost:9/robo" if situacion == "otro_formulario" else "/entrar"
        self._pagina(f'<h1>Entrar</h1><form method="post" action="{destino}">'
                     '<label>Usuario<input name="usuario" data-prueba="usuario" autofocus></label>'
                     '<label>Clave<input name="clave" type="password" data-prueba="clave"></label>'
                     '<button data-prueba="entrar">Entrar</button></form>')

    def do_POST(self):
        campos = parse_qs(self.rfile.read(min(int(self.headers.get("Content-Length", 0)), 2048)).decode())
        valor = lambda nombre: campos.get(nombre, [""])[0]
        if self.path == "/entrar":
            self.server.intentos += 1
            if (valor("usuario"), valor("clave")) != (USUARIO, CLAVE):
                return self._pagina('<h1 data-prueba="rechazado">Usuario o clave incorrectos</h1><p><a href="/entrar">Intentar de nuevo</a></p>')
            nueva = secrets.token_hex(8)
            self.server.sesiones[nueva] = "dentro" if self.server.situacion == "sin_codigo" else "codigo"
            return self._ir("/cuenta" if self.server.situacion == "sin_codigo" else "/codigo", nueva)
        etapa, galleta = self._etapa()
        if self.path == "/codigo" and etapa == "codigo" and valor("codigo") == CODIGO:
            self.server.sesiones[galleta] = "dentro"
            return self._ir("/cuenta")
        self._pagina('<h1 data-prueba="rechazado">Código incorrecto</h1><p><a href="/entrar">Intentar de nuevo</a></p>')


def crear_portal(situacion="normal", actividad=None, nombre="", puerto=0):
    servidor = ThreadingHTTPServer(("127.0.0.1", puerto), Portal)
    servidor.situacion, servidor.sesiones, servidor.intentos = situacion, {}, 0
    servidor.actividad, servidor.nombre = actividad, nombre
    return servidor
