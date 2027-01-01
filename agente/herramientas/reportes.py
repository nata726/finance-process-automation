"""Los reportes que pide el Gerente: cuáles hay, prepararlos, verlos y decidir."""

import json
import re
from pathlib import Path
from typing import Literal

import httpx
from langchain_core.tools import tool

from . import conexion
from .gastos import SEGUN_EL_MODULO

AGENTE = Path(__file__).resolve().parents[1]  # la carpeta agente/
ESTADO_POR_FUENTE = {"practica": "en_practica", "real": "por_validar"}
QUE_SIGNIFICA = {"listo": "Responde con datos reales y el Project Manager validó el modelo.",
                 "por_validar": "Hay datos reales, pero el Project Manager no ha validado el modelo.",
                 "en_practica": "Responde con datos inventados o de ensayo: no sirve para informar.",
                 "sin_fuente": "Todavía no hay de dónde leer los datos.",
                 "sin_comprobar": "El servicio no respondió: no se sabe qué fuentes hay."}


def _catalogo():
    return json.loads((AGENTE / "procesos/catalogo.json").read_text(encoding="utf-8"))


@tool
def ver_reportes() -> str:
    """Cómo va cada reporte del Gerente, en su orden: qué pregunta responde, si hoy tiene datos (`listo`,
    `por_validar`, `en_practica`, `sin_fuente` o `sin_comprobar`), qué falta, quién lo resuelve, qué guía seguir y
    cómo terminó la última vez que se preparó (`ultima_corrida`). Si trae `datos_nuevos`, hay datos más recientes
    que nadie ha preparado.
    También lista lo que está en pausa. Solo lee; no calcula ningún reporte ni trae importes."""
    try:
        respuesta = conexion.pedir("GET", "/fuentes")
    except httpx.HTTPError as error:
        respuesta = {"error": type(error).__name__}
    fuentes = respuesta.get("fuentes")
    fichas, reportes = _catalogo(), []
    for ficha in (f for f in fichas if f["grupo"] == "reporte"):
        fuente = (fuentes or {}).get(ficha["fuente"], {})
        estado = "sin_comprobar" if fuentes is None else ESTADO_POR_FUENTE.get(fuente.get("estado"), "sin_fuente")
        if estado == "por_validar" and ficha["validado"]:
            estado = "listo"
        reporte = {k: ficha[k] for k in ("id", "nombre", "pregunta", "existe", "falta", "resuelve", "fase", "guia",
                                         "herramientas") if ficha[k]}
        reporte.update(estado=estado, significa=QUE_SIGNIFICA[estado])
        if fuente.get("exportado"):
            reporte["a_fecha_de"] = fuente["exportado"]
        if corrida := (respuesta.get("corridas") or {}).get(ficha["id"]):
            reporte["ultima_corrida"] = corrida
        reportes.append(reporte)
    return json.dumps({"servicio": "responde" if fuentes is not None else "no responde",
                       "practica": bool(respuesta.get("practica")), "reportes": reportes,
                       "en_pausa": [f["nombre"] for f in fichas if f["grupo"] == "en_pausa"]}, ensure_ascii=False)


CORRIDA = re.compile(r"r-[a-z0-9]{1,32}")
NO_ES_CORRIDA = json.dumps({"error": "Eso no es la corrida de un reporte: empiezan con «r-»."}, ensure_ascii=False)
SE_PREPARAN = ("recibos",)
SIGUIENTE_CORRIDA = {
    "por_revisar": "Di los recuentos, de qué fecha es la exportación y dónde está el Excel. Falta que una persona lo abra y "
                   "decida. Tú no decides.",
    "detenido": "Di en qué paso se detuvo y por qué, con el mensaje tal cual. El mensaje también dice qué pasa con el corte anterior.",
    "sin_cambios": "No hay datos nuevos desde el reporte revisado: es el que vale.",
    "rechazado": "Di el motivo del rechazo. Con otra exportación se puede preparar de nuevo.",
}


def _corrida(sobre):
    salida = {k: v for k, v in sobre.items() if k != "ruta" and v not in (None, "", [])}
    if siguiente := SIGUIENTE_CORRIDA.get(sobre.get("estado")):
        salida["siguiente"] = siguiente
    if sobre.get("resumen"):
        salida["segun_el_modulo"] = SEGUN_EL_MODULO
    return json.dumps(salida, ensure_ascii=False)


@tool
def preparar_reporte(reporte: str = "recibos") -> str:
    """Prepara un reporte de principio a fin: busca la exportación, la controla, la cruza con las facturas bajadas,
    cuenta por titular, crea el Excel y lo deja por revisar. Si algo no cuadra se detiene y dice qué. No repite un
    reporte si los datos son los mismos. Hoy solo `recibos`; de los demás (`quickbooks`, `inventario`, `puntos`,
    `gastos-ti`, `caja`) dice qué les falta. Sin importes ni nombres de personas."""
    ficha = next((f for f in _catalogo() if f["grupo"] == "reporte" and f["id"] == reporte), None)
    if ficha is None:
        return json.dumps({"error": f"No existe el reporte «{reporte}». Mira `ver_reportes`."}, ensure_ascii=False)
    if reporte not in SE_PREPARAN:
        return json.dumps({"reporte": reporte, "estado": "no_disponible", "falta": ficha["falta"], "resuelve": ficha["resuelve"],
                           "mensaje": f"El reporte «{ficha['nombre']}» todavía no se puede preparar."}, ensure_ascii=False)
    return _corrida(conexion.pedir("POST", "/trabajos", data={"ruta": "reporte", "reporte": reporte}))


@tool
def ver_corrida(trabajo: str = "") -> str:
    """La preparación de un reporte («r-…»): en qué paso va, qué control no pasó, los recuentos, dónde está el Excel y
    la `huella` de lo que se vio. Sin `trabajo`, la más reciente."""
    if not trabajo:
        corridas = conexion.pedir("GET", "/trabajos").get("reportes") or []
        if not corridas:
            return json.dumps({"estado": "sin_corridas", "mensaje": "Todavía no se ha preparado ningún reporte."},
                              ensure_ascii=False)
        trabajo = corridas[0]["trabajo"]
    if not CORRIDA.fullmatch(trabajo):
        return NO_ES_CORRIDA
    return _corrida(conexion.pedir("GET", f"/trabajos/{trabajo}"))


@tool
def decidir_reporte(trabajo: str, huella: str, accion: Literal["aprobar", "rechazar"], motivo: str = "") -> str:
    """Anota la decisión de la persona sobre un reporte por revisar. Pide permiso siempre. Solo cuando ella lo pide
    después de verlo; nunca por tu cuenta. `huella` es la que dio la corrida que ella vio: si los datos cambiaron, no
    vale. Para rechazar hace falta el `motivo`, con las palabras de la persona. No escribe en ningún libro ni en el módulo."""
    if not CORRIDA.fullmatch(trabajo):
        return NO_ES_CORRIDA
    return _corrida(conexion.pedir("POST", f"/trabajos/{trabajo}/decision", json={"accion": accion, "huella": huella, "motivo": motivo}))
