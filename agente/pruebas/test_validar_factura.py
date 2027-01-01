"""La validación de una factura leída: las sumas y las fechas deben cuadrar antes de confiar en ella. Datos inventados.

Sirve para lo leído del texto y, sobre todo, para lo leído con OCR, que puede confundir un dígito.
"""

from datetime import date
from decimal import Decimal

from validar_factura import validar

from integraciones.cuentas.factura_pdf import leer_adobe

SIN_DESCUENTO = """Receptor de factura
PERSONA FICTICIA
INVOICE
Service Term: 23-NOV-2026 to 22-DEC-2026
SKU PRODUCT DESCRIPTION QTY UOM UNIT PRICE EXT PRICE TAX RATE TAXES TOTAL
65000001 Plan de práctica 2 EA 5.00 10.00 7.00% 0.70 10.70
9990001234Número de factura
23-NOV-2026Fecha de la factura
AB00000000000CUSOrden de compra
NET AMOUNT (USD)          10.00
IMPUESTOS (VER LOS TIPOS)           0.70
GRAND TOTAL (USD) 10.70
"""
CON_DESCUENTO = SIN_DESCUENTO.replace(
    "SKU PRODUCT DESCRIPTION QTY UOM UNIT PRICE EXT PRICE", "SKU PRODUCT DESCRIPTION QTY UOM UNIT PRICE TOTAL DISCOUNT AMT/UNIT EXT PRICE"
).replace("2 EA 5.00 10.00 7.00% 0.70 10.70", "1 EA 12.00 (2.00) 10.00 7.00% 0.70 10.70")
# Como lo entrega un OCR: primero la etiqueta y después el valor, y la tabla en celdas.
DE_OCR = """Invoice Information
Número de factura 9990001234
Fecha de la factura 23-NOV-2026
Orden de compra AB00000000000CUS
Service Term: 23-NOV-2026 to 22-DEC-2026
| 65000001 | Plan de práctica | 2 EA | 5.00 | 10.00 | 7.00% | 0.70 | 10.70 |
NET AMOUNT (USD) 10.00
IMPUESTOS (VER LOS TIPOS) 0.70
GRAND TOTAL (USD) 10.70
"""


def test_el_lector_trae_el_neto_los_impuestos_y_las_lineas():
    f = leer_adobe(SIN_DESCUENTO)
    assert (f["neto"], f["impuestos"], f["total"]) == (Decimal("10.00"), Decimal("0.70"), Decimal("10.70"))
    assert f["lineas"] == [{"descripcion": "Plan de práctica", "cantidad": Decimal("2.00"), "precio": Decimal("5.00"),
                            "descuento": None, "neto": Decimal("10.00"), "impuestos": Decimal("0.70"),
                            "total": Decimal("10.70")}]


def test_una_factura_que_cuadra_es_consistente_con_y_sin_descuento():
    assert validar(leer_adobe(SIN_DESCUENTO)) == {"estado": "consistente", "motivos": []}
    con = leer_adobe(CON_DESCUENTO)
    assert con["lineas"][0]["descuento"] == Decimal("2.00")
    assert validar(con)["estado"] == "consistente"


def test_el_texto_que_entrega_un_ocr_se_lee_con_las_mismas_reglas():
    f = leer_adobe(DE_OCR)
    assert (f["numero"], f["fecha"], f["pedido"]) == ("9990001234", date(2026, 11, 23), "AB00000000000CUS")
    assert f["lineas"][0]["total"] == Decimal("10.70") and validar(f)["estado"] == "consistente"


def test_un_digito_mal_leido_en_la_linea_se_detecta():
    f = leer_adobe(DE_OCR.replace("| 0.70 | 10.70 |", "| 0.70 | 16.70 |"))
    v = validar(f)
    assert v["estado"] == "requiere_revision" and any("línea" in m for m in v["motivos"])
    assert not any(c.isdigit() for m in v["motivos"] for c in m.replace("línea 1", ""))  # los motivos no llevan importes


def test_un_total_que_no_es_la_suma_se_detecta():
    v = validar(leer_adobe(SIN_DESCUENTO.replace("GRAND TOTAL (USD) 10.70", "GRAND TOTAL (USD) 10.10")))
    assert v["estado"] == "requiere_revision" and any("total" in m for m in v["motivos"])


def test_las_lineas_que_no_suman_el_neto_se_detectan():
    v = validar(leer_adobe(SIN_DESCUENTO.replace("NET AMOUNT (USD)          10.00", "NET AMOUNT (USD)          11.00")
                           .replace("GRAND TOTAL (USD) 10.70", "GRAND TOTAL (USD) 11.70")))
    assert v["estado"] == "requiere_revision" and any("neto" in m for m in v["motivos"])


def test_fechas_incoherentes_o_datos_que_faltan_piden_revision():
    al_reves = validar(leer_adobe(SIN_DESCUENTO.replace("23-NOV-2026 to 22-DEC-2026", "23-DEC-2026 to 22-NOV-2026")))
    assert al_reves["estado"] == "requiere_revision" and any("periodo" in m for m in al_reves["motivos"])
    vacia = validar(leer_adobe("un texto cualquiera"))
    assert vacia["estado"] == "requiere_revision" and any("Falta" in m for m in vacia["motivos"])


def test_sin_lineas_ni_neto_solo_puede_decir_que_no_se_pudo_comprobar():
    solo_total = "9990001234Número de factura\n23-NOV-2026Fecha de la factura\nGRAND TOTAL (USD) 10.70\n"
    v = validar(leer_adobe(solo_total))
    assert v["estado"] == "requiere_revision" and any("comprobar" in m for m in v["motivos"])


def test_el_ocr_que_junta_todo_en_un_renglon_tambien_se_lee():
    corrido = ("INVOICE Invoice Information Numero de factura 9990001234 Fecha de la factura 23-NOV-2026 Orden de compra "
               "AB00000000000CUS Service Term: 23-NOV-2026 to 22-DEC-2026\n\nSKU PRODUCT DESCRIPTION QTY UOM UNIT PRICE "
               "EXT PRICE TAX RATE TAXES TOTAL 65000001 Plan de practica 2 EA 5.00 10.00 7.00% 0.70 10.70 NET AMOUNT (USD) "
               "10.00 IMPUESTOS (VER LOS TIPOS) 0.70 GRAND TOTAL (USD) 10.70")
    f = leer_adobe(corrido)
    assert (f["numero"], f["pedido"], f["total"]) == ("9990001234", "AB00000000000CUS", Decimal("10.70"))
    assert f["lineas"][0]["descripcion"] == "Plan de practica" and f["lineas"][0]["neto"] == Decimal("10.00")
    assert validar(f)["estado"] == "consistente"


def test_si_el_ocr_separa_el_pedido_de_su_etiqueta_se_reconoce_por_su_forma_y_no_toma_otro_texto():
    mezclado = ("Número de factura 9990001234\n\nFecha de la factura 23-NOV-2026\n\nCondiciones de\n\n"
                "Orden de compra Credit Card\n\nAB00000000000CUS\n\nMoneda\n\nGRAND TOTAL (USD) 10.70\n")
    assert leer_adobe(mezclado)["pedido"] == "AB00000000000CUS"
    assert leer_adobe(mezclado.replace("AB00000000000CUS", ""))["pedido"] is None
