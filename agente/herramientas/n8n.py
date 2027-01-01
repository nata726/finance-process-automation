"""Lo que n8n contó y las órdenes que se le dan."""

import json

from langchain_core.tools import tool

from . import conexion


@tool
def ver_eventos(desde: str = "") -> str:
    """Los errores que n8n le contó al servicio (workflow, ejecución, nodo, mensaje y hora). `desde`: fecha u hora ISO."""
    return json.dumps(conexion.pedir("GET", "/eventos", params={"desde": desde} if desde else None), ensure_ascii=False)


@tool
def ver_actividad_n8n(tipo: str = "", desde: str = "") -> str:
    """Lo que n8n le contó al servicio. `tipo`: entrada (correos y archivos detectados), notificacion (avisos
    enviados o fallidos), ejecucion o error; vacío, todo. `desde`: fecha u hora ISO."""
    params = {k: v for k, v in (("tipo", tipo), ("desde", desde)) if v}
    return json.dumps(conexion.pedir("GET", "/eventos", params=params or None), ensure_ascii=False)


@tool
def ordenar_a_n8n(accion: str, trabajo: str = "", mensaje: str = "") -> str:
    """Da una orden a n8n (pide permiso). `accion`: leer_correo (lee la etiqueta ahora; no duplica lo ya visto),
    notificar (envía por correo el resultado de `trabajo` o el `mensaje`) o reenviar (reenvía el aviso de `trabajo`)."""
    return json.dumps(conexion.ordenar(accion, trabajo, mensaje), ensure_ascii=False)
