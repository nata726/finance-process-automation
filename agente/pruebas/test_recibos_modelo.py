"""El reporte de recibos contra los casos de su modelo (docs/procesos/1-recibos-pendientes/modelo-automatizado.md, sección 8).

Cada prueba lleva el número de su caso. Todo es inventado. Que pasen no valida el modelo: lo valida el Project Manager.
"""

import csv
import json
import os
from datetime import date

import pytest
from gastos_csv import falta_declarar, leer
from openpyxl import load_workbook
from reporte_gastos import pendientes_por_titular, reportar
from starlette.testclient import TestClient

from integraciones.cuentas.registro import Registro
from servicio.app import crear_app

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}
ENCABEZADOS = ["ID", "Date", "Expense", "Account", "Person", "Category", "PO", "Amount", "Currency", "Status", "Source"]
FALTA, TIENE, ESPERA = "Waiting for the receipt", "Matched", "Waiting for charge"
FUENTE = {"compania": "Compañía inventada", "formato_fecha": "mes/dia", "signo_del_cargo": "negativo"}


def fila(ident, fecha="2026-12-01", comercio="COMERCIO", importe="-10.00", estado=FALTA, persona="Persona Uno",
         tarjeta="1111", moneda="USD"):
    return [ident, fecha, comercio, f"Banco {tarjeta}", persona, "", "", importe, moneda, estado, "Bank charge"]


class Mesa:
    """El servicio completo sobre una carpeta de prueba: exportaciones, facturas bajadas y decisiones."""

    def __init__(self, base):
        self.base, self.gastos, self.hora = base, base / "gastos", 1_000
        self.gastos.mkdir()
        self.registro = Registro(base / "facturas.sqlite")

    def factura(self, numero, fecha, total, moneda="USD"):
        self.registro.guardar("adobe", "aa…@ejemplo.test", f"c-{numero}", {
            "fecha": date.fromisoformat(fecha), "numero": numero, "moneda": moneda, "total": total}, f"{numero}.pdf")

    def corte(self, *filas):
        self.hora += 100
        ruta = self.gastos / f"corte-{self.hora}.csv"
        with open(ruta, "w", encoding="utf-8", newline="") as archivo:
            csv.writer(archivo).writerows([ENCABEZADOS, *filas])
        os.utime(ruta, (self.hora, self.hora))
        return ruta

    def declarar(self, **cambios):
        (self.gastos / "fuente.json").write_text(json.dumps({**FUENTE, **cambios}), encoding="utf-8")

    def abrir(self):
        app = crear_app(self.base / "agente", CLAVE, hoy=lambda: date(2026, 12, 21), lector_millas=object(), practica=False,
                        registro_facturas=self.registro, carpeta_cruce=self.base / "salida/cruce", gastos_csv=str(self.gastos))
        return TestClient(app, headers=CON_CLAVE)


@pytest.fixture
def mesa(tmp_path):
    return Mesa(tmp_path)


def preparar(cliente):
    return cliente.post("/trabajos", data={"ruta": "reporte", "reporte": "recibos"}).json()


def pendientes(cliente):
    return cliente.get("/gastos/pendientes").json()


def hoja(ruta, nombre):
    return [list(f) for f in load_workbook(ruta)[nombre].iter_rows(values_only=True)]


# --- Caso 16: una fecha que se puede leer de dos maneras ---------------------------------------------------------------

def test_caso_16_una_fecha_ambigua_no_se_interpreta(mesa):
    leido = leer(mesa.corte(fila("a", "03/04/2026"), fila("b", "12/16/2026")))
    assert [(g["id"], g["fecha"]) for g in leido["gastos"]] == [("b", "2026-12-16")]
    assert (leido["fechas_ambiguas"], leido["ilegibles"]) == (1, 0) and "formato_fecha" in falta_declarar(leido)


@pytest.mark.parametrize("formato, esperada", [("mes/dia", "2026-03-04"), ("dia/mes", "2026-04-03")])
def test_caso_16_con_el_formato_declarado_se_lee_como_dice_la_fuente(mesa, formato, esperada):
    mesa.declarar(formato_fecha=formato)
    leido = leer(mesa.corte(fila("a", "03/04/2026")))
    assert leido["gastos"][0]["fecha"] == esperada and falta_declarar(leido) is None


def test_caso_16_una_fecha_que_contradice_el_formato_declarado_no_se_adivina(mesa):
    mesa.declarar(formato_fecha="dia/mes")
    leido = leer(mesa.corte(fila("a", "12/16/2026")))
    assert leido["gastos"] == [] and leido["ilegibles"] == 1


def test_caso_16_el_corte_se_detiene_lo_dice_y_al_declararlo_sigue(mesa):
    mesa.corte(fila("a", "03/04/2026"), fila("b"))
    cliente = mesa.abrir()
    detenida = preparar(cliente)
    assert detenida["estado"] == "detenido" and "fuente.json" in detenida["mensaje"]
    assert pendientes(cliente)["estado"] == "falta_declarar" and "total" not in pendientes(cliente)
    assert cliente.get("/cruce", params={"proveedor": "adobe"}).json()["estado"] == "falta_declarar"
    mesa.declarar()
    assert preparar(cliente)["estado"] == "por_revisar"  # el mismo archivo, ya declarado, no queda bloqueado


def test_una_declaracion_que_no_se_entiende_detiene_en_vez_de_ignorarse(mesa):
    ruta = mesa.corte(fila("a"))
    mesa.declarar(formato_fecha="como sea")
    assert "formato_fecha" in falta_declarar(leer(ruta))
    (mesa.gastos / "fuente.json").write_text("{", encoding="utf-8")
    assert "fuente.json" in falta_declarar(leer(ruta))


# --- Caso 20: los ocho estados del ERP y uno inventado ------------------------------------------------------------------

OCHO = {"pending_receipt": ("falta", ""), "pending_charge": ("espera_cargo", ""), "matched": ("tiene", ""),
        "amount_mismatch": ("otro", "importe_distinto"), "updated_mismatch": ("tiene", ""),
        "matched_without_receipt": ("otro", "sin_recibo_aceptado"), "needs_review": ("otro", "por_revisar"),
        "dismissed": ("descartado", "")}


def test_caso_20_cada_estado_queda_en_su_lugar_y_el_inventado_como_desconocido(mesa):
    leido = leer(mesa.corte(*(fila(e, estado=e) for e in OCHO), fila("raro", estado="Estado inventado")))
    assert {g["id"]: (g["recibo"], g["trato"]) for g in leido["gastos"]} == {**OCHO, "raro": ("otro", "")}
    r = pendientes_por_titular(leido["gastos"])
    assert (r["total"]["sin_recibo"], r["total"]["espera_cargo"], r["otros_estados"]) == (1, 1, 1)
    assert r["por_revisar"] == {"importe_distinto": 1, "por_revisar": 1} and r["confirmados_sin_recibo"] == 1


def test_caso_20_el_reporte_por_mes_tampoco_llama_desconocido_a_un_estado_conocido(mesa):
    gastos = leer(mesa.corte(*(fila(e, estado=e) for e in OCHO), fila("raro", estado="Estado inventado")))["gastos"]
    r = reportar(gastos, date(2026, 12, 1), date(2026, 12, 31))
    assert (r["otros_estados"], r["por_revisar"], r["confirmados_sin_recibo"]) == (1, 2, 1)


# --- Caso 21: tarjetas sin persona --------------------------------------------------------------------------------------

def test_caso_21_lo_que_no_tiene_titular_se_separa_por_tarjeta(mesa):
    mesa.corte(fila("a", persona=""), fila("b", persona="", tarjeta="2222"), fila("c", persona="", tarjeta="2222"), fila("d"))
    cliente = mesa.abrir()
    cuerpo = pendientes(cliente)
    assert cuerpo["sin_titular"] == 3 and cuerpo["total"]["titulares"] == 1
    assert cuerpo["sin_titular_por_tarjeta"] == [{"tarjeta": "••2222", "sin_recibo": 2}, {"tarjeta": "••1111", "sin_recibo": 1}]
    resumen = hoja(cliente.post("/gastos/pendientes/exportar").json()["excel"], "Por titular")
    assert [f[1:4] for f in resumen[1:]] == [["Persona Uno", "1111", 1], ["Sin titular", "2222", 2], ["Sin titular", "1111", 1],
                                             ["Total", None, 4]]


# --- Caso 22: lo que quizá nunca tenga recibo ---------------------------------------------------------------------------

def test_caso_22_pagos_intereses_y_reembolsos_se_muestran_aparte_y_siguen_en_el_total(mesa):
    mesa.declarar()
    mesa.corte(fila("a"), fila("pago", comercio="Payment Thank You - Web", importe="500.00"),
               fila("interes", comercio="PURCHASE INTEREST CHARGE", importe="-7.00"), fila("vuelve", importe="20.00"))
    cliente = mesa.abrir()
    cuerpo = pendientes(cliente)
    assert cuerpo["total"]["sin_recibo"] == 4
    assert cuerpo["aparte"] == {"interes": 1, "pago_tarjeta": 1, "reembolso": 1}
    aparte = hoja(cliente.post("/gastos/pendientes/exportar").json()["excel"], "Aparte")
    assert sorted(f[-1] for f in aparte[1:]) == ["Interés", "Pago de tarjeta", "Reembolso"]


def test_caso_22_un_comercio_que_solo_habla_de_pagos_no_se_aparta(mesa):
    leido = leer(mesa.corte(fila("a", comercio="PAYMENT SOLUTIONS INC"), fila("b", comercio="PINTEREST ADS")))
    assert {g["tipo"] for g in leido["gastos"]} == {"cargo"}


def test_con_los_dos_signos_y_sin_declarar_cual_es_el_cargo_no_se_adivina(mesa):
    ruta = mesa.corte(fila("a", importe="-10.00"), fila("b", importe="10.00"))
    assert "signo_del_cargo" in falta_declarar(leer(ruta))
    mesa.declarar(signo_del_cargo="positivo")
    assert {g["id"]: g["tipo"] for g in leer(ruta)["gastos"]} == {"a": "reembolso", "b": "cargo"}


def test_un_recibo_que_espera_su_cargo_no_dice_nada_del_signo(mesa):
    leido = leer(mesa.corte(fila("a"), fila("b", importe="25.00", estado=ESPERA)))
    assert falta_declarar(leido) is None and {g["tipo"] for g in leido["gastos"]} == {"cargo"}


# --- La huella de un cargo sin identificador ----------------------------------------------------------------------------

def test_sin_identificador_la_huella_distingue_moneda_y_compania(mesa):
    ruta = mesa.corte(fila("", moneda="USD"), fila("", moneda="EUR"))
    antes = {g["id"] for g in leer(ruta)["gastos"]}
    assert len(antes) == 2 and leer(ruta)["iguales_sin_id"] == 0
    mesa.declarar(compania="Otra compañía inventada")
    assert not antes & {g["id"] for g in leer(ruta)["gastos"]}


# --- Caso 12: un cargo resuelto vuelve a venir sin recibo ---------------------------------------------------------------

def test_caso_12_un_cargo_resuelto_que_vuelve_a_faltar_queda_para_revisar_con_tecnologia(mesa):
    mesa.corte(fila("a"), fila("b", estado=TIENE))
    cliente = mesa.abrir()
    preparar(cliente)
    mesa.corte(fila("a"), fila("b"))
    corrida = preparar(cliente)
    assert corrida["resumen"]["por_revisar"] == {"reabierto": 1} and corrida["resumen"]["total"]["sin_recibo"] == 1
    assert pendientes(cliente)["total"]["sin_recibo"] == 1  # preguntado suelto dice lo mismo que la corrida
    revisar = hoja(corrida["excel"], "Por revisar")
    assert len(revisar) == 2 and "Tecnología" in revisar[1][-1]


def test_caso_12_sigue_marcado_en_los_cortes_siguientes_hasta_que_se_resuelva(mesa):
    cliente, otros = mesa.abrir(), []
    for vuelta, (estado, reabiertos) in enumerate(((TIENE, 0), (FALTA, 1), (FALTA, 1), (TIENE, 0))):
        otros.append(fila(f"n-{vuelta}", estado=TIENE))  # cada corte trae algo nuevo y conserva lo anterior
        mesa.corte(fila("b", estado=estado), *otros)
        corrida = preparar(cliente)
        assert corrida["estado"] == "por_revisar", corrida["mensaje"]
        assert corrida["resumen"]["por_revisar"].get("reabierto", 0) == reabiertos


# --- Casos 6, 7, 13, 14 y 15: el cruce con las facturas bajadas ---------------------------------------------------------

ADOBE = "ADOBE *000-000-0000"


def cruce(cliente):
    return cliente.get("/cruce", params={"proveedor": "adobe"}).json()


def por_cargo(cliente):
    return {f["cargo"]: f for f in cruce(cliente)["filas"] if f["tipo"] == "cargo"}


def test_caso_6_con_otro_nombre_conocido_se_propone_la_pareja_y_el_cargo_sigue_pendiente(mesa):
    mesa.factura("901", "2026-12-01", "10.70")
    mesa.corte(fila("a", "2026-12-03", "Adobe Systems Inc. 408-000-0000 CA", "-10.70"))
    cliente = mesa.abrir()
    propuesta = por_cargo(cliente)["a"]
    assert (propuesta["estado"], propuesta["confirmado"], propuesta["numero"]) == ("emparejado", False, "901")
    assert pendientes(cliente)["total"] == {"titulares": 1, "sin_recibo": 1, "espera_cargo": 0, "con_recibo_bajado": 1}


@pytest.mark.parametrize("dia, estado", [("2026-12-04", "emparejado"), ("2026-12-05", "sin_factura")])
def test_caso_7_a_tres_dias_se_propone_y_a_cuatro_no(mesa, dia, estado):
    mesa.factura("901", "2026-12-01", "10.70")
    mesa.corte(fila("a", dia, ADOBE, "-10.70"))
    assert por_cargo(mesa.abrir())["a"]["estado"] == estado


def test_caso_13_un_reembolso_no_se_empareja_con_una_factura_del_mismo_valor(mesa):
    mesa.declarar()
    mesa.factura("901", "2026-12-01", "10.70")
    mesa.corte(fila("a", "2026-12-02", ADOBE, "10.70"), fila("b", "2026-12-02", ADOBE, "-10.70"))
    filas = por_cargo(mesa.abrir())
    assert (filas["a"]["estado"], filas["a"]["numero"]) == ("aparte", None) and "reembolso" in filas["a"]["motivo"]
    assert filas["b"]["estado"] == "emparejado"  # el reembolso tampoco vuelve ambiguo al cargo de verdad


def test_caso_13_una_nota_de_credito_no_se_empareja_con_un_cargo(mesa):
    mesa.factura("901", "2026-12-01", "-10.70")
    mesa.corte(fila("a", "2026-12-02", ADOBE, "-10.70"))
    assert por_cargo(mesa.abrir())["a"]["estado"] == "sin_factura"


def test_caso_14_sin_moneda_queda_por_revisar_con_su_candidata(mesa):
    mesa.factura("901", "2026-12-01", "10.70")
    mesa.corte(fila("a", "2026-12-02", ADOBE, "-10.70", moneda=""))
    propuesta = por_cargo(mesa.abrir())["a"]
    assert (propuesta["estado"], propuesta["numero"]) == ("por_revisar", None) and "moneda" in propuesta["motivo"]
    assert [c["numero"] for c in propuesta["candidatas"]] == ["901"]


def test_caso_15_un_comercio_que_solo_contiene_el_nombre_del_proveedor_no_se_empareja(mesa):
    mesa.factura("901", "2026-12-01", "10.70")
    mesa.corte(fila("a", "2026-12-02", "ADOBE BRICK SUPPLY", "-10.70"), fila("b", "2026-12-02", "CASADOBE", "-10.70"),
               fila("c", "2026-12-02", ADOBE, "-10.70"))
    filas = por_cargo(mesa.abrir())
    assert [filas[c]["estado"] for c in "abc"] == ["por_revisar", "por_revisar", "emparejado"]
    assert filas["a"]["numero"] is None and "nombre" in filas["a"]["motivo"]


# --- Casos 8 y 17: lo que decide una persona ----------------------------------------------------------------------------

def confirmar(cliente, huella, **mas):
    return cliente.post("/cruce/confirmar", json={"proveedor": "adobe", "huella": huella, "quien": "Responsable", **mas})


def rechazar(cliente, cargo, huella, motivo="Es de otra cuenta"):
    return cliente.post("/cruce/rechazar", json={"proveedor": "adobe", "cargo": cargo, "huella": huella, "motivo": motivo,
                                                 "quien": "Responsable"})


@pytest.fixture
def dos_cargos(mesa):
    mesa.factura("901", "2026-12-01", "10.70")
    mesa.factura("902", "2026-12-08", "4.20")
    mesa.corte(fila("a", "2026-12-02", ADOBE, "-10.70"))
    return mesa


def test_caso_17_se_confirma_solo_lo_que_la_persona_vio(dos_cargos):
    cliente = dos_cargos.abrir()
    vista = cruce(cliente)["huella"]
    dos_cargos.corte(fila("a", "2026-12-02", ADOBE, "-10.70"), fila("b", "2026-12-09", ADOBE, "-4.20"))
    r = confirmar(cliente, vista).json()
    assert (r["confirmados"], r["cambiaron"], r["nuevos"]) == (1, 0, 1)
    filas = por_cargo(cliente)
    assert (filas["a"]["confirmado"], filas["b"]["confirmado"]) == (True, False)


def test_caso_17_si_la_pareja_cambio_despues_de_verla_no_se_confirma(dos_cargos):
    cliente = dos_cargos.abrir()
    vista = cruce(cliente)["huella"]
    dos_cargos.corte(fila("a", "2026-12-09", ADOBE, "-4.20"))  # el mismo cargo, con otro valor y otra factura
    r = confirmar(cliente, vista).json()
    assert (r["confirmados"], r["cambiaron"]) == (0, 1) and por_cargo(cliente)["a"]["confirmado"] is False


def test_caso_17_sin_la_huella_de_lo_visto_no_se_confirma_nada(dos_cargos):
    cliente = dos_cargos.abrir()
    cruce(cliente)
    assert confirmar(cliente, "").status_code == 422 and confirmar(cliente, "inventada").status_code == 409
    assert por_cargo(cliente)["a"]["confirmado"] is False


def test_caso_8_la_decision_se_conserva_en_el_corte_siguiente_y_al_reiniciar(dos_cargos):
    cliente = dos_cargos.abrir()
    confirmar(cliente, cruce(cliente)["huella"])
    dos_cargos.corte(fila("a", "2026-12-02", ADOBE, "-10.70"), fila("b", "2026-12-20", "TAXI"))
    guardada = por_cargo(dos_cargos.abrir())["a"]
    assert (guardada["estado"], guardada["confirmado"], guardada["quien"]) == ("emparejado", True, "Responsable")
    assert guardada["decidido"]


def test_caso_8_si_el_cargo_cambia_la_decision_vuelve_a_revision(dos_cargos):
    cliente = dos_cargos.abrir()
    confirmar(cliente, cruce(cliente)["huella"])
    dos_cargos.corte(fila("a", "2026-12-02", ADOBE, "-99.00"))
    vuelta = por_cargo(cliente)["a"]
    assert vuelta["estado"] == "por_revisar" and "cambi" in vuelta["motivo"] and vuelta["confirmado"] is False
    assert pendientes(cliente)["total"]["con_recibo_bajado"] == 0


def test_caso_8_una_pareja_rechazada_no_se_vuelve_a_proponer_y_guarda_el_motivo(dos_cargos):
    cliente = dos_cargos.abrir()
    vista = cruce(cliente)["huella"]
    assert rechazar(cliente, "a", vista, motivo="").status_code == 422
    assert rechazar(cliente, "otro", vista).status_code == 409
    assert rechazar(cliente, "a", vista).json()["rechazados"] == 1
    dos_cargos.corte(fila("a", "2026-12-02", ADOBE, "-10.70"), fila("b", "2026-12-20", "TAXI"))
    guardada = por_cargo(dos_cargos.abrir())["a"]
    assert (guardada["estado"], guardada["numero"]) == ("sin_factura", None) and "Es de otra cuenta" in guardada["motivo"]


def test_un_vinculo_con_la_huella_sin_compania_ni_moneda_se_avisa(mesa):
    mesa.factura("901", "2026-12-01", "10.70")
    mesa.registro.anotar_cruce("adobe", "c-901", "huella-0123456789ab", "1111", 2)
    mesa.corte(fila("", "2026-12-02", ADOBE, "-10.70"))
    assert cruce(mesa.abrir())["vinculos_antiguos"] == 1


def test_en_lo_que_se_responde_no_van_importes(dos_cargos):
    cliente = dos_cargos.abrir()
    r = cliente.get("/cruce", params={"proveedor": "adobe"})
    assert "10.70" not in r.text and "10.70" not in confirmar(cliente, r.json()["huella"]).text


# --- El recorrido completo de la práctica -------------------------------------------------------------------------------

def test_la_practica_recorre_tres_cortes_conserva_la_decision_y_rechaza_el_danado(mesa):
    import practica

    from integraciones.cuentas.registro import Registro

    mesa.gastos.rmdir()  # la práctica arma su propia carpeta
    practica.sembrar("1", mesa.base)
    mesa.registro = Registro(mesa.base / "facturas/facturas.sqlite")
    cliente = mesa.abrir()
    assert preparar(cliente)["resumen"]["total"]["sin_recibo"] == 8
    assert confirmar(cliente, cruce(cliente)["huella"]).json()["confirmados"] == 2
    for corte, espera in (("2", 7), ("3", 12)):
        practica.sembrar(corte, mesa.base)
        corrida = preparar(cliente)
        assert (corrida["estado"], corrida["resumen"]["total"]["sin_recibo"]) == ("por_revisar", espera), corrida["mensaje"]
        assert [por_cargo(cliente)[c]["confirmado"] for c in ("p-04", "p-08")] == [True, True]
    resumen = corrida["resumen"]
    assert resumen["por_revisar"] == {"importe_distinto": 1, "reabierto": 1} and resumen["confirmados_sin_recibo"] == 1
    assert resumen["aparte"] == {"interes": 1, "pago_tarjeta": 1, "reembolso": 1} and resumen["otros_estados"] == 1
    total = hoja(corrida["excel"], "Por titular")[-1]
    assert total[1] == "Total" and total[3] == resumen["total"]["sin_recibo"]
    assert len(hoja(corrida["excel"], "Aparte")) == 4 and len(hoja(corrida["excel"], "Por revisar")) == 3
    practica.sembrar("danado", mesa.base)
    mala = preparar(cliente)
    assert mala["estado"] == "detenido" and "corte anterior" in mala["mensaje"]
