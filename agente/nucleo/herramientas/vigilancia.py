"""La salud del proceso: servicio, trabajos colgados, correos sin procesar y el informe del día."""

import json
import os
import re
from datetime import datetime

import httpx
from langchain_core.tools import tool

from . import conexion

CHROME = os.environ.get("CHROME_DEPURACION", "http://127.0.0.1:9222")
# Cuánto puede quedarse un trabajo en cada estado antes de que el agente lo marque como colgado (minutos).
PLAZOS = {"en_proceso": 20, "esperando_codigo": 15, "esperando_inicio_sesion": 70, "esperando_persona": 20, "procesando": 30, "esperando_aprobacion": 48 * 60}


@tool
def estado_finanzas() -> str:
    """Estado general del servicio de Finanzas: rutas, trabajos pendientes y lo que falta habilitar."""
    return json.dumps(conexion.pedir("GET", "/estado"), ensure_ascii=False)


IDENTIFICADOR = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")


@tool
def listar_trabajos(estado: str = "") -> str:
    """Lista los últimos trabajos del servicio. `estado` filtra (por ejemplo «esperando_aprobacion»); vacío, todos."""
    return json.dumps(conexion.pedir("GET", "/trabajos", params={"estado": estado} if estado else None), ensure_ascii=False)


@tool
def ver_trabajo(trabajo: str) -> str:
    """Muestra un trabajo del servicio por su identificador (millas empiezan con «m-»; extractos en PDF, con «p-»;
    facturas de proveedores, con «f-»; lotes de categorías para QuickBooks, con «c-»; preparaciones de un reporte, con «r-»)."""
    if not IDENTIFICADOR.fullmatch(trabajo):  # solo un identificador: así no alcanza otras rutas del servicio
        return json.dumps({"error": "Eso no es un identificador de trabajo. Usa uno de los que da `listar_trabajos`."},
                          ensure_ascii=False)
    return json.dumps(conexion.pedir("GET", f"/trabajos/{trabajo}"), ensure_ascii=False)


def minutos_desde(creado, ahora):
    try:
        momento = datetime.fromisoformat(str(creado).replace("Z", "+00:00"))
    except ValueError:
        return None
    if momento.tzinfo is not None:
        momento = momento.astimezone().replace(tzinfo=None)
    return (ahora - momento).total_seconds() / 60


def chrome_abierto():
    try:
        return httpx.get(f"{CHROME}/json/version", timeout=2).status_code == 200
    except httpx.HTTPError:
        return False


def salud_del_proceso(ahora=None, chrome=chrome_abierto):
    """Revisa el servicio, los trabajos colgados, los errores de n8n de hoy y la ventana de Chrome. Sin cifras."""
    ahora = ahora or datetime.now()
    alertas = []
    servicio = "responde" if conexion.pedir("GET", "/salud").get("ok") else "no responde"
    if servicio != "responde":
        alertas.append("El servicio de Finanzas no responde: n8n no puede pedirle nada. Hay que encenderlo.")
        return {"servicio": servicio, "chrome": "sin revisar", "alertas": alertas}
    lista = conexion.pedir("GET", "/trabajos")
    for t in (lista.get("trabajos") or []) + (lista.get("millas") or []):
        plazo, minutos = PLAZOS.get(t.get("estado")), minutos_desde(t.get("creado"), ahora)
        if plazo and minutos is not None and minutos > plazo:
            alertas.append(f"El trabajo {t.get('trabajo')} lleva {int(minutos)} minutos en «{t.get('estado')}» "
                           f"(plazo: {plazo}).")
    hoy = ahora.date().isoformat()
    for e in conexion.pedir("GET", "/eventos", params={"desde": hoy}).get("eventos") or []:
        alertas.append(f"n8n: falló «{e.get('nodo')}» en «{e.get('workflow')}» a las {e.get('hora')}: {e.get('mensaje')}")
    abierto = chrome()
    return {"servicio": servicio, "chrome": "abierto" if abierto else "cerrado", "alertas": alertas,
            "nota": "" if abierto else "La ventana de Chrome del agente está cerrada; se abre sola en la próxima revisión."}


def _supervisor():
    import supervisor
    return supervisor.desde_el_entorno()


@tool
def informe_operativo() -> str:
    """Estado operativo del día, con datos registrados: último ciclo del supervisor (hallazgos y lo que recuperó),
    correos de la etiqueta frente a los procesados, entradas, avisos enviados o fallidos, ejecuciones y errores de n8n.
    Úsala para «¿cómo va todo hoy?»."""
    return json.dumps(_supervisor().informe(), ensure_ascii=False)


@tool
def verificar_correos() -> str:
    """Compara los correos de la etiqueta autorizada de Gmail (solo los ids, sin abrirlos) con los que n8n procesó.
    Dice cuáles siguen pendientes. Si Gmail no está conectado, lo dice."""
    return json.dumps(_supervisor().ciclo(recuperar=False, avisar=False)["correos"], ensure_ascii=False)


@tool
def revisar_salud() -> str:
    """Revisa ahora si el proceso está sano: servicio, túnel, correos de la etiqueta frente a los procesados, avisos
    fallidos, errores de n8n de hoy, trabajos colgados y Chrome. Solo mira: no recupera ni avisa.
    Úsala primero cuando pregunten por un problema."""
    visto = _supervisor().ciclo(recuperar=False, avisar=False)
    return json.dumps({**visto, "supervisor_hace_min": conexion.pedir("GET", "/salud").get("supervisor_hace_min")}, ensure_ascii=False)
