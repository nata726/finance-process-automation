"""La regla del trabajo directo: lo que una persona pide en su conversación corre sin pausa; lo demás espera permiso. Datos inventados."""

import asyncio
import json
from pathlib import Path
from types import SimpleNamespace

import agente
import conversar
import panel
import permisos
import pytest
from langchain_core.messages import AIMessage
from test_traza import Charla, leer, servicio

import herramientas

CON_PERMISO = {"ordenar_a_n8n", "leer_extracto_con_modelo", "confirmar_cruce_facturas", "rechazar_pareja_factura", "preparar_categorias_quickbooks",
               "decidir_reporte"}


def llamada(nombre, **args):
    return AIMessage(content="", tool_calls=[{"name": nombre, "args": args, "id": f"c-{nombre}"}])


def charla(*guion, persona=True):
    c = Charla(*guion)
    if persona:
        c.config["configurable"].update(permisos.DE_UNA_PERSONA["configurable"])
    return c


@pytest.fixture
def pedidos(monkeypatch):
    hechos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: (m == "POST" and hechos.append(o.get("data"))) or servicio(m, r))
    return hechos


def test_solo_estas_cinco_son_directas():
    assert permisos.DIRECTAS == {"obtener_facturas", "actualizar_cuentas", "revisar_millas", "entregar_a_drive", "subir_millas_a_drive"}
    assert set(agente.PERMISOS) == permisos.DIRECTAS | CON_PERMISO
    assert all(agente.PERMISOS[n] is True for n in CON_PERMISO)


@pytest.mark.parametrize("nombre", ["obtener_facturas", "actualizar_cuentas", "entregar_a_drive"])
def test_lo_que_pide_la_persona_corre_sin_pausa(nombre, pedidos, sesiones):
    salida = charla(llamada(nombre), AIMessage(content="Listo.")).dice("hazlo")
    assert not salida.get("__interrupt__") and len(pedidos) == 1
    texto = leer(sesiones)
    assert "Espera a la persona" not in texto and "f-1" in texto  # queda en la traza, sin un permiso que nadie dio


@pytest.mark.parametrize("nombre", sorted(permisos.DIRECTAS - {"revisar_millas"}))
def test_lo_que_no_viene_de_una_persona_se_detiene(nombre, pedidos, sesiones):
    salida = charla(llamada(nombre), AIMessage(content="Listo."), persona=False).dice("El supervisor encontró un problema")
    assert salida.get("__interrupt__") and pedidos == []
    assert "Espera a la persona" in leer(sesiones)


@pytest.mark.parametrize("persona", [True, False])
def test_lifemiles_sigue_la_misma_regla_en_su_ayudante(persona, pedidos, sesiones):
    salida = charla(llamada("task", subagent_type="millas", description="revisa"), llamada("revisar_millas"), AIMessage(content="Revisé."),
                    AIMessage(content="Listo."), persona=persona).dice("revisa LifeMiles")
    assert bool(salida.get("__interrupt__")) is not persona
    assert [p for p in pedidos if p and p.get("ruta") == "millas"] == ([{"ruta": "millas", "programa": "lifemiles"}] if persona else [])


def test_lo_que_decide_o_publica_sigue_pidiendo_permiso_a_la_persona(pedidos, sesiones):
    salida = charla(llamada("ordenar_a_n8n", accion="leer_correo"), AIMessage(content="Listo.")).dice("lee el correo")
    assert salida.get("__interrupt__") and pedidos == []


def test_si_van_juntas_solo_se_pregunta_por_la_que_lo_necesita(pedidos, sesiones):
    juntas = AIMessage(content="", tool_calls=[{"name": "obtener_facturas", "args": {"cuenta": "ana"}, "id": "a"},
                                               {"name": "decidir_reporte", "args": {"trabajo": "g-1", "decision": "aprobar"}, "id": "b"}])
    c = charla(juntas, AIMessage(content="Listo."))
    pausa = c.dice("baja las de ana y aprueba el reporte")["__interrupt__"][0].value
    assert [a["name"] for a in pausa["action_requests"]] == ["decidir_reporte"]
    assert not c.decide("reject").get("__interrupt__")
    assert any(p and p.get("proveedor") == "adobe:ana" for p in pedidos)


def test_varias_cuentas_pedidas_juntas_esperan_su_turno(monkeypatch):
    """El servicio atiende un pedido a la vez: la segunda cuenta espera a la primera en vez de quedarse sin correr."""
    vistos = []

    def pedir(metodo, ruta, **_):
        vistos.append((metodo, ruta))
        if metodo == "POST":
            return {"trabajo": "f-ed", "estado": "espera_turno"} if len(vistos) == 1 else {"trabajo": "f-sm", "estado": "en_proceso"}
        return {"trabajo": ruta.rsplit("/", 1)[1], "estado": "completado", "mensaje": "ok"}
    monkeypatch.setattr(herramientas.conexion, "pedir", pedir)
    salida = json.loads(herramientas.obtener_facturas.invoke({"cuenta": "sm"}))
    assert salida["trabajo"] == "f-sm" and salida["estado"] == "completado"
    assert vistos == [("POST", "/trabajos"), ("GET", "/trabajos/f-ed"), ("POST", "/trabajos"), ("GET", "/trabajos/f-sm")]


def test_la_terminal_dice_que_el_pedido_es_de_una_persona_y_al_responder_no_cambia_la_marca(monkeypatch):
    corridas, estados = [], iter(["interrupted", "idle"])
    pausa = {"action_requests": [{"name": "decidir_reporte"}, {"name": "ordenar_a_n8n"}]}
    hilos = SimpleNamespace(create=lambda **_: {"thread_id": "h"}, get=lambda _: {"status": next(estados)},
                            get_state=lambda _: {"values": {"messages": []}, "tasks": [{"interrupts": [{"value": pausa}]}]})
    monkeypatch.setattr(conversar, "get_sync_client", lambda **_: SimpleNamespace(threads=hilos, runs=SimpleNamespace(create=lambda *a, **k: corridas.append(k))))
    monkeypatch.setattr(conversar.time, "sleep", lambda _: None)
    monkeypatch.setattr(conversar.sys, "argv", ["conversar.py", "hola"])
    respuestas = iter(["s", "salir"])
    monkeypatch.setattr("builtins.input", lambda _="": next(respuestas))
    conversar.main()
    assert [c.get("config") for c in corridas] == [permisos.DE_UNA_PERSONA, None]
    assert corridas[1]["command"] == {"resume": {"decisions": [{"type": "approve"}] * 2}}  # una decisión por cada cosa que se preguntó


def test_el_supervisor_y_n8n_dicen_que_son_un_programa():
    """El servidor recuerda la marca de la conversación: si no mandaran la suya, heredarían la de la persona que escribió ahí."""
    for archivo in ("nucleo/supervisor.py", "servicio/explicar.py"):
        texto = (Path(__file__).resolve().parents[2] / archivo).read_text(encoding="utf-8")
        assert '"config": {"configurable": {"pedido_de": "programa"}}' in texto and "DE_UNA_PERSONA" not in texto


@pytest.mark.parametrize(("aprobar", "tipo"), [(True, "approve"), (False, "reject")])
def test_el_panel_responde_todo_lo_que_se_pregunto_y_no_cambia_la_marca(aprobar, tipo, monkeypatch):
    corridas = []

    async def estado(_):
        return {"tasks": [{"interrupts": [{"value": {"action_requests": [{"name": "decidir_reporte"}, {"name": "ordenar_a_n8n"}]}}]}]}

    async def crear(*_, **k):
        corridas.append(k)

    async def cuerpo():
        return {"hilo": "h", "aprobar": aprobar}
    monkeypatch.setattr(panel, "cliente", SimpleNamespace(threads=SimpleNamespace(get_state=estado), runs=SimpleNamespace(create=crear)))
    asyncio.run(panel.decidir(SimpleNamespace(json=cuerpo)))
    assert "config" not in corridas[0] and [d["type"] for d in corridas[0]["command"]["resume"]["decisions"]] == [tipo] * 2
