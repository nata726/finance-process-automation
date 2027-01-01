"""El comprobador de puntos, probado en la página real y sin conexión. Los resultados se escribieron a mano."""

import csv
import io
import os
from pathlib import Path

import pytest

os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(Path.home() / "hermes-ensayo-t4/navegadores"))

from playwright.sync_api import sync_playwright

PAGINA = Path(__file__).resolve().parents[1] / "integraciones" / "puntos" / "comprobador.html"
HOY = "2026-12-21"
AJUSTES = {"hoy": HOY, "programas": {"lifemiles": {"espera": 8, "meses": 12, "empresa": False},
                                     "aadvantage": {"espera": 5, "meses": 12, "empresa": True}}}


@pytest.fixture(scope="module")
def navegador():
    with sync_playwright() as pw:
        abierto = pw.chromium.launch(headless=True)
        yield abierto
        abierto.close()


@pytest.fixture
def pagina(navegador):
    contexto = navegador.new_context(accept_downloads=True)
    hoja = contexto.new_page()
    hoja.pedidos, hoja.errores = [], []
    hoja.on("request", lambda r: hoja.pedidos.append(r.url))
    hoja.on("pageerror", lambda e: hoja.errores.append(str(e)))
    hoja.goto(PAGINA.as_uri())
    yield hoja
    assert hoja.errores == []
    contexto.close()


def vuelo(**cambios):
    return {"id": "V", "viajero": "Viajero A", "titular": "", "programa": "lifemiles", "fecha": "2026-11-12",
            "ruta": ["BOG", "CTG"], "tiquete": "", "estado": "", "tipo": "", **cambios}


def fila(**cambios):
    return {"fecha": "2026-11-12", "concepto": "Vuelo", "ruta": ["BOG", "CTG"], "tiquete": "", "millas": 500, **cambios}


def cuenta(filas=(), **cambios):
    return {"programa": "lifemiles", "dueno": "Viajero A", "desde": "2026-01-01", "hasta": HOY,
            "filas": list(filas), "mesesSinDetalle": [], **cambios}


def evaluar(pagina, vuelos, cuentas):
    salida = pagina.evaluate("([v, c, a]) => Comprobador.evaluar(v, c, a)", [vuelos, cuentas, AJUSTES])
    return [r["resultado"] for r in salida], salida


T1, T2 = "1340000000001", "1340000000002"


@pytest.mark.parametrize("cambios, cuentas, esperado", [
    ({}, [cuenta([fila()])], "registrado"),
    ({"tiquete": T1}, [cuenta([fila(tiquete=T1, fecha="2026-11-15")])], "registrado"),
    ({"tiquete": T1}, [cuenta([fila(tiquete="134-0000000001", ruta=None)])], "registrado"),
    ({"tiquete": T1}, [cuenta([fila(tiquete=T1), fila(tiquete=T1, concepto="Bono", millas=50)])], "registrado"),
    ({}, [cuenta()], "no_registrado"),
    ({"tiquete": T1}, [cuenta([fila(tiquete=T2)])], "no_registrado"),
    ({"fecha": "2026-12-13"}, [cuenta()], "pronto"),
    ({"fecha": "2026-12-12"}, [cuenta()], "no_registrado"),
    ({"fecha": "2027-01-10"}, [cuenta()], "pronto"),
    ({}, [], "no_se_sabe"),
    ({}, [cuenta(desde="2026-12-01")], "no_se_sabe"),
    ({}, [cuenta(hasta="2026-11-15")], "no_se_sabe"),
    ({}, [cuenta(mesesSinDetalle=["2026-11"])], "no_se_sabe"),
    ({}, [cuenta(dueno="Viajero B")], "no_se_sabe"),
    ({}, [cuenta([fila(), fila()])], "revisar"),
    ({"tiquete": T1}, [cuenta([fila(tiquete=T1, ruta=["CTG", "BOG"])])], "revisar"),
    ({}, [cuenta([fila(fecha="2026-11-14")])], "revisar"),
    ({}, [cuenta([fila(ruta=None)])], "revisar"),
    ({}, [cuenta([fila(millas=0)])], "revisar"),
    ({}, [cuenta([fila(millas=-5000)])], "revisar"),
    ({"tiquete": T1}, [cuenta([fila(tiquete=T1)], dueno="Viajero B")], "revisar"),
    ({"titular": "Viajero C"}, [cuenta()], "revisar"),
    ({"fecha": None}, [cuenta()], "revisar"),
    ({"ruta": None}, [cuenta()], "revisar"),
    ({"viajero": ""}, [cuenta()], "revisar"),
    ({"programa": None}, [cuenta()], "revisar"),
    ({"estado": "Cancelado"}, [cuenta()], "no_aplica"),
    ({"tipo": "hotel"}, [cuenta()], "no_aplica"),
])
def test_tabla_de_decision(pagina, cambios, cuentas, esperado):
    assert evaluar(pagina, [vuelo(**cambios)], cuentas)[0] == [esperado]


def test_american_exige_mirar_las_dos_cuentas(pagina):
    v = vuelo(programa="aadvantage")
    empresa = cuenta(programa="aadvantage", dueno="empresa")
    personal = cuenta(programa="aadvantage")
    assert evaluar(pagina, [v], [empresa])[0] == ["no_se_sabe"]
    assert evaluar(pagina, [v], [personal])[0] == ["no_se_sabe"]
    assert evaluar(pagina, [v], [empresa, personal])[0] == ["no_registrado"]
    assert evaluar(pagina, [v], [empresa, {**personal, "filas": [fila()]}])[0] == ["registrado"]


def test_una_linea_no_confirma_dos_vuelos(pagina):
    assert evaluar(pagina, [vuelo(), vuelo(id="W")], [cuenta([fila()])])[0] == ["revisar", "revisar"]


def test_dos_vuelos_el_mismo_dia_no_se_confunden(pagina):
    vuelta = vuelo(id="W", ruta=["CTG", "BOG"])
    assert evaluar(pagina, [vuelo(), vuelta], [cuenta([fila()])])[0] == ["registrado", "no_registrado"]


def test_dice_hasta_cuando_se_reclama(pagina):
    _, salida = evaluar(pagina, [vuelo(), vuelo(id="W", fecha="2025-11-12")],
                        [cuenta(desde="2025-01-01")])
    assert salida[0]["limite"] == "2027-11-12" and "venció" not in salida[0]["motivo"]
    assert salida[1]["limite"] == "2026-11-12" and "venció" in salida[1]["motivo"]


@pytest.mark.parametrize("texto, orden, esperado", [
    ("2026-12-03", "dm", "2026-12-03"), ("03/12/2026", "dm", "2026-12-03"), ("03/12/2026", "md", "2026-03-12"),
    ("25/12/2026", "md", "2026-12-25"), ("3 dic 2026", "dm", "2026-12-03"), ("3 de diciembre de 2026", "dm", "2026-12-03"),
    ("Dec 3, 2026", "md", "2026-12-03"), ("December 3 2026", "md", "2026-12-03"), ("31/02/2026", "dm", None), ("hola", "dm", None),
])
def test_fechas_en_espanol_e_ingles(pagina, texto, orden, esperado):
    assert pagina.evaluate("([t, o]) => Comprobador.leerFecha(t, o)", [texto, orden]) == esperado


def leer(pagina, texto, orden="dm"):
    return pagina.evaluate("([t, o]) => Comprobador.leerActividad(t, o)", [texto, orden])


def test_actividad_en_tabla_con_un_mes_que_solo_trae_el_total(pagina):
    salida = leer(pagina, "Mes;Fecha;Tipo;Concepto;Ruta;Ticket/PNR;Millas\n"
                  "2026-11;12/11/2026;Acumulación;Vuelo;BOG-CTG;1340000000001;1.234\n"
                  "2026-09;;Acumulación;Total del mes;;;2.000\n2026-08;;Acumulación;Total del mes;;;0\n")
    assert [(f["fecha"], f["ruta"], f["tiquete"], f["millas"]) for f in salida["filas"]] == \
        [("2026-11-12", ["BOG", "CTG"], T1, 1234)]
    assert salida["mesesSinDetalle"] == ["2026-09"] and salida["sinEntender"] == []


def test_mes_cuyo_total_no_cuadra_queda_sin_detalle(pagina):
    base = "Mes;Fecha;Ruta;Millas\n2026-11;12/11/2026;BOG-CTG;500\n2026-11;;;{}\n"
    assert leer(pagina, base.format("500"))["mesesSinDetalle"] == []
    assert leer(pagina, base.format("900"))["mesesSinDetalle"] == ["2026-11"]


def test_actividad_copiada_como_texto(pagina):
    salida = leer(pagina, "Mi cuenta\nDiciembre 2026\n3 dic 2026\nVuelo AV 8520\nBOG - MDE\nTiquete 1340000000001\n+1.234 millas\n"
                  "5 dic 2026 Tarjeta de crédito +300 millas\nSeptiembre 2026 2.000 millas\n")
    assert [(f["fecha"], f["ruta"], f["tiquete"], f["millas"]) for f in salida["filas"]] == \
        [("2026-12-03", ["BOG", "MDE"], T1, 1234), ("2026-12-05", None, "", 300)]
    assert salida["mesesSinDetalle"] == ["2026-09"] and salida["sinEntender"] == ["Mi cuenta"]


def test_lo_que_no_entiende_lo_cuenta(pagina):
    salida = leer(pagina, "Fecha;Ruta;Millas\n12/11/2026;BOG-CTG;muchas\nayer;BOG-CTG;500\n")
    assert salida["filas"] == [] and len(salida["sinEntender"]) == 2


def test_vuelos_desde_la_hoja_o_desde_otro_sistema(pagina):
    leer_vuelos = "t => Comprobador.leerVuelos(t, 'dm').vuelos.map(v => [v.programa, v.fecha, v.ruta, v.viajero])"
    esperado = [["aadvantage", "2026-12-02", ["MIA", "DFW"], "Viajero B"]]
    assert pagina.evaluate(leer_vuelos, "Viajero\tPrograma\tFecha del vuelo\tRuta\nViajero B\tAmerican\t02/12/2026\tMIA-DFW") == esperado
    assert pagina.evaluate(leer_vuelos, 'viajero,programa,fecha,origen,destino\n"Viajero B",AAdvantage,2026-12-02,mia,dfw') == esperado
    assert pagina.evaluate(leer_vuelos, '[{"viajero":"Viajero B","programa":"AAdvantage","fecha":"2026-12-02","ruta":"MIA-DFW"}]') == esperado


ESPERADO = {"V-01": "Registrado", "V-02": "Registrado", "V-03": "No registrado", "V-04": "Todavía es pronto",
            "V-05": "No se puede saber", "V-06": "Registrado", "V-07": "Registrado", "V-08": "No registrado",
            "V-09": "No se puede saber", "V-10": "Revisar", "V-11": "No aplica", "V-12": "Todavía es pronto"}


def descargar(pagina):
    with pagina.expect_download() as espera:
        pagina.get_by_role("button", name="Descargar resultado").click()
    return Path(espera.value.path()).read_text(encoding="utf-8-sig")


def test_el_ejemplo_completo_en_pantalla_y_en_el_archivo(pagina):
    pagina.get_by_role("button", name="Ver con un ejemplo").click()
    en_pantalla = {r.get_attribute("data-id"): r.get_attribute("data-resultado") for r in pagina.locator("[data-id]").all()}
    assert en_pantalla == ESPERADO
    texto = descargar(pagina)
    assert {f["id"]: f["resultado"] for f in csv.DictReader(io.StringIO(texto))} == ESPERADO
    # El archivo descargado sirve como lista de vuelos en la siguiente revisión.
    assert pagina.evaluate("t => Comprobador.leerVuelos(t, 'dm').vuelos.length", texto) == 12
    assert [p for p in pagina.pedidos if not p.startswith(("file:", "blob:"))] == []


def test_uso_a_mano(pagina):
    pagina.get_by_label("Lista de vuelos").fill("id;viajero;programa;fecha;ruta\nX;Viajero A;LifeMiles;12/11/2026;BOG-CTG")
    assert pagina.locator('[data-id="X"]').get_attribute("data-resultado") == "No se puede saber"
    pagina.get_by_label("Una persona").check()
    pagina.get_by_label("Nombre del titular").fill("viajero a")
    pagina.get_by_label("Desde").fill("2026-11-01")
    pagina.get_by_label("Hasta", exact=True).fill(HOY)
    pagina.get_by_label("Fecha de la revisión").fill(HOY)
    pagina.get_by_label("Actividad copiada").fill("12 nov 2026\nBOG - CTG\n+500 millas")
    pagina.get_by_role("button", name="Agregar actividad").click()
    assert pagina.locator('[data-id="X"]').get_attribute("data-resultado") == "Registrado"
    pagina.get_by_role("button", name="Quitar").click()
    assert pagina.locator('[data-id="X"]').get_attribute("data-resultado") == "No se puede saber"


def test_texto_malicioso_no_se_ejecuta_ni_llega_como_formula(pagina):
    malo = "<img src=x onerror=window.mal=1>"
    pagina.get_by_label("Lista de vuelos").fill(f"id;viajero;programa;fecha;ruta\n=HYPERLINK(1);{malo};LifeMiles;12/11/2026;BOG-CTG")
    assert pagina.locator("#resultado img").count() == 0 and pagina.evaluate("window.mal") is None
    fila_csv = next(csv.DictReader(io.StringIO(descargar(pagina))))
    assert fila_csv["id"] == "'=HYPERLINK(1)" and fila_csv["viajero"] == malo


def test_la_pagina_no_puede_conectarse(pagina):
    assert pagina.evaluate("fetch('https://ejemplo.invalid').then(() => 'salió', () => 'bloqueado')") == "bloqueado"
    politica = pagina.locator('meta[http-equiv="Content-Security-Policy"]').get_attribute("content")
    assert "default-src 'none'" in politica and "http" not in politica
