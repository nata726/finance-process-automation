"""Prueba de viabilidad: pausar un lote para aprobarlo y reanudarlo después.

Datos ficticios. No usa ningún modelo, ningún servicio externo ni datos reales.
El destino es una tabla SQLite que hace de libro ficticio; la escritura en un
libro de Excel es la otra prueba de esta carpeta.
"""

import json
import os
import signal
import sqlite3
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from langgraph.checkpoint.sqlite import SqliteSaver

from destino import Destino
from flujo import SinPausaPendiente, construir_flujo, huella_del_lote
from flujo import responder as responder_la_pausa

LOTE_ID = "LOTE-FICTICIO-001"
FILAS = [
    {"fila_id": "f-001", "fecha": "2031-01-05", "descripcion": "COMERCIO FICTICIO UNO",
     "importe": "-10.00", "categoria": "Categoría de prueba A"},
    {"fila_id": "f-002", "fecha": "2031-01-06", "descripcion": "COMERCIO FICTICIO DOS",
     "importe": "-20.00", "categoria": "Categoría de prueba B"},
    {"fila_id": "f-003", "fecha": "2031-01-07", "descripcion": "ABONO FICTICIO",
     "importe": "30.00", "categoria": "Categoría de prueba C"},
]


def guardar_lote(ruta, filas):
    ruta.write_text(json.dumps({"lote_id": LOTE_ID, "filas": filas}, ensure_ascii=False),
                    encoding="utf-8")


def filas_en_destino(filas):
    return [{"lote_id": LOTE_ID, **fila} for fila in filas]


@pytest.fixture
def entorno(tmp_path):
    ruta_lote = tmp_path / "lote.json"
    guardar_lote(ruta_lote, FILAS)
    destino = Destino(tmp_path / "libro-ficticio.sqlite")
    conexion = sqlite3.connect(tmp_path / "estado.sqlite", check_same_thread=False)
    flujo = construir_flujo(SqliteSaver(conexion), destino)
    yield SimpleNamespace(flujo=flujo, destino=destino, ruta_lote=ruta_lote)
    conexion.close()


def hilo(nombre="hilo-1"):
    return {"configurable": {"thread_id": nombre}}


def iniciar(entorno, config):
    return entorno.flujo.invoke({"ruta_lote": str(entorno.ruta_lote)}, config, durability="sync")


def pausa_pendiente(entorno, config):
    pausas = entorno.flujo.get_state(config).interrupts
    assert len(pausas) == 1, f"se esperaba una pausa pendiente y hay {len(pausas)}"
    return pausas[0].value


def responder(entorno, config, **respuesta):
    return responder_la_pausa(entorno.flujo, config, respuesta)


def test_al_pausar_no_se_escribe_nada(entorno):
    iniciar(entorno, hilo())

    assert entorno.destino.filas() == []


def test_la_pausa_muestra_el_lote_y_su_huella(entorno):
    iniciar(entorno, hilo())

    pausa = pausa_pendiente(entorno, hilo())

    assert pausa == {"lote_id": LOTE_ID, "huella": huella_del_lote(FILAS), "filas": len(FILAS)}


def test_rechazar_cierra_el_lote_sin_escribir(entorno):
    iniciar(entorno, hilo())

    final = responder(entorno, hilo(), accion="rechazar")

    assert final["resultado"] == "rechazado"
    assert entorno.destino.filas() == []
    assert entorno.flujo.get_state(hilo()).next == ()


def test_aprobar_escribe_las_filas_aprobadas(entorno):
    iniciar(entorno, hilo())
    pausa = pausa_pendiente(entorno, hilo())

    final = responder(entorno, hilo(), accion="aprobar", huella=pausa["huella"])

    assert final["resultado"] == "escrito"
    assert entorno.destino.filas() == filas_en_destino(FILAS)


def aprobar_el_lote(entorno, config):
    iniciar(entorno, config)
    pausa = pausa_pendiente(entorno, config)
    return responder(entorno, config, accion="aprobar", huella=pausa["huella"])


def test_repetir_la_aprobacion_no_duplica(entorno):
    iniciar(entorno, hilo())
    pausa = pausa_pendiente(entorno, hilo())
    responder(entorno, hilo(), accion="aprobar", huella=pausa["huella"])

    with pytest.raises(SinPausaPendiente):
        responder(entorno, hilo(), accion="aprobar", huella=pausa["huella"])

    assert entorno.destino.filas() == filas_en_destino(FILAS)


def test_aprobar_despues_de_rechazar_no_escribe(entorno):
    iniciar(entorno, hilo())
    pausa = pausa_pendiente(entorno, hilo())
    responder(entorno, hilo(), accion="rechazar")

    with pytest.raises(SinPausaPendiente):
        responder(entorno, hilo(), accion="aprobar", huella=pausa["huella"])

    assert entorno.destino.filas() == []


def test_relanzar_el_mismo_lote_en_otro_hilo_no_duplica(entorno):
    aprobar_el_lote(entorno, hilo("hilo-1"))

    final = aprobar_el_lote(entorno, hilo("hilo-2"))

    assert final["resultado"] == "ya_escrito"
    assert entorno.destino.filas() == filas_en_destino(FILAS)


FILAS_CAMBIADAS = [dict(FILAS[0], categoria="Categoría de prueba Z"), *FILAS[1:]]


def test_si_el_lote_cambia_durante_la_pausa_la_aprobacion_no_escribe(entorno):
    iniciar(entorno, hilo())
    pausa = pausa_pendiente(entorno, hilo())
    guardar_lote(entorno.ruta_lote, FILAS_CAMBIADAS)

    responder(entorno, hilo(), accion="aprobar", huella=pausa["huella"])

    assert entorno.destino.filas() == []


def test_si_el_lote_cambia_durante_la_pausa_se_pide_aprobar_la_version_nueva(entorno):
    iniciar(entorno, hilo())
    pausa = pausa_pendiente(entorno, hilo())
    guardar_lote(entorno.ruta_lote, FILAS_CAMBIADAS)

    responder(entorno, hilo(), accion="aprobar", huella=pausa["huella"])

    nueva = pausa_pendiente(entorno, hilo())
    assert nueva["huella"] == huella_del_lote(FILAS_CAMBIADAS)
    assert nueva["huella"] != pausa["huella"]


def test_aprobar_la_version_nueva_escribe_la_version_nueva(entorno):
    iniciar(entorno, hilo())
    pausa = pausa_pendiente(entorno, hilo())
    guardar_lote(entorno.ruta_lote, FILAS_CAMBIADAS)
    responder(entorno, hilo(), accion="aprobar", huella=pausa["huella"])
    nueva = pausa_pendiente(entorno, hilo())

    final = responder(entorno, hilo(), accion="aprobar", huella=nueva["huella"])

    assert final["resultado"] == "escrito"
    assert entorno.destino.filas() == filas_en_destino(FILAS_CAMBIADAS)


def test_una_aprobacion_con_otra_huella_no_escribe(entorno):
    iniciar(entorno, hilo())

    responder(entorno, hilo(), accion="aprobar", huella="0" * 64)

    assert entorno.destino.filas() == []


def test_una_aprobacion_sin_huella_no_escribe(entorno):
    iniciar(entorno, hilo())

    responder(entorno, hilo(), accion="aprobar")

    assert entorno.destino.filas() == []


def test_una_aprobacion_que_no_vale_vuelve_a_pedir_la_aprobacion(entorno):
    iniciar(entorno, hilo())
    pausa = pausa_pendiente(entorno, hilo())

    responder(entorno, hilo(), accion="aprobar", huella="0" * 64)

    assert pausa_pendiente(entorno, hilo()) == pausa


# --- Fallos entre la aprobación y la escritura -----------------------------------------

def test_un_rechazo_que_llega_sin_pausa_pendiente_no_escribe(entorno):
    """El lote no se puede leer al aprobar; cuando vuelve, llega un rechazo."""
    iniciar(entorno, hilo())
    pausa = pausa_pendiente(entorno, hilo())
    entorno.ruta_lote.unlink()
    with pytest.raises(FileNotFoundError):
        responder(entorno, hilo(), accion="aprobar", huella=pausa["huella"])
    guardar_lote(entorno.ruta_lote, FILAS)

    with pytest.raises(SinPausaPendiente):
        responder(entorno, hilo(), accion="rechazar")

    assert entorno.destino.filas() == []


class DestinoQueFallaUnaVez(Destino):
    """La primera escritura falla antes de tocar el destino; las siguientes funcionan."""

    fallos_pendientes = 1

    def escribir_lote(self, lote_id, huella, filas):
        if self.fallos_pendientes:
            self.fallos_pendientes -= 1
            raise OSError("fallo ficticio al escribir")
        return super().escribir_lote(lote_id, huella, filas)


@pytest.fixture
def fallo_al_escribir_y_lote_cambiado(tmp_path):
    """Se aprueba, la escritura falla y, antes del reintento, el lote cambia en su origen."""
    ruta_lote = tmp_path / "lote.json"
    guardar_lote(ruta_lote, FILAS)
    destino = DestinoQueFallaUnaVez(tmp_path / "libro-ficticio.sqlite")
    conexion = sqlite3.connect(tmp_path / "estado.sqlite", check_same_thread=False)
    entorno = SimpleNamespace(flujo=construir_flujo(SqliteSaver(conexion), destino),
                              destino=destino, ruta_lote=ruta_lote)
    iniciar(entorno, hilo())
    pausa = pausa_pendiente(entorno, hilo())
    with pytest.raises(OSError, match="fallo ficticio"):
        responder(entorno, hilo(), accion="aprobar", huella=pausa["huella"])
    guardar_lote(ruta_lote, FILAS_CAMBIADAS)
    yield entorno
    conexion.close()


def reintentar(entorno, config):
    return entorno.flujo.invoke(None, config, durability="sync")


def test_si_el_lote_cambia_tras_un_fallo_al_escribir_el_reintento_no_escribe(
        fallo_al_escribir_y_lote_cambiado):
    entorno = fallo_al_escribir_y_lote_cambiado

    reintentar(entorno, hilo())

    assert entorno.destino.filas() == []


def test_si_el_lote_cambia_tras_un_fallo_al_escribir_se_pide_aprobar_la_version_nueva(
        fallo_al_escribir_y_lote_cambiado):
    entorno = fallo_al_escribir_y_lote_cambiado

    reintentar(entorno, hilo())

    assert pausa_pendiente(entorno, hilo())["huella"] == huella_del_lote(FILAS_CAMBIADAS)


def test_un_lote_ya_escrito_que_llega_con_otro_contenido_no_se_escribe(entorno):
    aprobar_el_lote(entorno, hilo("hilo-1"))
    guardar_lote(entorno.ruta_lote, FILAS_CAMBIADAS)

    final = aprobar_el_lote(entorno, hilo("hilo-2"))

    assert final["resultado"] == "conflicto"
    assert entorno.destino.filas() == filas_en_destino(FILAS)


# --- Cortes del proceso: cada paso corre en un proceso propio --------------------------

PROCESO = Path(__file__).parent / "proceso.py"
PAUSA_ESPERADA = {"lote_id": LOTE_ID, "huella": huella_del_lote(FILAS), "filas": len(FILAS)}


def paso(carpeta, *argumentos, entorno_extra=None):
    """Corre un paso del flujo en otro proceso y devuelve el proceso ya terminado."""
    return subprocess.run(
        [sys.executable, str(PROCESO), "--carpeta", str(carpeta), *argumentos],
        capture_output=True, text=True, timeout=60,
        env={**os.environ, **(entorno_extra or {})},
    )


def salida(proceso):
    assert proceso.returncode == 0, proceso.stderr
    return json.loads(proceso.stdout)


def libro(carpeta):
    return Destino(carpeta / "libro-ficticio.sqlite").filas()


@pytest.fixture
def cortado_en_la_pausa(tmp_path):
    """Un proceso llega a la pausa, queda esperando y se corta con SIGKILL."""
    guardar_lote(tmp_path / "lote.json", FILAS)
    proceso = subprocess.Popen(
        [sys.executable, str(PROCESO), "--carpeta", str(tmp_path), "iniciar", "--esperar"],
        stdout=subprocess.PIPE, text=True,
    )
    try:
        pausa = json.loads(proceso.stdout.readline())
    finally:
        proceso.kill()
        proceso.wait(timeout=30)
        proceso.stdout.close()
    assert proceso.returncode == -signal.SIGKILL
    assert pausa == PAUSA_ESPERADA
    return tmp_path


def test_tras_cortar_el_proceso_en_la_pausa_otro_proceso_la_encuentra_pendiente(cortado_en_la_pausa):
    estado = salida(paso(cortado_en_la_pausa, "estado"))

    assert estado["pausa"] == PAUSA_ESPERADA
    assert libro(cortado_en_la_pausa) == []


def test_tras_cortar_el_proceso_en_la_pausa_otro_proceso_aprueba_y_escribe(cortado_en_la_pausa):
    final = salida(paso(cortado_en_la_pausa, "responder", "--accion", "aprobar",
                        "--huella", PAUSA_ESPERADA["huella"]))

    assert final["resultado"] == "escrito"
    assert libro(cortado_en_la_pausa) == filas_en_destino(FILAS)


def aprobar_y_cortar(carpeta, momento):
    guardar_lote(carpeta / "lote.json", FILAS)
    salida(paso(carpeta, "iniciar"))
    cortado = paso(carpeta, "responder", "--accion", "aprobar",
                   "--huella", PAUSA_ESPERADA["huella"], entorno_extra={"LAB_CORTAR": momento})
    assert cortado.returncode == -signal.SIGKILL
    return carpeta


@pytest.fixture
def cortado_despues_de_escribir(tmp_path):
    """El proceso se corta justo después de confirmar la escritura en el destino."""
    return aprobar_y_cortar(tmp_path, "despues_de_confirmar")


@pytest.fixture
def cortado_antes_de_confirmar(tmp_path):
    """El proceso se corta con las filas insertadas y la transacción sin confirmar."""
    return aprobar_y_cortar(tmp_path, "antes_de_confirmar")


def test_un_corte_antes_de_confirmar_no_deja_filas_a_medias(cortado_antes_de_confirmar):
    estado = salida(paso(cortado_antes_de_confirmar, "estado"))

    assert libro(cortado_antes_de_confirmar) == []
    assert estado["siguiente"] == ["escribir"]


def test_reintentar_tras_un_corte_antes_de_confirmar_escribe_una_sola_vez(cortado_antes_de_confirmar):
    final = salida(paso(cortado_antes_de_confirmar, "reintentar"))

    assert final["resultado"] == "escrito"
    assert libro(cortado_antes_de_confirmar) == filas_en_destino(FILAS)


def test_un_corte_despues_de_escribir_deja_el_paso_pendiente_en_el_estado(cortado_despues_de_escribir):
    estado = salida(paso(cortado_despues_de_escribir, "estado"))

    assert libro(cortado_despues_de_escribir) == filas_en_destino(FILAS)
    assert estado["siguiente"] == ["escribir"]


def test_reintentar_tras_un_corte_despues_de_escribir_no_duplica(cortado_despues_de_escribir):
    final = salida(paso(cortado_despues_de_escribir, "reintentar"))

    assert final["resultado"] == "ya_escrito"
    assert libro(cortado_despues_de_escribir) == filas_en_destino(FILAS)


def test_en_otro_proceso_un_rechazo_tras_un_fallo_no_se_convierte_en_escritura(tmp_path):
    """El mismo caso, con cada paso en su proceso: la respuesta se rechaza y no se escribe."""
    guardar_lote(tmp_path / "lote.json", FILAS)
    salida(paso(tmp_path, "iniciar"))
    (tmp_path / "lote.json").unlink()
    fallido = paso(tmp_path, "responder", "--accion", "aprobar", "--huella", PAUSA_ESPERADA["huella"])
    assert fallido.returncode != 0
    guardar_lote(tmp_path / "lote.json", FILAS)

    rechazo = paso(tmp_path, "responder", "--accion", "rechazar")

    assert rechazo.returncode == 2
    assert json.loads(rechazo.stderr.splitlines()[-1])["error"] == "no hay una pausa pendiente"
    assert libro(tmp_path) == []
