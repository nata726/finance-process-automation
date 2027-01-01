"""El agente ordenado por reportes: una sola ficha, y decir de cada uno qué responde hoy y qué le falta."""

import json

import agente
import pytest

import herramientas

REPORTES = ["recibos", "quickbooks", "inventario", "puntos", "gastos-ti", "caja"]
NOMBRES = {h.name for h in (*herramientas.GENERALES, *herramientas.DE_MILLAS)}


def fichas(grupo="reporte"):
    return [f for f in herramientas.reportes._catalogo() if f["grupo"] == grupo]


def ver(monkeypatch, fuentes, practica=False):
    respuesta = fuentes if "error" in fuentes else {"practica": practica, "fuentes": fuentes}
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *_a, **_k: respuesta)
    return {r["id"]: r for r in json.loads(herramientas.ver_reportes.invoke({}))["reportes"]}


def test_estan_los_seis_en_su_orden_y_cada_ficha_esta_completa():
    assert [f["id"] for f in fichas()] == REPORTES
    for f in fichas():
        assert all(f[c] for c in ("nombre", "pregunta", "falta", "resuelve", "fase", "fuente")), f["id"]
        assert f["validado"] is False  # cambia solo cuando el Project Manager lo valide y conste en la bitácora


@pytest.mark.parametrize("ficha", herramientas.reportes._catalogo(), ids=lambda f: f["id"])
def test_una_ficha_no_nombra_guias_ni_herramientas_que_no_existen(ficha):
    assert set(ficha.get("herramientas", [])) <= NOMBRES
    if ficha.get("guia"):
        assert (agente.TEXTOS / "skills" / ficha["guia"] / "SKILL.md").is_file()


def test_los_cuatro_primeros_tienen_guia():
    assert all(f["guia"] for f in fichas()[:4])


def test_sin_fuente_dice_que_falta_y_quien_responde(monkeypatch):
    vistos = ver(monkeypatch, {"gastos": {"estado": "sin_fuente", "mensaje": "No hay exportación."}})
    assert list(vistos) == REPORTES
    assert {v["estado"] for v in vistos.values()} == {"sin_fuente"}
    assert all(v["falta"] and v["resuelve"] for v in vistos.values())


def test_con_datos_reales_queda_por_validar_y_en_practica_lo_dice(monkeypatch):
    real = {"gastos": {"estado": "real", "archivo": "x.csv", "exportado": "2026-12-29T08:00"}}
    vistos = ver(monkeypatch, real)
    assert vistos["recibos"]["estado"] == "por_validar" and vistos["recibos"]["a_fecha_de"] == "2026-12-29T08:00"
    assert vistos["inventario"]["estado"] == "sin_fuente"
    assert ver(monkeypatch, {"gastos": {"estado": "practica"}}, True)["recibos"]["estado"] == "en_practica"


def test_solo_un_modelo_validado_puede_decir_listo(monkeypatch):
    validadas = [{**f, "validado": True} for f in fichas()]
    monkeypatch.setattr(herramientas.reportes, "_catalogo", lambda: validadas)
    assert ver(monkeypatch, {"gastos": {"estado": "real"}})["recibos"]["estado"] == "listo"


def test_con_el_servicio_apagado_lo_dice_y_no_supone(monkeypatch):
    def caido(*_a, **_k):
        raise herramientas.conexion.httpx.ConnectError("apagado")

    monkeypatch.setattr(herramientas.conexion, "pedir", caido)
    salida = json.loads(herramientas.ver_reportes.invoke({}))
    assert "no responde" in salida["servicio"]
    assert {r["id"]: r["estado"] for r in salida["reportes"]}["recibos"] == "sin_comprobar"


def test_el_agente_la_tiene_no_pide_permiso_y_sus_instrucciones_van_por_reporte():
    assert "ver_reportes" in {h.name for h in herramientas.GENERALES} and "ver_reportes" not in agente.PERMISOS
    lugares = [agente.INSTRUCCIONES.index(f"`{f['guia']}`") for f in fichas()[:4]]
    assert lugares == sorted(lugares) and "ver_reportes" in agente.INSTRUCCIONES
