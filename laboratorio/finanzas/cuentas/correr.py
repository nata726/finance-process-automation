"""Una corrida completa para un proveedor: abre la ventana propia, entra, baja lo que falta y lo sube a Drive.

La usan la terminal (`python -m cuentas adobe`) y el servicio (trabajo `facturas`). El acceso sale del Llavero.
"""

import json
import os
import socket
import subprocess
import time
import urllib.request
from pathlib import Path

from agente import SinAcceso, acceso_guardado
from playwright.sync_api import Error, sync_playwright

from .agente import PROVEEDORES, obtener
from .drive import subir_pendientes
from .registro import Registro

PUERTO = int(os.environ.get("CUENTAS_PUERTO", "9224"))


def base():
    return Path(os.environ.get("FACTURAS_BASE") or Path.home() / "Documents/Finanzas/Facturas")


def registro():
    base().mkdir(parents=True, exist_ok=True)
    return Registro(base() / "facturas.sqlite")


def _escucha():
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", PUERTO)) == 0


def _pestanas():
    with urllib.request.urlopen(f"http://127.0.0.1:{PUERTO}/json", timeout=10) as respuesta:
        return [p for p in json.loads(respuesta.read().decode()) if p.get("type") == "page"]


def abrir_ventana(proveedor):
    """La ventana del agente para esta cuenta. Si ya está abierta, se usa esa. Devuelve False si no se pudo."""
    if _escucha():
        if not _pestanas():  # Chrome sigue encendido pero le cerraron la ventana: se abre otra
            urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{PUERTO}/json/new?about:blank",
                                                          method="PUT"), timeout=10).close()
            time.sleep(2)
        return True
    perfil = Path.home() / f"hermes-{proveedor.nombre}" / "chrome"
    perfil.mkdir(parents=True, exist_ok=True)
    subprocess.Popen(["open", "-na", "Google Chrome", "--args", f"--remote-debugging-port={PUERTO}",
                      f"--user-data-dir={perfil}", "--no-first-run", "--no-default-browser-check", "about:blank"])
    for _ in range(40):
        if _escucha():
            time.sleep(2)
            return True
        time.sleep(0.5)
    return False


def _clave():
    """La clave del servicio, la misma que protege los webhooks de n8n."""
    if os.environ.get("AGENTE_CLAVE"):
        return os.environ["AGENTE_CLAVE"]
    archivo = Path(__file__).resolve().parents[1] / "servicio" / ".env"
    for linea in archivo.read_text(encoding="utf-8").splitlines() if archivo.exists() else []:
        if linea.startswith("AGENTE_CLAVE="):
            return linea.split("=", 1)[1].strip().strip('"')
    return ""


def correr(nombre, pedir_codigo=lambda: None, decir=print):
    """Devuelve el resultado de `obtener`, más `drive` si terminó. Sin clave, sin código y sin importes."""
    proveedor = PROVEEDORES[nombre]
    vacio = {"proveedor": nombre, "nuevas": 0, "ya_estaban": 0}
    try:
        acceso = acceso_guardado(proveedor.llavero)
    except SinAcceso:
        return {**vacio, "estado": "sin_acceso"}
    if not abrir_ventana(proveedor):
        return {**vacio, "estado": "sin_ventana"}
    anotado, carpeta = registro(), base() / nombre
    with sync_playwright() as pw:
        pagina = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{PUERTO}").contexts[0].new_page()
        pagina.bring_to_front()  # una pestaña propia: no depende de las que haya abiertas
        try:
            resultado = obtener(pagina, proveedor, acceso, anotado, carpeta, pedir_codigo, decir=decir)
        except Error as error:
            if "closed" not in str(error):
                raise
            resultado = {**vacio, "estado": "ventana_cerrada"}
    if resultado["estado"] == "completado":
        resultado["drive"] = subir_pendientes(anotado, nombre, carpeta, os.environ.get("FACTURAS_SUBIR_URL", ""),
                                              _clave())
    return resultado
