"""Ejecuta un paso del flujo en un proceso propio, para poder cortarlo.

Uso: python proceso.py --carpeta <carpeta> <paso>
  iniciar [--esperar]                       prepara el lote y llega a la pausa
  estado                                    muestra lo que quedó guardado
  responder --accion <a> [--huella <h>]     responde la pausa; sin pausa pendiente, termina con error
  reintentar                                retoma el trabajo que quedó sin terminar

La carpeta guarda el lote (lote.json), el estado del flujo (estado.sqlite) y el
libro ficticio de destino (libro-ficticio.sqlite). Todo es ficticio.
"""

import argparse
import json
import os
import signal
import sqlite3
import sys
import time
from pathlib import Path

for variable in ("LANGSMITH_TRACING", "LANGCHAIN_TRACING_V2"):
    os.environ[variable] = "false"

from langgraph.checkpoint.sqlite import SqliteSaver  # noqa: E402

from destino import Destino  # noqa: E402
from flujo import SinPausaPendiente, construir_flujo, responder  # noqa: E402

HILO = {"configurable": {"thread_id": "lote-ficticio"}}
ESPERA_MAXIMA = 60  # segundos; el proceso en espera nunca queda huérfano


class DestinoQueSeCorta(Destino):
    """Simula un corte del proceso justo antes o justo después de confirmar la escritura."""

    def __init__(self, ruta, momento):
        super().__init__(ruta)
        self._momento = momento

    def _antes_de_confirmar(self):
        if self._momento == "antes_de_confirmar":
            os.kill(os.getpid(), signal.SIGKILL)

    def escribir_lote(self, lote_id, huella, filas):
        resultado = super().escribir_lote(lote_id, huella, filas)
        if self._momento == "despues_de_confirmar":
            os.kill(os.getpid(), signal.SIGKILL)
        return resultado


def pausa_pendiente(flujo):
    pausas = flujo.get_state(HILO).interrupts
    return pausas[0].value if pausas else None


def main():
    analizador = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analizador.add_argument("--carpeta", required=True, type=Path)
    pasos = analizador.add_subparsers(dest="paso", required=True)
    pasos.add_parser("iniciar").add_argument("--esperar", action="store_true")
    pasos.add_parser("estado")
    respuesta = pasos.add_parser("responder")
    respuesta.add_argument("--accion", required=True)
    respuesta.add_argument("--huella")
    pasos.add_parser("reintentar")
    args = analizador.parse_args()

    ruta_destino = args.carpeta / "libro-ficticio.sqlite"
    momento = os.environ.get("LAB_CORTAR")
    destino = DestinoQueSeCorta(ruta_destino, momento) if momento else Destino(ruta_destino)
    conexion = sqlite3.connect(args.carpeta / "estado.sqlite", check_same_thread=False)
    flujo = construir_flujo(SqliteSaver(conexion), destino)

    if args.paso == "iniciar":
        flujo.invoke({"ruta_lote": str(args.carpeta / "lote.json")}, HILO, durability="sync")
        print(json.dumps(pausa_pendiente(flujo)), flush=True)
        if args.esperar:
            time.sleep(ESPERA_MAXIMA)
    elif args.paso == "estado":
        estado = flujo.get_state(HILO)
        print(json.dumps({"pausa": pausa_pendiente(flujo), "siguiente": list(estado.next),
                          "resultado": estado.values.get("resultado")}))
    elif args.paso == "responder":
        respuesta = {"accion": args.accion}
        if args.huella:
            respuesta["huella"] = args.huella
        try:
            final = responder(flujo, HILO, respuesta)
        except SinPausaPendiente as error:
            print(json.dumps({"error": str(error), "siguiente": list(flujo.get_state(HILO).next)}),
                  file=sys.stderr)
            conexion.close()
            sys.exit(2)
        print(json.dumps({"resultado": final.get("resultado")}))
    elif args.paso == "reintentar":
        final = flujo.invoke(None, HILO, durability="sync")
        print(json.dumps({"resultado": final.get("resultado")}))
    conexion.close()


if __name__ == "__main__":
    main()
