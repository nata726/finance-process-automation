"""El agente profundo, con un modelo falso que sigue un guion. Datos inventados."""

import json
import sys
from pathlib import Path

import agente
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore

import herramientas
import modelos

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "integraciones" / "puntos"))
from memoria import Memoria  # noqa: E402


class Guion(GenericFakeChatModel):
    """Responde en orden los mensajes del guion y guarda lo que le llega."""
    vistos: list = []

    def bind_tools(self, tools, **_):
        return self

    def _generate(self, messages, *a, **k):
        self.vistos.append(messages)
        return super()._generate(messages, *a, **k)


def llamada(nombre, **args):
    return AIMessage(content="", tool_calls=[{"name": nombre, "args": args, "id": f"id-{nombre}"}])


def correr(guion, store=None, mensaje="hola"):
    modelo = Guion(messages=iter(guion))
    modelo.vistos = []
    store = store or InMemoryStore()
    grafo = agente.construir(model=modelo, checkpointer=InMemorySaver(), store=store)
    config = {"configurable": {"thread_id": "t1"}}
    salida = grafo.invoke({"messages": [{"role": "user", "content": mensaje}]}, config)
    return grafo, salida, store, modelo


# --- Herramientas --------------------------------------------------------------------------------

def test_revisar_millas_espera_y_devuelve_el_resultado(monkeypatch):
    respuestas = iter([{"trabajo": "m-1", "estado": "en_proceso"}, {"trabajo": "m-1", "estado": "en_proceso"},
                       {"trabajo": "m-1", "estado": "completado", "mensaje": "1 de 2 vuelos.",
                        "resumen": {"vuelos": 2}, "resultados": [{"vuelo": "2026-12-03  BOG-MDE"}]}])
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: next(respuestas))
    monkeypatch.setattr(herramientas.conexion.time, "sleep", lambda _s: None)
    salida = json.loads(herramientas.revisar_millas.invoke({}))
    assert salida["estado"] == "completado" and salida["resumen"] == {"vuelos": 2}


def test_si_piden_codigo_dice_que_hacer(monkeypatch):
    respuestas = iter([{"trabajo": "m-2", "estado": "en_proceso"},
                       {"trabajo": "m-2", "estado": "esperando_inicio_sesion", "mensaje": "pidió un código"}])
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: next(respuestas))
    salida = json.loads(herramientas.revisar_millas.invoke({}))
    assert "avisar_sesion_lista" in salida["siguiente"]


def test_aadvantage_no_se_revisa(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: (_ for _ in ()).throw(AssertionError("no debe llamar")))
    assert json.loads(herramientas.revisar_millas.invoke({"programa": "aadvantage"}))["estado"] == "no_permitido"


def test_movimientos_millas_lee_la_memoria(tmp_path, monkeypatch):
    ruta = tmp_path / "memoria.sqlite"
    Memoria(ruta).guardar("lifemiles", [{"fecha": "2026-11-03", "concepto": "AV 1", "ruta": ["BOG", "MDE"],
                                         "tiquete": "", "millas": 500}], ["2026-11"])
    monkeypatch.setattr(herramientas.millas, "MEMORIA_MILLAS", ruta)
    salida = json.loads(herramientas.movimientos_millas.invoke({}))
    assert salida["movimientos"][0]["ruta"] == "BOG-MDE" and salida["meses_completos"] == ["2026-11"]


# --- El agente -----------------------------------------------------------------------------------

def test_puede_proponer_una_leccion_en_la_memoria():
    _, _, store, _ = correr([llamada("write_file", file_path="/memories/propuestas/2026-12-17-lifemiles.md",
                                     content="Después de entrar, LifeMiles muestra el resumen."),
                             AIMessage(content="Listo.")])
    claves = [i.key for i in store.search(agente.NAMESPACE)]
    assert any("propuestas/2026-12-17-lifemiles.md" in k for k in claves), claves


def test_no_puede_escribir_en_lo_aprobado():
    _, _, store, _ = correr([llamada("write_file", file_path="/memories/aprobadas/lecciones.md", content="me apruebo"),
                             AIMessage(content="No pude.")])
    assert not [i.key for i in store.search(agente.NAMESPACE) if "aprobadas" in i.key]


def test_lee_las_lecciones_aprobadas_en_cada_conversacion():
    store = InMemoryStore()
    store.put(agente.NAMESPACE, "/aprobadas/lecciones.md",
              {"content": "Los aliados no traen fecha en la página.", "encoding": "utf-8"})
    _, _, _, modelo = correr([AIMessage(content="Hola.")], store=store)
    texto = " ".join(str(m.content) for m in modelo.vistos[0])
    assert "Los aliados no traen fecha" in texto


def test_la_clave_del_modelo_sale_del_llavero(monkeypatch):
    monkeypatch.setenv("AGENTE_CLAVE_ENV", "CLAVE_DE_PRUEBA_X")
    monkeypatch.delenv("CLAVE_DE_PRUEBA_X", raising=False)

    class R:
        returncode, stdout = 0, "secreto-ficticio\n"
    modelos.preparar_clave(buscar=lambda *a, **k: R())
    import os
    assert os.environ["CLAVE_DE_PRUEBA_X"] == "secreto-ficticio"


def test_el_agente_puede_escribir_su_plan():
    nombres = []

    class Mira(Guion):
        def bind_tools(self, tools, **_):
            nombres.extend(getattr(t, "name", None) or (t.get("name") if isinstance(t, dict) else "") for t in tools)
            return self
    grafo = agente.construir(model=Mira(messages=iter([AIMessage(content="ok")])), store=InMemoryStore())
    grafo.invoke({"messages": [{"role": "user", "content": "hola"}]})
    assert "write_todos" in nombres


def test_el_agente_tiene_la_herramienta_para_exportar():
    nombres = []

    class Mira(Guion):
        def bind_tools(self, tools, **_):
            nombres.extend(getattr(t, "name", None) or (t.get("name") if isinstance(t, dict) else "") for t in tools)
            return self
    agente.construir(model=Mira(messages=iter([AIMessage(content="ok")])), store=InMemoryStore()).invoke(
        {"messages": [{"role": "user", "content": "hola"}]})
    assert "exportar_millas" in nombres


def test_ver_trabajo_solo_acepta_un_identificador_y_no_alcanza_otras_rutas(monkeypatch):
    llamadas = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: llamadas.append(a) or {"estado": "completado"})
    for malo in ("p-0a1b2c3d4e5f/texto", "../estado", "m-1?x=1", "p-0a1b/../../salud", "", "P-0A1B"):
        assert "error" in json.loads(herramientas.ver_trabajo.invoke({"trabajo": malo}))
    assert llamadas == []
    assert json.loads(herramientas.ver_trabajo.invoke({"trabajo": "p-0a1b2c3d4e5f"})) == {"estado": "completado"}
    assert llamadas == [("GET", "/trabajos/p-0a1b2c3d4e5f")]

