"""Una corrida completa para una cuenta: abre su ventana propia, entra, baja lo que falta y lo sube a Drive.

La usan la terminal (`python principal.py cuentas adobe:teamadmin`) y el servicio (trabajo `facturas`).
«adobe» es la cuenta de siempre; «adobe:<nombre>» es otra cuenta del mismo proveedor, con su ítem del Llavero
(`finanzas-adobe-<nombre>`), su perfil de Chrome y su puerto. Así cada sitio la reconoce y casi nunca pide código.

«adobe:todas» corre las cuentas de `FACTURAS_CUENTAS`, varias a la vez (`FACTURAS_SIMULTANEAS`, 3 si no se dice). Cada
una va en su ventana; si una falla, las demás siguen. La subida a Drive es una sola, al final: así nada sube dos veces.
"""

import fcntl
import hashlib
import json
import os
import re
import secrets
import socket
import subprocess
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import replace
from pathlib import Path

from agente_millas import SinAcceso, acceso_guardado
from lector_documentos import leer as leer_documento
from lector_documentos import ocr_del_entorno
from playwright.sync_api import Error, sync_playwright
from validar_factura import validar

from .codigo_correo import CodigoDelCorreo
from .drive import subir_pendientes
from .memoria import al_dia
from .navegacion import PROVEEDORES, enmascarar, obtener
from .novedades import CODIGO_RECHAZADO, de_la_caida, de_la_corrida, pide_otra_vez
from .registro import Registro, titular_de

PUERTO = int(os.environ.get("CUENTAS_PUERTO", "9224"))
PRIMER_PUERTO_EXTRA = 9230
PRACTICA = "practica"  # el portal inventado: solo con FACTURAS_PRACTICA=1, para simular el código por correo
TODAS = "todas"
LO_QUE_FALTA = "adobe:entrega"  # la factura y el recibo que falten en la carpeta compartida
PRACTICA_AMAZON = f"{PRACTICA}:amazon"  # un Amazon inventado, con su propio registro
# Las cuentas inventadas de la práctica: nombre y si su clave es la correcta. Una falla a propósito.
CUENTAS_PRACTICA = (("marketing", True), ("diseno", True), ("ventas", False))
NOMBRE_CUENTA = re.compile(r"[a-z0-9][a-z0-9-]{0,29}")


def separar(texto):
    nombre, _, cuenta = str(texto).partition(":")
    return nombre, cuenta


def valido(texto):
    if texto in (PRACTICA, f"{PRACTICA}:{TODAS}", PRACTICA_AMAZON):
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


@contextmanager
def turno():
    """Una sola corrida a la vez sobre las cuentas reales, venga de la terminal, del chat o del horario. Da False si está ocupado.

    El candado es del sistema: si el proceso muere, queda libre solo."""
    base().mkdir(parents=True, exist_ok=True)
    with open(base() / ".turno", "w") as candado:
        try:
            fcntl.flock(candado, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            yield False
            return
        registro().cerrar_cortadas()
        yield True


def _sin_turno(texto):
    registro().anotar_hecho("solicitud", texto, motivo="espera_turno")
    registro().anotar_novedad(*de_la_corrida("espera_turno"), texto)
    return {"proveedor": texto, "estado": "espera_turno", "nuevas": 0, "ya_estaban": 0,
            "motivo": "Ya hay otra corrida en curso. No se entró a ninguna cuenta."}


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


def _base_practica():
    return Path(os.environ.get("FACTURAS_PRACTICA_BASE") or Path(__file__).resolve().parents[2] / "salidas" / "facturas-practica")


def registro_practica():
    """El registro de las cuentas inventadas. Es otro archivo: lo inventado nunca entra al registro de trabajo."""
    _base_practica().mkdir(parents=True, exist_ok=True)
    return Registro(_base_practica() / "facturas.sqlite")


def destinos_del_recorrido(practica=False):
    """Qué cuenta se pide de cada proveedor cuando se actualizan todas."""
    if practica:
        return {"adobe": f"{PRACTICA}:{TODAS}", "amazon": PRACTICA_AMAZON}
    return {"adobe": f"adobe:{TODAS}" if cuentas_de("adobe") else "adobe", "amazon": "amazon"}


def subir_todo(anotado, practica=False):
    """Sube lo que haya quedado sin subir, de todos los proveedores. No entra a ninguna cuenta."""
    carpeta, url = (_base_practica(), "FACTURAS_PRACTICA_SUBIR_URL") if practica else (base(), "FACTURAS_SUBIR_URL")
    partes = [subir_pendientes(anotado, p, carpeta / p, os.environ.get(url, ""), _clave())
              for p in ((PRACTICA, "amazon") if practica else ("adobe", "amazon"))]
    mal = next((p["drive"] for p in partes if p["drive"] != "subidas"), "subidas")
    return {"drive": mal, **{c: sum(p[c] for p in partes) for c in ("subidas", "pendientes")}}


def publicar_reporte(anotado, practica=False):
    """Completa lo que falte leyendo los PDF guardados y actualiza `Facturas.xlsx`. Un fallo se informa y queda el anterior."""
    from sincronizar_facturas import ControlError, sincronizar

    carpeta = _base_practica() if practica else base()
    try:
        for nombre in () if practica else ("adobe", "amazon"):
            revalidar(nombre, anotado, carpeta / nombre, solo_faltantes=True)
        return sincronizar(anotado, carpeta / "Facturas.xlsx")
    except ControlError as error:  # sus mensajes no traen valores ni nombres del origen
        return {"estado": "bloqueado", "motivo": str(error)}
    except Exception as error:  # noqa: BLE001 - otros mensajes pueden traer datos: solo se dice el tipo
        return {"estado": "bloqueado", "motivo": f"Falló ({type(error).__name__})."}


def _clave():
    """La clave del servicio, la misma que protege los webhooks de n8n."""
    return _ajuste("AGENTE_CLAVE")


def _ajuste(nombre):
    """Un ajuste del entorno o, si no está, de `servicio/.env`."""
    if os.environ.get(nombre):
        return os.environ[nombre]
    archivo = Path(__file__).resolve().parents[2] / "servicio" / ".env"
    for linea in archivo.read_text(encoding="utf-8").splitlines() if archivo.exists() else []:
        if linea.startswith(f"{nombre}="):
            return linea.split("=", 1)[1].strip().strip('"')
    return ""


def _correr_practica(pedir_codigo, decir):
    """El portal inventado, con un código nuevo en cada corrida. Nada sale del equipo ni sube a Drive.

    Como un portal real, «manda» el código por correo: se lo pasa a `pedir_codigo(simulado=…)` para que n8n envíe
    ese correo y después lo lea del buzón. El agente solo lo recibe cuando vuelve por el servicio.
    """
    from . import portal_practica

    portal = portal_practica.encender(codigo=str(secrets.randbelow(900000) + 100000))
    carpeta = _base_practica() / time.strftime("%Y%m%d-%H%M%S")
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


def codigo_del_correo(nombre, decir, **mas):
    """Quien le pregunta a n8n por el código de ese proveedor, o None si no está configurado."""
    url = _ajuste(f"N8N_CODIGOS_{nombre.upper()}_URL")
    if not url:
        return None
    try:
        return CodigoDelCorreo(url, acceso_guardado(f"finanzas-n8n-{nombre}")[1], decir, **mas)
    except (SinAcceso, ValueError):
        decir("El flujo de códigos no está bien configurado: el código lo escribe la persona.")
        return None


def _codigo_nuevo():
    return str(secrets.randbelow(900000) + 100000)


def con_traza(anotado, texto, hacer, correo=None, alcance="parcial"):
    """`alcance`: «completa» si revisa toda la lista de la cuenta; «parcial», si solo busca unos meses.

    Corre `hacer(registro)` y deja anotado qué pasó, también si se cae. `correo`: quien buscó el código, si lo hubo."""
    from .amazon import dias

    propio, corrida = anotado.empezar_corrida(texto, dias() if "amazon" in texto else None)
    propio.anotar_novedad("empezo", "Entrando a la cuenta.", texto)
    resultado, caida = {"estado": "fallo"}, None
    try:
        resultado = hacer(propio)
        return {**resultado, "corrida": corrida}
    except BaseException as error:  # también Ctrl+C: se anota y sigue su camino
        caida, error.anotado = error, corrida
        raise
    finally:
        vistas, estado = resultado.get("pantallas") or propio.pantallas(), resultado["estado"]
        traza = correo.traza() if correo else {}
        paso_el_codigo = "codigo" in vistas and vistas[-1] != "codigo"
        por = ("no_lo_pidio" if "codigo" not in vistas else "n8n" if traza.get("entregado") else "persona" if paso_el_codigo else "nadie")
        sirvio = None if por in ("no_lo_pidio", "nadie") else "si" if paso_el_codigo else None if caida else "no"
        comprobacion = "no" if "captcha" not in vistas and estado != "captcha" else (
            "quedo_pendiente" if estado == "captcha" else "la_paso_una_persona")
        anotado.cerrar_corrida(corrida, **{**resultado, "pantallas": " > ".join(vistas), "codigo_por": por,
                                           "motivo_codigo": traza.get("motivo"), "ejecucion": traza.get("ejecucion"),
                                           "comprobacion": comprobacion, "codigo_segundos": traza.get("segundos"), "codigo_sirvio": sirvio,
                                           "paso": vistas[-1] if vistas else None, "error": type(caida).__name__ if caida else None, "alcance": alcance})
        tipo, mensaje = de_la_corrida(estado, resultado.get("nuevas"), resultado.get("ya_estaban"))
        if caida:
            mensaje = de_la_caida(caida, vistas[-1] if vistas else None)
        elif estado == "falta_codigo" and sirvio == "no":
            mensaje = CODIGO_RECHAZADO
        propio.anotar_novedad(tipo, mensaje, texto)


def _una_cuenta(texto, propia, anotado, pedir_codigo, decir, correo=None):
    """Entra a una cuenta y baja lo que falta, y lo deja anotado. No sube nada."""
    return con_traza(anotado, texto, lambda propio: _entrar(texto, propia, propio, pedir_codigo, propio.contando(decir, texto)), correo, "completa")


def _sin_entrar(texto, anotado):
    """Lo que se responde de memoria si la cuenta ya está al día, o None si hay que entrar. Queda en la bitácora."""
    anotado.anotar_hecho("solicitud", texto)
    visto = None if pide_otra_vez() else al_dia(anotado, texto, base() / separar(texto)[0])
    if not visto:
        return None
    mensaje = f"No se entró a la cuenta. {visto['mensaje']}"
    anotado.anotar_novedad("aviso", mensaje, texto)
    return {"proveedor": texto, "estado": "completado", "nuevas": 0, "ya_estaban": visto["facturas"], "al_dia": mensaje}


def _entrar(texto, propia, anotado, pedir_codigo, decir, bajar=None):
    """`bajar`: qué hacer ya adentro, si no es lo de siempre."""
    nombre, _ = separar(texto)
    proveedor = replace(PROVEEDORES[nombre], bajar=bajar) if bajar else PROVEEDORES[nombre]
    vacio = {"proveedor": texto, "nuevas": 0, "ya_estaban": 0}
    try:
        acceso = acceso_guardado(propia["llavero"])
    except SinAcceso:
        return {**vacio, "estado": "sin_acceso"}
    if not abrir_ventana(propia["perfil"], propia["puerto"]):
        return {**vacio, "estado": "sin_ventana"}
    with sync_playwright() as pw:
        try:
            pagina = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{propia['puerto']}").contexts[0].new_page()
            pagina.bring_to_front()  # una pestaña propia: no depende de las que haya abiertas
            resultado = obtener(pagina, proveedor, acceso, anotado, base() / nombre, pedir_codigo, decir=decir,
                                ocr=ocr_del_entorno(), persona=os.environ.get("FACTURAS_PERSONA") == "1")
        except Error as error:
            if "closed" not in str(error) and "open a new tab" not in str(error):  # en Mac, sin ventana no se puede abrir una pestaña
                raise
            resultado = {**vacio, "estado": "ventana_cerrada"}
    return {**resultado, "proveedor": texto, "cuenta": enmascarar(acceso[0])}


def _guardar(nombre, anotado):
    """Sube a Drive lo pendiente y actualiza el archivo que lee Excel, si están encendidos."""
    carpeta = base() / nombre
    hecho = {"drive": subir_pendientes(anotado, nombre, carpeta, os.environ.get("FACTURAS_SUBIR_URL", ""), _clave())}
    if hecho["drive"]["drive"] not in ("subidas", "pendiente"):  # «pendiente»: la subida está apagada, no es un fallo
        anotado.anotar_novedad("fallo", f"Las facturas quedaron en el equipo, pero {hecho['drive']['pendientes']} no subieron a Drive. "
                               "Qué hacer: nada por ahora; se intenta otra vez en la próxima corrida.", nombre)
    if nombre == "adobe" and os.environ.get("FACTURAS_VISTA"):  # después de Drive: así el corte lleva el enlace
        hecho["vista"] = _publicar_vista(carpeta)
        _si_no_se_actualizo(anotado, hecho["vista"], "El archivo que lee Excel")
    if nombre == "amazon":
        hecho["excel"] = _excel_de_pedidos(anotado, carpeta, "amazon")
    return hecho


def _si_no_se_actualizo(anotado, hecho, que):
    if hecho.get("estado") == "bloqueado":
        anotado.anotar_novedad("fallo", f"{que} no se actualizó y queda el anterior. {hecho.get('motivo') or ''}")
    return hecho


def _reporte(anotado):
    """Actualiza el Excel. Si no se pudo, también queda en la bitácora."""
    return _si_no_se_actualizo(anotado, publicar_reporte(anotado), "El Excel de facturas")


def _excel_de_pedidos(anotado, carpeta, texto):
    from servicio.pedidos import Pedidos

    return Pedidos(lambda: anotado, None, carpeta).exportar(archivo="pedidos-amazon.xlsx", corridas=anotado.corridas(texto))["excel"]


def _con_mensaje(resultado):
    sin_pedidos = resultado["estado"] == "completado" and resultado.get("vistos") == 0
    return {**resultado, "mensaje": "Sin pedidos en el periodo."} if sin_pedidos else resultado


def _a_la_vez(texto, tareas):
    """Corre cada cuenta en su hilo, con un límite, y reúne lo que pasó. `tareas`: pares de nombre y función."""
    def una(tarea):
        nombre, hacer = tarea
        try:
            r = hacer()
        except Exception:  # noqa: BLE001 - una cuenta que falla no frena a las demás; el detalle puede traer datos
            r = {"estado": "fallo"}
        return {"cuenta": nombre, "estado": r["estado"], "nuevas": r.get("nuevas", 0),
                "ya_estaban": r.get("ya_estaban", 0), **({"al_dia": r["al_dia"]} if r.get("al_dia") else {})}, r.get("por_revisar", 0)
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
    anotado = registro()
    if not cuentas:
        anotado.anotar_novedad(*de_la_corrida("sin_cuentas"), texto)
        return {"proveedor": texto, "estado": "sin_cuentas", "nuevas": 0, "ya_estaban": 0}
    sin_entrar = {c: _sin_entrar(c, anotado) for c in cuentas}
    propias = {c: ventana(c) for c in cuentas if not sin_entrar[c]}  # los puertos se reparten antes, uno por uno
    # Sin buscar el código en el correo: con varias a la vez podría llegar a la cuenta equivocada. Va en la ventana.
    resultado = _a_la_vez(texto, [
        (separar(c)[1] or "principal",
         lambda c=c: sin_entrar[c] or _una_cuenta(c, propias[c], anotado, lambda: None, lambda aviso, c=c: decir(f"{c} · {aviso}")))
        for c in cuentas])
    if resultado["estado"] != "ninguna":
        resultado |= _guardar(nombre, anotado)
    resultado["reporte"] = _reporte(anotado)
    return resultado


def _practicar_todas(decir):
    """Las cuentas inventadas, a la vez, cada una con su portal. Nada sale del equipo."""
    from . import portal_practica

    anotado, carpeta = registro_practica(), _base_practica() / PRACTICA  # siempre la misma: así se ve que no repite
    carpeta.mkdir(parents=True, exist_ok=True)
    oculta = os.environ.get("FACTURAS_PRACTICA_OCULTA") == "1"

    def una(cuenta, serie, clave_buena):
        return con_traza(anotado, f"{PRACTICA}:{cuenta}", lambda propio: entrar(propio, cuenta, serie, clave_buena))

    def entrar(propio, cuenta, serie, clave_buena):
        portal = portal_practica.encender(serie=serie, reconocida=True)
        try:
            with sync_playwright() as pw:
                navegador = pw.chromium.launch() if oculta else pw.chromium.launch(channel="chrome", headless=False)
                pagina = navegador.new_context(accept_downloads=True).new_page()
                acceso = (f"{cuenta}@practica.test", portal_practica.CLAVE if clave_buena else "clave-vieja-inventada")
                resultado = obtener(pagina, portal.proveedor, acceso, propio, carpeta, limite=60, pausa=700,
                                    decir=propio.contando(lambda aviso: decir(f"{cuenta} · {aviso}"), f"{PRACTICA}:{cuenta}"))
                navegador.close()
                return {**resultado, "proveedor": f"{PRACTICA}:{cuenta}", "cuenta": enmascarar(acceso[0])}
        finally:
            portal.apagar()
    resultado = _a_la_vez(f"{PRACTICA}:{TODAS}", [
        (cuenta, lambda cuenta=cuenta, serie=serie, buena=buena: una(cuenta, serie, buena))
        for serie, (cuenta, buena) in enumerate(CUENTAS_PRACTICA, start=1)])
    resultado["drive"] = subir_pendientes(anotado, PRACTICA, carpeta, os.environ.get("FACTURAS_PRACTICA_SUBIR_URL", ""),
                                          _clave())
    return resultado


def registro_practica_amazon():
    """El registro inventado y la carpeta de los pedidos de Amazon."""
    carpeta = _base_practica() / "amazon"
    carpeta.mkdir(parents=True, exist_ok=True)
    return registro_practica(), carpeta


def _practicar_amazon(decir):
    """El Amazon inventado. La carpeta es siempre la misma: así se ve que actualizar no repite."""
    from . import portal_amazon

    anotado, carpeta = registro_practica_amazon()
    correo, codigo = None, portal_amazon.CODIGO
    if os.environ.get("FACTURAS_PRACTICA_CODIGO") == "n8n":  # n8n manda el código inventado por correo y después lo lee
        codigo = _codigo_nuevo()
        correo = codigo_del_correo("amazon", decir, simulado=codigo)
    portal, oculta = portal_amazon.encender(codigo), os.environ.get("FACTURAS_PRACTICA_OCULTA") == "1"

    def entrar(propio):
        cuenta = enmascarar(portal_amazon.USUARIO)
        try:
            with sync_playwright() as pw:
                navegador = pw.chromium.launch() if oculta else pw.chromium.launch(channel="chrome", headless=False)
                resultado = obtener(navegador.new_context().new_page(), portal.proveedor, (portal_amazon.USUARIO, portal_amazon.CLAVE),
                                    propio, carpeta, correo or (lambda: codigo), limite=130 if correo else 60, pausa=400,
                                    decir=propio.contando(decir, PRACTICA_AMAZON))
                navegador.close()
        except Error as error:
            if "closed" not in str(error):
                raise
            resultado = {"estado": "ventana_cerrada", "nuevas": 0, "ya_estaban": 0}
        return {**resultado, "proveedor": PRACTICA_AMAZON, "cuenta": cuenta}
    try:
        resultado = con_traza(anotado, PRACTICA_AMAZON, entrar, correo)
    finally:
        portal.apagar()
    if resultado["estado"] == "completado":
        resultado["excel"] = _excel_de_pedidos(anotado, carpeta, PRACTICA_AMAZON)
    return _con_mensaje(resultado)


@contextmanager
def _anotando_caidas(texto):
    """Lo que se cae fuera del ingreso también queda en la bitácora, una sola vez."""
    try:
        yield
    except Exception as error:
        if not getattr(error, "anotado", None):
            try:
                de_donde = registro_practica() if texto.startswith(PRACTICA) else registro()
                error.anotado = de_donde.anotar_novedad("fallo", de_la_caida(error), texto)
            except Exception:  # noqa: BLE001, S110 - si ni el registro abre, lo que importa es el error de verdad
                pass
        raise


def correr(texto, pedir_codigo=lambda: None, decir=print):
    """Devuelve el resultado de `obtener`, más `drive` y `vista` si terminó. Sin clave, sin código y sin importes.

    Con «:todas» devuelve además `cuentas`: qué pasó con cada una."""
    with _anotando_caidas(texto):
        return _correr(texto, pedir_codigo, decir)


def _correr(texto, pedir_codigo, decir):
    if texto == PRACTICA:
        return _correr_practica(pedir_codigo, decir)
    if texto == PRACTICA_AMAZON:
        return _practicar_amazon(decir)
    if texto == LO_QUE_FALTA:
        return entregar_lo_que_falta(decir)
    if texto == f"{PRACTICA}:{TODAS}":
        return _practicar_todas(decir)
    with turno() as mio:
        return _correr_real(texto, pedir_codigo, decir) if mio else _sin_turno(texto)


def _correr_real(texto, pedir_codigo, decir):
    nombre, cuenta = separar(texto)
    if cuenta == TODAS:
        return _correr_todas(nombre, decir)
    anotado = registro()
    correo = codigo_del_correo(nombre, anotado.contando(decir, texto)) if nombre == "amazon" else None
    pedir = (lambda: pedir_codigo() or correo()) if correo else pedir_codigo
    resultado = _sin_entrar(texto, anotado) or _una_cuenta(texto, ventana(texto), anotado, pedir, decir, correo)
    if resultado["estado"] == "completado":
        resultado |= _guardar(nombre, anotado)
    resultado["reporte"] = _reporte(anotado)  # también si no terminó: la hoja «Cuentas» lo dice
    return _con_mensaje(resultado)


LISTA_ENTREGA = Path(__file__).resolve().parents[2] / "salidas" / "real" / "entrega-adobe.txt"
CLAVE_DRIVE = "finanzas-n8n-drive"
URL_ENTREGA = LISTA_ENTREGA.with_name("entrega-url.txt")  # la dirección del flujo: local, no se versiona


def destino_drive(donde=None):
    """(la carpeta compartida, None), o (None, por qué no se puede). `donde`: el archivo con la dirección de otro flujo, con la misma clave."""
    from .drive import Destino

    archivo = donde or URL_ENTREGA
    url = ("" if donde else _ajuste("FACTURAS_ENTREGA_URL")) or (archivo.read_text(encoding="utf-8").strip() if archivo.is_file() else "")
    if not url:
        return None, f"Falta la dirección del flujo de Drive: {archivo}"
    try:
        return Destino(url, acceso_guardado(CLAVE_DRIVE)[1]), None
    except SinAcceso:
        return None, "Falta la clave del flujo de Drive: uv run python principal.py cuentas clave-drive"


def seguimiento(anotado=None):
    """Pone al día la hoja de seguimiento. No entra a ninguna cuenta ni sube documentos; si falla, lo demás ya quedó."""
    from . import seguimiento as hoja

    url = _ajuste("SEGUIMIENTO_URL")
    if not url:
        return hoja.actualizar(None, None, None)
    try:
        return hoja.actualizar(anotado or registro(), url, acceso_guardado(CLAVE_DRIVE)[1])
    except SinAcceso:
        return {"estado": "apagado", "motivo": "Falta la clave del flujo de Drive: uv run python principal.py cuentas clave-drive"}


def entregar_suscripciones(meses, solo=(), otra_vez=(), decir=print, **mas):
    """La entrega a la carpeta compartida. Si no pudo ni empezar, el motivo también queda en la bitácora."""
    with _anotando_caidas(LO_QUE_FALTA), turno() as mio:
        if not mio:
            return {**_sin_turno(LO_QUE_FALTA), "entregas": []}
        resultado = _entregar_suscripciones(meses, solo, otra_vez, decir, **mas)
    if resultado["estado"].startswith("sin_"):
        registro().anotar_novedad("necesita_persona", f"La entrega a Drive no empezó. {resultado['motivo']}", origen="entrega")
    hoja = seguimiento()  # si falla, la entrega ya quedó: la próxima vez se manda solo la hoja
    return resultado if hoja["estado"] == "apagado" else {**resultado, "seguimiento": hoja}


def _entregar_suscripciones(meses, solo, otra_vez, decir, sin_entrar=()):
    """La factura y el recibo de cada cuenta de la lista, en la carpeta compartida: una cuenta a la vez.

    `solo`: algunas cuentas de la lista. `otra_vez`: «factura» o «recibo», para volver a bajarlos porque alguien lo pidió.
    `sin_entrar`: cuentas a las que solo se les entrega lo que ya está en el equipo."""
    from .entrega import MES, Cuenta, entregar, leer_cuentas, leer_lista

    if not meses or not all(MES.fullmatch(m) for m in meses):
        return {"estado": "sin_meses", "motivo": "Hay que decir los meses, así: 2026-11 2026-12.", "entregas": []}
    if not LISTA_ENTREGA.is_file():
        return {"estado": "sin_cuentas", "motivo": f"Falta la lista de cuentas: {LISTA_ENTREGA}", "entregas": []}
    activas, pendientes = leer_lista(LISTA_ENTREGA)
    raras = set(solo) - {t for t, _ in activas}
    if raras or not all(valido(t) and separar(t)[0] == "adobe" for t, _ in activas):
        return {"estado": "sin_cuentas", "motivo": f"No están activas en la lista: {', '.join(sorted(raras))}", "entregas": []}
    destino, motivo = destino_drive()
    if not destino:
        return {"estado": "sin_drive", "motivo": motivo, "entregas": []}
    anotado, cuentas, sin_acceso = registro(), [], []
    anotado.anotar_cuentas(leer_cuentas(LISTA_ENTREGA))
    for texto, nombre in activas:
        if solo and texto not in solo:
            continue
        try:
            correo = acceso_guardado(ventana(texto)["llavero"])[0]
            cuentas.append(Cuenta(texto, nombre, enmascarar(correo), titular_de(correo)))
        except SinAcceso:
            sin_acceso.append((texto, nombre, "No hay acceso guardado para esta cuenta."))

    for cuenta in cuentas:
        anotado.anotar_hecho("solicitud", cuenta.texto, motivo="entrega")

    def entrar(cuenta, bajar):
        return con_traza(anotado, cuenta.texto, lambda propio: _entrar(cuenta.texto, ventana(cuenta.texto), propio, lambda: None,
                                                                       propio.contando(lambda aviso: decir(f"      {aviso}"), cuenta.texto), bajar))
    resultado = entregar(cuentas, meses, anotado, base() / "adobe", entrar, destino, decir=decir, otra_vez=otra_vez,
                         ocr=ocr_del_entorno(), sin_entrar=sin_entrar)
    if resultado["estado"] == "sin_drive":
        return resultado
    otras = [{"cuenta": n, "proveedor": separar(t)[0], "mes": m, "factura": "pendiente", "recibo": "pendiente", "motivo": motivo}
             for t, n, motivo in (*sin_acceso, *(() if solo else pendientes)) for m in sorted(set(meses))]
    anotado.anotar_situacion(otras)
    for texto, _, motivo in (*sin_acceso, *(() if solo else pendientes)):
        anotado.anotar_novedad("necesita_persona", f"Pendiente. {motivo}", texto, origen="entrega")
    return {**resultado, "entregas": [*resultado["entregas"], *otras], "reporte": _reporte(anotado)}


def entregar_lo_que_falta(decir=print):
    """Busca solo lo que el registro dice que falta: ni meses que nadie pidió, ni cuentas que ya están completas.

    Una cuenta cuya clave fue rechazada no se vuelve a intentar sola, para no bloquearla: la persona corrige la clave y la
    corre desde la terminal. Lo que ya se le había bajado sí se entrega: para eso no hace falta entrar."""
    from .actividad import por_entregar
    from .entrega import BAJADO, LISTO, NO_HAY, leer_lista

    if not LISTA_ENTREGA.is_file():
        registro().anotar_novedad(*de_la_corrida("sin_cuentas"), LO_QUE_FALTA, origen="entrega")
        return {"proveedor": LO_QUE_FALTA, "estado": "sin_cuentas", "motivo": "Falta la lista de cuentas de la entrega.", "entregas": []}
    anotado, activas = registro(), {n: t for t, n in leer_lista(LISTA_ENTREGA)[0]}
    faltan, rechazadas, solo_subir = {}, set(), set()
    en_el_equipo = {(d["cuenta"], d["periodo"]) for d in por_entregar(anotado)}
    for e in anotado.entregas():
        if e["cuenta"] not in activas or e["proveedor"] not in (None, "", separar(activas[e["cuenta"]])[0]) or {e["factura"], e["recibo"]} <= {LISTO, NO_HAY}:
            continue
        texto = activas[e["cuenta"]]
        ultima = anotado.corridas(texto, limite=1)
        if ultima and ultima[0]["estado"] == "clave_rechazada":
            rechazadas.add(texto)
            if BAJADO in (e["factura"], e["recibo"]) or (texto, e["mes"]) in en_el_equipo:
                solo_subir.add(texto)
                faltan.setdefault(texto, set()).add(e["mes"])
        else:
            faltan.setdefault(texto, set()).add(e["mes"])
    for texto in sorted(rechazadas):
        anotado.anotar_novedad("necesita_persona", "No se intentó: el sitio ya rechazó la clave guardada. Hay que corregirla.",
                               texto, origen="entrega")
    resultado = {"estado": "completado"}
    if faltan:
        resultado = entregar_suscripciones(sorted(set().union(*faltan.values())), tuple(faltan), decir=decir,
                                           **({"sin_entrar": tuple(sorted(solo_subir))} if solo_subir else {}))
    estado = "incompleto" if rechazadas and resultado["estado"] == "completado" else resultado["estado"]
    campos = ("cuenta", "mes", "factura", "recibo", "motivo")  # sin enlaces
    return {**resultado, "proveedor": LO_QUE_FALTA, "estado": estado,
            "entregas": [{c: e[c] for c in campos} for e in anotado.entregas()]}


def crear_clave_drive():
    """Crea la clave del flujo de Drive, la guarda en el Llavero y la deja copiada para pegarla en n8n. No la muestra."""
    clave = secrets.token_urlsafe(32)
    # Por la entrada y no como argumento: así no se ve en la lista de procesos.
    subprocess.run(["security", "-i"], input=f'add-generic-password -U -a agente -s {CLAVE_DRIVE} -w "{clave}"\n', text=True, check=True,
                   capture_output=True)
    subprocess.run(["pbcopy"], input=f"Bearer {clave}", text=True, check=True)


def revalidar(texto, anotado=None, carpeta=None, solo_faltantes=False):
    """Vuelve a leer y a validar las facturas ya bajadas de un proveedor, sin entrar a ninguna cuenta.

    Sirve cuando cambian las reglas de lectura o para completar lo bajado antes (`solo_faltantes`: lo que no tiene huella).
    Devuelve solo recuentos."""
    from collections import Counter

    nombre, _ = separar(texto)
    proveedor = PROVEEDORES[nombre]
    anotado, carpeta = anotado or registro(), Path(carpeta or base() / nombre)
    cuenta = Counter()
    for fila in anotado.sin_completar(nombre) if solo_faltantes else anotado.para_revalidar(nombre):
        archivo = carpeta / (fila["archivo"] or "")
        if not archivo.is_file():
            cuenta["sin_archivo"] += 1
            continue
        contenido = archivo.read_bytes()
        leido = leer_documento(contenido, archivo.name, ocr_del_entorno())
        datos = proveedor.leer(leido["texto"])
        validacion = validar(datos)
        anotado.completar(nombre, fila["clave"], datos, hashlib.sha256(contenido).hexdigest())
        anotado.anotar_validacion(nombre, fila["clave"], leido["lectura"], validacion)
        cuenta[validacion["estado"]] += 1
    return dict(cuenta)
