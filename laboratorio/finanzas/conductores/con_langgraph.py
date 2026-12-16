"""El mismo ciclo, conducido por LangGraph. Sirve para compararlo con Hermes en igualdad de condiciones.

    python con_langgraph.py CASO [--cada 60]

LangGraph guarda el avance en SQLite y sabe qué paso quedó a medias. El paquete abierto no trae un
programador: el horario y el proceso encendido los pone este archivo. No usa un modelo de lenguaje.
"""

import argparse
import sys
import time
from datetime import date
from pathlib import Path
from typing import TypedDict

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ciclo import leer_politica, un_ciclo  # noqa: E402

HILO = {"configurable": {"thread_id": "finanzas"}}


class Estado(TypedDict, total=False):
    turno: int
    cierre: dict


def construir(caso, guardado):
    def comprobar(estado):
        leer_politica(caso)  # sin una política completa, no sigue
        return {"cierre": {}}

    def correr(estado):
        c = un_ciclo(caso, date.today())
        return {"cierre": {k: c.get(k) for k in ("numero", "estado", "escritos")}}

    grafo = StateGraph(Estado)
    grafo.add_node("comprobar", comprobar)
    grafo.add_node("correr", correr)
    grafo.add_edge(START, "comprobar")
    grafo.add_edge("comprobar", "correr")
    grafo.add_edge("correr", END)
    return grafo.compile(checkpointer=guardado)


def conducir(caso, cada, vueltas=None):
    caso = Path(caso)
    (caso / "salida").mkdir(exist_ok=True)
    with SqliteSaver.from_conn_string(str(caso / "salida/langgraph.sqlite")) as guardado:
        flujo = construir(caso, guardado)
        if flujo.get_state(HILO).next:  # un corte dejó un paso a medias: se retoma ya, sin esperar el horario
            flujo.invoke(None, HILO, durability="sync")
        while vueltas is None or vueltas > 0:
            time.sleep(cada - time.time() % cada)
            turno = flujo.get_state(HILO).values.get("turno", 0) + 1
            flujo.invoke({"turno": turno}, HILO, durability="sync")
            vueltas = None if vueltas is None else vueltas - 1


if __name__ == "__main__":
    lector = argparse.ArgumentParser()
    lector.add_argument("caso")
    lector.add_argument("--cada", type=int, default=60, help="segundos entre ciclos, para el ensayo")
    opciones = lector.parse_args()
    conducir(opciones.caso, opciones.cada)
