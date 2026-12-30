"""Pruebas del inventario: huellas por parte, recuentos y lectura de una hoja."""

import hashlib

import pytest

from openpyxl import load_workbook

from inventario import comparar_partes, leer_hoja, partes, recuentos
from paquete_minimo import METADATOS, crear_paquete


@pytest.fixture
def paquete(tmp_path):
    return crear_paquete(tmp_path / "minimo.xlsx")


def test_partes_da_la_huella_del_contenido_de_cada_parte(paquete):
    assert partes(paquete)["xl/metadata.xml"] == hashlib.sha256(METADATOS.encode("utf-8")).hexdigest()


def test_partes_lista_todas_las_partes_del_paquete(paquete):
    assert len(partes(paquete)) == 12


def test_comparar_partes_separa_iguales_cambiadas_perdidas_y_nuevas():
    antes = {"a.xml": "1", "b.xml": "2", "c.xml": "3"}
    despues = {"a.xml": "1", "b.xml": "X", "d.xml": "4"}

    assert comparar_partes(antes, despues) == {
        "iguales": ["a.xml"], "cambiadas": ["b.xml"], "perdidas": ["c.xml"], "nuevas": ["d.xml"],
    }


def test_recuentos_cuenta_lo_que_la_prueba_compara(paquete):
    cuenta = recuentos(paquete)

    assert {clave: cuenta[clave] for clave in (
        "fórmulas", "reglas de formato condicional", "validaciones de datos", "comentarios",
        "filas ocultas", "nombres definidos", "formatos de celda", "formatos diferenciales",
        "parte de metadatos", "tablas", "gráficos",
    )} == {
        "fórmulas": 2, "reglas de formato condicional": 1, "validaciones de datos": 1,
        "comentarios": 1, "filas ocultas": 1, "nombres definidos": 1, "formatos de celda": 3,
        "formatos diferenciales": 1, "parte de metadatos": 1, "tablas": 0, "gráficos": 0,
    }


def test_leer_hoja_devuelve_los_valores_por_fila_y_columna(paquete):
    hoja = leer_hoja(paquete, "Movimientos")

    assert hoja.filas[1] == {"A": "Fecha", "B": "Descripción", "C": "Importe", "D": "Categoría"}
    assert hoja.filas[3] == {"A": 47850.0, "B": "COMERCIO FICTICIO DOS", "C": -20.0,
                             "D": "Categoría de prueba B"}


def test_leer_hoja_devuelve_las_formulas_con_signo_igual(paquete):
    assert leer_hoja(paquete, "Resumen").filas[1] == {"A": "=SUM(Movimientos!C:C)"}


def test_leer_hoja_devuelve_lo_que_depende_de_las_filas(paquete):
    hoja = leer_hoja(paquete, "Movimientos")

    assert (hoja.parte, hoja.dimension, hoja.autofiltro) == ("xl/worksheets/sheet1.xml", "A1:D5", "A1:D5")
    assert (hoja.ocultas, hoja.formato_condicional, hoja.validaciones, hoja.comentarios) == (
        [3], ["A2:D5"], ["D2:D5"], ["B4"])


X14 = "http://schemas.microsoft.com/office/spreadsheetml/2009/9/main"
EXTENSION = (
    f'<extLst><ext uri="{{78C0D931-6437-407d-A8EE-F0AAD7539E65}}" xmlns:x14="{X14}">'
    '<x14:conditionalFormattings><x14:conditionalFormatting '
    'xmlns:xm="http://schemas.microsoft.com/office/excel/2006/main">'
    '<x14:cfRule type="dataBar" id="{00000000-0000-0000-0000-000000000001}"/>'
    '<xm:sqref>C2:C5</xm:sqref></x14:conditionalFormatting></x14:conditionalFormattings>'
    '</ext></extLst></worksheet>')


def test_leer_hoja_separa_los_rangos_de_las_extensiones(tmp_path):
    ruta = crear_paquete(tmp_path / "con-extension.xlsx",
                         {"xl/worksheets/sheet1.xml": [("</worksheet>", EXTENSION)]})

    hoja = leer_hoja(ruta, "Movimientos")

    assert (hoja.formato_condicional, hoja.rangos_de_extensiones) == (["A2:D5"], ["C2:C5"])


def test_recuentos_cuenta_los_textos_con_formato_parcial(tmp_path):
    ruta = crear_paquete(tmp_path / "con-formato.xlsx", {"xl/sharedStrings.xml": [(
        "<si><t>ABONO FICTICIO</t></si>",
        "<si><r><rPr><b/></rPr><t>ABONO</t></r><r><t xml:space=\"preserve\"> FICTICIO</t></r></si>")]})

    assert recuentos(ruta)["textos con formato parcial"] == 1


def test_recuentos_separa_las_reglas_que_viven_en_extensiones(tmp_path):
    ruta = crear_paquete(tmp_path / "con-extension.xlsx",
                         {"xl/worksheets/sheet1.xml": [("</worksheet>", EXTENSION)]})

    cuenta = recuentos(ruta)

    assert (cuenta["reglas de formato condicional"],
            cuenta["reglas de formato condicional en extensiones"]) == (1, 1)


VALIDACION_EN_EXTENSION = (
    f'<extLst><ext uri="{{CCE6A557-97BC-4b89-ADB6-D9C93CAAB3DF}}" xmlns:x14="{X14}">'
    '<x14:dataValidations count="1" xmlns:xm="http://schemas.microsoft.com/office/excel/2006/main">'
    '<x14:dataValidation type="list" allowBlank="1"><x14:formula1><xm:f>Resumen!$A$1:$A$2</xm:f>'
    '</x14:formula1><xm:sqref>B2:B5</xm:sqref></x14:dataValidation></x14:dataValidations>'
    '</ext></extLst></worksheet>')


def test_recuentos_no_cuenta_como_formula_de_celda_la_de_una_extension(tmp_path):
    ruta = crear_paquete(tmp_path / "con-validacion.xlsx",
                         {"xl/worksheets/sheet1.xml": [("</worksheet>", VALIDACION_EN_EXTENSION)]})

    cuenta = recuentos(ruta)

    assert (cuenta["fórmulas"], cuenta["validaciones de datos"],
            cuenta["validaciones de datos en extensiones"]) == (2, 1, 1)


def test_recuentos_cuenta_los_comentarios_aunque_su_parte_tenga_otro_nombre(paquete, tmp_path):
    """La biblioteca guarda los comentarios en otra ruta: siguen siendo comentarios."""
    reescrito = tmp_path / "reescrito.xlsx"
    load_workbook(paquete).save(reescrito)

    assert recuentos(reescrito)["comentarios"] == 1
