"""Pruebas de los dos escritores sobre el paquete mínimo escrito a mano."""

import re
import zipfile
from datetime import date, datetime
from decimal import Decimal

import pytest
from openpyxl import load_workbook

from escritores import (EstructuraNoAdmitida, ida_y_vuelta_con_biblioteca,
                        insertar_con_biblioteca, insertar_con_edicion_localizada)
from inventario import comparar_partes, leer_hoja, partes, recuentos
from paquete_minimo import CABECERA, HOJA_MOVIMIENTOS, REL_DOC, crear_paquete

HOJA = "xl/worksheets/sheet1.xml"
FILAS_NUEVAS = [
    [47860, "COMERCIO FICTICIO NUEVO", -55.5, "Categoría de prueba A"],
    [47861, "ABONO FICTICIO NUEVO & CÍA", 70, "Categoría de prueba B"],
]
FILAS_NUEVAS_LEIDAS = [
    {"A": 47860.0, "B": "COMERCIO FICTICIO NUEVO", "C": -55.5, "D": "Categoría de prueba A"},
    {"A": 47861.0, "B": "ABONO FICTICIO NUEVO & CÍA", "C": 70.0, "D": "Categoría de prueba B"},
]


@pytest.fixture
def original(tmp_path):
    return crear_paquete(tmp_path / "minimo.xlsx")


@pytest.fixture
def editado(original, tmp_path):
    destino = tmp_path / "editado.xlsx"
    insertar_con_edicion_localizada(original, destino, "Movimientos", FILAS_NUEVAS)
    return destino


def texto_de(ruta, parte):
    with zipfile.ZipFile(ruta) as paquete:
        return paquete.read(parte).decode("utf-8")


# --- Edición localizada ---------------------------------------------------------------

def test_la_edicion_localizada_solo_cambia_las_partes_esperadas(original, editado):
    diferencia = comparar_partes(partes(original), partes(editado))

    assert diferencia["cambiadas"] == ["xl/comments1.xml", "xl/drawings/vmlDrawing1.vml",
                                       "xl/workbook.xml", HOJA]
    assert (diferencia["perdidas"], diferencia["nuevas"]) == ([], [])


def test_la_edicion_localizada_no_modifica_el_archivo_original(original, tmp_path):
    antes = partes(original)

    insertar_con_edicion_localizada(original, tmp_path / "editado.xlsx", "Movimientos", FILAS_NUEVAS)

    assert partes(original) == antes


def test_la_edicion_localizada_escribe_las_filas_nuevas_desde_la_segunda_fila(editado):
    hoja = leer_hoja(editado, "Movimientos")

    assert [hoja.filas[2], hoja.filas[3]] == FILAS_NUEVAS_LEIDAS


def test_la_edicion_localizada_desplaza_las_filas_existentes_sin_cambiarlas(original, editado):
    antes, despues = leer_hoja(original, "Movimientos"), leer_hoja(editado, "Movimientos")

    assert despues.filas[1] == antes.filas[1]
    assert [despues.filas[n] for n in (4, 5, 6, 7)] == [antes.filas[n] for n in (2, 3, 4, 5)]
    assert sorted(despues.filas) == [1, 2, 3, 4, 5, 6, 7]


def test_la_edicion_localizada_mantiene_oculta_la_misma_fila_de_datos(editado):
    assert leer_hoja(editado, "Movimientos").ocultas == [5]


def test_la_edicion_localizada_amplia_los_rangos_para_cubrir_las_filas_nuevas(editado):
    hoja = leer_hoja(editado, "Movimientos")

    assert (hoja.dimension, hoja.autofiltro, hoja.formato_condicional, hoja.validaciones) == (
        "A1:D7", "A1:D7", ["A2:D7"], ["D2:D7"])


def test_la_edicion_localizada_amplia_el_nombre_interno_del_autofiltro(editado):
    assert ">Movimientos!$A$1:$D$7</definedName>" in texto_de(editado, "xl/workbook.xml")


def test_la_edicion_localizada_desplaza_los_comentarios_con_su_celda(editado):
    assert leer_hoja(editado, "Movimientos").comentarios == ["B6"]


def test_la_edicion_localizada_desplaza_el_ancla_del_comentario(editado):
    vml = texto_de(editado, "xl/drawings/vmlDrawing1.vml")

    assert re.findall(r"<x:Row>(\d+)</x:Row>", vml) == ["5"]
    assert re.findall(r"<x:Anchor>(.*?)</x:Anchor>", vml) == ["2, 15, 5, 2, 4, 31, 9, 1"]


def test_la_edicion_localizada_conserva_los_recuentos(original, editado):
    assert recuentos(editado) == recuentos(original)


def test_la_edicion_localizada_activa_el_recalculo_al_abrir(editado):
    assert re.search(r'<calcPr [^>]*fullCalcOnLoad="1"', texto_de(editado, "xl/workbook.xml"))


def test_la_edicion_localizada_conserva_los_espacios_de_nombres_de_la_hoja(editado):
    inicio = texto_de(editado, HOJA)[:700]

    assert 'mc:Ignorable="x14ac"' in inicio
    assert 'xmlns:x14ac="http://schemas.microsoft.com/office/spreadsheetml/2009/9/ac"' in inicio


def test_la_edicion_localizada_copia_el_formato_de_la_fila_de_referencia(editado):
    hoja = texto_de(editado, HOJA)

    assert '<c r="A2" s="1">' in hoja and '<c r="C3" s="2">' in hoja


def test_la_edicion_localizada_escribe_el_texto_en_linea(original, editado):
    assert '<c r="B2" t="inlineStr"><is><t>COMERCIO FICTICIO NUEVO</t></is></c>' in texto_de(editado, HOJA)
    assert partes(editado)["xl/sharedStrings.xml"] == partes(original)["xl/sharedStrings.xml"]


def test_el_resultado_de_la_edicion_localizada_se_puede_leer_con_la_biblioteca(editado):
    pestaña = load_workbook(editado, read_only=True)["Movimientos"]

    leidas = [list(fila) for fila in pestaña.iter_rows(min_row=2, max_row=3, values_only=True)]

    # La columna A hereda el formato de fecha de la fila de referencia: se lee como fecha.
    assert leidas == [
        [datetime(2031, 1, 12), "COMERCIO FICTICIO NUEVO", -55.5, "Categoría de prueba A"],
        [datetime(2031, 1, 13), "ABONO FICTICIO NUEVO & CÍA", 70, "Categoría de prueba B"],
    ]


X14 = "http://schemas.microsoft.com/office/spreadsheetml/2009/9/main"
EXTENSION_CON_BARRA_DE_DATOS = (
    f'<extLst><ext uri="{{78C0D931-6437-407d-A8EE-F0AAD7539E65}}" xmlns:x14="{X14}">'
    '<x14:conditionalFormattings><x14:conditionalFormatting '
    'xmlns:xm="http://schemas.microsoft.com/office/excel/2006/main">'
    '<x14:cfRule type="dataBar" id="{00000000-0000-0000-0000-000000000001}"/>'
    '<xm:sqref>C2:C5</xm:sqref></x14:conditionalFormatting></x14:conditionalFormattings>'
    '</ext></extLst></worksheet>')


def test_la_edicion_localizada_amplia_los_rangos_de_las_extensiones(tmp_path):
    original = crear_paquete(tmp_path / "con-extension.xlsx",
                             {HOJA: [("</worksheet>", EXTENSION_CON_BARRA_DE_DATOS)]})

    insertar_con_edicion_localizada(original, tmp_path / "editado.xlsx", "Movimientos", FILAS_NUEVAS)

    assert "<xm:sqref>C2:C7</xm:sqref>" in texto_de(tmp_path / "editado.xlsx", HOJA)


COMENTARIO_EN_HILO = {
    "xl/threadedComments/threadedComment1.xml": CABECERA + (
        '<ThreadedComments xmlns="http://schemas.microsoft.com/office/spreadsheetml/2018/threadedcomments">'
        '<threadedComment ref="B4" dT="2031-01-07T10:00:00.00" personId="{00000000-0000-0000-0000-000000000001}" '
        'id="{00000000-0000-0000-0000-000000000002}"><text>Comentario ficticio</text></threadedComment>'
        '</ThreadedComments>'),
}
RELACION_DEL_HILO = (
    "</Relationships>",
    '<Relationship Id="rId3" Type="http://schemas.microsoft.com/office/2017/10/relationships/threadedComment" '
    'Target="../threadedComments/threadedComment1.xml"/></Relationships>')


def test_la_edicion_localizada_desplaza_los_comentarios_en_hilo(tmp_path):
    original = crear_paquete(tmp_path / "con-hilo.xlsx",
                             {"xl/worksheets/_rels/sheet1.xml.rels": [RELACION_DEL_HILO]},
                             partes_extra=COMENTARIO_EN_HILO)

    insertar_con_edicion_localizada(original, tmp_path / "editado.xlsx", "Movimientos", FILAS_NUEVAS)

    assert '<threadedComment ref="B6"' in texto_de(
        tmp_path / "editado.xlsx", "xl/threadedComments/threadedComment1.xml")


# --- Fallo cerrado: lo que la edición no sabe desplazar, no lo toca --------------------

FILAS_DE_DATOS = HOJA_MOVIMIENTOS[HOJA_MOVIMIENTOS.index('<row r="2"'):HOJA_MOVIMIENTOS.index("</sheetData>")]
FILTRO = '<autoFilter ref="A1:D5"/>'
ORDEN = '<sortState ref="A2:D5"><sortCondition ref="C2:C5"/></sortState>'
REGLA = '<conditionalFormatting sqref="A2:D5">'
FORMULA_DE_LA_REGLA = '<formula>$D2=""</formula>'
SUMA_EN_OTRA_HOJA = "<f>SUM(Movimientos!C:C)</f>"

# (caso, motivo que debe dar, cambios al paquete mínimo)
ESTRUCTURAS_NO_ADMITIDAS = [
    ("una fórmula en una fila de datos", "fórmulas en la hoja",
     {HOJA: [('<c r="C4" s="2"><v>-30</v></c>', '<c r="C4" s="2"><f>C2*3</f><v>-30</v></c>')]}),
    ("una fórmula en el encabezado", "fórmulas en la hoja",
     {HOJA: [('<c r="D1" t="s"><v>3</v></c>', '<c r="D1"><f>SUM(C2:C5)</f><v>-20</v></c>')]}),
    ("una tabla", "una tabla",
     {HOJA: [("<legacyDrawing ", '<tableParts count="1"><tablePart r:id="rId9"/></tableParts><legacyDrawing ')]}),
    ("celdas combinadas bajo el encabezado", "celdas combinadas",
     {HOJA: [(REGLA, '<mergeCells count="1"><mergeCell ref="A4:B4"/></mergeCells>' + REGLA)]}),
    ("un hipervínculo bajo el encabezado", "hipervínculos",
     {HOJA: [("<pageMargins ", f'<hyperlinks><hyperlink ref="B4" r:id="rId9" xmlns:r="{REL_DOC}"/></hyperlinks><pageMargins ')]}),
    ("un dibujo anclado", "dibujos anclados",
     {HOJA: [("<legacyDrawing ", '<drawing r:id="rId9"/><legacyDrawing ')]}),
    ("una extensión desconocida", "una extensión que no se sabe desplazar",
     {HOJA: [("</worksheet>", f'<extLst><ext uri="{{05C60535-1F16-4fd2-B633-F4F36F0B64E0}}" xmlns:x14="{X14}"><x14:sparklineGroups/></ext></extLst></worksheet>')]}),
    ("una regla con una fila fija", "una regla que apunta a una fila fija",
     {HOJA: [(FORMULA_DE_LA_REGLA, "<formula>$D2=$D$4</formula>")]}),
    ("una regla que nombra su propia hoja", "una regla que apunta a una fila fija",
     {HOJA: [(FORMULA_DE_LA_REGLA, "<formula>$D2=Movimientos!D4</formula>")]}),
    ("una regla que empieza más abajo", "no empieza en la primera fila de datos",
     {HOJA: [(REGLA, '<conditionalFormatting sqref="A3:D5">'), (FORMULA_DE_LA_REGLA, '<formula>$D3=""</formula>')]}),
    ("una validación que empieza más abajo", "no empieza en la primera fila de datos",
     {HOJA: [('sqref="D2:D5"><formula1>', 'sqref="D4:D5"><formula1>')]}),
    ("un orden guardado en la hoja", "un elemento que no se sabe desplazar (sortState)",
     {HOJA: [(FILTRO, FILTRO + ORDEN)]}),
    ("un orden guardado en el filtro", "un elemento que no se sabe desplazar (sortState)",
     {HOJA: [(FILTRO, f'<autoFilter ref="A1:D5">{ORDEN}</autoFilter>')]}),
    ("rangos protegidos", "un elemento que no se sabe desplazar (protectedRanges)",
     {HOJA: [(FILTRO, '<protectedRanges><protectedRange sqref="C2:C5" name="Zona"/></protectedRanges>' + FILTRO)]}),
    ("saltos de página", "un elemento que no se sabe desplazar (rowBreaks)",
     {HOJA: [("<legacyDrawing ", '<rowBreaks count="1" manualBreakCount="1"><brk id="3" max="16383" man="1"/></rowBreaks><legacyDrawing ')]}),
    ("errores omitidos", "un elemento que no se sabe desplazar (ignoredErrors)",
     {HOJA: [("<legacyDrawing ", '<ignoredErrors><ignoredError sqref="C2:C5" numberStoredAsText="1"/></ignoredErrors><legacyDrawing ')]}),
    ("vistas personalizadas", "un elemento que no se sabe desplazar (customSheetViews)",
     {HOJA: [("<pageMargins ", '<customSheetViews><customSheetView guid="{00000000-0000-0000-0000-000000000003}"><selection activeCell="B4" sqref="B4"/></customSheetView></customSheetViews><pageMargins ')]}),
    ("escenarios", "un elemento que no se sabe desplazar (scenarios)",
     {HOJA: [(FILTRO, '<scenarios><scenario name="Caso"><inputCells r="C4" val="1"/></scenario></scenarios>' + FILTRO)]}),
    ("una selección de tabla dinámica en la vista", "un elemento que no se sabe desplazar (pivotSelection)",
     {HOJA: [('<sheetView workbookViewId="0"/>', '<sheetView workbookViewId="0"><pivotSelection pane="bottomLeft" activeRow="3"/></sheetView>')]}),
    ("una fila en el límite de la hoja", "no caben más filas en la hoja",
     {HOJA: [("</sheetData>", '<row r="1048576"><c r="A1048576"><v>1</v></c></row></sheetData>')]}),
    ("una hoja sin filas de datos", "la hoja no tiene filas de datos",
     {HOJA: [(FILAS_DE_DATOS, "")]}),
    ("otra hoja que apunta a celdas concretas", "otra parte apunta a filas concretas de la hoja",
     {"xl/worksheets/sheet2.xml": [(SUMA_EN_OTRA_HOJA, "<f>SUM(Movimientos!C2:C5)</f>")]}),
    ("otra hoja que apunta a filas enteras", "otra parte apunta a filas concretas de la hoja",
     {"xl/worksheets/sheet2.xml": [(SUMA_EN_OTRA_HOJA, "<f>SUM(Movimientos!2:5)</f>")]}),
    ("una referencia a un rango de hojas", "una referencia a un rango de hojas",
     {"xl/worksheets/sheet2.xml": [(SUMA_EN_OTRA_HOJA, "<f>SUM(Movimientos:Resumen!C2)</f>")]}),
    ("un control anclado en la hoja", "un objeto anclado que no es una nota",
     {"xl/drawings/vmlDrawing1.vml": [("</xml>", '<v:shape id="_x0000_s1026" type="#_x0000_t201"><x:ClientData ObjectType="Button"><x:Anchor>1, 0, 6, 0, 2, 0, 8, 0</x:Anchor></x:ClientData></v:shape></xml>')]}),
    ("una nota sin su comentario", "los comentarios no coinciden con sus anclas",
     {"xl/worksheets/_rels/sheet1.xml.rels": [(f'<Relationship Id="rId1" Type="{REL_DOC}/comments" Target="../comments1.xml"/>', "")]}),
    ("un enlace del encabezado a una fila de la propia hoja", "la hoja apunta a sus propias filas",
     {HOJA: [("<pageMargins ", '<hyperlinks><hyperlink ref="A1" location="Movimientos!A4" display="Ir"/></hyperlinks><pageMargins ')]}),
    ("un nombre definido con filas", "un nombre definido apunta a filas concretas de la hoja",
     {"xl/workbook.xml": [("</definedNames>", '<definedName name="Zona">Movimientos!$A$2:$D$5</definedName></definedNames>')]}),
]


@pytest.mark.parametrize("motivo, cambios", [pytest.param(motivo, cambios, id=caso)
                                             for caso, motivo, cambios in ESTRUCTURAS_NO_ADMITIDAS])
def test_la_edicion_localizada_se_niega_ante_lo_que_no_sabe_desplazar(motivo, cambios, tmp_path):
    original = crear_paquete(tmp_path / "variante.xlsx", cambios)
    destino = tmp_path / "editado.xlsx"

    with pytest.raises(EstructuraNoAdmitida, match=re.escape(motivo)):
        insertar_con_edicion_localizada(original, destino, "Movimientos", FILAS_NUEVAS)

    assert not destino.exists()


def con_otro_nombre(nombre_en_xml, nombre_en_formula, referencia):
    """El paquete mínimo con la hoja renombrada y una fórmula de otra hoja que la lee."""
    return {
        "xl/workbook.xml": [('name="Movimientos"', f'name="{nombre_en_xml}"'),
                            (">Movimientos!$A$1:$D$5<", f">{nombre_en_formula}!$A$1:$D$5<")],
        "xl/worksheets/sheet2.xml": [(SUMA_EN_OTRA_HOJA, f"<f>SUM({nombre_en_formula}!{referencia})</f>"),
                                     ("Movimientos!B:B", f"{nombre_en_formula}!B:B")],
    }


NOMBRES_QUE_SE_ESCAPAN = [("Mov&Cía", "Mov&amp;Cía", "'Mov&amp;Cía'"), ("O'Brien", "O'Brien", "'O''Brien'")]


@pytest.mark.parametrize("hoja, en_xml, en_formula", NOMBRES_QUE_SE_ESCAPAN)
def test_la_edicion_localizada_reconoce_su_hoja_aunque_el_nombre_se_escriba_escapado(
        hoja, en_xml, en_formula, tmp_path):
    original = crear_paquete(tmp_path / "variante.xlsx", con_otro_nombre(en_xml, en_formula, "C2:C5"))
    destino = tmp_path / "editado.xlsx"

    with pytest.raises(EstructuraNoAdmitida, match="otra parte apunta a filas concretas de la hoja"):
        insertar_con_edicion_localizada(original, destino, hoja, FILAS_NUEVAS)

    assert not destino.exists()


@pytest.mark.parametrize("hoja, en_xml, en_formula", NOMBRES_QUE_SE_ESCAPAN)
def test_la_edicion_localizada_escribe_en_una_hoja_cuyo_nombre_se_escribe_escapado(
        hoja, en_xml, en_formula, tmp_path):
    original = crear_paquete(tmp_path / "variante.xlsx", con_otro_nombre(en_xml, en_formula, "C:C"))

    insertar_con_edicion_localizada(original, tmp_path / "editado.xlsx", hoja, FILAS_NUEVAS)

    assert f">{en_formula}!$A$1:$D$7</definedName>" in texto_de(tmp_path / "editado.xlsx", "xl/workbook.xml")


@pytest.mark.parametrize("valor", [date(2031, 1, 12), Decimal("-55.50"), True, float("nan")],
                         ids=["fecha", "decimal", "booleano", "no es un número"])
def test_la_edicion_localizada_se_niega_a_escribir_un_valor_que_no_sabe_escribir(valor, original, tmp_path):
    destino = tmp_path / "editado.xlsx"

    with pytest.raises(ValueError, match="valor que no se sabe escribir"):
        insertar_con_edicion_localizada(original, destino, "Movimientos", [[valor, "TEXTO", 1, "TEXTO"]])

    assert not destino.exists()


def test_la_edicion_localizada_se_niega_a_escribir_sobre_el_libro_original(original):
    antes = partes(original)

    with pytest.raises(ValueError, match="el destino no puede ser el libro original"):
        insertar_con_edicion_localizada(original, original, "Movimientos", FILAS_NUEVAS)

    assert partes(original) == antes


# --- Lo que Excel guarda en una hoja corriente y la edición sí admite -----------------

BARRA_DE_DATOS_COMO_LA_GUARDA_EXCEL = {HOJA: [
    ("<dataValidations ", (
        '<conditionalFormatting sqref="C2:C5"><cfRule type="dataBar" priority="2"><dataBar>'
        '<cfvo type="min"/><cfvo type="max"/><color rgb="FF638EC6"/></dataBar><extLst>'
        f'<ext uri="{{B025F937-C7B1-47D3-B67F-A62EFF666E3E}}" xmlns:x14="{X14}">'
        '<x14:id>{00000000-0000-0000-0000-000000000001}</x14:id></ext></extLst></cfRule>'
        '</conditionalFormatting><dataValidations ')),
    ("</worksheet>", EXTENSION_CON_BARRA_DE_DATOS),
]}


def test_la_edicion_localizada_admite_una_barra_de_datos_con_su_extension(tmp_path):
    original = crear_paquete(tmp_path / "con-barra.xlsx", BARRA_DE_DATOS_COMO_LA_GUARDA_EXCEL)

    insertar_con_edicion_localizada(original, tmp_path / "editado.xlsx", "Movimientos", FILAS_NUEVAS)

    hoja = leer_hoja(tmp_path / "editado.xlsx", "Movimientos")
    assert (hoja.formato_condicional, hoja.rangos_de_extensiones) == (["A2:D7", "C2:C7"], ["C2:C7"])


VISTA_CON_PANEL_Y_SELECCION = (
    '<sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" '
    'state="frozen"/><selection pane="bottomLeft" activeCell="B4" sqref="B4"/></sheetView>')
HOJA_CORRIENTE = {HOJA: [
    ("<dimension ", '<sheetPr><tabColor rgb="FF00B050"/></sheetPr><dimension '),
    ('<sheetView workbookViewId="0"/>', VISTA_CON_PANEL_Y_SELECCION),
    ("<sheetData>", '<cols><col min="1" max="1" width="12" customWidth="1"/></cols><sheetData>'),
    (FILTRO, '<autoFilter ref="A1:D5"><filterColumn colId="3"><filters><filter val="Categoría de prueba A"/>'
             '</filters></filterColumn></autoFilter>'),
    ("<legacyDrawing ", '<printOptions gridLines="1"/><pageSetup orientation="portrait"/><headerFooter/><legacyDrawing '),
]}


def test_la_edicion_localizada_admite_lo_que_excel_guarda_en_una_hoja_corriente(tmp_path):
    original = crear_paquete(tmp_path / "corriente.xlsx", HOJA_CORRIENTE)

    insertar_con_edicion_localizada(original, tmp_path / "editado.xlsx", "Movimientos", FILAS_NUEVAS)

    assert leer_hoja(tmp_path / "editado.xlsx", "Movimientos").autofiltro == "A1:D7"


def test_la_edicion_localizada_no_mueve_el_panel_inmovilizado_ni_la_seleccion(tmp_path):
    original = crear_paquete(tmp_path / "corriente.xlsx", HOJA_CORRIENTE)

    insertar_con_edicion_localizada(original, tmp_path / "editado.xlsx", "Movimientos", FILAS_NUEVAS)

    assert VISTA_CON_PANEL_Y_SELECCION in texto_de(tmp_path / "editado.xlsx", HOJA)


@pytest.mark.parametrize("rango, esperado", [("D1:D1048576", "D1:D1048576"), ("D2", "D2:D4"), ("D1:D5", "D1:D7")],
                         ids=["columna entera", "una sola celda en la primera fila de datos", "desde el encabezado"])
def test_la_edicion_localizada_amplia_la_validacion_segun_donde_empieza(rango, esperado, tmp_path):
    original = crear_paquete(tmp_path / "variante.xlsx",
                             {HOJA: [('sqref="D2:D5"><formula1>', f'sqref="{rango}"><formula1>')]})

    insertar_con_edicion_localizada(original, tmp_path / "editado.xlsx", "Movimientos", FILAS_NUEVAS)

    assert leer_hoja(tmp_path / "editado.xlsx", "Movimientos").validaciones == [esperado]


def test_la_edicion_localizada_admite_celdas_combinadas_solo_en_el_encabezado(tmp_path):
    original = crear_paquete(tmp_path / "variante.xlsx", {HOJA: [(
        "<conditionalFormatting ",
        '<mergeCells count="1"><mergeCell ref="A1:B1"/></mergeCells><conditionalFormatting ')]})

    insertar_con_edicion_localizada(original, tmp_path / "editado.xlsx", "Movimientos", FILAS_NUEVAS)

    assert '<mergeCell ref="A1:B1"/>' in texto_de(tmp_path / "editado.xlsx", HOJA)


# --- Biblioteca -----------------------------------------------------------------------

def test_la_ida_y_vuelta_con_la_biblioteca_se_puede_comparar_por_partes(original, tmp_path):
    destino = tmp_path / "ida-y-vuelta.xlsx"

    ida_y_vuelta_con_biblioteca(original, destino)

    assert "xl/metadata.xml" in comparar_partes(partes(original), partes(destino))["perdidas"]


def test_insertar_con_la_biblioteca_escribe_las_filas_nuevas_desde_la_segunda_fila(original, tmp_path):
    destino = tmp_path / "con-biblioteca.xlsx"

    insertar_con_biblioteca(original, destino, "Movimientos", FILAS_NUEVAS)

    hoja = leer_hoja(destino, "Movimientos")
    assert [hoja.filas[2], hoja.filas[3]] == FILAS_NUEVAS_LEIDAS


@pytest.mark.parametrize("otra_hoja", ["Catálogo", "Ámbito", "'Otra hoja'"])
def test_la_edicion_localizada_admite_una_lista_que_vive_en_otra_hoja(otra_hoja, tmp_path):
    original = crear_paquete(tmp_path / "variante.xlsx", {HOJA: [(
        '<formula1>"Categoría de prueba A,Categoría de prueba B"</formula1>',
        f"<formula1>{otra_hoja}!$A$2:$A$6</formula1>")]})

    insertar_con_edicion_localizada(original, tmp_path / "editado.xlsx", "Movimientos", FILAS_NUEVAS)

    assert leer_hoja(tmp_path / "editado.xlsx", "Movimientos").validaciones == ["D2:D7"]
