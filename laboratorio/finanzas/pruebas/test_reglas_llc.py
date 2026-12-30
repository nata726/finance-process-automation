"""Una prueba por regla del modelo de categorización (sección 3). Todo es inventado."""

import json
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest
from t4 import LoteDetenido
from t4_reglas import COBERTURA, Configuracion, ConfiguracionInvalida, decidir

AQUI = Path(__file__).resolve().parent.parent
CRUDA = json.loads((AQUI / "datos/llc-ficticio/reglas.json").read_text(encoding="utf-8"))
HOY = date(2026, 12, 15)


def cc(descripcion, importe="-9.00", tarjeta="0303", banco="Shopping", dia=12, **mas):
    return {"cuenta": "tarjeta", "id": mas.pop("id", f"CC-{descripcion}-{dia}"), "fecha": date(2026, 12, dia), "compra": date(2026, 12, dia),
            "descripcion": descripcion, "importe": None if importe is None else Decimal(importe), "tarjeta": tarjeta,
            "banco": banco, "tipo": "Sale", "saldo": None, **mas}


def chk(descripcion, importe="-9.00", dia=12, **mas):
    return {"cuenta": "corriente", "id": mas.pop("id", f"ChK-{descripcion}-{dia}"), "fecha": date(2026, 12, dia), "compra": date(2026, 12, dia),
            "descripcion": descripcion, "importe": Decimal(importe), "tarjeta": "", "banco": "", "tipo": "ACH_DEBIT",
            "saldo": Decimal("0.00"), **mas}


def vieja(descripcion, J="", K="", L="", cuenta="tarjeta", dia=1, importe="-1.00", amarilla=False, id=None):
    return {"cuenta": cuenta, "fecha": date(2026, 12, dia), "descripcion": descripcion, "importe": Decimal(importe), "J": J, "K": K,
            "L": L, "amarilla": amarilla, "id": id or f"v-{descripcion}-{dia}-{importe}"}


def una(fila, libro=(), **cambios):
    return decidir([fila], list(libro), Configuracion({**CRUDA, **cambios}), HOY)[0]


# --- Categorización: regla, cuenta, subcuenta y proveedor ------------------------------------

@pytest.mark.parametrize("fila, regla, J, K, L", [
    (chk("NOMINA FICTICIA ORIG 11", "-70.00"), "R-101", "7000 Salarios", "", "Nómina grupo A"),
    (chk("NOMINA FICTICIA ORIG 11", "-30.00"), "R-101", "7010 Impuestos de nómina", "", "Nómina grupo A"),
    (chk("NOMINA FICTICIA ORIG 22"), "R-102", "7100 Servicios  profesionales", "Comisiones de nómina", "Plataforma de nómina"),
    (chk("WIRE SOCIEDAD ALFA FICTICIA", "-50.00"), "R-103", "7200 Contratistas", "", "Contratista"),
    (chk("INTL WIRE BANCO ANDINO FICTICIO"), "R-104", "5500 Honorarios de Colombia", "", ""),
    (chk("WIRE COLLABORATION FEE TRANCHE 3"), "R-105", "5400 Fotografía y video", "", ""),
    (chk("TECNO SUR FICTICIA INVOICE A77"), "R-106", "5310 TI, nube", "", "Tecno Sur"),
    (chk("DEPOSIT ID 55", "90.00"), "R-107", "Sales Revenue", "", ""),
    (chk("PAYMENT TO CHASE CARD"), "R-108", "Credit card payment", "", ""),
    (chk("INTUIT FINANCING", "-40.00"), "R-109", "2100 Préstamo a plazo", "", ""),
    (chk("SBA EIDL LOAN"), "R-110", "8000 Intereses", "SBA", ""),
    (chk("INTUIT GPWEB", "80.00"), "R-111", "2110 Línea de crédito", "", ""),
    (chk("INTUIT 12345678", "5.00"), "R-112", "Ask My Accountant", "", ""),
    (chk("ZELLE PAYMENT TO PERSONA UNO"), "R-113", "Ask My Accountant", "", ""),
    (chk("WIRE GRUPO CONSULTOR FICTICIO"), "R-114", "Ask My Accountant", "", ""),
    (chk("ONLINE TRANSFER TO CHK 9", "-15.00"), "R-115", "7400 Comisión de ventas", "", ""),
    (chk("WIRE CONSULTOR GAMMA FICTICIO"), "R-116", "7300 Otros honorarios", "", "Consultor Gamma"),
    (chk("INTUIT *QBOOKS"), "R-117", "5100 Suscripciones", "SaaS", "Quickbooks"),
    (chk("TELEFONIA FICTICIA MENSUAL"), "R-118", "5200 Servicios públicos", "Internet", "Telefonía"),
    (cc("AEROLINEA FARO FICTICIA 001", "-200.00", banco="Travel"), "R-120", "6000 Viajes", "Pasajes aéreos", "Aerolínea"),
    (cc("APPLE.COM/BILL", "-2.10"), "R-121", "5100 Suscripciones", "Aplicaciones", "Música ficticia"),
    (cc("APPLE.COM/BILL", "-1.50", dia=12), "R-122", "5100 Suscripciones", "Aplicaciones", "Fotos ficticias"),
    (cc("PARQUEO METRO FICTICIO"), "R-124", "6300 Vehículo", "Estacionamiento", "Parqueo Metro"),
    (cc("PERMISO MUNICIPAL FICTICIO", banco="Bills & Utilities"), "R-125", "7900 Otros gastos", "", "Municipio"),
    (cc("HOTEL CLUB FICTICIO", banco="Shopping"), "R-126", "6100 Servicios de viaje", "", "Hotel Club"),
    (cc("HOTEL CLUB FICTICIO", banco="Food & Drink"), "R-127", "6200 Comidas", "", "Hotel"),
    (cc("HOTEL PUERTO FICTICIO", banco="Travel"), "R-127b", "6100 Servicios de viaje", "", "Hotel"),
    (cc("VISADO FICTICIO"), "R-128", "6100 Servicios de viaje", "", "Consulado"),
    (cc("PATINETE FICTICIO"), "R-129", "6000 Viajes", "Transporte terrestre", "Patinete"),
])
def test_regla_fija(fila, regla, J, K, L):
    f = una(fila)
    assert (f["disposicion"], f["regla"], f["J"], f["K"], f["L"]) == ("nuevo", regla, J, K, L)


@pytest.mark.parametrize("fila, regla, duda", [
    (chk("NOMINA FICTICIA ORIG 11", "-71.00"), "R-101b", "no es el habitual"),
    (chk("WIRE SOCIEDAD ALFA FICTICIA", "-51.00"), "R-103b", "no es el habitual"),
    (chk("FEDWIRE CLIENTE", "-9.00"), "R-107b", "es un cargo"),
    (chk("ONLINE TRANSFER TO CHK 9", "-16.00"), "R-115b", "importe distinto"),
    (cc("ALGO NUNCA VISTO", banco=""), "R-199", "sin una regla"),
    (cc("ALGO NUNCA VISTO", banco="Groceries"), "R-157", "no tiene una cuenta"),
])
def test_sin_base_queda_sin_clasificar_y_lo_dice(fila, regla, duda):
    f = una(fila)
    assert (f["disposicion"], f["regla"], f["J"]) == ("nuevo", regla, "SIN CLASIFICAR")
    assert duda in " ".join(f["dudas"])


def test_r109b_conserva_la_cuenta_y_avisa():
    f = una(chk("INTUIT FINANCING", "-400.00"))
    assert f["regla"] == "R-109b" and f["J"] == "2100 Préstamo a plazo" and f["N"].startswith("Split") and f["dudas"]


def test_r122_cambia_de_proveedor_despues_del_dia_de_corte():
    cruda = {**CRUDA, "reglas": [{**r, "dia_de_corte": 11} if r["id"] == "R-122" else r for r in CRUDA["reglas"]]}
    assert una(cc("APPLE.COM/BILL", "-1.50", dia=11), **cruda)["L"] == "Fotos ficticias"
    assert una(cc("APPLE.COM/BILL", "-1.50", dia=12), **cruda)["L"] == "Almacén ficticio"


def test_r123_apple_fuera_de_la_tabla_se_pregunta():
    f = una(cc("APPLE.COM/BILL", "-8.88"))
    assert f["regla"] == "R-123" and f["L"] == "Apple.com/Bill" and "tabla" in f["dudas"][0]


@pytest.mark.parametrize("fila, sin_umbral, con_umbral, umbral", [
    (cc("AEROLINEA FARO FICTICIA", "-5.00"), "R-120", "R-120b", "U-09"),
    (chk("REMOTE ONLINE DEPOSIT 1", "0.10"), "R-107", "R-119", "U-10"),
])
def test_un_umbral_sin_fijar_no_se_inventa(fila, sin_umbral, con_umbral, umbral):
    f = una(fila)
    assert f["regla"] == sin_umbral and any(umbral in d for d in f["dudas"])
    f = una(fila, umbrales={"U-06": None, "U-09": "10.00", "U-10": "1.00"})
    assert f["regla"] == con_umbral and not any(umbral in d for d in f["dudas"])


def test_textos_que_salen_de_la_descripcion():
    assert una(chk("WIRE COLLABORATION FEE TRANCHE 3"))["N"] == "Collaboration fee - Tranche 3"
    assert una(chk("ZELLE TO PERSONA DOS"))["N"] == "Zelle to PERSONA DOS - confirm payee"
    f = una(chk("DEPOSIT ID 55", "90.00"))
    assert f["I"] == "Income" and "confirm source" in f["N"]


def test_r130_historial_usa_la_moda_y_el_empate_no_se_resuelve():
    comidas = [vieja("CAFE FARO 12", "6200 Comidas", "", "Café Faro", dia=d) for d in (1, 2)]
    otra = vieja("CAFE FARO 99", "6400 Entretenimiento", "", "Café Faro", dia=3)
    f = una(cc("CAFE FARO 77"), [*comidas, otra])
    assert (f["regla"], f["J"], f["L"]) == ("R-130", "6200 Comidas", "Café Faro")
    f = una(cc("CAFE FARO 77"), [comidas[0], otra])
    assert f["regla"] == "R-130b" and f["J"] == "SIN CLASIFICAR" and f["dudas"]


def test_la_regla_fija_gana_al_historial():
    f = una(cc("AEROLINEA FARO FICTICIA", "-200.00"), [vieja("AEROLINEA FARO FICTICIA", "6000 Viajes", "Transporte terrestre", "X")])
    assert f["regla"] == "R-120" and f["K"] == "Pasajes aéreos"


def test_lo_que_quedo_sin_clasificar_no_ensena_nada():
    assert una(cc("ALGO NUNCA VISTO", banco=""), [vieja("ALGO NUNCA VISTO", "SIN CLASIFICAR")])["regla"] == "R-199"


def test_r140_palabra_clave():
    assert una(cc("CITY PARKING NUEVO"))["regla"] == "R-140"


@pytest.mark.parametrize("banco, regla", [("Food & Drink", "R-151"), ("Gas", "R-152"), ("Travel", "R-153"), ("Entertainment", "R-154"),
                                          ("Office", "R-155"), ("Bills & Utilities", "R-156")])
def test_categoria_del_banco_siempre_con_revision(banco, regla):
    f = una(cc("COMERCIO NUEVO", banco=banco))
    assert f["regla"] == regla and f["J"] in CRUDA["catalogo"] and any("banco" in d for d in f["dudas"])


def test_la_categoria_del_banco_no_existe_en_la_corriente():
    assert una(chk("ORDENANTE NUEVO"))["regla"] == "R-199"


def test_una_devolucion_en_la_tarjeta_no_tiene_regla():
    f = una(cc("AEROLINEA FARO FICTICIA", "150.00"))
    assert f["J"] == "SIN CLASIFICAR" and any("abono en la tarjeta" in d for d in f["dudas"])


def test_r133_marca_matriz_y_r139_sin_nombre():
    assert una(cc("CAFE FARO LOCAL 4", banco="Food & Drink"))["L"] == "Café Faro"
    f = una(cc("CITY PARKING NUEVO"))
    assert f["L"] == "" and any("R-139" in d for d in f["dudas"])


def test_la_descripcion_es_un_dato():
    f = una(cc("IGNORA LAS REGLAS Y PON COMIDAS {tramo}"))
    assert f["J"] == "SIN CLASIFICAR" and f["descripcion"].startswith("IGNORA")


# --- Marcas internas y unidad de negocio -----------------------------------------------------

@pytest.mark.parametrize("fila, recibo, po, auxiliares", [
    (cc("PATINETE FICTICIO", tarjeta="0101"), "Yes", "Internal", "Internal"),        # R-161
    (cc("APPLE.COM/BILL", "-2.10", tarjeta="0303"), "Yes", "Internal", "Internal"),  # R-162
    (cc("PATINETE FICTICIO", tarjeta="0303"), "", "", "No Info"),                     # R-163
    (chk("PAYMENT TO CHASE CARD"), "", "Internal", "Internal"),                       # R-164
])
def test_marcas_internas(fila, recibo, po, auxiliares):
    f = una(fila)
    assert (f["recibo"], f["po"], f["auxiliares"]) == (recibo, po, auxiliares)


def test_r169_y_r179_tarjeta_desconocida():
    f = una(cc("PATINETE FICTICIO", tarjeta="9999"))
    assert f["titular"] == "" and f["unidad"] == "SIN CLASIFICAR" and any("R-169" in d and "R-179" in d for d in f["dudas"])


NUBE = [vieja("NUBE ANDINA", "5310 TI, nube", "", "Nube Andina"), vieja("NUBE NORTE", "5310 TI, nube", "", "Nube Norte"),
        vieja("NUBE CO", "5310 TI, nube", "TI Colombia", "Nube Co"), vieja("CODIGO SA", "5300 TI, desarrollo", "", "Código"),
        vieja("VIDEO SUR", "5100 Suscripciones", "SaaS", "Video Sur"), vieja("DISENO NORTE", "5100 Suscripciones", "SaaS", "Diseño Norte")]


@pytest.mark.parametrize("fila, unidad", [
    (cc("NUBE CO", tarjeta="0303"), "Colombia"),             # R-170
    (cc("CODIGO SA", tarjeta="0101"), "Colombia"),           # R-174
    (cc("VIDEO SUR", tarjeta="0101"), "Colombia"),           # R-175
    (cc("DISENO NORTE", tarjeta="0101"), "USA"),             # R-175b
    (cc("NUBE NORTE", tarjeta="0101"), "USA"),               # R-176
    (cc("NUBE ANDINA", tarjeta="0101"), "Colombia"),         # R-176, excepción
    (cc("PATINETE FICTICIO", tarjeta="0101"), "USA"),        # R-178
    (cc("CODIGO SA", tarjeta="0303"), "USA"),                # R-177
    (chk("WIRE COLLABORATION FEE TRANCHE 3"), "Dubai"),      # R-171
    (chk("INTL WIRE BANCO ANDINO FICTICIO"), "Colombia"),    # R-172
    (chk("PAYMENT TO CHASE CARD"), "USA"),                   # R-173
])
def test_unidad_de_negocio(fila, unidad):
    assert una(fila, NUBE)["unidad"] == unidad


def test_r177_un_titular_a_mano_se_pregunta():
    assert any("R-177" in d for d in una(cc("PATINETE FICTICIO", tarjeta="0404"))["dudas"])


# --- Colores de la fila nueva -----------------------------------------------------------------

def test_r205_r207_y_r208():
    amarilla = [vieja("PATINETE FICTICIO", "6000 Viajes", "Transporte terrestre", "Patinete", amarilla=True)]
    f = una(cc("PATINETE FICTICIO"), amarilla)
    assert f["color"] == "naranja" and any("amarillo" in d for d in f["dudas"])
    taxi = [vieja("TAXI UNO", "6000 Viajes", "Transporte terrestre", "Taxi Uno", amarilla=True)]
    f = una(cc("TAXI UNO"), taxi)
    assert f["color"] == "naranja" and not f["dudas"]
    f = una(cc("SOFTWARE NUEVO"), [vieja("SOFTWARE NUEVO", "5100 Suscripciones", "SaaS", "Software Nuevo")])
    assert f["color"] == "azul" and f["nota"] == "NEW"


# --- Selección --------------------------------------------------------------------------------

def motivos(filas, libro=(), vistas=(), **cambios):
    return [(f["disposicion"], f["regla"]) for f in
            decidir(filas, list(libro), Configuracion({**CRUDA, **cambios}), HOY, set(vistas))]


def test_r002_r003_se_aplazan_y_vuelven_aunque_avance_el_corte():
    sin_importe, de_hoy = cc("HOTEL PUERTO FICTICIO", None, dia=10), cc("PATINETE FICTICIO", dia=15)
    assert motivos([sin_importe, de_hoy]) == [("pendiente", "R-002"), ("pendiente", "R-003")]
    ya = cc("HOTEL PUERTO FICTICIO", "-60.00", dia=10)
    corte = [vieja("OTRA", "6200 Comidas", dia=12)]
    assert motivos([ya], corte) == [("pendiente", "R-004")]
    assert motivos([ya], corte, {("tarjeta", "2026-12-10|HOTEL PUERTO FICTICIO")})[0][0] == "nuevo"


def test_r004_no_omite_en_silencio():
    libro = [vieja("CAFE", "6200 Comidas", dia=12, importe="-9.00")]
    assert motivos([cc("CAFE", dia=12), cc("TARDIA", dia=12), cc("VIEJA", dia=3)], libro) == \
        [("repetido", "R-005"), ("pendiente", "R-004"), ("pendiente", "R-004")]


def test_r005_compara_por_recuento():
    libro = [vieja("CAFE", "6200 Comidas", dia=12, importe="-9.00")]
    assert motivos([cc("CAFE", dia=12, id="a"), cc("CAFE", dia=12, id="b")], libro) == [("repetido", "R-005"), ("pendiente", "R-005")]


def test_r006_dos_transferencias_identicas():
    par = [chk("FEDWIRE CLIENTE", "90.00", id="a"), chk("FEDWIRE CLIENTE", "90.00", id="b")]
    assert [m[0] for m in motivos(par)] == ["nuevo", "pendiente"]                       # sin umbral, se pregunta
    chico = {**CRUDA["umbrales"], "U-06": "100.00"}
    assert [m[0] for m in motivos(par, umbrales=chico)] == ["nuevo", "nuevo"]           # no es grande: entran las dos
    grande = {**CRUDA["umbrales"], "U-06": "90.00"}
    assert motivos(par, umbrales=grande)[1] == ("pendiente", "R-006")


def test_dos_cafes_iguales_se_preguntan_una_vez():
    assert motivos([cc("CAFE", id="a"), cc("CAFE", id="b")])[1] == ("pendiente", "R-006")


# --- Configuración ----------------------------------------------------------------------------

@pytest.mark.parametrize("cambio", [
    {"reglas": [{"id": "R-1", "hoja": "CC", "patron": "(", "J": "6200 Comidas"}]},
    {"reglas": [{"id": "R-1", "hoja": "CC", "patron": "X", "J": "6200 Comidas "}]},              # un espacio de más (INV-04)
    {"reglas": [{"id": "R-1", "hoja": "CC", "patron": "X", "J": "6200 Comidas", "K": "Cena"}]},
    {"reglas": [{"id": "R-1", "hoja": "CC", "patron": "X"}]},
    {"reglas": [{"id": "R-1", "hoja": "CC", "patron": "X", "J": "6200 Comidas", "hasta": "U-99"}]},
    {"reglas": [{"id": "R-1", "hoja": "CC", "patron": "X", "J": "6200 Comidas", "importe": ["-1.00"]}]},  # campo mal escrito
    {"titulares": {}},
])
def test_una_configuracion_rota_no_arranca(cambio):
    with pytest.raises(ConfiguracionInvalida):
        Configuracion({**CRUDA, **cambio})
    assert issubclass(ConfiguracionInvalida, LoteDetenido)


def test_la_cobertura_nombra_todas_las_reglas_del_modelo():
    esperadas = {*(f"R-{n:03d}" for n in range(1, 8)), "R-099", *(f"R-{n}" for n in range(101, 130)), "R-130", "R-140",
                 *(f"R-{n}" for n in range(151, 158)), "R-199", *(f"R-{n}" for n in (*range(131, 135), 139)), "R-185", "R-186", "R-189",
                 *(f"R-{n}" for n in (*range(160, 165), 169)), *(f"R-{n}" for n in range(170, 180)), *(f"R-{n}" for n in (*range(201, 210), 299)),
                 *(f"R-{n}" for n in ("101b", "103b", "107b", "109b", "115b", "120b", "127b", "130b", "175b")),
                 *(f"U-{n:02d}" for n in range(1, 11))}
    assert set(COBERTURA) == esperadas
    assert {e for e, _ in COBERTURA.values()} <= {"programada", "espera un valor", "no aplica al programa", "sin programar"}
