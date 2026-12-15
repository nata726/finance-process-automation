"""Configuración común: la prueba no envía trazas a ningún servicio."""

import os

for variable in ("LANGSMITH_TRACING", "LANGCHAIN_TRACING_V2"):
    os.environ[variable] = "false"
