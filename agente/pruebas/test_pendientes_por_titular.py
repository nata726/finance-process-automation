"""Los recibos pendientes por titular, a hoy: la primera pregunta del correo del Gerente. Datos inventados.

El recuento dice lo que dice el módulo de gastos. Lo que no es un pendiente claro no se suma: va aparte.
"""

from pathlib import Path

from gastos_csv import leer
from reporte_gastos import pendientes_por_titular

FICTICIO = Path(__file__).resolve().parents[1] / "datos" / "gastos-ficticios.csv"


def gasto(numero, persona, tarjeta="1111", recibo="falta", fecha="2026-12-10"):
    return {"id": f"g-{numero}", "fecha": fecha, "comercio": "COMERCIO INVENTADO", "tarjeta": tarjeta, "persona": persona,
            "categoria": "", "po": "", "importe": "-1.00", "moneda": "USD", "estado": "", "recibo": recibo, "origen": ""}


def test_cuenta_los_cargos_sin_recibo_de_cada_titular_con_el_detalle_por_mes():
    r = pendientes_por_titular(leer(FICTICIO)["gastos"])
    uno, dos = r["titulares"]
    assert (uno["titular"], uno["sin_recibo"], uno["por_mes"], uno["tarjetas"]) == (
        "Persona Uno", 3, {"2026-11": 1, "2026-12": 2}, ["1111"])
    assert (dos["titular"], dos["sin_recibo"], dos["por_mes"]) == ("Persona Dos", 1, {"2026-12": 1})
    assert r["total"] == {"titulares": 2, "sin_recibo": 4, "espera_cargo": 1, "con_recibo_bajado": 0}
    assert r["por_mes"] == {"2026-11": 1, "2026-12": 3}


def test_una_persona_con_dos_tarjetas_cuenta_una_vez():
    r = pendientes_por_titular([gasto(1, "Persona Uno", "1111"), gasto(2, "persona  uno ", "3333")])
    assert len(r["titulares"]) == 1 and r["total"]["titulares"] == 1
    assert (r["titulares"][0]["titular"], r["titulares"][0]["tarjetas"], r["titulares"][0]["sin_recibo"]) == (
        "Persona Uno", ["1111", "3333"], 2)


def test_un_cargo_sin_titular_se_cuenta_aparte_y_no_se_le_adjudica_a_nadie():
    r = pendientes_por_titular([gasto(1, "Persona Uno"), gasto(2, ""), gasto(3, "  ")])
    assert r["sin_titular"] == 2 and r["total"] == {"titulares": 1, "sin_recibo": 3, "espera_cargo": 0,
                                                    "con_recibo_bajado": 0}
    assert [(t["titular"], t["sin_recibo"]) for t in r["titulares"]] == [("", 2), ("Persona Uno", 1)]


def test_lo_que_espera_su_cargo_va_aparte_y_no_suma_a_los_pendientes():
    r = pendientes_por_titular([gasto(1, "Persona Uno"), gasto(2, "Persona Dos", recibo="espera_cargo")])
    dos = next(t for t in r["titulares"] if t["titular"] == "Persona Dos")
    assert (dos["sin_recibo"], dos["espera_cargo"], dos["por_mes"]) == (0, 1, {})
    assert r["total"]["titulares"] == 1 and r["total"]["sin_recibo"] == 1 and r["total"]["espera_cargo"] == 1


def test_los_descartados_y_los_que_ya_tienen_recibo_no_cuentan_y_los_estados_raros_se_avisan():
    r = pendientes_por_titular([gasto(1, "Persona Uno", recibo="descartado"), gasto(2, "Persona Uno", recibo="tiene"),
                                gasto(3, "Persona Uno", recibo="otro")])
    assert r["titulares"] == [] and r["total"]["sin_recibo"] == 0 and r["otros_estados"] == 1


def test_dice_cuantos_pendientes_ya_tienen_su_recibo_bajado():
    r = pendientes_por_titular(leer(FICTICIO)["gastos"], con_recibo={"x-002", "x-001"})
    assert r["titulares"][0]["con_recibo_bajado"] == 1 and r["titulares"][1]["con_recibo_bajado"] == 0
    assert r["total"]["con_recibo_bajado"] == 1  # x-001 ya tiene recibo en el módulo: no es un pendiente


def test_el_orden_es_de_mas_a_menos_pendientes_y_despues_por_nombre():
    r = pendientes_por_titular([gasto(1, "Zeta"), gasto(2, "Alfa"), gasto(3, "Beta"), gasto(4, "Beta")])
    assert [t["titular"] for t in r["titulares"]] == ["Beta", "Alfa", "Zeta"]
