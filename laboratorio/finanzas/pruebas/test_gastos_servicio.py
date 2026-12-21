"""Los gastos del módulo en el servicio: reporte por tarjeta y mes sin importes, detalle exportado y cargos para el cruce."""

import csv
import shutil
from datetime import date
from pathlib import Path

from starlette.testclient import TestClient

from cuentas.registro import Registro
from servicio.app import crear_app

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}
FICTICIO = Path(__file__).resolve().parents[1] / "datos" / "gastos-ficticios.csv"
RANGO = {"desde": "2026-11-01", "hasta": "2026-12-31"}


def abrir(tmp_path, con_exportacion=True):
    carpeta = tmp_path / "gastos"
    carpeta.mkdir()
    if con_exportacion:
        shutil.copy(FICTICIO, carpeta / "export.csv")
    registro = Registro(tmp_path / "facturas.sqlite")
    registro.guardar("adobe", "aa…@ejemplo.com", "c-901", {"fecha": date(2026, 11, 23), "numero": "901", "moneda": "USD",
                                                             "total": "10.70"}, "a.pdf")
    return TestClient(crear_app(tmp_path / "agente", CLAVE, hoy=lambda: date(2026, 12, 21), lector_millas=object(),
                                registro_facturas=registro, gastos_csv=carpeta, carpeta_cruce=tmp_path / "salida"))


def test_el_reporte_de_dos_meses_cuenta_por_tarjeta_y_dice_que_empareja_el_cruce(tmp_path):
    r = abrir(tmp_path).get("/gastos/reporte", headers=CON_CLAVE, params=RANGO)
    cuerpo = r.json()
    assert cuerpo["estado"] == "listo" and cuerpo["archivo"] == "export.csv" and cuerpo["ilegibles"] == 1
    assert cuerpo["total"]["gastos"] == 7 and cuerpo["total"]["sin_recibo"] == 4 and cuerpo["total"]["sin_po"] == 4
    assert len(cuerpo["por_tarjeta_y_mes"]) == 4
    assert cuerpo["cruce"] == {"adobe": {"emparejado": 1, "sin_factura": 2}}
    assert "10.70" not in r.text and "Persona" not in r.text and "importe" not in r.text


def test_el_cruce_toma_los_cargos_sin_recibo_de_la_exportacion(tmp_path):
    filas = abrir(tmp_path).get("/cruce", headers=CON_CLAVE, params={"proveedor": "adobe"}).json()["filas"]
    por_cargo = {f["cargo"]: f for f in filas if f["tipo"] == "cargo"}
    assert set(por_cargo) == {"x-002", "x-004", "x-007"}
    assert (por_cargo["x-002"]["estado"], por_cargo["x-002"]["numero"]) == ("emparejado", "901")


def test_sin_exportacion_lo_dice_y_explica_que_hacer(tmp_path):
    cuerpo = abrir(tmp_path, con_exportacion=False).get("/gastos/reporte", headers=CON_CLAVE, params=RANGO).json()
    assert cuerpo["estado"] == "sin_exportacion" and "Export CSV" in cuerpo["mensaje"]


def test_el_detalle_exportado_lleva_importes_y_la_respuesta_no(tmp_path):
    r = abrir(tmp_path).post("/gastos/reporte/exportar", headers=CON_CLAVE, json=RANGO)
    cuerpo = r.json()
    assert cuerpo["filas"] == 8 and "10.70" not in r.text and "Persona" not in r.text
    with open(cuerpo["csv"], encoding="utf-8-sig", newline="") as f:
        filas = {x["id"]: x for x in csv.DictReader(f)}
    assert filas["x-002"]["importe"] == "10.70" and filas["x-002"]["persona"] == "Persona Uno"
    assert (filas["x-002"]["cruce"], filas["x-002"]["factura"], filas["x-002"]["cuenta_proveedor"]) == (
        "emparejado", "901", "aa…@ejemplo.com")
    assert filas["x-001"]["falta"] == "" and filas["x-005"]["falta"] == "recibo, categoría, PO"
    assert Path(cuerpo["excel"]).exists()


def test_pide_la_clave_y_fechas_validas(tmp_path):
    cliente = abrir(tmp_path)
    assert cliente.get("/gastos/reporte", params=RANGO).status_code == 401
    assert cliente.get("/gastos/reporte", headers=CON_CLAVE, params={"desde": "ayer", "hasta": "hoy"}).status_code == 422
    assert cliente.get("/gastos/reporte", headers=CON_CLAVE, params={"desde": "2026-12-31", "hasta": "2026-11-01"}).status_code == 422
