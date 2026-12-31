"""Las páginas de la lista de gastos del ERP, convertidas en un corte. Todo inventado: aquí nada se conecta."""

import json

from gastos_csv import leer
from lectura_erp import publicar

COMPANIA = "Compañía inventada"


def gasto(ident, **cambios):
    return {"id": ident, "fecha": "2026-12-01", "comercio": "COMERCIO", "tarjeta": "1111", "persona": "Persona Uno", "categoria": "",
            "po": "", "importe": "10.00", "moneda": "USD", "estado": "pending_receipt", **cambios}


def pagina(*gastos, total):
    return {"gastos": list(gastos), "total": total}


def cortes(carpeta):
    return sorted(carpeta.glob("*.csv"))


def test_caso_18_un_gasto_que_sale_en_dos_paginas_cuenta_una_vez(tmp_path):
    r = publicar([pagina(gasto("a"), gasto("b"), total=3), pagina(gasto("b"), gasto("c"), total=3)], tmp_path, COMPANIA)
    assert (r["estado"], r["gastos"], r["repetidos"]) == ("listo", 3, 1)
    assert sorted(g["id"] for g in leer(cortes(tmp_path)[0])["gastos"]) == ["a", "b", "c"]


def test_caso_19_si_llegan_menos_de_los_anunciados_no_publica_y_sigue_el_corte_anterior(tmp_path):
    publicar([pagina(gasto("a"), total=1)], tmp_path, COMPANIA)
    antes = [(c.name, c.read_bytes()) for c in cortes(tmp_path)]
    r = publicar([pagina(gasto("a"), gasto("b"), total=3)], tmp_path, COMPANIA)
    assert r["estado"] == "incompleta" and "3" in r["mensaje"] and "2" in r["mensaje"]
    assert [(c.name, c.read_bytes()) for c in cortes(tmp_path)] == antes


def test_caso_19_si_la_lista_cambia_mientras_se_lee_tampoco_publica(tmp_path):
    cambia_el_total = [pagina(gasto("a"), total=2), pagina(gasto("b"), total=3)]
    cambia_un_gasto = [pagina(gasto("a"), gasto("b"), total=2), pagina(gasto("b", estado="matched"), total=2)]
    for paginas in (cambia_el_total, cambia_un_gasto, []):
        assert publicar(paginas, tmp_path, COMPANIA)["estado"] == "incompleta"
    assert cortes(tmp_path) == [] and not (tmp_path / "fuente.json").exists()


def test_un_gasto_sin_un_dato_necesario_no_publica_y_dice_cual_falta(tmp_path):
    incompleto = {k: v for k, v in gasto("a").items() if k != "moneda"}
    r = publicar([pagina(incompleto, total=1)], tmp_path, COMPANIA)
    assert r["estado"] == "incompleta" and "moneda" in r["mensaje"] and cortes(tmp_path) == []


def test_el_corte_dice_su_compania_y_no_se_mezcla_con_otra(tmp_path):
    publicar([pagina(gasto("a"), total=1)], tmp_path, COMPANIA)
    assert json.loads((tmp_path / "fuente.json").read_text(encoding="utf-8"))["compania"] == COMPANIA
    assert leer(cortes(tmp_path)[0])["gastos"][0]["compania"] == COMPANIA
    r = publicar([pagina(gasto("a"), total=1)], tmp_path, "Otra compañía inventada")
    assert r["estado"] == "otra_fuente" and len(cortes(tmp_path)) == 1


def test_avisa_que_esta_lectura_no_distingue_un_cargo_de_un_abono(tmp_path):
    publicar([pagina(gasto("a"), gasto("b"), total=2)], tmp_path, COMPANIA)
    assert leer(cortes(tmp_path)[0])["sin_cargo_o_abono"] == 2


def test_un_gasto_sin_titular_se_publica_y_queda_sin_titular(tmp_path):
    assert publicar([pagina(gasto("a", persona=None), total=1)], tmp_path, COMPANIA)["estado"] == "listo"
    assert leer(cortes(tmp_path)[0])["gastos"][0]["persona"] == ""
