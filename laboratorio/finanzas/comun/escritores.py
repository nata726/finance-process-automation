"""Dos formas de insertar filas nuevas en un libro .xlsx.

- Con la biblioteca: abre el libro completo y lo vuelve a guardar completo.
- Con edición localizada: cambia solo las partes del paquete que dependen de las
  filas de la hoja, y copia el resto tal cual.

Las filas nuevas entran debajo del encabezado y desplazan las existentes. Es una
sonda de viabilidad con datos ficticios: la edición localizada solo escribe si
conoce todo lo que hay en la hoja. Ante cualquier otra cosa se niega.
"""

import copy
import html
import math
import re
import zipfile
from pathlib import Path

from lxml import etree
from openpyxl import load_workbook

from inventario import PRINCIPAL, localizar_hoja, parte_relacionada

FILA_DE_INSERCION = 2
FILA_MAXIMA = 1048576

# Lo que la edición conoce de una hoja. Todo lo demás hace que se niegue a escribir.
HIJOS_SIN_FILAS = {"sheetPr", "sheetFormatPr", "cols", "printOptions", "pageMargins", "pageSetup",
                   "headerFooter", "phoneticPr", "legacyDrawing"}
HIJOS_QUE_SE_EDITAN = {"dimension", "sheetData", "autoFilter", "conditionalFormatting",
                       "dataValidations", "extLst"}
HIJOS_QUE_SE_REVISAN = {"sheetViews", "mergeCells", "hyperlinks", "tableParts", "drawing"}
# La vista se deja como está: el panel inmovilizado y la selección no dependen de los datos.
VISTA_ADMITIDA = {"sheetView", "pane", "selection"}
FILTRO_ADMITIDO = {"filterColumn", "filters", "filter", "customFilters", "customFilter",
                   "dateGroupItem", "top10", "dynamicFilter", "colorFilter", "iconFilter"}
EXTENSIONES_ADMITIDAS = {"conditionalFormattings", "dataValidations", "id"}

_CELDA = re.compile(r"(\$?)([A-Z]{1,3})(\$?)(\d+)")
_COLUMNAS_COMPLETAS = re.compile(r"\$?[A-Z]{1,3}:\$?[A-Z]{1,3}")
_HOJA_CITADA = r"'(?:[^']|'')+'"
_HOJA_SIN_CITAR = r"[^\W\d][\w.]*"
# Una mención de una hoja, o de un rango de hojas, y si lo que sigue son columnas completas.
_MENCION_DE_HOJA = re.compile(
    rf"({_HOJA_CITADA}|{_HOJA_SIN_CITAR}(?::{_HOJA_SIN_CITAR})?)!(\$?[A-Z]{{1,3}}:\$?[A-Z]{{1,3}}(?![\w$]))?")
_REFERENCIA_CON_HOJA = re.compile(
    rf"(?:{_HOJA_CITADA}|{_HOJA_SIN_CITAR})!\$?[A-Z]{{1,3}}(?:\$?\d+)?(?::\$?[A-Z]{{1,3}}(?:\$?\d+)?)?")
_FILA_FIJA = re.compile(r"\$?[A-Z]{1,3}\$(\d+)")
_NOTA_VML = re.compile(r"(<x:ClientData ObjectType=\"Note\">)(.*?)(</x:ClientData>)", re.S)


class EstructuraNoAdmitida(Exception):
    """La hoja tiene algo que esta edición no sabe desplazar. No se escribe nada."""


# --- Con la biblioteca -----------------------------------------------------------------

def ida_y_vuelta_con_biblioteca(origen, destino):
    """Abre el libro y lo guarda sin cambiar nada."""
    load_workbook(origen).save(destino)


def insertar_con_biblioteca(origen, destino, hoja, filas):
    libro = load_workbook(origen)
    pestaña = libro[hoja]
    pestaña.insert_rows(FILA_DE_INSERCION, amount=len(filas))
    for i, fila in enumerate(filas):
        for j, valor in enumerate(fila):
            pestaña.cell(row=FILA_DE_INSERCION + i, column=j + 1, value=valor)
    libro.save(destino)


# --- Referencias ----------------------------------------------------------------------

def _q(local):
    return f"{{{PRINCIPAL}}}{local}"


def _local(elemento):
    return etree.QName(elemento).localname


def _desplazar_celda(referencia, cuantas):
    coincide = _CELDA.fullmatch(referencia)
    if not coincide:
        raise EstructuraNoAdmitida(f"referencia que no se reconoce: {referencia}")
    fila = int(coincide[4])
    if fila >= FILA_DE_INSERCION:
        fila += cuantas
    if fila > FILA_MAXIMA:
        raise EstructuraNoAdmitida("no caben más filas en la hoja")
    return f"{coincide[1]}{coincide[2]}{coincide[3]}{fila}"


def _extremos(rango):
    """Los dos extremos de un rango de celdas; una sola celda es un rango de una celda."""
    extremos = [_CELDA.fullmatch(extremo) for extremo in rango.split(":")]
    if len(extremos) > 2 or not all(extremos):
        raise EstructuraNoAdmitida(f"referencia que no se reconoce: {rango}")
    return extremos[0], extremos[-1]


def _ampliar_rango(rango, cuantas):
    """Lleva un rango a su lugar después de insertar las filas.

    Si empieza por debajo de la fila de inserción, se desplaza entero. Si empieza
    en ella o por encima, conserva su inicio y crece para cubrir las filas nuevas.
    Un rango que llega al final de la hoja ya las cubre.
    """
    if _COLUMNAS_COMPLETAS.fullmatch(rango):
        return rango
    inicio, fin = _extremos(rango)
    primera, ultima = int(inicio[4]), int(fin[4])
    if primera > FILA_DE_INSERCION:
        primera += cuantas
    if FILA_DE_INSERCION <= ultima < FILA_MAXIMA:
        ultima += cuantas
    if ultima > FILA_MAXIMA:
        raise EstructuraNoAdmitida("no caben más filas en la hoja")
    desde = f"{inicio[1]}{inicio[2]}{inicio[3]}{primera}"
    hasta = f"{fin[1]}{fin[2]}{fin[3]}{ultima}"
    return desde if desde == hasta else f"{desde}:{hasta}"


def _ampliar_rangos(rangos, cuantas):
    return " ".join(_ampliar_rango(rango, cuantas) for rango in rangos.split())


def _toca_filas_desplazadas(rangos):
    return any(int(fila) >= FILA_DE_INSERCION
               for rango in rangos.split() for _, _, _, fila in _CELDA.findall(rango))


def _hojas_de(mencion):
    """Nombres de hoja de una mención: Hoja, 'Mi hoja' o un rango de hojas Primera:Última."""
    if mencion.startswith("'"):
        mencion = mencion[1:-1].replace("''", "'")
    return mencion.split(":")  # los dos puntos no pueden formar parte del nombre de una hoja


def _menciones(texto, hoja):
    """Cómo se nombra la hoja en un texto: {"filas"} si apunta a algo que no son columnas
    completas, {"rango de hojas"} si hay una referencia que abarca varias hojas."""
    encontradas = set()
    for coincide in _MENCION_DE_HOJA.finditer(texto):
        hojas = _hojas_de(coincide[1])
        if len(hojas) > 1:
            encontradas.add("rango de hojas")
        elif hojas[0] == hoja and coincide[2] is None:
            encontradas.add("filas")
    return encontradas


def _columna(indice):
    letras = ""
    indice += 1
    while indice:
        indice, resto = divmod(indice - 1, 26)
        letras = chr(65 + resto) + letras
    return letras


# --- Revisión previa: fallo cerrado -----------------------------------------------------

def _rangos_de_reglas(raiz):
    """Los rangos a los que se aplican el formato condicional y las validaciones."""
    for elemento in raiz.iter():
        if not isinstance(elemento.tag, str):
            continue
        local = _local(elemento)
        if local in ("conditionalFormatting", "dataValidation") and elemento.get("sqref"):
            yield from elemento.get("sqref").split()
        elif local == "sqref" and elemento.text:
            yield from elemento.text.split()


def _motivos_de_la_hoja(raiz, hoja, cuantas):
    motivos = []
    for hijo in raiz:
        if not isinstance(hijo.tag, str):
            continue
        local = _local(hijo)
        if local not in HIJOS_SIN_FILAS | HIJOS_QUE_SE_EDITAN | HIJOS_QUE_SE_REVISAN:
            motivos.append(f"un elemento que no se sabe desplazar ({local})")
    for padre, admitidos in (("sheetViews", VISTA_ADMITIDA), ("autoFilter", FILTRO_ADMITIDO)):
        for contenedor in raiz.findall(_q(padre)):
            motivos += [f"un elemento que no se sabe desplazar ({_local(e)})"
                        for e in contenedor.iterdescendants() if isinstance(e.tag, str)
                        and _local(e) not in admitidos]

    filas = [int(fila.get("r")) for fila in raiz.iter(_q("row"))]
    if not any(numero >= FILA_DE_INSERCION for numero in filas):
        motivos.append("la hoja no tiene filas de datos")
    elif max(filas) + cuantas > FILA_MAXIMA:
        motivos.append("no caben más filas en la hoja")
    if raiz.find(f".//{_q('sheetData')}//{_q('f')}") is not None:
        motivos.append("fórmulas en la hoja")
    for local, motivo in (("tableParts", "una tabla"), ("drawing", "dibujos anclados")):
        if raiz.find(_q(local)) is not None:
            motivos.append(motivo)
    for local, atributo, motivo in (("mergeCell", "ref", "celdas combinadas"),
                                    ("hyperlink", "ref", "hipervínculos")):
        if any(_toca_filas_desplazadas(e.get(atributo)) for e in raiz.iter(_q(local))):
            motivos.append(motivo)
    for extension in raiz.iter(_q("ext")):
        if any(_local(hijo) not in EXTENSIONES_ADMITIDAS for hijo in extension):
            motivos.append("una extensión que no se sabe desplazar")
            break
    # Una regla que empieza más abajo se desplazaría, y su fórmula tendría que desplazarse con ella.
    if any(not _COLUMNAS_COMPLETAS.fullmatch(rango) and int(_extremos(rango)[0][4]) > FILA_DE_INSERCION
           for rango in _rangos_de_reglas(raiz)):
        motivos.append("una regla o validación que no empieza en la primera fila de datos")
    for elemento in raiz.iter():
        if isinstance(elemento.tag, str) and _local(elemento) in ("formula", "formula1", "formula2", "f"):
            texto = elemento.text or ""
            fijas = [int(fila) for fila in _FILA_FIJA.findall(_REFERENCIA_CON_HOJA.sub("", texto))]
            if _menciones(texto, hoja) or any(fila >= FILA_DE_INSERCION for fila in fijas):
                motivos.append("una regla que apunta a una fila fija")
                break
    return motivos


def _motivos_de_otras_partes(paquete, hoja, parte_hoja, libro):
    """Busca, fuera de la hoja, lo que apunta a filas concretas de ella.

    Desde fuera solo se admite leer la hoja por columnas completas.
    """
    motivos = []
    for nombre in paquete.namelist():
        if nombre in (parte_hoja, "xl/workbook.xml") or not nombre.endswith((".xml", ".vml")):
            continue
        texto = html.unescape(paquete.read(nombre).decode("utf-8", "replace"))
        menciones = _menciones(texto, hoja)
        if "filas" in menciones or (nombre.startswith("xl/pivotCache/") and f'sheet="{hoja}"' in texto):
            motivos.append(f"otra parte apunta a filas concretas de la hoja ({nombre})")
        if "rango de hojas" in menciones:
            motivos.append(f"una referencia a un rango de hojas ({nombre})")
    for nombre_definido in libro.iter(_q("definedName")):
        if nombre_definido.get("name") == "_xlnm._FilterDatabase":
            continue
        menciones = _menciones(nombre_definido.text or "", hoja)
        if "filas" in menciones:
            motivos.append("un nombre definido apunta a filas concretas de la hoja "
                           f"({nombre_definido.get('name')})")
        if "rango de hojas" in menciones:
            motivos.append(f"una referencia a un rango de hojas ({nombre_definido.get('name')})")
    return motivos


def _revisar_valores(filas):
    """Solo se escriben textos y números finitos; lo demás no tiene una forma segura de escribirse."""
    for fila in filas:
        for valor in fila:
            if valor is None or isinstance(valor, str):
                continue
            if (isinstance(valor, bool) or not isinstance(valor, (int, float))
                    or (isinstance(valor, float) and not math.isfinite(valor))):
                raise ValueError(f"valor que no se sabe escribir: {type(valor).__name__}")


# --- Edición de cada parte ------------------------------------------------------------

def _serializar(raiz):
    return etree.tostring(raiz, xml_declaration=True, encoding="UTF-8", standalone=True)


def _celda_nueva(referencia, valor, estilo):
    celda = etree.Element(_q("c"), r=referencia)
    if estilo is not None:
        celda.set("s", estilo)
    if isinstance(valor, str):
        celda.set("t", "inlineStr")
        texto = etree.SubElement(etree.SubElement(celda, _q("is")), _q("t"))
        texto.text = valor
        if valor != valor.strip():
            texto.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    elif valor is not None:
        etree.SubElement(celda, _q("v")).text = repr(valor)
    return celda


def _vestidor(estilos):
    """Da el estilo de una celda nueva: el de su columna, con el relleno pedido o sin ninguno.

    Solo agrega al final: los estilos que ya existían conservan su contenido y su número.
    """
    rellenos, formatos = estilos.find(_q("fills")), estilos.find(_q("cellXfs"))
    hechos = {}

    def agregar(lista, elemento):
        lista.append(elemento)
        lista.set("count", str(len(lista)))
        return str(len(lista) - 1)

    def vestir(estilo, color):
        if (estilo, color) not in hechos:
            base = formatos[int(estilo or 0)]
            if color is None and base.get("fillId", "0") == "0":
                return estilo
            nuevo = copy.deepcopy(base)
            if color is None:
                nuevo.set("fillId", "0")
            else:
                if color not in hechos:
                    relleno = etree.Element(_q("fill"))
                    patron = etree.SubElement(relleno, _q("patternFill"), patternType="solid")
                    etree.SubElement(patron, _q("fgColor"), rgb=f"FF{color}")
                    etree.SubElement(patron, _q("bgColor"), indexed="64")
                    hechos[color] = agregar(rellenos, relleno)
                nuevo.set("fillId", hechos[color])
                nuevo.set("applyFill", "1")
            hechos[estilo, color] = agregar(formatos, nuevo)
        return hechos[estilo, color]
    return vestir


def _editar_hoja(raiz, filas, rellenos=None, vestir=None):
    cuantas = len(filas)
    datos = raiz.find(_q("sheetData"))
    desplazadas = [fila for fila in datos if int(fila.get("r")) >= FILA_DE_INSERCION]
    visibles = [fila for fila in desplazadas if fila.get("hidden") not in ("1", "true")]
    referencia = (visibles or desplazadas or [None])[0]
    estilos, atributos = {}, {}
    if referencia is not None:
        estilos = {re.match(r"[A-Z]+", c.get("r")).group(): c.get("s") for c in referencia.iter(_q("c"))}
        atributos = {clave: valor for clave, valor in referencia.attrib.items()
                     if clave not in ("r", "hidden")}

    for fila in desplazadas:
        numero = int(fila.get("r")) + cuantas
        fila.set("r", str(numero))
        for celda in fila.iter(_q("c")):
            celda.set("r", re.sub(r"\d+$", str(numero), celda.get("r")))

    posicion = datos.index(desplazadas[0]) if desplazadas else len(datos)
    for i, valores in enumerate(filas):
        numero = FILA_DE_INSERCION + i
        fila = etree.Element(_q("row"), r=str(numero))
        for clave, valor in atributos.items():
            fila.set(clave, valor)
        for j, valor in enumerate(valores):
            columna = _columna(j)
            estilo = estilos.get(columna)
            if vestir:
                estilo = vestir(estilo, rellenos[i].get(columna))
            if valor is not None or estilo is not None:
                fila.append(_celda_nueva(f"{columna}{numero}", valor, estilo))
        datos.insert(posicion + i, fila)

    for elemento in raiz.iter():
        if not isinstance(elemento.tag, str):
            continue
        local = _local(elemento)
        if local in ("dimension", "autoFilter") and elemento.get("ref"):
            elemento.set("ref", _ampliar_rango(elemento.get("ref"), cuantas))
        elif local in ("conditionalFormatting", "dataValidation") and elemento.get("sqref"):
            elemento.set("sqref", _ampliar_rangos(elemento.get("sqref"), cuantas))
        elif local == "sqref" and elemento.text:
            elemento.text = _ampliar_rangos(elemento.text, cuantas)


def _editar_libro(libro, posicion, cuantas):
    for nombre_definido in libro.iter(_q("definedName")):
        if (nombre_definido.get("name") == "_xlnm._FilterDatabase"
                and nombre_definido.get("localSheetId") == str(posicion)):
            prefijo, rango = nombre_definido.text.rsplit("!", 1)
            nombre_definido.text = f"{prefijo}!{_ampliar_rango(rango, cuantas)}"
    calculo = libro.find(_q("calcPr"))
    if calculo is None:
        calculo = etree.Element(_q("calcPr"))
        anteriores = [e for e in libro if _local(e) in (
            "fileVersion", "fileSharing", "workbookPr", "workbookProtection", "bookViews",
            "sheets", "functionGroups", "externalReferences", "definedNames")]
        libro.insert(libro.index(anteriores[-1]) + 1, calculo)
    calculo.set("fullCalcOnLoad", "1")


def _desplazar_referencias(xml, local, cuantas):
    raiz = etree.fromstring(xml)
    total = 0
    for elemento in raiz.iter():
        if isinstance(elemento.tag, str) and _local(elemento) == local:
            elemento.set("ref", _desplazar_celda(elemento.get("ref"), cuantas))
            total += 1
    return _serializar(raiz), total


def _desplazar_notas_vml(texto, cuantas):
    """Mueve cada nota con su celda: la fila de la nota y las dos filas de su ancla.

    Devuelve el texto, cuántas notas hay y cuántos objetos anclados que no son notas.
    """
    notas = 0

    def nota(coincide):
        nonlocal notas
        notas += 1
        cuerpo = coincide[2]
        fila = re.search(r"<x:Row>(\d+)</x:Row>", cuerpo)
        if fila is None or int(fila[1]) < FILA_DE_INSERCION - 1:  # en el VML las filas cuentan desde 0
            return coincide[0]
        cuerpo = cuerpo.replace(fila[0], f"<x:Row>{int(fila[1]) + cuantas}</x:Row>")
        ancla = re.search(r"<x:Anchor>(.*?)</x:Anchor>", cuerpo, re.S)
        if ancla is not None:
            numeros = [int(numero) for numero in ancla[1].split(",")]
            numeros[2] += cuantas
            numeros[6] += cuantas
            cuerpo = cuerpo.replace(ancla[0], f"<x:Anchor>{', '.join(map(str, numeros))}</x:Anchor>")
        return coincide[1] + cuerpo + coincide[3]

    otros = len(re.findall(r"<x:ClientData\b(?![^>]*ObjectType=\"Note\")", texto))
    return _NOTA_VML.sub(nota, texto), notas, otros


# --- Edición localizada ---------------------------------------------------------------

def insertar_con_edicion_localizada(origen, destino, hoja, filas, rellenos=None):
    """Inserta las filas debajo del encabezado cambiando solo las partes necesarias.

    `rellenos` es, por fila, el color de cada columna; una columna sin color queda sin relleno,
    aunque la fila de abajo lo tenga. Sin `rellenos`, las filas copian el formato de la de abajo.

    Devuelve la lista de partes que cambió. Si encuentra algo que no sabe
    desplazar, lanza EstructuraNoAdmitida y no crea el archivo de destino.
    """
    if Path(origen).resolve() == Path(destino).resolve():
        raise ValueError("el destino no puede ser el libro original")
    _revisar_valores(filas)
    cuantas = len(filas)
    with zipfile.ZipFile(origen) as paquete:
        posicion, parte_hoja = localizar_hoja(paquete, hoja)
        raiz = etree.fromstring(paquete.read(parte_hoja))
        libro = etree.fromstring(paquete.read("xl/workbook.xml"))

        motivos = (_motivos_de_la_hoja(raiz, hoja, cuantas)
                   + _motivos_de_otras_partes(paquete, hoja, parte_hoja, libro))

        cambiadas = {}
        parte_comentarios = parte_relacionada(paquete, parte_hoja, "comments")
        parte_vml = parte_relacionada(paquete, parte_hoja, "vmlDrawing")
        parte_hilo = parte_relacionada(paquete, parte_hoja, "threadedComment")
        if "filas" in _menciones(html.unescape(paquete.read(parte_hoja).decode("utf-8", "replace")), hoja):
            motivos.append("la hoja apunta a sus propias filas")
        comentarios = notas = 0
        if parte_comentarios:
            cambiadas[parte_comentarios], comentarios = _desplazar_referencias(
                paquete.read(parte_comentarios), "comment", cuantas)
        if parte_vml:
            vml, notas, otros = _desplazar_notas_vml(paquete.read(parte_vml).decode("utf-8"), cuantas)
            cambiadas[parte_vml] = vml.encode("utf-8")
            if otros:
                motivos.append("un objeto anclado que no es una nota")
        if notas != comentarios:
            motivos.append("los comentarios no coinciden con sus anclas")
        if parte_hilo:
            cambiadas[parte_hilo], _ = _desplazar_referencias(paquete.read(parte_hilo), "threadedComment", cuantas)

        if motivos:
            raise EstructuraNoAdmitida("La hoja tiene algo que esta edición no sabe desplazar: "
                                       + "; ".join(motivos))

        vestir = None
        if rellenos is not None:
            estilos = etree.fromstring(paquete.read("xl/styles.xml"))
            vestir = _vestidor(estilos)
        _editar_hoja(raiz, filas, rellenos, vestir)
        if vestir:
            cambiadas["xl/styles.xml"] = _serializar(estilos)
        _editar_libro(libro, posicion, cuantas)
        cambiadas[parte_hoja] = _serializar(raiz)
        cambiadas["xl/workbook.xml"] = _serializar(libro)

        with zipfile.ZipFile(destino, "w") as salida:
            for entrada in paquete.infolist():
                salida.writestr(entrada, cambiadas.get(entrada.filename, paquete.read(entrada.filename)))
    return sorted(cambiadas)
