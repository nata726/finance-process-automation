"""La orden `finanzas`, sobre una carpeta temporal. No abre ventanas, no instala nada y no toca el llavero."""

import json
import sys
from datetime import date
from types import SimpleNamespace as Orden

import pytest
from caso_llc import crear_caso
from test_ciclo import AGENTE, LAB


@pytest.fixture
def local(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENTE_FINANZAS", str(tmp_path))
    sys.modules.pop("finanzas_local", None)
    import finanzas_local as f
    crear_caso(f.CASO, date.today())
    politica = json.loads((LAB / "conductores/politica.json").read_text(encoding="utf-8"))
    (f.CASO / "politica-ciclo.json").write_text(json.dumps(politica), encoding="utf-8")
    (f.CASO / "accesos.json").write_text((AGENTE / "integraciones/conectores/accesos.ejemplo.json").read_text(encoding="utf-8"), encoding="utf-8")
    f.BANDEJA.mkdir()
    f.lanzados = []
    real = f.subprocess.run

    def correr(orden, **k):
        if orden[0] in ("open", "osascript", "launchctl"):
            f.lanzados.append([str(x) for x in orden])
            return Orden(returncode=0, stdout="", stderr="")
        return real(orden, **k)
    monkeypatch.setattr(f.subprocess, "run", correr)
    yield f
    sys.modules.pop("finanzas_local", None)


def ciclo(f):
    from ciclo import un_ciclo
    return un_ciclo(f.CASO, date.today())


def test_solo_abre_las_plataformas_registradas(local):
    assert {u.split("/")[2] for u, _ in local.PLATAFORMAS.values()} == \
        {"www.chase.com", "www.lifemiles.com", "aadvantagebusiness.aa.com", "www.expedia.com"}
    local.entrar(Orden(plataforma="chase"))
    orden = local.lanzados[-1]
    assert orden[:3] == ["open", "-na", "Google Chrome"] and orden[-1] == "https://www.chase.com/"
    assert not any("remote-debugging" in x or "enable-automation" in x for x in orden)
    assert f"--user-data-dir={local.BASE / 'navegador'}" in orden
    preferencias = json.loads((local.BASE / "navegador/Default/Preferences").read_text(encoding="utf-8"))
    assert preferencias["download"]["default_directory"] == str(local.BANDEJA)


def test_modo_y_estado(local, capsys):
    local.estado(None)
    assert "Todavía no ha corrido" in capsys.readouterr().out
    local.modo(Orden(cual="copia"))
    assert ciclo(local)["escritos"] == 16
    local.estado(None)
    texto = capsys.readouterr().out
    assert "modo copia" in texto and "Escritos en la copia: 16" in texto and "no coinciden con el ERP" in texto


@pytest.mark.parametrize("cual", ["sombra", "copia"])
def test_decidir_en_los_dos_modos(local, cual):
    local.modo(Orden(cual=cual))
    cafe = next(p["id"] for p in ciclo(local)["pendientes"] if "LOCAL 9" in p["motivo"])
    local.decidir(Orden(proceso="t4", id=cafe, decision="confirmar", referencia="", motivo="son dos", quien="Daniel"))
    assert cafe not in [p["id"] for p in ciclo(local)["pendientes"] if p["proceso"] == "Categorización"]


def test_anotar_un_vuelo(local):
    vuelo = next(p["id"] for p in ciclo(local)["pendientes"] if p["proceso"] == "Millas" and "falta mirar" in p["motivo"])
    local.anotar(Orden(id=vuelo, cuenta="empresa", aparece="si", puntos="si"))
    assert "falta que Daniel confirme" in next(p["motivo"] for p in ciclo(local)["pendientes"] if p["proceso"] == "Millas" and p["id"] == vuelo)


def test_el_servicio_recoge_diez_minutos_antes_y_no_es_el_de_otro_hermes(local):
    politica = json.loads((local.CASO / "politica-ciclo.json").read_text(encoding="utf-8"))
    politica["disparador"]["horario"] = "5 0 * * *"
    (local.CASO / "politica-ciclo.json").write_text(json.dumps(politica), encoding="utf-8")
    fichas = local._fichas()
    assert fichas[".recoger"]["StartCalendarInterval"]["Minute"] == 55
    assert fichas[""]["RunAtLoad"] and local.SERVICIO.startswith("com.inflight.") and "hermes" not in local.SERVICIO
    politica["disparador"]["horario"] = "* * * * *"
    (local.CASO / "politica-ciclo.json").write_text(json.dumps(politica), encoding="utf-8")
    with pytest.raises(local.PoliticaIncompleta):
        local._fichas()


def test_el_aviso_no_trae_importes_ni_nombres_y_sale_una_vez(local):
    ciclo(local)
    local.avisar(None)
    local.avisar(None)
    (orden,) = local.lanzados
    assert orden[0] == "osascript" and "FICTICI" not in orden[2] and "$" not in orden[2]


def test_la_configuracion_para_el_asistente(local):
    local.asistente(None)
    dato = json.loads((local.BASE / "conexion-del-asistente.json").read_text(encoding="utf-8"))
    (servidor,) = dato["mcpServers"].values()
    assert servidor["args"][1] == str(local.REGISTRO)
