"""Trae de Gmail los mensajes de una etiqueta, con permiso de solo lectura. No decide nada sobre ellos.

La persona autoriza en su navegador: este código nunca ve su contraseña. El permiso de Google alcanza
todo el buzón; limitarse a una etiqueta es una regla de este código. Por eso conviene un buzón dedicado.
"""

import base64
import hashlib
import json
import re
import secrets
import ssl
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

import certifi

ENTRAR = "https://accounts.google.com/o/oauth2/v2/auth"
PERMISOS = "https://oauth2.googleapis.com"
CORREO = "https://gmail.googleapis.com"
SITIOS = ("oauth2.googleapis.com", "gmail.googleapis.com")
ALCANCE = "https://www.googleapis.com/auth/gmail.readonly"
LIMITE_DE_MENSAJES, LIMITE_DE_BYTES = 50, 5 * 1024 * 1024


class SinPermiso(Exception):
    """No hay permiso, venció o lo retiraron: hace falta la persona."""


class CorreoNoDisponible(Exception):
    """No hay conexión o el servicio falló. Se intenta en el ciclo siguiente."""


def _pedir(url, datos=None, token=None):
    cuerpo = urllib.parse.urlencode(datos).encode() if datos is not None else None
    pedido = urllib.request.Request(url, data=cuerpo, headers={"Authorization": f"Bearer {token}"} if token else {})
    contexto = ssl.create_default_context(cafile=certifi.where()) if url.startswith("https:") else None
    try:
        with urllib.request.urlopen(pedido, timeout=30, context=contexto) as r:
            return json.loads(r.read(LIMITE_DE_BYTES * 2) or b"{}")
    except urllib.error.HTTPError as error:
        if error.code in (400, 401, 403):
            raise SinPermiso(f"Google no aceptó el permiso ({error.code})") from None
        raise CorreoNoDisponible(f"Google respondió {error.code}") from None
    except (OSError, ValueError) as error:
        raise CorreoNoDisponible(f"sin conexión con Google ({type(error).__name__})") from None


# --- Autorizar, una sola vez -------------------------------------------------------------------

def leer_credencial(ruta):
    """El archivo que Google entrega al crear una credencial de tipo «App de escritorio»."""
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    if "installed" not in datos:
        raise ValueError("la credencial no es de tipo «App de escritorio»")
    return {"client_id": datos["installed"]["client_id"], "client_secret": datos["installed"]["client_secret"]}


def autorizar(credencial, abrir, espera=300, permisos=PERMISOS):
    """Abre la página de Google y espera la respuesta en este equipo. Devuelve lo que hay que guardar."""
    verificador, estado, recibido = secrets.token_urlsafe(64), secrets.token_urlsafe(24), {}

    class Respuesta(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            consulta = {k: v[0] for k, v in urllib.parse.parse_qs(urllib.parse.urlsplit(self.path).query).items()}
            if secrets.compare_digest(consulta.get("state", ""), estado):
                recibido.update(consulta)
            self.send_response(200 if recibido else 400)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write("<p>Listo. Ya puedes cerrar esta página y volver a la terminal.</p>".encode() if recibido else b"")

    servidor = HTTPServer(("127.0.0.1", 0), Respuesta)
    servidor.timeout = espera
    vuelta = f"http://127.0.0.1:{servidor.server_port}"
    reto = base64.urlsafe_b64encode(hashlib.sha256(verificador.encode()).digest()).rstrip(b"=").decode()
    abrir(ENTRAR + "?" + urllib.parse.urlencode({
        "client_id": credencial["client_id"], "redirect_uri": vuelta, "response_type": "code", "scope": ALCANCE, "state": estado,
        "code_challenge": reto, "code_challenge_method": "S256", "access_type": "offline", "prompt": "consent"}))
    try:
        servidor.handle_request()
    finally:
        servidor.server_close()
    if "code" not in recibido:
        raise SinPermiso("no se autorizó: " + recibido.get("error", "no llegó una respuesta válida"))
    hecho = _pedir(f"{permisos}/token", {**credencial, "code": recibido["code"], "code_verifier": verificador,
                                         "grant_type": "authorization_code", "redirect_uri": vuelta})
    if ALCANCE not in hecho.get("scope", "").split() or "refresh_token" not in hecho:
        raise SinPermiso("Google no entregó el permiso de lectura completo")
    if set(hecho["scope"].split()) != {ALCANCE}:
        raise SinPermiso("Google entregó más permisos de los pedidos: no se guardan")
    return {**credencial, "refresh_token": hecho["refresh_token"]}


def revocar(guardado, permisos=PERMISOS):
    _pedir(f"{permisos}/revoke", {"token": guardado["refresh_token"]})


# --- Guardar en el llavero del Mac ---------------------------------------------------------------

class Llavero:
    """El secreto entra y sale por tuberías: no aparece en la lista de procesos ni en un archivo."""

    def __init__(self, servicio="com.inflight.agente-finanzas.correo", cuenta="lectura"):
        self.servicio, self.cuenta = servicio, cuenta

    def guardar(self, dato):
        texto = base64.b64encode(json.dumps(dato).encode()).decode()
        orden = f'add-generic-password -U -a "{self.cuenta}" -s "{self.servicio}" -w "{texto}"\n'
        subprocess.run(["/usr/bin/security", "-i"], input=orden, text=True, check=True, capture_output=True)
        if self.leer() != dato:
            raise OSError("el llavero no guardó el permiso")

    def leer(self):
        r = subprocess.run(["/usr/bin/security", "find-generic-password", "-a", self.cuenta, "-s", self.servicio, "-w"],
                           text=True, capture_output=True)
        return json.loads(base64.b64decode(r.stdout.strip())) if r.returncode == 0 else None

    def borrar(self):
        subprocess.run(["/usr/bin/security", "delete-generic-password", "-a", self.cuenta, "-s", self.servicio], capture_output=True)


# --- Listar sin abrir -----------------------------------------------------------------------------

def ids_de_etiqueta(guardado, etiqueta, dias=2, permisos=PERMISOS, correo=CORREO):
    """Los ids de los mensajes de la etiqueta en los últimos `dias`. No abre ni descarga ningún mensaje:
    el supervisor solo los compara con los que n8n dice que procesó."""
    token = _pedir(f"{permisos}/token", {**guardado, "grant_type": "refresh_token"})["access_token"]
    base = f"{correo}/gmail/v1/users/me"
    etiquetas = {e["name"]: e["id"] for e in _pedir(f"{base}/labels", token=token).get("labels", [])}
    if etiqueta not in etiquetas:
        raise SinPermiso(f"el buzón no tiene la etiqueta «{etiqueta}»")
    lista = _pedir(f"{base}/messages?" + urllib.parse.urlencode(
        {"labelIds": etiquetas[etiqueta], "q": f"newer_than:{int(dias)}d", "maxResults": LIMITE_DE_MENSAJES}),
        token=token)
    return [m["id"] for m in lista.get("messages", []) if re.fullmatch(r"[0-9a-zA-Z_-]{1,64}", m.get("id", ""))]


# --- Traer --------------------------------------------------------------------------------------

def traer(guardado, etiqueta, remitentes, destino, permisos=PERMISOS, correo=CORREO):
    """Deja en `destino` un .eml por mensaje nuevo. Devuelve cuántos trajo."""
    token = _pedir(f"{permisos}/token", {**guardado, "grant_type": "refresh_token"})["access_token"]
    base = f"{correo}/gmail/v1/users/me"
    etiquetas = {e["name"]: e["id"] for e in _pedir(f"{base}/labels", token=token).get("labels", [])}
    if etiqueta not in etiquetas:
        raise SinPermiso(f"el buzón no tiene la etiqueta «{etiqueta}»")
    consulta = "{" + " ".join(f"from:{r}" for r in sorted(remitentes)) + "} has:attachment newer_than:40d"
    lista = _pedir(f"{base}/messages?" + urllib.parse.urlencode(
        {"labelIds": etiquetas[etiqueta], "q": consulta, "maxResults": LIMITE_DE_MENSAJES}), token=token)
    traidos = 0
    for m in lista.get("messages", []):
        if not re.fullmatch(r"[0-9a-zA-Z_-]{1,64}", m["id"]) or (destino / f"gmail-{m['id']}.eml").exists():
            continue
        crudo = base64.urlsafe_b64decode(_pedir(f"{base}/messages/{m['id']}?format=raw", token=token)["raw"] + "==")
        if len(crudo) > LIMITE_DE_BYTES:
            continue
        parcial = destino / f".gmail-{m['id']}"
        parcial.write_bytes(crudo)
        parcial.replace(destino / f"gmail-{m['id']}.eml")
        traidos += 1
    return traidos
