"""Ningún fallo se pierde: qué pasó, en qué paso, quién lo pidió y qué hacer. Datos inventados."""

import sqlite3
import time
import urllib.error
from datetime import date

import pytest
from starlette.testclient import TestClient
from test_millas import LectorFalso

from integraciones.cuentas import correr as corrida
from integraciones.cuentas.novedades import de_la_corrida, pidiendo, razon
from integraciones.cuentas.registro import Registro
from servicio.app import crear_app
from servicio.facturas import FINALES, Facturas

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}


@pytest.fixture
def reg(tmp_path):
    return Registro(tmp_path / "facturas.sqlite")


def ultima(registro):
    return registro.novedades()[-1]


def esperar(listo, segundos=5):
    fin = time.monotonic() + segundos
    while not listo():
        assert time.monotonic() < fin, "no terminó a tiempo"
        time.sleep(0.02)


# --- La corrida que se cae ---------------------------------------------------------------------------------------

def test_una_caida_dice_que_fallo_y_en_que_pantalla(reg):
    def se_cae(propio):
        decir = propio.contando(lambda _: None, "adobe:ana")
        decir("Pantalla: clave")
        decir("Pantalla: dentro")
        raise TimeoutError("https://sitio.test/secreto ana@practica.test")
    with pytest.raises(TimeoutError):
        corrida.con_traza(reg, "adobe:ana", se_cae)
    fila, aviso = reg.corridas()[0], ultima(reg)
    assert (fila["estado"], fila["error"], fila["paso"], fila["pantallas"]) == ("fallo", "TimeoutError", "dentro", "clave > dentro")
    assert aviso["tipo"] == "fallo" and "tardó" in aviso["mensaje"] and "dentro" in aviso["mensaje"] and "Qué hacer" in aviso["mensaje"]
    assert "secreto" not in str(fila) + str(aviso) and "ana@" not in str(fila) + str(aviso)


@pytest.mark.parametrize("error, dice", [
    (TimeoutError("x"), "tardó"), (urllib.error.URLError("x"), "internet"), (RuntimeError("net::ERR_NAME_NOT_RESOLVED at https://x.test"), "internet"),
    (PermissionError(13, "x"), "permiso"), (OSError(28, "x"), "espacio"), (sqlite3.OperationalError("database is locked"), "registro"),
    (KeyboardInterrupt(), "a mano"), (ZeroDivisionError("dato-privado"), "ZeroDivisionError")])
def test_cada_error_se_dice_en_palabras_y_sin_su_texto(error, dice):
    assert dice in razon(error) and "dato-privado" not in razon(error) and "x.test" not in razon(error)


def test_un_corte_a_mano_tambien_queda(reg):
    def cortar(_):
        raise KeyboardInterrupt
    with pytest.raises(KeyboardInterrupt):
        corrida.con_traza(reg, "adobe:ana", cortar)
    assert "a mano" in ultima(reg)["mensaje"]


@pytest.mark.parametrize("estado", sorted(set(FINALES) - {"ninguna", "fallo"}))
def test_todo_final_dice_que_paso_y_que_hacer(estado):
    tipo, mensaje = de_la_corrida(estado)
    assert tipo in ("fallo", "necesita_persona", "aviso") and "No terminó (" not in mensaje and "Qué hacer:" in mensaje


# --- Quién lo pidió ----------------------------------------------------------------------------------------------

def test_la_corrida_guarda_quien_la_pidio(tmp_path):
    for quien in ("terminal", "horario"):
        with pidiendo(quien):
            corrida.con_traza(Registro(tmp_path / "f.sqlite"), "adobe:ana", lambda _: {"estado": "completado"})
    corrida.con_traza(Registro(tmp_path / "f.sqlite"), "adobe:ana", lambda _: {"estado": "completado"})
    assert [c["pidio"] for c in Registro(tmp_path / "f.sqlite").corridas()] == [None, "horario", "terminal"]


def test_quien_lo_pidio_llega_a_todas_las_cuentas_a_la_vez(tmp_path, monkeypatch):
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path))
    monkeypatch.setenv("FACTURAS_CUENTAS", "adobe:uno, adobe:dos")
    monkeypatch.setattr(corrida, "ventana", lambda t: {})
    monkeypatch.setattr(corrida, "_entrar", lambda *a, **k: {"estado": "sin_acceso", "nuevas": 0, "ya_estaban": 0})
    monkeypatch.setattr(corrida, "publicar_reporte", lambda *a, **k: {"estado": "publicado"})
    with pidiendo("chat"):
        corrida.correr("adobe:todas", decir=lambda _: None)
    assert [c["pidio"] for c in corrida.registro().corridas()] == ["chat", "chat"]


def test_un_registro_viejo_gana_las_columnas_y_conserva_sus_corridas(tmp_path):
    with sqlite3.connect(tmp_path / "f.sqlite") as c:
        c.execute("CREATE TABLE corridas (corrida TEXT, proveedor TEXT, inicio TEXT, fin TEXT, estado TEXT, PRIMARY KEY (corrida))")
        c.execute("INSERT INTO corridas VALUES ('c-1', 'adobe:ana', '2026-12-30T10:00:00+00:00', '2026-12-30T10:01:00+00:00', 'completado')")
    vieja = Registro(tmp_path / "f.sqlite").corridas()[0]
    assert (vieja["corrida"], vieja["pidio"], vieja["error"]) == ("c-1", None, None)


# --- El código, sin el número ------------------------------------------------------------------------------------

class Correo:
    def __init__(self, **traza):
        self._traza = {"entregado": False, "ejecucion": "", "motivo": "", "segundos": None, **traza}

    def traza(self):
        return self._traza


@pytest.mark.parametrize("pantallas, estado, traza, espera", [
    (["clave", "codigo", "dentro"], "completado", {"entregado": True, "segundos": 31}, ("n8n", "si", "31")),
    (["clave", "codigo"], "falta_codigo", {"entregado": True, "segundos": 20}, ("n8n", "no", "20")),
    (["clave", "codigo"], "falta_codigo", {"motivo": "no_llego", "segundos": 90}, ("nadie", None, "90")),
    (["clave", "codigo", "dentro"], "completado", {"motivo": "no_llego", "segundos": 90}, ("persona", "si", "90")),
    (["clave", "dentro"], "completado", {}, ("no_lo_pidio", None, None))])
def test_del_codigo_queda_quien_cuanto_tardo_y_si_sirvio(reg, pantallas, estado, traza, espera):
    corrida.con_traza(reg, "amazon", lambda _: {"estado": estado, "pantallas": pantallas}, Correo(**traza))
    fila = reg.corridas()[0]
    assert (fila["codigo_por"], fila["codigo_sirvio"], fila["codigo_segundos"]) == espera


def test_si_el_sitio_no_acepto_el_codigo_no_dice_que_nadie_lo_escribio(reg):
    corrida.con_traza(reg, "amazon", lambda _: {"estado": "falta_codigo", "pantallas": ["codigo"]}, Correo(entregado=True))
    assert "no aceptó el código" in ultima(reg)["mensaje"]


# --- Lo que falla fuera del ingreso ------------------------------------------------------------------------------

@pytest.fixture
def real(tmp_path, monkeypatch):
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path))
    monkeypatch.delenv("FACTURAS_CUENTAS", raising=False)
    monkeypatch.delenv("FACTURAS_VISTA", raising=False)
    monkeypatch.setattr(corrida, "ventana", lambda t: {})
    monkeypatch.setattr(corrida, "_entrar", lambda *a, **k: {"estado": "completado", "nuevas": 1, "ya_estaban": 0})
    monkeypatch.setattr(corrida, "publicar_reporte", lambda *a, **k: {"estado": "publicado"})
    monkeypatch.setattr(corrida, "subir_pendientes", lambda *a, **k: {"drive": "subidas", "subidas": 1, "pendientes": 0})
    return corrida.registro


def fallos(registro):
    return [n["mensaje"] for n in registro().novedades() if n["tipo"] == "fallo"]


def test_si_drive_falla_queda_en_la_bitacora(real, monkeypatch):
    monkeypatch.setattr(corrida, "subir_pendientes", lambda *a, **k: {"drive": "falló", "subidas": 0, "pendientes": 3})
    corrida.correr("adobe:ana", decir=lambda _: None)
    assert len(fallos(real)) == 1 and "Drive" in fallos(real)[0] and "3" in fallos(real)[0]


def test_si_todo_sale_bien_no_inventa_fallos(real):
    corrida.correr("adobe:ana", decir=lambda _: None)
    assert fallos(real) == []


def test_si_el_excel_no_se_actualiza_queda_en_la_bitacora(real, monkeypatch):
    monkeypatch.setattr(corrida, "publicar_reporte", lambda *a, **k: {"estado": "bloqueado", "motivo": "Está abierto."})
    corrida.correr("adobe:ana", decir=lambda _: None)
    assert "Excel" in fallos(real)[0] and "Está abierto." in fallos(real)[0]


def test_si_habia_otra_corrida_queda_que_no_se_entro(real):
    with corrida.turno() as mio:
        assert mio and corrida.correr("adobe:ana")["estado"] == "espera_turno"
    assert "otra corrida" in ultima(real())["mensaje"] and ultima(real())["cuenta"] == "adobe:ana"


@pytest.mark.parametrize("texto", ["adobe:todas", "adobe:entrega"])
def test_sin_lista_de_cuentas_tambien_queda(real, monkeypatch, tmp_path, texto):
    monkeypatch.setattr(corrida, "LISTA_ENTREGA", tmp_path / "no-existe.txt")
    assert corrida.correr(texto)["estado"] == "sin_cuentas"
    assert ultima(real())["tipo"] == "necesita_persona"


def test_una_caida_antes_de_entrar_queda_una_sola_vez(real, monkeypatch):
    def se_cae(_):
        raise PermissionError(13, "ruta-privada")
    monkeypatch.setattr(corrida, "ventana", se_cae)
    with pytest.raises(PermissionError):
        corrida.correr("adobe:ana")
    assert len(fallos(real)) == 1 and "permiso" in fallos(real)[0] and "ruta-privada" not in fallos(real)[0]


# --- El servicio --------------------------------------------------------------------------------------------------

def servicio(tmp_path, correr, **mas):
    anotados = []
    return Facturas(tmp_path / "s", correr, anotar=lambda *a: anotados.append(a), **mas), anotados


def test_si_el_trabajo_se_cae_queda_en_la_bitacora(tmp_path):
    def se_cae(*_):
        raise RuntimeError("texto-privado")
    facturas, anotados = servicio(tmp_path, se_cae)
    trabajo = facturas.iniciar("adobe")["trabajo"]
    esperar(lambda: anotados)
    tipo, mensaje, cuenta = anotados[0]
    assert (tipo, cuenta) == ("fallo", "adobe") and trabajo in mensaje and "RuntimeError" in mensaje and "privado" not in mensaje


def test_lo_que_ya_anoto_la_corrida_no_se_repite(tmp_path, reg):
    def se_cae(*_):
        corrida.con_traza(reg, "adobe", lambda _: 1 / 0)
    facturas, anotados = servicio(tmp_path, se_cae)
    trabajo = facturas.iniciar("adobe")["trabajo"]
    esperar(lambda: facturas.ver(trabajo)["estado"] == "detenido")
    assert anotados == [] and ultima(reg)["tipo"] == "fallo"


def test_si_n8n_no_responde_al_pedir_el_codigo_queda(tmp_path):
    def n8n_caido(_):
        raise OSError("http://n8n.test")

    def correr(_, pedir_codigo):
        pedir_codigo()
        esperar(lambda: anotados)
        return {"estado": "falta_codigo"}
    facturas, anotados = servicio(tmp_path, correr, pedir_codigo_a=n8n_caido)
    facturas.iniciar("adobe")
    esperar(lambda: anotados)
    assert anotados[0][0] == "necesita_persona" and "n8n" in anotados[0][1] and "n8n.test" not in anotados[0][1]


@pytest.mark.parametrize("campos, quien", [({"pidio": "chat"}, "chat"), ({"clave": "adobe:2026-12-31"}, "horario"), ({}, "servicio"),
                                          ({"pidio": "<cualquier cosa>"}, "servicio")])
def test_el_servicio_dice_quien_lo_pidio(tmp_path, reg, campos, quien):
    cliente = TestClient(crear_app(tmp_path / "a", CLAVE, hoy=lambda: date(2026, 12, 31), lector_millas=LectorFalso([True]),
                                   correr_facturas=lambda cuenta, _: corrida.con_traza(
                                       Registro(tmp_path / "facturas.sqlite"), cuenta, lambda _: {"estado": "completado"}),
                                   registro_facturas=reg, avisar=lambda *_: None))
    cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "facturas", "proveedor": "adobe:ana", **campos})
    esperar(lambda: reg.corridas() and reg.corridas()[0]["fin"])
    assert reg.corridas()[0]["pidio"] == quien


def test_si_las_millas_fallan_queda_en_la_bitacora(tmp_path, reg):
    class Roto(LectorFalso):
        def __getattribute__(self, nombre):
            if nombre.startswith("__"):
                return super().__getattribute__(nombre)
            raise RuntimeError("texto-privado")
    cliente = TestClient(crear_app(tmp_path / "a", CLAVE, hoy=lambda: date(2026, 12, 31), lector_millas=Roto([True]),
                                   correr_facturas=lambda *_: {}, registro_facturas=reg, avisar=lambda *_: None))
    cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "millas", "programa": "lifemiles"})
    esperar(lambda: any(n["cuenta"] == "lifemiles" and n["tipo"] == "fallo" for n in reg.novedades()))
    assert "privado" not in str(reg.novedades())


# --- El resumen por cuenta ----------------------------------------------------------------------------------------

def test_el_resumen_dice_como_va_cada_cuenta(reg):
    for cuenta, estado in (("adobe:ana", "completado"), ("adobe:beto", "completado"), ("adobe:beto", "clave_rechazada"),
                           ("adobe:beto", "clave_rechazada")):
        corrida.con_traza(reg, cuenta, lambda _, estado=estado: {"estado": estado})
    ana, beto = reg.resumen_por_cuenta()
    assert (ana["cuenta"], ana["corridas"], ana["bien"], ana["fallos_seguidos"], ana["ultimo"]) == ("adobe:ana", 1, 1, 0, "completado")
    assert (beto["corridas"], beto["bien"], beto["fallos_seguidos"], beto["ultimo"]) == (3, 1, 2, "clave_rechazada")
    assert beto["ultimo_bueno"] and "clave" in beto["que_paso"] and "Qué hacer" in beto["que_paso"]


def test_el_resumen_conserva_en_que_paso_se_cayo(reg):
    def se_cae(propio):
        propio.contando(lambda _: None, "adobe:ana")("Pantalla: dentro")
        raise TimeoutError
    with pytest.raises(TimeoutError):
        corrida.con_traza(reg, "adobe:ana", se_cae)
    assert reg.resumen_por_cuenta()[0]["que_paso"] == ultima(reg)["mensaje"]


def test_la_ruta_de_la_bitacora_trae_el_resumen(tmp_path, reg):
    corrida.con_traza(reg, "adobe:ana", lambda _: {"estado": "clave_rechazada"})
    cliente = TestClient(crear_app(tmp_path / "a", CLAVE, hoy=lambda: date(2026, 12, 31), lector_millas=LectorFalso([True]),
                                   correr_facturas=lambda *_: {}, registro_facturas=reg, avisar=lambda *_: None))
    visto = cliente.get("/novedades", headers=CON_CLAVE).json()
    assert [c["cuenta"] for c in visto["cuentas"]] == ["adobe:ana"]


def test_un_reporte_que_no_se_pudo_preparar_queda(tmp_path):
    from servicio.corridas import Corridas

    archivo, anotados = tmp_path / "gastos.csv", []
    archivo.write_text("esto no es una exportación\n", encoding="utf-8")

    class Fuente:
        configurado = True

        def archivo(self):
            return archivo

        def __getattr__(self, nombre):
            raise RuntimeError("texto-privado")
    corridas = Corridas(tmp_path / "c", Fuente(), lambda: None, True, anotar=lambda *a: anotados.append(a))
    assert corridas.preparar("recibos")["estado"] == "detenido"
    assert len(anotados) == 1 and anotados[0][0] == "fallo" and anotados[0][2] == "recibos" and "privado" not in anotados[0][1]


def test_ninguna_prueba_llega_al_registro_de_trabajo():
    from pathlib import Path

    casa = Path.home() / "Documents" / "Finanzas"
    assert casa not in corrida.base().parents and casa not in corrida._base_practica().parents
