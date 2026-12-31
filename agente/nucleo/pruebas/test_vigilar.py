"""El agente vigila el proceso: ve los errores de n8n, encuentra trabajos colgados y conoce los workflows."""

import json
from datetime import datetime

from langchain_core.messages import AIMessage
from langgraph.store.memory import InMemoryStore
from test_nucleo import Guion

import agente
import herramientas

AHORA = datetime(2026, 12, 18, 10, 0, 0)


def _servicio(trabajos=None, millas=None, eventos=None, salud=True):
    def pedir(metodo, ruta, **_):
        if ruta == "/salud":
            return {"ok": True} if salud else {"error": "El servicio no responde."}
        if ruta == "/trabajos":
            return {"trabajos": trabajos or [], "millas": millas or []}
        if ruta == "/eventos":
            return {"eventos": eventos or []}
        raise AssertionError(ruta)
    return pedir


def test_ver_eventos_trae_los_errores_de_n8n(monkeypatch):
    vistos = []

    def pedir(metodo, ruta, **opciones):
        vistos.append((ruta, opciones))
        return {"eventos": [{"workflow": "Flujo principal", "nodo": "Pedir revisión de millas", "mensaje": "timeout"}]}
    monkeypatch.setattr(herramientas.conexion, "pedir", pedir)
    salida = json.loads(herramientas.ver_eventos.invoke({"desde": "2026-12-18"}))
    assert salida["eventos"][0]["nodo"] == "Pedir revisión de millas"
    assert vistos == [("/eventos", {"params": {"desde": "2026-12-18"}})]


def test_todo_en_orden_no_da_alertas(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", _servicio(
        millas=[{"trabajo": "m-1", "estado": "completado", "creado": "2026-12-18T09:00:00"}]))
    salida = herramientas.vigilancia.salud_del_proceso(ahora=AHORA, chrome=lambda: True)
    assert salida["alertas"] == []
    assert salida["servicio"] == "responde" and salida["chrome"] == "abierto"


def test_encuentra_trabajos_colgados_y_errores(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", _servicio(
        trabajos=[{"trabajo": "t-viejo", "estado": "esperando_aprobacion", "creado": "2026-12-15T08:00:00"},
                  {"trabajo": "t-nuevo", "estado": "esperando_aprobacion", "creado": "2026-12-18T09:30:00"}],
        millas=[{"trabajo": "m-2", "estado": "en_proceso", "creado": "2026-12-18T09:00:00"}],
        eventos=[{"workflow": "Flujo principal", "nodo": "Enviar al agente", "mensaje": "502", "hora": "2026-12-18T09:50:00Z"}]))
    salida = herramientas.vigilancia.salud_del_proceso(ahora=AHORA, chrome=lambda: False)
    texto = json.dumps(salida["alertas"], ensure_ascii=False)
    assert "t-viejo" in texto and "t-nuevo" not in texto
    assert "m-2" in texto
    assert "Enviar al agente" in texto
    assert salida["chrome"] == "cerrado"


def test_si_el_servicio_no_responde_lo_dice_primero(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", _servicio(salud=False))
    salida = herramientas.vigilancia.salud_del_proceso(ahora=AHORA, chrome=lambda: True)
    assert salida["servicio"] == "no responde"
    assert "servicio" in salida["alertas"][0]


def test_el_agente_tiene_las_herramientas_para_vigilar_y_conoce_el_proceso():
    nombres = []

    class Mira(Guion):
        def bind_tools(self, tools, **_):
            nombres.extend(getattr(t, "name", None) or (t.get("name") if isinstance(t, dict) else "") for t in tools)
            return self
    agente.construir(model=Mira(messages=iter([AIMessage(content="ok")])), store=InMemoryStore()).invoke(
        {"messages": [{"role": "user", "content": "hola"}]})
    assert {"ver_eventos", "revisar_salud"} <= set(nombres)
    assert "Flujo principal" in agente.INSTRUCCIONES and "esperando_aprobacion" in agente.INSTRUCCIONES
