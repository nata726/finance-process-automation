"""Corridas, visitas, intentos y accesos no son lo mismo. Portal y cuentas inventadas; nada sale a internet."""

import sqlite3
from dataclasses import replace
from datetime import date

import pytest
from playwright.sync_api import sync_playwright
from starlette.testclient import TestClient
from test_millas import LectorFalso

from integraciones.cuentas import correr as corrida
from integraciones.cuentas import portal_practica
from integraciones.cuentas.hechos import SIN_DATO, TIPOS
from integraciones.cuentas.navegacion import obtener
from integraciones.cuentas.novedades import pidiendo
from integraciones.cuentas.registro import Registro
from servicio.app import crear_app

ANA = "adobe:ana"
ACCESO = (portal_practica.USUARIO, portal_practica.CLAVE)


@pytest.fixture
def reg(tmp_path):
    return Registro(tmp_path / "facturas.sqlite")


@pytest.fixture(scope="module")
def navegador():
    with sync_playwright() as pw:
        uno = pw.chromium.launch()
        yield uno
        uno.close()


@pytest.fixture
def cuenta(tmp_path, reg, navegador):
    """Una cuenta inventada con su ventana: `entrar()` es una corrida completa."""
    portal, pagina = portal_practica.encender(reconocida=True), navegador.new_context(accept_downloads=True).new_page()

    def entrar(acceso=ACCESO, proveedor=None, **mas):
        opciones = {"limite": 15, "pausa": 60, "decir": lambda *_: None, **mas}
        return corrida.con_traza(reg, ANA, lambda propio: {**obtener(
            pagina, proveedor or portal.proveedor, acceso, propio, tmp_path / "adobe", **opciones), "proveedor": ANA})
    yield type("Cuenta", (), {"portal": portal, "entrar": staticmethod(entrar)})
    pagina.context.close()
    portal.apagar()


def tipos(reg, corrida=None):
    return [h["tipo"] for h in reg.hechos() if corrida in (None, h["corrida"])]


def resumen(reg):
    return next(c for c in reg.resumen_por_cuenta() if c["cuenta"] == ANA)


def cuentan(reg):
    return {c: resumen(reg)[c] for c in ("corridas", "visitas", "autenticaciones", "sesiones_reutilizadas", "accesos", "rechazos")}


# --- Los criterios de aceptación ---------------------------------------------------------------------------------

@pytest.mark.parametrize("estado", ["sin_acceso", "sin_ventana"])
def test_una_corrida_que_falla_antes_del_navegador_no_es_una_visita(reg, estado):
    corrida.con_traza(reg, ANA, lambda _: {"estado": estado})
    assert cuentan(reg) == {"corridas": 1, "visitas": 0, "autenticaciones": 0, "sesiones_reutilizadas": 0, "accesos": 0, "rechazos": 0}


def test_entrar_con_la_clave_es_una_visita_un_intento_y_un_acceso(reg, cuenta):
    r = cuenta.entrar()
    assert r["estado"] == "completado"
    assert tipos(reg) == ["visita", "autenticacion_iniciada", "acceso_confirmado", "extraccion_iniciada", "extraccion_finalizada"]
    acceso = next(h for h in reg.hechos() if h["tipo"] == "acceso_confirmado")
    assert (acceso["evidencia"], acceso["corrida"], acceso["cuenta"]) == ("credencial", r["corrida"], ANA)
    assert acceso["visita"] and acceso["intento"]


def test_con_la_sesion_abierta_es_un_acceso_sin_autenticarse_otra_vez(reg, cuenta):
    cuenta.portal.titular = portal_practica.USUARIO
    cuenta.entrar()
    r = cuenta.entrar()
    assert tipos(reg, r["corrida"])[:3] == ["visita", "sesion_reutilizada", "acceso_confirmado"]
    assert cuentan(reg) == {"corridas": 2, "visitas": 2, "autenticaciones": 1, "sesiones_reutilizadas": 1, "accesos": 2, "rechazos": 0}


def test_una_clave_rechazada_es_un_intento_y_ningun_acceso(reg, cuenta):
    cuenta.entrar(acceso=(portal_practica.USUARIO, "otra-clave"))
    assert cuentan(reg) == {"corridas": 1, "visitas": 1, "autenticaciones": 1, "sesiones_reutilizadas": 0, "accesos": 0, "rechazos": 1}


def test_diez_documentos_son_una_sola_visita(reg, cuenta):
    diez = [{"validacion": "consistente", "lectura": "texto"}] * 10
    r = cuenta.entrar(proveedor=replace(cuenta.portal.proveedor, bajar=lambda *_: (diez, 0, {})))
    assert r["nuevas"] == 10 and cuentan(reg)["visitas"] == 1


def test_si_la_descarga_falla_el_acceso_sigue_siendo_bueno(reg, cuenta):
    def se_cae(*_):
        raise TimeoutError("dato-privado")
    with pytest.raises(TimeoutError):
        cuenta.entrar(proveedor=replace(cuenta.portal.proveedor, bajar=se_cae))
    assert cuentan(reg)["accesos"] == 1
    fin = reg.hechos()[-1]
    assert (fin["tipo"], fin["motivo"]) == ("extraccion_finalizada", "cortada") and "privado" not in str(reg.hechos())


def test_si_el_sitio_la_saca_a_mitad_tambien(reg, cuenta):
    cuenta.entrar(proveedor=replace(cuenta.portal.proveedor, bajar=lambda *_: ([], 0, {"estado": "sesion_cerrada"})))
    assert cuentan(reg)["accesos"] == 1 and reg.hechos()[-1]["motivo"] == "sesion_cerrada"


def test_mirar_la_salud_no_entra_a_ninguna_cuenta(tmp_path, reg):
    cliente = TestClient(crear_app(tmp_path / "a", "clave-de-prueba-que-no-sirve-fuera", hoy=lambda: date(2026, 12, 31), lector_millas=LectorFalso([True]),
                                   correr_facturas=lambda *_: pytest.fail("entró"), registro_facturas=reg, avisar=lambda *_: None))
    con_clave = {"Authorization": "Bearer clave-de-prueba-que-no-sirve-fuera"}
    for metodo, ruta in (("get", "/salud"), ("post", "/latido"), ("get", "/cuentas"), ("get", "/novedades"), ("get", "/trabajos")):
        assert getattr(cliente, metodo)(ruta, headers=con_clave).status_code == 200
    assert reg.hechos() == [] and reg.corridas() == []


# --- La identidad ------------------------------------------------------------------------------------------------

def test_una_sesion_abierta_sin_ver_de_quien_es_no_cuenta_como_acceso_confirmado(reg, cuenta):
    cuenta.entrar()
    r = cuenta.entrar()
    assert r["estado"] == "completado" and "acceso_sin_comprobar" in tipos(reg, r["corrida"])
    assert (resumen(reg)["accesos"], resumen(reg)["accesos_sin_comprobar"]) == (1, 1)


def test_si_la_sesion_es_de_otra_persona_se_detiene_antes_de_bajar(reg, cuenta):
    cuenta.entrar()
    antes, cuenta.portal.titular = cuenta.portal.descargas, "otra-persona@practica.test"
    r = cuenta.entrar(proveedor=replace(cuenta.portal.proveedor, identidad="#titular"))
    assert r["estado"] == "otra_cuenta" and cuenta.portal.descargas == antes
    assert "extraccion_iniciada" not in tipos(reg, r["corrida"]) and "otra-persona" not in str(reg.hechos()) + str(reg.novedades())


# --- Los retos ---------------------------------------------------------------------------------------------------

def test_un_codigo_resuelto_deja_un_reto_con_su_desenlace_y_sin_el_numero(reg, cuenta):
    cuenta.portal.reconocida = False
    cuenta.entrar(pedir_codigo=lambda: portal_practica.CODIGO)
    pedido, resuelto = (next(h for h in reg.hechos() if h["tipo"] == t) for t in ("verificacion_solicitada", "verificacion_resuelta"))
    assert pedido["reto"] == resuelto["reto"] and pedido["motivo"] == "codigo" and pedido["intento"]
    assert cuentan(reg)["autenticaciones"] == 1 and portal_practica.CODIGO not in str(reg.hechos())


def test_un_codigo_que_no_llega_queda_sin_resolver(reg, cuenta):
    cuenta.portal.reconocida = False
    cuenta.entrar(limite=3)
    fin = next(h for h in reg.hechos() if h["tipo"] == "verificacion_sin_resolver")
    assert fin["motivo"] == "vencida" and resumen(reg)["bloqueos"] == 1 and resumen(reg)["accesos"] == 0


def test_soy_humano_bloquea_y_espera_a_una_persona(reg, cuenta):
    cuenta.portal.captcha = True
    cuenta.entrar()
    assert tipos(reg) == ["visita", "verificacion_solicitada", "verificacion_sin_resolver", "acceso_bloqueado"]
    assert reg.hechos()[1]["motivo"] == "soy_humano" and reg.hechos()[2]["motivo"] == "espera_a_una_persona"


# --- Lo que se guarda --------------------------------------------------------------------------------------------

def test_lo_anterior_a_los_hechos_es_sin_dato_y_no_accesos_inventados(tmp_path):
    ruta = tmp_path / "viejo.sqlite"
    with sqlite3.connect(ruta) as c:
        c.execute("CREATE TABLE corridas (corrida TEXT, proveedor TEXT, inicio TEXT, fin TEXT, estado TEXT, PRIMARY KEY (corrida))")
        c.execute("INSERT INTO corridas VALUES ('c-1', ?, '2026-12-29T10:00:00+00:00', '2026-12-29T10:01:00+00:00', 'completado')", (ANA,))
    reg = Registro(ruta)
    visto = resumen(reg)
    assert (visto["corridas"], visto["corridas_sin_dato"], visto["visitas"], visto["accesos"]) == (1, 1, SIN_DATO, SIN_DATO)
    corrida.con_traza(reg, ANA, lambda _: {"estado": "sin_acceso"})
    visto = resumen(reg)
    assert (visto["corridas"], visto["corridas_sin_dato"], visto["visitas"], visto["bien"]) == (2, 1, 0, 1) and visto["con_dato_desde"]


def test_el_numero_de_trabajo_llega_a_la_corrida_y_a_sus_hechos(tmp_path):
    with pidiendo("chat", trabajo="f-123"):
        reg = Registro(tmp_path / "f.sqlite")
        corrida.con_traza(reg, ANA, lambda propio: propio.anotar_hecho("visita") and {"estado": "completado"})
    assert reg.corridas()[0]["trabajo"] == "f-123" and reg.hechos()[0]["trabajo"] == "f-123"


def test_un_hecho_solo_admite_palabras_de_la_lista(reg):
    with pytest.raises(ValueError):
        reg.anotar_hecho("lo_que_sea")
    reg.anotar_hecho("acceso_bloqueado", motivo="ana@practica.test dijo 246810")
    assert reg.hechos()[0]["motivo"] == "otro"
    assert {"solicitud", "visita", "autenticacion_iniciada", "sesion_reutilizada", "verificacion_solicitada", "verificacion_resuelta", "acceso_confirmado",
            "acceso_rechazado", "acceso_bloqueado", "extraccion_iniciada", "extraccion_finalizada", "entrega_iniciada", "entrega_confirmada"} <= set(TIPOS)


def test_pedir_una_cuenta_al_dia_es_una_solicitud_y_no_una_corrida(tmp_path, monkeypatch):
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path))
    monkeypatch.setattr(corrida, "al_dia", lambda *_: {"mensaje": "Al día.", "facturas": 1})
    monkeypatch.setattr(corrida, "ventana", lambda _: {})
    monkeypatch.setattr(corrida, "_guardar", lambda *_: {})
    monkeypatch.setattr(corrida, "publicar_reporte", lambda *a, **k: {"estado": "publicado"})
    corrida.correr(ANA, decir=lambda _: None)
    reg = corrida.registro()
    assert tipos(reg) == ["solicitud"] and reg.corridas() == []
