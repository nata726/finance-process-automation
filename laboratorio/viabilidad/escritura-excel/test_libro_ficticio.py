"""Prueba de aceptación sobre el libro ficticio creado en Excel.

El libro no se versiona. Se busca en insumos/libro-ficticio.xlsx o en la ruta que
indique la variable LIBRO_FICTICIO; la hoja, en HOJA_FICTICIA («Movimientos» si
no se indica). Sin el libro, estas pruebas se saltan y la prueba de escritura
sigue sin ejecutar.
"""

import os
from pathlib import Path

import pytest
from openpyxl import load_workbook

from comparar import REQUISITOS, evaluar, filas_ficticias, lo_escribio_excel, lo_que_trae
from escritores import insertar_con_edicion_localizada
from inventario import leer_hoja

LIBRO = Path(os.environ.get("LIBRO_FICTICIO", Path(__file__).parent / "insumos" / "libro-ficticio.xlsx"))
HOJA = os.environ.get("HOJA_FICTICIA", "Movimientos")

pytestmark = pytest.mark.skipif(
    not LIBRO.exists(), reason="falta el libro ficticio creado en Excel (ver README.md)")


@pytest.fixture
def editado(tmp_path):
    filas = filas_ficticias(leer_hoja(LIBRO, HOJA))
    destino = tmp_path / "edicion-localizada.xlsx"
    insertar_con_edicion_localizada(LIBRO, destino, HOJA, filas)
    return destino, filas


def test_las_propiedades_del_libro_dicen_que_lo_escribio_excel():
    assert lo_escribio_excel(LIBRO)


@pytest.mark.parametrize("requisito", REQUISITOS)
def test_la_hoja_trae_lo_que_pide_la_prueba(requisito):
    assert lo_que_trae(LIBRO, HOJA)[requisito]


def test_la_edicion_localizada_pasa_todas_las_comprobaciones_y_todas_aplican(editado):
    destino, filas = editado

    evaluacion = evaluar(LIBRO, destino, HOJA, filas)

    assert {nombre: resultado for nombre, resultado, _ in evaluacion["comprobaciones"]
            if resultado != "Pasa"} == {}


def test_la_biblioteca_lee_en_el_resultado_las_filas_existentes_y_las_nuevas(editado):
    """Sin modo de solo lectura: así cuenta las filas que hay, no las que anuncia la hoja."""
    destino, filas = editado

    leidas = sum(1 for fila in load_workbook(destino)[HOJA].iter_rows(values_only=True)
                 if any(valor is not None for valor in fila))

    assert leidas == len(leer_hoja(LIBRO, HOJA).filas) + len(filas)
