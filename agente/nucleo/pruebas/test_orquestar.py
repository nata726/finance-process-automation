"""El núcleo orquesta: da órdenes a n8n por su webhook, con permiso, y avisa al terminar millas."""

import json

import httpx
from langchain_core.messages import AIMessage
from langgraph.store.memory import InMemoryStore
from test_nucleo import Guion

import agente
import herramientas


def test_ordenar_llama_al_webhook_con_la_clave(monkeypatch):
    monkeypatch.setenv("N8N_ORDENES_URL", "https://n8n.ejemplo/webhook/ordenes")
    monkeypatch.setenv("AGENTE_CLAVE", "clave-de-prueba-que-no-sirve-fuera")
    vistos = []

    def responder(pedido):
        vistos.append((str(pedido.url), pedido.headers["authorization"], json.loads(pedido.content)))
        return httpx.Response(200, json={"estado": "recibida"})
    salida = herramientas.conexion.ordenar("leer_correo", transporte=httpx.MockTransport(responder))
    assert salida == {"estado": "recibida"}
    assert vistos == [("https://n8n.ejemplo/webhook/ordenes", "Bearer clave-de-prueba-que-no-sirve-fuera",
                       {"accion": "leer_correo", "trabajo": "", "mensaje": ""})]


def test_ordenar_rechaza_acciones_fuera_de_la_lista(monkeypatch):
    monkeypatch.setenv("N8N_ORDENES_URL", "https://n8n.ejemplo/webhook/ordenes")
    assert "error" in herramientas.conexion.ordenar("borrar_todo")


def test_sin_webhook_lo_dice_y_no_falla(monkeypatch):
    monkeypatch.delenv("N8N_ORDENES_URL", raising=False)
    assert "Órdenes del agente" in herramientas.conexion.ordenar("leer_correo")["error"]


def test_si_n8n_no_responde_devuelve_el_motivo(monkeypatch):
    monkeypatch.setenv("N8N_ORDENES_URL", "https://n8n.ejemplo/webhook/ordenes")
    monkeypatch.setenv("AGENTE_CLAVE", "clave-de-prueba-que-no-sirve-fuera")

    def caer(_pedido):
        raise httpx.ConnectError("sin red")
    assert "n8n no responde" in herramientas.conexion.ordenar("notificar", transporte=httpx.MockTransport(caer))["error"]


def test_revisar_millas_avisa_por_n8n_al_terminar(monkeypatch):
    respuestas = iter([{"trabajo": "m-9", "estado": "en_proceso"}, {"trabajo": "m-9", "estado": "completado"}])
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: next(respuestas))
    monkeypatch.setattr(herramientas.conexion.time, "sleep", lambda _s: None)
    ordenes = []
    monkeypatch.setattr(herramientas.conexion, "ordenar", lambda accion, trabajo="", mensaje="": ordenes.append(
        (accion, trabajo)) or {"estado": "recibida"})
    salida = json.loads(herramientas.revisar_millas.invoke({}))
    assert salida["estado"] == "completado" and ordenes == [("notificar", "m-9")]
    assert salida["aviso"] == {"estado": "recibida"}


def test_el_nucleo_tiene_las_herramientas_de_orquestar_y_pide_permiso_para_ordenar():
    nombres = []

    class Mira(Guion):
        def bind_tools(self, tools, **_):
            nombres.extend(getattr(t, "name", None) or (t.get("name") if isinstance(t, dict) else "") for t in tools)
            return self
    agente.construir(model=Mira(messages=iter([AIMessage(content="ok")])), store=InMemoryStore()).invoke(
        {"messages": [{"role": "user", "content": "hola"}]})
    assert {"informe_operativo", "ver_actividad_n8n", "verificar_correos", "ordenar_a_n8n"} <= set(nombres)
    assert agente.PERMISOS.get("ordenar_a_n8n") is True


def test_ver_comprobantes_nunca_entrega_importes_al_modelo(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: {"comprobantes": [
        {"proveedor": "lyft", "tipo": "pago", "fecha": "2026-12-15", "referencia": "LY-5512", "importe": "18.75",
         "moneda": "USD", "estado": "falta_en_erp", "motivo": "", "huella": "h", "mensaje_id": "g2"}]})
    salida = json.loads(herramientas.ver_comprobantes.invoke({"estado": "falta_en_erp"}))
    assert salida["comprobantes"] == [{"proveedor": "lyft", "tipo": "pago", "fecha": "2026-12-15",
                                       "referencia": "LY-5512", "estado": "falta_en_erp", "motivo": ""}]
    assert salida["resumen"] == {"falta_en_erp": 1}
    assert "18.75" not in json.dumps(salida)
