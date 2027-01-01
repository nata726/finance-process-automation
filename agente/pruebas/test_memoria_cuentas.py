"""El agente recuerda lo que ya se pidió: si una cuenta está al día no entra otra vez, y nada de Drive se toca. Datos inventados."""

import json
import time
from datetime import date
from pathlib import Path

import pytest
from playwright.sync_api import Error
from starlette.testclient import TestClient

from integraciones.cuentas import correr, memoria
from integraciones.cuentas.factura_pdf import leer_adobe
from integraciones.cuentas.novedades import pidiendo
from servicio.app import crear_app
from servicio.facturas import Facturas

CORREO = "an…@ejemplo.com"


@pytest.fixture
def entorno(tmp_path, monkeypatch):
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path / "facturas"))
    monkeypatch.setenv("FACTURAS_CUENTAS", "adobe:ana, adobe:beto")
    monkeypatch.setenv("AGENTE_CLAVE", "clave-inventada-de-prueba")
    for v in ("FACTURAS_SUBIR_URL", "FACTURAS_VISTA", "FACTURAS_PRACTICA"):
        monkeypatch.delenv(v, raising=False)
    monkeypatch.setattr(correr, "ventana", lambda texto: {"llavero": texto, "perfil": tmp_path, "puerto": 1})
    monkeypatch.setattr(memoria, "hoy", lambda: date(2026, 12, 31))
    return tmp_path


def factura(anotado, dia, correo=CORREO, en_drive=True):
    carpeta = correr.base() / "adobe"
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / f"{correo[:2]}-{dia}.pdf").write_bytes(f"%PDF inventado {correo} {dia}".encode())
    clave = f"{correo}|{dia}"
    anotado.guardar("adobe", correo, clave, {**leer_adobe(""), "fecha": dia, "numero": f"N{correo[:2]}{dia}"}, f"{correo[:2]}-{dia}.pdf")
    if en_drive:
        anotado.anotar_recibo("adobe", clave, "descargado", "r.pdf")
        anotado.anotar_entrega("adobe", clave, "factura", "https://drive.inventado/1")
        anotado.anotar_entrega("adobe", clave, "recibo", "https://drive.inventado/2")


def entro(anotado, texto="adobe:ana", correo=CORREO, estado="completado", alcance="completa"):
    _, corrida = anotado.empezar_corrida(texto)
    anotado.cerrar_corrida(corrida, estado=estado, cuenta=correo, nuevas=0, ya_estaban=2, alcance=alcance)


@pytest.fixture
def ana(entorno):
    anotado = correr.registro()
    for dia in ("2026-10-15", "2026-11-15", "2026-12-15"):
        factura(anotado, dia)
    entro(anotado)
    return anotado


def test_lo_que_ya_se_pidio_no_se_vuelve_a_buscar(ana, monkeypatch):
    monkeypatch.setattr(correr, "_una_cuenta", lambda *a, **k: pytest.fail("no debía entrar"))
    r = correr.correr("adobe:ana")
    assert r["estado"] == "completado" and r["nuevas"] == 0 and r["ya_estaban"] == 3
    assert "No se entró" in r["al_dia"] and "2026-12-15" in r["al_dia"] and "Drive" in r["al_dia"] and "2027-01-15" in r["al_dia"]
    assert "ejemplo.com" not in r["al_dia"] and "drive.inventado" not in r["al_dia"]
    assert any("No se entró" in n["mensaje"] and n["cuenta"] == "adobe:ana" for n in ana.novedades())  # también queda en la bitácora


def test_si_la_persona_insiste_si_entra(ana, monkeypatch):
    entradas = []
    monkeypatch.setattr(correr, "_una_cuenta", lambda texto, *a, **k: entradas.append(texto) or {"proveedor": texto, "estado": "completado", "nuevas": 0, "ya_estaban": 3})
    with pidiendo("chat", otra_vez=True):
        correr.correr("adobe:ana")
    assert entradas == ["adobe:ana"]


@pytest.mark.parametrize(("dia", "al_dia"), [(date(2027, 1, 14), True), (date(2027, 1, 15), False), (date(2027, 3, 1), False)])
def test_cuando_toca_la_factura_nueva_si_se_busca(ana, dia, al_dia):
    assert bool(memoria.al_dia(ana, "adobe:ana", correr.base() / "adobe", dia)) is al_dia


def test_no_se_da_por_guardado_lo_que_no_esta(entorno):
    anotado = correr.registro()
    mira = lambda: memoria.al_dia(anotado, "adobe:ana", correr.base() / "adobe", date(2026, 12, 31))  # noqa: E731
    assert mira() is None  # nunca se entró
    factura(anotado, "2026-12-15", en_drive=False)
    entro(anotado, estado="ventana_cerrada")
    assert mira() is None  # se entró, pero nunca terminó
    entro(anotado)
    assert "todavía no está en Drive" in mira()["mensaje"]
    next((correr.base() / "adobe").glob("*.pdf")).unlink()
    assert mira() is None  # se perdió el archivo y tampoco está en Drive


def test_si_la_ultima_revision_se_corto_o_solo_miro_unos_meses_hay_que_entrar(ana):
    mira = lambda: memoria.al_dia(ana, "adobe:ana", correr.base() / "adobe", date(2026, 12, 31))  # noqa: E731
    entro(ana, alcance="parcial", estado="lista_ilegible")
    assert mira()  # la entrega busca otra cosa: no cambia lo ya revisado
    entro(ana, estado="ventana_cerrada")
    assert mira() is None  # pudo quedar algo viejo sin bajar
    entro(ana, alcance="parcial")
    assert mira() is None
    entro(ana)
    assert mira()


def test_con_todas_solo_entra_a_la_que_le_falta(ana, monkeypatch):
    entradas = []
    monkeypatch.setattr(correr, "_una_cuenta", lambda texto, *a, **k: entradas.append(texto) or {"proveedor": texto, "estado": "completado", "nuevas": 1, "ya_estaban": 0})
    r = correr.correr("adobe:todas")
    assert entradas == ["adobe:beto"] and r["estado"] == "completado" and r["nuevas"] == 1
    assert [bool(c.get("al_dia")) for c in r["cuentas"]] == [True, False]


def esperar(facturas, trabajo):
    for _ in range(100):
        if (visto := facturas.ver(trabajo))["estado"] != "en_proceso":
            return visto
        time.sleep(0.02)
    raise AssertionError("no terminó")


def test_el_servicio_lo_dice_y_respeta_el_otra_vez(ana, tmp_path, monkeypatch):
    entradas = []
    monkeypatch.setattr(correr, "_una_cuenta", lambda texto, *a, **k: entradas.append(texto) or {"proveedor": texto, "estado": "completado", "nuevas": 0, "ya_estaban": 3})
    facturas = Facturas(tmp_path / "trabajos")
    visto = esperar(facturas, facturas.iniciar("adobe:ana", pidio="chat")["trabajo"])
    assert visto["estado"] == "completado" and "No se entró" in visto["mensaje"] and not entradas
    esperar(facturas, facturas.iniciar("adobe:ana", pidio="chat", otra_vez=True)["trabajo"])
    assert entradas == ["adobe:ana"]


def test_ver_cuentas_dice_cuales_ya_estan(ana, tmp_path):
    with TestClient(crear_app(tmp_path / "datos", "clave-inventada-de-prueba")) as web:
        visto = web.get("/cuentas", headers={"Authorization": "Bearer clave-inventada-de-prueba"}).json()
    assert [c["cuenta"] for c in visto["al_dia"]] == ["adobe:ana"] and "No se entró" not in visto["al_dia"][0]["mensaje"]


@pytest.mark.parametrize("texto", ["Target page has been closed", "BrowserContext.new_page: Protocol error (Target.createTarget): Failed to open a new tab"])
def test_si_cierran_la_ventana_al_abrir_se_dice_asi(entorno, monkeypatch, texto):
    class Navegador:
        def __enter__(self):
            return self

        def __exit__(self, *_):
            return False

        def __getattr__(self, _):
            raise Error(texto)
    monkeypatch.setattr(correr, "acceso_guardado", lambda _: ("ana@ejemplo.com", "x"))
    monkeypatch.setattr(correr, "abrir_ventana", lambda *_: True)
    monkeypatch.setattr(correr, "sync_playwright", Navegador)
    assert correr._entrar("adobe:ana", {"llavero": "x", "perfil": entorno, "puerto": 1}, correr.registro(), lambda: None, print)["estado"] == "ventana_cerrada"


def test_los_flujos_que_guardan_en_drive_solo_buscan_y_agregan():
    flujos = Path(__file__).resolve().parents[1] / "integraciones" / "n8n"
    vistos = 0
    for ruta in flujos.glob("*.json"):
        for nodo in json.loads(ruta.read_text(encoding="utf-8")).get("nodes", []):
            if nodo["type"].endswith(".googleDrive"):
                vistos += 1
                assert nodo["parameters"].get("operation", "upload") in {"search", "create", "upload", "download"}, (ruta.name, nodo["name"])
    assert vistos
