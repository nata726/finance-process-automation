"""Apagar la práctica cierra su ventana de LifeMiles, y nunca la de la cuenta real. Procesos inventados."""

import subprocess
import sys
import time
from pathlib import Path

AGENTE = Path(__file__).resolve().parents[1]


def _proceso(*senales):
    return subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)", *senales])


def test_se_cierra_la_ventana_de_la_practica_y_no_la_real(tmp_path):
    practica = _proceso(f"--user-data-dir={tmp_path}/salidas/practica/puntos/chrome-debug")
    portal = _proceso(f"{tmp_path}/integraciones/puntos/agente_millas.py", "_portal")
    real = _proceso(f"--user-data-dir={tmp_path}/hermes-lifemiles/chrome-debug")
    try:
        time.sleep(0.5)
        corrida = subprocess.run(["make", "-s", f"CURDIR={tmp_path}", "_cerrar-ventana-practica"], cwd=AGENTE, capture_output=True, text=True)
        assert corrida.returncode == 0, corrida.stderr
        assert practica.wait(5) != 0 and portal.wait(5) != 0
        assert real.poll() is None
        assert subprocess.run(["make", "-s", f"CURDIR={tmp_path}", "_cerrar-ventana-practica"], cwd=AGENTE).returncode == 0  # sin nada abierto no falla
    finally:
        for p in (practica, portal, real):
            p.kill()


def test_encender_lo_real_y_apagar_la_cierran():
    texto = (AGENTE / "Makefile").read_text(encoding="utf-8")
    for orden in ("real", "apagar"):
        receta = texto.split(f"\n{orden}:", 1)[1].split("\n\n", 1)[0]
        assert "_cerrar-ventana-practica" in receta, orden
