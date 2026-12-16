"""Un banco inventado, en este equipo: inicio de sesión, una página con el extracto y su descarga.

Situaciones: normal, sesion_vencida (pide a la persona), pagina_cambiada y enlace_externo.
"""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SESION = "ficticia-vigente"


class Portal(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def _responder(self, codigo, cuerpo, tipo="text/html; charset=utf-8", **cabeceras):
        datos = cuerpo.encode()
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(datos)))
        for nombre, valor in cabeceras.items():
            self.send_header(nombre.replace("_", "-"), valor)
        self.end_headers()
        self.wfile.write(datos)

    def do_GET(self):
        situacion = self.server.situacion
        self.server.visitas.append(self.path)
        if self.path == "/sesion-de-la-persona":  # hace el papel de la persona que ya entró con su código
            return self._responder(303, "", Location="/extractos",
                                   Set_Cookie=f"sesion={SESION}; HttpOnly; SameSite=Strict")
        if f"sesion={SESION}" not in self.headers.get("Cookie", "") or situacion == "sesion_vencida":
            return self._responder(200, '<h1 data-prueba="pide-codigo">Escribe el código que llegó a tu teléfono</h1>')
        if self.path == "/extractos":
            enlace = {"pagina_cambiada": '<a href="/pagos">Pagar</a>',
                      "enlace_externo": '<a data-prueba="descargar" href="https://ejemplo.invalid/x.csv">Descargar</a>',
                      }.get(situacion, '<a data-prueba="descargar" href="/extracto.csv">Descargar extracto</a>')
            return self._responder(200, f"<h1>Banco ficticio</h1>{enlace}")
        if self.path == "/extracto.csv":
            return self._responder(200, Path(self.server.extracto).read_text(encoding="utf-8"), "text/csv",
                                   Content_Disposition='attachment; filename="tarjeta.csv"')
        self._responder(404, "no existe")


def crear_portal(extracto, situacion="normal"):
    servidor = ThreadingHTTPServer(("127.0.0.1", 0), Portal)
    servidor.extracto, servidor.situacion, servidor.visitas = extracto, situacion, []
    return servidor


if __name__ == "__main__":
    lector = argparse.ArgumentParser()
    lector.add_argument("extracto")
    lector.add_argument("--puerto-en", required=True)
    lector.add_argument("--situacion", default="normal")
    opciones = lector.parse_args()
    portal = crear_portal(opciones.extracto, opciones.situacion)
    Path(opciones.puerto_en).write_text(str(portal.server_port), encoding="utf-8")
    portal.serve_forever()
