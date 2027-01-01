"""El trabajo «obtener facturas» en el servicio: se pide, corre aparte, puede esperar un código y deja el resultado.

El navegador se reemplaza por una función falsa. El código nunca queda guardado ni sale en las respuestas.
"""

import json
import time
from datetime import date

import pytest
from starlette.testclient import TestClient

from integraciones.cuentas.factura_pdf import leer_adobe
from integraciones.cuentas.registro import Registro
from servicio.app import crear_app

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}
BAJADA = {"proveedor": "adobe", "estado": "completado", "nuevas": 2, "ya_estaban": 30, "pantallas": ["dentro"],
          "facturas": [{"fecha": "2026-11-23", "numero": "9990000003", "archivo": "adobe-2026-11-23-9990000003.pdf"}],
          "drive": {"drive": "subidas", "subidas": 2, "pendientes": 0}}


def abrir(tmp_path, correr):
    return TestClient(crear_app(tmp_path / "agente", CLAVE, hoy=lambda: date(2026, 12, 21), lector_millas=object(),
                                correr_facturas=correr, registro_facturas=Registro(tmp_path / "facturas.sqlite")))


def pedir(cliente, proveedor="adobe"):
    return cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "facturas", "proveedor": proveedor})


def esperar(cliente, trabajo, estados, segundos=5):
    fin = time.monotonic() + segundos
    while time.monotonic() < fin:
        visto = cliente.get(f"/trabajos/{trabajo}", headers=CON_CLAVE).json()
        if visto["estado"] in estados:
            return visto
        time.sleep(0.05)
    pytest.fail(f"no llegó a {estados}: {visto}")


def test_pide_las_facturas_y_queda_el_resultado(tmp_path):
    cliente = abrir(tmp_path, lambda proveedor, pedir_codigo: BAJADA)
    inicio = pedir(cliente).json()
    assert inicio["estado"] == "en_proceso" and inicio["trabajo"].startswith("f-")
    final = esperar(cliente, inicio["trabajo"], {"completado"})
    assert final["resumen"] == {"nuevas": 2, "ya_estaban": 30, "drive": "subidas", "subidas": 2}
    assert "2 facturas nuevas" in final["mensaje"]


def test_un_proveedor_que_no_existe_se_rechaza(tmp_path):
    cliente = abrir(tmp_path, lambda *_: BAJADA)
    assert pedir(cliente, "otro").status_code == 422


def test_espera_el_codigo_y_sigue_cuando_llega(tmp_path):
    recibidos = []

    def correr(proveedor, pedir_codigo):
        for _ in range(100):
            codigo = pedir_codigo()
            if codigo:
                recibidos.append(codigo)
                return BAJADA
            time.sleep(0.05)
        return {**BAJADA, "estado": "falta_codigo", "nuevas": 0}

    cliente = abrir(tmp_path, correr)
    trabajo = pedir(cliente).json()["trabajo"]
    esperando = esperar(cliente, trabajo, {"esperando_codigo"})
    assert "código" in esperando["mensaje"]
    r = cliente.post(f"/trabajos/{trabajo}/codigo", headers=CON_CLAVE, json={"codigo": "246810"})
    assert r.status_code == 200
    final = esperar(cliente, trabajo, {"completado"})
    assert recibidos == ["246810"]
    todo = json.dumps(final) + json.dumps(cliente.get("/trabajos", headers=CON_CLAVE).json())
    assert "246810" not in todo
    for archivo in (tmp_path / "agente").rglob("*.sqlite"):
        assert b"246810" not in archivo.read_bytes()


def test_un_codigo_solo_se_acepta_si_el_trabajo_lo_espera_y_son_digitos(tmp_path):
    cliente = abrir(tmp_path, lambda *_: BAJADA)
    trabajo = pedir(cliente).json()["trabajo"]
    esperar(cliente, trabajo, {"completado"})
    assert cliente.post(f"/trabajos/{trabajo}/codigo", headers=CON_CLAVE, json={"codigo": "246810"}).status_code == 409
    assert cliente.post("/trabajos/f-noexiste/codigo", headers=CON_CLAVE, json={"codigo": "246810"}).status_code == 404
    assert cliente.post(f"/trabajos/{trabajo}/codigo", headers=CON_CLAVE, json={"codigo": "abc"}).status_code == 422
    assert cliente.post(f"/trabajos/{trabajo}/codigo", json={"codigo": "246810"}).status_code == 401


def test_solo_un_trabajo_de_facturas_a_la_vez(tmp_path):
    def lento(proveedor, pedir_codigo):
        time.sleep(0.5)
        return BAJADA
    cliente = abrir(tmp_path, lento)
    primero = pedir(cliente).json()
    segundo = pedir(cliente)
    assert segundo.status_code == 409 and segundo.json()["estado"] == "espera_turno"
    esperar(cliente, primero["trabajo"], {"completado"})


@pytest.mark.parametrize(("del_agente", "estado"), [("captcha", "bloqueado"), ("clave_rechazada", "detenido"),
                                                    ("falta_codigo", "detenido"), ("ventana_cerrada", "detenido")])
def test_lo_que_no_termina_bien_queda_con_su_motivo(tmp_path, del_agente, estado):
    cliente = abrir(tmp_path, lambda *_: {"proveedor": "adobe", "estado": del_agente, "nuevas": 0, "ya_estaban": 0})
    final = esperar(cliente, pedir(cliente).json()["trabajo"], {estado})
    assert final["mensaje"]


def test_si_el_agente_falla_el_trabajo_no_queda_colgado(tmp_path):
    def roto(proveedor, pedir_codigo):
        raise RuntimeError("se cayó el navegador")
    cliente = abrir(tmp_path, roto)
    final = esperar(cliente, pedir(cliente).json()["trabajo"], {"detenido"})
    assert "falló" in final["mensaje"]


def test_las_facturas_bajadas_se_ven_sin_importes(tmp_path):
    cliente = abrir(tmp_path, lambda *_: BAJADA)
    texto = ("9990000003Número de factura\n23-NOV-2026Fecha de la factura\nGRAND TOTAL (USD) 10.70\n")
    Registro(tmp_path / "facturas.sqlite").guardar("adobe", "ab…@ejemplo.com", "c1", leer_adobe(texto), "a.pdf")
    r = cliente.get("/facturas", headers=CON_CLAVE, params={"proveedor": "adobe"}).json()
    assert r["total"] == 1 and r["facturas"][0]["numero"] == "9990000003"
    assert "10.70" not in json.dumps(r)


def test_acepta_otra_cuenta_del_mismo_proveedor_y_rechaza_nombres_raros(tmp_path):
    vistos = []
    cliente = abrir(tmp_path, lambda proveedor, pedir_codigo: vistos.append(proveedor) or BAJADA)
    trabajo = pedir(cliente, "adobe:teamadmin").json()["trabajo"]
    esperar(cliente, trabajo, {"completado"})
    assert vistos == ["adobe:teamadmin"]
    assert pedir(cliente, "adobe:../x").status_code == 422


# --- El código por correo: el servicio avisa a n8n cuando el sitio lo pide ---------------------------------------

def _pide_codigo(simulado=None):
    def correr(proveedor, pedir_codigo):
        for _ in range(100):
            if pedir_codigo(simulado=simulado) if simulado else pedir_codigo():
                return BAJADA
            time.sleep(0.05)
        return {**BAJADA, "estado": "falta_codigo"}
    return correr


def abrir_con_aviso(tmp_path, correr, avisar):
    return TestClient(crear_app(tmp_path / "agente", CLAVE, hoy=lambda: date(2026, 12, 21), lector_millas=object(),
                                correr_facturas=correr, registro_facturas=Registro(tmp_path / "facturas.sqlite"),
                                pedir_codigo_a=avisar))


def test_cuando_el_sitio_pide_codigo_avisa_una_sola_vez_y_sin_el_codigo(tmp_path):
    avisos = []
    cliente = abrir_con_aviso(tmp_path, _pide_codigo(), avisos.append)
    trabajo = pedir(cliente).json()["trabajo"]
    esperar(cliente, trabajo, {"esperando_codigo"})
    time.sleep(0.3)
    assert len(avisos) == 1
    assert avisos[0]["trabajo"] == trabajo and avisos[0]["proveedor"] == "adobe" and avisos[0]["desde"]
    assert "codigo_simulado" not in avisos[0]
    cliente.post(f"/trabajos/{trabajo}/codigo", headers=CON_CLAVE, json={"codigo": "246810"})
    esperar(cliente, trabajo, {"completado"})


def test_en_la_simulacion_el_aviso_lleva_el_codigo_que_mandaria_el_portal(tmp_path):
    avisos = []
    cliente = abrir_con_aviso(tmp_path, _pide_codigo(simulado="135790"), avisos.append)
    trabajo = pedir(cliente).json()["trabajo"]
    esperar(cliente, trabajo, {"esperando_codigo"})
    time.sleep(0.2)
    assert avisos[0]["codigo_simulado"] == "135790"
    assert "135790" not in json.dumps(cliente.get(f"/trabajos/{trabajo}", headers=CON_CLAVE).json())
    cliente.post(f"/trabajos/{trabajo}/codigo", headers=CON_CLAVE, json={"codigo": "135790"})
    esperar(cliente, trabajo, {"completado"})


def test_si_el_aviso_falla_el_trabajo_sigue_esperando_el_codigo(tmp_path):
    def roto(_):
        raise OSError("n8n no responde")
    cliente = abrir_con_aviso(tmp_path, _pide_codigo(), roto)
    trabajo = pedir(cliente).json()["trabajo"]
    esperar(cliente, trabajo, {"esperando_codigo"})
    assert cliente.post(f"/trabajos/{trabajo}/codigo", headers=CON_CLAVE, json={"codigo": "246810"}).status_code == 200
    esperar(cliente, trabajo, {"completado"})


def test_el_portal_de_practica_solo_se_acepta_si_esta_encendido(tmp_path, monkeypatch):
    cliente = abrir(tmp_path, lambda *_: BAJADA)
    monkeypatch.delenv("FACTURAS_PRACTICA", raising=False)
    assert pedir(cliente, "practica").status_code == 422
    monkeypatch.setenv("FACTURAS_PRACTICA", "1")
    assert pedir(cliente, "practica").status_code == 200
