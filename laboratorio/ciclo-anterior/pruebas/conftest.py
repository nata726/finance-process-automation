"""Con `SIN_NAVEGADOR=1` se saltan las pruebas que abren un navegador. La regla es la misma de agente/pruebas/conftest.py."""

import importlib.util
from pathlib import Path

_origen = importlib.util.spec_from_file_location("_ajustes_del_agente", Path(__file__).resolve().parents[3] / "agente/pruebas/conftest.py")
_ajustes = importlib.util.module_from_spec(_origen)
_origen.loader.exec_module(_ajustes)
pytest_configure = _ajustes.pytest_configure
pytest_collection_modifyitems = _ajustes.pytest_collection_modifyitems
