"""Ninguna prueba le habla al servicio de verdad para leer la bitácora, ni escribe en las sesiones de verdad."""

import pytest

import agente  # noqa: F401 - antes que las herramientas: hay otro módulo con ese nombre en puntos/
import herramientas


@pytest.fixture(autouse=True)
def sin_servicio(monkeypatch, request):
    if "bitacora" not in request.node.name:
        monkeypatch.setattr(herramientas, "novedades_al_empezar", lambda: "Pendiente:\n- nada")


@pytest.fixture(autouse=True)
def sesiones(monkeypatch, tmp_path):
    monkeypatch.setenv("SESIONES_AGENTE", str(tmp_path / "sesiones"))
    return tmp_path / "sesiones"
