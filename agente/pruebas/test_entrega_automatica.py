"""Lo que falta se busca solo: ni meses que nadie pidió, ni cuentas completas, ni una clave ya rechazada. Datos inventados."""

import pytest

from integraciones.cuentas import correr
from servicio.facturas import _de_la_entrega


@pytest.fixture
def entorno(tmp_path, monkeypatch):
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path / "facturas"))
    lista = tmp_path / "entrega.txt"
    lista.write_text("adobe:ana = Ana\nadobe:beto = Beto\nadobe:caro = Caro\nadobe:dani = Dani ! Sin clave.\n")
    monkeypatch.setattr(correr, "LISTA_ENTREGA", lista)
    pedidos = []

    def entregar(meses, solo=(), otra_vez=(), decir=print):
        pedidos.append((meses, set(solo)))
        return {"estado": "completado", "entregas": []}
    monkeypatch.setattr(correr, "entregar_suscripciones", entregar)
    return correr.registro(), pedidos, lista


def fila(cuenta, mes, factura, recibo=None, motivo=None):
    return {"cuenta": cuenta, "mes": mes, "factura": factura, "recibo": recibo or factura, "motivo": motivo}


def test_pide_solo_lo_pendiente(entorno):
    r, pedidos, _ = entorno
    r.anotar_situacion([fila("Ana", "2026-11", "en Drive"), fila("Ana", "2026-12", "aún no toca"), fila("Beto", "2026-11", "no hay"),
                        fila("Beto", "2026-12", "en Drive"), fila("Caro", "2026-12", "en Drive", "falta"),
                        fila("Dani", "2026-11", "pendiente")])
    assert correr.correr("adobe:entrega")["estado"] == "completado"
    assert pedidos == [(["2026-12"], {"adobe:ana", "adobe:caro"})]


def test_si_no_falta_nada_no_entra(entorno):
    r, pedidos, _ = entorno
    r.anotar_situacion([fila("Ana", "2026-11", "en Drive")])
    assert correr.correr("adobe:entrega")["estado"] == "completado" and pedidos == []


def test_una_clave_rechazada_no_se_reintenta_sola(entorno):
    r, pedidos, _ = entorno
    r.anotar_situacion([fila("Ana", "2026-11", "falta")])
    correr.con_traza(r, "adobe:ana", lambda _: {"estado": "clave_rechazada"})
    assert correr.correr("adobe:entrega")["estado"] == "incompleto" and pedidos == []
    assert any(n["tipo"] == "necesita_persona" and "rechazó la clave" in n["mensaje"] for n in r.novedades())


def test_una_cuenta_que_pasa_a_activa_entra_sola(entorno):
    r, pedidos, lista = entorno
    r.anotar_situacion([fila("Dani", "2026-11", "pendiente")])
    lista.write_text("adobe:dani = Dani\n")
    correr.correr("adobe:entrega")
    assert pedidos == [(["2026-11"], {"adobe:dani"})]


def test_el_trabajo_dice_que_esta_y_que_no():
    estado, mensaje, resumen = _de_la_entrega({"estado": "incompleto", "entregas": [
        fila("Ana", "2026-11", "en Drive"), fila("Caro", "2026-12", "en Drive", "falta", "No aparece el recibo.")]})
    assert estado == "incompleto" and "1 de 2" in mensaje and "Caro 2026-12 (No aparece el recibo.)" in mensaje
    assert len(resumen["entregas"]) == 2
    assert _de_la_entrega({"estado": "sin_drive", "motivo": "Sin clave.", "entregas": []})[0] == "detenido"
