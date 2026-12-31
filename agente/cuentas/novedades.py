"""La bitácora del agente: qué avisó, cuándo y de qué cuenta. Solo se agrega; nada se borra ni se reemplaza.

La escriben las corridas (`Registro.anotar_novedad`) y la leen el agente, la terminal y el Excel. Lo que avisa n8n no se
copia: vive en `eventos.sqlite` y se junta al leer. Antes de guardar se tapa lo que no debe quedar escrito.
"""

import errno
import re
import sqlite3
import uuid
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import UTC, date, datetime, time
from urllib.error import URLError

NOVEDAD = ("hora", "corrida", "origen", "cuenta", "mes", "tipo", "mensaje")
TIPOS = ("empezo", "aviso", "listo", "falta", "fallo", "necesita_persona")
LARGO = 400

_TAPAR = ((r"(?:https?|blob|file)://\S+", "[enlace]"), (r"[^\s@<>()]+@[^\s@<>()]+\w", "[correo]"),
          (r"(?i)((?:c[oó]digo|code|clave|contraseña|password)\s*(?:es|is)?\s*[:=]\s*)\S+", r"\1[tapado]"),
          (r"(?i)(?:US\$|COP|USD|EUR|[$€£])\s*\d[\d.,]*", "[importe]"), (r"(?<![\w.,-])\d[\d.,]*[.,]\d{2}(?![\w-])", "[importe]"),
          (r"(?<![\w-])\d{6,8}(?![\w-])", "[tapado]"))

# Cómo se cuenta el final de una corrida: el tipo, qué pasó y qué hacer. Lo que no está aquí es un fallo.
_OTRA_VEZ = "pedirla otra vez; lo ya bajado no se repite."
_FINALES = {"completado": ("listo", "Terminó bien.", ""),
            "sin_acceso": ("necesita_persona", "No hay acceso guardado para esta cuenta.", "guardarlo en el Llavero."),
            "clave_rechazada": ("necesita_persona", "El sitio no aceptó la clave guardada.",
                                "corregirla en el Llavero antes de volver a entrar, para no bloquear la cuenta."),
            "falta_codigo": ("necesita_persona", "El sitio pidió un código y nadie lo escribió.", "pedirla otra vez con alguien que tenga el código."),
            "captcha": ("necesita_persona", "El sitio pidió comprobar que es una persona.", "pedirla otra vez con alguien frente a la ventana."),
            "otro_sitio": ("necesita_persona", "El ingreso llevó a un sitio que no es el del proveedor; no se escribió el acceso.",
                           "revisar con qué servicio entra esa cuenta."),
            "otra_cuenta": ("necesita_persona", "La ventana tenía abierta la sesión de otra persona; no se bajó nada.",
                            "cerrar esa sesión en la ventana y pedirla otra vez."),
            "sin_cuentas": ("necesita_persona", "No hay cuentas en la lista.", "agregarlas a la lista."),
            "espera_turno": ("aviso", "No se entró: había otra corrida en curso.", "pedirla cuando termine."),
            "ventana_cerrada": ("fallo", "Se cerró la ventana.", _OTRA_VEZ), "sin_ventana": ("fallo", "No se pudo abrir la ventana.",
                                                                                                 "revisar que Chrome abra y pedirla otra vez."),
            "no_se_pudo_escribir": ("fallo", "No se pudo escribir en el formulario de ingreso.",
                                    "mirar la ventana; si la página cambió, hay que ajustar el agente."),
            "sin_terminar": ("fallo", "El ingreso no terminó a tiempo.", _OTRA_VEZ),
            "sesion_cerrada": ("fallo", "El sitio volvió a pedir el ingreso a mitad de la descarga.", _OTRA_VEZ),
            "lista_ilegible": ("fallo", "No cargó la lista de facturas.", "pedirla otra vez; si se repite, hay que ajustar el agente."),
            "lista_sin_entender": ("fallo", "Cargó la lista de facturas, pero no se entendió.", "la página cambió: hay que ajustar el agente."),
            "interrumpida": ("fallo", "Se cortó antes de terminar.", _OTRA_VEZ),
            "en_curso": ("aviso", "Empezó y no hay registro de que terminara.", "")}
CODIGO_RECHAZADO = f"El sitio no aceptó el código que llegó al correo. Qué hacer: {_OTRA_VEZ}"

# Quién pidió la corrida: la terminal, el chat, el horario o «actualizar todas». Lo pone quien la lanza y lo lee el registro.
QUIENES = ("terminal", "chat", "horario", "actualizar_todas", "servicio")
_quien = ContextVar("quien_pidio", default=None)
_trabajo = ContextVar("trabajo", default=None)  # el número del pedido: une la solicitud con sus corridas, sus documentos y sus entregas
_otra_vez = ContextVar("otra_vez", default=False)  # la persona pidió entrar aunque la cuenta esté al día


@contextmanager
def pidiendo(quien, otra_vez=False, trabajo=None):
    """`trabajo`: el número que ya tiene el pedido en el servicio. Desde la terminal no hay uno, y se le da."""
    antes, insistia = _quien.set(quien if quien in QUIENES else "servicio"), _otra_vez.set(bool(otra_vez))
    otro = _trabajo.set(trabajo or f"t-{uuid.uuid4().hex[:12]}")
    try:
        yield
    finally:
        _quien.reset(antes)
        _otra_vez.reset(insistia)
        _trabajo.reset(otro)


def quien_pidio():
    return _quien.get()


def trabajo_en_curso():
    return _trabajo.get()


def pide_otra_vez():
    return _otra_vez.get()


def razon(error):
    """Por qué se cayó, en palabras. Nunca el texto del error, que puede traer datos: del texto solo se mira si es de red."""
    if isinstance(error, KeyboardInterrupt):
        return "La cortaron a mano."
    if "Timeout" in type(error).__name__:
        return "La página tardó demasiado en responder."
    if isinstance(error, (URLError, ConnectionError)) or re.search(r"net::ERR_(?:INTERNET|NAME|CONNECTION|NETWORK|ADDRESS|TIMED)", str(error)):
        return "No hubo conexión a internet o con el sitio."
    if isinstance(error, PermissionError):
        return "El equipo no dio permiso para abrir o guardar un archivo."
    if isinstance(error, OSError) and error.errno == errno.ENOSPC:
        return "No queda espacio en el disco."
    if isinstance(error, sqlite3.Error):
        return "No se pudo escribir en el registro."
    return f"Falló algo que el agente no esperaba ({type(error).__name__})."


def de_la_caida(error, paso=None):
    """El mensaje de una corrida que se cayó: por qué, en qué pantalla estaba y qué hacer."""
    donde = f" La última pantalla fue «{paso}»." if paso else ""
    return f"{razon(error)}{donde} Qué hacer: pedirla otra vez; si se repite, revisar el agente."


def limpiar(texto):
    """El texto sin correos, enlaces, importes ni códigos."""
    texto = " ".join(str(texto or "").split())
    for patron, en_su_lugar in _TAPAR:
        texto = re.sub(patron, en_su_lugar, texto)
    return texto[:LARGO]


def de_la_corrida(estado, nuevas=None, ya_estaban=None):
    """(tipo, mensaje) de cómo terminó una corrida."""
    tipo, mensaje, hacer = _FINALES.get(estado, ("fallo", f"No terminó ({estado}).", _OTRA_VEZ))
    if estado == "completado" and nuevas is not None:
        mensaje = f"Terminó bien: {nuevas} facturas nuevas, {ya_estaban or 0} ya estaban."
    return tipo, f"{mensaje} Qué hacer: {hacer}" if hacer else mensaje


def que_hacer(estado):
    """El siguiente paso después de una corrida que terminó así. Vacío si no hace falta nada."""
    return _FINALES.get(estado, ("fallo", "", _OTRA_VEZ))[2]


def de_n8n(evento):
    """Un evento de n8n con la forma de una novedad. None si solo dice que una ejecución empezó o terminó."""
    tipo, estado = evento.get("tipo"), evento.get("estado")
    if tipo == "ejecucion":
        return None
    que = {"entrada": "Llegó un correo o un archivo", "notificacion": "Aviso enviado" if estado == "enviada" else "Aviso que no se pudo enviar",
           "error": "Error"}.get(tipo, tipo)
    clase = "fallo" if tipo == "error" or (tipo == "notificacion" and estado != "enviada") else "aviso"
    partes = [que, evento.get("workflow"), evento.get("ruta"), evento.get("mensaje")]
    return {"hora": evento.get("hora") or evento.get("recibido"), "corrida": evento.get("trabajo") or None, "origen": "n8n", "cuenta": None, "mes": None,
            "tipo": clase, "mensaje": limpiar(" · ".join(p for p in partes if p))}


def hora_local(texto):
    """La hora guardada, que está en UTC, en la del equipo y sin zona: es para que la lea una persona."""
    try:
        return datetime.fromisoformat(texto).astimezone().strftime("%Y-%m-%d %H:%M:%S")
    except (TypeError, ValueError):
        return texto


def momento(texto):
    """La hora escrita en cualquier zona, en UTC. Lo que no se entiende queda al principio."""
    try:
        hora = datetime.fromisoformat(str(texto))
    except ValueError:
        return datetime.min.replace(tzinfo=UTC)
    return (hora if hora.tzinfo else hora.replace(tzinfo=UTC)).astimezone(UTC)


def desde_que_hora(desde):
    """«2026-12-30» es desde la medianoche de aquí, no la de Londres. Una hora completa se respeta."""
    if not desde:
        return None
    try:
        dia = date.fromisoformat(str(desde))
    except ValueError:
        return momento(desde)
    return datetime.combine(dia, time.min).astimezone(UTC)


def juntar(*listas, desde=None, cuenta=None, limite=50):
    """Las últimas, de la más vieja a la más nueva, con la hora de aquí."""
    corte, busca = desde_que_hora(desde), str(cuenta or "").strip().lower()
    filas = [f for lista in listas for f in lista if f and (corte is None or momento(f["hora"]) >= corte)
             and (not busca or busca in f"{f['cuenta'] or ''} {f['mensaje']}".lower())]
    filas.sort(key=lambda f: momento(f["hora"]))  # estable: en el mismo segundo queda el orden en que se anotaron
    return [{**f, "hora": momento(f["hora"]).astimezone().strftime("%Y-%m-%d %H:%M:%S")} for f in filas[-max(1, int(limite)):]]


def pendientes(entregas):
    """Lo que falta por entregar, según el último estado de cada cuenta y mes."""
    return [{c: e[c] for c in ("cuenta", "mes", "factura", "recibo", "motivo")} for e in entregas
            if not {e["factura"], e["recibo"]} <= {"en Drive", "no hay"}]
