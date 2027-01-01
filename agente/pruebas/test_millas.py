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

import agente_millas as lector_puntos  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402
from portal_millas import CLAVE, CODIGO, USUARIO  # noqa: E402

from servicio.app import crear_app  # noqa: E402

CLAVE_AGENTE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE_AGENTE}"}
AVISO = "http://127.0.0.1:9/n8n/espera"


class LectorFalso:
    """Hace de navegador: la sesión se abre cuando la prueba lo dice."""

    def __init__(self, sesiones=(), bloquea=False, ingreso="sin_acceso"):
        self.sesiones = list(sesiones)  # lo que responde cada revisión: True abierta, False falta
        self.bloquea = bloquea
        self.ingreso = ingreso  # "entra", "sin_acceso" o la excepción que lanza al intentar entrar
        self.abierta = 0
        self.ingresos = 0

    def abrir(self):
        self.abierta += 1
        if self.bloquea:
            raise lector_puntos.Bloqueo("El sitio bloqueó esta ventana. No se insiste.")
        return "Ventana abierta."

    def sesion(self):
        if self.sesiones.pop(0) if self.sesiones else True:
            return "lista"
        raise lector_puntos.FaltaSesion("Falta iniciar sesión.")

    def ingresar(self):
        self.ingresos += 1
        if isinstance(self.ingreso, Exception):
            raise self.ingreso
        if self.ingreso == "sin_acceso":
            raise lector_puntos.SinAcceso("No hay acceso guardado.")
        self.sesiones = [True]
        return "lista"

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
    assert final["resumen"] == {"vuelos": 2, "registrados": 1, "leidas": 3, "nuevas": 0}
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
    assert respuesta.status_code == 200 and respuesta.json()["estado"] == "falta_actividad"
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


def test_si_la_pagina_todavia_esta_en_blanco_espera_y_vuelve_a_mirar(monkeypatch):
    from servicio.millas import LectorPuntos
    respuestas = [lector_puntos.Cargando("en blanco"), lector_puntos.Cargando("en blanco"), "lista"]

    def sesion(_ajustes):
        respuesta = respuestas.pop(0)
        if isinstance(respuesta, Exception):
            raise respuesta
        return respuesta

    monkeypatch.setattr(lector_puntos, "sesion", sesion)
    monkeypatch.setattr(lector_puntos, "ajustes", lambda: {"modo": "lifemiles"})
    pausas = []
    assert LectorPuntos(espera=10, pausa=2, dormir=pausas.append).sesion() == "lista"
    assert pausas == [2, 2]


def test_si_la_pagina_sigue_en_blanco_se_rinde_con_el_motivo(monkeypatch):
    from servicio.millas import LectorPuntos

    def sesion(_ajustes):
        raise lector_puntos.Cargando("sigue en blanco")

    monkeypatch.setattr(lector_puntos, "sesion", sesion)
    monkeypatch.setattr(lector_puntos, "ajustes", lambda: {"modo": "lifemiles"})
    with pytest.raises(lector_puntos.Cargando):
        LectorPuntos(espera=6, pausa=2, dormir=lambda _s: None).sesion()


def test_el_ingreso_no_se_repite_aunque_la_pagina_tarde_despues_de_entrar(monkeypatch):
    from servicio.millas import LectorPuntos
    veces = []

    def ingresar(_ajustes, _acceso):
        veces.append(1)
        raise lector_puntos.Cargando("La página no terminó de cargar después de entrar.")

    monkeypatch.setattr(lector_puntos, "ingresar", ingresar)
    monkeypatch.setattr(lector_puntos, "ajustes", lambda: {"modo": "lifemiles"})
    monkeypatch.setattr(lector_puntos, "acceso_guardado", lambda: ("persona@practica.test", "clave-inventada-1"))
    with pytest.raises(lector_puntos.Cargando):
        LectorPuntos(espera=30, pausa=2, dormir=lambda _s: None).ingresar()
    assert veces == [1]


# --- El ingreso automático -------------------------------------------------------------------


def test_si_falta_la_sesion_el_agente_entra_solo_y_compara(tmp_path):
    lector = LectorFalso(sesiones=[False], ingreso="entra")
    cliente = abrir_servicio(tmp_path, lector, [])
    trabajo = pedir_millas(cliente, aviso_url=AVISO).json()["trabajo"]
    final = esperar(cliente, trabajo, hasta=("completado", "detenido", "esperando_inicio_sesion"))
    assert final["estado"] == "completado", final
    assert lector.ingresos == 1


def test_si_piden_un_codigo_espera_a_la_persona_con_ese_motivo(tmp_path):
    lector = LectorFalso(sesiones=[False, True], ingreso=lector_puntos.FaltaCodigo("LifeMiles pidió un código."))
    cliente = abrir_servicio(tmp_path, lector, [])
    trabajo = pedir_millas(cliente, aviso_url=AVISO).json()["trabajo"]
    espera = esperar(cliente, trabajo)
    assert espera["estado"] == "esperando_inicio_sesion"
    assert "código" in espera["mensaje"]
    cliente.post(f"/trabajos/{trabajo}/sesion-lista", headers=CON_CLAVE, json={})
    assert esperar(cliente, trabajo, hasta=("completado", "detenido"))["estado"] == "completado"
    assert lector.ingresos == 1


def test_sin_acceso_guardado_espera_a_que_la_persona_entre(tmp_path):
    lector = LectorFalso(sesiones=[False, True], ingreso=lector_puntos.SinAcceso("No hay acceso guardado."))
    cliente = abrir_servicio(tmp_path, lector, [])
    trabajo = pedir_millas(cliente, aviso_url=AVISO).json()["trabajo"]
    assert esperar(cliente, trabajo)["estado"] == "esperando_inicio_sesion"


def test_si_el_sitio_rechaza_el_acceso_no_lo_vuelve_a_intentar(tmp_path):
    lector = LectorFalso(sesiones=[False] * 5, ingreso=lector_puntos.Alto("LifeMiles no aceptó el acceso."))
    cliente = abrir_servicio(tmp_path, lector, [])
    trabajo = pedir_millas(cliente, aviso_url=AVISO).json()["trabajo"]
    final = esperar(cliente, trabajo)
    assert final["estado"] == "detenido" and "no aceptó" in final["mensaje"]
    assert lector.ingresos == 1


def test_el_agente_entra_solo_en_la_cuenta_de_practica_y_pide_el_codigo(practica, tmp_path):
    carpeta, opciones = practica
    from servicio.millas import LectorPuntos
    avisos = []
    cliente = abrir_servicio(tmp_path / "servicio", LectorPuntos(), avisos)
    trabajo = pedir_millas(cliente, aviso_url=AVISO).json()["trabajo"]
    espera = esperar(cliente, trabajo)
    assert espera["estado"] == "esperando_inicio_sesion" and "código" in espera["mensaje"], espera

    with sync_playwright() as pw:  # la persona solo escribe el código
        pagina = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{opciones['puerto']}").contexts[0].pages[-1]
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


def test_el_acceso_se_toma_del_llavero_sin_mostrarlo(monkeypatch):
    llamadas = []

    def correr(orden, **_):
        llamadas.append(orden)
        class R:
            returncode = 0
            stdout = ('keychain: "x"\n    "acct"<blob>="persona@ejemplo.invalid"\n' if "-w" not in orden
                      else "clave-ficticia\n")
        return R()

    monkeypatch.setattr(lector_puntos.subprocess, "run", correr)
    assert lector_puntos.acceso_guardado() == ("persona@ejemplo.invalid", "clave-ficticia")
    assert all(o[:2] == ["security", "find-generic-password"] and "finanzas-lifemiles" in o for o in llamadas)


def test_sin_acceso_en_el_llavero_lo_dice(monkeypatch):
    class R:
        returncode, stdout = 44, ""
    monkeypatch.setattr(lector_puntos.subprocess, "run", lambda orden, **_: R())
    with pytest.raises(lector_puntos.SinAcceso):
        lector_puntos.acceso_guardado()


def test_un_marco_que_se_cierra_mientras_se_mira_no_detiene_el_ingreso():
    from playwright.sync_api import Error

    class Cerrado:
        def locator(self, _selector):
            raise Error("Frame was detached")

    class Vivo:
        def locator(self, _selector):
            class L:
                first = type("F", (), {"is_visible": lambda self: True})()
                def count(self):
                    return 1
            return L()

    class Pagina:
        frames = [Cerrado(), Vivo()]

    assert lector_puntos._visible(Pagina(), "input") is True


# --- Abrir el detalle de los meses ---------------------------------------------------------------

ACTIVIDAD_PLEGADA = """<main>
<div id=meses></div>
<button id=mas>Mostrar más actividad</button>
<button onclick="window.malo = true">Comprar Millas</button>
<script>
  let quedan = 4;
  const mes = n => { const d = document.createElement('section');
    d.innerHTML = `<h3>Mes ${n}</h3><button>Mostrar transacciones</button><div hidden>03/${n}/2026 Vuelo BOG-MDE 500 millas</div>`;
    const b = d.querySelector('button');
    b.onclick = () => { const det = d.querySelector('div'); det.hidden = !det.hidden;
                        b.textContent = det.hidden ? 'Mostrar transacciones' : 'Ocultar transacciones'; };
    document.getElementById('meses').append(d); };
  mes(12); mes(11);
  document.getElementById('mas').onclick = () => { mes(10 - (4 - quedan)); if (--quedan === 0) document.getElementById('mas').remove(); };
</script></main>"""


def _pagina_plegada(pw):
    ejecutable = next(Path(os.environ["PLAYWRIGHT_BROWSERS_PATH"]).glob("chromium_headless_shell-*/*/chrome-headless-shell"))
    pagina = pw.chromium.launch(executable_path=str(ejecutable)).new_page()
    pagina.set_content(ACTIVIDAD_PLEGADA)
    return pagina


def test_abre_mas_actividad_y_el_detalle_de_cada_mes_sin_tocar_otros_botones():
    with sync_playwright() as pw:
        pagina = _pagina_plegada(pw)
        abiertos = lector_puntos._desplegar(pagina, veces_mas=10, pausa=50)
        assert abiertos == {"mas_actividad": 4, "meses": 6}
        assert pagina.get_by_text("Mostrar transacciones", exact=True).count() == 0
        assert pagina.get_by_text("Ocultar transacciones", exact=True).count() == 6
        assert not pagina.evaluate("window.malo === true")


def test_carga_mas_actividad_solo_hasta_el_limite():
    with sync_playwright() as pw:
        pagina = _pagina_plegada(pw)
        assert lector_puntos._desplegar(pagina, veces_mas=2, pausa=50) == {"mas_actividad": 2, "meses": 4}


def test_la_segunda_revision_recuerda_lo_leido_y_no_duplica(practica, tmp_path):
    carpeta, opciones = practica
    from servicio.millas import LectorPuntos
    cliente = abrir_servicio(tmp_path / "servicio", LectorPuntos(), [])
    primero = pedir_millas(cliente).json()["trabajo"]
    assert esperar(cliente, primero)["estado"] == "esperando_inicio_sesion"
    with sync_playwright() as pw:
        pagina = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{opciones['puerto']}").contexts[0].pages[-1]
        pagina.locator('[data-prueba="codigo"]').fill(CODIGO)
        pagina.locator("button").click()
        pagina.locator('[data-prueba="actividad"]').wait_for()
    cliente.post(f"/trabajos/{primero}/sesion-lista", headers=CON_CLAVE, json={})
    uno = esperar(cliente, primero, hasta=("completado", "detenido"))
    dos = esperar(cliente, pedir_millas(cliente).json()["trabajo"], hasta=("completado", "detenido"))
    assert uno["estado"] == dos["estado"] == "completado", (uno, dos)
    assert uno["resumen"]["nuevas"] == uno["resumen"]["leidas"] > 0
    assert dos["resumen"]["nuevas"] == 0 and dos["resumen"]["leidas"] == uno["resumen"]["leidas"]
    assert dos["resultados"] == uno["resultados"]


# --- AAdvantage: la persona entra y copia su actividad; el servicio solo procesa el texto --------

ACTIVIDAD_AA = """Activity
12/02/2026  MIA-DFW  AA 1234  1,200 miles
11/20/2026  DFW-ORD  AA 2345  800 miles
"""


def test_aadvantage_procesa_lo_que_la_persona_copio_sin_abrir_el_sitio(practica, tmp_path, monkeypatch):
    carpeta, _ = practica
    (carpeta / "vuelos-aadvantage.csv").write_text("fecha;ruta;tiquete\n2026-12-02;MIA-DFW;\n2026-11-25;DFW-LAX;\n")
    from servicio.millas import LectorPuntos
    abiertos = []
    monkeypatch.setattr(lector_puntos, "abrir", lambda *a, **k: abiertos.append(a))
    cliente = abrir_servicio(tmp_path / "servicio", LectorPuntos(), [])
    respuesta = cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "millas", "programa": "aadvantage"},
                             files={"archivo": ("actividad.txt", ACTIVIDAD_AA.encode())})
    assert respuesta.status_code == 200, respuesta.text
    sobre = respuesta.json()
    assert sobre["estado"] == "completado" and sobre["programa"] == "aadvantage" and sobre["trabajo"].startswith("m-")
    assert sobre["resumen"]["vuelos"] == 2 and sobre["resumen"]["registrados"] == 1 and sobre["resumen"]["nuevas"] == 2
    assert {r["resultado"] for r in sobre["resultados"]} == {"Registrado", "No registrado"}
    assert cliente.get(f"/trabajos/{sobre['trabajo']}", headers=CON_CLAVE).json()["estado"] == "completado"
    assert abiertos == []  # nunca abre un navegador hacia American
    otra = cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "millas", "programa": "aadvantage"},
                        files={"archivo": ("actividad.txt", ACTIVIDAD_AA.encode())}).json()
    assert otra["resumen"]["nuevas"] == 0  # la memoria no duplica


def test_aadvantage_sin_archivo_explica_como_traer_la_actividad(tmp_path):
    cliente = abrir_servicio(tmp_path, LectorFalso(), [])
    sobre = cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "millas", "programa": "aadvantage"}).json()
    assert sobre["estado"] == "falta_actividad" and "copia" in sobre["mensaje"].lower()
