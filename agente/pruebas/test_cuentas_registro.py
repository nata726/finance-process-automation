"""El registro de facturas bajadas y el lector de una factura en PDF. Datos inventados, sin navegador."""

from datetime import date
from decimal import Decimal

from integraciones.cuentas.factura_pdf import leer_adobe
from integraciones.cuentas.registro import Registro

TEXTO = """Receptor de factura
PERSONA FICTICIA
INVOICE
Service Term: 23-NOV-2026 to 22-DEC-2026
Invoice Information
9990001234Número de factura
23-NOV-2026Fecha de la factura
AB00000000000CUSOrden de compra
USDCurrency
NET AMOUNT (USD)          10.00
GRAND TOTAL (USD) 10.70
"""


def test_lee_los_datos_de_una_factura():
    f = leer_adobe(TEXTO)
    assert f == {"numero": "9990001234", "fecha": date(2026, 11, 23), "desde": date(2026, 11, 23),
                 "hasta": date(2026, 12, 22), "pedido": "AB00000000000CUS", "moneda": "USD", "total": Decimal("10.70"),
                 "neto": Decimal("10.00"), "impuestos": None, "lineas": []}


def test_una_factura_que_no_se_entiende_dice_que_falta():
    f = leer_adobe("un texto cualquiera")
    assert f["numero"] is None and f["total"] is None


def test_guarda_una_factura_una_sola_vez(tmp_path):
    r = Registro(tmp_path / "facturas.sqlite")
    datos = leer_adobe(TEXTO)
    assert not r.tiene("adobe", "23 nov 2026|AB00000000000CUS")
    assert r.guardar("adobe", "ab…@ejemplo.com", "23 nov 2026|AB00000000000CUS", datos, "adobe-2026-11-23.pdf") is True
    assert r.guardar("adobe", "ab…@ejemplo.com", "23 nov 2026|AB00000000000CUS", datos, "adobe-2026-11-23.pdf") is False
    assert r.tiene("adobe", "23 nov 2026|AB00000000000CUS")


def test_lo_que_se_lista_para_el_agente_no_trae_importes(tmp_path):
    r = Registro(tmp_path / "facturas.sqlite")
    r.guardar("adobe", "ab…@ejemplo.com", "c1", leer_adobe(TEXTO), "a.pdf")
    lista = r.listar("adobe")
    assert lista == [{"proveedor": "adobe", "cuenta": "ab…@ejemplo.com", "fecha": "2026-11-23", "numero": "9990001234",
                      "desde": "2026-11-23", "hasta": "2026-12-22", "moneda": "USD", "archivo": "a.pdf", "enlace": None,
                      "lectura": None, "validacion": None, "motivo": None}]
    assert "10.70" not in str(lista)
    assert r.listar("adobe", con_importes=True)[0]["total"] == "10.70"


def test_revalidar_vuelve_a_leer_lo_ya_bajado_y_anota_si_cuadra(tmp_path):
    from fpdf import FPDF

    from integraciones.cuentas.correr import revalidar

    def pdf(lineas):
        doc = FPDF()
        doc.add_page()
        doc.set_font("Helvetica", size=10)
        for linea in lineas:
            doc.cell(0, 6, linea, new_x="LMARGIN", new_y="NEXT")
        return bytes(doc.output())
    buena = ("9990001234Numero de factura", "23-NOV-2026Fecha de la factura", "NET AMOUNT (USD) 10.00",
             "IMPUESTOS (VER LOS TIPOS) 0.70", "GRAND TOTAL (USD) 10.70")
    carpeta = tmp_path / "adobe"
    carpeta.mkdir()
    (carpeta / "a.pdf").write_bytes(pdf(buena))
    (carpeta / "b.pdf").write_bytes(pdf((*buena[:4], "GRAND TOTAL (USD) 10.10")))
    r = Registro(tmp_path / "facturas.sqlite")
    r.guardar("adobe", "ab…@ejemplo.com", "c1", {"numero": "1"}, "a.pdf")
    r.guardar("adobe", "ab…@ejemplo.com", "c2", {"numero": "2"}, "b.pdf")
    r.guardar("adobe", "ab…@ejemplo.com", "c3", {"numero": "3"}, "no-existe.pdf")
    assert revalidar("adobe", r, carpeta) == {"consistente": 1, "requiere_revision": 1, "sin_archivo": 1}
    assert {f["archivo"]: f["validacion"] for f in r.listar("adobe")} == {"a.pdf": "consistente", "b.pdf": "requiere_revision",
                                                                           "no-existe.pdf": None}
