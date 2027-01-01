"""Los borradores de habilidades que deja el agente: se listan, se revisan y se copian. Ninguno se activa solo."""

import asyncio
from types import SimpleNamespace

import agente
import habilidades
import pytest

BUENA = (agente.TEXTOS / "skills/cuentas-y-entrega/SKILL.md").read_text(encoding="utf-8").replace("name: cuentas-y-entrega", "name: revision-diaria")


@pytest.mark.parametrize("nombre", ["../fuera", "a/b", "/raiz", "..", "", "Con-Mayuscula", "con espacio", "-empieza", "doble--guion", "x" * 65])
def test_un_nombre_que_no_vale_no_se_guarda(nombre, tmp_path):
    carpeta = tmp_path / "habilidades"
    (vista,) = habilidades.guardar({nombre: BUENA}, carpeta)
    assert vista["archivo"] is None and vista["problemas"]
    assert not [f for f in tmp_path.rglob("*") if f.is_file()]


def test_un_borrador_bueno_se_copia_y_no_toca_las_que_estan_en_uso(tmp_path):
    antes = {f: f.read_bytes() for f in (agente.TEXTOS / "skills").rglob("SKILL.md")}
    (vista,) = habilidades.guardar({"revision-diaria": BUENA}, tmp_path)
    assert vista["problemas"] == [] and vista["archivo"] == tmp_path / "revision-diaria" / "SKILL.md"
    assert vista["archivo"].read_text(encoding="utf-8") == BUENA
    assert {f: f.read_bytes() for f in (agente.TEXTOS / "skills").rglob("SKILL.md")} == antes


def test_si_la_copia_habia_cambiado_se_conserva(tmp_path):
    habilidades.guardar({"revision-diaria": BUENA}, tmp_path)
    (tmp_path / "revision-diaria/SKILL.md").write_text("lo que corrigió la persona", encoding="utf-8")
    habilidades.guardar({"revision-diaria": BUENA}, tmp_path)
    assert (tmp_path / "revision-diaria/SKILL.anterior.md").read_text(encoding="utf-8") == "lo que corrigió la persona"


@pytest.mark.parametrize("cambio, problema", [
    (("name: revision-diaria", "name: otra"), "nombre"), (("---\n", ""), "encabezado"), (("## Pasos", "## Otra cosa"), "Pasos"),
    (("**Estado:**", "**Otro:**"), "Estado"), (("`ver_cuentas`", "`borrar_todo`"), "borrar_todo"),
    (("# Cuentas", "Pagó 1.200 " + "USD\n\n# Cuentas"), "importe"), (("name: revision-diaria", "name: revision-diaria\nhooks: x"), "hooks")])
def test_dice_que_le_falta_a_un_borrador(cambio, problema):
    texto = BUENA.replace(*cambio)
    assert texto != BUENA
    assert problema in " ".join(habilidades.revisar("revision-diaria", texto))


def test_solo_lee_los_borradores_y_no_las_lecciones(monkeypatch):
    async def buscar(_espacio, limit):
        return {"items": [{"key": "/habilidades/revision-diaria.md", "value": {"content": "uno\ndos"}},
                          {"key": "/propuestas/leccion.md", "value": {"content": "otra"}}]}
    cliente = SimpleNamespace(store=SimpleNamespace(search_items=buscar))
    assert asyncio.run(habilidades.borradores(cliente)) == {"revision-diaria": "uno\ndos"}


def test_avisa_si_ya_hay_una_en_uso_con_ese_nombre(tmp_path):
    """El borrador sigue en la memoria del agente después de aprobarlo: que no parezca pendiente."""
    vistas = habilidades.guardar({"revision-diaria": BUENA, "cuentas-y-entrega": BUENA}, tmp_path)
    assert {v["nombre"]: v["en_uso"] for v in vistas} == {"cuentas-y-entrega": True, "revision-diaria": False}
