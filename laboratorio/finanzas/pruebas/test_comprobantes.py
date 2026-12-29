"""Comprobantes de pago y cobro que llegan por correo (Uber, Lyft, pagos, cobros), comparados con el ERP.

Todo es inventado: correos simulados y un ERP ficticio. El importe nunca sale hacia el agente.
"""

import sys
from datetime import date
from pathlib import Path

from starlette.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from servicio.app import crear_app  # noqa: E402
from servicio.comprobantes import leer_erp_ficticio  # noqa: E402

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}
DATOS = Path(__file__).resolve().parents[1] / "datos"
ERP = {"gastos": [{"referencia": "UB-7731", "importe": "-23.40"}, {"referencia": "PG-0099", "importe": "-500000"}],
       "ingresos": [{"referencia": "CB-2001", "importe": "1200.00"}]}

UBER = ("Gracias por viajar con nosotros.\nTotal: US$ 23,40\nReferencia: UB-7731\n")
LYFT = ("Your ride receipt\nTotal charged: $18.75\nRecibo: LY-5512\n")
COBRO = ("Recibiste un pago de un cliente.\nValor: USD 1,200.00\nReferencia: CB-2001\n")
SIN_IMPORTE = ("Tu viaje fue cancelado sin cargo.\nReferencia: UB-0001\n")


def _cliente(tmp_path, erp=lambda: ERP):
    return TestClient(crear_app(tmp_path, CLAVE, hoy=lambda: date(2026, 12, 18), lector_millas=object(),
                                avisar=lambda *_: None, avisos_permitidos=(), leer_erp=erp))


def _enviar(cliente, texto, remitente, mensaje_id):
    return cliente.post("/comprobantes", headers=CON_CLAVE, json={
        "mensaje_id": mensaje_id, "remitente": remitente, "fecha": "2026-12-15T08:00:00Z", "texto": texto})


def test_un_recibo_de_uber_que_ya_esta_en_el_erp(tmp_path):
    r = _enviar(_cliente(tmp_path), UBER, "Uber Receipts <noreply@uber.com>", "g-uber").json()
    assert (r["proveedor"], r["tipo"], r["referencia"], r["importe"], r["moneda"], r["estado"]) == (
        "uber", "pago", "UB-7731", "23.40", "USD", "en_erp")


def test_un_recibo_de_lyft_que_falta_en_el_erp(tmp_path):
    r = _enviar(_cliente(tmp_path), LYFT, "Lyft <no-reply@lyftmail.com>", "g-lyft").json()
    assert (r["proveedor"], r["importe"], r["estado"]) == ("lyft", "18.75", "falta_en_erp")


def test_un_cobro_se_compara_con_los_ingresos(tmp_path):
    r = _enviar(_cliente(tmp_path), COBRO, "pagos@banco-ejemplo.com", "g-cobro").json()
    assert (r["tipo"], r["importe"], r["estado"]) == ("cobro", "1200.00", "en_erp")


def test_sin_importe_queda_por_revisar_con_su_motivo(tmp_path):
    r = _enviar(_cliente(tmp_path), SIN_IMPORTE, "noreply@uber.com", "g-x").json()
    assert r["estado"] == "por_revisar" and "importe" in r["motivo"]


def test_el_mismo_correo_no_se_registra_dos_veces(tmp_path):
    cliente = _cliente(tmp_path)
    _enviar(cliente, UBER, "noreply@uber.com", "g-uber")
    assert _enviar(cliente, UBER, "noreply@uber.com", "g-uber").json()["repetido"] is True
    assert len(cliente.get("/comprobantes", headers=CON_CLAVE).json()["comprobantes"]) == 1


def test_sin_erp_queda_sin_comparar(tmp_path):
    def caido():
        raise OSError("sin conexión")
    r = _enviar(_cliente(tmp_path, erp=caido), LYFT, "no-reply@lyftmail.com", "g-lyft").json()
    assert r["estado"] == "sin_erp"


def test_se_listan_por_estado_y_piden_la_clave(tmp_path):
    cliente = _cliente(tmp_path)
    _enviar(cliente, UBER, "noreply@uber.com", "g1")
    _enviar(cliente, LYFT, "no-reply@lyftmail.com", "g2")
    faltan = cliente.get("/comprobantes?estado=falta_en_erp", headers=CON_CLAVE).json()["comprobantes"]
    assert [c["proveedor"] for c in faltan] == ["lyft"]
    assert cliente.get("/comprobantes").status_code == 401
    assert cliente.post("/comprobantes", json={}).status_code == 401


def test_el_erp_ficticio_se_lee_por_mcp_de_solo_lectura():
    erp = leer_erp_ficticio(DATOS / "erp-ficticio-comprobantes.json")
    assert {"gastos", "ingresos"} <= set(erp) and erp["gastos"]
