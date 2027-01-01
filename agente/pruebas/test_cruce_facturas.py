"""El cruce de cargos con facturas: de qué cuenta del proveedor es cada cargo. Datos inventados.

El cargo del módulo de gastos no dice de qué cuenta viene. Se empareja por valor, moneda y fecha: el cargo cae
el mismo día de la factura o pocos días después. Lo que no es claro no se adivina: queda para una persona.
"""

from cruce_facturas import cruzar

from integraciones.cuentas.registro import Registro

A, B = "aa…@ejemplo.com", "bb…@ejemplo.com"


def cargo(ident, fecha, importe="10.70", tarjeta="1111", comercio="ADOBE *000-000-0000", moneda="USD"):
    return {"id": ident, "fecha": fecha, "comercio": comercio, "tarjeta": tarjeta, "importe": importe, "moneda": moneda}


def factura(numero, fecha, cuenta=A, total="10.70", moneda="USD", cargo=None):
    return {"clave": f"c-{numero}", "cuenta": cuenta, "numero": numero, "fecha": fecha, "total": total,
            "moneda": moneda, "enlace": f"https://drive.example/{numero}", "cargo": cargo}


def de_cargos(filas):
    return {f["cargo"]: f for f in filas if f["tipo"] == "cargo"}


def test_un_cargo_con_una_sola_factura_igual_queda_emparejado_con_su_cuenta():
    filas = de_cargos(cruzar("adobe", [cargo("g1", "2026-11-24")], [factura("901", "2026-11-23")]))
    assert filas["g1"]["estado"] == "emparejado"
    assert (filas["g1"]["cuenta"], filas["g1"]["numero"], filas["g1"]["clave"]) == (A, "901", "c-901")
    assert filas["g1"]["enlace"] == "https://drive.example/901"


def test_el_valor_se_compara_como_numero_y_el_cargo_puede_venir_negativo():
    filas = de_cargos(cruzar("adobe", [cargo("g1", "2026-11-23", importe="-10.7")], [factura("901", "2026-11-23")]))
    assert filas["g1"]["estado"] == "emparejado"


def test_el_margen_de_dias_decide_si_la_fecha_alcanza():
    cargos, facturas = [cargo("g1", "2026-11-27")], [factura("901", "2026-11-23")]
    assert de_cargos(cruzar("adobe", cargos, facturas, margen_dias=3))["g1"]["estado"] == "sin_factura"
    assert de_cargos(cruzar("adobe", cargos, facturas, margen_dias=5))["g1"]["estado"] == "emparejado"


def test_un_cargo_muy_anterior_a_la_factura_no_se_empareja():
    filas = de_cargos(cruzar("adobe", [cargo("g1", "2026-11-20")], [factura("901", "2026-11-23")]))
    assert filas["g1"]["estado"] == "sin_factura"


def test_otro_valor_u_otra_moneda_no_se_emparejan():
    facturas = [factura("901", "2026-11-23", total="10.71"), factura("902", "2026-11-23", moneda="EUR")]
    assert de_cargos(cruzar("adobe", [cargo("g1", "2026-11-23")], facturas))["g1"]["estado"] == "sin_factura"


def test_dos_cuentas_con_el_mismo_valor_se_distinguen_por_su_dia_de_cobro():
    cargos = [cargo("g1", "2026-12-12"), cargo("g2", "2026-11-24")]
    facturas = [factura("901", "2026-11-23", cuenta=A), factura("902", "2026-12-11", cuenta=B)]
    filas = de_cargos(cruzar("adobe", cargos, facturas))
    assert (filas["g1"]["estado"], filas["g1"]["cuenta"]) == ("emparejado", B)
    assert (filas["g2"]["estado"], filas["g2"]["cuenta"]) == ("emparejado", A)


def test_dos_facturas_posibles_quedan_ambiguas_y_se_listan_sin_elegir():
    facturas = [factura("901", "2026-11-23", cuenta=A), factura("902", "2026-11-23", cuenta=B)]
    fila = de_cargos(cruzar("adobe", [cargo("g1", "2026-11-24")], facturas))["g1"]
    assert fila["estado"] == "ambiguo" and fila["cuenta"] is None
    assert sorted(c["numero"] for c in fila["candidatas"]) == ["901", "902"]


def test_lo_aprendido_de_la_tarjeta_desempata_entre_dos_cuentas():
    facturas = [factura("901", "2026-11-23", cuenta=A), factura("902", "2026-11-23", cuenta=B)]
    conocidas = [{"cuenta": B, "tarjeta": "1111", "dia": 23}, {"cuenta": A, "tarjeta": "2222", "dia": 23}]
    fila = de_cargos(cruzar("adobe", [cargo("g1", "2026-11-24")], facturas, conocidas=conocidas))["g1"]
    assert (fila["estado"], fila["cuenta"]) == ("emparejado", B)
    assert "tarjeta" in fila["motivo"]


def test_dos_cargos_iguales_para_una_sola_factura_no_se_reparten_al_azar():
    filas = de_cargos(cruzar("adobe", [cargo("g1", "2026-11-23"), cargo("g2", "2026-11-24")],
                             [factura("901", "2026-11-23")]))
    assert {filas["g1"]["estado"], filas["g2"]["estado"]} == {"ambiguo"}


def test_sin_factura_sugiere_la_cuenta_que_suele_cobrar_ese_dia_en_esa_tarjeta():
    conocidas = [{"cuenta": B, "tarjeta": "1111", "dia": 11}, {"cuenta": A, "tarjeta": "1111", "dia": 23}]
    fila = de_cargos(cruzar("adobe", [cargo("g1", "2026-12-12")], [], conocidas=conocidas))["g1"]
    assert (fila["estado"], fila["cuenta_sugerida"]) == ("sin_factura", B)
    sin_pista = de_cargos(cruzar("adobe", [cargo("g1", "2026-12-18")], [], conocidas=conocidas))["g1"]
    assert sin_pista["cuenta_sugerida"] is None


def test_una_factura_reciente_sin_cargo_se_informa_y_las_viejas_no():
    filas = cruzar("adobe", [cargo("g1", "2026-11-24")],
                   [factura("901", "2026-11-23"), factura("903", "2026-12-23", total="5.00"),
                    factura("800", "2025-01-23", total="5.00")])
    sueltas = [f for f in filas if f["tipo"] == "factura"]
    assert [(f["numero"], f["estado"]) for f in sueltas] == [("903", "sin_cargo")]


def test_los_cargos_de_otros_comercios_no_entran():
    filas = cruzar("adobe", [cargo("g1", "2026-11-24", comercio="OTRO COMERCIO")], [factura("901", "2026-11-23")])
    assert de_cargos(filas) == {}


def test_una_factura_ya_emparejada_sigue_con_su_cargo_y_no_sirve_para_otro():
    facturas = [factura("901", "2026-11-23", cargo="g1")]
    filas = de_cargos(cruzar("adobe", [cargo("g1", "2026-11-24"), cargo("g2", "2026-11-24")], facturas))
    assert filas["g1"]["estado"] == "emparejado" and filas["g2"]["estado"] == "sin_factura"


def test_un_cargo_sin_valor_o_sin_fecha_queda_para_revisar():
    filas = de_cargos(cruzar("adobe", [cargo("g1", "", importe="abc")], [factura("901", "2026-11-23")]))
    assert filas["g1"]["estado"] == "por_revisar"


# --- Lo que el registro recuerda del cruce ---------------------------------------------------------------------------

def test_el_registro_anota_el_cargo_una_vez_y_aprende_la_tarjeta_y_el_dia(tmp_path):
    from datetime import date

    r = Registro(tmp_path / "facturas.sqlite")
    r.guardar("adobe", A, "c-901", {"fecha": date(2026, 11, 23), "numero": "901", "moneda": "USD", "total": "10.70"}, "a.pdf")
    assert r.para_cruce("adobe")[0]["cargo"] is None
    assert r.anotar_cruce("adobe", "c-901", "g1", "1111", 24) is True
    assert r.anotar_cruce("adobe", "c-901", "g1", "1111", 24) is False  # el mismo cargo no cuenta dos veces
    assert r.para_cruce("adobe")[0]["cargo"] == "g1"
    assert r.conocidas("adobe") == [{"cuenta": A, "tarjeta": "1111", "dia": 24, "veces": 1}]


def test_si_el_cargo_no_trae_moneda_queda_por_revisar_y_si_la_trae_distinta_no_empareja():
    sin = de_cargos(cruzar("adobe", [cargo("g1", "2026-11-24", moneda="")], [factura("901", "2026-11-23")]))
    assert sin["g1"]["estado"] == "por_revisar" and sin["g1"]["cuenta"] is None
    otra = de_cargos(cruzar("adobe", [cargo("g1", "2026-11-24", moneda="EUR")], [factura("901", "2026-11-23")]))
    assert otra["g1"]["estado"] == "sin_factura"
