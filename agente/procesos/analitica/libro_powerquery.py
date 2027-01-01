"""Arma un .xlsx con consultas de Power Query adentro, cada una cargada como tabla en su hoja.

Las tablas nacen vacías: los datos solo aparecen cuando Excel actualiza. Formato público: MS-QDEFF y Open XML.
"""

import base64
import io
import re
import struct
import zipfile
from xml.sax.saxutils import escape, quoteattr

NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PAQUETE = "http://schemas.openxmlformats.org/package/2006"
CABEZA = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
TIPO = "application/vnd.openxmlformats-officedocument.spreadsheetml."


def _zip(partes):
    salida = io.BytesIO()
    with zipfile.ZipFile(salida, "w", zipfile.ZIP_DEFLATED) as z:
        for nombre, texto in partes.items():
            z.writestr(nombre, texto)
    return salida.getvalue()


def _bloque(datos):
    return struct.pack("<I", len(datos)) + datos


def _mashup(consultas, cargadas):
    formulas = "section Section1;\r\n" + "".join(f'\r\nshared #"{n}" = {m.strip()};\r\n' for n, m in consultas.items())
    paquete = _zip({
        "Config/Package.xml": '<?xml version="1.0" encoding="utf-8"?><Package xmlns="http://schemas.microsoft.com/DataMashup">'
                              "<Version>2.72.0.0</Version><MinVersion>2.21.0.0</MinVersion><Culture>en-US</Culture></Package>",
        "[Content_Types].xml": f'<?xml version="1.0" encoding="utf-8"?><Types xmlns="{PAQUETE}/content-types">'
                               '<Default Extension="xml" ContentType="text/xml"/>'
                               '<Default Extension="m" ContentType="application/x-ms-m"/></Types>',
        "Formulas/Section1.m": formulas})
    permisos = ('<?xml version="1.0" encoding="utf-8"?><PermissionList xmlns:xsd="http://www.w3.org/2001/XMLSchema" '
                'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><CanEvaluateFuturePackages>false'
                "</CanEvaluateFuturePackages><FirewallEnabled>true</FirewallEnabled></PermissionList>")
    items = "<Item><ItemLocation><ItemType>AllFormulas</ItemType><ItemPath /></ItemLocation><StableEntries /></Item>"
    for nombre in consultas:
        carga = nombre in cargadas
        entradas = {"IsPrivate": "l0", "FillEnabled": f"l{int(carga)}", "FillObjectType": "sTable" if carga else "sConnectionOnly",
                    "FillToDataModelEnabled": "l0"}
        if carga:
            entradas["FillTarget"] = f"s{cargadas[nombre]}"
        items += (f"<Item><ItemLocation><ItemType>Formula</ItemType><ItemPath>Section1/{nombre}</ItemPath></ItemLocation>"
                  "<StableEntries>" + "".join(f'<Entry Type="{k}" Value="{v}" />' for k, v in entradas.items())
                  + "</StableEntries></Item>")
    metadatos = ('<?xml version="1.0" encoding="utf-8"?><LocalPackageMetadataFile '
                 'xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
                 f"<Items>{items}</Items></LocalPackageMetadataFile>").encode()
    metadatos = struct.pack("<I", 0) + _bloque(metadatos) + _bloque(b"")
    binario = struct.pack("<I", 0) + _bloque(paquete) + _bloque(permisos.encode()) + _bloque(metadatos) + _bloque(b"")
    return ('<?xml version="1.0" encoding="utf-16"?><DataMashup xmlns="http://schemas.microsoft.com/DataMashup">'
            + base64.b64encode(binario).decode() + "</DataMashup>").encode("utf-16")


def _rels(*relaciones):
    return (f'{CABEZA}<Relationships xmlns="{PAQUETE}/relationships">'
            + "".join(f'<Relationship Id="rId{i}" Type="{REL}/{tipo}" Target="{destino}"/>'
                      for i, (tipo, destino) in enumerate(relaciones, 1)) + "</Relationships>")


def crear(consultas, hojas):
    """`consultas`: nombre → M. `hojas`: (hoja, consulta, columnas); las demás quedan solo como conexión."""
    n = len(hojas)
    tablas = {consulta: f"Tabla{i}" for i, (_, consulta, _) in enumerate(hojas, 1)}
    partes, tipos, conexiones, nombres = {}, "", "", ""
    for i, (hoja, consulta, columnas) in enumerate(hojas, 1):
        rango, ultima = f"A1:{chr(64 + len(columnas))}2", chr(64 + len(columnas))
        celdas = "".join(f'<c r="{chr(64 + k)}1" t="inlineStr"><is><t>{escape(c)}</t></is></c>'
                         for k, c in enumerate(columnas, 1))
        partes[f"xl/worksheets/sheet{i}.xml"] = (
            f'{CABEZA}<worksheet xmlns="{NS}" xmlns:r="{REL}"><dimension ref="{rango}"/>'
            f'<cols><col min="1" max="{len(columnas)}" width="26" customWidth="1"/></cols>'
            f'<sheetData><row r="1">{celdas}</row><row r="2"/></sheetData>'
            '<tableParts count="1"><tablePart r:id="rId1"/></tableParts></worksheet>')
        partes[f"xl/worksheets/_rels/sheet{i}.xml.rels"] = _rels(("table", f"../tables/table{i}.xml"))
        partes[f"xl/tables/table{i}.xml"] = (
            f'{CABEZA}<table xmlns="{NS}" id="{i}" name="Tabla{i}" displayName="Tabla{i}" ref="{rango}" '
            f'tableType="queryTable" totalsRowShown="0"><autoFilter ref="{rango}"/><tableColumns count="{len(columnas)}">'
            + "".join(f'<tableColumn id="{k}" uniqueName="{k}" name={quoteattr(c)} queryTableFieldId="{k}"/>'
                      for k, c in enumerate(columnas, 1))
            + '</tableColumns><tableStyleInfo name="TableStyleMedium2" showFirstColumn="0" showLastColumn="0" '
              'showRowStripes="1" showColumnStripes="0"/></table>')
        partes[f"xl/tables/_rels/table{i}.xml.rels"] = _rels(("queryTable", f"../queryTables/queryTable{i}.xml"))
        partes[f"xl/queryTables/queryTable{i}.xml"] = (
            f'{CABEZA}<queryTable xmlns="{NS}" name="ExternalData_{i}" connectionId="{i}" autoFormatId="16" '
            'applyNumberFormats="0" applyBorderFormats="0" applyFontFormats="0" applyPatternFormats="0" '
            f'applyAlignmentFormats="0" applyWidthHeightFormats="0"><queryTableRefresh nextId="{len(columnas) + 1}">'
            f'<queryTableFields count="{len(columnas)}">'
            + "".join(f'<queryTableField id="{k}" name={quoteattr(c)} tableColumnId="{k}"/>'
                      for k, c in enumerate(columnas, 1)) + "</queryTableFields></queryTableRefresh></queryTable>")
        nombres += (f'<definedName name="ExternalData_{i}" localSheetId="{i - 1}" hidden="1">'
                    f"'{escape(hoja)}'!$A$1:${ultima}$2</definedName>")
        proveedor = quoteattr(f'Provider=Microsoft.Mashup.OleDb.1;Data Source=$Workbook$;Location={consulta};'
                              'Extended Properties=""')
        conexiones += (f'<connection id="{i}" keepAlive="1" name={quoteattr("Query - " + consulta)} type="5" '
                       f'refreshedVersion="0" background="1"><dbPr connection={proveedor} '
                       f'command={quoteattr(f"SELECT * FROM [{consulta}]")}/></connection>')
        for ruta, tipo in ((f"worksheets/sheet{i}", "worksheet"), (f"tables/table{i}", "table"),
                           (f"queryTables/queryTable{i}", "queryTable")):
            tipos += f'<Override PartName="/xl/{ruta}.xml" ContentType="{TIPO}{tipo}+xml"/>'
    partes["xl/connections.xml"] = f'{CABEZA}<connections xmlns="{NS}">{conexiones}</connections>'
    partes["xl/styles.xml"] = (
        f'{CABEZA}<styleSheet xmlns="{NS}"><fonts count="1"><font><sz val="11"/><name val="Calibri"/></font></fonts>'
        '<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
        '</fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>'
        '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
        '<cellXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/></cellXfs>'
        '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>')
    partes["xl/workbook.xml"] = (
        f'{CABEZA}<workbook xmlns="{NS}" xmlns:r="{REL}"><sheets>'
        + "".join(f'<sheet name={quoteattr(h)} sheetId="{i}" r:id="rId{i}"/>' for i, (h, _, _) in enumerate(hojas, 1))
        + f"</sheets><definedNames>{nombres}</definedNames></workbook>")
    partes["xl/_rels/workbook.xml.rels"] = _rels(
        *[("worksheet", f"worksheets/sheet{i}.xml") for i in range(1, n + 1)], ("styles", "styles.xml"),
        ("connections", "connections.xml"), ("customXml", "../customXml/item1.xml"))
    partes["customXml/item1.xml"] = _mashup(consultas, tablas)
    partes["customXml/itemProps1.xml"] = (
        '<?xml version="1.0" encoding="UTF-8" standalone="no"?><ds:datastoreItem '
        'ds:itemID="{5B0F6F0E-3B52-4C0B-9C55-7D1D6A0C1E11}" '
        'xmlns:ds="http://schemas.openxmlformats.org/officeDocument/2006/customXml"><ds:schemaRefs>'
        '<ds:schemaRef ds:uri="http://schemas.microsoft.com/DataMashup"/></ds:schemaRefs></ds:datastoreItem>')
    partes["customXml/_rels/item1.xml.rels"] = _rels(("customXmlProps", "itemProps1.xml"))
    partes["_rels/.rels"] = _rels(("officeDocument", "xl/workbook.xml"))
    inicio = {"[Content_Types].xml": (
        f'{CABEZA}<Types xmlns="{PAQUETE}/content-types"><Default Extension="rels" '
        f'ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        f'<Default Extension="xml" ContentType="application/xml"/>'
        f'<Override PartName="/xl/workbook.xml" ContentType="{TIPO}sheet.main+xml"/>'
        f'<Override PartName="/xl/styles.xml" ContentType="{TIPO}styles+xml"/>'
        f'<Override PartName="/xl/connections.xml" ContentType="{TIPO}connections+xml"/>'
        '<Override PartName="/customXml/itemProps1.xml" '
        f'ContentType="application/vnd.openxmlformats-officedocument.customXmlProperties+xml"/>{tipos}</Types>')}
    return _zip(inicio | partes)


def formulas(ruta):
    """El texto M que quedó dentro del libro."""
    with zipfile.ZipFile(ruta) as z:
        texto = z.read("customXml/item1.xml").decode("utf-16")
    binario = base64.b64decode(re.search(r">([A-Za-z0-9+/=]+)</DataMashup>", texto).group(1))
    largo = struct.unpack_from("<I", binario, 4)[0]
    with zipfile.ZipFile(io.BytesIO(binario[8:8 + largo])) as z:
        return z.read("Formulas/Section1.m").decode()
