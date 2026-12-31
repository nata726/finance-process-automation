"""Ajustes comunes de las pruebas.

Con `SIN_NAVEGADOR=1` (la integración continua) se saltan las pruebas que abren un navegador real o un portal de
práctica en un puerto local. Las demás corren igual. En el equipo, sin esa variable, corren todas.
"""

import inspect
import os
import tempfile

import pytest

# Archivos donde todas las pruebas usan un navegador.
CON_NAVEGADOR = {"test_puntos.py", "test_puntos_agente.py", "test_puntos_captura.py", "test_cuentas_agente.py"}
# Accesorios que abren un navegador o un portal de práctica.
ACCESORIOS_CON_NAVEGADOR = {"practica", "entrar"}


def pytest_configure(config):
    # Las carpetas de trabajo de la persona no se tocan: sin esto, una prueba que no diga la suya escribiría en el registro real.
    for nombre in ("FACTURAS_BASE", "QUICKBOOKS_BASE"):
        os.environ[nombre] = tempfile.mkdtemp(prefix=f"pruebas-{nombre.lower()}-")
    config.addinivalue_line("markers", "navegador: abre un navegador real; se salta con SIN_NAVEGADOR=1")


def _codigo(funcion):
    try:
        return inspect.getsource(funcion)
    except (OSError, TypeError):
        return ""


def _usa_navegador(item):
    if item.path.name in CON_NAVEGADOR or ACCESORIOS_CON_NAVEGADOR & set(getattr(item, "fixturenames", ())):
        return True
    if item.get_closest_marker("navegador"):
        return True
    if any("chromium.launch" in _codigo(f[-1].func) for f in item._fixtureinfo.name2fixturedefs.values()):
        return True  # lo abre un accesorio, no la prueba
    return "playwright" in _codigo(item.function)


def pytest_collection_modifyitems(config, items):
    if not os.environ.get("SIN_NAVEGADOR"):
        return
    saltar = pytest.mark.skip(reason="Necesita un navegador real (SIN_NAVEGADOR=1)")
    for item in items:
        if _usa_navegador(item):
            item.add_marker(saltar)
