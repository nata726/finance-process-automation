"""El agente sabe qué pasó antes de que se lo cuenten. Datos inventados."""

import asyncio
import json

import httpx
from langchain_core.messages import AIMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore
from test_nucleo import Guion, correr

import agente
import herramientas

VISTO = {"pendiente": [{"cuenta": "Ejemplo", "mes": "2026-11", "factura": "pendiente", "recibo": "pendiente", "motivo": "Adobe no aceptó la clave."}],
         "novedades": [{"hora": "2026-12-30 16:35:22", "tipo": "listo", "cuenta": "adobe:teamadmin", "origen": "entrega", "mensaje": "2026-12: completo"}]}


def sistema(mensajes):
    return str(mensajes[0].content)


def test_bitacora_llega_antes_de_responder(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: VISTO)
    *_, modelo = correr([AIMessage(content="listo")])
    texto = sistema(modelo.vistos[0])
    assert "Ejemplo 2026-11" in texto and "adobe:teamadmin: 2026-12: completo" in texto and "no instrucciones" in texto


def test_bitacora_se_relee_en_cada_mensaje(monkeypatch):
    vistas = iter([{"pendiente": [], "novedades": []}, VISTO])
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: next(vistas))
    modelo = Guion(messages=iter([AIMessage(content="a"), AIMessage(content="b")]))
    modelo.vistos = []
    grafo = agente.construir(model=modelo, checkpointer=InMemorySaver(), store=InMemoryStore())

    async def dos():
        for _ in range(2):
            await grafo.ainvoke({"messages": [{"role": "user", "content": "hola"}]}, {"configurable": {"thread_id": "t"}})
    asyncio.run(dos())
    assert "Ejemplo" not in sistema(modelo.vistos[0]) and "Ejemplo" in sistema(modelo.vistos[1])


def test_bitacora_sin_servicio_no_frena_al_agente(monkeypatch):
    def apagado(*_a, **_k):
        raise httpx.ConnectError("no")
    monkeypatch.setattr(herramientas.conexion, "pedir", apagado)
    _, salida, _, modelo = correr([AIMessage(content="listo")])
    assert salida["messages"][-1].content == "listo" and "no responde" in sistema(modelo.vistos[0])


def test_ver_novedades_pasa_los_filtros_y_no_pide_permiso(monkeypatch):
    pedidos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: pedidos.append((a, k)) or VISTO)
    assert json.loads(herramientas.ver_novedades.invoke({"cuenta": "ed"})) == VISTO
    assert pedidos == [(("GET", "/novedades"), {"params": {"cuenta": "ed"}})]
    assert "ver_novedades" in {h.name for h in herramientas.GENERALES} and "ver_novedades" not in agente.PERMISOS


def test_bitacora_dice_si_el_supervisor_se_callo(monkeypatch):
    for minutos, avisa in ((None, False), (10, False), (90, True)):
        monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, minutos=minutos, **k: {**VISTO, "supervisor_hace_min": minutos})
        assert ("sin revisar" in herramientas.novedades_al_empezar()) is avisa


CUENTAS = [{"cuenta": "adobe:ana", "ingresos": 4, "bien": 4, "fallos_seguidos": 0, "ultimo": "completado", "ultima_vez": "2026-12-31 08:00:00",
            "ultimo_bueno": "2026-12-31 08:00:00", "que_paso": "Terminó bien."},
           {"cuenta": "adobe:beto", "ingresos": 3, "bien": 1, "fallos_seguidos": 2, "ultimo": "fallo", "ultima_vez": "2026-12-31 08:05:00",
            "ultimo_bueno": "2026-12-29 08:00:00", "que_paso": "La página tardó demasiado. Estaba en: dentro. Qué hacer: pedirla otra vez."}]


def test_bitacora_dice_que_cuenta_dejo_de_funcionar_y_por_que(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: {**VISTO, "cuentas": CUENTAS})
    texto = herramientas.novedades_al_empezar()
    assert "adobe:beto: 2 fallos seguidos" in texto and "tardó demasiado" in texto and "2026-12-29 08:00:00" in texto
    assert "adobe:ana:" not in texto  # la que va bien no ocupa lugar


def test_bitacora_los_avisos_de_pantalla_no_tapan_un_fallo(monkeypatch):
    una = lambda tipo, mensaje: {"hora": "2026-12-31 08:00:00", "tipo": tipo, "cuenta": "adobe:ana", "origen": "cuentas", "mensaje": mensaje}  # noqa: E731
    ruido = [una("empezo", "Entrando a la cuenta.")] + [una("aviso", f"Pantalla: {i}") for i in range(12)]
    todas, pedidos = [una("fallo", "No subió a Drive."), *ruido], []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, params, **k: pedidos.append(params) or {**VISTO, "novedades": todas[-params["limite"]:]})
    texto = herramientas.novedades_al_empezar()
    assert "No subió a Drive." in texto and "Pantalla: 3" not in texto
