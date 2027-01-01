"""Los movimientos de LifeMiles en la carpeta compartida: LifeMiles / mes / persona. Datos y Drive inventados."""

import json
import shutil
import subprocess
from datetime import date
from pathlib import Path

import pytest
from starlette.testclient import TestClient
from test_entrega import Drive

from integraciones.cuentas import millas_drive
from integraciones.cuentas.drive import Destino
from integraciones.cuentas.registro import Registro
from servicio.app import crear_app

FLUJO = Path(__file__).resolve().parent.parent / "integraciones/n8n/agente-finanzas-lifemiles-drive.json"
NOMBRES = ["LifeMiles-2026-12-31-1430.csv", "LifeMiles-2026-12-31-1430.xlsx"]
CLAVE = "clave-inventada-de-prueba"
EXCEL = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"


@pytest.fixture
def listo(tmp_path):
    drive, carpeta, titular = Drive(), tmp_path / "Millas", tmp_path / "lifemiles.txt"
    carpeta.mkdir()
    for nombre in NOMBRES:
        (carpeta / nombre).write_bytes(nombre.encode())
    titular.write_text("# el nombre de la carpeta\nAna Prueba\n", encoding="utf-8")
    yield drive, carpeta, titular, Registro(tmp_path / "facturas.sqlite")
    drive.apagar()


def entregar(listo, nombres=NOMBRES):
    drive, carpeta, titular, registro = listo
    return millas_drive.entregar(nombres, registro, Destino(drive.url, "clave-inventada"), carpeta, titular)


def test_van_a_la_carpeta_de_lifemiles_del_mes_y_de_la_persona(listo):
    dice = entregar(listo)
    assert dice["estado"] == "completado" and dice["carpeta"] == "LifeMiles / 2026-12 / Ana Prueba"
    assert listo[0].orden == [("LifeMiles", "2026-12", "Ana Prueba", n) for n in NOMBRES]
    assert [a["archivo"] for a in dice["archivos"]] == NOMBRES and all(a["enlace"] for a in dice["archivos"])
    assert "LifeMiles / 2026-12 / Ana Prueba" in listo[3].novedades()[0]["mensaje"]


@pytest.mark.parametrize("nombres", [[], ["../clave.csv"], ["LifeMiles-2026-13-31-1430.csv"], ["LifeMiles-2026-12-31-1431.csv"], ["millas.csv"]])
def test_solo_salen_los_archivos_de_lifemiles_que_existen(listo, nombres):
    assert entregar(listo, nombres)["estado"] == "sin_archivos" and listo[0].orden == []


def test_sin_el_nombre_de_la_carpeta_no_sube_nada(listo):
    listo[2].unlink()
    assert entregar(listo)["estado"] == "sin_titular" and listo[0].orden == []
    listo[2].write_text("x' or name contains 'a", encoding="utf-8")
    assert entregar(listo)["estado"] == "sin_titular" and listo[0].orden == []


def test_si_n8n_falla_lo_dice_y_queda_anotado(listo):
    listo[0].falla = True
    dice = entregar(listo)
    assert dice["estado"] == "sin_drive" and dice["archivos"] == []
    assert listo[3].novedades()[0]["tipo"] in ("falta", "necesita_persona")


def test_los_mismos_movimientos_con_otro_nombre_no_salen_otra_vez(listo):
    entregar(listo)
    otra = "LifeMiles-2026-12-31-1800.csv"
    (listo[1] / otra).write_bytes((listo[1] / NOMBRES[0]).read_bytes())
    dice = entregar(listo, [otra])
    assert dice["archivos"] == [{"archivo": NOMBRES[0], "enlace": "https://drive.ejemplo/1", "ya_estaba": True}] and len(listo[0].orden) == 2
    assert [(s["destino"], s["proveedor"], s["tipo"], s["estado"]) for s in listo[3].salidas()] == [("fidelidad", "lifemiles", "movimientos", "confirmada")] * 2
    assert sum(1 for h in listo[3].hechos() if h["tipo"] == "entrega_confirmada") == 2


def test_en_practica_el_servicio_no_sube_nada(tmp_path, monkeypatch):
    monkeypatch.setattr(millas_drive, "entregar_guardados", lambda *_: pytest.fail("no debe subir"))
    cliente = TestClient(crear_app(tmp_path, CLAVE, hoy=lambda: date(2026, 12, 31), practica=True))
    r = cliente.post("/millas/drive", json={"archivos": NOMBRES}, headers={"Authorization": f"Bearer {CLAVE}"})
    assert r.status_code == 409


def test_el_servicio_pide_la_clave_y_entrega(tmp_path, monkeypatch):
    monkeypatch.setattr(millas_drive, "entregar_guardados", lambda nombres: {"estado": "completado", "vistos": nombres})
    cliente = TestClient(crear_app(tmp_path, CLAVE, hoy=lambda: date(2026, 12, 31), practica=False))
    assert cliente.post("/millas/drive", json={"archivos": NOMBRES}).status_code == 401
    con = {"Authorization": f"Bearer {CLAVE}"}
    assert cliente.post("/millas/drive", json={"archivos": NOMBRES}, headers=con).json()["vistos"] == NOMBRES
    assert cliente.post("/millas/drive", json={"archivos": "x"}, headers=con).status_code == 422


@pytest.mark.skipif(not shutil.which("node"), reason="hace falta node para correr el código del flujo")
@pytest.mark.parametrize("proveedor, nombre, tipo, ruta", [
    ("LifeMiles", NOMBRES[0], "text/csv", "guardar"), ("LifeMiles", NOMBRES[1], EXCEL, "guardar"),
    ("LifeMiles", NOMBRES[0], EXCEL, "rechazar"), ("LifeMiles", NOMBRES[0], "application/pdf", "rechazar"),
    ("LifeMiles", "otro.csv", "text/csv", "rechazar"), ("LifeMiles", "Factura-123.pdf", "application/pdf", "rechazar"),
    ("Adobe", NOMBRES[0], "text/csv", "rechazar"), ("Adobe", "Factura-123.pdf", "application/pdf", "rechazar")])
def test_el_flujo_solo_acepta_los_archivos_de_lifemiles(proveedor, nombre, tipo, ruta):
    codigo = next(n["parameters"]["jsCode"] for n in json.loads(FLUJO.read_text(encoding="utf-8"))["nodes"] if n["name"] == "Revisar lo que llegó")
    llega = {"json": {"body": {"accion": "guardar", "proveedor": proveedor, "mes": "2026-12", "cuenta": "Ana", "nombre": nombre, "huella": "a" * 64}},
             "binary": {"archivo": {"mimeType": tipo}}}
    guion = f"const $input = {{ first: () => ({json.dumps(llega)}) }};\nconsole.log(JSON.stringify((() => {{ {codigo}\n }})()))"
    sale = json.loads(subprocess.run(["node", "-e", guion], capture_output=True, text=True, check=True).stdout)
    assert sale[0]["json"]["ruta"] == ruta


def test_el_flujo_solo_agrega_en_drive():
    pasos = [n["parameters"] for n in json.loads(FLUJO.read_text(encoding="utf-8"))["nodes"] if n["type"].endswith("googleDrive")]
    assert {p["operation"] for p in pasos} == {"search", "create", "upload"}


def test_usa_la_direccion_de_su_propio_flujo(tmp_path, monkeypatch):
    from integraciones.cuentas import correr
    propia = tmp_path / "lifemiles-url.txt"
    monkeypatch.setenv("FACTURAS_ENTREGA_URL", "https://ejemplo.test/adobe")
    monkeypatch.setattr(correr, "acceso_guardado", lambda _: ("agente", "clave-inventada"))
    assert correr.destino_drive(propia)[0] is None  # sin la suya no usa la de Adobe
    propia.write_text("https://ejemplo.test/lifemiles\n", encoding="utf-8")
    assert correr.destino_drive(propia)[0]._url.endswith("/lifemiles") and correr.destino_drive()[0]._url.endswith("/adobe")
