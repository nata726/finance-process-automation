"""La ruta /salud del panel: responde siempre y dice si el agente contesta."""

import socket

from starlette.testclient import TestClient


def _puerto_libre():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def test_salud_con_el_agente_caido(monkeypatch):
    import panel
    monkeypatch.setattr(panel, "SERVIDOR", f"http://127.0.0.1:{_puerto_libre()}")
    respuesta = TestClient(panel.app).get("/salud")
    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert cuerpo["ok"] is True
    assert cuerpo["agente"] is False
    assert cuerpo["servidor"] == panel.SERVIDOR


def test_salud_no_necesita_otros_datos():
    import panel
    rutas = {r.path for r in panel.app.routes}
    assert "/salud" in rutas
