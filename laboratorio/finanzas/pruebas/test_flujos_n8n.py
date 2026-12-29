"""Los flujos de n8n que se versionan: registrados en el índice y sin datos que delaten cuentas o direcciones."""

import json
import re
from pathlib import Path

import pytest

CARPETA = Path(__file__).resolve().parent.parent / "servicio" / "n8n"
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
