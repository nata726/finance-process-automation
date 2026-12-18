"""El control de saldos de los extractos: lee números de cualquier formato y comprueba que todo cuadre.

Datos inventados. El control decide; quien lee el PDF (reglas fijas o el modelo) solo transcribe.
"""

from decimal import Decimal

import pytest
from control_saldos import controlar, numero, unir_partes

D = Decimal


@pytest.mark.parametrize(("texto", "esperado"), [
    ("1.234,56", "1234.56"),
    ("1,234.56", "1234.56"),
    ("(1.234,56)", "-1234.56"),
    ("1.234,56-", "-1234.56"),
    ("-25.00", "-25.00"),
    ("$ 1,234.56", "1234.56"),
    ("USD 12.00", "12.00"),
    ("12,5", "12.50"),
    ("1.234", "1234.00"),
    ("1.234.567,8", "1234567.80"),
    ("0", "0.00"),
    (12, "12.00"),
    (12.5, "12.50"),
])
def test_lee_los_numeros_en_cada_formato(texto, esperado):
    assert numero(texto) == D(esperado)


@pytest.mark.parametrize("texto", ["", "  ", "abc", None, "1,2,3,4,5,6", "--5", "12.345.6", True])
def test_lo_que_no_es_un_numero_no_tiene_importe(texto):
    assert numero(texto) is None


def mov(importe, saldo=None):
    return {"fecha": "2026-11-03", "descripcion": "FICTICIO", "importe": None if importe is None else D(importe),
            "saldo": None if saldo is None else D(saldo)}


def test_cuadra_fila_por_fila_y_en_el_total():
    movs = [mov("-25.00", "975.00"), mov("10.00", "985.00"), mov("-5.00", "980.00")]
    control = controlar(movs, D("1000.00"), D("980.00"))
    assert control["estado"] == "OK"
    assert control["filas"] == ["OK", "OK", "OK"]
    assert control["total"] == "OK"
    assert control["orden"] == "directo"


def test_una_fila_que_no_encadena_es_diferencia_y_no_arrastra_a_las_demas():
    movs = [mov("-25.00", "975.00"), mov("10.00", "990.00"), mov("-5.00", "985.00")]
    control = controlar(movs, D("1000.00"), D("985.00"))
    assert control["estado"] == "DIFERENCIA"
    assert control["filas"] == ["OK", "DIFERENCIA", "OK"]
    assert control["total"] == "DIFERENCIA"
    assert "fila 2" in control["motivo"].lower()


def test_el_total_que_no_cuadra_es_diferencia_aunque_no_haya_saldo_por_fila():
    movs = [mov("-25.00"), mov("10.00")]
    control = controlar(movs, D("1000.00"), D("990.00"))
    assert control["estado"] == "DIFERENCIA"
    assert control["total"] == "DIFERENCIA"
    assert control["filas"] == ["SIN SALDO", "SIN SALDO"]


def test_sin_saldo_por_fila_basta_con_que_cuadre_el_total():
    control = controlar([mov("-25.00"), mov("10.00")], D("1000.00"), D("985.00"))
    assert control["estado"] == "OK"
    assert control["total"] == "OK"


def test_el_extracto_con_lo_mas_reciente_arriba_se_lee_en_orden_inverso():
    # El banco lista del más nuevo al más viejo: el saldo encadena leyendo de abajo hacia arriba.
    movs = [mov("-5.00", "980.00"), mov("10.00", "985.00"), mov("-25.00", "975.00")]
    control = controlar(movs, D("1000.00"), D("980.00"))
    assert control["estado"] == "OK"
    assert control["orden"] == "inverso"
    assert [m["saldo"] for m in control["movimientos"]] == [D("975.00"), D("985.00"), D("980.00")]


def test_sin_saldo_inicial_ni_final_ni_saldos_no_se_puede_comprobar():
    control = controlar([mov("-25.00"), mov("10.00")])
    assert control["estado"] == "SIN SALDO"
    assert control["total"] == "SIN SALDO"


def test_sin_saldo_inicial_la_primera_fila_no_se_comprueba_pero_las_demas_si():
    movs = [mov("-25.00", "975.00"), mov("10.00", "985.00")]
    control = controlar(movs, None, None)
    assert control["filas"] == ["SIN SALDO", "OK"]
    assert control["estado"] == "SIN SALDO"


def test_un_importe_ilegible_es_error():
    control = controlar([mov("-25.00", "975.00"), mov(None, "985.00")], D("1000.00"), D("985.00"))
    assert control["estado"] == "ERROR"
    assert control["filas"][1] == "ERROR"


def test_una_fila_marcada_con_error_al_leerla_es_error():
    fila = {**mov("-25.00", "975.00"), "error": "fecha ilegible"}
    control = controlar([fila], D("1000.00"), D("975.00"))
    assert control["estado"] == "ERROR"
    assert "fecha ilegible" in control["motivo"]


def test_en_una_tarjeta_el_saldo_es_deuda_y_las_compras_lo_suben():
    # Compras como importe negativo, igual que en el CSV interno; el saldo de la tarjeta es lo que se debe.
    control = controlar([mov("-25.00", "125.00"), mov("40.00", "85.00")], D("100.00"), D("85.00"), deuda=True)
    assert control["estado"] == "OK"


def test_sin_movimientos_no_hay_nada_que_aprobar():
    control = controlar([], D("1000.00"), D("1000.00"))
    assert control["estado"] == "SIN SALDO"
    assert "no trae movimientos" in control["motivo"]


def parte(inicial, final, *movs):
    return {"saldo_inicial": None if inicial is None else D(inicial),
            "saldo_final": None if final is None else D(final), "movimientos": list(movs)}


def test_une_las_partes_quitando_lo_que_se_repitio_en_el_solape():
    a, b, c, d = mov("-25.00", "975.00"), mov("10.00", "985.00"), mov("-5.00", "980.00"), mov("1.00", "981.00")
    unido = unir_partes([parte("1000.00", None, a, b, c), parte(None, "981.00", b, c, d)])
    assert unido["movimientos"] == [a, b, c, d]
    assert unido["saldo_inicial"] == D("1000.00")
    assert unido["saldo_final"] == D("981.00")


def test_dos_movimientos_iguales_dentro_de_una_parte_se_conservan():
    cafe = mov("-3.00")
    unido = unir_partes([parte(None, None, cafe, cafe), parte(None, None, mov("-7.00"))])
    assert len(unido["movimientos"]) == 3


def test_el_saldo_final_es_el_de_la_ultima_parte_que_lo_trae():
    unido = unir_partes([parte("1.00", "2.00"), parte(None, "3.00"), parte(None, None)])
    assert unido["saldo_inicial"] == D("1.00")
    assert unido["saldo_final"] == D("3.00")
