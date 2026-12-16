"""Paquete .xlsx mínimo, escrito parte por parte a mano, para probar las herramientas.

No sirve como evidencia de la prueba: solo comprueba que el inventario y los
escritores hacen lo que dicen. La evidencia sale del libro creado en Excel.
"""

import zipfile

PRINCIPAL = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_DOC = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL_PAQ = "http://schemas.openxmlformats.org/package/2006/relationships"
CABECERA = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'

TEXTOS = ["Fecha", "Descripción", "Importe", "Categoría",
          "COMERCIO FICTICIO UNO", "COMERCIO FICTICIO DOS", "COMERCIO FICTICIO TRES",
          "ABONO FICTICIO", "Categoría de prueba A", "Categoría de prueba B"]

HOJA_MOVIMIENTOS = CABECERA + f"""<worksheet xmlns="{PRINCIPAL}" xmlns:r="{REL_DOC}" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" mc:Ignorable="x14ac" xmlns:x14ac="http://schemas.microsoft.com/office/spreadsheetml/2009/9/ac"><dimension ref="A1:D5"/><sheetViews><sheetView workbookViewId="0"/></sheetViews><sheetFormatPr defaultRowHeight="15" x14ac:dyDescent="0.25"/><sheetData><row r="1" spans="1:4" x14ac:dyDescent="0.25"><c r="A1" t="s"><v>0</v></c><c r="B1" t="s"><v>1</v></c><c r="C1" t="s"><v>2</v></c><c r="D1" t="s"><v>3</v></c></row><row r="2" spans="1:4" x14ac:dyDescent="0.25"><c r="A2" s="1"><v>47849</v></c><c r="B2" t="s"><v>4</v></c><c r="C2" s="2"><v>-10</v></c><c r="D2" t="s"><v>8</v></c></row><row r="3" spans="1:4" hidden="1" x14ac:dyDescent="0.25"><c r="A3" s="1"><v>47850</v></c><c r="B3" t="s"><v>5</v></c><c r="C3" s="2"><v>-20</v></c><c r="D3" t="s"><v>9</v></c></row><row r="4" spans="1:4" x14ac:dyDescent="0.25"><c r="A4" s="1"><v>47851</v></c><c r="B4" t="s"><v>6</v></c><c r="C4" s="2"><v>-30</v></c><c r="D4" t="s"><v>8</v></c></row><row r="5" spans="1:4" x14ac:dyDescent="0.25"><c r="A5" s="1"><v>47852</v></c><c r="B5" t="s"><v>7</v></c><c r="C5" s="2"><v>40</v></c><c r="D5" t="s"><v>9</v></c></row></sheetData><autoFilter ref="A1:D5"/><conditionalFormatting sqref="A2:D5"><cfRule type="expression" dxfId="0" priority="1"><formula>$D2=""</formula></cfRule></conditionalFormatting><dataValidations count="1"><dataValidation type="list" allowBlank="1" showInputMessage="1" showErrorMessage="1" sqref="D2:D5"><formula1>"Categoría de prueba A,Categoría de prueba B"</formula1></dataValidation></dataValidations><pageMargins left="0.7" right="0.7" top="0.75" bottom="0.75" header="0.3" footer="0.3"/><legacyDrawing r:id="rId2"/></worksheet>"""

HOJA_RESUMEN = CABECERA + f"""<worksheet xmlns="{PRINCIPAL}"><dimension ref="A1:A2"/><sheetData><row r="1"><c r="A1"><f>SUM(Movimientos!C:C)</f><v>-20</v></c></row><row r="2"><c r="A2"><f>COUNTA(Movimientos!B:B)-1</f><v>4</v></c></row></sheetData></worksheet>"""

COMENTARIOS = CABECERA + f"""<comments xmlns="{PRINCIPAL}"><authors><author>Persona ficticia</author></authors><commentList><comment ref="B4" authorId="0"><text><r><t>Nota ficticia</t></r></text></comment></commentList></comments>"""

VML = """<xml xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:x="urn:schemas-microsoft-com:office:excel"><o:shapelayout v:ext="edit"><o:idmap v:ext="edit" data="1"/></o:shapelayout><v:shapetype id="_x0000_t202" coordsize="21600,21600" o:spt="202" path="m,l,21600r21600,l21600,xe"><v:stroke joinstyle="miter"/><v:path gradientshapeok="t" o:connecttype="rect"/></v:shapetype><v:shape id="_x0000_s1025" type="#_x0000_t202" style="position:absolute;margin-left:80pt;margin-top:5pt;width:108pt;height:59pt;z-index:1;visibility:hidden" fillcolor="#ffffe1" o:insetmode="auto"><v:fill color2="#ffffe1"/><v:shadow on="t" color="black" obscured="t"/><v:path o:connecttype="none"/><v:textbox style="mso-direction-alt:auto"><div style="text-align:left"/></v:textbox><x:ClientData ObjectType="Note"><x:MoveWithCells/><x:SizeWithCells/><x:Anchor>2, 15, 3, 2, 4, 31, 7, 1</x:Anchor><x:AutoFill>False</x:AutoFill><x:Row>3</x:Row><x:Column>1</x:Column></x:ClientData></v:shape></xml>"""

METADATOS = CABECERA + f"""<metadata xmlns="{PRINCIPAL}"><metadataTypes count="1"><metadataType name="XLDAPR" minSupportedVersion="120000" copy="1" pasteAll="1" pasteValues="1" merge="1" splitFirst="1" rowColShift="1" clearFormats="1" clearComments="1" assign="1" coerce="1" cellMeta="1"/></metadataTypes></metadata>"""

ESTILOS = CABECERA + f"""<styleSheet xmlns="{PRINCIPAL}"><fonts count="1"><font><sz val="11"/><name val="Calibri"/></font></fonts><fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FFFFC000"/></patternFill></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="3"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="14" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/><xf numFmtId="4" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1"/></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles><dxfs count="1"><dxf><fill><patternFill><bgColor rgb="FFFFC000"/></patternFill></fill></dxf></dxfs></styleSheet>"""

LIBRO = CABECERA + f"""<workbook xmlns="{PRINCIPAL}" xmlns:r="{REL_DOC}"><sheets><sheet name="Movimientos" sheetId="1" r:id="rId1"/><sheet name="Resumen" sheetId="2" r:id="rId2"/></sheets><definedNames><definedName name="_xlnm._FilterDatabase" localSheetId="0" hidden="1">Movimientos!$A$1:$D$5</definedName></definedNames><calcPr calcId="191029"/></workbook>"""


def _relaciones(*pares):
    filas = "".join(f'<Relationship Id="{i}" Type="{tipo}" Target="{destino}"/>'
                    for i, tipo, destino in pares)
    return CABECERA + f'<Relationships xmlns="{REL_PAQ}">{filas}</Relationships>'


def _textos_compartidos():
    elementos = "".join(f"<si><t>{texto}</t></si>" for texto in TEXTOS)
    return CABECERA + (f'<sst xmlns="{PRINCIPAL}" count="{len(TEXTOS)}" '
                       f'uniqueCount="{len(TEXTOS)}">{elementos}</sst>')


def partes_del_paquete():
    """Devuelve las partes del paquete, en orden, como texto."""
    oficina = "application/vnd.openxmlformats-officedocument"
    tipos = CABECERA + f"""<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="vml" ContentType="{oficina}.vmlDrawing"/><Override PartName="/xl/workbook.xml" ContentType="{oficina}.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="{oficina}.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet2.xml" ContentType="{oficina}.spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="{oficina}.spreadsheetml.styles+xml"/><Override PartName="/xl/sharedStrings.xml" ContentType="{oficina}.spreadsheetml.sharedStrings+xml"/><Override PartName="/xl/comments1.xml" ContentType="{oficina}.spreadsheetml.comments+xml"/><Override PartName="/xl/metadata.xml" ContentType="{oficina}.spreadsheetml.sheetMetadata+xml"/></Types>"""
    return {
        "[Content_Types].xml": tipos,
        "_rels/.rels": _relaciones(("rId1", f"{REL_DOC}/officeDocument", "xl/workbook.xml")),
        "xl/workbook.xml": LIBRO,
        "xl/_rels/workbook.xml.rels": _relaciones(
            ("rId1", f"{REL_DOC}/worksheet", "worksheets/sheet1.xml"),
            ("rId2", f"{REL_DOC}/worksheet", "worksheets/sheet2.xml"),
            ("rId3", f"{REL_DOC}/styles", "styles.xml"),
            ("rId4", f"{REL_DOC}/sharedStrings", "sharedStrings.xml"),
            ("rId5", f"{REL_DOC}/sheetMetadata", "metadata.xml"),
        ),
        "xl/worksheets/sheet1.xml": HOJA_MOVIMIENTOS,
        "xl/worksheets/_rels/sheet1.xml.rels": _relaciones(
            ("rId1", f"{REL_DOC}/comments", "../comments1.xml"),
            ("rId2", f"{REL_DOC}/vmlDrawing", "../drawings/vmlDrawing1.vml"),
        ),
        "xl/worksheets/sheet2.xml": HOJA_RESUMEN,
        "xl/comments1.xml": COMENTARIOS,
        "xl/drawings/vmlDrawing1.vml": VML,
        "xl/sharedStrings.xml": _textos_compartidos(),
        "xl/styles.xml": ESTILOS,
        "xl/metadata.xml": METADATOS,
    }


def crear_paquete(ruta, cambios=None, partes_extra=None):
    """Escribe el paquete en `ruta`. `cambios` reemplaza texto dentro de una parte:
    {"xl/worksheets/sheet1.xml": [("viejo", "nuevo"), ...]}. `partes_extra` agrega partes."""
    contenido = {**partes_del_paquete(), **(partes_extra or {})}
    for parte, reemplazos in (cambios or {}).items():
        for viejo, nuevo in reemplazos:
            assert contenido[parte].count(viejo) == 1, f"«{viejo}» no aparece una vez en {parte}"
            contenido[parte] = contenido[parte].replace(viejo, nuevo)
    with zipfile.ZipFile(ruta, "w", zipfile.ZIP_DEFLATED) as paquete:
        for nombre, texto in contenido.items():
            paquete.writestr(nombre, texto.encode("utf-8"))
    return ruta
