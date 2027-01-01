"""La habilidad «obtener facturas de una cuenta» desde el chat: pide el trabajo, espera y cuenta el resultado.

El servicio se reemplaza por respuestas inventadas. El modelo nunca recibe importes, claves ni códigos.
"""

import json

import agente
from langchain_core.messages import AIMessage
from langgraph.store.memory import InMemoryStore
from test_nucleo import Guion

import herramientas


def test_obtener_facturas_pide_el_trabajo_espera_y_devuelve_el_resumen(monkeypatch):
    pedidos = []
    respuestas = iter([{"trabajo": "f-1", "estado": "en_proceso"}, {"trabajo": "f-1", "estado": "en_proceso"},
                       {"trabajo": "f-1", "estado": "completado", "mensaje": "2 facturas nuevas; 30 ya estaban.",
                        "resumen": {"nuevas": 2, "ya_estaban": 30, "drive": "subidas", "subidas": 2}}])

    def pedir(metodo, ruta, **opciones):
        pedidos.append((metodo, ruta, opciones))
        return next(respuestas)
    monkeypatch.setattr(herramientas.conexion, "pedir", pedir)
    monkeypatch.setattr(herramientas.conexion.time, "sleep", lambda _s: None)
    salida = json.loads(herramientas.obtener_facturas.invoke({}))
    assert pedidos[0] == ("POST", "/trabajos", {"data": {"ruta": "facturas", "proveedor": "adobe", "pidio": "chat"}})
    assert salida["estado"] == "completado" and salida["resumen"]["nuevas"] == 2
    assert "ver_facturas" in salida["siguiente"]


def test_si_el_sitio_pide_codigo_dice_que_se_espera_y_no_lo_pide_en_el_chat(monkeypatch):
    respuestas = iter([{"trabajo": "f-2", "estado": "en_proceso"},
                       {"trabajo": "f-2", "estado": "esperando_codigo", "mensaje": "El sitio pidió un código."}])
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: next(respuestas))
    salida = json.loads(herramientas.obtener_facturas.invoke({}))
    assert salida["estado"] == "esperando_codigo"
    assert "ver_trabajo" in salida["siguiente"] and "nunca" in salida["siguiente"].lower()


def test_si_ya_hay_una_descarga_en_curso_devuelve_ese_trabajo(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: {"trabajo": "f-0", "estado": "espera_turno",
                                                                 "mensaje": "Ya hay una descarga en curso."})
    salida = json.loads(herramientas.obtener_facturas.invoke({}))
    assert salida["trabajo"] == "f-0" and salida["estado"] == "espera_turno"


def test_ver_facturas_da_las_ultimas_sin_importes(monkeypatch):
    filas = [{"proveedor": "adobe", "cuenta": "ab…@ejemplo.com", "fecha": f"2026-{m:02d}-23", "numero": f"99900000{m:02d}",
              "desde": None, "hasta": None, "moneda": "USD", "archivo": f"adobe-{m}.pdf", "enlace": "https://drive.example/x",
              "total": "10.70"} for m in range(12, 0, -1)] * 2
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: {"total": len(filas), "facturas": filas})
    texto = herramientas.ver_facturas.invoke({"proveedor": "adobe"})
    salida = json.loads(texto)
    assert salida["total"] == 24 and len(salida["facturas"]) == 12 and salida["facturas"][0]["fecha"] == "2026-12-23"
    assert salida["sin_subir"] == 0
    assert "10.70" not in texto and "total" not in salida["facturas"][0]


def test_obtener_facturas_pide_permiso_y_el_agente_tiene_las_dos_herramientas():
    assert "obtener_facturas" in agente.PERMISOS
    nombres = []

    class Mira(Guion):
        def bind_tools(self, tools, **_):
            nombres.extend(getattr(t, "name", None) or (t.get("name") if isinstance(t, dict) else "") for t in tools)
            return self
    agente.construir(model=Mira(messages=iter([AIMessage(content="ok")])), store=InMemoryStore()).invoke(
        {"messages": [{"role": "user", "content": "hola"}]})
    assert {"obtener_facturas", "ver_facturas"} <= set(nombres)


def test_obtener_facturas_de_otra_cuenta_de_adobe(monkeypatch):
    pedidos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: pedidos.append(o) or {"trabajo": "f-9", "estado": "espera_turno"})
    herramientas.obtener_facturas.invoke({"proveedor": "adobe", "cuenta": "teamadmin"})
    assert pedidos[0] == {"data": {"ruta": "facturas", "proveedor": "adobe:teamadmin", "pidio": "chat"}}


def test_todas_las_cuentas_en_un_solo_pedido_y_dice_cuales_no_terminaron(monkeypatch):
    pedidos = []
    final = {"trabajo": "f-9", "estado": "incompleto", "mensaje": "2 de 3 cuentas terminaron.",
             "resumen": {"nuevas": 6, "cuentas": [{"cuenta": "ventas", "estado": "clave_rechazada", "motivo": "clave"}]}}
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda metodo, ruta, **o: pedidos.append(o) or final)
    salida = json.loads(herramientas.obtener_facturas.invoke({"proveedor": "adobe", "cuenta": "todas"}))
    assert pedidos[0]["data"]["proveedor"] == "adobe:todas"
    assert salida["resumen"]["cuentas"][0]["cuenta"] == "ventas" and "motivo" in salida["siguiente"]


def test_el_supervisor_avisa_si_alguna_cuenta_no_termino(tmp_path):
    from datetime import datetime

    from supervisor import Supervisor
    trabajo = {"trabajo": "f-9", "proveedor": "adobe:todas", "estado": "incompleto", "creado": "2026-12-30T12:00:00",
               "mensaje": "2 de 3 cuentas terminaron. No terminaron: ventas."}
    s, hallados = Supervisor.__new__(Supervisor), []
    s.pedir = lambda *a, **k: {"facturas": [trabajo]}
    s._revisar_trabajos(datetime(2026, 12, 30, 12, 5), lambda clave, texto, *_: hallados.append(texto))
    assert len(hallados) == 1 and "ventas" in hallados[0]


def test_ver_pedidos_amazon_solo_consulta_y_exporta_si_lo_piden(monkeypatch):
    pedidos, abiertos = [], []

    def pedir(metodo, ruta, **_):
        pedidos.append((metodo, ruta))
        return {"estado": "listo", "pedidos": 3} if metodo == "GET" else {"estado": "listo", "excel": "/x/pedidos.xlsx"}
    monkeypatch.setattr(herramientas.conexion, "pedir", pedir)
    monkeypatch.setattr(herramientas.conexion, "abrir_en_finder", abiertos.append)
    assert json.loads(herramientas.ver_pedidos_amazon.invoke({}))["pedidos"] == 3
    assert pedidos == [("GET", "/pedidos")] and not abiertos
    assert json.loads(herramientas.ver_pedidos_amazon.invoke({"exportar": True}))["archivo"] == abiertos[0] == "/x/pedidos.xlsx"
    assert "ver_pedidos_amazon" not in agente.PERMISOS and "obtener_facturas" in agente.PERMISOS


def test_otra_vez_solo_viaja_si_la_persona_insiste(monkeypatch):
    pedidos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: pedidos.append(k.get("data")) or {"trabajo": "f-9", "estado": "completado", "mensaje": "ok"})
    herramientas.obtener_facturas.invoke({"cuenta": "ana"})
    herramientas.obtener_facturas.invoke({"cuenta": "ana", "otra_vez": True})
    assert "otra_vez" not in pedidos[0] and pedidos[2]["otra_vez"] == "1"
