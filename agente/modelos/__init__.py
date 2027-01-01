"""Qué modelo usa el agente y de dónde sale su clave. Para cambiar de modelo se toca el `.env`, no el código.

- El modelo se elige con `AGENTE_MODELO` (`proveedor:modelo`), en un `.env` que no se versiona.
- Su clave sale del Llavero del Mac (`finanzas-modelo`) y se entrega en la variable que diga `AGENTE_CLAVE_ENV`.
- Para leer extractos se puede usar otro, con `MODELO_EXTRACTOS`.
"""

import os
import subprocess


def elegido():
    """El modelo del agente, o vacío si no se ha elegido."""
    return os.environ.get("AGENTE_MODELO", "")


def preparar_clave(buscar=subprocess.run):
    """Pone la clave del modelo en la variable que espera su proveedor, tomándola del Llavero si hace falta."""
    variable = os.environ.get("AGENTE_CLAVE_ENV")
    if not variable or os.environ.get(variable):
        return
    leida = buscar(["security", "find-generic-password", "-s", "finanzas-modelo", "-w"], capture_output=True, text=True)
    if leida.returncode == 0 and leida.stdout.strip():
        os.environ[variable] = leida.stdout.strip()


def para_extractos():
    """El modelo que transcribe un extracto."""
    from langchain.chat_models import init_chat_model

    return init_chat_model(os.environ.get("MODELO_EXTRACTOS") or os.environ["AGENTE_MODELO"])
