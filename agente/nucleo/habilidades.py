"""Los borradores de habilidades que propone el agente: los muestra, dice qué les falta y los copia para revisarlos.

El agente los deja en `/memories/habilidades/<nombre>.md`. Aquí no se activa ninguno: lo que una persona aprueba se pasa
a `instrucciones/skills/` por git, como cualquier cambio. Se usa con `make habilidades`.
"""

import asyncio
import os
import re
import sys

import httpx
import yaml
from langgraph_sdk import get_client

from raiz import AGENTE, INSTRUCCIONES

# isort: split
from herramientas import DE_MILLAS, GENERALES

NAMESPACE = ["finanzas"]
PREFIJO = "/habilidades/"
DESTINO = AGENTE / "salidas" / "habilidades"  # no se sube a git

# La forma: la especificación abierta de Agent Skills y, encima, lo que pide `instrucciones/skills/README.md`.
CAMPOS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NOMBRE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SECCIONES = ("## Cuándo usarla", "## Pasos", "## Reglas", "## Lo que nunca haces", "## Qué responder")
LINEAS = 500
DELICADO = ((r"[$€] ?\d|\d ?(?:dólares|USD|COP|AED|EUR)", "trae un importe"), (r"[^\s@]+@[^\s@]+\.\w", "trae un correo"))


def nombre_valido(nombre):
    return len(nombre) <= 64 and bool(NOMBRE.fullmatch(nombre))


def revisar(nombre, texto):
    """Lo que le falta para tener la forma de una habilidad. Vacío si está bien. No dice si el contenido es cierto."""
    problemas = [] if nombre_valido(nombre) else ["El nombre solo lleva minúsculas, números y guiones."]
    encabezado = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    try:
        campos = yaml.safe_load(encabezado.group(1)) if encabezado else None
    except yaml.YAMLError:
        campos = None
    if not isinstance(campos, dict):
        return [*problemas, "Falta el encabezado con `name` y `description`, o no se puede leer."]
    if campos.get("name") != nombre:
        problemas.append("El nombre del encabezado no es el mismo del archivo.")
    if not 40 <= len(str(campos.get("description") or "")) <= 1024:
        problemas.append("La descripción debe decir qué hace y cuándo usarla, entre 40 y 1024 caracteres.")
    if sobran := sorted(str(c) for c in set(campos) - CAMPOS):
        problemas.append(f"El encabezado trae campos que no van: {', '.join(sobran)}.")
    if not re.search(r"^\*\*Estado:\*\* (?:completa|parcial|incompleta)\b", texto, re.M):
        problemas.append("Falta la línea «Estado» con completa, parcial o incompleta.")
    linea = re.search(r"^\*\*Herramientas:\*\* (.+)$", texto, re.M)
    nombradas = set(re.findall(r"`([a-z_]+)`", linea.group(1))) if linea else set()
    if not nombradas:
        problemas.append("Falta la línea «Herramientas».")
    if inventadas := sorted(nombradas - {h.name for h in (*GENERALES, *DE_MILLAS)}):
        problemas.append(f"Nombra herramientas que el agente no tiene: {', '.join(inventadas)}.")
    problemas += [f"Falta la sección «{s[3:]}»." for s in SECCIONES if s not in texto]
    if len(texto.splitlines()) > LINEAS:
        problemas.append(f"Pasa de {LINEAS} líneas.")
    return problemas + [f"El texto {que}." for patron, que in DELICADO if re.search(patron, texto, re.I)]


def guardar(borradores, carpeta=DESTINO):
    """Copia cada borrador con nombre válido. Si la copia anterior era distinta, la conserva al lado."""
    vistas = []
    for nombre, texto in sorted(borradores.items()):
        archivo = None
        if nombre_valido(nombre):  # el nombre lo escribió el modelo: sin esto podría salirse de la carpeta
            archivo = carpeta / nombre / "SKILL.md"
            archivo.parent.mkdir(parents=True, exist_ok=True)
            if archivo.exists() and archivo.read_text(encoding="utf-8") != texto:
                archivo.replace(archivo.with_name("SKILL.anterior.md"))
            archivo.write_text(texto, encoding="utf-8")
        vistas.append({"nombre": nombre, "archivo": archivo, "problemas": revisar(nombre, texto),
                       "en_uso": nombre_valido(nombre) and (INSTRUCCIONES / "skills" / nombre).is_dir()})
    return vistas


async def borradores(cliente):
    items = (await cliente.store.search_items(NAMESPACE, limit=200))["items"]
    textos = {i["key"]: i["value"].get("content", "") for i in items if i["key"].startswith(PREFIJO)}
    return {clave.removeprefix(PREFIJO).removesuffix(".md"): "\n".join(t) if isinstance(t, list) else t for clave, t in textos.items()}


def main():
    try:
        vistas = guardar(asyncio.run(borradores(get_client(url=os.environ.get("AGENTE_SERVIDOR", "http://127.0.0.1:2024")))))
    except httpx.HTTPError:
        sys.exit("El agente no responde. Enciéndelo con: make real")
    if not vistas:
        print("El agente no ha propuesto habilidades nuevas.")
    for v in vistas:
        print(f"\n{v['nombre']!r}: {'tiene la forma correcta' if not v['problemas'] else 'le falta'}")
        for p in v["problemas"]:
            print(f"  - {p}")
        if v["en_uso"]:
            print("  Ya hay una en uso con ese nombre: compara antes de cambiarla.")
        if v["archivo"]:
            print(f"  Para leerla: {v['archivo']}")
    if vistas:
        print("\nSon borradores: no se usan. El que apruebes se pasa a instrucciones/skills/ con sus pruebas.")


if __name__ == "__main__":
    main()
