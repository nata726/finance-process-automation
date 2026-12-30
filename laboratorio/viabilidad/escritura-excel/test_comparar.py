"""Pruebas del comparador: cada comprobación debe notar el daño que nombra."""

import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

from openpyxl import load_workbook

from comparar import evaluar, filas_ficticias, informe, lo_escribio_excel, lo_que_trae
from escritores import insertar_con_biblioteca, insertar_con_edicion_localizada
from inventario import leer_hoja
from paquete_minimo import CABECERA, crear_paquete

HOJA = "xl/worksheets/sheet1.xml"
FILAS_NUEVAS = [
    [47860, "COMERCIO FICTICIO NUEVO", -55.5, "Categoría de prueba A"],
    [47861, "ABONO FICTICIO NUEVO", 70, "Categoría de prueba B"],
]


@pytest.fixture
def original(tmp_path):
    return crear_paquete(tmp_path / "minimo.xlsx")


@pytest.fixture
def editado(original, tmp_path):
    destino = tmp_path / "editado.xlsx"
    insertar_con_edicion_localizada(original, destino, "Movimientos", FILAS_NUEVAS)
    return destino


def manipular(ruta, parte, viejo, nuevo):
    """Reescribe el paquete cambiando un texto dentro de una parte."""
    with zipfile.ZipFile(ruta) as paquete:
        contenido = {nombre: paquete.read(nombre) for nombre in paquete.namelist()}
    texto = contenido[parte].decode("utf-8")
    assert texto.count(viejo) == 1, f"«{viejo}» no aparece una vez en {parte}"
    contenido[parte] = texto.replace(viejo, nuevo).encode("utf-8")
    with zipfile.ZipFile(ruta, "w", zipfile.ZIP_DEFLATED) as paquete:
        for nombre, datos in contenido.items():
            paquete.writestr(nombre, datos)
    return ruta


def resultados(original, resultado, filas=FILAS_NUEVAS):
    evaluacion = evaluar(original, resultado, "Movimientos", filas)
    return {nombre: resultado for nombre, resultado, _ in evaluacion["comprobaciones"]}


def fallidas(original, resultado):
    return [nombre for nombre, resultado in resultados(original, resultado).items()
            if resultado == "No pasa"]


def test_la_edicion_localizada_pasa_todas_las_comprobaciones(original, editado):
    assert fallidas(original, editado) == []


SOLO_LO_ESPERADO = "En las partes editadas solo cambia lo que explica la inserción"
RECALCULO = "El recálculo al abrir queda activo"


def test_evaluar_hace_las_once_comprobaciones(original, editado):
    assert list(resultados(original, editado)) == [
        "No se pierde ninguna parte",
        "Solo cambian las partes esperadas",
        SOLO_LO_ESPERADO,
        "Los recuentos son iguales antes y después",
        "Las filas nuevas son las aprobadas",
        "Las filas existentes conservan su contenido y su orden",
        "Las filas ocultas siguen siendo las mismas filas de datos",
        "Los comentarios siguen en su celda",
        "El autofiltro, el formato condicional y las validaciones cubren las filas nuevas",
        "Las fórmulas de las otras hojas no cambian",
        RECALCULO,
    ]


def test_sobre_el_paquete_minimo_todas_las_comprobaciones_aplican(original, editado):
    assert set(resultados(original, editado).values()) == {"Pasa"}


DAÑOS = {
    "Solo cambian las partes esperadas":
        ("xl/styles.xml", 'rgb="FFFFC000"/></patternFill></fill></fills>', 'rgb="FF00C000"/></patternFill></fill></fills>'),
    "Los recuentos son iguales antes y después":
        (HOJA, '<dataValidations count="1">', '<dataValidations count="2"><dataValidation type="whole" sqref="C2:C7"/>'),
    "Las filas nuevas son las aprobadas":
        (HOJA, "<t>COMERCIO FICTICIO NUEVO</t>", "<t>OTRO COMERCIO</t>"),
    "Las filas existentes conservan su contenido y su orden":
        (HOJA, '<c r="C6" s="2"><v>-30</v></c>', '<c r="C6" s="2"><v>-31</v></c>'),
    "Las filas ocultas siguen siendo las mismas filas de datos":
        (HOJA, '<row r="5" spans="1:4" hidden="1"', '<row r="5" spans="1:4"'),
    "Los comentarios siguen en su celda":
        ("xl/comments1.xml", 'ref="B6"', 'ref="B4"'),
    "El autofiltro, el formato condicional y las validaciones cubren las filas nuevas":
        (HOJA, '<conditionalFormatting sqref="A2:D7">', '<conditionalFormatting sqref="A4:D7">'),
    "Las fórmulas de las otras hojas no cambian":
        ("xl/worksheets/sheet2.xml", "<f>SUM(Movimientos!C:C)</f>", "<f>SUM(Movimientos!C:D)</f>"),
    RECALCULO:
        ("xl/workbook.xml", ' fullCalcOnLoad="1"', ""),
}


@pytest.mark.parametrize("comprobacion", DAÑOS)
def test_cada_comprobacion_nota_su_daño(comprobacion, original, editado):
    manipular(editado, *DAÑOS[comprobacion])

    assert comprobacion in fallidas(original, editado)


# Daños dentro de las partes que la edición sí tiene que tocar: nada más los delata.
DAÑOS_DENTRO_DE_LAS_PARTES_EDITADAS = {
    "una celda existente pierde su formato":
        (HOJA, '<c r="C6" s="2"><v>-30</v></c>', '<c r="C6"><v>-30</v></c>'),
    "una fila existente cambia de alto":
        (HOJA, '<row r="6" spans="1:4" x14ac:dyDescent="0.25">', '<row r="6" spans="1:4" ht="30" customHeight="1" x14ac:dyDescent="0.25">'),
    "cambia la fórmula del formato condicional":
        (HOJA, '<formula>$D2=""</formula>', '<formula>$D2="X"</formula>'),
    "cambia la lista de la validación":
        (HOJA, '"Categoría de prueba A,Categoría de prueba B"', '"Categoría de prueba A"'),
    "la dimensión no se amplía":
        (HOJA, '<dimension ref="A1:D7"/>', '<dimension ref="A1:D5"/>'),
    "el nombre interno del filtro no se amplía":
        ("xl/workbook.xml", "Movimientos!$A$1:$D$7", "Movimientos!$A$1:$D$5"),
    "el ancla del comentario no se mueve":
        ("xl/drawings/vmlDrawing1.vml", "<x:Row>5</x:Row>", "<x:Row>3</x:Row>"),
    "el ancla del comentario se mueve a medias":
        ("xl/drawings/vmlDrawing1.vml", "2, 15, 5, 2, 4, 31, 9, 1", "2, 15, 5, 2, 4, 31, 7, 1"),
    "cambia el texto del comentario":
        ("xl/comments1.xml", "<t>Nota ficticia</t>", "<t>Otra nota</t>"),
    "cambia otra cosa del libro":
        ("xl/workbook.xml", 'calcId="191029"', 'calcId="100000"'),
}


@pytest.mark.parametrize("daño", DAÑOS_DENTRO_DE_LAS_PARTES_EDITADAS)
def test_un_cambio_que_la_insercion_no_explica_no_pasa(daño, original, editado):
    manipular(editado, *DAÑOS_DENTRO_DE_LAS_PARTES_EDITADAS[daño])

    assert SOLO_LO_ESPERADO in fallidas(original, editado)


def test_un_comentario_en_hilo_que_no_se_mueve_no_pasa(tmp_path):
    hilo = ('<ThreadedComments xmlns="http://schemas.microsoft.com/office/spreadsheetml/2018/threadedcomments">'
            '<threadedComment ref="B4" id="{00000000-0000-0000-0000-000000000002}"><text>Comentario ficticio</text>'
            '</threadedComment></ThreadedComments>')
    original = crear_paquete(
        tmp_path / "con-hilo.xlsx",
        {"xl/worksheets/_rels/sheet1.xml.rels": [(
            "</Relationships>",
            '<Relationship Id="rId3" Type="http://schemas.microsoft.com/office/2017/10/relationships/threadedComment" '
            'Target="../threadedComments/threadedComment1.xml"/></Relationships>')]},
        partes_extra={"xl/threadedComments/threadedComment1.xml": CABECERA + hilo})
    editado = tmp_path / "editado.xlsx"
    insertar_con_edicion_localizada(original, editado, "Movimientos", FILAS_NUEVAS)
    manipular(editado, "xl/threadedComments/threadedComment1.xml", 'ref="B6"', 'ref="B4"')

    assert SOLO_LO_ESPERADO in fallidas(original, editado)


def test_un_ancla_que_se_queda_entre_las_filas_nuevas_no_pasa(original, tmp_path):
    """Con tres filas nuevas, la fila 4 del comentario es una fila nueva: el ancla no puede seguir ahí."""
    tres_filas = [*FILAS_NUEVAS, [47862, "OTRO COMERCIO FICTICIO NUEVO", -1, "Categoría de prueba A"]]
    editado = tmp_path / "editado.xlsx"
    insertar_con_edicion_localizada(original, editado, "Movimientos", tres_filas)
    manipular(editado, "xl/drawings/vmlDrawing1.vml", "<x:Row>6</x:Row>", "<x:Row>3</x:Row>")
    manipular(editado, "xl/drawings/vmlDrawing1.vml", "2, 15, 6, 2, 4, 31, 10, 1", "2, 15, 3, 2, 4, 31, 7, 1")

    assert resultados(original, editado, filas=tres_filas)[SOLO_LO_ESPERADO] == "No pasa"


def test_el_detalle_de_un_cambio_inesperado_dice_donde_esta_sin_copiar_el_contenido(original, editado):
    manipular(editado, HOJA, '<c r="C6" s="2"><v>-30</v></c>', '<c r="C6"><v>-30</v></c>')

    evaluacion = evaluar(original, editado, "Movimientos", FILAS_NUEVAS)

    detalle = next(d for nombre, _, d in evaluacion["comprobaciones"] if nombre == SOLO_LO_ESPERADO)
    assert "xl/worksheets/sheet1.xml" in detalle and "atributo s" in detalle and "-30" not in detalle


# Lo que una comprobación no puede mirar, no lo da por bueno.
SIN_LO_QUE_SE_COMPRUEBA = {
    "Las filas ocultas siguen siendo las mismas filas de datos":
        {HOJA: [('<row r="3" spans="1:4" hidden="1"', '<row r="3" spans="1:4"')]},
    "Los comentarios siguen en su celda":
        {HOJA: [('<legacyDrawing r:id="rId2"/>', "")],
         "xl/worksheets/_rels/sheet1.xml.rels": [("</Relationships>", "</Relationships>")]},
    "El autofiltro, el formato condicional y las validaciones cubren las filas nuevas":
        {HOJA: [('<autoFilter ref="A1:D5"/>', ""),
                ('<conditionalFormatting sqref="A2:D5"><cfRule type="expression" dxfId="0" priority="1">'
                 '<formula>$D2=""</formula></cfRule></conditionalFormatting>', ""),
                ('<dataValidations count="1"><dataValidation type="list" allowBlank="1" showInputMessage="1" '
                 'showErrorMessage="1" sqref="D2:D5"><formula1>"Categoría de prueba A,Categoría de prueba B"'
                 '</formula1></dataValidation></dataValidations>', "")],
         "xl/workbook.xml": [('<definedNames><definedName name="_xlnm._FilterDatabase" localSheetId="0" '
                              'hidden="1">Movimientos!$A$1:$D$5</definedName></definedNames>', "")]},
    "Las fórmulas de las otras hojas no cambian":
        {"xl/worksheets/sheet2.xml": [("<f>SUM(Movimientos!C:C)</f>", ""),
                                      ("<f>COUNTA(Movimientos!B:B)-1</f>", "")]},
}


@pytest.mark.parametrize("comprobacion", SIN_LO_QUE_SE_COMPRUEBA)
def test_una_comprobacion_sin_nada_que_mirar_no_aplica(comprobacion, tmp_path):
    cambios = dict(SIN_LO_QUE_SE_COMPRUEBA[comprobacion])
    if comprobacion == "Los comentarios siguen en su celda":
        cambios["xl/worksheets/_rels/sheet1.xml.rels"] = [
            ('<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments" '
             'Target="../comments1.xml"/>', ""),
            ('<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/vmlDrawing" '
             'Target="../drawings/vmlDrawing1.vml"/>', "")]
    original = crear_paquete(tmp_path / "variante.xlsx", cambios)
    editado = tmp_path / "editado.xlsx"
    insertar_con_edicion_localizada(original, editado, "Movimientos", FILAS_NUEVAS)

    assert resultados(original, editado)[comprobacion] == "No aplica"


def test_en_una_ida_y_vuelta_no_aplican_las_comprobaciones_de_las_filas_nuevas(original, tmp_path):
    destino = tmp_path / "ida-y-vuelta.xlsx"
    load_workbook(original).save(destino)

    obtenidos = resultados(original, destino, filas=[])

    assert (obtenidos["Las filas nuevas son las aprobadas"], obtenidos[RECALCULO]) == ("No aplica", "No aplica")


def test_un_numero_que_cambia_dentro_de_sus_quince_cifras_es_otro_valor(tmp_path):
    original = crear_paquete(tmp_path / "con-numero-largo.xlsx",
                             {HOJA: [('<c r="C5" s="2"><v>40</v></c>', '<c r="C5" s="2"><v>123456789012345</v></c>')]})
    editado = tmp_path / "editado.xlsx"
    insertar_con_edicion_localizada(original, editado, "Movimientos", FILAS_NUEVAS)
    manipular(editado, HOJA, "<v>123456789012345</v>", "<v>123456789012399</v>")

    assert "Las filas existentes conservan su contenido y su orden" in fallidas(original, editado)


def test_evaluar_nota_una_parte_perdida(original, tmp_path):
    destino = tmp_path / "con-biblioteca.xlsx"
    insertar_con_biblioteca(original, destino, "Movimientos", FILAS_NUEVAS)

    evaluacion = evaluar(original, destino, "Movimientos", FILAS_NUEVAS)

    perdida = next(c for c in evaluacion["comprobaciones"] if c[0] == "No se pierde ninguna parte")
    assert perdida[1] == "No pasa" and "xl/metadata.xml" in perdida[2]


def test_la_biblioteca_conserva_el_comentario_y_el_recuento_lo_dice(original, tmp_path):
    destino = tmp_path / "con-biblioteca.xlsx"
    insertar_con_biblioteca(original, destino, "Movimientos", FILAS_NUEVAS)

    evaluacion = evaluar(original, destino, "Movimientos", FILAS_NUEVAS)

    assert evaluacion["recuentos"]["comentarios"] == 1


def test_las_filas_ficticias_siguen_los_tipos_de_la_primera_fila_de_datos(original):
    filas = filas_ficticias(leer_hoja(original, "Movimientos"), cuantas=2)

    assert filas == [
        [47850.0, "FICTICIO NUEVO 1 B", -9.0, "FICTICIO NUEVO 1 D"],
        [47851.0, "FICTICIO NUEVO 2 B", -8.0, "FICTICIO NUEVO 2 D"],
    ]


def test_el_informe_dice_si_cada_metodo_cumple_el_criterio(original, editado, tmp_path):
    con_biblioteca = tmp_path / "con-biblioteca.xlsx"
    insertar_con_biblioteca(original, con_biblioteca, "Movimientos", FILAS_NUEVAS)

    texto = informe(original, "Movimientos", [
        ("Edición localizada", evaluar(original, editado, "Movimientos", FILAS_NUEVAS)),
        ("Biblioteca", evaluar(original, con_biblioteca, "Movimientos", FILAS_NUEVAS)),
    ])

    assert "| Edición localizada | Cumple |" in texto
    assert "| Biblioteca | No cumple |" in texto


def test_el_informe_no_copia_el_contenido_de_las_celdas(original, editado):
    texto = informe(original, "Movimientos",
                    [("Edición localizada", evaluar(original, editado, "Movimientos", FILAS_NUEVAS))])

    assert "COMERCIO FICTICIO" not in texto


def test_el_informe_muestra_cuando_un_metodo_se_niega_a_escribir(original):
    texto = informe(original, "Movimientos",
                    [("Edición localizada", {"rechazo": "La hoja tiene una tabla"})])

    assert "| Edición localizada | Se negó a escribir |" in texto
    assert "- **Edición localizada · se negó a escribir:** La hoja tiene una tabla" in texto


def test_la_comparacion_completa_corre_los_tres_casos_sobre_un_libro(original, tmp_path):
    corrida = subprocess.run(
        [sys.executable, str(Path(__file__).parent / "comparar.py"), str(original),
         "--hoja", "Movimientos", "--salidas", str(tmp_path / "salidas")],
        capture_output=True, text=True, timeout=60)

    assert corrida.returncode == 0, corrida.stderr
    assert "| Biblioteca, sin cambiar nada | No cumple |" in corrida.stdout
    assert "| Biblioteca, con filas nuevas | No cumple |" in corrida.stdout
    assert "| Edición localizada, con filas nuevas | Cumple |" in corrida.stdout
    assert sorted(p.name for p in (tmp_path / "salidas").iterdir()) == [
        "biblioteca-con-filas.xlsx", "biblioteca-sin-cambios.xlsx", "edicion-localizada.xlsx"]


ULTIMOS_DECIMALES = (HOJA, '<c r="C6" s="2"><v>-30</v></c>', '<c r="C6" s="2"><v>-30.000000000000004</v></c>')


def test_un_cambio_en_los_ultimos_decimales_no_cuenta_como_fila_distinta(original, editado):
    manipular(editado, *ULTIMOS_DECIMALES)

    assert "Las filas existentes conservan su contenido y su orden" not in fallidas(original, editado)


def test_un_cambio_en_los_ultimos_decimales_sigue_siendo_un_cambio_que_la_insercion_no_explica(original, editado):
    manipular(editado, *ULTIMOS_DECIMALES)

    assert fallidas(original, editado) == [SOLO_LO_ESPERADO]


def test_un_cambio_en_los_ultimos_decimales_queda_como_observacion(original, editado):
    manipular(editado, *ULTIMOS_DECIMALES)

    evaluacion = evaluar(original, editado, "Movimientos", FILAS_NUEVAS)

    assert evaluacion["observaciones"] == [
        "1 celdas numéricas cambian más allá de la decimoquinta cifra significativa"]


def test_sin_cambios_en_los_decimales_no_hay_observaciones(original, editado):
    assert evaluar(original, editado, "Movimientos", FILAS_NUEVAS)["observaciones"] == []


def test_el_informe_lista_las_observaciones(original, editado):
    manipular(editado, *ULTIMOS_DECIMALES)

    texto = informe(original, "Movimientos",
                    [("Edición localizada", evaluar(original, editado, "Movimientos", FILAS_NUEVAS))])

    assert "- **Edición localizada:** 1 celdas numéricas cambian más allá de la decimoquinta cifra" in texto


def test_el_informe_conserva_las_siglas_de_las_etiquetas(tmp_path):
    libro = crear_paquete(tmp_path / "con-xml.xlsx", partes_extra={"customXml/item1.xml": "<dato/>"})
    destino = tmp_path / "editado.xlsx"
    insertar_con_edicion_localizada(libro, destino, "Movimientos", FILAS_NUEVAS)

    texto = informe(libro, "Movimientos",
                    [("Edición localizada", evaluar(libro, destino, "Movimientos", FILAS_NUEVAS))])

    assert "| Partes de XML personalizado | 1 | 1 |" in texto


# --- Qué libro es evidencia ---------------------------------------------------------------

def propiedades(aplicacion):
    return {"docProps/app.xml": CABECERA + (
        '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
        f"<Application>{aplicacion}</Application><AppVersion>16.0300</AppVersion></Properties>")}


@pytest.mark.parametrize("aplicacion", ["Microsoft Excel", "Microsoft Macintosh Excel"])
def test_un_libro_cuyas_propiedades_nombran_a_excel_cuenta_como_hecho_en_excel(aplicacion, tmp_path):
    libro = crear_paquete(tmp_path / "libro.xlsx", partes_extra=propiedades(aplicacion))

    assert lo_escribio_excel(libro) is True


def test_un_libro_reescrito_por_la_biblioteca_no_cuenta_como_hecho_en_excel(tmp_path):
    libro = crear_paquete(tmp_path / "libro.xlsx", partes_extra=propiedades("Microsoft Excel"))
    reescrito = tmp_path / "reescrito.xlsx"
    load_workbook(libro).save(reescrito)

    assert lo_escribio_excel(reescrito) is False


def test_un_libro_sin_propiedades_no_cuenta_como_hecho_en_excel(original):
    assert lo_escribio_excel(original) is False


def test_lo_que_trae_mira_la_hoja_de_la_prueba(original):
    assert lo_que_trae(original, "Movimientos") == {
        "fórmulas en otras hojas que leen la hoja": True, "formato condicional": True,
        "validaciones de datos": True, "comentarios": True, "filas ocultas": True, "autofiltro": True,
    }


def test_lo_que_trae_no_cuenta_lo_que_esta_en_otra_hoja(original):
    assert lo_que_trae(original, "Resumen") == {
        "fórmulas en otras hojas que leen la hoja": False, "formato condicional": False,
        "validaciones de datos": False, "comentarios": False, "filas ocultas": False, "autofiltro": False,
    }


def test_el_informe_dice_lo_que_trae_el_libro(original, editado):
    texto = informe(original, "Movimientos",
                    [("Edición localizada", evaluar(original, editado, "Movimientos", FILAS_NUEVAS))])

    assert "| Filas ocultas | Sí |" in texto
    assert "- Hecho en Excel, según sus propiedades: no." in texto


def test_el_informe_muestra_las_comprobaciones_que_no_aplican(tmp_path):
    original = crear_paquete(tmp_path / "variante.xlsx",
                             {HOJA: [('<row r="3" spans="1:4" hidden="1"', '<row r="3" spans="1:4"')]})
    editado = tmp_path / "editado.xlsx"
    insertar_con_edicion_localizada(original, editado, "Movimientos", FILAS_NUEVAS)

    texto = informe(original, "Movimientos",
                    [("Edición localizada", evaluar(original, editado, "Movimientos", FILAS_NUEVAS))])

    assert "| Las filas ocultas siguen siendo las mismas filas de datos | No aplica |" in texto
    assert "| Edición localizada | Cumple, con 1 comprobaciones que no aplican |" in texto
