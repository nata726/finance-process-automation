"""«Actualiza las cuentas» desde el chat: un solo permiso, y el resultado cuenta por cuenta. Respuestas inventadas."""

import json

import agente
import herramientas


def test_actualizar_pide_un_solo_recorrido_y_espera(monkeypatch):
    pedidos = []
    respuestas = iter([{"trabajo": "u-1", "estado": "en_proceso"}, {"trabajo": "u-1", "estado": "en_proceso"},
                       {"trabajo": "u-1", "estado": "incompleto", "mensaje": "Amazon no terminó.",
                        "pasos": [{"paso": "amazon", "resultado": "detenido", "mensaje": "Sin acceso."}]}])
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: pedidos.append((a, k)) or next(respuestas))
    monkeypatch.setattr(herramientas.conexion.time, "sleep", lambda _s: None)
    salida = json.loads(herramientas.actualizar_cuentas.invoke({}))
    assert pedidos[0] == (("POST", "/trabajos"), {"data": {"ruta": "cuentas"}})
    assert salida["estado"] == "incompleto" and salida["pasos"][0]["mensaje"] == "Sin acceso." and "motivo" in salida["siguiente"]


def test_si_espera_a_la_persona_dice_que_hacer(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: {
        "trabajo": "u-2", "estado": "esperando_persona", "mensaje": "Marca «soy humano».", "espera": "m-9"})
    salida = json.loads(herramientas.actualizar_cuentas.invoke({}))
    assert salida["espera"] == "m-9" and "avisar_sesion_lista" in salida["siguiente"] and "chat" in salida["siguiente"]


def test_permisos():
    nombres = {h.name for h in herramientas.GENERALES}
    assert {"actualizar_cuentas", "ver_cuentas", "avisar_sesion_lista"} <= nombres
    assert agente.PERMISOS["actualizar_cuentas"] is True and "ver_cuentas" not in agente.PERMISOS
