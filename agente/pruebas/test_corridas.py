"""La corrida del reporte de recibos: de la exportación al Excel por revisar, paso a paso. Todo inventado."""

import csv
import os
import sqlite3
from datetime import date

import pytest
from starlette.testclient import TestClient

from integraciones.cuentas.registro import Registro
from servicio.app import crear_app

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}
ENCABEZADOS = ["ID", "Date", "Expense", "Account", "Person", "Category", "PO", "Amount", "Currency", "Status", "Source"]
FALTA, TIENE = "Waiting for the receipt", "Matched"


def fila(ident, dia, comercio, importe, estado=FALTA, persona="Persona Uno"):
    return [ident, f"2026-12-{dia:02}", comercio, "Banco 1111", persona, "", "", importe, "USD", estado, "Bank charge"]


PRIMERO = [fila("x-1", 1, "ADOBE *000", "-10.70"), fila("x-2", 2, "HOTEL SECRETO", "-33.33", persona="Persona Dos"),
           fila("x-3", 3, "TAXI SECRETO", "-7.77", TIENE)]
SEGUNDO = [PRIMERO[0], [*PRIMERO[1][:9], TIENE, "Bank charge"], PRIMERO[2], fila("x-4", 5, "TAXI SECRETO", "-8.88")]


class Mesa:
    def __init__(self, tmp_path):
        self.base, self.gastos, self.hora = tmp_path, tmp_path / "gastos", 1_000
        self.gastos.mkdir()
        self.registro = Registro(tmp_path / "facturas.sqlite")
        self.registro.guardar("adobe", "aa…@ejemplo.test", "c-1", {"fecha": date(2026, 12, 1), "numero": "1", "moneda": "USD",
                                                                 "total": "10.70"}, "a.pdf")

    def abrir(self, **opciones):
        app = crear_app(self.base / "agente", CLAVE, hoy=lambda: date(2026, 12, 21), lector_millas=object(),
                        registro_facturas=self.registro, carpeta_cruce=self.base / "salida/cruce", gastos_csv=str(self.gastos),
                        **{"practica": False, **opciones})
        return TestClient(app, headers=CON_CLAVE)

    def corte(self, filas, encabezados=ENCABEZADOS, hora=None):
        self.hora += 100
        ruta = self.gastos / f"corte-{self.hora}.csv"
        with open(ruta, "w", encoding="utf-8", newline="") as archivo:
            csv.writer(archivo).writerows([encabezados, *filas])
        os.utime(ruta, (hora or self.hora,) * 2)
        return ruta


@pytest.fixture
def mesa(tmp_path):
    return Mesa(tmp_path)


def preparar(cliente, **mas):
    return cliente.post("/trabajos", data={"ruta": "reporte", "reporte": "recibos", **mas}).json()


def decidir(cliente, corrida, accion="aprobar", **mas):
    return cliente.post(f"/trabajos/{corrida['trabajo']}/decision", json={"accion": accion, "huella": corrida.get("huella"), **mas})


def pasos(corrida):
    return [(p["paso"], p["resultado"]) for p in corrida["pasos"]]


def test_un_pedido_recorre_todos_los_pasos_y_queda_por_revisar(mesa):
    mesa.corte(PRIMERO)
    cliente = mesa.abrir()
    r = cliente.post("/trabajos", data={"ruta": "reporte", "reporte": "recibos"})
    corrida = r.json()
    assert corrida["trabajo"].startswith("r-") and (corrida["estado"], corrida["origen"]) == ("por_revisar", "real")
    assert pasos(corrida) == [("fuente", "bien"), ("controles", "bien"), ("cruce", "bien"), ("recuento", "bien"),
                              ("excel", "bien"), ("revision", "espera")]
    assert all(p["hora"] for p in corrida["pasos"])
    assert (corrida["resumen"]["total"]["sin_recibo"], corrida["resumen"]["total"]["con_recibo_bajado"]) == (2, 1)
    assert os.path.exists(corrida["excel"]) and corrida["trabajo"] in corrida["excel"]
    todo = r.text + cliente.get("/trabajos").text + cliente.get(f"/trabajos/{corrida['trabajo']}").text
    assert not any(secreto in todo for secreto in ("Persona", "SECRETO", "10.70", "33.33", "x-1"))


def test_sin_exportacion_dice_sin_fuente_y_no_deja_corrida(mesa):
    cliente = mesa.abrir()
    assert preparar(cliente)["estado"] == "sin_fuente"
    assert cliente.get("/trabajos").json()["reportes"] == []


def test_otro_reporte_no_se_prepara(mesa):
    r = mesa.abrir().post("/trabajos", data={"ruta": "reporte", "reporte": "inventario"})
    assert r.status_code == 422


def test_el_mismo_corte_no_crea_dos_corridas_ni_despues_de_aprobar(mesa):
    mesa.corte(PRIMERO)
    cliente = mesa.abrir()
    una, dos = preparar(cliente), preparar(cliente)
    assert dos["trabajo"] == una["trabajo"] and dos["repetido"]
    assert decidir(cliente, una).json()["estado"] == "revisado"
    tercera = preparar(cliente)
    assert (tercera["estado"], tercera["trabajo"]) == ("sin_cambios", una["trabajo"])
    assert len(cliente.get("/trabajos").json()["reportes"]) == 1


def test_el_segundo_corte_cambia_el_recuento_y_reemplaza_al_que_esperaba(mesa):
    mesa.corte(PRIMERO)
    cliente = mesa.abrir()
    una = preparar(cliente)
    mesa.corte(SEGUNDO)
    dos = preparar(cliente)
    assert dos["trabajo"] != una["trabajo"] and dos["resumen"]["por_mes"] == {"2026-12": 2}
    assert dos["resumen"]["total"]["titulares"] == 1 and una["resumen"]["total"]["titulares"] == 2
    assert cliente.get(f"/trabajos/{una['trabajo']}").json()["estado"] == "reemplazado"
    assert os.path.exists(una["excel"]) and una["excel"] != dos["excel"]


@pytest.mark.parametrize("filas, encabezados, dice", [
    ([], ENCABEZADOS, "no trae cargos"),
    ([*PRIMERO, fila("x-9", 9, "OTRO", "nada")], ENCABEZADOS, "sin fecha o sin importe"),
    ([f[:4] + f[5:] for f in PRIMERO], [e for e in ENCABEZADOS if e != "Person"], "persona"),
    (PRIMERO[:1], ENCABEZADOS, "estaban en el corte anterior"),
])
def test_un_corte_danado_se_detiene_y_conserva_el_anterior(mesa, filas, encabezados, dice):
    mesa.corte(PRIMERO)
    cliente = mesa.abrir()
    buena = preparar(cliente)
    decidir(cliente, buena)
    mesa.corte(filas, encabezados)
    mala = preparar(cliente)
    assert mala["estado"] == "detenido" and dice in mala["mensaje"] and not mala.get("excel")
    assert pasos(mala)[-1] == ("controles", "no pasa") and mala["vigente"] == buena["trabajo"]
    assert cliente.get(f"/trabajos/{buena['trabajo']}").json()["estado"] == "revisado"
    assert preparar(cliente)["trabajo"] == mala["trabajo"]  # el mismo archivo dañado tampoco crea dos
    assert decidir(cliente, mala).status_code == 409


def test_un_borrador_no_se_llama_vigente(mesa):
    mesa.corte(PRIMERO)
    cliente = mesa.abrir()
    preparar(cliente)
    mesa.corte(PRIMERO[:1])
    mala = preparar(cliente)
    assert "vigente" not in mala["mensaje"] and "por revisar" in mala["mensaje"] and "vigente" not in mala


def test_un_corte_mas_viejo_no_reemplaza_al_nuevo(mesa):
    nuevo = mesa.corte(PRIMERO)
    cliente = mesa.abrir()
    preparar(cliente)
    nuevo.unlink()
    mesa.corte(SEGUNDO, hora=500)
    assert "más viejo" in preparar(cliente)["mensaje"]


def test_se_aprueba_solo_lo_que_se_vio(mesa):
    mesa.corte(PRIMERO)
    cliente = mesa.abrir()
    corrida = preparar(cliente)
    assert decidir(cliente, {**corrida, "huella": "otra"}).status_code == 409
    mesa.corte(SEGUNDO)  # la fuente cambió después de prepararlo
    r = decidir(cliente, corrida)
    assert r.status_code == 409 and "cambi" in r.json()["error"]
    assert cliente.get(f"/trabajos/{corrida['trabajo']}").json()["estado"] == "por_revisar"


def test_rechazar_pide_el_motivo_y_lo_guarda(mesa):
    mesa.corte(PRIMERO)
    cliente = mesa.abrir()
    corrida = preparar(cliente)
    assert decidir(cliente, corrida, "rechazar").status_code == 422
    r = decidir(cliente, corrida, "rechazar", motivo="Falta una tarjeta").json()
    assert (r["estado"], r["motivo"]) == ("rechazado", "Falta una tarjeta")
    assert decidir(cliente, corrida).status_code == 409


def test_si_el_servicio_se_apaga_a_mitad_no_queda_colgada_y_se_puede_repetir(mesa):
    mesa.corte(PRIMERO)
    primera = preparar(mesa.abrir(), clave="recibos:2026-12-21")
    base = next((mesa.base / "agente").rglob("corridas.sqlite"))
    with sqlite3.connect(base) as c:
        c.execute("UPDATE corridas SET estado = 'en_proceso'")
    cliente = mesa.abrir()
    assert cliente.get(f"/trabajos/{primera['trabajo']}").json()["estado"] == "detenido"
    otra = preparar(cliente, clave="recibos:2026-12-21")
    assert otra["estado"] == "por_revisar"
    assert preparar(cliente, clave="recibos:2026-12-21")["trabajo"] == otra["trabajo"]
    assert [c["estado"] for c in cliente.get("/trabajos").json()["reportes"]].count("por_revisar") == 1


def test_si_falla_un_paso_dice_cual_y_se_puede_repetir(mesa):
    mesa.corte(PRIMERO)
    sano, mesa.registro = mesa.registro, None

    class Roto:
        def para_cruce(self, *_):
            raise OSError("Persona Uno")
        conocidas = para_cruce

    mesa.registro = Roto()
    mala = preparar(mesa.abrir())
    assert mala["estado"] == "detenido" and pasos(mala)[-1] == ("cruce", "falló") and "Persona" not in str(mala)
    mesa.registro = sano
    assert preparar(mesa.abrir())["estado"] == "por_revisar"


def test_una_corrida_de_practica_no_se_mezcla_con_las_reales(mesa):
    mesa.corte(PRIMERO)
    ensayo = preparar(mesa.abrir(practica=True))
    assert ensayo["origen"] == "practica" and "inventados" in ensayo["aviso"]
    real = mesa.abrir()
    assert decidir(real, ensayo).status_code == 409
    corrida = preparar(real)
    assert corrida["trabajo"] != ensayo["trabajo"] and corrida["origen"] == "real"
    assert real.get("/fuentes").json()["corridas"]["recibos"]["trabajo"] == corrida["trabajo"]


def test_en_practica_no_se_entra_a_la_cuenta_de_un_proveedor(mesa):
    r = mesa.abrir(practica=True).post("/trabajos", data={"ruta": "facturas", "proveedor": "adobe"})
    assert r.status_code == 409 and "inventado" in r.json()["error"]


def test_dice_si_hay_datos_nuevos_que_nadie_ha_preparado(mesa):
    mesa.corte(PRIMERO)
    cliente = mesa.abrir()
    preparar(cliente)
    ultima = lambda: cliente.get("/fuentes").json()["corridas"]["recibos"]  # noqa: E731
    assert ultima()["datos_nuevos"] is False
    mesa.corte(SEGUNDO)
    assert ultima()["datos_nuevos"] is True
    preparar(cliente)
    assert ultima()["datos_nuevos"] is False
