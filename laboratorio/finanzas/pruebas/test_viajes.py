"""T9 (vuelos cancelados) y T6 (millas), contra un resultado escrito a mano."""

import json
from datetime import date
from decimal import Decimal

import pytest
import t6
import t9
from datos_ficticios import DATOS

ESPERADO = json.loads((DATOS / "completo/esperado.json").read_text(encoding="utf-8"))
HOY = date(2026, 12, 15)
FARO, BRISA = "AEROLINEA FARO FICTICIA", "AEROLINEA BRISA FICTICIA"


def mov(id_, importe, dia=11, desc=FARO, categoria="Pasajes aéreos"):
    return {"cuenta": "tarjeta", "id": id_, "fecha": date(2026, 12, dia), "descripcion": desc,
            "importe": Decimal(importe), "categoria": categoria}


def aviso(cargo="V-1", importe="100.00", dia=12, **cambios):
    return {"fuente": "socio", "contenido": "cancelacion_comprador", "fecha": date(2026, 12, dia), "cargo_id": cargo,
            "aerolinea": FARO, "importe_cancelado": Decimal(importe) if importe else None, "devolucion": "dinero", **cambios}


def caso(avisos, movimientos, decisiones=(), **opciones):
    hechos = t9.evaluar(avisos, movimientos, opciones.pop("pendientes", []), list(decisiones), HOY, **opciones)["casos"]
    return {c["id"]: (c["estado"], c["regla"]) for c in hechos}


def decision(id_, que, referencia="", proceso="t9"):
    return {"proceso": proceso, "id": id_, "decision": que, "referencia": referencia, "motivo": "ficticio", "quien": "Daniel"}


def test_t9_abono_igual_se_propone_y_solo_daniel_concilia():
    movs = [mov("V-1", "-100.00"), mov("A-1", "100.00", 13)]
    assert caso([aviso()], movs)["V-1"] == ("propuesto", "R-T9-104")
    assert caso([aviso()], movs, [decision("V-1", "confirmar", "A-1")])["V-1"][0] == "conciliado"
    assert caso([aviso()], movs, [decision("V-1", "confirmar", "A-9")])["V-1"][0] == "en_revision"


@pytest.mark.parametrize("importe", ["50.00", "120.00"])
def test_t9_importe_distinto_va_a_revision(importe):
    assert caso([aviso()], [mov("V-1", "-100.00"), mov("A-1", importe, 13)])["V-1"] == ("en_revision", "R-T9-103")


def test_t9_exige_los_tres_importes():
    """El cargo no coincide con lo cancelado, aunque el abono sí."""
    assert caso([aviso()], [mov("V-1", "-200.00"), mov("A-1", "100.00", 13)])["V-1"] == ("en_revision", "R-T9-103")
    assert caso([aviso()], [mov("A-1", "100.00", 13)])["V-1"][0] == "en_revision"


def test_t9_un_abono_no_cierra_dos_casos():
    movs = [mov("V-1", "-100.00"), mov("V-2", "-100.00"), mov("A-1", "100.00", 13)]
    dos = [aviso(), aviso("V-2")]
    assert {e for e, _ in caso(dos, movs).values()} == {"en_revision"}
    despues = caso(dos, movs, [decision("V-1", "confirmar", "A-1")])
    assert despues == {"V-1": ("conciliado", "R-T9-104"), "V-2": ("en_revision", "R-T9-101")}
    assert caso(dos, movs, [decision("V-1", "confirmar", "A-1"), decision("V-2", "confirmar", "A-1")])["V-2"][0] == "en_revision"


def test_t9_dos_abonos_posibles_no_elige():
    assert caso([aviso()], [mov("V-1", "-100.00"), mov("A-1", "100.00", 13), mov("A-2", "100.00", 14)])["V-1"] == \
        ("en_revision", "R-T9-103")


def test_t9_credito_no_es_dinero():
    assert caso([aviso(devolucion="credito")], [mov("V-1", "-100.00"), mov("A-1", "100.00", 13)])["V-1"] == ("credito", "R-T9-102")


def test_t9_sin_abono():
    movs = [mov("V-1", "-100.00"), mov("X", "-1.00", 14)]
    assert caso([aviso()], movs)["V-1"] == ("pendiente", "R-T9-105")
    assert caso([aviso()], movs, plazo=30)["V-1"][0] == "pendiente"
    assert caso([aviso()], movs, plazo=2)["V-1"] == ("vencido", "R-T9-106")
    assert caso([aviso()], movs, [decision("V-1", "cerrar")])["V-1"][0] == "cerrado"


def test_t9_no_dice_que_no_llego_si_no_se_pudo_mirar():
    assert caso([aviso(dia=14)], [mov("V-1", "-100.00")])["V-1"][0] == "por_verificar"
    movs = [mov("V-1", "-100.00"), mov("X", "-1.00", 14)]
    assert caso([aviso()], movs, pendientes=[mov("A-1", "100.00", 13)])["V-1"][0] == "por_verificar"


def test_t9_avisos_que_no_abren_caso():
    movs = [mov("V-1", "-100.00"), mov("X", "-1.00", 14)]
    assert caso([aviso(contenido="reserva")], movs) == {}
    assert caso([aviso(contenido="cancelacion_aerolinea")], movs)["V-1"] == ("recibido", "R-T9-002")
    assert len(caso([aviso(), aviso(fuente="notificacion")], movs)) == 1
    assert caso([aviso(), aviso(fuente="notificacion", importe="90.00")], movs)["V-1"][0] == "en_revision"


def test_t9_abono_sin_caso_es_una_senal():
    salida = t9.evaluar([], [mov("A-1", "100.00")], [], [], HOY, aerolineas=[FARO])
    assert [s["regla"] for s in salida["senales"]] == ["R-T9-201"]


PROGRAMAS = {FARO: {"cuenta_empresa": True, "enlace": "e"}, BRISA: {"cuenta_empresa": False, "enlace": "b"}}


def reserva(**cambios):
    return {"cargo_id": "V-1", "tipo": "vuelo", "viajero": "miembro-b", "titular": "miembro-b", "recorrido": "A - B",
            "fecha_vuelo": date(2026, 12, 12), "estado": "vigente", **cambios}


def ev(cuenta="empresa", acceso="si", aparece="no", puntos="no_se_ve"):
    return {"cargo_id": "V-1", "cuenta": cuenta, "fecha_consulta": date(2026, 12, 14), "acceso": acceso,
            "aparece": aparece, "puntos": puntos}


def vuelo(reservas, evidencia=(), movimiento=None, decisiones=(), margen=None, en_t9=()):
    return [(v["estado"], v["regla"]) for v in t6.evaluar([movimiento or mov("V-1", "-100.00")], reservas, list(evidencia),
                                                          PROGRAMAS, list(decisiones), HOY, margen, set(en_t9))["vuelos"]][0]


@pytest.mark.parametrize("reservas, evidencia, margen, esperado", [
    ([reserva()], [], None, ("por_revisar", "R-T6-15")),
    ([reserva(fecha_vuelo=date(2027, 1, 1))], [], None, ("por_volar", "R-T6-04")),
    ([reserva(tipo="hotel")], [], None, ("fuera", "R-T6-03")),
    ([reserva(estado="cancelado_comprador")], [], None, ("fuera", "R-T6-01")),
    ([reserva(estado="cancelado_aerolinea")], [], None, ("en_revision", "R-T6-01")),
    ([], [], None, ("en_revision", "R-T6-05")),
    ([reserva(viajero="socio")], [], None, ("en_revision", "R-T6-99")),
    ([reserva(viajero="socio", titular="socio")], [], None, ("en_revision", "R-T6-14")),
    ([reserva()], [ev(acceso="no")], None, ("pendiente_de_acceso", "R-T6-20")),
    ([reserva()], [ev(aparece="si", puntos="si")], None, ("propuesto", "R-T6-21")),
    ([reserva()], [ev(aparece="si")], None, ("en_revision", "R-T6-99")),
    ([reserva()], [ev()], None, ("pendiente_de_acreditacion", "R-T6-22")),
    ([reserva()], [ev()], 7, ("pendiente_de_acreditacion", "R-T6-22")),
    ([reserva()], [ev()], 1, ("en_revision", "R-T6-13")),
    ([reserva()], [ev(), ev("personal")], 1, ("sin_puntos", "R-T6-23")),
])
def test_t6_tabla_de_decision(reservas, evidencia, margen, esperado):
    assert vuelo(reservas, evidencia, margen=margen) == esperado


def test_t6_cargos_que_no_son_un_pasaje():
    assert vuelo([], movimiento=mov("V-1", "-5.00", categoria="Servicios de viaje")) == ("fuera", "R-T6-02")
    assert vuelo([], movimiento=mov("V-1", "-5.00", categoria="Otra")) == ("en_revision", "R-T6-99")


def test_t6_solo_daniel_confirma_y_un_cancelado_sale():
    bien = [ev(aparece="si", puntos="si")]
    assert vuelo([reserva()], bien, decisiones=[decision("V-1", "confirmar", proceso="t6")])[0] == "confirmado"
    assert vuelo([reserva()], decisiones=[decision("V-1", "confirmar", proceso="t6")])[0] == "por_revisar"
    assert vuelo([reserva()], bien, en_t9=["V-1"]) == ("fuera", "R-T6-01")
