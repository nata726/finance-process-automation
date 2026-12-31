"""De dónde salen los datos de una respuesta: de una fuente real, de la práctica o de ninguna parte.

Regla: sin una fuente real no se responde con datos inventados. Los inventados solo se usan con el modo de práctica
encendido a propósito (`AGENTE_PRACTICA=1`), y entonces cada respuesta lo dice.
"""

import os

REAL, PRACTICA, SIN_FUENTE = "real", "practica", "sin_fuente"
AVISO = "Modo de práctica: son datos inventados o de ensayo. No sirven para informar."


class SinFuente(Exception):
    """No hay una fuente real conectada y la práctica está apagada."""


def practica_del_entorno():
    return os.environ.get("AGENTE_PRACTICA") == "1"


def marca(origen):
    """Lo que se añade a una respuesta para que nadie confunda la práctica con lo real."""
    return {"origen": origen, **({"aviso": AVISO} if origen == PRACTICA else {})}
