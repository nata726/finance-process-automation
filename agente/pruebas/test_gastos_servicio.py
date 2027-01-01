"""Los gastos del módulo en el servicio: reporte por tarjeta y mes sin importes, detalle exportado y cargos para el cruce."""

import csv
import shutil
from datetime import date
from pathlib import Path

from openpyxl import load_workbook
from starlette.testclient import TestClient

from integraciones.cuentas.registro import Registro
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


# --- Los recibos pendientes por titular, a hoy -------------------------------------------------------------------

def test_los_pendientes_por_titular_llegan_sin_nombres_y_dicen_cuantos_ya_tienen_recibo_bajado(tmp_path):
    r = abrir(tmp_path).get("/gastos/pendientes", headers=CON_CLAVE)
    cuerpo = r.json()
    assert cuerpo["estado"] == "listo" and cuerpo["archivo"] == "export.csv" and cuerpo["exportado"]
    assert cuerpo["total"] == {"titulares": 2, "sin_recibo": 4, "espera_cargo": 1, "con_recibo_bajado": 1}
    assert cuerpo["titulares"] == [
        {"titular": "Titular 1", "tarjetas": 1, "sin_recibo": 3, "con_recibo_bajado": 1, "espera_cargo": 0,
         "por_mes": {"2026-11": 1, "2026-12": 2}},
        {"titular": "Titular 2", "tarjetas": 1, "sin_recibo": 1, "con_recibo_bajado": 0, "espera_cargo": 1,
         "por_mes": {"2026-12": 1}}]
    assert cuerpo["por_mes"] == {"2026-11": 1, "2026-12": 3} and cuerpo["sin_titular"] == 0
    assert "Persona" not in r.text and "10.70" not in r.text and "importe" not in r.text and "ADOBE" not in r.text


def test_el_excel_de_pendientes_trae_el_resumen_por_titular_los_recibos_listos_y_el_detalle(tmp_path):
    r = abrir(tmp_path).post("/gastos/pendientes/exportar", headers=CON_CLAVE)
    cuerpo = r.json()
    assert {k: cuerpo[k] for k in ("estado", "titulares", "sin_recibo", "listos_para_subir")} == {
        "estado": "listo", "titulares": 2, "sin_recibo": 4, "listos_para_subir": 1}
    assert "Persona" not in r.text and "10.70" not in r.text
    libro = load_workbook(cuerpo["excel"])
    assert libro.sheetnames == ["Por titular", "Listos para subir", "Detalle"]
    resumen = [list(f) for f in libro["Por titular"].iter_rows(values_only=True)]
    assert resumen[0] == ["#", "Titular", "Tarjetas", "Sin recibo", "Con recibo ya bajado", "Espera cargo", "2026-11",
                          "2026-12"]
    assert resumen[1:] == [[1, "Persona Uno", "1111", 3, 1, 0, 1, 2], [2, "Persona Dos", "2222", 1, 0, 1, 0, 1],
                           [None, "Total", None, 4, 1, 1, 1, 3]]
    listos = [list(f) for f in libro["Listos para subir"].iter_rows(values_only=True)]
    assert listos[0][:4] == ["Titular", "Fecha del cargo", "Comercio", "Tarjeta"] and len(listos) == 2
    assert listos[1] == ["Persona Uno", "2026-11-24", "ADOBE *000-000-0000", "1111", "10.70", "USD", "adobe",
                         "aa…@ejemplo.com", "901", "2026-11-23", None]
    detalle = [list(f) for f in libro["Detalle"].iter_rows(values_only=True)]
    assert [f[0] for f in detalle[1:]] == ["Persona Uno"] * 3 + ["Persona Dos"] * 2
    assert [f[detalle[0].index("Qué falta")] for f in detalle[1:]] == ["recibo"] * 4 + ["cargo"]
    assert detalle[1][detalle[0].index("Recibo bajado")] == "emparejado"


def test_un_archivo_sin_la_columna_del_titular_lo_avisa_y_no_reparte_los_pendientes(tmp_path):
    cliente = abrir(tmp_path, con_exportacion=False)
    with open(tmp_path / "gastos" / "sin-persona.csv", "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows([["Date", "Expense", "Account", "Amount", "Status"],
                                 ["2026-12-01", "COMERCIO", "Banco ••1111", "-1.00", "Waiting for the receipt"]])
    cuerpo = cliente.get("/gastos/pendientes", headers=CON_CLAVE).json()
    assert cuerpo["total"]["titulares"] == 0 and cuerpo["sin_titular"] == 1 and "titular" in cuerpo["aviso"]


def test_los_pendientes_piden_la_clave_y_sin_exportacion_lo_dicen(tmp_path):
    assert abrir(tmp_path).get("/gastos/pendientes").status_code == 401
    (tmp_path / "otra").mkdir()
    vacio = abrir(tmp_path / "otra", con_exportacion=False)
    assert vacio.get("/gastos/pendientes", headers=CON_CLAVE).json()["estado"] == "sin_exportacion"
    assert vacio.post("/gastos/pendientes/exportar", headers=CON_CLAVE).json()["estado"] == "sin_exportacion"


def test_lo_repetido_y_los_estados_que_no_se_entienden_se_avisan_en_la_respuesta_y_en_el_excel(tmp_path):
    cliente = abrir(tmp_path, con_exportacion=False)
    fila = ["2026-12-01", "COMERCIO", "Banco ••1111", "Persona Uno", "-1.00"]
    with open(tmp_path / "gastos" / "repetidos.csv", "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows([["ID", "Date", "Expense", "Account", "Person", "Amount", "Status"],
                                 *[["x-1", *fila, "Waiting for the receipt"]] * 2, ["x-2", *fila, "Unmatched"]])
    esperado = {"repetidos": 1, "iguales_sin_id": 0, "ids_en_conflicto": 0, "otros_estados": 1}
    cuerpo = cliente.get("/gastos/pendientes", headers=CON_CLAVE).json()
    assert cuerpo["total"]["sin_recibo"] == 1 and {k: cuerpo[k] for k in esperado} == esperado
    reporte = cliente.get("/gastos/reporte", headers=CON_CLAVE, params=RANGO).json()
    assert {k: reporte[k] for k in esperado} == esperado
    archivo = cliente.post("/gastos/pendientes/exportar", headers=CON_CLAVE).json()
    avisos = [list(f) for f in load_workbook(archivo["excel"])["Avisos"].iter_rows(values_only=True)]
    assert [f[1] for f in avisos[1:]] == [1, 1]
