"""Extractos en PDF por el servicio: n8n manda el PDF por la ruta de movimientos y el servicio decide.

Banco conocido: reglas fijas, control de saldos y, si cuadra, la misma copia de Excel y aprobación que un CSV.
Banco desconocido: queda esperando que el núcleo lo transcriba con el modelo; lo transcrito pasa por el mismo
control. Lo que no cuadra no llega a la copia. Las respuestas no traen importes.
"""

import json
from datetime import date

import pytest
from datos_ficticios import DATOS, EXTRACTO_PDF, crear_extracto_pdf
from starlette.testclient import TestClient

from servicio.app import crear_app

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}
HOY = date(2026, 12, 15)


@pytest.fixture
def cliente(tmp_path):
    return TestClient(crear_app(tmp_path / "agente", CLAVE, hoy=lambda: HOY))


def subir(cliente, contenido, nombre="extracto-diciembre.pdf", **campos):
    return cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "movimientos", **campos},
                        files={"archivo": (nombre, contenido, "application/pdf")})


def test_un_pdf_de_banco_conocido_que_cuadra_sigue_a_la_copia_y_a_la_aprobacion(cliente):
    r = subir(cliente, crear_extracto_pdf())
    assert r.status_code == 200
    datos = r.json()
    assert datos["estado"] == "esperando_aprobacion"
    assert datos["cuenta"] == "corriente"
    assert datos["resumen"]["escritas"] == 3
    assert datos["extracto_pdf"]["control"] == "OK"
    assert datos["extracto_pdf"]["leido_por"] == "reglas"
    # n8n baja la copia con el trabajo de movimientos, como con un CSV.
    assert cliente.get(f"/trabajos/{datos['trabajo']}/copia", headers=CON_CLAVE).status_code == 200
    pdf = cliente.get(f"/trabajos/{datos['extracto_pdf']['trabajo']}", headers=CON_CLAVE).json()
    assert pdf["estado"] == "enviado"
    assert pdf["trabajo_movimientos"] == datos["trabajo"]


def test_un_pdf_con_un_saldo_que_no_cuadra_no_llega_a_la_copia(cliente):
    filas = [*EXTRACTO_PDF["filas"][:2], ("13/12/2026", "CAFE FARO FICTICIO", "-3,25", "1.080,00")]
    datos = subir(cliente, crear_extracto_pdf(filas=filas, final="1.080,00")).json()
    assert datos["estado"] == "control_diferencia"
    assert "fila 3" in datos["extracto_pdf"]["motivo"].lower()
    assert datos["extracto_pdf"]["filas"] == {"OK": 2, "DIFERENCIA": 1}
    assert cliente.get("/trabajos", headers=CON_CLAVE).json()["trabajos"] == []


def test_el_mismo_pdf_dos_veces_no_se_procesa_dos_veces(cliente):
    contenido = crear_extracto_pdf()
    primero = subir(cliente, contenido).json()
    segundo = subir(cliente, contenido).json()
    assert segundo["repetido"] is True
    # Como un CSV repetido: responde con el trabajo de movimientos, para que n8n pida la aprobación otra vez.
    assert segundo["trabajo"] == primero["trabajo"]
    assert segundo["estado"] == "esperando_aprobacion"
    assert segundo["extracto_pdf"]["trabajo"] == primero["extracto_pdf"]["trabajo"]


def test_un_pdf_pendiente_repetido_responde_con_su_trabajo_de_pdf(cliente):
    contenido = crear_extracto_pdf(banco="OTRO BANCO FICTICIO")
    primero = subir(cliente, contenido).json()
    segundo = subir(cliente, contenido).json()
    assert segundo["repetido"] is True
    assert segundo["trabajo"] == primero["trabajo"]
    assert segundo["estado"] == "formato_desconocido"


def test_un_archivo_que_dice_pdf_pero_no_lo_es(cliente):
    datos = subir(cliente, b"%PDF-1.7 roto").json()
    assert datos["estado"] == "pdf_ilegible"


def test_un_pdf_escaneado_sin_texto_lo_dice(cliente):
    datos = subir(cliente, crear_extracto_pdf(en_blanco=True)).json()
    assert datos["estado"] == "sin_texto"
    assert "OCR" in datos["mensaje"]


def test_un_banco_desconocido_espera_la_lectura_del_modelo(cliente):
    datos = subir(cliente, crear_extracto_pdf(banco="OTRO BANCO FICTICIO")).json()
    assert datos["estado"] == "formato_desconocido"
    assert datos["extracto_pdf"]["partes"] == 1
    texto = cliente.get(f"/trabajos/{datos['trabajo']}/texto", headers=CON_CLAVE).json()
    assert "OTRO BANCO FICTICIO" in texto["partes"][0]


def _transcrito(saldo_ultimo="1.081,75"):
    return {"cuenta": "corriente", "partes": [{
        "saldo_inicial": "100,00", "saldo_final": "1.081,75", "moneda": "USD",
        "movimientos": [
            {"fecha": "2026-12-11", "descripcion": "PAPEL LUNA FICTICIO", "cargo": "25,00", "saldo": "75,00"},
            {"fecha": "2026-12-12", "descripcion": "ABONO CLIENTE FICTICIO", "abono": "1.010,00", "saldo": "1.085,00"},
            {"fecha": "2026-12-13", "descripcion": "CAFE FARO FICTICIO", "cargo": "3,25", "saldo": saldo_ultimo},
        ]}]}


def test_lo_que_transcribe_el_modelo_y_cuadra_sigue_a_la_aprobacion(cliente):
    pdf = subir(cliente, crear_extracto_pdf(banco="OTRO BANCO FICTICIO")).json()["trabajo"]
    r = cliente.post(f"/trabajos/{pdf}/movimientos", headers=CON_CLAVE, json=_transcrito())
    datos = r.json()
    assert r.status_code == 200
    assert datos["estado"] == "esperando_aprobacion"
    assert datos["extracto_pdf"]["leido_por"] == "modelo"
    assert datos["extracto_pdf"]["control"] == "OK"


def test_lo_que_transcribe_el_modelo_con_un_error_de_saldo_no_pide_aprobacion(cliente):
    pdf = subir(cliente, crear_extracto_pdf(banco="OTRO BANCO FICTICIO")).json()["trabajo"]
    datos = cliente.post(f"/trabajos/{pdf}/movimientos", headers=CON_CLAVE, json=_transcrito("1.090,00")).json()
    assert datos["estado"] == "control_diferencia"
    assert cliente.get("/trabajos", headers=CON_CLAVE).json()["trabajos"] == []


def test_no_se_acepta_una_transcripcion_para_un_pdf_que_ya_se_leyo(cliente):
    pdf = subir(cliente, crear_extracto_pdf()).json()["extracto_pdf"]["trabajo"]
    r = cliente.post(f"/trabajos/{pdf}/movimientos", headers=CON_CLAVE, json=_transcrito())
    assert r.status_code == 409
    assert cliente.get(f"/trabajos/{pdf}/texto", headers=CON_CLAVE).status_code == 409


def test_lo_que_ve_el_agente_del_pdf_no_trae_importes(cliente):
    pdf = subir(cliente, crear_extracto_pdf()).json()["extracto_pdf"]["trabajo"]
    visto = json.dumps(cliente.get(f"/trabajos/{pdf}", headers=CON_CLAVE).json())
    listado = json.dumps(cliente.get("/trabajos", headers=CON_CLAVE).json()["extractos_pdf"])
    for cifra in ("1.081", "1081", "1.010", "1010", "25,00", "25.00", "3,25", "3.25"):
        assert cifra not in visto and cifra not in listado


def test_el_listado_muestra_los_pdf_y_se_filtran_por_estado(cliente):
    subir(cliente, crear_extracto_pdf(banco="OTRO BANCO FICTICIO"))
    datos = cliente.get("/trabajos", headers=CON_CLAVE, params={"estado": "formato_desconocido"}).json()
    assert [p["estado"] for p in datos["extractos_pdf"]] == ["formato_desconocido"]


def test_sin_clave_no_se_ve_el_texto(cliente):
    pdf = subir(cliente, crear_extracto_pdf(banco="OTRO BANCO FICTICIO")).json()["trabajo"]
    assert cliente.get(f"/trabajos/{pdf}/texto").status_code == 401


def test_si_otra_copia_espera_aprobacion_lo_transcrito_se_reenvia_despues(cliente):
    csv = (DATOS / "evaluacion" / "tarjeta.csv").read_bytes()
    abierto = cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "movimientos"},
                           files={"archivo": ("tarjeta-diciembre.csv", csv, "text/csv")}).json()
    pdf = subir(cliente, crear_extracto_pdf(banco="OTRO BANCO FICTICIO")).json()["trabajo"]
    primero = cliente.post(f"/trabajos/{pdf}/movimientos", headers=CON_CLAVE, json=_transcrito()).json()
    assert primero["estado"] == "espera_turno"
    cliente.post(f"/trabajos/{abierto['trabajo']}/decision", headers=CON_CLAVE,
                 json={"accion": "aprobar", "huella": abierto["huella"]})
    assert cliente.get(f"/trabajos/{pdf}/texto", headers=CON_CLAVE).status_code == 200
    segundo = cliente.post(f"/trabajos/{pdf}/movimientos", headers=CON_CLAVE, json=_transcrito()).json()
    assert segundo["estado"] == "esperando_aprobacion"
