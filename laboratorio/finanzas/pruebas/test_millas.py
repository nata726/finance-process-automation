"""El agente de login de millas, por el servicio: abre la cuenta, espera la sesión de la persona, lee y compara.

Los casos raros usan un lector falso. El recorrido completo usa Chrome y la cuenta de práctica, con datos inventados.
"""

import json
import os
import socket
import time
from pathlib import Path

import pytest
from starlette.testclient import TestClient

os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(Path.home() / "hermes-ensayo-t4/navegadores"))

import agente as lector_puntos  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402
from portal_millas import CLAVE, CODIGO, USUARIO  # noqa: E402
from servicio.app import crear_app  # noqa: E402

CLAVE_AGENTE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE_AGENTE}"}
AVISO = "http://127.0.0.1:9/n8n/espera"


class LectorFalso:
    """Hace de navegador: la sesión se abre cuando la prueba lo dice."""

    def __init__(self, sesiones=(), bloquea=False):
        self.sesiones = list(sesiones)  # lo que responde cada revisión: True abierta, False falta
        self.bloquea = bloquea
        self.abierta = 0

    def abrir(self):
        self.abierta += 1
        if self.bloquea:
            raise lector_puntos.Bloqueo("El sitio bloqueó esta ventana. No se insiste.")
        return "Ventana abierta."

    def sesion(self):
        if self.sesiones.pop(0) if self.sesiones else True:
            return "lista"
        raise lector_puntos.FaltaSesion("Falta iniciar sesión.")

    def comparar(self):
        return {"vuelos": [
            {"vuelo": "2026-12-03  BOG-MDE", "resultado": "Registrado", "motivo": "Aparece en la cuenta."},
            {"vuelo": "2026-11-12  BOG-CTG", "resultado": "No registrado", "motivo": "No aparece y pasó la espera."},
        ], "cuenta": {"filas": [{}, {}, {}], "desde": "2026-09-01", "mesesSinDetalle": [], "sinEntender": []}}


def abrir_servicio(base, lector, avisos):
    app = crear_app(base, CLAVE_AGENTE, lector_millas=lector, avisar=lambda url, sobre: avisos.append((url, sobre)),
                    avisos_permitidos=("127.0.0.1",))
    return TestClient(app)


def pedir_millas(cliente, **campos):
    return cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "millas", "programa": "lifemiles", **campos})


def esperar(cliente, trabajo, hasta=("esperando_inicio_sesion", "completado", "bloqueado", "detenido", "sin_sesion"),
            segundos=60):
    fin = time.monotonic() + segundos
    while time.monotonic() < fin:
        estado = cliente.get(f"/trabajos/{trabajo}", headers=CON_CLAVE).json()
        if estado["estado"] in hasta:
            return estado
        time.sleep(0.1)
    raise AssertionError(f"el trabajo sigue en {estado['estado']}")


def test_sin_sesion_espera_a_la_persona_y_despues_compara(tmp_path):
    avisos = []
    cliente = abrir_servicio(tmp_path, LectorFalso(sesiones=[False, True]), avisos)
    inicio = pedir_millas(cliente, aviso_url=AVISO)
    assert inicio.status_code == 200, inicio.text
    assert inicio.json()["estado"] == "en_proceso" and inicio.json()["ruta"] == "millas"
    trabajo = inicio.json()["trabajo"]
    espera = esperar(cliente, trabajo)
    assert espera["estado"] == "esperando_inicio_sesion" and "Listo" in espera["mensaje"]
    assert avisos[-1] == (AVISO, espera)
    listo = cliente.post(f"/trabajos/{trabajo}/sesion-lista", headers=CON_CLAVE, json={"aviso_url": AVISO})
    assert listo.status_code == 200, listo.text
    final = esperar(cliente, trabajo, hasta=("completado",))
    assert final["resumen"] == {"vuelos": 2, "registrados": 1, "leidas": 3}
    assert [r["resultado"] for r in final["resultados"]] == ["Registrado", "No registrado"]
    assert final["mensaje"].startswith("1 de 2 vuelos")
    assert avisos[-1] == (AVISO, final) and len(avisos) == 2


def test_si_el_sitio_bloquea_no_insiste(tmp_path):
    lector = LectorFalso(bloquea=True)
    cliente = abrir_servicio(tmp_path, lector, [])
    final = esperar(cliente, pedir_millas(cliente).json()["trabajo"])
    assert final["estado"] == "bloqueado" and "No se insiste" in final["mensaje"]
    assert lector.abierta == 1


def test_despues_de_tres_intentos_sin_sesion_se_detiene(tmp_path):
    cliente = abrir_servicio(tmp_path, LectorFalso(sesiones=[False] * 5), [])
    trabajo = pedir_millas(cliente).json()["trabajo"]
    for _ in range(3):
        assert esperar(cliente, trabajo)["estado"] == "esperando_inicio_sesion"
        cliente.post(f"/trabajos/{trabajo}/sesion-lista", headers=CON_CLAVE, json={})
        time.sleep(0.2)
    assert esperar(cliente, trabajo, hasta=("sin_sesion",))["estado"] == "sin_sesion"


def test_listo_sin_una_espera_pendiente_no_se_acepta(tmp_path):
    cliente = abrir_servicio(tmp_path, LectorFalso(), [])
    trabajo = pedir_millas(cliente).json()["trabajo"]
    esperar(cliente, trabajo, hasta=("completado",))
    assert cliente.post(f"/trabajos/{trabajo}/sesion-lista", headers=CON_CLAVE, json={}).status_code == 409
    assert cliente.post("/trabajos/m-no-existe/sesion-lista", headers=CON_CLAVE, json={}).status_code == 404


def test_un_segundo_pedido_espera_su_turno(tmp_path):
    cliente = abrir_servicio(tmp_path, LectorFalso(sesiones=[False]), [])
    trabajo = pedir_millas(cliente).json()["trabajo"]
    esperar(cliente, trabajo)
    otro = pedir_millas(cliente)
    assert otro.status_code == 409 and otro.json()["estado"] == "espera_turno"


def test_si_se_apaga_mientras_espera_la_sesion_sigue_esperando(tmp_path):
    lector = LectorFalso(sesiones=[False, True])
    primero = abrir_servicio(tmp_path, lector, [])
    trabajo = pedir_millas(primero).json()["trabajo"]
    esperar(primero, trabajo)
    de_nuevo = abrir_servicio(tmp_path, lector, [])
    assert de_nuevo.get(f"/trabajos/{trabajo}", headers=CON_CLAVE).json()["estado"] == "esperando_inicio_sesion"
    de_nuevo.post(f"/trabajos/{trabajo}/sesion-lista", headers=CON_CLAVE, json={})
    assert esperar(de_nuevo, trabajo, hasta=("completado",))["resumen"]["vuelos"] == 2


def test_aadvantage_no_se_lee_con_programas(tmp_path):
    cliente = abrir_servicio(tmp_path, LectorFalso(), [])
    respuesta = cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "millas", "programa": "aadvantage"})
    assert respuesta.status_code == 200 and respuesta.json()["estado"] == "por_habilitar"
    assert "permiso escrito" in respuesta.json()["falta"]
    assert cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "millas", "programa": "otro"}).status_code == 422


def test_el_aviso_solo_va_a_sitios_permitidos(tmp_path):
    cliente = abrir_servicio(tmp_path, LectorFalso(), [])
    assert pedir_millas(cliente, aviso_url="https://otro-sitio.example/espera").status_code == 422
    assert pedir_millas(cliente, aviso_url="file:///etc/passwd").status_code == 422


def test_sin_clave_no_responde(tmp_path):
    cliente = abrir_servicio(tmp_path, LectorFalso(), [])
    assert cliente.post("/trabajos", data={"ruta": "millas"}).status_code == 401
    assert cliente.post("/trabajos/m-x/sesion-lista", json={}).status_code == 401


# --- Recorrido completo, con Chrome y la cuenta de práctica ---------------------------------------

def _libre():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture
def practica(tmp_path, monkeypatch):
    ejecutable = next(Path(os.environ["PLAYWRIGHT_BROWSERS_PATH"]).glob("chromium_headless_shell-*/*/chrome-headless-shell"))
    (tmp_path / "datos").mkdir()
    opciones = {"modo": "practica", "puerto": _libre(), "puerto_practica": _libre(), "navegador": [str(ejecutable)],
                "abrir_archivos": False}
    (tmp_path / "datos/ajustes.json").write_text(json.dumps(opciones))
    monkeypatch.setattr(lector_puntos, "BASE", tmp_path)
    monkeypatch.setenv("PUNTOS_BASE", str(tmp_path))
    yield tmp_path, opciones
    lector_puntos.ejecutar("cerrar")


def test_recorrido_completo_con_la_cuenta_de_practica(practica, tmp_path):
    carpeta, opciones = practica
    from servicio.millas import LectorPuntos
    avisos = []
    cliente = abrir_servicio(tmp_path / "servicio", LectorPuntos(), avisos)
    trabajo = pedir_millas(cliente, aviso_url=AVISO).json()["trabajo"]
    assert esperar(cliente, trabajo)["estado"] == "esperando_inicio_sesion"

    with sync_playwright() as pw:  # lo que hace la persona en la ventana
        pagina = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{opciones['puerto']}").contexts[0].pages[-1]
        pagina.locator('[data-prueba="usuario"]').fill(USUARIO)
        pagina.locator('[data-prueba="clave"]').fill(CLAVE)
        pagina.locator("button").click()
        pagina.locator('[data-prueba="codigo"]').fill(CODIGO)
        pagina.locator("button").click()
        pagina.locator('[data-prueba="actividad"]').wait_for()

    cliente.post(f"/trabajos/{trabajo}/sesion-lista", headers=CON_CLAVE, json={"aviso_url": AVISO})
    final = esperar(cliente, trabajo, hasta=("completado", "detenido"))
    assert final["estado"] == "completado", final
    assert final["resumen"]["vuelos"] == 6 and final["resumen"]["registrados"] == 2
    assert final["mensaje"].startswith("2 de 6 vuelos")
    assert any(r["resultado"] == "No registrado" and "BOG-CTG" in r["vuelo"] for r in final["resultados"])
    texto = json.dumps(final) + json.dumps(avisos)
    assert not any(secreto in texto for secreto in (CLAVE, CODIGO, USUARIO))
