"""La traza de cada sesión: un archivo con lo que se pidió, cada paso que dio el agente, los permisos y cómo terminó.

- Una sesión es una conversación. Cada una deja dos archivos con el mismo nombre, en `SESIONES_AGENTE/<día>/`:
  el `.md`, para leerlo, y el `.jsonl`, un renglón por hecho, del que sale el otro.
- Lo escribe el código, no el modelo: el agente no puede olvidarlo, saltarse un paso ni contarlo distinto.
- De cada herramienta guarda con qué se la llamó, el estado, el mensaje, el trabajo y la demora. No guarda la respuesta cruda.
- Tapa correos, enlaces, importes y códigos. De un error queda la clase, nunca su texto.
- Si no puede escribir, el agente sigue: la traza nunca frena un trabajo.
"""

import asyncio
import importlib.util
import json
import os
import re
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

import httpx
from langchain.agents.middleware import AgentMiddleware
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langgraph.config import get_config
from langgraph.errors import GraphBubbleUp

import raiz  # noqa: F401 - encuentra las carpetas hermanas

# isort: split
from herramientas import conexion
from permisos import espera

AQUI = Path(__file__).resolve().parent
_CERROJO = threading.RLock()

# Qué hace cada herramienta, dicho para una persona. Lo usan la traza y el chat de la terminal.
NOMBRES = {
    "ver_reportes": "mira cómo va cada reporte", "preparar_reporte": "prepara el reporte", "ver_corrida": "mira cómo quedó el reporte",
    "decidir_reporte": "anota tu decisión sobre el reporte", "informe_operativo": "mira cómo va todo hoy", "estado_finanzas": "consulta el estado del servicio",
    "revisar_salud": "revisa que todo funcione", "verificar_correos": "compara los correos con los ya procesados", "ver_actividad_n8n": "mira lo que hizo n8n",
    "ver_eventos": "mira los errores de n8n", "ordenar_a_n8n": "le da una orden a n8n", "ver_comprobantes": "mira los comprobantes que llegaron por correo",
    "listar_trabajos": "lista los trabajos", "ver_trabajo": "mira un trabajo", "leer_extracto_con_modelo": "lee un extracto en PDF",
    "revisar_millas": "revisa las millas en LifeMiles", "movimientos_millas": "lee los movimientos guardados", "exportar_millas": "deja las millas en CSV y Excel",
    "subir_millas_a_drive": "deja LifeMiles en Drive",
    "revisar_aadvantage": "revisa la actividad de AAdvantage que copió la persona", "avisar_sesion_lista": "avisa que la sesión está lista",
    "actualizar_cuentas": "entra a todas las cuentas y las actualiza", "ver_cuentas": "mira cómo está cada cuenta", "ver_novedades": "lee la bitácora", "ver_actividad": "mira a qué cuentas entró y qué falta",
    "entregar_a_drive": "completa la entrega en Drive", "obtener_facturas": "entra a la cuenta y baja las facturas que faltan",
    "ver_facturas": "mira las facturas ya bajadas", "ver_cruce_facturas": "cruza los cargos con las facturas", "confirmar_cruce_facturas": "confirma las parejas que viste",
    "rechazar_pareja_factura": "descarta una pareja", "ver_pedidos_amazon": "mira los pedidos de Amazon", "ver_reporte_gastos": "cuenta los gastos del módulo",
    "ver_recibos_pendientes": "cuenta los recibos pendientes", "ver_categorias_quickbooks": "mira el lote de categorías",
    "preparar_categorias_quickbooks": "prepara el lote de categorías", "ver_quickbooks": "lee QuickBooks",
    "task": "delega en un subagente", "write_todos": "escribe su plan", "write_file": "escribe en su memoria", "edit_file": "edita su memoria",
    "read_file": "lee una guía o su memoria", "ls": "mira sus archivos", "glob": "busca en sus archivos", "grep": "busca en sus archivos"}
# Lo que se guarda de los datos con que se llama a una herramienta. Lo demás, como el texto de una nota, no.
DATOS = ("proveedor", "cuenta", "reporte", "trabajo", "programa", "desde", "hasta", "accion", "estado", "tipo", "exportar", "subagent_type", "file_path")
# Las que hacen que el servicio entre a una cuenta: después de ellas se trae a la sesión lo que pasó adentro.
ENTRAN = ("obtener_facturas", "actualizar_cuentas", "entregar_a_drive", "revisar_millas", "avisar_sesion_lista", "ver_trabajo")
SIN_TERMINAR = ("en_proceso", "espera_turno", "esperando_codigo", "esperando_inicio_sesion", "esperando_persona", "esperando_aprobacion", "por_revisar")


def _tapar():
    """Las mismas reglas de la bitácora de las cuentas (`integraciones/cuentas/novedades.py`), para no tener dos listas."""
    origen = importlib.util.spec_from_file_location("_novedades_de_cuentas", AQUI.parent / "integraciones/cuentas/novedades.py")
    modulo = importlib.util.module_from_spec(origen)
    origen.loader.exec_module(modulo)
    return modulo._TAPAR


_TAPAR = _tapar()


def limpiar(texto, largo=400):
    texto = " ".join(str(texto if texto is not None else "").split())
    for patron, en_su_lugar in _TAPAR:
        texto = re.sub(patron, en_su_lugar, texto)
    return texto if len(texto) <= largo else texto[:largo].rstrip() + "…"


def _texto(contenido):
    if isinstance(contenido, str):
        return contenido
    return "\n".join(p.get("text", "") for p in contenido or [] if isinstance(p, dict) and p.get("type") == "text")


def _ahora():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# --- Guardar -----------------------------------------------------------------------------------------------------

def _hilo():
    try:
        return str((get_config().get("configurable") or {}).get("thread_id") or "") or None
    except RuntimeError:
        return None


def archivo(hilo):
    """El `.jsonl` de esa sesión. Si sigue otro día, continúa en el mismo archivo."""
    carpeta = Path(os.environ.get("SESIONES_AGENTE") or AQUI.parent / "salidas/sesiones")
    corto = re.sub(r"[^A-Za-z0-9-]", "", hilo)[:36] or "sin-hilo"
    ya = sorted(carpeta.glob(f"*/*_{corto}.jsonl"))
    ahora = datetime.now()
    return ya[0] if ya else carpeta / ahora.strftime("%Y-%m-%d") / f"{ahora:%H%M%S}_{corto}.jsonl"


def leer(ruta):
    hechos = []
    for linea in ruta.read_text(encoding="utf-8").splitlines() if ruta.exists() else ():
        try:
            hechos.append(json.loads(linea))
        except ValueError:  # un renglón que se cortó al apagarse el equipo: lo demás vale
            continue
    return hechos


def anotar(hilo, **hecho):
    """Agrega un hecho y rehace la hoja, para que esté al día aunque la sesión se corte."""
    if not hilo:
        return
    try:
        with _CERROJO:
            ruta = archivo(hilo)
            ruta.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
            with open(ruta, "a", encoding="utf-8") as salida:
                salida.write(json.dumps({"hora": _ahora(), **hecho}, ensure_ascii=False) + "\n")
            hoja = ruta.with_suffix(".md")
            nueva = hoja.with_suffix(".tmp")
            nueva.write_text(redactar(leer(ruta), hilo), encoding="utf-8")
            nueva.replace(hoja)
    except OSError as error:
        print(f"La sesión no se pudo anotar: {type(error).__name__}.", file=sys.stderr)


def _archivos(valor):
    if isinstance(valor, dict):
        valor = list(valor.values())
    if isinstance(valor, list):
        return [a for v in valor for a in _archivos(v)]
    return [valor] if isinstance(valor, str) and re.fullmatch(r"/[^\n]+\.(xlsx|csv|pdf)", valor) else []


def _resultado(mensaje):
    if not isinstance(mensaje, ToolMessage):
        return {"estado": "hecho"}
    try:
        dicho = json.loads(_texto(mensaje.content))
    except ValueError:
        dicho = {}
    if not isinstance(dicho, dict):
        dicho = {}
    fallo = mensaje.status == "error" or bool(dicho.get("error"))
    salida = {"estado": "fallo" if fallo else limpiar(dicho.get("estado") or "hecho", 60), "trabajo": dicho.get("trabajo"), "fallo": fallo or None,
              "mensaje": limpiar(dicho.get("error") or dicho.get("mensaje") or ""), "archivos": sorted(set(_archivos(dicho))),
              "practica": bool(dicho.get("practica") or dicho.get("origen") == "practica") or None}
    return {k: v for k, v in salida.items() if v}


def _datos(args):
    datos = {k: limpiar(args[k], 120) for k in DATOS if args.get(k) not in (None, "", False)}
    if args.get("todos"):
        datos["plan"] = [{"paso": limpiar(t.get("content"), 160), "estado": t.get("status")} for t in args["todos"] if isinstance(t, dict)]
    return datos


def _de_las_cuentas(hechos):
    """Lo que el servicio anotó desde que empezó la sesión: cada pantalla, el código, lo que bajó y lo que falló."""
    if not any(h.get("herramienta") in ENTRAN for h in hechos if h["tipo"] == "herramienta"):
        return None
    desde = hechos[0]["hora"]
    try:
        visto = conexion.pedir("GET", "/novedades", params={"desde": desde[:10], "limite": 200}, plazo=5)
        return [{k: n.get(k) for k in ("hora", "tipo", "cuenta", "origen", "mensaje")} for n in visto["novedades"] if n["hora"] >= desde]
    except (httpx.HTTPError, RuntimeError, OSError, ValueError, KeyError, TypeError):
        return "El servicio no respondió: lo que pasó en las cuentas está en su registro."


class Traza(AgentMiddleware):
    """Va en el agente y en cada subagente. Solo mira: no cambia pedidos, respuestas ni permisos."""

    def __init__(self, permisos=(), quien="agente"):
        super().__init__()
        self._permisos, self._quien = frozenset(permisos), quien

    # Lo que se anota. `hilo` llega de afuera porque dentro de otro hilo de ejecución ya no se puede leer.
    def _empieza(self, hilo, mensajes):
        ultimo = next((m for m in reversed(mensajes) if isinstance(m, HumanMessage)), None)
        if ultimo is not None:
            anotar(hilo, tipo="pedido", texto=limpiar(_texto(ultimo.content), 1000))

    def _termina(self, hilo, mensajes):
        try:
            cuentas = _de_las_cuentas(leer(archivo(hilo))) if hilo else None
        except OSError:
            cuentas = None
        if cuentas is not None:
            anotar(hilo, tipo="cuentas", filas=cuentas)
        if mensajes and isinstance(mensajes[-1], AIMessage):
            anotar(hilo, tipo="respuesta", texto=limpiar(_texto(mensajes[-1].content), 3000))

    def _rechazos(self, hilo, mensajes):
        """Lo que la persona no aprobó no corre: solo se ve en la conversación, justo antes de volver al modelo."""
        nuevos = []
        for m in reversed(mensajes):
            if not isinstance(m, ToolMessage):
                break
            if m.name in self._permisos:
                nuevos.append(m)
        if not nuevos or not hilo:
            return
        try:
            hechos = leer(archivo(hilo))
        except OSError:
            return
        ya = {h.get("id") for h in hechos if h["tipo"] in ("herramienta", "no_aprobado")}
        for m in reversed(nuevos):
            if m.tool_call_id not in ya:
                anotar(hilo, tipo="no_aprobado", quien=self._quien, herramienta=m.name, id=m.tool_call_id)

    def _permisos_pedidos(self, hilo, respuesta):
        mensajes = [respuesta] if isinstance(respuesta, AIMessage) else getattr(respuesta, "result", None) or []
        for m in mensajes:
            for llamada in getattr(m, "tool_calls", None) or []:
                if llamada["name"] in self._permisos and espera(llamada["name"]):
                    anotar(hilo, tipo="pide_permiso", quien=self._quien, herramienta=llamada["name"], id=llamada["id"], datos=_datos(llamada.get("args") or {}))

    def _hizo(self, hilo, llamada, antes, resultado=None, error=None):
        visto = {"estado": "fallo", "fallo": True, "mensaje": f"Se cayó: {type(error).__name__}."} if error else _resultado(resultado)
        anotar(hilo, tipo="herramienta", quien=self._quien, herramienta=llamada["name"], id=llamada["id"], datos=_datos(llamada.get("args") or {}),
               segundos=round(time.monotonic() - antes), **visto)

    def before_agent(self, state, runtime):
        if self._quien == "agente":
            self._empieza(_hilo(), state["messages"])

    async def abefore_agent(self, state, runtime):
        if self._quien == "agente":
            await asyncio.to_thread(self._empieza, _hilo(), state["messages"])

    def after_agent(self, state, runtime):
        if self._quien == "agente":
            self._termina(_hilo(), state["messages"])

    async def aafter_agent(self, state, runtime):
        if self._quien == "agente":
            await asyncio.to_thread(self._termina, _hilo(), state["messages"])

    def wrap_model_call(self, request, handler):
        hilo = _hilo()
        self._rechazos(hilo, request.messages)
        try:
            respuesta = handler(request)
        except GraphBubbleUp:
            raise
        except Exception as error:
            anotar(hilo, tipo="corte", quien=self._quien, mensaje=f"El modelo no respondió: {type(error).__name__}.")
            raise
        self._permisos_pedidos(hilo, respuesta)
        return respuesta

    async def awrap_model_call(self, request, handler):
        hilo = _hilo()
        await asyncio.to_thread(self._rechazos, hilo, request.messages)
        try:
            respuesta = await handler(request)
        except GraphBubbleUp:
            raise
        except Exception as error:
            await asyncio.to_thread(anotar, hilo, tipo="corte", quien=self._quien, mensaje=f"El modelo no respondió: {type(error).__name__}.")
            raise
        await asyncio.to_thread(self._permisos_pedidos, hilo, respuesta)
        return respuesta

    def wrap_tool_call(self, request, handler):
        hilo, antes = _hilo(), time.monotonic()
        try:
            resultado = handler(request)
        except GraphBubbleUp:  # un subagente se detuvo a pedir permiso: todavía no termina
            raise
        except Exception as error:
            self._hizo(hilo, request.tool_call, antes, error=error)
            raise
        self._hizo(hilo, request.tool_call, antes, resultado)
        return resultado

    async def awrap_tool_call(self, request, handler):
        hilo, antes = _hilo(), time.monotonic()
        try:
            resultado = await handler(request)
        except GraphBubbleUp:
            raise
        except Exception as error:
            await asyncio.to_thread(self._hizo, hilo, request.tool_call, antes, error=error)
            raise
        await asyncio.to_thread(self._hizo, hilo, request.tool_call, antes, resultado)
        return resultado


# --- Redactar ----------------------------------------------------------------------------------------------------

def _celda(texto):
    return str(texto or "").replace("|", "/").replace("\n", " ").strip() or "—"


def _tabla(titulos, filas):
    return [f"| {' | '.join(titulos)} |", f"|{'---|' * len(titulos)}", *(f"| {' | '.join(_celda(c) for c in f)} |" for f in filas)]


def _que_hizo(hecho):
    return f"{NOMBRES.get(hecho['herramienta'], 'usa una herramienta')} · `{hecho['herramienta']}`"


def _con_que(datos):
    return ", ".join(f"{k}: {v}" for k, v in (datos or {}).items() if k != "plan")


def _demora(segundos):
    if segundos is None:
        return ""
    return f"{segundos // 60} min {segundos % 60} s" if segundos >= 60 else f"{segundos} s"


def _resultado_en_palabras(h):
    partes = [str(h.get("estado") or "").replace("_", " "), f"trabajo {h['trabajo']}" if h.get("trabajo") else "", h.get("mensaje") or ""]
    return " · ".join(p for p in partes if p)


def redactar(hechos, hilo=""):
    """La hoja que lee una persona, hecha solo con lo anotado."""
    de = lambda *tipos: [h for h in hechos if h["tipo"] in tipos]  # noqa: E731
    hechas, negadas, pedidos = {h["id"]: h for h in de("herramienta")}, {h["id"] for h in de("no_aprobado")}, de("pide_permiso")
    esperan = [p for p in pedidos if p["id"] not in hechas and p["id"] not in negadas]
    ultimo = hechos[-1]
    if ultimo["tipo"] == "respuesta":
        estado = "Terminó."
    elif esperan:
        estado = "Espera a la persona: falta aprobar o rechazar."
    elif ultimo["tipo"] == "corte" or ultimo.get("fallo"):
        estado = "Se cortó antes de responder."
    else:
        estado = "En curso, o se cortó antes de responder."

    pasos, n = [], 0
    for h in hechos:
        n += h["tipo"] in ("herramienta", "no_aprobado", "corte")
        if h["tipo"] == "herramienta":
            pasos.append((n, h["hora"][11:], h["quien"], _que_hizo(h), _con_que(h.get("datos")), _resultado_en_palabras(h), _demora(h.get("segundos"))))
        elif h["tipo"] == "no_aprobado":
            pasos.append((n, h["hora"][11:], h["quien"], _que_hizo(h), "", "No se hizo: la persona no lo aprobó", ""))
        elif h["tipo"] == "corte":
            pasos.append((n, h["hora"][11:], h["quien"], "piensa la respuesta", "", h["mensaje"], ""))
    permisos = [(p["hora"][11:], _que_hizo(p), _con_que(p.get("datos")),
                 "No aprobado" if p["id"] in negadas else "Aprobado" if p["id"] in hechas else "Espera a la persona") for p in pedidos]

    final = {}  # de cada trabajo cuenta el último estado que se vio
    for h in hechas.values():
        final[h.get("trabajo") or h["id"]] = h
    falta = [*(f"Aprobar o rechazar: {_que_hizo(p)}." for p in esperan),
             *(f"{_que_hizo(h)}: {_resultado_en_palabras(h)}" for h in final.values() if h.get("fallo") or h.get("estado") in SIN_TERMINAR
               or h.get("estado") in ("detenido", "bloqueado", "incompleto", "interrumpido"))]
    planes = [h["datos"]["plan"] for h in de("herramienta") if (h.get("datos") or {}).get("plan")]
    archivos = list(dict.fromkeys(a for h in de("herramienta") for a in h.get("archivos") or []))
    cuentas = de("cuentas")[-1]["filas"] if de("cuentas") else None

    hoja = [f"# Sesión del agente · {hechos[0]['hora'][:16]}", "", f"- **Estado:** {estado}", f"- **Empezó:** {hechos[0]['hora']}",
            *(["- **Datos:** inventados, de práctica"] if any(h.get("practica") for h in hechos) else []), f"- **Último movimiento:** {ultimo['hora']}", f"- **Pasos:** {n}", f"- **Conversación:** {hilo}", "", "## 1. Qué se pidió", ""]
    hoja += [f"- {h['hora'][11:]} · {h['texto']}" for h in de("pedido")] or ["Nada."]
    if planes:
        hoja += ["", "## 2. El plan", "", *(f"- [{'x' if t['estado'] == 'completed' else ' '}] {t['paso']}" for t in planes[-1])]
    else:
        hoja += ["", "## 2. El plan", "", "No hizo falta: el pedido era de un paso."]
    hoja += ["", "## 3. Qué hizo, paso a paso", ""]
    hoja += _tabla(("#", "Hora", "Quién", "Qué hizo", "Con qué", "Resultado", "Demora"), pasos) if pasos else ["Respondió sin usar herramientas."]
    hoja += ["", "## 4. Qué pasó dentro de las cuentas", ""]
    if isinstance(cuentas, str):
        hoja += [cuentas]
    elif cuentas:
        hoja += ["Lo que anotó el servicio mientras duró la sesión. Si algo más corría a la vez, también sale aquí.", "",
                 *_tabla(("Hora", "Cuenta", "Qué pasó"), [(c["hora"][11:], c.get("cuenta") or c.get("origen"), limpiar(c.get("mensaje"))) for c in cuentas])]
    else:
        hoja += ["No se entró a ninguna cuenta." if cuentas is None else "El servicio no anotó nada nuevo."]
    hoja += ["", "## 5. Qué decidió la persona", ""]
    hoja += _tabla(("Hora", "Qué pidió el agente", "Con qué", "Decisión"), permisos) if permisos else ["No hizo falta ningún permiso."]
    hoja += ["", "## 6. Archivos que dejó", "", *([f"- {a}" for a in archivos] or ["Ninguno."])]
    hoja += ["", "## 7. Qué quedó pendiente", "", *([f"- {f}" for f in falta] or ["Nada."])]
    hoja += ["", "## 8. Qué respondió", "", *([f"- {h['hora'][11:]} · {h['texto']}" for h in de("respuesta")] or ["Todavía nada."]), ""]
    return "\n".join(hoja)
