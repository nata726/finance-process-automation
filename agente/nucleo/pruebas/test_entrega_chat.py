"""La entrega a Drive pedida desde el chat: pide permiso, no repite y dice lo que falta."""

import json

import agente
import herramientas


def test_pide_permiso_y_dice_lo_que_falta(monkeypatch):
    respuestas = iter([{"trabajo": "f-1", "estado": "en_proceso"}, {"trabajo": "f-1", "estado": "incompleto", "mensaje": "Falta: Ana."}])
    pedidos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: pedidos.append(k) or next(respuestas))
    monkeypatch.setattr(herramientas.conexion.time, "sleep", lambda _s: None)
    assert json.loads(herramientas.entregar_a_drive.invoke({}))["mensaje"] == "Falta: Ana."
    assert pedidos[0]["data"] == {"ruta": "facturas", "proveedor": "adobe:entrega", "pidio": "chat"}
    assert agente.PERMISOS["entregar_a_drive"] is True
