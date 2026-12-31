"""Qué hace el agente directo y qué espera a una persona.

La regla (31 de diciembre de 2026): lo que una persona pide en su conversación sobre las cuentas corre sin pausa. Decidir, publicar o mandar algo
sigue esperando un sí. Y si el pedido no viene de una persona (el supervisor, n8n u otro programa), nada de esto corre solo.
"""

from langgraph.config import get_config

# Entrar a las cuentas, bajar lo que falta y dejarlo en la carpeta compartida. El servicio no repite, no borra y no insiste con una clave rechazada.
DIRECTAS = frozenset({"obtener_facturas", "actualizar_cuentas", "revisar_millas", "entregar_a_drive", "subir_millas_a_drive"})

# Lo que mandan la terminal y el panel con cada mensaje. Quien no lo manda tiene que esperar: la duda se resuelve preguntando.
# El servidor recuerda la marca en la conversación. Por eso el supervisor y n8n mandan la suya («programa»), y al responder una pausa no se manda
# ninguna: si cambiara, la herramienta detenida correría sin mirar la respuesta.
DE_UNA_PERSONA = {"configurable": {"pedido_de": "persona"}}


def viene_de_una_persona():
    try:
        return (get_config().get("configurable") or {}).get("pedido_de") == "persona"
    except RuntimeError:  # fuera de una conversación
        return False


def espera(nombre):
    """Si esa herramienta se detiene ahora a pedir permiso."""
    return nombre not in DIRECTAS or not viene_de_una_persona()


def regla(nombre):
    """Lo que va en `interrupt_on`."""
    return {"allowed_decisions": ["approve", "reject"], "when": lambda pedido: espera(pedido.tool_call["name"])} if nombre in DIRECTAS else True
