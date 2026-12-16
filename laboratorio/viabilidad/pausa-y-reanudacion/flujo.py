"""Flujo mínimo: preparar un lote ficticio, pedir la aprobación y escribirlo."""

import hashlib
import json
from pathlib import Path
from typing import TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


def huella_del_lote(filas):
    """Huella del contenido del lote: cambia si cambia cualquier dato de cualquier fila."""
    canonico = json.dumps(filas, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonico.encode("utf-8")).hexdigest()


class Estado(TypedDict, total=False):
    ruta_lote: str
    lote_id: str
    filas: list[dict]
    huella: str
    decision: dict
    aprobacion_vigente: bool
    resultado: str


class SinPausaPendiente(RuntimeError):
    """Llegó una respuesta y no hay ninguna pausa que la espere."""


def leer_lote(ruta):
    return json.loads(Path(ruta).read_text(encoding="utf-8"))


def construir_flujo(guardado, destino):
    def preparar(estado):
        lote = leer_lote(estado["ruta_lote"])
        return {"lote_id": lote["lote_id"], "filas": lote["filas"],
                "huella": huella_del_lote(lote["filas"])}

    def pedir_aprobacion(estado):
        # Antes de la pausa no hay efectos: al reanudar, este paso se ejecuta otra vez.
        respuesta = interrupt({"lote_id": estado["lote_id"], "huella": estado["huella"],
                               "filas": len(estado["filas"])})
        return {"decision": respuesta}

    def segun_decision(estado):
        return "escribir" if estado["decision"].get("accion") == "aprobar" else "cerrar_rechazado"

    def escribir(estado):
        # La aprobación vale solo si coincide con lo que se mostró y con lo que hay ahora:
        # el lote se vuelve a leer de su origen. Comprobar y escribir van en el mismo
        # paso para que, si el paso se repite tras un fallo, la comprobación se repita.
        huella_actual = huella_del_lote(leer_lote(estado["ruta_lote"])["filas"])
        if not estado["decision"].get("huella") == estado["huella"] == huella_actual:
            return {"aprobacion_vigente": False}
        return {"aprobacion_vigente": True,
                "resultado": destino.escribir_lote(estado["lote_id"], estado["huella"],
                                                   estado["filas"])}

    def segun_vigencia(estado):
        return END if estado["aprobacion_vigente"] else "preparar"

    def cerrar_rechazado(estado):
        return {"resultado": "rechazado"}

    grafo = StateGraph(Estado)
    grafo.add_node("preparar", preparar)
    grafo.add_node("pedir_aprobacion", pedir_aprobacion)
    grafo.add_node("escribir", escribir)
    grafo.add_node("cerrar_rechazado", cerrar_rechazado)
    grafo.add_edge(START, "preparar")
    grafo.add_edge("preparar", "pedir_aprobacion")
    grafo.add_conditional_edges("pedir_aprobacion", segun_decision, ["escribir", "cerrar_rechazado"])
    grafo.add_conditional_edges("escribir", segun_vigencia, [END, "preparar"])
    grafo.add_edge("cerrar_rechazado", END)
    return grafo.compile(checkpointer=guardado)


def responder(flujo, config, respuesta):
    """Entrega la respuesta de la persona, solo si hay una pausa que la espera.

    Sin esta comprobación, una respuesta que llega con un paso a medio terminar
    se descarta y el flujo sigue con la decisión que ya tenía guardada.
    """
    if not flujo.get_state(config).interrupts:
        raise SinPausaPendiente("no hay una pausa pendiente")
    return flujo.invoke(Command(resume=respuesta), config, durability="sync")
