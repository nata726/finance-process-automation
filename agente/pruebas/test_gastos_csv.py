"""El lector de la exportación del módulo de gastos y el reporte por tarjeta y mes. Datos inventados.

La forma exacta del CSV real se confirma con la primera exportación; el lector reconoce las columnas por nombre y
dice cuáles no entendió, en lugar de adivinar.
"""

import csv
from datetime import date
from pathlib import Path

from gastos_csv import leer, mas_reciente
from reporte_gastos import pendientes_por_titular, reportar

FICTICIO = Path(__file__).resolve().parents[1] / "datos" / "gastos-ficticios.csv"


def test_lee_cada_gasto_con_sus_campos_normalizados():
    leido = leer(FICTICIO)
    assert len(leido["gastos"]) == 8 and leido["ilegibles"] == 1 and leido["faltan"] == [] and leido["sin_reconocer"] == []
    g = {x["id"]: x for x in leido["gastos"]}["x-002"]
    assert g == {"id": "x-002", "compania": "", "tipo": "cargo", "trato": "", "fecha": "2026-11-24", "comercio": "ADOBE *000-000-0000", "tarjeta": "1111",
                 "persona": "Persona Uno", "categoria": "SAAS", "po": "", "importe": "-10.70", "moneda": "USD",
                 "estado": "Waiting for the receipt", "recibo": "falta", "origen": "Bank charge"}


def test_el_estado_del_recibo_se_reconoce_por_su_texto():
    recibos = {x["id"]: x["recibo"] for x in leer(FICTICIO)["gastos"]}
    assert (recibos["x-001"], recibos["x-006"], recibos["x-008"]) == ("tiene", "espera_cargo", "descartado")


def test_acepta_otros_nombres_de_columna_y_otras_formas_de_fecha_y_avisa_lo_que_no_entiende(tmp_path):
    ruta = tmp_path / "otro.csv"
    with open(ruta, "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows([["Transaction Date", "Merchant", "Card", "Cardholder", "Total", "Receipt Status", "Columna Rara"],
                                 ["Dec 15, 2026", "COMERCIO", "Chase ••4321", "Persona", "$1,234.50", "pending_receipt", "x"],
                                 ["12/16/2026", "COMERCIO", "4321", "Persona", "(5.00)", "matched", "x"]])
    leido = leer(ruta)
    assert [(g["fecha"], g["tarjeta"], g["importe"], g["recibo"]) for g in leido["gastos"]] == [
        ("2026-12-15", "4321", "1234.50", "falta"), ("2026-12-16", "4321", "-5.00", "tiene")]
    assert leido["sin_reconocer"] == ["Columna Rara"] and "po" in leido["faltan"] and "categoria" in leido["faltan"]
    assert leido["gastos"][0]["id"] != leido["gastos"][1]["id"]  # sin columna de id, cada fila recibe una huella


def test_un_archivo_sin_fecha_o_sin_valor_no_se_lee_a_ciegas(tmp_path):
    ruta = tmp_path / "malo.csv"
    ruta.write_text("Nombre,Otra\na,b\n", encoding="utf-8")
    leido = leer(ruta)
    assert leido["gastos"] == [] and {"fecha", "importe"} <= set(leido["faltan"])


def test_toma_la_exportacion_mas_reciente_de_la_carpeta(tmp_path):
    assert mas_reciente(tmp_path) is None
    (tmp_path / "a.csv").write_text("x", encoding="utf-8")
    nuevo = tmp_path / "b.csv"
    nuevo.write_text("x", encoding="utf-8")
    import os
    os.utime(tmp_path / "a.csv", (1, 1))
    assert mas_reciente(tmp_path) == nuevo and mas_reciente(nuevo) == nuevo


# --- Cada cargo una sola vez, aunque el archivo cambie de orden --------------------------------------------------------

CON_ID = ["ID", "Date", "Expense", "Account", "Person", "Amount", "Status"]
FALTA = "Waiting for the receipt"


def _escribir(ruta, filas, encabezado=CON_ID):
    with open(ruta, "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows([encabezado, *filas])
    return leer(ruta)


def _fila(ident, estado=FALTA, importe="-1.00", comercio="COMERCIO"):
    return [ident, "2026-12-01", comercio, "Banco ••1111", "Persona Uno", importe, estado]


def test_un_estado_que_solo_se_parece_a_matched_no_cuenta_como_recibo(tmp_path):
    estados = ["Matched", " matched ", "Unmatched", "Not matched", "Refund matched", "Estado nuevo", FALTA]
    leido = _escribir(tmp_path / "e.csv", [_fila(f"x-{i}", e) for i, e in enumerate(estados)])
    assert [g["recibo"] for g in leido["gastos"]] == ["tiene", "tiene", "otro", "otro", "otro", "otro", "falta"]


def test_sin_identificador_reordenar_el_archivo_no_cambia_de_quien_es_cada_huella(tmp_path):
    filas = [_fila("", comercio="A")[1:], _fila("", comercio="B")[1:], _fila("", "Matched")[1:], _fila("")[1:]]
    ida = _escribir(tmp_path / "ida.csv", filas, CON_ID[1:])
    vuelta = _escribir(tmp_path / "vuelta.csv", filas[::-1], CON_ID[1:])

    def por_id(leido):
        return {g["id"]: g for g in leido["gastos"]}
    assert len(por_id(ida)) == 4 and por_id(ida) == por_id(vuelta)
    assert pendientes_por_titular(ida["gastos"]) == pendientes_por_titular(vuelta["gastos"])


def test_dos_cargos_iguales_sin_identificador_se_conservan_y_se_avisan(tmp_path):
    leido = _escribir(tmp_path / "i.csv", [_fila("")[1:]] * 2, CON_ID[1:])
    assert len({g["id"] for g in leido["gastos"]}) == 2 and leido["iguales_sin_id"] == 1 and leido["repetidos"] == 0


def test_el_mismo_cargo_repetido_cuenta_una_vez_y_se_avisa(tmp_path):
    leido = _escribir(tmp_path / "r.csv", [_fila("x-1"), _fila("x-1"), _fila("x-2")])
    assert [g["id"] for g in leido["gastos"]] == ["x-1", "x-2"] and leido["repetidos"] == 1
    assert pendientes_por_titular(leido["gastos"])["total"]["sin_recibo"] == 2


def test_si_el_mismo_cargo_llega_con_dos_estados_queda_como_pendiente(tmp_path):
    for i, estados in enumerate((("Matched", FALTA), (FALTA, "Matched"))):
        leido = _escribir(tmp_path / f"{i}.csv", [_fila("x-1", e) for e in estados])
        assert [g["recibo"] for g in leido["gastos"]] == ["falta"] and leido["repetidos"] == 1


def test_un_identificador_en_dos_cargos_distintos_no_esconde_ninguno(tmp_path):
    filas = [_fila("x-1"), _fila("x-1", importe="-2.00")]
    ida, vuelta = _escribir(tmp_path / "a.csv", filas), _escribir(tmp_path / "b.csv", filas[::-1])
    assert len({g["id"] for g in ida["gastos"]}) == 2 and ida["ids_en_conflicto"] == 1 and ida["repetidos"] == 0
    assert {g["id"]: g["importe"] for g in ida["gastos"]} == {g["id"]: g["importe"] for g in vuelta["gastos"]}


# --- El reporte ------------------------------------------------------------------------------------------------------

def test_el_reporte_cuenta_por_tarjeta_y_mes_lo_que_tiene_y_lo_que_falta():
    r = reportar(leer(FICTICIO)["gastos"], date(2026, 11, 1), date(2026, 12, 31))
    celdas = {(c["tarjeta"], c["mes"]): c for c in r["por_tarjeta_y_mes"]}
    assert celdas[("1111", "2026-11")] == {"tarjeta": "1111", "mes": "2026-11", "gastos": 2, "con_recibo": 1,
                                             "sin_recibo": 1, "espera_cargo": 0, "con_po": 1, "sin_po": 1,
                                             "con_categoria": 2, "sin_categoria": 0}
    assert celdas[("2222", "2026-12")]["sin_categoria"] == 1 and celdas[("2222", "2026-12")]["espera_cargo"] == 1
    assert r["total"] == {"gastos": 7, "con_recibo": 2, "sin_recibo": 4, "espera_cargo": 1, "con_po": 3, "sin_po": 4,
                          "con_categoria": 6, "sin_categoria": 1}
    assert r["descartados"] == 1


def test_el_reporte_lista_los_comercios_con_mas_gastos_sin_recibo_y_respeta_las_fechas():
    gastos = leer(FICTICIO)["gastos"]
    r = reportar(gastos, date(2026, 11, 1), date(2026, 12, 31))
    assert r["comercios_sin_recibo"][0] == {"comercio": "ADOBE *000-000-0000", "gastos": 3}
    solo_dic = reportar(gastos, date(2026, 12, 1), date(2026, 12, 31))
    assert solo_dic["total"]["gastos"] == 4 and all(c["mes"] == "2026-12" for c in solo_dic["por_tarjeta_y_mes"])


def test_el_reporte_no_trae_importes_ni_personas():
    texto = str(reportar(leer(FICTICIO)["gastos"], date(2026, 11, 1), date(2026, 12, 31)))
    assert "10.70" not in texto and "Persona" not in texto and "importe" not in texto
