"""El núcleo lee con el modelo un extracto en PDF de un banco sin reglas fijas.

El modelo solo transcribe, trozo por trozo; el servicio aplica el control de saldos y decide. Al agente vuelve
el estado y el motivo, nunca los importes. Con un modelo y un servicio falsos.
"""

import json

import pytest
from langchain_core.messages import AIMessage
from langgraph.store.memory import InMemoryStore
from test_nucleo import Guion

import agente
import herramientas

TEXTO = {"trabajo": "p-abc", "partes": ["OTRO BANCO FICTICIO trozo uno", "trozo dos"]}
TRANSCRITO = {"saldo_inicial": "100,00", "saldo_final": "1.081,75", "moneda": "USD", "cuenta": "corriente",
              "movimientos": [{"fecha": "2026-12-11", "descripcion": "PAPEL LUNA FICTICIO", "cargo": "25,00",
                               "abono": None, "saldo": "75,00"}]}
DEL_SERVICIO = {"trabajo": "abc123", "estado": "esperando_aprobacion", "mensaje": "La copia se actualizó.",
                "resumen": {"escritas": 3, "repetidas": 0, "pendientes": 0},
                "extracto_pdf": {"trabajo": "p-abc", "control": "OK", "motivo": "Cuadra fila por fila y en el total.",
                                 "filas": {"OK": 3}, "leido_por": "modelo"}}


def _servicio(llamadas, texto=TEXTO, respuesta=DEL_SERVICIO):
    def pedir(metodo, ruta, **opciones):
        llamadas.append((metodo, ruta, opciones))
        return texto if metodo == "GET" else respuesta
    return pedir


def test_transcribe_cada_trozo_y_el_servicio_decide(monkeypatch):
    monkeypatch.setenv("MODELO_LEE_EXTRACTOS", "1")
    llamadas, leidos = [], []

    def leer(trozo):
        leidos.append(trozo)
        return TRANSCRITO
    salida = herramientas.extractos._leer_extracto("p-abc", leer_trozo=leer, pedir=_servicio(llamadas))
    assert leidos == TEXTO["partes"]
    assert llamadas == [("GET", "/trabajos/p-abc/texto", {}),
                        ("POST", "/trabajos/p-abc/movimientos", {"json": {"partes": [TRANSCRITO, TRANSCRITO]}})]
    assert (salida["estado"], salida["control"], salida["trozos"]) == ("esperando_aprobacion", "OK", 2)


def test_lo_que_vuelve_al_agente_no_trae_importes(monkeypatch):
    monkeypatch.setenv("MODELO_LEE_EXTRACTOS", "1")
    monkeypatch.setattr(herramientas.conexion, "pedir", _servicio([]))
    monkeypatch.setattr(herramientas.extractos, "_leer_trozo_con_modelo", lambda _trozo: TRANSCRITO)
    texto = herramientas.leer_extracto_con_modelo.invoke({"trabajo": "p-abc"})
    assert json.loads(texto)["control"] == "OK"
    for cifra in ("100,00", "1.081,75", "25,00", "75,00"):
        assert cifra not in texto


def test_sin_autorizacion_no_manda_el_extracto_al_modelo(monkeypatch):
    monkeypatch.delenv("MODELO_LEE_EXTRACTOS", raising=False)
    salida = herramientas.extractos._leer_extracto("p-abc", leer_trozo=lambda _t: pytest.fail("no debía leer"),
                                         pedir=lambda *_a, **_k: pytest.fail("no debía pedir el texto"))
    assert "P-03" in salida["error"]


def test_solo_se_leen_trabajos_de_pdf(monkeypatch):
    monkeypatch.setenv("MODELO_LEE_EXTRACTOS", "1")
    salida = herramientas.extractos._leer_extracto("abc123", leer_trozo=lambda _t: pytest.fail("no debía leer"),
                                         pedir=lambda *_a, **_k: pytest.fail("no debía pedir"))
    assert "p-" in salida["error"]


def test_si_el_pdf_no_espera_al_modelo_devuelve_el_motivo_y_no_lee(monkeypatch):
    monkeypatch.setenv("MODELO_LEE_EXTRACTOS", "1")
    llamadas = []
    pedir = _servicio(llamadas, texto={"error": "este PDF no está esperando que lo lea el modelo", "estado": "enviado"})
    salida = herramientas.extractos._leer_extracto("p-abc", leer_trozo=lambda _t: pytest.fail("no debía leer"), pedir=pedir)
    assert salida["estado"] == "enviado" and "no está esperando" in salida["error"]
    assert len(llamadas) == 1


def test_el_esquema_pide_los_numeros_como_texto_para_que_los_lea_el_codigo():
    esquema = json.dumps(herramientas.extractos.Transcripcion.model_json_schema())
    assert '"cargo"' in esquema and '"saldo_inicial"' in esquema
    movimiento = herramientas.extractos.MovimientoTranscrito.model_json_schema()["properties"]
    assert {"type": "string"} in movimiento["cargo"]["anyOf"]


def test_el_nucleo_tiene_la_herramienta_y_pide_permiso_para_usarla():
    nombres = []

    class Mira(Guion):
        def bind_tools(self, tools, **_):
            nombres.extend(getattr(t, "name", None) or (t.get("name") if isinstance(t, dict) else "") for t in tools)
            return self
    agente.construir(model=Mira(messages=iter([AIMessage(content="ok")])), store=InMemoryStore()).invoke(
        {"messages": [{"role": "user", "content": "hola"}]})
    assert "leer_extracto_con_modelo" in nombres
    assert agente.PERMISOS.get("leer_extracto_con_modelo") is True
