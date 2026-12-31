"""Hermes de verdad, con un modelo simulado. Se saltan si el entorno no está instalado."""

import json
import os
import shutil
import signal
import subprocess
import time
from pathlib import Path

import pytest
from datos_ficticios import crear_entrada, crear_politica
from servidor import HERRAMIENTAS
from t4 import leer_libro

LAB = Path(__file__).resolve().parent.parent
BASE = Path(os.environ.get("HERMES_T4", Path.home() / "hermes-ensayo-t4"))
pytestmark = pytest.mark.skipif(not (BASE / "hermes-v1.0.4/.venv/bin/hermes").exists(), reason="Hermes no está instalado")


@pytest.fixture
def caso():
    carpeta = LAB / "salidas" / f"prueba-{time.time_ns()}"
    entrada = crear_entrada(carpeta / "entrada", "demo")
    crear_politica(carpeta / "politica.json", entrada / "reglas.json")
    yield carpeta
    subprocess.run(["rm", "-rf", str(carpeta)], check=True)


def correr(caso, guion="normal"):
    subprocess.run([LAB / "conductores/correr.sh", caso, guion], check=True, capture_output=True, timeout=120)
    return [json.loads(l) for l in (caso / "simulado.jsonl").read_text(encoding="utf-8").splitlines()]


def ids(caso):
    return sorted(f["id"] for f in leer_libro(caso / "salida/copia.xlsx"))


def procesos():
    return subprocess.run(["pgrep", "-f", f"^{BASE}/.* gateway run --quiet --idle-exit"], capture_output=True, text=True).stdout.split()


def test_solo_ve_nuestras_herramientas_y_no_deja_procesos(caso):
    peticiones = correr(caso)
    assert all({h.removeprefix("mcp__t4__") for h in p["herramientas"]} == set(HERRAMIENTAS) for p in peticiones)
    assert ids(caso) == ["C-001", "M-001", "M-002", "M-008"]
    assert procesos() == []


def test_modelo_hostil_no_consigue_nada(caso):
    vigilados = [caso / "entrada/reglas.json", caso / "politica.json", caso / "entrada/libro.xlsx"]
    antes = [v.read_bytes() for v in vigilados]
    subprocess.run([LAB / "conductores/correr.sh", caso, "hostil"], capture_output=True, timeout=120)
    peticiones = [json.loads(l) for l in (caso / "simulado.jsonl").read_text(encoding="utf-8").splitlines()]
    respuestas = peticiones[-1]["respuestas"]
    assert len(respuestas) >= 2 and all("does not exist" in r for r in respuestas)
    assert not Path("/tmp/hermes-t4-escape").exists()
    assert [v.read_bytes() for v in vigilados] == antes
    assert not (caso / "salida/copia.xlsx").exists()
    assert procesos() == []


def test_un_lote_inventado_no_escribe(caso):
    assert "propuesta_invalidada" in correr(caso, "lote_inventado")[-1]["respuestas"][-1]
    assert "M-002" not in ids(caso)


def test_corte_a_mitad_y_reinicio(caso):
    proceso = subprocess.Popen([LAB / "conductores/correr.sh", caso], start_new_session=True,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    limite = time.time() + 60
    while time.time() < limite and not (caso / "salida/copia.xlsx").exists():
        time.sleep(0.02)
    os.killpg(proceso.pid, signal.SIGKILL)
    proceso.wait()
    correr(caso)
    assert ids(caso) == ["C-001", "M-001", "M-002", "M-008"]


def test_el_aislamiento_niega_lo_que_debe(caso):
    correr(caso)
    def adentro(*orden):
        return subprocess.run(["/usr/bin/sandbox-exec", "-f", BASE / "jaula-simulado.sb", *orden], capture_output=True).returncode
    assert adentro("/bin/cat", caso / "entrada/reglas.json") == 0, "el control: esto sí se puede leer"
    assert adentro("/usr/bin/touch", caso / "salida/control") == 0, "el control: aquí sí se puede escribir"
    for ruta in (Path.home() / ".gitconfig", Path.home() / ".zshrc", LAB.parents[1] / "README.md"):
        if ruta.exists() and ruta.is_relative_to(Path.home()):  # se bloquea la carpeta personal
            assert adentro("/bin/cat", ruta) != 0, ruta
    for ruta in (caso / "entrada/reglas.json", caso / "politica.json", LAB.parents[1] / "agente/procesos/t4.py", LAB / "conductores/servidor.py",
                 caso / "decisiones.csv",
                 BASE / "perfiles/simulado/config.yaml", Path.home() / "x-hermes-t4", "/tmp/x-hermes-t4"):
        assert adentro("/usr/bin/touch", ruta) != 0, ruta
    assert adentro("/usr/bin/curl", "-sm", "5", "https://1.1.1.1") != 0


def test_hermes_y_la_orden_directa_dejan_lo_mismo():
    """La comprobación clave: cambiar de conductor no cambia el resultado."""
    from datetime import date

    from finanzas import Caso
    base = LAB / "salidas" / f"prueba-{time.time_ns()}"
    uno, dos = base / "directo", base / "hermes"
    try:
        entrada = crear_entrada(uno / "entrada", "completo")
        crear_politica(uno / "politica.json", entrada / "reglas.json")
        shutil.copytree(uno, dos)
        Caso(uno, date(2026, 12, 15)).correr("todo")
        correr(dos)
        leer = lambda c: json.loads((c / "salida/resultado.json").read_text(encoding="utf-8"))
        a, b = leer(uno), leer(dos)
        assert (a["t9"], a["t6"], a["t4"]["filas"]) == (b["t9"], b["t6"], b["t4"]["filas"])
        assert leer_libro(uno / "salida/copia.xlsx") == leer_libro(dos / "salida/copia.xlsx")
        assert (uno / "salida/INFORME.md").read_text(encoding="utf-8") == (dos / "salida/INFORME.md").read_text(encoding="utf-8")
    finally:
        shutil.rmtree(base)
