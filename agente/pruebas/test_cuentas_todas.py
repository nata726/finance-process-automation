"""Todas las cuentas de un proveedor en un solo pedido: varias a la vez, y una sola subida a Drive al final.

Sin cuentas reales ni Llavero. La prueba con navegador usa portales inventados; las demás, funciones falsas.
"""

import os
import threading
import time
from datetime import date

import pytest
from starlette.testclient import TestClient
from test_cuentas_drive import CLAVE, n8n  # noqa: F401 - el n8n inventado que recibe las facturas

from integraciones.cuentas import correr
from integraciones.cuentas.factura_pdf import leer_adobe
from integraciones.cuentas.registro import Registro
from servicio.app import crear_app

CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}


@pytest.fixture
def entorno(tmp_path, monkeypatch):
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path / "facturas"))
    monkeypatch.setenv("FACTURAS_CUENTAS", "adobe:uno, adobe:dos, adobe:tres, adobe:cuatro, otro:x")
    monkeypatch.setenv("AGENTE_CLAVE", CLAVE)
    for variable in ("FACTURAS_SIMULTANEAS", "FACTURAS_SUBIR_URL", "FACTURAS_VISTA", "FACTURAS_PRACTICA"):
        monkeypatch.delenv(variable, raising=False)
    monkeypatch.setattr(correr, "ventana", lambda texto: {"llavero": texto, "perfil": tmp_path, "puerto": 1})
    return tmp_path


def _baja(texto, anotado, estado="completado"):
    """Una cuenta que baja una factura propia y la anota, como haría el agente."""
    nombre = texto.split(":")[1]
    if estado == "completado":
        (correr.base() / "adobe").mkdir(parents=True, exist_ok=True)
        (correr.base() / "adobe" / f"adobe-{nombre}.pdf").write_bytes(b"%PDF-1.4 inventado")
        anotado.guardar("adobe", f"{nombre[:2]}…@ejemplo.com", nombre, leer_adobe(""), f"adobe-{nombre}.pdf")
    return {"proveedor": texto, "estado": estado, "nuevas": int(estado == "completado"), "ya_estaban": 2}


def test_solo_entran_las_cuentas_de_la_lista_y_de_ese_proveedor(entorno, monkeypatch):
    assert correr.cuentas_de("adobe") == ["adobe:uno", "adobe:dos", "adobe:tres", "adobe:cuatro"]
    monkeypatch.setenv("FACTURAS_CUENTAS", "adobe:uno, adobe:uno, adobe:todas, adobe:../x, adobe")
    assert correr.cuentas_de("adobe") == ["adobe:uno", "adobe"]


def test_sin_lista_lo_dice_y_no_entra_a_ninguna(entorno, monkeypatch):
    monkeypatch.setenv("FACTURAS_CUENTAS", "")
    monkeypatch.setattr(correr, "_una_cuenta", lambda *a, **k: pytest.fail("no debía entrar"))
    assert correr.correr("adobe:todas")["estado"] == "sin_cuentas"


def test_van_varias_a_la_vez_pero_no_mas_del_limite(entorno, monkeypatch):
    dentro, tope, cerrojo = set(), [], threading.Lock()

    def cuenta(texto, propia, anotado, *_):
        with cerrojo:
            dentro.add(texto)
            tope.append(len(dentro))
        time.sleep(0.15)
        with cerrojo:
            dentro.discard(texto)
        return _baja(texto, anotado)
    monkeypatch.setattr(correr, "_una_cuenta", cuenta)
    monkeypatch.setenv("FACTURAS_SIMULTANEAS", "2")
    r = correr.correr("adobe:todas")
    assert max(tope) == 2 and r["estado"] == "completado"
    assert r["nuevas"] == 4 and r["ya_estaban"] == 8
    assert [c["cuenta"] for c in r["cuentas"]] == ["uno", "dos", "tres", "cuatro"]


def test_una_cuenta_que_falla_no_frena_a_las_demas_y_todo_sube_una_vez(entorno, monkeypatch, n8n):  # noqa: F811
    def cuenta(texto, propia, anotado, *_):
        if texto == "adobe:dos":
            return _baja(texto, anotado, "clave_rechazada")
        if texto == "adobe:tres":
            raise RuntimeError("detalle que no debe salir")
        return _baja(texto, anotado)
    monkeypatch.setattr(correr, "_una_cuenta", cuenta)
    monkeypatch.setenv("FACTURAS_SUBIR_URL", n8n["url"])
    r = correr.correr("adobe:todas")
    assert r["estado"] == "incompleto"
    assert {c["cuenta"]: c["estado"] for c in r["cuentas"]} == {
        "uno": "completado", "dos": "clave_rechazada", "tres": "fallo", "cuatro": "completado"}
    assert "detalle que no debe salir" not in str(r)
    assert r["drive"]["subidas"] == 2 and len(n8n["pedidos"]) == 2
    monkeypatch.setattr(correr, "_una_cuenta", lambda texto, propia, anotado, *_: {**_baja(texto, anotado), "nuevas": 0})
    assert correr.correr("adobe:todas")["drive"]["subidas"] == 2  # solo las dos cuentas que faltaban
    assert len(n8n["pedidos"]) == 4


def test_si_ninguna_termina_no_se_sube_nada(entorno, monkeypatch, n8n):  # noqa: F811
    monkeypatch.setattr(correr, "_una_cuenta", lambda texto, propia, anotado, *_: _baja(texto, anotado, "captcha"))
    monkeypatch.setenv("FACTURAS_SUBIR_URL", n8n["url"])
    r = correr.correr("adobe:todas")
    assert r["estado"] == "ninguna" and "drive" not in r and n8n["pedidos"] == []


def test_en_el_pedido_de_todas_no_se_busca_el_codigo_en_el_correo(entorno, monkeypatch):
    """Con varias cuentas a la vez, un código podría terminar en la cuenta equivocada: lo escribe la persona."""
    monkeypatch.setattr(correr, "_una_cuenta", lambda texto, propia, anotado, pedir_codigo, decir: (
        {**_baja(texto, anotado, "falta_codigo"), "codigo": pedir_codigo()}))
    correr.correr("adobe:todas", pedir_codigo=lambda: pytest.fail("no debía pedir el código"))


# --- En el servicio ---------------------------------------------------------------------------------------------------

def _servicio(tmp_path, resultado):
    return TestClient(crear_app(tmp_path / "agente", CLAVE, hoy=lambda: date(2026, 12, 30), lector_millas=object(),
                                correr_facturas=lambda *_: resultado,
                                registro_facturas=Registro(tmp_path / "facturas.sqlite")))


def _final(cliente):
    trabajo = cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "facturas", "proveedor": "adobe:todas"}).json()
    for _ in range(100):
        visto = cliente.get(f"/trabajos/{trabajo['trabajo']}", headers=CON_CLAVE).json()
        if visto["estado"] != "en_proceso":
            return visto
        time.sleep(0.05)
    pytest.fail("no terminó")


def test_el_servicio_dice_que_paso_con_cada_cuenta(tmp_path):
    cuentas = [{"cuenta": "uno", "estado": "completado", "nuevas": 1, "ya_estaban": 2},
               {"cuenta": "dos", "estado": "clave_rechazada", "nuevas": 0, "ya_estaban": 0}]
    cliente = _servicio(tmp_path, {"proveedor": "adobe:todas", "estado": "incompleto", "nuevas": 1, "ya_estaban": 2,
                                   "cuentas": cuentas, "drive": {"drive": "subidas", "subidas": 1, "pendientes": 0}})
    final = _final(cliente)
    assert final["estado"] == "incompleto"
    assert "1 de 2 cuentas" in final["mensaje"] and "dos" in final["mensaje"]
    assert final["resumen"]["cuentas"][0] == cuentas[0]
    assert "no aceptó la clave" in final["resumen"]["cuentas"][1]["motivo"]
    assert cliente.get("/trabajos?estado=incompleto", headers=CON_CLAVE).json()["facturas"]


def test_si_ninguna_cuenta_termina_el_trabajo_queda_detenido_con_los_motivos(tmp_path):
    cuentas = [{"cuenta": "uno", "estado": "captcha", "nuevas": 0, "ya_estaban": 0}]
    final = _final(_servicio(tmp_path, {"proveedor": "adobe:todas", "estado": "ninguna", "nuevas": 0, "ya_estaban": 0,
                                        "cuentas": cuentas}))
    assert final["estado"] == "detenido" and "comprobación de seguridad" in final["resumen"]["cuentas"][0]["motivo"]


# --- De punta a punta, con portales inventados ------------------------------------------------------------------------

@pytest.mark.skipif(os.environ.get("SIN_NAVEGADOR") == "1", reason="necesita un navegador")
def test_practica_tres_cuentas_inventadas_a_la_vez(tmp_path, monkeypatch, n8n):  # noqa: F811
    monkeypatch.setenv("FACTURAS_PRACTICA", "1")
    monkeypatch.setenv("FACTURAS_PRACTICA_OCULTA", "1")
    monkeypatch.setenv("FACTURAS_PRACTICA_BASE", str(tmp_path))
    monkeypatch.setenv("AGENTE_CLAVE", CLAVE)
    monkeypatch.setenv("FACTURAS_PRACTICA_SUBIR_URL", n8n["url"])
    assert correr.valido("practica:todas")
    r = correr.correr("practica:todas", decir=lambda _: None)
    assert {c["cuenta"]: c["estado"] for c in r["cuentas"]} == {
        "marketing": "completado", "diseno": "completado", "ventas": "clave_rechazada"}
    assert r["estado"] == "incompleto" and r["nuevas"] == 6 and r["drive"]["subidas"] == 6
    pdfs = list(tmp_path.rglob("*.pdf"))
    assert len(pdfs) == 6 and all(p.read_bytes().startswith(b"%PDF") for p in pdfs)
    assert len(n8n["pedidos"]) == 6


def test_practica_no_existe_fuera_de_practica(monkeypatch):
    monkeypatch.delenv("FACTURAS_PRACTICA", raising=False)
    assert not correr.valido("practica:todas")
