"""Nunca datos inventados sin avisar, y un solo trabajo por pedido. Todo ficticio: sin cuentas y sin navegador."""

import sqlite3
import time
from datetime import date

import pytest
from starlette.testclient import TestClient

from integraciones.cuentas.registro import Registro
from servicio.app import crear_app
from servicio.facturas import Facturas

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}
BAJADA = {"estado": "completado", "nuevas": 0, "ya_estaban": 0}


@pytest.fixture
def abrir(tmp_path, monkeypatch):
    for variable in ("AGENTE_PRACTICA", "GASTOS_CSV", "ERP_CARGOS", "ERP_CATEGORIAS"):
        monkeypatch.delenv(variable, raising=False)
    registro = Registro(tmp_path / "facturas.sqlite")
    registro.guardar("adobe", "aa…@ejemplo.test", "c-1", {"fecha": date(2026, 12, 1), "numero": "1", "moneda": "USD",
                                                       "total": "1.00"}, "a.pdf")

    def con(**opciones):
        app = crear_app(tmp_path / "agente", CLAVE, hoy=lambda: date(2026, 12, 21), lector_millas=object(),
                        registro_facturas=registro, carpeta_cruce=tmp_path / "salida" / "cruce", **opciones)
        return TestClient(app, headers=CON_CLAVE)

    return con


def test_sin_fuente_real_no_se_usa_nada_inventado(abrir, tmp_path):
    cliente = abrir()
    cruce = cliente.get("/cruce", params={"proveedor": "adobe"}).json()
    assert (cruce["estado"], cruce["filas"], cruce["origen"]) == ("sin_fuente", [], "sin_fuente")
    lote = cliente.post("/trabajos", data={"ruta": "categorias"}).json()
    assert lote["estado"] == "sin_fuente" and "trabajo" not in lote
    assert cliente.get("/trabajos").json()["categorias"] == []
    for orden in ("confirmar", "exportar"):
        assert cliente.post(f"/cruce/{orden}", json={"proveedor": "adobe"}).status_code == 409
    assert not (tmp_path / "salida").exists()


def test_en_practica_los_datos_inventados_se_dicen_y_no_tocan_el_registro(abrir):
    cliente = abrir(practica=True)
    cruce = cliente.get("/cruce", params={"proveedor": "adobe"}).json()
    assert (cruce["estado"], cruce["origen"]) == ("listo", "practica") and "inventados" in cruce["aviso"]
    lote = cliente.post("/trabajos", data={"ruta": "categorias"}).json()
    assert lote["origen"] == "practica" and "inventados" in lote["aviso"]
    assert cliente.post("/cruce/confirmar", json={"proveedor": "adobe"}).status_code == 409


def test_un_lote_de_practica_no_se_aprueba_contra_la_fuente_real(abrir):
    lote = abrir(practica=True).post("/trabajos", data={"ruta": "categorias"}).json()
    assert lote["estado"] == "esperando_aprobacion"

    class NoTocar:
        def __getattr__(self, nombre):
            raise AssertionError(f"no se debía llamar a {nombre}")

    real = abrir(leer_categorizados=list, quickbooks=NoTocar())
    r = real.post(f"/trabajos/{lote['trabajo']}/decision", json={"accion": "aprobar", "huella": lote["huella"]})
    assert r.status_code == 409 and real.get(f"/trabajos/{lote['trabajo']}").json()["origen"] == "practica"


def test_la_practica_se_enciende_solo_con_su_variable(abrir, monkeypatch):
    monkeypatch.setenv("AGENTE_PRACTICA", "1")
    assert abrir().get("/fuentes").json()["practica"] is True
    monkeypatch.setenv("AGENTE_PRACTICA", "0")
    assert abrir().get("/fuentes").json()["practica"] is False


def test_las_fuentes_dicen_que_hay_sin_nombres_ni_importes(abrir, tmp_path):
    vacio = abrir().get("/fuentes").json()["fuentes"]
    assert vacio["gastos"]["estado"] == "sin_fuente" and vacio["millas"]["estado"] == "sin_fuente"
    assert abrir(practica=True).get("/fuentes").json()["fuentes"]["gastos"]["estado"] == "sin_fuente"  # no hay qué leer
    exportacion = tmp_path / "gastos"
    exportacion.mkdir()
    (exportacion / "uno.csv").write_text("Date,Merchant,Amount,Currency,Status,Cardholder\n"
                                         "2026-12-01,Comercio X,-9.87,USD,Waiting for the receipt,Persona Y\n")
    r = abrir(gastos_csv=str(exportacion)).get("/fuentes")
    assert r.json()["fuentes"]["gastos"]["estado"] == "real" and r.json()["fuentes"]["gastos"]["exportado"]
    assert "Persona" not in r.text and "9.87" not in r.text
    ensayo = abrir(gastos_csv=str(exportacion), practica=True)
    assert ensayo.get("/fuentes").json()["fuentes"]["gastos"]["estado"] == "practica"
    assert "inventados" in ensayo.get("/gastos/pendientes").json()["practica"]


def test_un_comprobante_no_se_compara_con_un_erp_inventado_sin_decirlo(abrir):
    correo = {"mensaje_id": "a1", "remitente": "x@uber.com", "fecha": "2026-12-01", "texto": "Total: US$ 1.00"}
    ensayo = abrir(practica=True)
    assert ensayo.post("/comprobantes", json=correo).json()["estado"] != "sin_erp"
    assert ensayo.get("/comprobantes").json()["origen"] == "practica"
    lista = abrir().get("/comprobantes").json()  # apagada la práctica, lo comparado con lo inventado no se afirma
    assert (lista["origen"], [c["estado"] for c in lista["comprobantes"]]) == ("sin_fuente", ["sin_erp"])


def esperar(facturas, trabajo):
    fin = time.monotonic() + 5
    while facturas.ver(trabajo)["estado"] == "en_proceso":
        assert time.monotonic() < fin
        time.sleep(0.02)


def test_dos_pedidos_con_la_misma_clave_son_un_solo_trabajo(tmp_path):
    corridas = []
    facturas = Facturas(tmp_path, lambda *a: corridas.append(a) or BAJADA)
    uno = facturas.iniciar("adobe", "adobe:2026-12-21")
    esperar(facturas, uno["trabajo"])
    dos = facturas.iniciar("adobe", "adobe:2026-12-21")
    assert dos["trabajo"] == uno["trabajo"] and dos["repetido"] and len(corridas) == 1
    a_mano = facturas.iniciar("adobe")  # a mano se puede pedir las veces que haga falta
    esperar(facturas, a_mano["trabajo"])
    assert a_mano["trabajo"] != uno["trabajo"] and len(corridas) == 2
    reiniciado = Facturas(tmp_path, lambda *a: corridas.append(a) or BAJADA)
    assert reiniciado.iniciar("adobe", "adobe:2026-12-21")["trabajo"] == uno["trabajo"] and len(corridas) == 2


def test_una_base_anterior_sin_la_columna_sigue_sirviendo(tmp_path):
    with sqlite3.connect(tmp_path / "facturas-trabajos.sqlite") as c:
        c.execute("CREATE TABLE trabajos (trabajo TEXT PRIMARY KEY, proveedor TEXT, estado TEXT, mensaje TEXT, "
                  "resumen TEXT, creado TEXT, actualizado TEXT)")
        c.execute("INSERT INTO trabajos VALUES ('f-viejo', 'adobe', 'completado', '', '{}', '2026-12-01', '2026-12-01')")
    facturas = Facturas(tmp_path, lambda *_: BAJADA)
    assert facturas.ver("f-viejo")["estado"] == "completado"
    assert facturas.iniciar("adobe", "adobe:2026-12-21")["trabajo"] != "f-viejo"


def test_el_servicio_acepta_la_clave_y_rechaza_una_rara(abrir):
    cliente = abrir(correr_facturas=lambda *_: BAJADA)
    pedido = {"ruta": "facturas", "proveedor": "adobe", "clave": "adobe:2026-12-21"}
    uno, dos = (cliente.post("/trabajos", data=pedido).json() for _ in range(2))
    assert uno["trabajo"] == dos["trabajo"]
    assert cliente.post("/trabajos", data={**pedido, "clave": "../x y"}).status_code == 422
