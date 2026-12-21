"""Ajustes comunes de las pruebas.

Con `SIN_NAVEGADOR=1` (la integración continua) se saltan las pruebas que abren un navegador real o un portal de
práctica en un puerto local. Las demás corren igual. En el equipo, sin esa variable, corren todas.
"""

import inspect
import os

import pytest

# Archivos donde todas las pruebas usan un navegador.
CON_NAVEGADOR = {"test_puntos.py", "test_puntos_agente.py", "test_puntos_captura.py", "test_cuentas_agente.py"}


def _usa_navegador(item):
    if item.path.name in CON_NAVEGADOR or "practica" in getattr(item, "fixturenames", ()):
        return True
    try:
        return "playwright" in inspect.getsource(item.function)
    except (OSError, TypeError):
        return False


def pytest_collection_modifyitems(config, items):
    if not os.environ.get("SIN_NAVEGADOR"):
        return
    saltar = pytest.mark.skip(reason="Necesita un navegador real (SIN_NAVEGADOR=1)")
    for item in items:
        if _usa_navegador(item):
            item.add_marker(saltar)
