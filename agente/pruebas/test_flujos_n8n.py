"""Los flujos de n8n que se versionan: registrados en el índice y sin datos que delaten cuentas o direcciones."""

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

CARPETA = Path(__file__).resolve().parent.parent / "integraciones" / "n8n"
FLUJOS = sorted(CARPETA.rglob("*.json"))
NOMBRES = [str(f.relative_to(CARPETA)) for f in FLUJOS]

CORREO = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}", re.I)
PROHIBIDO = {
    "un túnel": re.compile(r"trycloudflare\.com|ngrok", re.I),
    "la dirección de una instancia de n8n": re.compile(r"[\w-]+\.app\.n8n\.cloud", re.I),
    "una carpeta de Drive": re.compile(r"drive\.google\.com/drive/folders/"),
    "una clave": re.compile(r"Bearer [A-Za-z0-9._-]{12,}|sk-[A-Za-z0-9_-]{16,}"),
}
# Los flujos que hay en n8n. Si se crea uno allá, se añade aquí y en el índice.
EN_N8N = {
    "Finanzas · Códigos de verificación", "Finanzas · Flujo principal", "Finanzas · Extractos PDF",
    "Finanzas · Consultar al agente", "Finanzas · Órdenes del agente", "Finanzas · Errores del agente",
    "Finanzas · Facturas de proveedores", "Finanzas · Facturas a Drive",
    "Finanzas · Códigos de Amazon", "Finanzas · Suscripciones a Drive",
    "Finanzas · LifeMiles a Drive",
}


def _nodos(flujo):
    return json.loads(flujo.read_text(encoding="utf-8"))["nodes"]


@pytest.mark.parametrize("flujo", FLUJOS, ids=NOMBRES)
def test_cada_flujo_es_valido_y_esta_en_el_indice(flujo):
    contenido = json.loads(flujo.read_text(encoding="utf-8"))
    nombres = {n["name"] for n in contenido["nodes"]}
    destinos = {c["node"] for salidas in contenido["connections"].values() for rama in salidas.values()
                for lista in rama for c in lista or []}
    assert contenido["name"] and nombres and set(contenido["connections"]) | destinos <= nombres
    indice = (CARPETA / "README.md").read_text(encoding="utf-8")
    assert f"]({flujo.relative_to(CARPETA)})" in indice


@pytest.mark.parametrize("flujo", FLUJOS, ids=NOMBRES)
def test_ningun_flujo_trae_cuentas_direcciones_ni_claves(flujo):
    texto = flujo.read_text(encoding="utf-8")
    reales = [c for c in CORREO.findall(texto) if not c.endswith("@ejemplo.test")]
    assert not reales, f"trae {len(reales)} correo(s)"  # sin mostrarlos
    assert [que for que, patron in PROHIBIDO.items() if patron.search(texto)] == []
    assert not [n["name"] for n in _nodos(flujo) if n.get("credentials")]
    assert "pinData" not in json.loads(texto)


def test_todo_lo_que_hay_en_n8n_tiene_copia():
    copias = {json.loads(f.read_text(encoding="utf-8"))["name"] for f in FLUJOS}
    assert EN_N8N <= copias


DE_AMAZON, CUERPO = "remitente-de-amazon@ejemplo.test", "Please use the following code:\n\n222222\n\nDo not share it."


def _correo(texto=CUERPO, de=DE_AMAZON, hora="15:00:30"):
    return {"id": "1", "date": f"2026-12-30T{hora}Z", "from": {"value": [{"address": de}]}, "text": texto}


@pytest.mark.skipif(not shutil.which("node"), reason="hace falta node para correr el código del flujo")
@pytest.mark.parametrize("correos, desde, esperado", [
    ([_correo("Your code is 111111", de="otro@ejemplo.test", hora="15:00:40"), _correo()], "2026-12-30T15:00:00Z", "222222"),
    ([_correo(hora="12:00:00")], "2026-12-30T15:00:00Z", ""),  # un código viejo no sirve
    ([_correo("Order 1234567 shipped")], "2026-12-30T15:00:00Z", ""),
    ([_correo()], "", ""), ([{}], "2026-12-30T15:00:00Z", "")])
def test_el_flujo_de_amazon_solo_toma_codigos_recientes_de_su_remitente(correos, desde, esperado):
    flujo = CARPETA / "agente-finanzas-codigos-amazon.json"
    codigo = next(n["parameters"]["jsCode"] for n in _nodos(flujo) if n["name"] == "Sacar el código")
    datos = {"c": {"desde": desde, "simulacion": False, "remitente_real": DE_AMAZON}, "correos": [{"json": c} for c in correos]}
    guion = ("const d = JSON.parse(process.argv[1]);"
             "const f = new Function('$', '$input', '$execution', process.argv[2]);"
             "console.log(JSON.stringify(f(() => ({first: () => ({json: d.c})}), {all: () => d.correos}, {id: 7})))")
    salida = subprocess.run(["node", "-e", guion, json.dumps(datos), codigo], capture_output=True, text=True, check=True).stdout
    assert json.loads(salida)[0]["json"] == {"estado": "listo" if esperado else "sin_codigo", "codigo": esperado, "ejecucion": "7"}


def test_el_flujo_de_amazon_no_guarda_sus_ejecuciones():
    ajustes = json.loads((CARPETA / "agente-finanzas-codigos-amazon.json").read_text(encoding="utf-8"))["settings"]
    assert (ajustes["saveDataSuccessExecution"], ajustes["saveDataErrorExecution"], ajustes["saveManualExecutions"]) == ("none", "none", False)
