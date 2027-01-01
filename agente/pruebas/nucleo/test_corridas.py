"""El agente conduce la corrida de un reporte: la prepara, la mira y nunca la decide sin permiso. Datos inventados."""

import json
from datetime import datetime

import agente
import pytest
import supervisor
from langchain_core.messages import AIMessage
from test_agenda import ConFacturas
from test_nucleo import correr, llamada
from test_supervisor import N8n

import herramientas

CORRIDA = {"trabajo": "r-1", "reporte": "recibos", "estado": "por_revisar", "mensaje": "Listo para revisar.", "huella": "abc",
           "pasos": [{"paso": "fuente", "resultado": "bien"}], "excel": "/x/r-1.xlsx", "origen": "practica", "aviso": "Práctica"}


@pytest.fixture
def pedidos(monkeypatch):
    hechos = []

    def pedir(metodo, ruta, **opciones):
        hechos.append((metodo, ruta, opciones.get("data") or opciones.get("json")))
        return {"reportes": [CORRIDA]} if (metodo, ruta) == ("GET", "/trabajos") else CORRIDA

    monkeypatch.setattr(herramientas.conexion, "pedir", pedir)
    return hechos


def test_preparar_pide_la_corrida_y_devuelve_los_pasos(pedidos):
    salida = json.loads(herramientas.preparar_reporte.invoke({"reporte": "recibos"}))
    assert pedidos == [("POST", "/trabajos", {"ruta": "reporte", "reporte": "recibos"})]
    assert salida["estado"] == "por_revisar" and salida["pasos"] and salida["aviso"]


def test_los_otros_cinco_dicen_que_les_falta_sin_llamar_al_servicio(pedidos):
    for reporte in ("quickbooks", "inventario", "puntos", "gastos-ti", "caja"):
        salida = json.loads(herramientas.preparar_reporte.invoke({"reporte": reporte}))
        assert salida["estado"] == "no_disponible" and salida["falta"] and salida["resuelve"]
    assert "error" in json.loads(herramientas.preparar_reporte.invoke({"reporte": "../estado"}))
    assert pedidos == []


def test_ver_corrida_trae_la_ultima_y_solo_acepta_corridas(pedidos):
    assert json.loads(herramientas.ver_corrida.invoke({}))["trabajo"] == "r-1"
    assert pedidos[-1][1] == "/trabajos/r-1"
    assert "error" in json.loads(herramientas.ver_corrida.invoke({"trabajo": "c-1"}))


def test_decidir_manda_lo_que_se_vio_y_solo_vale_para_corridas(pedidos):
    herramientas.decidir_reporte.invoke({"trabajo": "r-1", "huella": "abc", "accion": "rechazar", "motivo": "Falta una"})
    assert pedidos == [("POST", "/trabajos/r-1/decision", {"accion": "rechazar", "huella": "abc", "motivo": "Falta una"})]
    # Por aquí no se aprueba un lote de QuickBooks ni un movimiento del banco.
    assert "error" in json.loads(herramientas.decidir_reporte.invoke({"trabajo": "c-1", "huella": "abc", "accion": "aprobar"}))
    assert len(pedidos) == 1


DECIDIR = {"trabajo": "r-1", "huella": "abc", "accion": "aprobar"}


@pytest.mark.parametrize("guion", [
    [llamada("decidir_reporte", **DECIDIR)],
    [llamada("task", description="aprueba el reporte", subagent_type="general-purpose"), llamada("decidir_reporte", **DECIDIR)],
], ids=["el agente", "un ayudante"])
def test_nadie_decide_sin_el_permiso_de_una_persona(pedidos, guion):
    _, salida, _, _ = correr([*guion, AIMessage(content="Listo."), AIMessage(content="Listo.")])
    assert salida.get("__interrupt__") and pedidos == []


def test_ver_reportes_trae_la_ultima_corrida(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *_a, **_k: {
        "practica": False, "fuentes": {}, "corridas": {"recibos": {"trabajo": "r-1", "estado": "detenido"}}})
    vistos = {r["id"]: r for r in json.loads(herramientas.ver_reportes.invoke({}))["reportes"]}
    assert vistos["recibos"]["ultima_corrida"]["estado"] == "detenido" and "ultima_corrida" not in vistos["caja"]


def test_las_guias_empiezan_por_la_corrida_y_millas_sigue_la_suya():
    guia = (agente.TEXTOS / "skills/recibos-y-po-contra-el-erp/SKILL.md").read_text(encoding="utf-8")
    assert guia.index("`preparar_reporte") < guia.index("`ver_recibos_pendientes()`")
    assert "`preparar_reporte`" in agente.INSTRUCCIONES and "`decidir_reporte`" in agente.INSTRUCCIONES
    assert "puntos-de-fidelidad" in agente.MILLAS["description"] and "cualquier pedido" not in agente.MILLAS["description"]


# --- El supervisor ---------------------------------------------------------------------------------------------------

class ConReportes(ConFacturas):
    def __init__(self, respuesta=None, reportes=None, **otros):
        super().__init__(**otros)
        self.respuesta, self.reportes = respuesta or CORRIDA, reportes or []

    def __call__(self, metodo, ruta, **opciones):
        respuesta = super().__call__(metodo, ruta, **opciones)
        if metodo == "POST" and ruta == "/trabajos" and opciones["data"]["ruta"] == "reporte":
            return self.respuesta
        if ruta == "/trabajos":
            respuesta["reportes"] = self.reportes
        return respuesta


class Avisos(N8n):
    def __call__(self, accion, trabajo="", mensaje=""):
        self.ordenes.append((accion, trabajo, mensaje))
        return {"estado": "recibida"} if self.responde else {"error": "n8n no responde"}


def _con_reportes(tmp_path, servicio, hora=8, dia=22, n8n=None):
    mac, n8n = [], n8n or Avisos()
    s = supervisor.Supervisor(tmp_path / "supervision.sqlite", pedir=servicio, ordenar=n8n, avisar_mac=mac.append,
                              analizar=lambda h: "", chrome=lambda: True, ahora=lambda: datetime(2026, 12, dia, hora, 5),
                              reportes=(("recibos", 8),))
    return s, n8n, mac


def test_a_su_hora_lo_pide_una_vez_al_dia_y_avisa(tmp_path):
    servicio = ConReportes()
    _con_reportes(tmp_path, servicio, hora=7)[0].ciclo()
    assert servicio.pedidos == []
    s, n8n, _ = _con_reportes(tmp_path, servicio)
    informe = s.ciclo()
    s.ciclo()
    assert servicio.pedidos == [{"ruta": "reporte", "reporte": "recibos", "clave": "recibos:2026-12-22"}]
    assert {"accion": "reporte", "trabajo": "r-1", "ok": True} in informe["acciones"]
    assert [(a, t) for a, t, _ in n8n.ordenes] == [("notificar", "r-1")] and "revisar" in n8n.ordenes[0][2]
    _con_reportes(tmp_path, servicio, dia=23)[0].ciclo()
    assert len(servicio.pedidos) == 2


@pytest.mark.parametrize("respuesta, avisa", [
    ({"trabajo": "r-2", "estado": "detenido", "mensaje": "Faltan cargos."}, True),
    ({"estado": "sin_fuente", "mensaje": "No hay una exportación."}, True),
    ({"trabajo": "r-1", "estado": "sin_cambios", "mensaje": "Nada nuevo."}, False)])
def test_avisa_si_se_detuvo_o_no_hay_fuente_y_calla_si_no_hay_nada_nuevo(tmp_path, respuesta, avisa):
    s, n8n, _ = _con_reportes(tmp_path, ConReportes(respuesta))
    s.ciclo()
    s.ciclo()
    assert len(n8n.ordenes) == int(avisa)
    assert not avisa or respuesta["mensaje"] in n8n.ordenes[0][2]


def test_si_n8n_no_responde_avisa_en_el_equipo(tmp_path):
    s, _, mac = _con_reportes(tmp_path, ConReportes(), n8n=Avisos(responde=False))
    s.ciclo()
    assert any("recibos" in texto.lower() for texto in mac)


def test_con_una_descarga_en_curso_espera_al_ciclo_siguiente(tmp_path):
    servicio = ConReportes(facturas=[{"trabajo": "f-1", "proveedor": "adobe", "estado": "en_proceso"}])
    s, _, _ = _con_reportes(tmp_path, servicio)
    s.ciclo()
    assert servicio.pedidos == []
    servicio.facturas = []
    s.ciclo()
    assert len(servicio.pedidos) == 1


def test_en_seco_dice_lo_que_haria_y_apagada_no_pide(tmp_path, monkeypatch):
    servicio = ConReportes()
    informe = _con_reportes(tmp_path, servicio)[0].ciclo(en_seco=True)
    assert servicio.pedidos == [] and {"accion": "reporte", "reporte": "recibos"} in informe["haria"]
    monkeypatch.delenv("REPORTES_AGENDA", raising=False)
    assert supervisor.reportes_del_entorno() == ()
    monkeypatch.setenv("REPORTES_AGENDA", "recibos@8")
    assert supervisor.reportes_del_entorno() == (("recibos", 8),)
