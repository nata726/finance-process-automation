"""Cada sesión deja un archivo con todo lo que hizo el agente. Datos inventados."""

import asyncio
import json
import re
from pathlib import Path

import pytest
from langchain_core.messages import AIMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore
from langgraph.types import Command
from test_nucleo import Guion, llamada

import agente
import herramientas
import permisos
import traza

RAIZ = Path(__file__).resolve().parents[3]
HECHO = {"trabajo": "f-1", "estado": "completado", "mensaje": "2 facturas nuevas de ana@ejemplo.test por USD 1,234.50.", "resumen": {"total": "987.65"}}
AVISOS = [{"hora": "2000-01-01 08:00:00", "tipo": "listo", "cuenta": "adobe:vieja", "origen": "cuentas", "mensaje": "De otro día."},
          {"hora": "2999-01-01 08:00:00", "tipo": "aviso", "cuenta": "adobe:ana", "origen": "cuentas", "mensaje": "Pantalla: clave"}]


def servicio(metodo, ruta, **_):
    return {"novedades": AVISOS, "pendiente": []} if ruta == "/novedades" else HECHO


class Charla:
    def __init__(self, *guion, hilo="hilo-1"):
        modelo = Guion(messages=iter(guion))
        modelo.vistos = []
        self.config = {"configurable": {"thread_id": hilo}}
        self.grafo = agente.construir(model=modelo, checkpointer=InMemorySaver(), store=InMemoryStore())

    def dice(self, texto):
        return self.grafo.invoke({"messages": [{"role": "user", "content": texto}]}, self.config)

    def decide(self, *tipos):
        return self.grafo.invoke(Command(resume={"decisions": [{"type": t} for t in tipos]}), self.config)


def leer(sesiones):
    hojas = list(sesiones.glob("*/*.md"))
    assert len(hojas) == 1, hojas
    return hojas[0].read_text(encoding="utf-8")


def test_deja_un_solo_archivo_con_lo_pedido_los_pasos_y_la_respuesta(monkeypatch, sesiones):
    monkeypatch.setattr(herramientas.conexion, "pedir", servicio)
    charla = Charla(llamada("ver_cuentas"), AIMessage(content="Todo al día."), AIMessage(content="De nada."))
    charla.dice("¿Cómo van las cuentas?")
    charla.dice("gracias")
    texto = leer(sesiones)
    assert "¿Cómo van las cuentas?" in texto and "gracias" in texto and "Todo al día." in texto and "De nada." in texto
    assert "`ver_cuentas`" in texto and traza.NOMBRES["ver_cuentas"] in texto and "Terminó" in texto


def test_el_permiso_queda_en_espera_y_despues_aprobado(monkeypatch, sesiones):
    monkeypatch.setattr(herramientas.conexion, "pedir", servicio)
    charla = Charla(llamada("obtener_facturas", proveedor="adobe", cuenta="ana"), AIMessage(content="Listo."))
    charla.dice("baja las de ana")
    assert "Espera a la persona" in leer(sesiones)
    charla.decide("approve")
    texto = leer(sesiones)
    assert "Aprobado" in texto and "Espera a la persona" not in texto
    assert "cuenta: ana" in texto and "f-1" in texto and "completado" in texto


def test_lo_que_la_persona_no_aprueba_queda_escrito_y_no_corre(monkeypatch, sesiones):
    def nada(metodo, ruta, **_):
        assert ruta != "/trabajos", "no se aprobó"
        return servicio(metodo, ruta)
    monkeypatch.setattr(herramientas.conexion, "pedir", nada)
    charla = Charla(llamada("obtener_facturas"), AIMessage(content="No lo hice."))
    charla.dice("baja las facturas")
    charla.decide("reject")
    texto = leer(sesiones)
    assert "No aprobado" in texto and "No se hizo" in texto and "Aprobado |" not in texto.replace("No aprobado |", "")


def test_trae_lo_que_paso_en_las_cuentas_solo_desde_que_empezo(monkeypatch, sesiones):
    monkeypatch.setattr(herramientas.conexion, "pedir", servicio)
    charla = Charla(llamada("obtener_facturas"), AIMessage(content="Listo."))
    charla.dice("baja las facturas")
    charla.decide("approve")
    texto = leer(sesiones)
    assert "Pantalla: clave" in texto and "De otro día" not in texto


def test_sin_correos_importes_ni_codigos_y_sin_el_resumen_crudo(monkeypatch, sesiones):
    monkeypatch.setattr(herramientas.conexion, "pedir", servicio)
    charla = Charla(llamada("ver_trabajo", trabajo="f-1"), AIMessage(content="Cobró $45.10 a beto@ejemplo.test"))
    charla.dice("el código es 482913, mira el de caro@ejemplo.test")
    guardado = "".join(p.read_text(encoding="utf-8") for p in sesiones.rglob("*") if p.is_file())
    for secreto in ("482913", "@ejemplo.test", "1,234.50", "987.65", "45.10"):
        assert secreto not in guardado


def test_si_una_herramienta_se_cae_queda_la_clase_del_error_y_no_su_texto(monkeypatch, sesiones):
    def caida(metodo, ruta, **_):
        raise RuntimeError("clave secreta") if ruta == "/cuentas" else herramientas.conexion.httpx.ConnectError("no")
    monkeypatch.setattr(herramientas.conexion, "pedir", caida)
    with pytest.raises(RuntimeError):
        Charla(llamada("ver_cuentas")).dice("¿cómo van?")
    texto = leer(sesiones)
    assert "RuntimeError" in texto and "clave secreta" not in texto and "Se cortó" in texto


def test_si_no_puede_escribir_el_agente_sigue(monkeypatch, tmp_path):
    (tmp_path / "tapado").write_text("no es una carpeta")
    monkeypatch.setenv("SESIONES_AGENTE", str(tmp_path / "tapado"))
    monkeypatch.setattr(herramientas.conexion, "pedir", servicio)
    assert Charla(llamada("ver_cuentas"), AIMessage(content="ok")).dice("hola")["messages"][-1].content == "ok"


def test_dos_sesiones_no_se_mezclan(sesiones):
    Charla(AIMessage(content="uno")).dice("primera")
    Charla(AIMessage(content="dos"), hilo="hilo-2").dice("segunda")
    hojas = [p.read_text(encoding="utf-8") for p in sesiones.glob("*/*.md")]
    assert len(hojas) == 2 and not any("primera" in h and "segunda" in h for h in hojas)


def test_el_subagente_de_millas_tambien_deja_rastro(monkeypatch, sesiones):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **k: servicio(m, r) if r == "/novedades" else {"trabajo": "m-1", "estado": "completado"})
    monkeypatch.setattr(herramientas.conexion, "ordenar", lambda *a, **k: {"estado": "recibida"})
    charla = Charla(llamada("task", subagent_type="millas", description="revisa"), llamada("revisar_millas"),
                    AIMessage(content="hecho"), AIMessage(content="Listo."))
    charla.dice("revisa las millas")
    charla.decide("approve")
    texto = leer(sesiones)
    fila = next(x for x in texto.splitlines() if "`revisar_millas`" in x and "m-1" in x)
    assert "millas" in fila and "Aprobado" in texto


def test_anota_tambien_cuando_corre_en_el_servidor(monkeypatch, sesiones):
    monkeypatch.setattr(herramientas.conexion, "pedir", servicio)
    charla = Charla(llamada("ver_cuentas"), AIMessage(content="ok"))
    asyncio.run(charla.grafo.ainvoke({"messages": [{"role": "user", "content": "hola"}]}, charla.config))
    assert "`ver_cuentas`" in leer(sesiones)


def test_dice_los_archivos_que_genero(monkeypatch, sesiones):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **k: {"trabajo": "r-1", "estado": "por_revisar", "excel": "/tmp/recibos.xlsx"})
    Charla(llamada("ver_corrida", trabajo="r-1"), AIMessage(content="ok")).dice("¿y el reporte?")
    assert "/tmp/recibos.xlsx" in leer(sesiones)


def test_dice_si_los_datos_eran_de_practica(monkeypatch, sesiones):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **k: {"trabajo": "r-1", "estado": "por_revisar", "origen": "practica"})
    Charla(llamada("ver_corrida", trabajo="r-1"), AIMessage(content="ok")).dice("¿y el reporte?")
    assert "inventados, de práctica" in leer(sesiones)


# --- El documento de la orquestación no se queda atrás del código ---------------------------------------------

def test_cada_herramienta_tiene_nombre_en_palabras():
    assert {h.name for h in (*herramientas.GENERALES, *herramientas.DE_MILLAS)} <= set(traza.NOMBRES)


def test_el_documento_trae_todas_las_herramientas_y_su_permiso():
    texto = (RAIZ / "docs/05-orquestacion/orquestacion-del-agente.md").read_text(encoding="utf-8")
    filas = {m[1]: linea for linea in texto.splitlines() if (m := re.match(r"\| `([a-z_0-9]+)` \|", linea))}
    assert set(filas) == {h.name for h in (*herramientas.GENERALES, *herramientas.DE_MILLAS)}
    assert {n for n, linea in filas.items() if linea.rstrip().endswith("| **Sí** |")} == set(agente.PERMISOS) - permisos.DIRECTAS
    assert {n for n, linea in filas.items() if linea.rstrip().endswith("| Directo |")} == permisos.DIRECTAS


def test_el_registro_se_puede_leer_por_programa(monkeypatch, sesiones):
    monkeypatch.setattr(herramientas.conexion, "pedir", servicio)
    Charla(llamada("ver_cuentas"), AIMessage(content="ok")).dice("hola")
    hechos = [json.loads(x) for x in next(sesiones.glob("*/*.jsonl")).read_text(encoding="utf-8").splitlines()]
    assert [h["tipo"] for h in hechos] == ["pedido", "herramienta", "respuesta"]
