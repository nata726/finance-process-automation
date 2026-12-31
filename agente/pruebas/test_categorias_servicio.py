"""El lote semanal de categorías en el servicio: se prepara, una persona lo aprueba y recién entonces se escribe."""

import csv
import json
import shutil
from datetime import date
from pathlib import Path

from quickbooks import QuickBooksFicticio
from starlette.testclient import TestClient

from servicio.app import crear_app

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}
DATOS = Path(__file__).resolve().parents[1] / "datos"
GASTOS = json.loads((DATOS / "erp-ficticio-categorias.json").read_text(encoding="utf-8"))["gastos"]
LUNES = date(2026, 12, 21)


def abrir(tmp_path, leer=lambda: GASTOS):
    shutil.copy(DATOS / "quickbooks-ficticio.json", tmp_path / "qb.json")
    qb = QuickBooksFicticio(tmp_path / "qb.json")
    cliente = TestClient(crear_app(tmp_path / "agente", CLAVE, hoy=lambda: LUNES, lector_millas=object(),
                                   leer_categorizados=leer, quickbooks=qb, carpeta_cruce=tmp_path / "salida"))
    return cliente, qb


def preparar(cliente, **campos):
    return cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "categorias", **campos})


def cuentas(qb):
    return {g["id"]: g["cuenta"] for g in qb.listar_gastos("2026-12-01", "2026-12-31")}


def test_prepara_el_lote_de_la_semana_anterior_y_no_escribe_nada(tmp_path):
    cliente, qb = abrir(tmp_path)
    antes = cuentas(qb)
    r = preparar(cliente)
    lote = r.json()
    assert lote["trabajo"].startswith("c-") and lote["estado"] == "esperando_aprobacion"
    assert (lote["desde"], lote["hasta"]) == ("2026-12-14", "2026-12-20")
    assert lote["resumen"] == {"cambiar": 2, "cuenta_desconocida": 1, "sin_categoria": 1, "sin_par": 1, "ya_igual": 1}
    assert cuentas(qb) == antes
    assert "importe" not in r.text and "6.40" not in r.text and "10.70" not in r.text
    with open(lote["detalle"]["csv"], encoding="utf-8-sig", newline="") as f:
        filas = {x["gasto"]: x for x in csv.DictReader(f)}
    assert filas["m-201"]["importe"] == "6.40" and filas["m-201"]["estado"] == "cambiar"
    assert (filas["m-201"]["cuenta_actual"], filas["m-201"]["cuenta_nueva"]) == ("6200", "6100")


def test_al_aprobar_escribe_solo_los_cambios_y_guarda_la_cuenta_anterior(tmp_path):
    cliente, qb = abrir(tmp_path)
    lote = preparar(cliente).json()
    r = cliente.post(f"/trabajos/{lote['trabajo']}/decision", headers=CON_CLAVE,
                     json={"accion": "aprobar", "huella": lote["huella"], "quien": "Project Manager"})
    final = r.json()
    assert r.status_code == 200 and final["estado"] == "aplicado" and final["aplicados"] == 2 and final["pendientes"] == 0
    assert cuentas(qb) == {"q-901": "6100", "q-902": "6300", "q-903": "6400", "q-904": "6100", "q-905": "6100", "q-906": "6200"}
    cambios = cliente.get(f"/trabajos/{lote['trabajo']}", headers=CON_CLAVE).json()["cambios"]
    assert {(c["qb"], c["anterior"], c["nueva"], c["resultado"], c["quien"]) for c in cambios} == {
        ("q-901", "6200", "6100", "aplicado", "Project Manager"), ("q-903", "6100", "6400", "aplicado", "Project Manager")}


def test_despues_de_aplicar_un_lote_nuevo_no_tiene_nada_que_cambiar(tmp_path):
    cliente, _ = abrir(tmp_path)
    lote = preparar(cliente).json()
    cliente.post(f"/trabajos/{lote['trabajo']}/decision", headers=CON_CLAVE, json={"accion": "aprobar", "huella": lote["huella"]})
    otro = preparar(cliente).json()
    assert otro["trabajo"] != lote["trabajo"] and otro["estado"] == "sin_cambios" and "cambiar" not in otro["resumen"]


def test_rechazar_no_escribe_y_no_se_puede_decidir_dos_veces(tmp_path):
    cliente, qb = abrir(tmp_path)
    antes, lote = cuentas(qb), preparar(cliente).json()
    ruta = f"/trabajos/{lote['trabajo']}/decision"
    assert cliente.post(ruta, headers=CON_CLAVE, json={"accion": "rechazar", "huella": lote["huella"]}).json()["estado"] == "rechazado"
    assert cuentas(qb) == antes
    assert cliente.post(ruta, headers=CON_CLAVE, json={"accion": "aprobar", "huella": lote["huella"]}).status_code == 409


def test_si_el_registro_cambio_en_quickbooks_no_se_fuerza_y_queda_pendiente(tmp_path):
    cliente, qb = abrir(tmp_path)
    lote = preparar(cliente).json()
    qb.cambiar_cuenta("q-901", "0", "12")  # alguien lo tocó después de preparar el lote
    final = cliente.post(f"/trabajos/{lote['trabajo']}/decision", headers=CON_CLAVE,
                         json={"accion": "aprobar", "huella": lote["huella"]}).json()
    assert final["estado"] == "aplicado_con_pendientes" and final["aplicados"] == 1 and final["pendientes"] == 1
    assert cuentas(qb)["q-901"] == "6300" and cuentas(qb)["q-903"] == "6400"


def test_la_huella_tiene_que_ser_la_del_lote_y_la_accion_valida(tmp_path):
    cliente, qb = abrir(tmp_path)
    antes, lote = cuentas(qb), preparar(cliente).json()
    ruta = f"/trabajos/{lote['trabajo']}/decision"
    assert cliente.post(ruta, headers=CON_CLAVE, json={"accion": "aprobar", "huella": "otra"}).status_code == 409
    assert cliente.post(ruta, headers=CON_CLAVE, json={"accion": "borrar", "huella": lote["huella"]}).status_code == 422
    assert cliente.post(ruta, json={"accion": "aprobar", "huella": lote["huella"]}).status_code == 401
    assert cliente.post("/trabajos/c-noexiste/decision", headers=CON_CLAVE, json={"accion": "aprobar", "huella": "x"}).status_code == 404
    assert cuentas(qb) == antes


def test_pedir_la_misma_semana_con_un_lote_abierto_devuelve_ese_lote(tmp_path):
    cliente, _ = abrir(tmp_path)
    primero = preparar(cliente).json()
    segundo = preparar(cliente).json()
    assert segundo["trabajo"] == primero["trabajo"] and segundo["repetido"] is True
    lista = cliente.get("/trabajos", headers=CON_CLAVE).json()["categorias"]
    assert [x["trabajo"] for x in lista] == [primero["trabajo"]]


def test_acepta_otras_fechas_y_rechaza_las_malas(tmp_path):
    cliente, _ = abrir(tmp_path)
    lote = preparar(cliente, desde="2026-12-01", hasta="2026-12-07").json()
    assert lote["resumen"] == {"cambiar": 1}
    assert preparar(cliente, desde="ayer", hasta="hoy").status_code == 422


def test_si_no_se_puede_leer_el_modulo_lo_dice_y_no_arma_lote(tmp_path):
    def caido():
        raise OSError("sin conexión")
    cliente, _ = abrir(tmp_path, caido)
    lote = preparar(cliente).json()
    assert lote["estado"] == "sin_datos" and "trabajo" not in lote
