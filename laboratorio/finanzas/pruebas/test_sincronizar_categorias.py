"""Llevar a QuickBooks la categoría que cada gasto tiene en el módulo de gastos. Datos inventados.

El módulo tiene el recibo y la categoría correcta; QuickBooks tiene la contabilidad. Cada gasto del módulo se
empareja con su registro de QuickBooks por valor, fecha y tarjeta, y se compara la cuenta contable. Lo que no es
claro no se toca.
"""

import pytest
from quickbooks import ConflictoDeVersion, QuickBooksFicticio
from sincronizar_categorias import armar_lote

CUENTAS = [{"id": "10", "numero": "6100", "nombre": "Comidas"}, {"id": "11", "numero": "6200", "nombre": "Combustible"},
           {"id": "12", "numero": "6300", "nombre": "Estacionamiento"}]


def del_modulo(ident, fecha, cuenta="6100", importe="-12.50", tarjeta="1111", categoria="Comidas"):
    return {"id": ident, "fecha": fecha, "comercio": "TIENDA INVENTADA", "tarjeta": tarjeta, "importe": importe,
            "categoria": categoria, "cuenta": cuenta}


def de_qb(ident, fecha, cuenta="6200", importe="12.50", tarjeta="1111", version="0"):
    return {"id": ident, "version": version, "fecha": fecha, "importe": importe, "tarjeta": tarjeta, "cuenta": cuenta}


def por_gasto(lote):
    return {f["gasto"]: f for f in lote["filas"]}


def test_un_gasto_con_otra_cuenta_en_quickbooks_se_propone_cambiar():
    fila = por_gasto(armar_lote([del_modulo("g1", "2026-12-15")], [de_qb("q1", "2026-12-16")], CUENTAS))["g1"]
    assert fila["estado"] == "cambiar"
    assert (fila["qb"], fila["version"], fila["cuenta_actual"], fila["cuenta_nueva"], fila["cuenta_nueva_id"]) == (
        "q1", "0", "6200", "6100", "10")


def test_si_ya_tiene_la_misma_cuenta_no_se_toca():
    fila = por_gasto(armar_lote([del_modulo("g1", "2026-12-15")], [de_qb("q1", "2026-12-15", cuenta="6100")], CUENTAS))["g1"]
    assert fila["estado"] == "ya_igual"


def test_sin_categoria_o_con_una_cuenta_que_quickbooks_no_tiene_no_se_propone_nada():
    lote = por_gasto(armar_lote([del_modulo("g1", "2026-12-15", cuenta=""), del_modulo("g2", "2026-12-15", cuenta="9999", importe="-7.00")],
                                [de_qb("q1", "2026-12-15"), de_qb("q2", "2026-12-15", importe="7.00")], CUENTAS))
    assert (lote["g1"]["estado"], lote["g2"]["estado"]) == ("sin_categoria", "cuenta_desconocida")


def test_sin_registro_en_quickbooks_queda_sin_par_y_el_margen_de_fecha_cuenta():
    gastos = [del_modulo("g1", "2026-12-15")]
    assert por_gasto(armar_lote(gastos, [], CUENTAS))["g1"]["estado"] == "sin_par"
    lejos = [de_qb("q1", "2026-12-20")]
    assert por_gasto(armar_lote(gastos, lejos, CUENTAS, margen_dias=3))["g1"]["estado"] == "sin_par"
    assert por_gasto(armar_lote(gastos, lejos, CUENTAS, margen_dias=5))["g1"]["estado"] == "cambiar"


def test_otra_tarjeta_u_otro_valor_no_emparejan():
    qb = [de_qb("q1", "2026-12-15", tarjeta="2222"), de_qb("q2", "2026-12-15", importe="12.51")]
    assert por_gasto(armar_lote([del_modulo("g1", "2026-12-15")], qb, CUENTAS))["g1"]["estado"] == "sin_par"


def test_dos_registros_posibles_o_dos_gastos_para_un_registro_quedan_ambiguos():
    dos_qb = armar_lote([del_modulo("g1", "2026-12-15")], [de_qb("q1", "2026-12-15"), de_qb("q2", "2026-12-16")], CUENTAS)
    assert por_gasto(dos_qb)["g1"]["estado"] == "ambiguo"
    dos_gastos = por_gasto(armar_lote([del_modulo("g1", "2026-12-15"), del_modulo("g2", "2026-12-15")], [de_qb("q1", "2026-12-15")], CUENTAS))
    assert {dos_gastos["g1"]["estado"], dos_gastos["g2"]["estado"]} == {"ambiguo"}


def test_el_resumen_cuenta_cada_estado_y_lo_que_solo_esta_en_quickbooks():
    lote = armar_lote([del_modulo("g1", "2026-12-15"), del_modulo("g2", "2026-12-16", importe="-3.00")],
                      [de_qb("q1", "2026-12-15"), de_qb("q9", "2026-12-17", importe="40.00")], CUENTAS)
    assert lote["resumen"] == {"cambiar": 1, "sin_par": 1} and lote["solo_en_quickbooks"] == 1


def test_la_huella_cambia_si_cambia_lo_que_se_va_a_escribir():
    a = armar_lote([del_modulo("g1", "2026-12-15")], [de_qb("q1", "2026-12-15")], CUENTAS)
    b = armar_lote([del_modulo("g1", "2026-12-15", cuenta="6300")], [de_qb("q1", "2026-12-15")], CUENTAS)
    assert a["huella"] != b["huella"] and a["huella"] == armar_lote([del_modulo("g1", "2026-12-15")], [de_qb("q1", "2026-12-15")], CUENTAS)["huella"]


# --- El QuickBooks inventado: se comporta como el real en lo que importa, el control de versión -------------------

@pytest.fixture
def qb(tmp_path):
    return QuickBooksFicticio(tmp_path / "qb.json", {"cuentas": CUENTAS, "gastos": [de_qb("q1", "2026-12-15"), de_qb("q2", "2026-11-02")]})


def test_lista_cuentas_y_gastos_por_fechas(qb):
    assert [c["numero"] for c in qb.listar_cuentas()] == ["6100", "6200", "6300"]
    assert [g["id"] for g in qb.listar_gastos("2026-12-01", "2026-12-31")] == ["q1"]


def test_cambiar_la_cuenta_exige_la_version_vigente_y_la_sube(qb, tmp_path):
    assert qb.cambiar_cuenta("q1", "0", "10") == {"id": "q1", "version": "1", "cuenta": "6100"}
    with pytest.raises(ConflictoDeVersion):
        qb.cambiar_cuenta("q1", "0", "11")  # alguien más lo cambió: no se fuerza
    releido = QuickBooksFicticio(tmp_path / "qb.json")  # lo escrito queda guardado
    assert releido.listar_gastos("2026-12-01", "2026-12-31")[0]["cuenta"] == "6100"
    with pytest.raises(KeyError):
        qb.cambiar_cuenta("q1", "1", "99")  # una cuenta que no existe
