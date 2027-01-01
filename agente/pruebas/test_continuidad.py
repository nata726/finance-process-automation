"""Que el agente retome sin duplicar: se mata el proceso de verdad y se mira cómo queda. Drive y cuentas inventados."""

import os
import signal
import subprocess
import sys
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from starlette.testclient import TestClient
from test_entrega import Drive
from test_millas import LectorFalso

from integraciones.cuentas import correr
from integraciones.cuentas.registro import Registro
from servicio.app import crear_app
from servicio.facturas import Facturas

LAB = Path(__file__).resolve().parents[1]
CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}

# Una entrega de dos cuentas en un proceso aparte. `corte` dice dónde se mata a sí mismo, como si se fuera la luz.
ENTREGA = """
import os, signal, sys
from datetime import date
from decimal import Decimal
from pathlib import Path
from integraciones.cuentas import entrega
from integraciones.cuentas.registro import Registro

carpeta, url, corte = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
registro = Registro(carpeta / "facturas.sqlite")
morir = lambda: os.kill(os.getpid(), signal.SIGKILL)

def entrar(cuenta, bajar):
    with open(carpeta / "entradas.txt", "a") as f:
        f.write(cuenta.nombre + "\\n")
    if corte == "entre_cuentas" and cuenta.nombre == "Beto":
        morir()
    n = {"Ana": "1", "Beto": "2"}[cuenta.nombre]
    for tipo in ("factura", "recibo"):
        (carpeta / f"{tipo}-{n}.pdf").write_bytes(f"%PDF {tipo} {n}".encode())
    registro.registrar("adobe", cuenta.correo, f"c{n}", {"numero": n, "fecha": "2026-11-23", "moneda": "USD", "total": Decimal(1), "lineas": []},
                       f"factura-{n}.pdf", "texto", {"estado": "consistente", "motivos": []}, huella=f"h{n}")
    registro.anotar_recibo("adobe", f"c{n}", "descargado", f"recibo-{n}.pdf", f"r{n}")
    return {"estado": "completado"}

class Destino(entrega.Destino):
    def entregar(self, *a):
        enlace = super().entregar(*a)
        if corte == "subido_sin_anotar":
            morir()
        return enlace

cuentas = [entrega.Cuenta("adobe:ana", "Ana", "an…@x.test"), entrega.Cuenta("adobe:beto", "Beto", "be…@x.test")]
r = entrega.entregar(cuentas, ["2026-11"], registro, carpeta, entrar, Destino(url, "clave-inventada"), decir=lambda *_: None,
                     hoy=date(2026, 12, 10), antes_de_subir=morir if corte == "antes_de_subir" else lambda: None)
print(r["estado"])
"""


def en_otro_proceso(codigo, *partes, **mas):
    return subprocess.Popen([sys.executable, "-c", codigo, *map(str, partes)], cwd=LAB, stdout=subprocess.PIPE, text=True,
                            env={**os.environ, "PYTHONPATH": os.pathsep.join(p for p in sys.path if p), **mas})


@pytest.mark.parametrize("corte, entradas", [("antes_de_subir", ["Ana", "Beto"]), ("subido_sin_anotar", ["Ana", "Beto"]),
                                             ("entre_cuentas", ["Ana", "Beto", "Beto"])])
def test_si_se_corta_retoma_donde_quedo_y_no_repite_nada(tmp_path, corte, entradas):
    drive = Drive()
    try:
        cortada = en_otro_proceso(ENTREGA, tmp_path, drive.url, corte)
        cortada.communicate(timeout=30)
        assert cortada.returncode == -signal.SIGKILL
        despues = en_otro_proceso(ENTREGA, tmp_path, drive.url, "ninguno")
        assert despues.communicate(timeout=30)[0].strip() == "completado"
    finally:
        drive.apagar()
    assert sorted(r[2:] for r in drive.guardado) == [("Ana", "Factura-1.pdf"), ("Ana", "Recibo-1.pdf"), ("Beto", "Factura-2.pdf"), ("Beto", "Recibo-2.pdf")]
    assert (tmp_path / "entradas.txt").read_text().split() == entradas  # a la cuenta que ya había bajado no se vuelve a entrar
    assert [(f["factura"], f["recibo"]) for f in Registro(tmp_path / "facturas.sqlite").entregas()] == [("en Drive", "en Drive")] * 2


# --- Una a la vez ---------------------------------------------------------------------------------------------------

@pytest.fixture
def carpeta(tmp_path, monkeypatch):
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path / "facturas"))
    return tmp_path / "facturas"


def test_la_segunda_espera_y_si_la_primera_muere_queda_libre(carpeta, monkeypatch):
    monkeypatch.setattr(correr, "_entregar_suscripciones", lambda *_: {"estado": "completado", "entregas": []})
    monkeypatch.setattr(correr, "_una_cuenta", lambda *_: pytest.fail("no debía entrar"))
    otra = en_otro_proceso("import time\nfrom integraciones.cuentas.correr import turno\nwith turno() as mio:\n    print(mio, flush=True)\n    time.sleep(60)",
                           FACTURAS_BASE=str(carpeta))
    assert otra.stdout.readline().strip() == "True"
    assert correr.entregar_suscripciones(["2026-11"])["estado"] == "espera_turno"
    assert correr.correr("adobe:ana")["estado"] == "espera_turno"
    otra.kill()
    otra.wait()
    assert correr.entregar_suscripciones(["2026-11"])["estado"] == "completado"


def test_la_corrida_que_se_corto_queda_cerrada_y_en_la_bitacora(carpeta, monkeypatch):
    monkeypatch.setattr(correr, "_entregar_suscripciones", lambda *_: {"estado": "completado", "entregas": []})
    r = correr.registro()
    _, corrida = r.empezar_corrida("adobe:ana")
    correr.entregar_suscripciones(["2026-11"])
    assert r.corridas()[0]["estado"] == "interrumpida" and r.corridas()[0]["fin"]
    aviso, = [n for n in r.novedades() if n["corrida"] == corrida]
    assert aviso["tipo"] == "fallo" and "Se cortó" in aviso["mensaje"]


# --- El trabajo del servicio ----------------------------------------------------------------------------------------

BIEN = {"estado": "completado", "nuevas": 0, "ya_estaban": 1}


def cortar(base, estado="en_proceso", proveedor="adobe:entrega"):
    """Un trabajo que estaba en ese estado cuando se apagó el servicio."""
    f = Facturas(base, lambda *_: BIEN)
    f._sql("INSERT INTO trabajos (trabajo, proveedor, estado, mensaje, resumen, creado, actualizado) VALUES ('f-1', ?, ?, '', '{}', ?, ?)",
           proveedor, estado, *[datetime.now(UTC).isoformat()] * 2)


def esperar(facturas, trabajo="f-1"):
    fin = time.monotonic() + 5
    while facturas.ver(trabajo)["estado"] == "en_proceso" and time.monotonic() < fin:
        time.sleep(0.02)
    return facturas.ver(trabajo)["estado"]


def test_se_retoma_una_vez_con_el_mismo_numero_y_queda_anotado(tmp_path):
    cortar(tmp_path)
    corridas, avisos = [], []
    f = Facturas(tmp_path, lambda *a: corridas.append(a[0]) or BIEN, anotar=lambda *a: avisos.append(a))
    assert f.ver("f-1")["estado"] == "interrumpido" and corridas == []
    assert f.retomar("f-1")["trabajo"] == "f-1"
    assert esperar(f) == "completado" and corridas == ["adobe:entrega"] and len(f.listar()) == 1
    assert [a[0] for a in avisos] == ["fallo", "aviso"] and all("f-1" in a[1] for a in avisos)
    assert "error" in f.retomar("f-1")


def test_si_se_corta_otra_vez_ya_no_se_retoma(tmp_path):
    cortar(tmp_path)
    Facturas(tmp_path, lambda *_: BIEN)._sql("UPDATE trabajos SET estado = 'en_proceso', retomado = 1")
    f = Facturas(tmp_path, lambda *_: pytest.fail("no debía entrar"))
    assert f.ver("f-1")["estado"] == "detenido" and "otra vez" in f.ver("f-1")["mensaje"] and "error" in f.retomar("f-1")


@pytest.mark.parametrize("estado", ["esperando_codigo", "detenido", "bloqueado", "completado"])
def test_lo_que_espera_a_una_persona_o_ya_termino_no_se_retoma(tmp_path, estado):
    cortar(tmp_path, estado)
    f = Facturas(tmp_path, lambda *_: pytest.fail("no debía entrar"))
    assert f.ver("f-1")["estado"] != "interrumpido" and "error" in f.retomar("f-1")


def test_si_otra_corrida_tenia_el_turno_queda_para_retomar(tmp_path):
    f = Facturas(tmp_path, lambda *_: {"estado": "espera_turno", "entregas": []})
    trabajo = f.iniciar("adobe:entrega")["trabajo"]
    assert esperar(f, trabajo) == "interrumpido"


def app(tmp_path, **mas):
    return TestClient(crear_app(tmp_path / "base", CLAVE, lector_millas=LectorFalso(), correr_facturas=lambda *_: BIEN,
                                registro_facturas=Registro(tmp_path / "f.sqlite"), **mas), headers=CON_CLAVE)


def test_el_servicio_retoma_por_su_numero(tmp_path):
    cortar(tmp_path / "base/facturas")
    cliente = app(tmp_path)
    assert cliente.post("/trabajos", data={"ruta": "facturas", "retomar": "f-1"}).json()["trabajo"] == "f-1"
    assert cliente.post("/trabajos", data={"ruta": "facturas", "retomar": "f-no"}).status_code == 409
    assert any("f-1" in n["mensaje"] for n in cliente.get("/novedades").json()["novedades"])


def test_en_practica_no_retoma_una_cuenta_real(tmp_path):
    cortar(tmp_path / "base/facturas")
    cliente = TestClient(crear_app(tmp_path / "base", CLAVE, lector_millas=LectorFalso(), practica=True,
                                   registro_facturas=Registro(tmp_path / "f.sqlite")), headers=CON_CLAVE)
    assert cliente.post("/trabajos", data={"ruta": "facturas", "retomar": "f-1"}).status_code == 409
    assert cliente.get("/trabajos/f-1").json()["estado"] == "interrumpido"


# --- La señal de vida -----------------------------------------------------------------------------------------------

def test_la_salud_dice_hace_cuanto_reviso_el_supervisor(tmp_path):
    cliente = app(tmp_path)
    assert cliente.get("/salud").json() == {"ok": True, "supervisor_hace_min": None}
    assert cliente.post("/latido", headers={"Authorization": ""}).status_code == 401
    cliente.post("/latido")
    assert cliente.get("/salud").json()["supervisor_hace_min"] == 0
    (tmp_path / "base/latido").write_text((datetime.now(UTC) - timedelta(minutes=90)).isoformat())
    assert app(tmp_path).get("/salud").json()["supervisor_hace_min"] == 90  # sobrevive a un reinicio
    assert cliente.get("/novedades").json()["supervisor_hace_min"] == 90
