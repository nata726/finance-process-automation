"""Las skills del agente: un archivo por proceso, que el agente abre solo cuando lo necesita.

Se versionan, así que no llevan cifras, correos de cuentas ni menciones a herramientas de IA. El agente las lee
pero no puede cambiarlas.
"""

import re

import agente
import pytest
from langchain_core.messages import AIMessage
from test_nucleo import correr, llamada

import herramientas

CARPETA = agente.TEXTOS / "skills"
ESPERADAS = {"recibos-de-proveedores", "recibos-y-po-contra-el-erp", "categorizacion-bancaria", "categorias-en-quickbooks",
            "quickbooks-sin-categorizar", "inventario", "puntos-de-fidelidad"}
EN_PAUSA = {"categorizacion-bancaria", "categorias-en-quickbooks"}
ESTADOS = {"completa", "parcial", "incompleta"}
# Los nombres de herramientas de IA van partidos para que este archivo no los contenga escritos.
_MARCAS = ("cl" + "aude", "anth" + "ropic", "co" + "work", "co" + "dex", "chat" + "gpt")
PROHIBIDO = re.compile("|".join((*_MARCAS, "@inflightllc", r"[$€] ?[0-9]", r"[0-9]+ ?(dólares|USD|COP|AED|EUR)")), re.I)
CONOCIDAS = {h.name for h in (*herramientas.GENERALES, *herramientas.DE_MILLAS)}


def _skill(nombre):
    texto = (CARPETA / nombre / "SKILL.md").read_text(encoding="utf-8")
    encabezado = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    campos = dict(linea.split(":", 1) for linea in encabezado.group(1).splitlines() if ":" in linea) if encabezado else {}
    return texto, {k.strip(): v.strip() for k, v in campos.items()}


def test_estan_las_skills_esperadas_y_ninguna_carpeta_vacia():
    carpetas = {c.name for c in CARPETA.iterdir() if c.is_dir()}
    assert carpetas == ESPERADAS
    assert all((CARPETA / c / "SKILL.md").is_file() for c in carpetas)


@pytest.mark.parametrize("nombre", sorted(ESPERADAS))
def test_cada_skill_tiene_encabezado_estado_y_secciones(nombre):
    texto, campos = _skill(nombre)
    assert campos.get("name") == nombre
    assert 40 <= len(campos.get("description", "")) <= 1024
    estado = re.search(r"^\*\*Estado:\*\* (\w+)", texto, re.M)
    assert estado and estado.group(1) in ESTADOS
    for seccion in ("## Cuándo usarla", "## Pasos", "## Reglas", "## Lo que nunca haces", "## Qué responder"):
        assert seccion in texto, seccion


@pytest.mark.parametrize("nombre", sorted(ESPERADAS))
def test_ninguna_skill_trae_cifras_correos_ni_menciones(nombre):
    texto, _ = _skill(nombre)
    assert not PROHIBIDO.search(texto), PROHIBIDO.search(texto).group(0)


@pytest.mark.parametrize("nombre", sorted(ESPERADAS))
def test_las_herramientas_que_nombra_existen_en_el_agente(nombre):
    texto, _ = _skill(nombre)
    linea = re.search(r"^\*\*Herramientas:\*\* (.+)$", texto, re.M)
    assert linea, "falta la línea de herramientas"
    nombradas = set(re.findall(r"`([a-z_]+)`", linea.group(1)))
    assert nombradas and nombradas <= CONOCIDAS, nombradas - CONOCIDAS


def test_lo_incompleto_lo_dice_y_no_inventa_reglas():
    texto, _ = _skill("categorizacion-bancaria")
    assert "**Estado:** incompleta" in texto and "P-34" in texto and "por confirmar" in texto.lower()


@pytest.mark.parametrize("nombre", sorted(EN_PAUSA))
def test_lo_que_esta_en_pausa_lo_dice_desde_la_descripcion(nombre):
    texto, campos = _skill(nombre)
    assert campos["description"].startswith("En pausa.") and "**Vigencia:** en pausa" in texto


@pytest.mark.parametrize("nombre", ["quickbooks-sin-categorizar", "inventario", "puntos-de-fidelidad"])
def test_las_guias_sin_validar_lo_dicen(nombre):
    texto, _ = _skill(nombre)
    assert "**Estado:** incompleta" in texto and "## Lo que falta para que esté completa" in texto and "Por confirmar" in texto


def test_el_modelo_recibe_el_nombre_y_la_descripcion_de_cada_skill():
    _, _, _, modelo = correr([AIMessage(content="ok")])
    visto = " ".join(str(m.content) for m in modelo.vistos[0])
    for nombre in ESPERADAS:
        assert nombre in visto and _skill(nombre)[1]["description"][:60] in visto


def test_el_agente_puede_leer_una_skill_y_no_puede_cambiarla():
    ruta = CARPETA / "recibos-de-proveedores" / "SKILL.md"
    antes = ruta.read_text(encoding="utf-8")
    _, salida, _, _ = correr([llamada("read_file", file_path="/skills/recibos-de-proveedores/SKILL.md"),
                              llamada("write_file", file_path="/skills/recibos-de-proveedores/SKILL.md", content="otra cosa"),
                              llamada("write_file", file_path="/skills/nueva/SKILL.md", content="inventada"),
                              AIMessage(content="No pude.")])
    respuestas = [m.content for m in salida["messages"] if m.type == "tool"]
    assert "## Pasos" in str(respuestas[0])
    assert ruta.read_text(encoding="utf-8") == antes and not (CARPETA / "nueva").exists()


def test_el_texto_fijo_apunta_a_las_skills_y_ya_no_repite_sus_reglas():
    for nombre in ESPERADAS:
        assert nombre in agente.INSTRUCCIONES
    assert "| `emparejado` |" not in agente.INSTRUCCIONES  # la tabla del cruce vive en su skill
