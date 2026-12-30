"""El lote completo con CSV como los de Chase y las pestañas CC y ChK. Todo es inventado."""

import json
from collections import Counter
from datetime import date
from decimal import Decimal

import pytest
from caso_llc import crear_caso, extractos
from chase import comprobar_saldos, leer_csv
from comparar import rellenos_de
from inventario import leer_hoja
from libro_llc import cuadre_mensual
from t4 import LoteDetenido, huella

from finanzas import Caso

HOY = date(2026, 12, 15)


@pytest.fixture
def base(tmp_path):
    return crear_caso(tmp_path / "caso", HOY)


def correr(base, hoy=HOY):
    return Caso(base, hoy).correr("todo")


def por_texto(resultado, texto):
    return [f for f in resultado["t4"]["filas"] if texto in f["descripcion"]]


def test_el_lote_entra_completo_y_verificado(base):
    original = huella(base / "entrada/libro.xlsx")
    r = correr(base)
    assert r["t4"]["estado"] == "entregado" and r["verificacion"]["estado"] == "verificada"
    assert Counter(f["disposicion"] for f in r["t4"]["filas"]) == {"nuevo": 16, "repetido": 2, "pendiente": 5}
    assert huella(base / "entrada/libro.xlsx") == original
    # sin importe, de hoy, tardía, el segundo café idéntico y el segundo abono idéntico
    assert sorted(f["regla"] for f in r["t4"]["filas"] if f["disposicion"] == "pendiente") == ["R-002", "R-003", "R-004", "R-006", "R-006"]


def test_cada_columna_recibe_lo_suyo(base):
    correr(base)
    cc = leer_hoja(base / "salida/copia.xlsx", "CC").filas
    letra = {n: l for l, n in cc[1].items()}
    vuelo = next(f for f in cc.values() if f.get(letra["Description"]) == "AEROLINEA FARO FICTICIA 551")
    ver = lambda n: vuelo.get(letra[n])
    assert [ver(n) for n in ("PIC", "Card", "New category", "Sub-Cat", "Vendor", "Country", "Receipt", "PO#", "MPO#", "Acct")] == \
        ["TB", "0202", "6000 Viajes", "Pasajes aéreos", "Aerolínea", "USA", "Yes", "Internal", "Internal", "TB # 0202"]
    assert ver("Amount") == -200.0 and isinstance(ver("Post Date"), float) and ver("MonthKey") == 46357.0
    assert all(ver(n) is None for n in ("Action", "Points & Rewards", "Asset Registry", "ID PU Code"))
    chk = leer_hoja(base / "salida/copia.xlsx", "ChK").filas
    letra = {n: l for l, n in chk[1].items()}
    prestamo = next(f for f in chk.values() if f.get(letra["Description"]) == "INTUIT FINANCING")
    assert prestamo[letra["Notes"]].startswith("Split") and letra["Vendor"] not in prestamo and prestamo[letra["Country/City"]] == "USA"


def test_colores_de_lo_nuevo_y_marcas_de_daniel(base):
    correr(base)
    copia = base / "salida/copia.xlsx"
    for hoja, ultima, primera_auxiliar in (("CC", "S", "T"), ("ChK", "P", "Q")):
        color = rellenos_de(copia, hoja)
        assert {color.get((2, c)) for c in ("A", "H", ultima)} == {"FFC000"} and (2, primera_auxiliar) not in color
    filas, color = leer_hoja(copia, "CC").filas, rellenos_de(copia, "CC")
    ultima = max(filas)
    assert filas[ultima]["E"] == "PATINETE FICTICIO" and filas[ultima]["S"] == "ADM-01"  # R-160 y R-201
    assert {color[ultima, c] for c in ("A", "S", "AB")} == {"FFFF00"}                     # R-202
    fechas = [filas[n]["D"] for n in sorted(filas) if n > 1]
    assert fechas == sorted(fechas, reverse=True)                                          # INV-03


def test_repetir_no_duplica_y_las_dudas_siguen_abiertas(base):
    uno = correr(base)
    antes = huella(base / "salida/copia.xlsx")
    dos = correr(base)
    assert dos["t4"]["estado"] == "sin_cambios" and huella(base / "salida/copia.xlsx") == antes
    assert [f["id"] for f in dos["t4"]["dudas"]] == [f["id"] for f in uno["t4"]["dudas"]] != []
    assert not [f for f in dos["t4"]["filas"] if f["disposicion"] == "nuevo"]


def test_daniel_confirma_o_cierra(base):
    r = correr(base)
    cafe = next(f for f in por_texto(r, "LOCAL 9") if f["disposicion"] == "pendiente")
    tardio = por_texto(r, "TARDIO")[0]
    duda = r["t4"]["dudas"][0]
    caso = Caso(base, HOY)
    caso.decidir("t4", cafe["id"], "confirmar", "", "son dos cafés", "Daniel")
    caso.decidir("t4", tardio["id"], "cerrar", "", "no corresponde", "Daniel")
    caso.decidir("t4", duda["id"], "confirmar", "", "revisado", "Daniel")
    r = correr(base)
    assert r["t4"]["estado"] == "entregado" and [f["id"] for f in r["t4"]["filas"] if f["disposicion"] == "nuevo"] == [cafe["id"]]
    assert por_texto(r, "TARDIO")[0]["disposicion"] == "omitido" and duda["id"] not in [f["id"] for f in r["t4"]["dudas"]]
    with pytest.raises(ValueError):
        caso.decidir("t4", "CC-20261201-000000", "confirmar", "", "", "Daniel")


def test_un_cargo_aplazado_entra_cuando_trae_importe(base):
    correr(base)
    ruta = base / "entrada/tarjeta.csv"
    ayer = "12/14/2026"
    texto = ruta.read_text(encoding="utf-8")
    ruta.write_text(texto.replace(f"0303,{ayer},,HOTEL PUERTO FICTICIO,Travel,Sale,,", f"0303,{ayer},{ayer},HOTEL PUERTO FICTICIO,Travel,Sale,-60.00,"), encoding="utf-8")
    r = correr(base, date(2026, 12, 16))
    assert {f["descripcion"] for f in r["t4"]["filas"] if f["disposicion"] == "nuevo"} == {"HOTEL PUERTO FICTICIO", "CAFE FARO LOCAL 4"}


def test_vuelos_y_millas_reciben_el_formato_nuevo(base):
    r = correr(base)
    (caso,), vuelos = r["t9"]["casos"], {v["motivo"]: v["estado"] for v in r["t6"]["vuelos"]}
    assert caso["estado"] == "propuesto" and caso["abono"].startswith("CC-")
    assert sorted(vuelos.values()) == ["fuera", "por_revisar", "por_volar"]


def test_el_informe_dice_de_que_movimiento_habla(base):
    correr(base)
    informe = (base / "salida/INFORME.md").read_text(encoding="utf-8")
    assert "COMERCIO NUNCA VISTO" in informe and "[R-004]" in informe and "U-09" in informe


def test_i3_el_saldo_tiene_que_encadenar(base):
    ruta = base / "entrada/corriente.csv"
    lineas = ruta.read_text(encoding="utf-8").splitlines(keepends=True)
    ruta.write_text("".join(l for l in lineas if "ZELLE" not in l), encoding="utf-8")  # falta una línea del banco
    r = correr(base)
    assert r["t4"]["estado"] == "detenido" and "I-3" in r["t4"]["motivo"] and r["t9"]["estado"] == "en_espera"


def test_i3_compara_con_el_saldo_del_libro(tmp_path):
    ruta = tmp_path / "c.csv"
    ruta.write_text(extractos(HOY)["corriente"], encoding="utf-8")
    filas = leer_csv(ruta, "corriente")
    comprobar_saldos(filas, Decimal("1000.00"), date(2026, 11, 25))
    with pytest.raises(LoteDetenido):
        comprobar_saldos(filas, Decimal("999.00"), date(2026, 11, 25))


def test_i4_cuadre_por_cuenta_y_mes(base):
    correr(base)
    lote = Caso(base, HOY).lote
    antes, copia = lote.leer_libro(base / "entrada/libro.xlsx"), lote.leer_libro(base / "salida/copia.xlsx")
    assert cuadre_mensual(copia, copia) == []
    assert cuadre_mensual(antes, copia) == [("corriente", "2026-12"), ("tarjeta", "2026-12")]


@pytest.mark.parametrize("cambio", [("Post Date", "Posted"), ("Amount,Memo", "Memo,Amount"), ("12/12/2026", "2026-12-12")])
def test_r099_un_csv_que_no_se_reconoce_detiene_todo(base, cambio):
    ruta = base / "entrada/tarjeta.csv"
    ruta.write_text(ruta.read_text(encoding="utf-8").replace(*cambio), encoding="utf-8")
    r = correr(base)
    assert r["t4"]["estado"] == "detenido" and "R-099" in r["t4"]["motivo"] and not (base / "salida/informe").exists()


def test_la_coma_de_mas_de_la_cuenta_corriente(base):
    ruta = base / "entrada/corriente.csv"
    cabeza, *resto = ruta.read_text(encoding="utf-8").splitlines()
    ruta.write_text("\n".join([cabeza, *(l + "," for l in resto)]) + "\n", encoding="utf-8")
    assert correr(base)["t4"]["estado"] == "entregado"


def test_un_encabezado_cambiado_en_el_libro_detiene_todo(base):
    from openpyxl import load_workbook
    libro = load_workbook(base / "entrada/libro.xlsx")
    libro["CC"]["J1"] = "Categoría nueva"
    libro.save(base / "entrada/libro.xlsx")
    r = correr(base)
    assert r["t4"]["estado"] == "detenido" and "encabezados" in r["t4"]["motivo"]


def test_unas_reglas_rotas_detienen_todo(base):
    ruta = base / "entrada/reglas.json"
    reglas = json.loads(ruta.read_text(encoding="utf-8"))
    reglas["catalogo"].pop("6200 Comidas")
    ruta.write_text(json.dumps(reglas), encoding="utf-8")
    r = correr(base)
    assert r["t4"]["estado"] == "detenido" and "catálogo" in r["t4"]["motivo"]
