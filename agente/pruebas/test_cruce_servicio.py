"""El cruce en el servicio: se consulta sin importes, lo confirma una persona y se exporta para el Project Manager."""

import csv
import json
from datetime import date
from pathlib import Path

from openpyxl import load_workbook
from starlette.testclient import TestClient

from integraciones.cuentas.registro import Registro
from servicio.app import crear_app
from servicio.cruce import leer_cargos_ficticios

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}
A, B = "aa…@ejemplo.com", "bb…@ejemplo.com"
CARGOS = [{"id": "g1", "fecha": "2026-11-24", "comercio": "ADOBE *000", "tarjeta": "40001111", "importe": "-10.70", "moneda": "USD"},
          {"id": "g2", "fecha": "2026-12-12", "comercio": "ADOBE *000", "tarjeta": "40001111", "importe": "-10.70", "moneda": "USD"},
          {"id": "g3", "fecha": "2026-12-01", "comercio": "ADOBE *000", "tarjeta": "40001111", "importe": "-4.20", "moneda": "USD"}]


def abrir(tmp_path, leer_cargos=lambda: CARGOS):
    registro = Registro(tmp_path / "facturas.sqlite")
    registro.guardar("adobe", A, "c-901", {"fecha": date(2026, 11, 23), "numero": "901", "moneda": "USD", "total": "10.70"}, "a.pdf")
    registro.guardar("adobe", B, "c-902", {"fecha": date(2026, 12, 11), "numero": "902", "moneda": "USD", "total": "10.70"}, "b.pdf")
    cliente = TestClient(crear_app(tmp_path / "agente", CLAVE, hoy=lambda: date(2026, 12, 21), lector_millas=object(),
                                   registro_facturas=registro, leer_cargos=leer_cargos, carpeta_cruce=tmp_path / "cruce"))
    return cliente, registro


def test_el_cruce_dice_de_que_cuenta_es_cada_cargo_sin_importes(tmp_path):
    cliente, _ = abrir(tmp_path)
    r = cliente.get("/cruce", headers=CON_CLAVE, params={"proveedor": "adobe"})
    cuerpo = r.json()
    por_cargo = {f["cargo"]: f for f in cuerpo["filas"]}
    assert (por_cargo["g1"]["estado"], por_cargo["g1"]["cuenta"]) == ("emparejado", A)
    assert (por_cargo["g2"]["estado"], por_cargo["g2"]["cuenta"]) == ("emparejado", B)
    assert por_cargo["g3"]["estado"] == "sin_factura"
    assert cuerpo["resumen"] == {"emparejado": 2, "sin_factura": 1}
    assert por_cargo["g1"]["tarjeta"] == "••1111"
    assert "10.70" not in r.text and "4.20" not in r.text and "importe" not in r.text and "40001111" not in r.text


def test_consultar_no_anota_nada_y_confirmar_anota_y_aprende_una_vez(tmp_path):
    cliente, registro = abrir(tmp_path)
    visto = {"proveedor": "adobe", "huella": cliente.get("/cruce", headers=CON_CLAVE, params={"proveedor": "adobe"}).json()["huella"]}
    assert registro.conocidas("adobe") == []
    r = cliente.post("/cruce/confirmar", headers=CON_CLAVE, json=visto).json()
    assert r["confirmados"] == 2
    otra = cliente.post("/cruce/confirmar", headers=CON_CLAVE, json=visto).json()
    assert (otra["confirmados"], otra["ya_confirmados"], otra["cambiaron"]) == (0, 2, 0)
    assert registro.conocidas("adobe") == [{"cuenta": A, "tarjeta": "1111", "dia": 24, "veces": 1},
                                           {"cuenta": B, "tarjeta": "1111", "dia": 12, "veces": 1}]
    despues = {f["cargo"]: f for f in cliente.get("/cruce", headers=CON_CLAVE, params={"proveedor": "adobe"}).json()["filas"]}
    assert despues["g1"]["estado"] == "emparejado"


def test_la_exportacion_si_lleva_importes_y_la_respuesta_no(tmp_path):
    cliente, _ = abrir(tmp_path)
    r = cliente.post("/cruce/exportar", headers=CON_CLAVE, json={"proveedor": "adobe"})
    cuerpo = r.json()
    assert cuerpo["filas"] == 3 and "10.70" not in r.text
    with open(cuerpo["csv"], encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    assert filas[0]["importe"] == "10.70" and filas[0]["cuenta"] == A and filas[0]["estado"] == "emparejado"
    hoja = load_workbook(cuerpo["excel"]).active
    titulos = [c.value for c in hoja[1]]
    assert hoja.cell(row=2, column=titulos.index("numero") + 1).value == "901"
    assert Path(cuerpo["csv"]).parent == tmp_path / "cruce"


def test_si_el_modulo_de_gastos_no_responde_lo_dice_sin_inventar(tmp_path):
    def caido():
        raise OSError("sin conexión")
    cliente, _ = abrir(tmp_path, caido)
    cuerpo = cliente.get("/cruce", headers=CON_CLAVE, params={"proveedor": "adobe"}).json()
    assert cuerpo["estado"] == "sin_erp" and cuerpo["filas"] == []


def test_pide_la_clave_y_un_proveedor_conocido(tmp_path):
    cliente, _ = abrir(tmp_path)
    assert cliente.get("/cruce", params={"proveedor": "adobe"}).status_code == 401
    assert cliente.get("/cruce", headers=CON_CLAVE, params={"proveedor": "otro"}).status_code == 422


def test_los_cargos_ficticios_llegan_por_el_cliente_de_solo_lectura_y_solo_los_que_esperan_recibo():
    ruta = Path(__file__).resolve().parents[1] / "datos" / "erp-ficticio-cargos.json"
    cargos = leer_cargos_ficticios(ruta)
    todos = json.loads(ruta.read_text(encoding="utf-8"))["gastos"]
    assert {c["id"] for c in cargos} == {c["id"] for c in todos if c["recibo"] == "falta"}
    assert not ruta.with_suffix(".escrito").exists()


def test_un_vinculo_con_la_huella_antigua_se_avisa_y_no_se_borra(tmp_path):
    cliente, registro = abrir(tmp_path)
    registro.anotar_cruce("adobe", "c-901", "fila-0123456789ab", "1111", 24)  # dependía del número de fila
    cuerpo = cliente.get("/cruce", headers=CON_CLAVE, params={"proveedor": "adobe"}).json()
    assert cuerpo["vinculos_antiguos"] == 1 and {f["cargo"]: f["estado"] for f in cuerpo["filas"]}["g1"] != "emparejado"
    assert {f["clave"]: f["cargo"] for f in registro.para_cruce("adobe")}["c-901"] == "fila-0123456789ab"
