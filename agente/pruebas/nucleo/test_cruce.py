"""El cruce de cargos con facturas desde el chat: el agente lo consulta sin importes y solo confirma con permiso."""

import json

import agente
from langchain_core.messages import AIMessage
from langgraph.store.memory import InMemoryStore
from test_nucleo import Guion

import herramientas

CRUCE = {"proveedor": "adobe", "estado": "listo", "margen_dias": 3, "huella": "abc123", "resumen": {"emparejado": 1, "sin_factura": 1},
         "filas": [{"tipo": "cargo", "estado": "emparejado", "cargo": "g1", "fecha_cargo": "2026-11-24",
                    "tarjeta": "••1111", "cuenta": "aa…@ejemplo.com", "numero": "901", "importe": "10.70"},
                   {"tipo": "cargo", "estado": "sin_factura", "cargo": "g3", "fecha_cargo": "2026-12-01",
                    "tarjeta": "••1111", "cuenta": None, "numero": None}]}


def test_ver_el_cruce_lo_pide_al_servicio_y_nunca_devuelve_importes(monkeypatch):
    pedidos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: pedidos.append((m, r, o)) or CRUCE)
    texto = herramientas.ver_cruce_facturas.invoke({"proveedor": "adobe"})
    assert pedidos == [("GET", "/cruce", {"params": {"proveedor": "adobe"}})]
    salida = json.loads(texto)
    assert salida["huella"] == "abc123"  # sin ella no se puede confirmar lo que se vio
    assert salida["resumen"] == {"emparejado": 1, "sin_factura": 1} and len(salida["filas"]) == 2
    assert "10.70" not in texto and "importe" not in texto


def test_con_exportar_escribe_los_archivos_y_devuelve_solo_las_rutas(monkeypatch):
    pedidos = []

    def pedir(metodo, ruta, **opciones):
        pedidos.append((metodo, ruta))
        return CRUCE if metodo == "GET" else {"filas": 2, "csv": "/tmp/cruce.csv", "excel": "/tmp/cruce.xlsx"}
    monkeypatch.setattr(herramientas.conexion, "pedir", pedir)
    monkeypatch.setattr(herramientas.conexion, "abrir_en_finder", lambda ruta: None)
    salida = json.loads(herramientas.ver_cruce_facturas.invoke({"proveedor": "adobe", "exportar": True}))
    assert ("POST", "/cruce/exportar") in pedidos and salida["archivos"] == {"csv": "/tmp/cruce.csv", "excel": "/tmp/cruce.xlsx"}


def test_confirmar_pide_permiso_y_llama_al_servicio(monkeypatch):
    pedidos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: pedidos.append((m, r, o)) or {"confirmados": 1})
    assert json.loads(herramientas.confirmar_cruce_facturas.invoke({"proveedor": "adobe", "huella": "abc123"}))["confirmados"] == 1
    assert pedidos == [("POST", "/cruce/confirmar", {"json": {"proveedor": "adobe", "huella": "abc123", "quien": "desde el chat"}})]
    assert agente.PERMISOS.get("confirmar_cruce_facturas") is True and "ver_cruce_facturas" not in agente.PERMISOS


def test_rechazar_una_pareja_pide_permiso_y_lleva_el_motivo(monkeypatch):
    pedidos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: pedidos.append((m, r, o)) or {"rechazados": 1})
    herramientas.rechazar_pareja_factura.invoke({"cargo": "g1", "huella": "abc123", "motivo": "Es de otra cuenta"})
    assert pedidos == [("POST", "/cruce/rechazar", {"json": {"proveedor": "adobe", "cargo": "g1", "huella": "abc123",
                                                             "motivo": "Es de otra cuenta", "quien": "desde el chat"}})]
    assert agente.PERMISOS.get("rechazar_pareja_factura") is True


def test_el_agente_tiene_las_herramientas_del_cruce():
    nombres = []

    class Mira(Guion):
        def bind_tools(self, tools, **_):
            nombres.extend(getattr(t, "name", None) or (t.get("name") if isinstance(t, dict) else "") for t in tools)
            return self
    agente.construir(model=Mira(messages=iter([AIMessage(content="ok")])), store=InMemoryStore()).invoke(
        {"messages": [{"role": "user", "content": "hola"}]})
    assert {"ver_cruce_facturas", "confirmar_cruce_facturas", "rechazar_pareja_factura"} <= set(nombres)
