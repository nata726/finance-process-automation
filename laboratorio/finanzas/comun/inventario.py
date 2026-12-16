"""Lee un libro .xlsx como paquete: huella de cada parte, recuentos y contenido de una hoja.

Cuenta sobre el XML de cada parte, sin pasar por ninguna biblioteca de hojas de
cálculo, para que el método que se compara no se califique a sí mismo.
"""

import hashlib
import posixpath
import re
import zipfile
from dataclasses import dataclass, field

from lxml import etree

PRINCIPAL = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_DOC = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
X14 = "http://schemas.microsoft.com/office/spreadsheetml/2009/9/main"

ETIQUETAS = (
    "fórmulas", "fórmulas de matriz", "fórmulas compartidas",
    "celdas con metadatos de matriz dinámica", "reglas de formato condicional",
    "reglas de formato condicional en extensiones", "validaciones de datos",
    "validaciones de datos en extensiones", "comentarios", "comentarios en hilo", "filas ocultas",
    "columnas ocultas", "hojas ocultas", "celdas combinadas", "hipervínculos",
    "minigráficos", "extensiones de hoja", "nombres definidos", "tablas", "gráficos",
    "formas", "imágenes", "vínculos externos", "formatos de celda",
    "formatos diferenciales", "textos con formato parcial", "parte de metadatos",
    "partes de XML personalizado",
)


def partes(ruta):
    """Huella del contenido de cada parte del paquete."""
    with zipfile.ZipFile(ruta) as paquete:
        return {nombre: hashlib.sha256(paquete.read(nombre)).hexdigest()
                for nombre in paquete.namelist()}


def comparar_partes(antes, despues):
    return {
        "iguales": sorted(n for n in antes if despues.get(n) == antes[n]),
        "cambiadas": sorted(n for n in antes if n in despues and despues[n] != antes[n]),
        "perdidas": sorted(n for n in antes if n not in despues),
        "nuevas": sorted(n for n in despues if n not in antes),
    }


def _elementos(xml, espacio=None):
    """Nombre local y elemento; con `espacio`, solo los de ese espacio de nombres."""
    for elemento in etree.fromstring(xml).iter():
        if isinstance(elemento.tag, str):
            nombre = etree.QName(elemento)
            if espacio is None or nombre.namespace == espacio:
                yield nombre.localname, elemento


def _tipos_de_contenido(paquete):
    """Tipo de contenido declarado para cada parte: no depende de cómo se llame el archivo."""
    raiz = etree.fromstring(paquete.read("[Content_Types].xml"))
    return {e.get("PartName").lstrip("/"): e.get("ContentType")
            for e in raiz if isinstance(e.tag, str) and etree.QName(e).localname == "Override"}


def _activo(valor):
    return valor in ("1", "true")


def _contar_hoja(xml, cuenta):
    for local, _ in _elementos(xml, X14):
        if local == "cfRule":
            cuenta["reglas de formato condicional en extensiones"] += 1
        elif local == "dataValidation":
            cuenta["validaciones de datos en extensiones"] += 1
        elif local == "sparkline":
            cuenta["minigráficos"] += 1
    for local, elemento in _elementos(xml, PRINCIPAL):
        if local == "f":
            cuenta["fórmulas"] += 1
            if elemento.get("t") == "array":
                cuenta["fórmulas de matriz"] += 1
            elif elemento.get("t") == "shared":
                cuenta["fórmulas compartidas"] += 1
        elif local == "c" and elemento.get("cm"):
            cuenta["celdas con metadatos de matriz dinámica"] += 1
        elif local == "cfRule":
            cuenta["reglas de formato condicional"] += 1
        elif local == "dataValidation":
            cuenta["validaciones de datos"] += 1
        elif local == "row" and _activo(elemento.get("hidden")):
            cuenta["filas ocultas"] += 1
        elif local == "col" and _activo(elemento.get("hidden")):
            cuenta["columnas ocultas"] += 1
        elif local == "mergeCell":
            cuenta["celdas combinadas"] += 1
        elif local == "hyperlink":
            cuenta["hipervínculos"] += 1
        elif local == "ext":
            cuenta["extensiones de hoja"] += 1


def recuentos_de_la_hoja(ruta, nombre):
    """Lo mismo que `recuentos`, contado solo en una hoja."""
    cuenta = dict.fromkeys(ETIQUETAS, 0)
    with zipfile.ZipFile(ruta) as paquete:
        _contar_hoja(paquete.read(localizar_hoja(paquete, nombre)[1]), cuenta)
    return cuenta


def recuentos(ruta):
    """Cuántos elementos de cada tipo tiene el libro, contados en el XML de sus partes."""
    cuenta = dict.fromkeys(ETIQUETAS, 0)
    with zipfile.ZipFile(ruta) as paquete:
        tipos = _tipos_de_contenido(paquete)
        for nombre in paquete.namelist():
            if "/_rels/" in nombre:
                continue
            if nombre.startswith("xl/worksheets/"):
                _contar_hoja(paquete.read(nombre), cuenta)
            elif nombre == "xl/workbook.xml":
                for local, elemento in _elementos(paquete.read(nombre)):
                    if local == "definedName":
                        cuenta["nombres definidos"] += 1
                    elif local == "sheet" and elemento.get("state") in ("hidden", "veryHidden"):
                        cuenta["hojas ocultas"] += 1
            elif nombre == "xl/styles.xml":
                for local, elemento in _elementos(paquete.read(nombre)):
                    padre = elemento.getparent()
                    padre_local = etree.QName(padre).localname if padre is not None else ""
                    if local == "xf" and padre_local == "cellXfs":
                        cuenta["formatos de celda"] += 1
                    elif local == "dxf" and padre_local == "dxfs":
                        cuenta["formatos diferenciales"] += 1
            elif nombre == "xl/sharedStrings.xml":
                cuenta["textos con formato parcial"] += sum(
                    1 for local, elemento in _elementos(paquete.read(nombre))
                    if local == "si" and elemento.find(f"{{{PRINCIPAL}}}r") is not None)
            elif tipos.get(nombre, "").endswith("spreadsheetml.comments+xml"):
                cuenta["comentarios"] += sum(
                    1 for local, _ in _elementos(paquete.read(nombre)) if local == "comment")
            elif nombre.startswith("xl/threadedComments/"):
                cuenta["comentarios en hilo"] += sum(
                    1 for local, _ in _elementos(paquete.read(nombre)) if local == "threadedComment")
            elif nombre.startswith("xl/drawings/drawing"):
                for local, _ in _elementos(paquete.read(nombre)):
                    if local == "sp":
                        cuenta["formas"] += 1
                    elif local == "pic":
                        cuenta["imágenes"] += 1
            elif nombre.startswith("xl/tables/"):
                cuenta["tablas"] += 1
            elif nombre.startswith("xl/charts/chart"):
                cuenta["gráficos"] += 1
            elif nombre.startswith("xl/externalLinks/externalLink"):
                cuenta["vínculos externos"] += 1
            elif nombre == "xl/metadata.xml":
                cuenta["parte de metadatos"] += 1
            elif nombre.startswith("customXml/"):
                cuenta["partes de XML personalizado"] += 1
    return cuenta


def relaciones(paquete, parte):
    """Relaciones de una parte: id -> (tipo, ruta de la parte de destino)."""
    carpeta, archivo = posixpath.split(parte)
    ruta = f"{carpeta}/_rels/{archivo}.rels"
    if ruta not in paquete.namelist():
        return {}
    resultado = {}
    for relacion in etree.fromstring(paquete.read(ruta)):
        destino = relacion.get("Target")
        if relacion.get("TargetMode") != "External":
            destino = (destino.lstrip("/") if destino.startswith("/")
                       else posixpath.normpath(posixpath.join(carpeta, destino)))
        resultado[relacion.get("Id")] = (relacion.get("Type"), destino)
    return resultado


def localizar_hoja(paquete, nombre):
    """Posición de la hoja en el libro y ruta de su parte."""
    libro = etree.fromstring(paquete.read("xl/workbook.xml"))
    destinos = relaciones(paquete, "xl/workbook.xml")
    for posicion, hoja in enumerate(libro.iter(f"{{{PRINCIPAL}}}sheet")):
        if hoja.get("name") == nombre:
            return posicion, destinos[hoja.get(f"{{{REL_DOC}}}id")][1]
    raise KeyError(f"el libro no tiene una hoja llamada «{nombre}»")


def parte_relacionada(paquete, parte, tipo):
    """Ruta de la parte relacionada cuyo tipo termina en `tipo`, o None."""
    for tipo_rel, destino in relaciones(paquete, parte).values():
        if tipo_rel.endswith("/" + tipo):
            return destino
    return None


@dataclass
class Hoja:
    parte: str
    filas: dict = field(default_factory=dict)       # número de fila -> {columna: valor}
    ocultas: list = field(default_factory=list)
    dimension: str | None = None
    autofiltro: str | None = None
    formato_condicional: list = field(default_factory=list)
    validaciones: list = field(default_factory=list)
    rangos_de_extensiones: list = field(default_factory=list)
    comentarios: list = field(default_factory=list)


def _texto(elemento):
    return "".join(t.text or "" for t in elemento.iter(f"{{{PRINCIPAL}}}t"))


def _valor(celda, textos):
    formula = celda.find(f"{{{PRINCIPAL}}}f")
    if formula is not None and formula.text:
        return "=" + formula.text
    tipo = celda.get("t")
    if tipo == "inlineStr":
        return _texto(celda)
    valor = celda.findtext(f"{{{PRINCIPAL}}}v")
    if valor is None:
        return None
    if tipo == "s":
        return textos[int(valor)]
    if tipo in ("str", "e", "b"):
        return valor
    return float(valor)


def leer_hoja(ruta, nombre):
    """Contenido de una hoja y lo que depende de sus números de fila."""
    with zipfile.ZipFile(ruta) as paquete:
        _, parte = localizar_hoja(paquete, nombre)
        textos = []
        if "xl/sharedStrings.xml" in paquete.namelist():
            compartidos = etree.fromstring(paquete.read("xl/sharedStrings.xml"))
            textos = [_texto(si) for si in compartidos.iter(f"{{{PRINCIPAL}}}si")]
        hoja = Hoja(parte=parte)
        for local, elemento in _elementos(paquete.read(parte)):
            if local == "row":
                numero = int(elemento.get("r"))
                if _activo(elemento.get("hidden")):
                    hoja.ocultas.append(numero)
                valores = {}
                for celda in elemento.iter(f"{{{PRINCIPAL}}}c"):
                    valor = _valor(celda, textos)
                    if valor is not None:
                        valores[re.match(r"[A-Z]+", celda.get("r")).group()] = valor
                if valores:
                    hoja.filas[numero] = valores
            elif local == "dimension":
                hoja.dimension = elemento.get("ref")
            elif local == "autoFilter" and hoja.autofiltro is None:
                hoja.autofiltro = elemento.get("ref")
            elif local == "conditionalFormatting" and elemento.get("sqref"):
                hoja.formato_condicional.append(elemento.get("sqref"))
            elif local == "dataValidation" and elemento.get("sqref"):
                hoja.validaciones.append(elemento.get("sqref"))
            elif local == "sqref" and elemento.text:
                hoja.rangos_de_extensiones.append(elemento.text)
        comentarios = parte_relacionada(paquete, parte, "comments")
        if comentarios:
            hoja.comentarios = [elemento.get("ref")
                                for local, elemento in _elementos(paquete.read(comentarios))
                                if local == "comment"]
    return hoja
