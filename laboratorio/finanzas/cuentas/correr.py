"""Una corrida completa para una cuenta: abre su ventana propia, entra, baja lo que falta y lo sube a Drive.

La usan la terminal (`python -m cuentas adobe:teamadmin`) y el servicio (trabajo `facturas`).
«adobe» es la cuenta de siempre; «adobe:<nombre>» es otra cuenta del mismo proveedor, con su ítem del Llavero
(`finanzas-adobe-<nombre>`), su perfil de Chrome y su puerto. Así cada sitio la reconoce y casi nunca pide código.
"""

import json
import os
import re
import secrets
import socket
import subprocess
import time
import urllib.request
from pathlib import Path

from agente import SinAcceso, acceso_guardado
from lector_documentos import leer as leer_documento
from lector_documentos import ocr_del_entorno
from playwright.sync_api import Error, sync_playwright
from validar_factura import validar

from .agente import PROVEEDORES, obtener
from .drive import subir_pendientes
from .registro import Registro

PUERTO = int(os.environ.get("CUENTAS_PUERTO", "9224"))
PRIMER_PUERTO_EXTRA = 9230
PRACTICA = "practica"  # el portal inventado: solo con FACTURAS_PRACTICA=1, para simular el código por correo
NOMBRE_CUENTA = re.compile(r"[a-z0-9][a-z0-9-]{0,29}")


def separar(texto):
    nombre, _, cuenta = str(texto).partition(":")
    return nombre, cuenta


def valido(texto):
    if texto == PRACTICA:
        return os.environ.get("FACTURAS_PRACTICA") == "1"
    nombre, cuenta = separar(texto)
    return nombre in PROVEEDORES and (":" not in str(texto) or bool(NOMBRE_CUENTA.fullmatch(cuenta)))


def _libre(puerto):
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", puerto)) != 0


def ventana(texto):
    """El ítem del Llavero, el perfil de Chrome y el puerto de esa cuenta. El puerto se anota la primera vez."""
    nombre, cuenta = separar(texto)
    proveedor, casa = PROVEEDORES[nombre], Path.home() / f"hermes-{nombre}"
    if not cuenta:
        return {"llavero": proveedor.llavero, "perfil": casa / "chrome", "puerto": PUERTO}
    anotado = casa / cuenta / "puerto"
    if anotado.exists():
        puerto = int(anotado.read_text().strip())
    else:
        usados = {int(a.read_text().strip()) for a in casa.glob("*/puerto")}
        puerto = next(p for p in range(PRIMER_PUERTO_EXTRA, PRIMER_PUERTO_EXTRA + 200) if p not in usados and _libre(p))
        anotado.parent.mkdir(parents=True, exist_ok=True)
        anotado.write_text(str(puerto))
    return {"llavero": f"{proveedor.llavero}-{cuenta}", "perfil": casa / cuenta / "chrome", "puerto": puerto}


def base():
    return Path(os.environ.get("FACTURAS_BASE") or Path.home() / "Documents/Finanzas/Facturas")


def registro():
    base().mkdir(parents=True, exist_ok=True)
    return Registro(base() / "facturas.sqlite")


def _escucha(puerto):
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", puerto)) == 0


def _pestanas(puerto):
    with urllib.request.urlopen(f"http://127.0.0.1:{puerto}/json", timeout=10) as respuesta:
        return [p for p in json.loads(respuesta.read().decode()) if p.get("type") == "page"]


def abrir_ventana(perfil, puerto):
    """La ventana del agente para esta cuenta. Si ya está abierta, se usa esa. Devuelve False si no se pudo."""
    if _escucha(puerto):
        if not _pestanas(puerto):  # Chrome sigue encendido pero le cerraron la ventana: se abre otra
            urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{puerto}/json/new?about:blank",
                                                          method="PUT"), timeout=10).close()
            time.sleep(2)
        return True
    perfil.mkdir(parents=True, exist_ok=True)
    subprocess.Popen(["open", "-na", "Google Chrome", "--args", f"--remote-debugging-port={puerto}",
                      f"--user-data-dir={perfil}", "--no-first-run", "--no-default-browser-check", "about:blank"])
    for _ in range(40):
        if _escucha(puerto):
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


def _correr_practica(pedir_codigo, decir):
    """El portal inventado, con un código nuevo en cada corrida. Nada sale del equipo ni sube a Drive.

    Como un portal real, «manda» el código por correo: se lo pasa a `pedir_codigo(simulado=…)` para que n8n envíe
    ese correo y después lo lea del buzón. El agente solo lo recibe cuando vuelve por el servicio.
    """
    from . import portal_practica

    portal = portal_practica.encender(codigo=str(secrets.randbelow(900000) + 100000))
    carpeta = Path(os.environ.get("FACTURAS_PRACTICA_BASE") or Path(__file__).resolve().parents[1] / "salidas"
                   / "facturas-practica") / time.strftime("%Y%m%d-%H%M%S")
    carpeta.mkdir(parents=True, exist_ok=True)
    oculta = os.environ.get("FACTURAS_PRACTICA_OCULTA") == "1"
    try:
        with sync_playwright() as pw:
            navegador = pw.chromium.launch() if oculta else pw.chromium.launch(channel="chrome", headless=False)
            pagina = navegador.new_context(accept_downloads=True).new_page()
            resultado = obtener(pagina, portal.proveedor, (portal_practica.USUARIO, portal_practica.CLAVE),
                                Registro(carpeta / "facturas.sqlite"), carpeta,
                                lambda: pedir_codigo(simulado=portal.codigo), limite=150, pausa=700, decir=decir)
            navegador.close()
    except Error as error:
        if "closed" not in str(error):
            raise
        resultado = {"proveedor": PRACTICA, "estado": "ventana_cerrada", "nuevas": 0, "ya_estaban": 0}
    finally:
        portal.apagar()
    return resultado


def correr(texto, pedir_codigo=lambda: None, decir=print):
    """Devuelve el resultado de `obtener`, más `drive` si terminó. Sin clave, sin código y sin importes."""
    if texto == PRACTICA:
        return _correr_practica(pedir_codigo, decir)
    nombre, _ = separar(texto)
    proveedor, propia = PROVEEDORES[nombre], ventana(texto)
    vacio = {"proveedor": texto, "nuevas": 0, "ya_estaban": 0}
    try:
        acceso = acceso_guardado(propia["llavero"])
    except SinAcceso:
        return {**vacio, "estado": "sin_acceso"}
    if not abrir_ventana(propia["perfil"], propia["puerto"]):
        return {**vacio, "estado": "sin_ventana"}
    anotado, carpeta = registro(), base() / nombre
    with sync_playwright() as pw:
        pagina = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{propia['puerto']}").contexts[0].new_page()
        pagina.bring_to_front()  # una pestaña propia: no depende de las que haya abiertas
        try:
            resultado = obtener(pagina, proveedor, acceso, anotado, carpeta, pedir_codigo, decir=decir,
                                ocr=ocr_del_entorno())
        except Error as error:
            if "closed" not in str(error):
                raise
            resultado = {**vacio, "estado": "ventana_cerrada"}
    resultado["proveedor"] = texto
    if resultado["estado"] == "completado":
        resultado["drive"] = subir_pendientes(anotado, nombre, carpeta, os.environ.get("FACTURAS_SUBIR_URL", ""),
                                              _clave())
    return resultado


def revalidar(texto, anotado=None, carpeta=None):
    """Vuelve a leer y a validar las facturas ya bajadas de un proveedor, sin entrar a ninguna cuenta.

    Sirve cuando cambian las reglas de lectura o para anotar lo bajado antes de que hubiera validación.
    Devuelve solo recuentos."""
    from collections import Counter

    nombre, _ = separar(texto)
    proveedor = PROVEEDORES[nombre]
    anotado, carpeta = anotado or registro(), Path(carpeta or base() / nombre)
    cuenta = Counter()
    for fila in anotado.para_revalidar(nombre):
        archivo = carpeta / (fila["archivo"] or "")
        if not archivo.is_file():
            cuenta["sin_archivo"] += 1
            continue
        leido = leer_documento(archivo.read_bytes(), archivo.name, ocr_del_entorno())
        validacion = validar(proveedor.leer(leido["texto"]))
        anotado.anotar_validacion(nombre, fila["clave"], leido["lectura"], validacion)
        cuenta[validacion["estado"]] += 1
    return dict(cuenta)
