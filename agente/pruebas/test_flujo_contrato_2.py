"""El flujo propuesto de entrega y el de la hoja, corridos en node con un Drive y una hoja inventados. No hablan con n8n."""

import hashlib
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from integraciones.cuentas.drive import Destino

AQUI = Path(__file__).resolve().parent
N8N = AQUI.parent / "integraciones" / "n8n"
FLUJO = json.loads((N8N / "agente-finanzas-suscripciones-drive-contrato-2.json").read_text(encoding="utf-8"))
HOJA = json.loads((N8N / "agente-finanzas-seguimiento.json").read_text(encoding="utf-8"))
RAIZ, CARPETA, PDF = "ID-DE-LA-CARPETA", "application/vnd.google-apps.folder", "%PDF de prueba"
FILA = {"entrega": "e-0123456789abcdef", "destino": "suscripciones", "trabajo": "t-1", "corrida": "c-1", "empresa": None, "proveedor": "adobe", "cuenta": "adobe:ana",
        "carpeta": "Ana", "periodo": "2026-11", "tipo": "factura", "referencia": "1", "version": 1, "nombre": "Factura-1.pdf",
        "huella": hashlib.sha256(PDF.encode()).hexdigest()}
pytestmark = pytest.mark.skipif(not shutil.which("node"), reason="hace falta node para correr el flujo")


def correr(accion="guardar", drive=(), contenido=PDF, flujo=FLUJO, sin_huella=False, **otra):
    cuerpo = {k: str(v) for k, v in Destino._campos({**FILA, **otra}, accion).items()}  # lo mismo que manda el agente
    llega = {"body": cuerpo, **({"archivo": {"mimeType": "application/pdf", "contenido": contenido}} if accion == "guardar" else {})}
    return _node({"flujo": flujo, "llega": llega, "drive": list(drive), "sin_huella": sin_huella})


def _node(entrada):
    r = subprocess.run(["node", str(AQUI / "ensayo_n8n.js")], input=json.dumps(entrada), capture_output=True, text=True, check=False)
    assert r.returncode == 0, r.stderr[-800:]
    return json.loads(r.stdout)


def carpeta(quien, nombre, padre):
    return {"id": quien, "name": nombre, "mimeType": CARPETA, "parents": [padre]}


ARBOL = [carpeta("p", "Adobe", RAIZ), carpeta("m", "2026-11", "p"), carpeta("c", "Ana", "m")]


def pdf(nombre="Factura-1.pdf", contenido=PDF, padre="c"):
    return {"id": "viejo", "name": nombre, "mimeType": "application/pdf", "parents": [padre], "sha256Checksum": hashlib.sha256(contenido.encode()).hexdigest()}


def test_crea_las_carpetas_que_faltan_guarda_y_lo_comprueba_leyendo_de_drive():
    r = correr()
    assert [a["name"] for a in r["drive"]] == ["Adobe", "2026-11", "Ana", "Factura-1.pdf"]
    assert (r["respuesta"]["resultado"], r["respuesta"]["entrega"], r["respuesta"]["huella_remota"]) == ("creado", FILA["entrega"], FILA["huella"])
    assert r["pasos"].index("Volver a mirar la carpeta") > r["pasos"].index("Guardar el documento")


def test_usa_las_carpetas_que_hay_y_no_repite_el_documento():
    r = correr(drive=[*ARBOL, pdf()])
    assert r["respuesta"]["resultado"] == "ya_estaba" and r["respuesta"]["id"] == "viejo" and len(r["drive"]) == 4
    assert len(correr(drive=ARBOL)["drive"]) == 4


@pytest.mark.parametrize("sobra", [carpeta("p2", "Adobe", RAIZ), carpeta("m2", "2026-11", "p"), carpeta("c2", "ana", "m")])
def test_con_dos_carpetas_iguales_se_detiene_sin_guardar(sobra):
    r = correr(drive=[*ARBOL, sobra])
    assert r["respuesta"]["resultado"] == "destino_ambiguo" and len(r["drive"]) == 4


def test_el_mismo_nombre_con_otro_contenido_es_un_conflicto_y_no_se_toca():
    antes = [*ARBOL, pdf(contenido="otra cosa")]
    r = correr(drive=antes)
    assert r["respuesta"]["resultado"] == "conflicto" and r["drive"] == antes


def test_consultar_no_crea_ni_sube_nada():
    vacio = correr("consultar")
    assert vacio["respuesta"]["resultado"] == "no_esta" and vacio["drive"] == []
    assert correr("consultar", ARBOL)["respuesta"]["resultado"] == "no_esta"
    assert correr("consultar", [*ARBOL, pdf()])["respuesta"]["resultado"] == "ya_estaba"


def test_si_drive_no_da_la_huella_queda_por_verificar():
    r = correr(sin_huella=True)["respuesta"]
    assert r["resultado"] == "por_verificar" and r["huella_remota"] == ""


def test_si_llego_un_archivo_distinto_del_anunciado_no_se_confirma():
    assert correr(contenido="cortado")["respuesta"]["resultado"] == "por_verificar"


@pytest.mark.parametrize("mal", [
    {"destino": "nomina"}, {"destino": "constructor"}, {"destino": "fidelidad"}, {"proveedor": "uber"}, {"tipo": "recibo"}, {"entrega": "e-1"},
    {"carpeta": "x' or name contains 'a"}, {"periodo": "2026-13"}, {"huella": "abc"}, {"nombre": "../Factura-1.pdf"}, {"nombre": "Factura-1.csv"}])
def test_lo_que_no_esta_autorizado_no_llega_a_drive(mal):
    r = correr(**mal)
    assert r["codigo"] == 400 and r["drive"] == [] and "Buscar la del proveedor" not in r["pasos"]


def test_lifemiles_tiene_su_propio_destino():
    otra = {"destino": "fidelidad", "proveedor": "lifemiles", "tipo": "movimientos", "nombre": "LifeMiles-2026-12-31-1430.csv", "periodo": "2026-12"}
    assert correr("consultar", **otra)["respuesta"]["resultado"] == "no_esta"


def test_dice_que_habla_el_contrato_2():
    r = _node({"flujo": FLUJO, "llega": {"body": {"accion": "comprobar"}}, "drive": [
        {"id": RAIZ, "name": "Subscription Receipts", "mimeType": CARPETA, "parents": ["x"], "capabilities": {"canAddChildren": True}}]})
    assert r["respuesta"] == {"contrato": 2, "puede_guardar": True}


# --- La hoja de seguimiento --------------------------------------------------------------------------------------

def test_la_hoja_actualiza_la_fila_en_vez_de_repetirla():
    una = {"Identificador de corrida": "c-0123456789ab", "Cuenta": "adobe:ana", "Resultado de entrega": "pendiente", "Algo más": "no va"}
    r = _node({"flujo": HOJA, "llega": {"body": {"contrato": 1, "hoja": "Ingresos", "filas": [una]}}})
    assert r["respuesta"] == {"contrato": 1, "hoja": "Ingresos", "escritas": ["c-0123456789ab"]} and "Algo más" not in r["hojas"]["Ingresos"][0]
    otra = _node({"flujo": HOJA, "hojas": r["hojas"], "llega": {"body": {"contrato": 1, "hoja": "Ingresos", "filas": [{**una, "Resultado de entrega": "2 confirmada"}]}}})
    assert [f["Resultado de entrega"] for f in otra["hojas"]["Ingresos"]] == ["2 confirmada"]


@pytest.mark.parametrize("cuerpo", [{}, {"contrato": 1, "hoja": "Otra", "filas": [{}]}, {"contrato": 1, "hoja": "Ingresos", "filas": [{"Cuenta": "x"}]}])
def test_la_hoja_rechaza_lo_que_no_conoce(cuerpo):
    r = _node({"flujo": HOJA, "llega": {"body": cuerpo}})
    assert r["codigo"] == 400 and r["hojas"] == {}
