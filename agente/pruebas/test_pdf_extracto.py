"""El lector de extractos en PDF: saca el texto, reconoce el banco y lee los movimientos con reglas fijas.

PDF inventados, creados en cada prueba. Lo que no se reconoce no se adivina: queda en trozos para el modelo.
"""

from datetime import date
from decimal import Decimal

import pytest
from control_saldos import controlar
from datos_ficticios import EXTRACTO_PDF, crear_extracto_pdf
from pdf_extracto import PdfIlegible, a_csv, desde_modelo, es_pdf, leer, partir, reconocer, texto_pdf
from t4 import leer_csv

D = Decimal


def test_saca_el_texto_de_cada_pagina():
    paginas = texto_pdf(crear_extracto_pdf())
    assert len(paginas) == 1
    assert "BANCO PRUEBA FICTICIO" in paginas[0]
    assert "PAPEL LUNA FICTICIO" in paginas[0]


def test_reconoce_el_pdf_por_su_contenido_y_no_por_el_nombre():
    assert es_pdf(crear_extracto_pdf())
    assert not es_pdf(b"id,fecha\n")


def test_lo_que_no_es_un_pdf_se_dice_y_no_se_lee():
    with pytest.raises(PdfIlegible):
        texto_pdf(b"%PDF-1.7 esto no es un pdf de verdad")


def test_reconoce_el_banco_de_prueba_y_no_adivina_otro():
    assert reconocer("\n".join(texto_pdf(crear_extracto_pdf()))) == "banco_prueba"
    otro = "\n".join(texto_pdf(crear_extracto_pdf(banco="OTRO BANCO FICTICIO")))
    assert reconocer(otro) is None


def test_lee_el_banco_de_prueba_con_reglas_fijas():
    extracto = leer("banco_prueba", "\n".join(texto_pdf(crear_extracto_pdf())))
    assert extracto["cuenta"] == "corriente"
    assert extracto["moneda"] == "USD"
    assert (extracto["saldo_inicial"], extracto["saldo_final"]) == (D("100.00"), D("1081.75"))
    assert [(m["fecha"], m["descripcion"], m["importe"], m["saldo"]) for m in extracto["movimientos"]] == [
        (date(2026, 12, 11), "PAPEL LUNA FICTICIO", D("-25.00"), D("75.00")),
        (date(2026, 12, 12), "ABONO CLIENTE FICTICIO", D("1010.00"), D("1085.00")),
        (date(2026, 12, 13), "CAFE FARO FICTICIO", D("-3.25"), D("1081.75")),
    ]
    assert controlar(extracto["movimientos"], extracto["saldo_inicial"], extracto["saldo_final"])["estado"] == "OK"


def test_un_extracto_de_varias_paginas_se_lee_entero():
    filas, saldo = [], D("100.00")
    for n in range(120):
        saldo -= D("1.00")
        filas.append((f"{1 + n % 28:02d}/11/2026", "CAFE FARO FICTICIO", "-1,00", f"{saldo:.2f}".replace(".", ",")))
    contenido = crear_extracto_pdf(filas=filas, inicial="100,00", final=f"{saldo:.2f}".replace(".", ","))
    paginas = texto_pdf(contenido)
    assert len(paginas) > 1
    extracto = leer("banco_prueba", "\n".join(paginas))
    assert len(extracto["movimientos"]) == 120
    assert controlar(extracto["movimientos"], extracto["saldo_inicial"], extracto["saldo_final"])["estado"] == "OK"


def test_una_linea_con_fecha_que_no_se_entiende_no_se_pierde():
    filas = [*EXTRACTO_PDF["filas"], ("14/12/2026", "TAXI NUBE FICTICIO", "-x,yy", "1.070,00")]
    extracto = leer("banco_prueba", "\n".join(texto_pdf(crear_extracto_pdf(filas=filas))))
    assert len(extracto["movimientos"]) == 4
    assert extracto["movimientos"][-1]["error"]
    control = controlar(extracto["movimientos"], extracto["saldo_inicial"], extracto["saldo_final"])
    assert control["estado"] == "ERROR"


def test_parte_el_texto_largo_en_trozos_que_repiten_unas_lineas():
    lineas = [f"linea {n:03d} " + "x" * 40 for n in range(300)]
    trozos = partir("\n".join(lineas), tamano=2000, solape=3)
    assert len(trozos) > 1
    assert all(len(t) <= 2000 for t in trozos)
    for anterior, siguiente in zip(trozos, trozos[1:]):
        assert anterior.splitlines()[-3:] == siguiente.splitlines()[:3]
    vistas = []
    for t in trozos:
        for linea in t.splitlines():
            if linea not in vistas:
                vistas.append(linea)
    assert vistas == lineas


def test_un_texto_corto_es_un_solo_trozo():
    assert partir("una\ndos") == ["una\ndos"]


def test_lo_que_transcribe_el_modelo_se_lee_con_el_mismo_lector_de_numeros():
    parte = desde_modelo({
        "saldo_inicial": "100,00", "saldo_final": "1.081,75", "moneda": "usd",
        "movimientos": [
            {"fecha": "2026-12-11", "descripcion": "PAPEL LUNA FICTICIO", "cargo": "25,00", "abono": None, "saldo": "75,00"},
            {"fecha": "2026-12-12", "descripcion": "ABONO CLIENTE FICTICIO", "cargo": "", "abono": "1.010,00",
             "saldo": "1.085,00"},
            {"fecha": "12/13/2026", "descripcion": "CAFE FARO FICTICIO", "cargo": "3,25", "saldo": "1.081,75"},
        ]})
    assert parte["saldo_inicial"] == D("100.00") and parte["moneda"] == "USD"
    importes = [m["importe"] for m in parte["movimientos"]]
    assert importes == [D("-25.00"), D("1010.00"), D("-3.25")]
    assert parte["movimientos"][2]["error"]  # la fecha del modelo va como AAAA-MM-DD; otra cosa no se adivina


def test_un_cargo_que_llega_con_signo_sigue_siendo_un_cargo():
    parte = desde_modelo({"movimientos": [{"fecha": "2026-12-11", "descripcion": "X", "cargo": "-25,00"}]})
    assert parte["movimientos"][0]["importe"] == D("-25.00")


def test_lo_leido_se_convierte_al_csv_que_ya_lee_el_lote(tmp_path):
    extracto = leer("banco_prueba", "\n".join(texto_pdf(crear_extracto_pdf())))
    ruta = tmp_path / "corriente.csv"
    ruta.write_bytes(a_csv(extracto["movimientos"], "corriente", "USD", extracto["saldo_inicial"]))
    filas = leer_csv(ruta, "corriente")
    assert [(f["fecha"], f["importe"]) for f in filas] == [
        (date(2026, 12, 11), D("-25.00")), (date(2026, 12, 12), D("1010.00")), (date(2026, 12, 13), D("-3.25"))]
    assert all(f["id"].startswith("P-") for f in filas)
    # Los identificadores no cambian si llega el mismo extracto otra vez: así el lote los ve repetidos.
    assert a_csv(extracto["movimientos"], "corriente", "USD", extracto["saldo_inicial"]) == ruta.read_bytes()


def test_una_cuenta_corriente_sin_saldo_por_fila_lo_calcula_desde_el_inicial(tmp_path):
    movimientos = [{"fecha": date(2026, 12, 11), "descripcion": "A", "importe": D("-25.00"), "saldo": None},
                   {"fecha": date(2026, 12, 12), "descripcion": "B", "importe": D("10.00"), "saldo": None}]
    ruta = tmp_path / "corriente.csv"
    ruta.write_bytes(a_csv(movimientos, "corriente", "USD", D("100.00")))
    assert [f["importe"] for f in leer_csv(ruta, "corriente")] == [D("-25.00"), D("10.00")]
    assert "\n" in ruta.read_text() and ",75.00" in ruta.read_text()
