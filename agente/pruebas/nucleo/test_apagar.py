"""«make apagar» cierra los servidores del agente y nada más: ni la terminal de la conversación ni el navegador del chat."""

import shutil
import socket
import subprocess
import sys
from pathlib import Path

import pytest

AGENTE = Path(__file__).resolve().parents[2]
ATIENDE = "import socket,time; s=socket.create_server(('127.0.0.1',0)); print(s.getsockname()[1],flush=True); c=s.accept(); time.sleep(60)"
SE_CONECTA = "import socket,sys,time; c=socket.create_connection(('127.0.0.1',int(sys.argv[1]))); print('ya',flush=True); time.sleep(60)"


def _libre():
    with socket.create_server(("127.0.0.1", 0)) as s:
        return s.getsockname()[1]


def _correr(codigo, *args):
    return subprocess.Popen([sys.executable, "-c", codigo, *args], stdout=subprocess.PIPE, text=True)


@pytest.mark.skipif(not (shutil.which("lsof") and shutil.which("make")), reason="hacen falta lsof y make")
def test_apagar_cierra_a_quien_atiende_el_puerto_y_no_a_quien_esta_conectado(tmp_path):
    servidor = _correr(ATIENDE)
    puerto = servidor.stdout.readline().strip()
    conversacion = _correr(SE_CONECTA, puerto)
    try:
        assert conversacion.stdout.readline().strip() == "ya"
        # Puertos y carpeta propios: nunca los del agente. CURDIR también, para no cerrar la ventana de la práctica.
        salida = subprocess.run(["make", "--no-print-directory", "apagar", f"PUERTO_AGENTE={puerto}", f"PUERTO_SERVICIO={_libre()}",
                                 f"PUERTO_CHAT={_libre()}", f"CORRIDA={tmp_path}", f"CURDIR={tmp_path}"],
                                cwd=AGENTE, capture_output=True, text=True, timeout=30)
        servidor.wait(timeout=5)
        assert conversacion.poll() is None, "cerró la conversación"
        assert salida.returncode == 0 and "quedaron libres" in salida.stdout, salida.stdout + salida.stderr
    finally:
        for p in (servidor, conversacion):
            p.kill()
            p.wait()
            p.stdout.close()


def test_encender_y_apagar_miran_solo_a_quien_atiende_el_puerto():
    """Un navegador o una terminal que quedó conectada no cuenta como «ya está encendido»."""
    busquedas = [linea for linea in (AGENTE / "Makefile").read_text(encoding="utf-8").splitlines() if "lsof -ti" in linea]
    assert busquedas and all(linea.count("lsof -ti") == linea.count("-sTCP:LISTEN") for linea in busquedas)
