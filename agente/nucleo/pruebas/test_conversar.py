"""La terminal no se queda callada: si el agente falla, lo dice. Servidor inventado."""

from types import SimpleNamespace

import conversar


def cliente(**hilo):
    return SimpleNamespace(threads=SimpleNamespace(get=lambda _: hilo, get_state=lambda _: {"values": {"messages": []}}))


def test_si_el_agente_falla_la_terminal_lo_dice(capsys):
    conversar._esperar(cliente(status="error", error={"error": "ErrorDelModelo", "message": "400 no se aceptó\nlínea larga"}), "h", 0)
    salida = capsys.readouterr().out
    assert "El agente se detuvo" in salida and "ErrorDelModelo" in salida and "400 no se aceptó" in salida and "línea larga" not in salida


def test_si_termina_bien_no_inventa_un_fallo(capsys):
    conversar._esperar(cliente(status="idle"), "h", 0)
    assert "se detuvo" not in capsys.readouterr().out
