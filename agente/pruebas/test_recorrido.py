"""El recorrido de las cuentas: un pedido pasa por Adobe, Amazon y LifeMiles, y termina en Drive y el Excel.

Las cuentas son funciones falsas y las facturas, inventadas. Un problema en una cuenta no frena a las demás.
"""

import time
from datetime import date

import agente_millas as lector_puntos
import pytest
from starlette.testclient import TestClient
from test_millas import LectorFalso

from integraciones.cuentas.registro import Registro
from servicio.app import crear_app
from servicio.recorrido import Recorrido

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}
BIEN = {"estado": "completado", "nuevas": 1, "ya_estaban": 2, "drive": {"drive": "pendiente", "subidas": 0, "pendientes": 1}}


@pytest.fixture
def abrir(tmp_path, monkeypatch):
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path / "facturas"))
    monkeypatch.delenv("FACTURAS_CUENTAS", raising=False)
    monkeypatch.delenv("AGENTE_PRACTICA", raising=False)
    monkeypatch.delenv("FACTURAS_SUBIR_URL", raising=False)

    def abrir(correr, lector=None):
        return TestClient(crear_app(tmp_path / "agente", CLAVE, hoy=lambda: date(2026, 12, 30), lector_millas=lector or LectorFalso([True]),
                                    correr_facturas=correr, registro_facturas=Registro(tmp_path / "facturas.sqlite"), avisar=lambda *_: None))
    return abrir


def pedir(cliente):
    return cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "cuentas"})


def esperar(cliente, trabajo, estados, segundos=15):
    fin = time.monotonic() + segundos
    while time.monotonic() < fin:
        visto = cliente.get(f"/trabajos/{trabajo}", headers=CON_CLAVE).json()
        if visto["estado"] in estados:
            return visto
        time.sleep(0.05)
    pytest.fail(f"no llegó a {estados}: {visto}")


FINALES = {"completado", "incompleto", "detenido"}


def pasos(visto):
    return {p["paso"]: p["resultado"] for p in visto["pasos"]}


def test_un_pedido_recorre_todo_en_orden(abrir):
    entradas = []
    cliente = abrir(lambda proveedor, _pedir: entradas.append(proveedor) or BIEN)
    inicio = pedir(cliente).json()
    assert inicio["trabajo"].startswith("u-") and inicio["estado"] == "en_proceso"
    final = esperar(cliente, inicio["trabajo"], FINALES)
    assert entradas == ["adobe", "amazon"]
    assert [p["paso"] for p in final["pasos"]] == ["adobe", "amazon", "lifemiles", "drive", "excel"]
    assert final["estado"] == "completado" and pasos(final)["excel"] == "completado"


def test_si_una_cuenta_falla_sigue_con_las_demas_y_lo_dice(abrir):
    def correr(proveedor, _pedir):
        if proveedor == "adobe":
            raise RuntimeError("se cayó, con un dato que no debe salir")
        return {**BIEN, "estado": "sin_acceso"} if proveedor == "amazon" else BIEN
    cliente = abrir(correr)
    final = esperar(cliente, pedir(cliente).json()["trabajo"], FINALES)
    assert final["estado"] == "incompleto" and "Adobe" in final["mensaje"] and "Amazon" in final["mensaje"]
    assert pasos(final) == {"adobe": "detenido", "amazon": "detenido", "lifemiles": "completado", "drive": "completado", "excel": "completado"}
    assert "no debe salir" not in str(final) and "acceso" in final["pasos"][1]["mensaje"]


def test_dos_pedidos_a_la_vez_son_uno_solo(abrir):
    cliente = abrir(lambda *_: time.sleep(0.5) or BIEN)
    primero, segundo = pedir(cliente).json(), pedir(cliente)
    assert segundo.status_code == 409 and segundo.json()["trabajo"] == primero["trabajo"]
    assert esperar(cliente, primero["trabajo"], FINALES)["estado"] == "completado"


def test_un_reinicio_a_mitad_lo_cierra_y_se_puede_pedir_otra_vez(tmp_path):
    lento = Recorrido(tmp_path, [("adobe", lambda _: time.sleep(5))])
    trabajo = lento.iniciar()["trabajo"]
    otro = Recorrido(tmp_path, [("adobe", lambda _: {"resultado": "completado", "mensaje": "Bien."})])
    assert otro.ver(trabajo)["estado"] == "detenido" and "reinició" in otro.ver(trabajo)["mensaje"]
    assert otro.iniciar()["trabajo"] != trabajo


def test_soy_humano_espera_a_la_persona_y_despues_sigue(abrir):
    lector = LectorFalso([False, True], ingreso=lector_puntos.Captcha("El sitio pidió un captcha."))
    cliente = abrir(lambda *_: BIEN, lector)
    trabajo = pedir(cliente).json()["trabajo"]
    espera = esperar(cliente, trabajo, {"esperando_persona"})
    assert "soy humano" in espera["mensaje"] and espera["espera"].startswith("m-")
    assert cliente.post(f"/trabajos/{espera['espera']}/sesion-lista", headers=CON_CLAVE, json={}).status_code == 200
    final = esperar(cliente, trabajo, FINALES)
    assert final["estado"] == "completado" and lector.ingresos == 1


def test_si_la_persona_no_llega_sigue_con_drive_y_el_excel(abrir, monkeypatch):
    monkeypatch.setenv("RECORRIDO_ESPERA_PERSONA", "1")
    cliente = abrir(lambda *_: BIEN, LectorFalso([False], ingreso=lector_puntos.Captcha("El sitio pidió un captcha.")))
    final = esperar(cliente, pedir(cliente).json()["trabajo"], FINALES)
    assert final["estado"] == "incompleto" and pasos(final)["lifemiles"] == "esperando_persona" and pasos(final)["excel"] == "completado"


def test_un_bloqueo_del_sitio_sigue_siendo_definitivo(abrir):
    cliente = abrir(lambda *_: BIEN, LectorFalso(bloquea=True))
    final = esperar(cliente, pedir(cliente).json()["trabajo"], FINALES)
    assert pasos(final)["lifemiles"] == "bloqueado" and final["estado"] == "incompleto"


def test_sin_lista_de_vuelos_igual_guarda_la_actividad(abrir):
    class SinVuelos(LectorFalso):
        def comparar(self):
            return {"vuelos": [], "sin_vuelos": "Faltan tus vuelos.", "cuenta": {"filas": [{}, {}], "nuevos": 2}}
    cliente = abrir(lambda *_: BIEN, SinVuelos([True]))
    final = esperar(cliente, pedir(cliente).json()["trabajo"], FINALES)
    millas = next(p for p in final["pasos"] if p["paso"] == "lifemiles")
    assert millas["resultado"] == "completado" and "2 movimientos nuevos" in millas["mensaje"]


def test_ver_cuentas_dice_cuantas_hay_sin_importes(abrir, tmp_path):
    cliente = abrir(lambda *_: BIEN)
    r = Registro(tmp_path / "facturas.sqlite")
    r.registrar("adobe", "ab…@ejemplo.test", "c1", {"numero": "1", "total": "10.70", "moneda": "USD"}, "1.pdf", "texto", {"estado": "consistente"}, "h1")
    datos = cliente.get("/cuentas", headers=CON_CLAVE).json()
    fila, = datos["cuentas"]
    assert (fila["registradas"], fila["en_drive"], fila["pendientes_de_drive"]) == (1, 0, 1) and "10.7" not in str(datos)
    assert cliente.get("/cuentas").status_code == 401


def test_si_lifemiles_ya_esperaba_a_la_persona_se_retoma_esa_revision(abrir, monkeypatch):
    monkeypatch.setenv("RECORRIDO_ESPERA_PERSONA", "1")
    lector = LectorFalso([False, True], ingreso=lector_puntos.Captcha("El sitio pidió un captcha."))
    cliente = abrir(lambda *_: BIEN, lector)
    primero = esperar(cliente, pedir(cliente).json()["trabajo"], FINALES)
    pendiente = next(p["trabajo"] for p in primero["pasos"] if p["paso"] == "lifemiles")
    segundo = pedir(cliente).json()["trabajo"]
    assert esperar(cliente, segundo, {"esperando_persona"})["espera"] == pendiente
    cliente.post(f"/trabajos/{pendiente}/sesion-lista", headers=CON_CLAVE, json={})
    assert esperar(cliente, segundo, FINALES)["estado"] == "completado" and lector.ingresos == 1


def test_cada_paso_queda_en_la_bitacora(tmp_path):
    anotado = []

    def falla(_avisar):
        raise ValueError("dato")

    def pide(avisar):
        avisar("Escribe el código en la ventana.", "f-1")
        return {"resultado": "completado", "mensaje": "Listo."}
    r = Recorrido(tmp_path, [("adobe", pide), ("amazon", falla)], lambda *a: anotado.append(a))
    trabajo = r.iniciar()["trabajo"]
    fin = time.monotonic() + 5
    while r.ver(trabajo)["estado"] not in FINALES and time.monotonic() < fin:
        time.sleep(0.02)
    assert [(t, paso) for t, _, paso in anotado] == [("necesita_persona", "adobe"), ("listo", "adobe"), ("fallo", "amazon")]
