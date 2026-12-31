"""Por dónde salen las herramientas: el servicio de Finanzas y las órdenes a n8n. Nada más habla con ellos."""

import os
import time
from pathlib import Path

import httpx

import exportar

AGENTE = Path(__file__).resolve().parents[2]  # la carpeta agente/
SERVICIO = os.environ.get("SERVICIO_URL", "http://127.0.0.1:8780")
ACTIVOS = ("en_proceso",)
ESPERA_MILLAS = int(os.environ.get("ESPERA_MILLAS", "420"))  # segundos que se espera a que termine una revisión


def clave():
    if os.environ.get("AGENTE_CLAVE"):
        return os.environ["AGENTE_CLAVE"]
    for linea in (AGENTE / "servicio/.env").read_text(encoding="utf-8").splitlines():
        if linea.startswith("AGENTE_CLAVE="):
            return linea.split("=", 1)[1].strip().strip('"')
    raise RuntimeError("Falta la clave del servicio (servicio/.env).")


def pedir(metodo, ruta, **opciones):
    with httpx.Client(base_url=SERVICIO, timeout=opciones.pop("plazo", 30), headers={"Authorization": f"Bearer {clave()}"}) as cliente:
        respuesta = cliente.request(metodo, ruta, **opciones)
    try:
        return respuesta.json()
    except ValueError:
        return {"error": f"El servicio respondió {respuesta.status_code} sin datos."}


ACCIONES_N8N = ("leer_correo", "notificar", "reenviar")


def ordenar(accion, trabajo="", mensaje="", transporte=None):
    """Da una orden a n8n por el webhook «Finanzas · Órdenes del agente», con la misma clave del servicio."""
    if accion not in ACCIONES_N8N:
        return {"error": f"Acción no permitida: {accion}. Solo {', '.join(ACCIONES_N8N)}."}
    url = os.environ.get("N8N_ORDENES_URL", "")
    if not url:
        return {"error": "Falta N8N_ORDENES_URL: el workflow «Finanzas · Órdenes del agente» no está publicado."}
    try:
        with httpx.Client(timeout=30, transport=transporte) as cliente:
            respuesta = cliente.post(url, json={"accion": accion, "trabajo": trabajo, "mensaje": mensaje},
                                     headers={"Authorization": f"Bearer {clave()}"})
    except httpx.HTTPError as error:
        return {"error": f"n8n no responde: {type(error).__name__}."}
    if respuesta.status_code >= 400:
        return {"error": f"n8n respondió {respuesta.status_code}."}
    try:
        return respuesta.json()
    except ValueError:
        return {"estado": "recibida"}


def esperar(trabajo, dormir=time.sleep, reloj=time.monotonic):
    fin = reloj() + ESPERA_MILLAS
    while True:
        sobre = pedir("GET", f"/trabajos/{trabajo}")
        if sobre.get("estado") not in ACTIVOS or reloj() > fin:
            return sobre
        dormir(3)


def pedir_en_turno(datos, turnos=8):
    """Pide un trabajo de facturas. El servicio atiende uno a la vez: si hay otro en curso, espera a que termine y pide el suyo."""
    inicio = pedir("POST", "/trabajos", data=datos)
    while inicio.get("estado") == "espera_turno" and inicio.get("trabajo") and turnos:
        if esperar(inicio["trabajo"]).get("estado") in ACTIVOS:
            break  # el otro no terminó en el plazo
        inicio, turnos = pedir("POST", "/trabajos", data=datos), turnos - 1
    return inicio


def abrir_en_finder(ruta):
    exportar.abrir_en_finder(ruta)
