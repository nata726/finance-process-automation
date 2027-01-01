"""La bitácora: qué guarda, qué tapa y cómo se junta con lo que avisa n8n. Datos inventados."""

from datetime import date

import pytest
from starlette.testclient import TestClient
from test_millas import LectorFalso

from integraciones.cuentas.correr import con_traza
from integraciones.cuentas.novedades import juntar, limpiar, momento
from integraciones.cuentas.registro import Registro
from servicio.app import crear_app

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}


@pytest.mark.parametrize("texto, queda", [
    ("Entró ana@practica.test", "Entró [correo]"), ("Quedó en https://drive.ejemplo/abc?x=1 hoy", "Quedó en [enlace] hoy"),
    ("Cobro de US$10.70 y 1,234.50", "Cobro de [importe] y [importe]"), ("El código es: 4821", "El código es: [tapado]"),
    ("Llegó 246810", "Llegó [tapado]"), ("2026-11: completo, 2 de 8. Desde el 2027-01-01", "2026-11: completo, 2 de 8. Desde el 2027-01-01")])
def test_tapa_lo_que_no_debe_quedar_escrito(texto, queda):
    assert limpiar(texto) == queda


def test_una_corrida_deja_como_empezo_y_como_termino(tmp_path):
    r = Registro(tmp_path / "f.sqlite")
    con_traza(r, "adobe:ana", lambda propio: {"estado": "clave_rechazada"})
    con_traza(r, "adobe:ana", lambda propio: {"estado": "completado", "nuevas": 2, "ya_estaban": 1})
    with pytest.raises(ZeroDivisionError):
        con_traza(r, "adobe:beto", lambda propio: 1 / 0)
    assert [(n["cuenta"], n["tipo"]) for n in r.novedades()] == [
        ("adobe:ana", "empezo"), ("adobe:ana", "necesita_persona"), ("adobe:ana", "empezo"), ("adobe:ana", "listo"),
        ("adobe:beto", "empezo"), ("adobe:beto", "fallo")]
    assert "2 facturas nuevas" in r.novedades(cuenta="ana")[-1]["mensaje"] and len(r.novedades(limite=1)) == 1


def test_las_corridas_de_antes_de_la_bitacora_tambien_salen(tmp_path):
    r = Registro(tmp_path / "f.sqlite")
    propio, corrida = r.empezar_corrida("adobe:ana")
    r.cerrar_corrida(corrida, estado="lista_ilegible")
    assert [(n["cuenta"], n["tipo"]) for n in r.novedades()] == [("adobe:ana", "fallo")]


def test_un_aviso_que_pide_a_la_persona_se_distingue(tmp_path):
    r, dicho = Registro(tmp_path / "f.sqlite"), []
    dice = r.contando(dicho.append, "adobe:ana")
    dice("Pantalla: dentro")
    dice("Pasa tú la comprobación de «soy humano» en la ventana.")
    assert [n["tipo"] for n in r.novedades()] == ["aviso", "necesita_persona"] and len(dicho) == 2


def test_ordena_horas_de_distintas_zonas():
    fila = lambda hora, m: {"hora": hora, "cuenta": None, "mensaje": m}  # noqa: E731
    r = juntar([fila("2026-12-30T21:00:00+00:00", "b")], [fila("2026-12-30T15:59:00-05:00", "a"), fila("2026-12-30T21:00:01.500Z", "c")])
    assert [f["mensaje"] for f in r] == ["a", "b", "c"]
    assert momento("no es una hora") < momento("2026-01-01")


def test_la_ruta_junta_todo_y_pide_la_clave(tmp_path, monkeypatch):
    monkeypatch.delenv("AGENTE_PRACTICA", raising=False)
    r = Registro(tmp_path / "facturas.sqlite")
    cliente = TestClient(crear_app(tmp_path / "agente", CLAVE, hoy=lambda: date(2026, 12, 30), lector_millas=LectorFalso([True]),
                                   correr_facturas=lambda *_: {}, registro_facturas=r, avisar=lambda *_: None))
    assert cliente.get("/novedades").status_code == 401
    r.anotar_novedad("falta", "2026-11: factura falta", "adobe:ana", "2026-11")
    r.anotar_situacion([{"cuenta": "Ana", "mes": "2026-11", "factura": "falta", "recibo": "falta", "motivo": "No cargó."},
                        {"cuenta": "Beto", "mes": "2026-11", "factura": "en Drive", "recibo": "en Drive", "motivo": None}])
    cliente.post("/eventos", headers=CON_CLAVE, json={"tipo": "notificacion", "estado": "fallida", "workflow": "Avisos", "remitente": "x@y.test"})
    cliente.post("/eventos", headers=CON_CLAVE, json={"tipo": "ejecucion", "estado": "fin", "workflow": "Avisos"})
    visto = cliente.get("/novedades", headers=CON_CLAVE).json()
    assert [(n["origen"], n["tipo"]) for n in visto["novedades"]] == [("cuentas", "falta"), ("n8n", "fallo")]
    assert [p["cuenta"] for p in visto["pendiente"]] == ["Ana"] and "x@y" not in str(visto)
    assert [n["origen"] for n in cliente.get("/novedades?cuenta=ana", headers=CON_CLAVE).json()["novedades"]] == ["cuentas"]
    assert cliente.get("/novedades?desde=2099-01-01", headers=CON_CLAVE).json()["novedades"] == []
    entregas = cliente.get("/cuentas", headers=CON_CLAVE).json()["entregas"]
    assert len(entregas) == 2 and "enlace_factura" not in entregas[0]
