"""El recuento del módulo contra el reporte del Project Manager: qué coincide y por qué no lo demás. Todo inventado."""

import csv
import json
from collections import Counter

import pytest
from comparar_reporte import comparar, escribir, leer_reporte, main
from openpyxl import Workbook, load_workbook

import practica


def gasto(ident, persona="Persona Uno", fecha="2026-12-01", importe="-10.00", comercio="COMERCIO", tarjeta="1111", recibo="falta",
          trato="", tipo="cargo"):
    return {"id": ident, "persona": persona, "fecha": fecha, "importe": importe, "moneda": "USD", "comercio": comercio,
            "tarjeta": tarjeta, "recibo": recibo, "trato": trato, "tipo": tipo, "estado": ""}


def en_reporte(titular="Persona Uno", fecha="2026-12-01", importe="10.00", comercio="Comercio", tarjeta="1111"):
    return {"titular": titular, "fecha": fecha, "importe": importe, "comercio": comercio, "tarjeta": tarjeta}


def causas(r):
    cuenta = Counter()
    for d in r["diferencias"]:
        cuenta[d["causa"]] += d["cuantos"]
    return dict(cuenta)


def con_detalle(gastos, *filas):
    return comparar(gastos, {"detalle": True, "filas": list(filas)})


def con_totales(gastos, **totales):
    return comparar(gastos, {"detalle": False, "filas": [{"titular": t.replace("_", " "), "pendientes": n} for t, n in totales.items()]})


def test_si_todo_coincide_no_hay_diferencias():
    r = con_detalle([gasto("a"), gasto("b", fecha="2026-12-05", importe="-7.00")], en_reporte(),
                    en_reporte("persona  uno", "2026-12-06", "7.00"))
    assert r["coincide"] and r["pasa"] and r["diferencias"] == [] and r["total"] == {"modulo": 2, "reporte": 2}


@pytest.mark.parametrize("gastos, filas, causa", [
    ([gasto("a")], [], "ya_en_el_libro"),
    ([gasto("a", tipo="pago_tarjeta")], [], "sin_regla"),
    ([gasto("a"), gasto("b")], [en_reporte()], "repetido"),
    ([gasto("a", persona="")], [en_reporte()], "titular"),
    ([gasto("a", persona="Persona Dos")], [en_reporte()], "titular"),
    ([gasto("a", recibo="otro", trato="importe_distinto")], [en_reporte()], "por_revisar"),
    ([gasto("a", recibo="tiene")], [en_reporte()], "otra_hora"),
    ([gasto("a")], [en_reporte(), en_reporte(fecha="2026-09-15", importe="3.00")], "otro_periodo"),
    ([gasto("a")], [en_reporte(), en_reporte()], "repetido"),
])
def test_cada_diferencia_con_detalle_dice_su_causa(gastos, filas, causa):
    r = con_detalle(gastos, *filas)
    assert causas(r) == {causa: 1} and r["pasa"] and not r["coincide"]


def test_lo_que_no_encaja_en_ninguna_causa_queda_sin_explicar_y_la_prueba_no_pasa():
    gastos = [gasto("a"), gasto("b", fecha="2026-12-20", importe="-5.00")]
    r = con_detalle(gastos, en_reporte(), en_reporte(fecha="2026-12-20", importe="5.00"), en_reporte(fecha="2026-12-10", importe="77.00"))
    assert causas(r) == {"sin_explicar": 1} and r["sin_explicar"] == 1 and not r["pasa"]


def test_mismo_total_con_cargos_distintos_no_se_da_por_bueno():
    r = con_detalle([gasto("a"), gasto("b", fecha="2026-12-20", importe="-5.00")], en_reporte(),
                    en_reporte(fecha="2026-12-10", importe="77.00"))
    assert r["total"] == {"modulo": 2, "reporte": 2} and not r["coincide"] and not r["pasa"]


def test_solo_con_totales_las_causas_son_posibles_y_lo_que_sobra_en_el_reporte_no_se_inventa():
    gastos = [gasto("a"), gasto("b"), gasto("c", tipo="interes"), gasto("d", "Persona Dos")]
    r = con_totales(gastos, Persona_Uno=1, Persona_Dos=1)
    assert causas(r) == {"ya_en_el_libro": 1, "sin_regla": 1} and r["pasa"] and all(d["certeza"] == "posible" for d in r["diferencias"])
    de_mas = con_totales(gastos, Persona_Uno=3, Persona_Dos=2)
    assert causas(de_mas) == {"sin_explicar": 1} and not de_mas["pasa"]


def test_solo_con_totales_un_cargo_sin_titular_explica_el_que_le_falta_a_una_persona():
    r = con_totales([gasto("a"), gasto("b", persona="")], Persona_Uno=2)
    assert set(causas(r)) == {"titular"} and r["pasa"]


def test_lee_el_reporte_en_excel_o_csv_con_totales_o_con_detalle(tmp_path):
    libro = Workbook()
    for f in (["Titular", "Pendientes"], ["Persona Uno", 3], ["Total", 3]):
        libro.active.append(f)
    libro.save(tmp_path / "r.xlsx")
    assert leer_reporte(tmp_path / "r.xlsx") == {"detalle": False, "filas": [{"titular": "Persona Uno", "pendientes": 3}]}
    (tmp_path / "r.csv").write_text("Titular,Fecha,Comercio,Tarjeta,Importe\nPersona Uno,2026-12-01,Comercio,1111,10.00\n", encoding="utf-8")
    assert leer_reporte(tmp_path / "r.csv") == {"detalle": True, "filas": [en_reporte()]}


@pytest.mark.parametrize("texto, dice", [("Titular,Fecha,Importe\nPersona Uno,03/04/2026,10.00\n", "fecha"),
                                         ("Titular,Pendientes\nPersona Uno,varios\n", "número"), ("Otra,Cosa\na,b\n", "Titular")])
def test_un_reporte_que_no_se_entiende_se_rechaza_en_vez_de_adivinar(tmp_path, texto, dice):
    (tmp_path / "r.csv").write_text(texto, encoding="utf-8")
    with pytest.raises(SystemExit, match=dice):
        leer_reporte(tmp_path / "r.csv")


def test_el_excel_trae_el_detalle_y_la_pantalla_solo_recuentos(tmp_path, capsys):
    practica.sembrar("3", tmp_path)
    codigo = main([str(tmp_path / "gastos/corte-3.csv"), str(tmp_path / "reporte-inventado.csv"), "--salida", str(tmp_path)])
    dicho = capsys.readouterr().out
    assert codigo == 1 and "sin explicar" in dicho.lower()
    assert "Persona" not in dicho and "DE PRUEBA" not in dicho and "10.70" not in dicho
    libro = load_workbook(next(tmp_path.glob("comparacion-*.xlsx")))
    assert libro.sheetnames == ["Resumen", "Por titular", "Diferencias"]


def test_la_practica_encuentra_todas_las_diferencias_puestas_a_proposito(tmp_path):
    from gastos_csv import leer
    practica.sembrar("3", tmp_path)
    r = comparar(leer(tmp_path / "gastos/corte-3.csv")["gastos"], leer_reporte(tmp_path / "reporte-inventado.csv"))
    assert causas(r) == practica.DIFERENCIAS


def test_no_escribe_dentro_del_repositorio():
    with pytest.raises(SystemExit, match="repositorio"):
        escribir(con_detalle([gasto("a")], en_reporte()), practica.LAB / "datos")
    assert not list((practica.LAB / "datos").glob("comparacion-*"))


def test_el_corte_tiene_que_estar_declarado_antes_de_comparar(tmp_path):
    with open(tmp_path / "c.csv", "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([["ID", "Date", "Expense", "Amount", "Status"], ["a", "03/04/2026", "X", "-1.00", "Matched"]])
    (tmp_path / "r.csv").write_text("Titular,Pendientes\nPersona Uno,1\n", encoding="utf-8")
    with pytest.raises(SystemExit, match="fuente.json"):
        main([str(tmp_path / "c.csv"), str(tmp_path / "r.csv"), "--salida", str(tmp_path)])
    (tmp_path / "fuente.json").write_text(json.dumps({"formato_fecha": "mes/dia"}), encoding="utf-8")
    assert main([str(tmp_path / "c.csv"), str(tmp_path / "r.csv"), "--salida", str(tmp_path)]) == 1
