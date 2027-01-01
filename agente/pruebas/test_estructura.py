"""La carpeta del agente: cada cosa en su lugar, y las rutas que el código calcula existen."""

import ast
import os
import re
import subprocess
import sys
from pathlib import Path

import practica
import pytest

import principal
from integraciones.cuentas import correr, millas_drive

AGENTE = Path(__file__).resolve().parents[1]
CARPETAS = ["nucleo", "herramientas", "modelos", "instrucciones", "servicio", "comun", "pruebas", "datos", "integraciones", "procesos"]
CODIGO = [p for p in AGENTE.rglob("*.py") if not {".venv", "salidas"} & set(p.relative_to(AGENTE).parts)]


@pytest.mark.parametrize("carpeta", CARPETAS)
def test_cada_responsabilidad_tiene_su_carpeta_y_esta_en_el_mapa(carpeta):
    assert (AGENTE / carpeta).is_dir()
    assert f"`{carpeta}/`" in (AGENTE / "README.md").read_text(encoding="utf-8")


def test_en_la_raiz_solo_hay_una_entrada():
    assert [p.name for p in AGENTE.glob("*.py")] == ["principal.py"]


def test_las_rutas_que_usa_el_trabajo_real_salen_de_la_carpeta_del_agente():
    assert practica.LAB == AGENTE and (practica.LAB / "nucleo/configuracion/practica/ejemplo.env").is_file()
    assert correr.LISTA_ENTREGA == AGENTE / "salidas/real/entrega-adobe.txt"
    assert millas_drive.TITULAR == AGENTE / "salidas/real/carpeta-lifemiles.txt"
    assert 'parents[2] / "servicio" / ".env"' in (AGENTE / "integraciones/cuentas/correr.py").read_text(encoding="utf-8")


def test_nadie_importa_por_los_nombres_viejos():
    viejos = {"cuentas", "conectores", "puntos", "portales"}
    for archivo in CODIGO:
        for nodo in ast.walk(ast.parse(archivo.read_text(encoding="utf-8"))):
            nombres = [a.name for a in nodo.names] if isinstance(nodo, ast.Import) else [nodo.module or ""] if (
                isinstance(nodo, ast.ImportFrom) and not nodo.level) else []
            assert not {n.split(".")[0] for n in nombres} & viejos, (archivo.relative_to(AGENTE), nombres)


def test_los_modulos_que_se_importan_por_su_nombre_no_se_repiten():
    """Varias carpetas comparten la ruta de búsqueda: con dos archivos del mismo nombre se cargaría el que no es."""
    juntas = ["comun", "procesos", "procesos/demo", "integraciones/portales", "integraciones/conectores", "integraciones/puntos", "nucleo", "."]
    nombres = [p.stem for c in juntas for p in (AGENTE / c).glob("*.py") if p.stem != "__init__"]
    assert sorted(nombres) == sorted(set(nombres))
    assert not set(nombres) & set(CARPETAS)


def test_la_entrada_llama_a_ordenes_que_existen():
    makefile = (AGENTE / "Makefile").read_text(encoding="utf-8")
    for nombre, correr_esto in principal.ORDENES.items():
        assert nombre in principal.__doc__
        if correr_esto[0] == "make":
            assert re.search(rf"^{correr_esto[1]}:", makefile, re.M)
    assert principal.orden(["cuentas", "resumen"]) == [sys.executable, "-m", "integraciones.cuentas", "resumen"]
    assert principal.orden(["encender", "otra cosa"]) is principal.orden(["borrar"]) is principal.orden([]) is None


# Estos se corren de otra forma: los tres primeros con «python -m» y el último con PYTHONPATH, desde la demostración.
CON_AYUDA = {"servicio/__main__.py", "integraciones/cuentas/__main__.py", "integraciones/conectores/quickbooks_api.py", "comun/datos_ficticios.py"}
PROGRAMAS = [r for p in CODIGO if (r := p.relative_to(AGENTE).as_posix()) not in CON_AYUDA and p.parts[-2] not in ("nucleo", "pruebas")
             and re.search(r"^if __name__ ==", p.read_text(encoding="utf-8"), re.M)]


@pytest.mark.parametrize("programa", PROGRAMAS)
def test_cada_programa_carga_cuando_se_corre_su_archivo(programa):
    """Al correr un archivo, Python solo busca en su carpeta: importarlo desde una prueba no detecta que falte una ruta."""
    cargar = "import runpy, sys; sys.path[0] = sys.argv[1]; runpy.run_path(sys.argv[2], run_name='cargado')"
    archivo = AGENTE / programa
    entorno = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    r = subprocess.run([sys.executable, "-c", cargar, str(archivo.parent), str(archivo)], cwd=AGENTE, env=entorno, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-400:]


@pytest.mark.parametrize("paquete", ["servicio", "integraciones.cuentas", "integraciones.conectores.quickbooks_api"])
def test_cada_paquete_carga_con_python_m(paquete):
    cargar = f"import importlib; importlib.import_module({paquete!r})"
    r = subprocess.run([sys.executable, "-c", cargar], cwd=AGENTE, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-400:]
