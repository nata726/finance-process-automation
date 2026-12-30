"""Una corrida completa para una cuenta: abre su ventana propia, entra, baja lo que falta y lo sube a Drive.

La usan la terminal (`python -m cuentas adobe:teamadmin`) y el servicio (trabajo `facturas`).
«adobe» es la cuenta de siempre; «adobe:<nombre>» es otra cuenta del mismo proveedor, con su ítem del Llavero
(`finanzas-adobe-<nombre>`), su perfil de Chrome y su puerto. Así cada sitio la reconoce y casi nunca pide código.

«adobe:todas» corre las cuentas de `FACTURAS_CUENTAS`, varias a la vez (`FACTURAS_SIMULTANEAS`, 3 si no se dice). Cada
una va en su ventana; si una falla, las demás siguen. La subida a Drive es una sola, al final: así nada sube dos veces.
"""

import json
import os
import re
import secrets
import socket
import subprocess
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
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
TODAS = "todas"
# Las cuentas inventadas de la práctica: nombre y si su clave es la correcta. Una falla a propósito.
CUENTAS_PRACTICA = (("marketing", True), ("diseno", True), ("ventas", False))
NOMBRE_CUENTA = re.compile(r"[a-z0-9][a-z0-9-]{0,29}")


def separar(texto):
    nombre, _, cuenta = str(texto).partition(":")
    return nombre, cuenta


def valido(texto):
    if texto in (PRACTICA, f"{PRACTICA}:{TODAS}"):
        return os.environ.get("FACTURAS_PRACTICA") == "1"
    nombre, cuenta = separar(texto)
    return nombre in PROVEEDORES and (":" not in str(texto) or bool(NOMBRE_CUENTA.fullmatch(cuenta)))


def cuentas_de(nombre):
    """Las cuentas de ese proveedor en FACTURAS_CUENTAS ("adobe:uno, adobe:dos"), en orden y sin repetir.

    La lista se escribe a mano: no se deduce del Llavero, para no insistir en cuentas que todavía no funcionan."""
    lista = [parte.strip() for parte in os.environ.get("FACTURAS_CUENTAS", "").split(",")]
    return list(dict.fromkeys(c for c in lista if valido(c) and separar(c)[0] == nombre and separar(c)[1] != TODAS))


def _libre(puerto):
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", puerto)) != 0


def ventana(texto):
    """El ítem del Llavero, el perfil de Chrome y el puerto de esa cuenta. El puerto se anota la primera vez."""
    nombre, cuenta = separar(texto)
    proveedor, casa = PROVEEDORES[nombre], Path.home() / f"hermes-{nombre}"
    if nombre == "adobe" and not cuenta:  # la ventana de siempre
        return {"llavero": proveedor.llavero, "perfil": casa / "chrome", "puerto": PUERTO}
    anotado = casa / cuenta / "puerto"
    if anotado.exists():
        puerto = int(anotado.read_text().strip())
    else:
        usados = {int(a.read_text().strip()) for otro in PROVEEDORES  # de todos los proveedores: no se comparten ventanas
                  for a in (Path.home() / f"hermes-{otro}").glob("**/puerto") if a.parent.name != "chrome"}
        puerto = next(p for p in range(PRIMER_PUERTO_EXTRA, PRIMER_PUERTO_EXTRA + 200) if p not in usados and _libre(p))
        anotado.parent.mkdir(parents=True, exist_ok=True)
        anotado.write_text(str(puerto))
    return {"llavero": f"{proveedor.llavero}-{cuenta}".rstrip("-"), "perfil": casa / cuenta / "chrome", "puerto": puerto}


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


def _publicar_vista(carpeta):
    """Actualiza el archivo que lee Excel. Un fallo aquí se informa, pero no cambia el resultado de la descarga."""
    from analitica import adobe_csv

    try:
        hecho = adobe_csv.publicar_registro(base() / "facturas.sqlite", carpeta, Path(os.environ["FACTURAS_VISTA"]))
    except adobe_csv.ControlError as error:  # sus mensajes no traen valores ni nombres del origen
        return {"estado": "bloqueado", "motivo": str(error)}
    except Exception as error:  # noqa: BLE001 - otros mensajes pueden traer rutas o datos: solo se dice el tipo
        return {"estado": "bloqueado", "motivo": type(error).__name__}
    return {c: hecho[c] for c in ("estado", "nuevas", "modificadas")}


def _una_cuenta(texto, propia, anotado, pedir_codigo, decir):
    """Entra a una cuenta y baja lo que falta. No sube nada."""
    nombre, _ = separar(texto)
    proveedor = PROVEEDORES[nombre]
    vacio = {"proveedor": texto, "nuevas": 0, "ya_estaban": 0}
    try:
        acceso = acceso_guardado(propia["llavero"])
    except SinAcceso:
        return {**vacio, "estado": "sin_acceso"}
    if not abrir_ventana(propia["perfil"], propia["puerto"]):
        return {**vacio, "estado": "sin_ventana"}
    with sync_playwright() as pw:
        pagina = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{propia['puerto']}").contexts[0].new_page()
        pagina.bring_to_front()  # una pestaña propia: no depende de las que haya abiertas
        try:
            resultado = obtener(pagina, proveedor, acceso, anotado, base() / nombre, pedir_codigo, decir=decir,
                                ocr=ocr_del_entorno())
        except Error as error:
            if "closed" not in str(error):
                raise
            resultado = {**vacio, "estado": "ventana_cerrada"}
    resultado["proveedor"] = texto
    return resultado


def _guardar(nombre, anotado):
    """Sube a Drive lo pendiente y actualiza el archivo que lee Excel, si están encendidos."""
    carpeta = base() / nombre
    hecho = {"drive": subir_pendientes(anotado, nombre, carpeta, os.environ.get("FACTURAS_SUBIR_URL", ""), _clave())}
    if nombre == "adobe" and os.environ.get("FACTURAS_VISTA"):  # después de Drive: así el corte lleva el enlace
        hecho["vista"] = _publicar_vista(carpeta)
    return hecho


def _a_la_vez(texto, tareas):
    """Corre cada cuenta en su hilo, con un límite, y reúne lo que pasó. `tareas`: pares de nombre y función."""
    def una(tarea):
        nombre, hacer = tarea
        try:
            r = hacer()
        except Exception:  # noqa: BLE001 - una cuenta que falla no frena a las demás; el detalle puede traer datos
            r = {"estado": "fallo"}
        return {"cuenta": nombre, "estado": r["estado"], "nuevas": r.get("nuevas", 0),
                "ya_estaban": r.get("ya_estaban", 0)}, r.get("por_revisar", 0)
    limite = max(1, int(os.environ.get("FACTURAS_SIMULTANEAS") or 3))
    with ThreadPoolExecutor(max_workers=limite) as hilos:
        filas = list(hilos.map(una, tareas))
    cuentas = [fila for fila, _ in filas]
    bien = sum(1 for c in cuentas if c["estado"] == "completado")
    return {"proveedor": texto, "estado": "completado" if bien == len(cuentas) else "incompleto" if bien else "ninguna",
            "nuevas": sum(c["nuevas"] for c in cuentas), "ya_estaban": sum(c["ya_estaban"] for c in cuentas),
            "por_revisar": sum(revisar for _, revisar in filas), "cuentas": cuentas}


def _correr_todas(nombre, decir):
    texto, cuentas = f"{nombre}:{TODAS}", cuentas_de(nombre)
    if not cuentas:
        return {"proveedor": texto, "estado": "sin_cuentas", "nuevas": 0, "ya_estaban": 0}
    anotado = registro()
    propias = {c: ventana(c) for c in cuentas}  # los puertos se reparten antes, uno por uno
    # Sin buscar el código en el correo: con varias a la vez podría llegar a la cuenta equivocada. Va en la ventana.
    resultado = _a_la_vez(texto, [
        (separar(c)[1] or "principal",
         lambda c=c: _una_cuenta(c, propias[c], anotado, lambda: None, lambda aviso, c=c: decir(f"{c} · {aviso}")))
        for c in cuentas])
    if resultado["estado"] != "ninguna":
        resultado |= _guardar(nombre, anotado)
    return resultado


def _practicar_todas(decir):
    """Las cuentas inventadas, a la vez, cada una con su portal. Nada sale del equipo."""
    from . import portal_practica

    carpeta = Path(os.environ.get("FACTURAS_PRACTICA_BASE") or Path(__file__).resolve().parents[1] / "salidas"
                   / "facturas-practica") / time.strftime("%Y%m%d-%H%M%S-todas")
    carpeta.mkdir(parents=True, exist_ok=True)
    anotado, oculta = Registro(carpeta / "facturas.sqlite"), os.environ.get("FACTURAS_PRACTICA_OCULTA") == "1"

    def una(cuenta, serie, clave_buena):
        portal = portal_practica.encender(serie=serie, reconocida=True)
        try:
            with sync_playwright() as pw:
                navegador = pw.chromium.launch() if oculta else pw.chromium.launch(channel="chrome", headless=False)
                pagina = navegador.new_context(accept_downloads=True).new_page()
                acceso = (f"{cuenta}@practica.test", portal_practica.CLAVE if clave_buena else "clave-vieja-inventada")
                resultado = obtener(pagina, portal.proveedor, acceso, anotado, carpeta, limite=60, pausa=700,
                                    decir=lambda aviso: decir(f"{cuenta} · {aviso}"))
                navegador.close()
                return resultado
        finally:
            portal.apagar()
    resultado = _a_la_vez(f"{PRACTICA}:{TODAS}", [
        (cuenta, lambda cuenta=cuenta, serie=serie, buena=buena: una(cuenta, serie, buena))
        for serie, (cuenta, buena) in enumerate(CUENTAS_PRACTICA, start=1)])
    resultado["drive"] = subir_pendientes(anotado, PRACTICA, carpeta, os.environ.get("FACTURAS_PRACTICA_SUBIR_URL", ""),
                                          _clave())
    return resultado


def correr(texto, pedir_codigo=lambda: None, decir=print):
    """Devuelve el resultado de `obtener`, más `drive` y `vista` si terminó. Sin clave, sin código y sin importes.

    Con «:todas» devuelve además `cuentas`: qué pasó con cada una."""
    if texto == PRACTICA:
        return _correr_practica(pedir_codigo, decir)
    nombre, cuenta = separar(texto)
    if cuenta == TODAS:
        return _practicar_todas(decir) if nombre == PRACTICA else _correr_todas(nombre, decir)
    anotado = registro()
    resultado = _una_cuenta(texto, ventana(texto), anotado, pedir_codigo, decir)
    if resultado["estado"] == "completado":
        resultado |= _guardar(nombre, anotado)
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
