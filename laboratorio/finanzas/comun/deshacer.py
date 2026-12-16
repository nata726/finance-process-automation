"""Deshace la inserción de filas en las partes editadas y las compara con el original.

Si un método solo insertó filas, al quitar esas filas y devolver cada fila, cada
rango y cada comentario a su lugar, cada parte editada tiene que quedar igual que
la original. Lo que siga siendo distinto es un cambio que la inserción no explica.

No usa el código que escribe: así un error del escritor no se tapa a sí mismo.
"""

import re
import zipfile
from itertools import islice

from lxml import etree

from inventario import PRINCIPAL, localizar_hoja, parte_relacionada

FILA_DE_INSERCION = 2
FILA_MAXIMA = 1048576
DIFERENCIAS_POR_PARTE = 5
VML_DE_EXCEL = "urn:schemas-microsoft-com:office:excel"

_CELDA = re.compile(r"(\$?[A-Z]{1,3}\$?)(\d+)")
FUERA_DE_LUGAR = " (fuera de lugar)"  # marca que nunca coincide con el original


def _q(local):
    return f"{{{PRINCIPAL}}}{local}"


def _local(elemento):
    return etree.QName(elemento).localname


# --- De dónde venía cada fila y cada rango ------------------------------------------------

def _fila_original(fila, cuantas):
    """Fila que ocupaba antes de la inserción; None si es una de las filas nuevas."""
    if fila < FILA_DE_INSERCION:
        return fila
    if fila < FILA_DE_INSERCION + cuantas:
        return None
    return fila - cuantas


def _celda_original(referencia, cuantas):
    coincide = _CELDA.fullmatch(referencia)
    if not coincide:
        return referencia
    fila = _fila_original(int(coincide[2]), cuantas)
    return referencia + FUERA_DE_LUGAR if fila is None else f"{coincide[1]}{fila}"


def _rango_original(rango, cuantas):
    """Rango del que viene uno ya ampliado o desplazado, en una forma única.

    Un rango que empezaba por debajo de la fila de inserción se desplazó entero. Uno
    que empezaba en ella o por encima conservó su inicio y creció. Un rango que no
    puede salir de ninguna de las dos cosas se marca como fuera de lugar.
    """
    extremos = [_CELDA.fullmatch(extremo) for extremo in rango.split(":")]
    if len(extremos) > 2 or not all(extremos):
        return rango  # columnas completas u otra forma: la inserción no la cambia
    inicio, fin = extremos[0], extremos[-1]
    primera, ultima = int(inicio[2]), int(fin[2])
    if primera > FILA_DE_INSERCION:
        primera = _fila_original(primera, cuantas)
        if primera == FILA_DE_INSERCION:  # un rango que empezaba ahí no se habría desplazado
            primera = None
    if FILA_DE_INSERCION <= ultima < FILA_MAXIMA:
        ultima = _fila_original(ultima, cuantas)
    if primera is None or ultima is None:
        return rango + FUERA_DE_LUGAR
    desde, hasta = f"{inicio[1]}{primera}", f"{fin[1]}{ultima}"
    return desde if desde == hasta else f"{desde}:{hasta}"


def _rangos_originales(rangos, cuantas):
    return " ".join(_rango_original(rango, cuantas) for rango in rangos.split())


# --- Cada parte, sin la inserción ---------------------------------------------------------

def _hoja(xml, cuantas, _posicion):
    raiz = etree.fromstring(xml)
    datos = raiz.find(_q("sheetData"))
    for fila in list(datos if datos is not None else ()):
        numero = int(fila.get("r"))
        original = _fila_original(numero, cuantas)
        if original is None:
            datos.remove(fila)
        elif original != numero:
            fila.set("r", str(original))
            for celda in fila.iter(_q("c")):
                celda.set("r", re.sub(r"\d+$", str(original), celda.get("r")))
    for elemento in raiz.iter():
        if not isinstance(elemento.tag, str):
            continue
        local = _local(elemento)
        if local in ("dimension", "autoFilter") and elemento.get("ref"):
            elemento.set("ref", _rango_original(elemento.get("ref"), cuantas))
        elif local in ("conditionalFormatting", "dataValidation") and elemento.get("sqref"):
            elemento.set("sqref", _rangos_originales(elemento.get("sqref"), cuantas))
        elif local == "sqref" and elemento.text:
            elemento.text = _rangos_originales(elemento.text, cuantas)
    return raiz


def _libro(xml, cuantas, posicion):
    """El libro sin lo que la inserción cambia: el rango interno del filtro y el recálculo."""
    raiz = etree.fromstring(xml)
    for nombre in raiz.iter(_q("definedName")):
        if (nombre.get("name") == "_xlnm._FilterDatabase" and nombre.get("localSheetId") == str(posicion)
                and "!" in (nombre.text or "")):
            prefijo, rango = nombre.text.rsplit("!", 1)
            nombre.text = f"{prefijo}!{_rango_original(rango, cuantas)}"
    calculo = raiz.find(_q("calcPr"))
    if calculo is not None:
        calculo.attrib.pop("fullCalcOnLoad", None)
        if not calculo.attrib and not len(calculo):
            raiz.remove(calculo)
    return raiz


def _comentarios(xml, cuantas, _posicion):
    raiz = etree.fromstring(xml)
    for elemento in raiz.iter():
        if isinstance(elemento.tag, str) and _local(elemento) in ("comment", "threadedComment"):
            elemento.set("ref", _celda_original(elemento.get("ref"), cuantas))
    return raiz


def _notas_vml(xml, cuantas, _posicion):
    """En el VML las filas cuentan desde cero: la nota y las dos filas de su ancla."""
    raiz = etree.fromstring(xml)
    for nota in raiz.iter(f"{{{VML_DE_EXCEL}}}ClientData"):
        fila = nota.find(f"{{{VML_DE_EXCEL}}}Row")
        ancla = nota.find(f"{{{VML_DE_EXCEL}}}Anchor")
        if fila is None or not (fila.text or "").strip().isdigit():
            continue
        partes_del_ancla = (ancla.text or "").split(",") if ancla is not None else []
        if any(not parte.strip().lstrip("-").isdigit() for parte in partes_del_ancla):
            continue
        numeros = [int(parte) for parte in partes_del_ancla]
        original = _fila_original(int(fila.text) + 1, cuantas)
        if original is None:
            fila.text = fila.text + FUERA_DE_LUGAR
        elif original != int(fila.text) + 1:
            fila.text = str(original - 1)
            if len(numeros) == 8:
                numeros[2] -= cuantas
                numeros[6] -= cuantas
        if ancla is not None:
            ancla.text = ", ".join(map(str, numeros))
    return raiz


# --- Comparación ------------------------------------------------------------------------

def _diferencias(antes, despues, ruta=""):
    """Dónde difieren dos árboles y qué clase de cosa difiere. Nunca copia el contenido."""
    donde = f"{ruta}/{_local(antes)}" if ruta else _local(antes)
    if antes.tag != despues.tag:
        yield f"{donde}: es otro elemento"
        return
    for clave in sorted(set(antes.attrib) | set(despues.attrib)):
        if antes.get(clave) != despues.get(clave):
            yield f"{donde}: cambia el atributo {etree.QName(clave).localname}"
    if (antes.text or "") != (despues.text or ""):
        yield f"{donde}: cambia el texto"
    hijos_antes = [hijo for hijo in antes if isinstance(hijo.tag, str)]
    hijos_despues = [hijo for hijo in despues if isinstance(hijo.tag, str)]
    if len(hijos_antes) != len(hijos_despues):
        yield f"{donde}: tenía {len(hijos_antes)} elementos y tiene {len(hijos_despues)}"
        return
    for posicion, (hijo_antes, hijo_despues) in enumerate(zip(hijos_antes, hijos_despues), start=1):
        yield from _diferencias(hijo_antes, hijo_despues, f"{donde}[{posicion}]")


def _comparar(parte, sin_insercion, antes, despues, cuantas, posiciones):
    try:
        diferencias = list(islice(
            _diferencias(sin_insercion(antes, 0, posiciones[0]), sin_insercion(despues, cuantas, posiciones[1])),
            DIFERENCIAS_POR_PARTE + 1))
    except etree.XMLSyntaxError:
        return [] if antes == despues else [f"{parte}: no se puede leer para compararla"]
    resumen = [f"{parte}: {diferencia}" for diferencia in diferencias[:DIFERENCIAS_POR_PARTE]]
    if len(diferencias) > DIFERENCIAS_POR_PARTE:
        resumen.append(f"{parte}: y más diferencias")
    return resumen


def cambios_que_la_insercion_no_explica(original, resultado, hoja, cuantas):
    """Diferencias que quedan en las partes editadas después de deshacer la inserción."""
    with zipfile.ZipFile(original) as antes, zipfile.ZipFile(resultado) as despues:
        posicion_antes, hoja_antes = localizar_hoja(antes, hoja)
        try:
            posicion_despues, hoja_despues = localizar_hoja(despues, hoja)
        except KeyError:
            return [f"el resultado no tiene la hoja «{hoja}»"]
        posiciones = (posicion_antes, posicion_despues)
        cambios = _comparar(hoja_antes, _hoja, antes.read(hoja_antes), despues.read(hoja_despues),
                            cuantas, posiciones)
        cambios += _comparar("xl/workbook.xml", _libro, antes.read("xl/workbook.xml"),
                             despues.read("xl/workbook.xml"), cuantas, posiciones)
        for tipo, sin_insercion in (("comments", _comentarios), ("vmlDrawing", _notas_vml),
                                    ("threadedComment", _comentarios)):
            parte_antes = parte_relacionada(antes, hoja_antes, tipo)
            parte_despues = parte_relacionada(despues, hoja_despues, tipo)
            if parte_antes and parte_despues:
                cambios += _comparar(parte_antes, sin_insercion, antes.read(parte_antes),
                                     despues.read(parte_despues), cuantas, posiciones)
            elif parte_antes or parte_despues:
                cambios.append(f"{parte_antes or parte_despues}: "
                               + ("falta en el resultado" if parte_antes else "no estaba en el original"))
    return cambios
