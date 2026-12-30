"""Compara cada método de escritura contra el libro original y escribe el informe.

Uso: python comparar.py LIBRO.xlsx --hoja NOMBRE [--filas 3] [--salidas CARPETA]

Inserta filas ficticias debajo del encabezado de la hoja con cada método y revisa
el resultado parte por parte. El informe sale por la salida estándar. Trae
recuentos, nombres de partes, de hojas y de nombres definidos, posiciones dentro
de cada parte y los avisos de la biblioteca: nunca el valor de una celda.
"""

import argparse
import re
import warnings
import zipfile
from pathlib import Path

from deshacer import cambios_que_la_insercion_no_explica
from escritores import (
    EstructuraNoAdmitida,
    _columna,
    ida_y_vuelta_con_biblioteca,
    insertar_con_biblioteca,
    insertar_con_edicion_localizada,
)
from inventario import (
    PRINCIPAL,
    comparar_partes,
    leer_hoja,
    localizar_hoja,
    parte_relacionada,
    partes,
    recuentos,
    recuentos_de_la_hoja,
)
from lxml import etree

FILA_DE_INSERCION = 2
_RANGO = re.compile(r"\$?([A-Z]{1,3})\$?(\d+)?(?::\$?([A-Z]{1,3})\$?(\d+)?)?")


# --- Lo que se espera después de insertar filas ------------------------------------------

def _desplazada(fila, cuantas):
    return fila + cuantas if fila >= FILA_DE_INSERCION else fila


def _celdas_cubiertas(rangos, ultima_fila):
    """Pares (columnas, fila) que cubre una lista de rangos separados por espacios."""
    cubiertas = set()
    for rango in rangos.split():
        col_a, fila_a, col_b, fila_b = _RANGO.fullmatch(rango).groups()
        columnas = f"{col_a}:{col_b or col_a}"
        primera = int(fila_a) if fila_a else 1
        ultima = int(fila_b) if fila_b else (primera if fila_a and not col_b else ultima_fila)
        cubiertas.update((columnas, fila) for fila in range(primera, ultima + 1))
    return frozenset(cubiertas)


def _cobertura_esperada(rangos, cuantas, ultima_fila):
    antes = _celdas_cubiertas(rangos, ultima_fila)
    esperada = {(columnas, _desplazada(fila, cuantas)) for columnas, fila in antes}
    for columnas, fila in antes:
        if fila == FILA_DE_INSERCION:  # lo que cubría la primera fila de datos cubre las nuevas
            esperada.update((columnas, FILA_DE_INSERCION + i) for i in range(cuantas))
    return frozenset(esperada)


def _rangos_de(hoja):
    grupos = [hoja.formato_condicional, hoja.validaciones, hoja.rangos_de_extensiones]
    if hoja.autofiltro:
        grupos.append([hoja.autofiltro])
    return [rangos for grupo in grupos for rangos in grupo]


def _normalizada(fila):
    return {_columna(j): float(valor) if isinstance(valor, (int, float)) else valor
            for j, valor in enumerate(fila) if valor is not None}


def _mismo_valor(a, b):
    """Dos números cuentan como el mismo valor si coinciden a quince cifras significativas,
    la precisión numérica que documenta Excel. Lo que cambia más allá se informa aparte."""
    if isinstance(a, float) and isinstance(b, float):
        return a == b or f"{a:.15g}" == f"{b:.15g}"
    return a == b


def _misma_fila(a, b):
    return (a is not None and b is not None and a.keys() == b.keys()
            and all(_mismo_valor(a[columna], b[columna]) for columna in a))


def _nombres_de_hojas(ruta):
    with zipfile.ZipFile(ruta) as paquete:
        libro = etree.fromstring(paquete.read("xl/workbook.xml"))
    return [hoja.get("name") for hoja in libro.iter(f"{{{PRINCIPAL}}}sheet")]


def _formulas(ruta, nombre):
    return {(numero, columna): valor
            for numero, valores in leer_hoja(ruta, nombre).filas.items()
            for columna, valor in valores.items()
            if isinstance(valor, str) and valor.startswith("=")}


def _partes_que_dependen_de_la_hoja(ruta, hoja):
    with zipfile.ZipFile(ruta) as paquete:
        _, parte = localizar_hoja(paquete, hoja)
        relacionadas = (parte_relacionada(paquete, parte, tipo)
                        for tipo in ("comments", "vmlDrawing", "threadedComment"))
        return {parte, "xl/workbook.xml", *(r for r in relacionadas if r)}


def _recalculo_al_abrir(ruta):
    with zipfile.ZipFile(ruta) as paquete:
        calculo = etree.fromstring(paquete.read("xl/workbook.xml")).find(f"{{{PRINCIPAL}}}calcPr")
    return calculo is not None and calculo.get("fullCalcOnLoad") in ("1", "true")


def _resultado(pasa, aplica=True):
    """Una comprobación que no tiene nada que mirar no pasa: no aplica."""
    if not aplica:
        return "No aplica"
    return "Pasa" if pasa else "No pasa"


# --- Evaluación ---------------------------------------------------------------------------

def _estilos_intactos(original, resultado):
    """Los estilos que ya existían siguen iguales y en su lugar; los nuevos van al final."""
    def leer(ruta):
        with zipfile.ZipFile(ruta) as paquete:
            raiz = etree.fromstring(paquete.read("xl/styles.xml"))
        return {etree.QName(e).localname: [etree.tostring(h, method="c14n") for h in e] for e in raiz if isinstance(e.tag, str)}
    antes, despues = leer(original), leer(resultado)
    return antes.keys() == despues.keys() and all(
        despues[k][:len(v)] == v and (k in ("fills", "cellXfs") or len(despues[k]) == len(v)) for k, v in antes.items())


def rellenos_de(ruta, hoja):
    """Color de relleno de cada celda: (fila, columna) → «RRGGBB». Los del tema no tienen un color fijo: «tema»."""
    with zipfile.ZipFile(ruta) as paquete:
        estilos = etree.fromstring(paquete.read("xl/styles.xml"))
        datos = etree.fromstring(paquete.read(localizar_hoja(paquete, hoja)[1]))
    p = f"{{{PRINCIPAL}}}"
    colores = []
    for relleno in estilos.find(f"{p}fills"):
        patron = relleno.find(f"{p}patternFill")
        frente = patron.find(f"{p}fgColor") if patron is not None and patron.get("patternType") == "solid" else None
        colores.append(None if frente is None else (frente.get("rgb") or "xxtema")[2:])
    formatos = [colores[int(x.get("fillId", 0))] for x in estilos.find(f"{p}cellXfs")]
    salida = {}
    for celda in datos.iter(f"{p}c"):
        if color := formatos[int(celda.get("s", 0))]:
            columna, fila = re.fullmatch(r"([A-Z]+)(\d+)", celda.get("r")).groups()
            salida[int(fila), columna] = color
    return salida


def evaluar(original, resultado, hoja, filas, rellenos=None):
    """Revisa un libro resultante contra el original, después de insertar `filas` en `hoja`.

    Con `filas` vacía revisa una ida y vuelta: no debería cambiar nada.
    """
    cuantas = len(filas)
    diferencia = comparar_partes(partes(original), partes(resultado))
    esperadas = _partes_que_dependen_de_la_hoja(original, hoja) if cuantas else set()
    if rellenos is not None:
        esperadas = esperadas | {"xl/styles.xml"}
    inesperadas = [p for p in diferencia["cambiadas"] if p not in esperadas] + diferencia["nuevas"]
    cuenta_antes, cuenta_despues = recuentos(original), recuentos(resultado)
    distintos = [f"{clave}: {cuenta_antes[clave]} → {cuenta_despues[clave]}"
                 for clave in cuenta_antes if cuenta_antes[clave] != cuenta_despues[clave]
                 and not (rellenos is not None and clave == "formatos de celda")]
    antes, despues = leer_hoja(original, hoja), leer_hoja(resultado, hoja)
    nuevas = range(FILA_DE_INSERCION, FILA_DE_INSERCION + cuantas)

    mal_escritas = [n for n, fila in zip(nuevas, filas)
                    if not _misma_fila(despues.filas.get(n), _normalizada(fila))]
    esperado = {_desplazada(n, cuantas): valores for n, valores in antes.filas.items()}
    existentes = {n: valores for n, valores in despues.filas.items() if n not in nuevas}
    filas_distintas = sorted(n for n in esperado.keys() | existentes.keys()
                             if not _misma_fila(esperado.get(n), existentes.get(n)))
    decimales = sum(
        1 for n in esperado.keys() & existentes.keys()
        for columna in esperado[n].keys() & existentes[n].keys()
        if isinstance(esperado[n][columna], float) and isinstance(existentes[n][columna], float)
        and esperado[n][columna] != existentes[n][columna]
        and _mismo_valor(esperado[n][columna], existentes[n][columna]))
    ocultas_esperadas = [_desplazada(n, cuantas) for n in antes.ocultas]
    comentarios_esperados = sorted(
        re.sub(r"\d+$", lambda m: str(_desplazada(int(m[0]), cuantas)), ref) for ref in antes.comentarios)

    ultima = max(antes.filas, default=1)
    cobertura_esperada = sorted(sorted(_cobertura_esperada(r, cuantas, ultima)) for r in _rangos_de(antes))
    cobertura = sorted(sorted(_celdas_cubiertas(r, ultima + cuantas)) for r in _rangos_de(despues))

    formulas_distintas, hay_formulas = [], False
    hojas_despues = _nombres_de_hojas(resultado)
    for otra in _nombres_de_hojas(original):
        if otra == hoja:
            continue
        if otra not in hojas_despues:
            formulas_distintas.append(f"falta la hoja «{otra}»")
            continue
        formulas_antes, formulas_despues = _formulas(original, otra), _formulas(resultado, otra)
        hay_formulas = hay_formulas or bool(formulas_antes or formulas_despues)
        cambiadas = sum(1 for clave in formulas_antes.keys() | formulas_despues.keys()
                        if formulas_antes.get(clave) != formulas_despues.get(clave))
        if cambiadas:
            formulas_distintas.append(f"«{otra}»: {cambiadas} fórmulas distintas")

    inexplicados = cambios_que_la_insercion_no_explica(original, resultado, hoja, cuantas)

    comprobaciones = [
        ("No se pierde ninguna parte", _resultado(not diferencia["perdidas"]),
         ", ".join(diferencia["perdidas"])),
        ("Solo cambian las partes esperadas", _resultado(not inesperadas), ", ".join(inesperadas)),
        ("En las partes editadas solo cambia lo que explica la inserción", _resultado(not inexplicados),
         "; ".join(inexplicados)),
        ("Los recuentos son iguales antes y después", _resultado(not distintos), "; ".join(distintos)),
        ("Las filas nuevas son las aprobadas", _resultado(not mal_escritas, aplica=cuantas > 0),
         "filas que no coinciden: " + ", ".join(map(str, mal_escritas))),
        ("Las filas existentes conservan su contenido y su orden", _resultado(not filas_distintas),
         f"{len(filas_distintas)} filas distintas; la primera es la {filas_distintas[0]}"
         if filas_distintas else ""),
        ("Las filas ocultas siguen siendo las mismas filas de datos",
         _resultado(despues.ocultas == ocultas_esperadas, aplica=bool(antes.ocultas or despues.ocultas)),
         f"se esperaban {len(ocultas_esperadas)} ocultas y hay {len(despues.ocultas)}, o están en otras filas"),
        ("Los comentarios siguen en su celda",
         _resultado(sorted(despues.comentarios) == comentarios_esperados,
                    aplica=bool(antes.comentarios or despues.comentarios)),
         f"se esperaban en {', '.join(comentarios_esperados) or 'ninguna celda'} "
         f"y están en {', '.join(sorted(despues.comentarios)) or 'ninguna celda'}"),
        ("El autofiltro, el formato condicional y las validaciones cubren las filas nuevas",
         _resultado(cobertura == cobertura_esperada, aplica=bool(_rangos_de(antes) or _rangos_de(despues))),
         f"rangos antes: {' | '.join(_rangos_de(antes))}; después: {' | '.join(_rangos_de(despues))}"),
        ("Las fórmulas de las otras hojas no cambian",
         _resultado(not formulas_distintas, aplica=hay_formulas or bool(formulas_distintas)),
         "; ".join(formulas_distintas)),
        ("El recálculo al abrir queda activo", _resultado(_recalculo_al_abrir(resultado), aplica=cuantas > 0),
         "el libro no pide recalcular al abrirse"),
    ]
    if rellenos is not None:
        antes_, despues_ = rellenos_de(original, hoja), rellenos_de(resultado, hoja)
        pedidos = {(n, c): v for n, r in zip(nuevas, rellenos) for c, v in r.items()}
        comprobaciones += [
            ("Los estilos que ya existían no cambian", _resultado(_estilos_intactos(original, resultado)), "cambió un estilo anterior"),
            ("Las filas nuevas llevan su color", _resultado({k: v for k, v in despues_.items() if k[0] in nuevas} == pedidos),
             "el relleno de una fila nueva no es el pedido"),
            ("Los colores que ya estaban siguen en su fila",
             _resultado({k: v for k, v in despues_.items() if k[0] not in nuevas}
                        == {(_desplazada(f, cuantas), c): v for (f, c), v in antes_.items()}), "se movió o cambió un color")]
    return {
        "partes": diferencia,
        "recuentos": cuenta_despues,
        "comprobaciones": [(nombre, resultado_, detalle if resultado_ == "No pasa" else "")
                           for nombre, resultado_, detalle in comprobaciones],
        "observaciones": ([f"{decimales} celdas numéricas cambian más allá de la decimoquinta cifra "
                           "significativa"] if decimales else []),
    }


def filas_ficticias(hoja, cuantas=3):
    """Filas inventadas con los mismos tipos que la primera fila de datos de la hoja."""
    datos = [n for n in sorted(hoja.filas) if n >= FILA_DE_INSERCION]
    referencia = hoja.filas[datos[0]] if datos else {}
    columnas = [_columna(j) for j in range(26 * 27)]
    ultima = max((columnas.index(c) for fila in (hoja.filas.get(1, {}), referencia) for c in fila), default=-1)
    filas = []
    for i in range(cuantas):
        fila = []
        for columna in columnas[:ultima + 1]:
            valor = referencia.get(columna)
            if isinstance(valor, float):
                fila.append(valor + i + 1)
            elif isinstance(valor, str) and not valor.startswith("="):
                fila.append(f"FICTICIO NUEVO {i + 1} {columna}")
            else:
                fila.append(None)
        filas.append(fila)
    return filas


# --- Informe ------------------------------------------------------------------------------

APLICACIONES_DE_EXCEL = ("Microsoft Excel", "Microsoft Macintosh Excel")
REQUISITOS = ("fórmulas en otras hojas que leen la hoja", "formato condicional",
              "validaciones de datos", "comentarios", "filas ocultas", "autofiltro")


def _propiedad(ruta, etiqueta):
    with zipfile.ZipFile(ruta) as paquete:
        if "docProps/app.xml" not in paquete.namelist():
            return None
        propiedades = paquete.read("docProps/app.xml").decode("utf-8", "replace")
    coincide = re.search(rf"<{etiqueta}>(.*?)</{etiqueta}>", propiedades)
    return coincide[1] if coincide else None


def programa_que_escribio(ruta):
    aplicacion, version = _propiedad(ruta, "Application"), _propiedad(ruta, "AppVersion")
    return f"{aplicacion or 'no consta'}{f' {version}' if version else ''}"


def lo_escribio_excel(ruta):
    """Según las propiedades del libro. Es un indicio y no una garantía: se pueden escribir a mano."""
    return _propiedad(ruta, "Application") in APLICACIONES_DE_EXCEL


def lo_que_trae(ruta, hoja):
    """Lo que pide la prueba, mirado en la hoja en la que se insertan las filas."""
    leida, cuenta = leer_hoja(ruta, hoja), recuentos_de_la_hoja(ruta, hoja)
    citada = hoja.replace("'", "''")
    mencion = re.compile(rf"(?:'{re.escape(citada)}'|(?<![\w.']){re.escape(hoja)})!")
    la_leen = any(mencion.search(formula)
                  for otra in _nombres_de_hojas(ruta) if otra != hoja
                  for formula in _formulas(ruta, otra).values())
    return dict(zip(REQUISITOS, (
        la_leen,
        cuenta["reglas de formato condicional"] + cuenta["reglas de formato condicional en extensiones"] > 0,
        cuenta["validaciones de datos"] + cuenta["validaciones de datos en extensiones"] > 0,
        bool(leida.comentarios),
        cuenta["filas ocultas"] > 0,
        leida.autofiltro is not None,
    )))


def _veredicto(evaluacion):
    resultados = [resultado for _, resultado, _ in evaluacion["comprobaciones"]]
    if "No pasa" in resultados:
        return "No cumple"
    sin_aplicar = resultados.count("No aplica")
    return f"Cumple, con {sin_aplicar} comprobaciones que no aplican" if sin_aplicar else "Cumple"


def informe(original, hoja, evaluaciones, avisos=()):
    """Informe en Markdown. `evaluaciones` es una lista de (método, evaluación o rechazo)."""
    cuenta = recuentos(original)
    leida = leer_hoja(original, hoja)
    lineas = [
        "## Libro",
        "",
        f"- Programa que lo escribió, según sus propiedades: {programa_que_escribio(original)}.",
        f"- Hecho en Excel, según sus propiedades: {'sí' if lo_escribio_excel(original) else 'no'}.",
        f"- Partes del paquete: {len(partes(original))}.",
        f"- Hoja en la que se insertan las filas: «{hoja}», con {len(leida.filas)} filas con datos "
        f"y {len(leida.ocultas)} ocultas.",
        "",
        "## Lo que trae el libro",
        "",
        "Mirado en la hoja en la que se insertan las filas. Sin algo de esto, la prueba no dice nada sobre ello.",
        "",
        "| Qué pide la prueba | Lo trae |",
        "|---|---|",
        *(f"| {requisito[0].upper()}{requisito[1:]} | {'Sí' if presente else 'No'} |"
          for requisito, presente in lo_que_trae(original, hoja).items()),
        "",
        "## Criterio",
        "",
        "Un método cumple si ninguna comprobación falla. «No aplica» significa que el libro no trae "
        "lo que esa comprobación mira: no cuenta a favor.",
        "",
        "Un método que guarda el libro completo cambia casi todas las partes, así que no puede cumplir "
        "el criterio parte por parte. En su caso, el daño se lee en los recuentos, en las partes que "
        "desaparecen sin equivalente y en las comprobaciones de contenido.",
        "",
        "| Método | Resultado | Partes iguales | Cambiadas | Perdidas o renombradas | Nuevas |",
        "|---|---|---|---|---|---|",
    ]
    for metodo, evaluacion in evaluaciones:
        if "rechazo" in evaluacion:
            lineas.append(f"| {metodo} | Se negó a escribir | — | — | — | — |")
            continue
        d = evaluacion["partes"]
        lineas.append(f"| {metodo} | {_veredicto(evaluacion)} | {len(d['iguales'])} | "
                      f"{len(d['cambiadas'])} | {len(d['perdidas'])} | {len(d['nuevas'])} |")

    evaluadas = [(metodo, e) for metodo, e in evaluaciones if "rechazo" not in e]
    if evaluadas:
        lineas += ["", "## Comprobaciones", "",
                   "| Comprobación | " + " | ".join(metodo for metodo, _ in evaluadas) + " |",
                   "|---|" + "---|" * len(evaluadas)]
        for i, (nombre, _, _) in enumerate(evaluadas[0][1]["comprobaciones"]):
            lineas.append(f"| {nombre} | " + " | ".join(e["comprobaciones"][i][1] for _, e in evaluadas) + " |")

    detalles = [f"- **{metodo} · {nombre}:** {detalle}"
                for metodo, e in evaluadas for nombre, resultado, detalle in e["comprobaciones"]
                if resultado == "No pasa"]
    detalles += [f"- **{metodo} · se negó a escribir:** {e['rechazo']}"
                 for metodo, e in evaluaciones if "rechazo" in e]
    if detalles:
        lineas += ["", "### Detalle de lo que no pasa", "", *detalles]

    observaciones = [f"- **{metodo}:** {observacion}"
                     for metodo, e in evaluadas for observacion in e["observaciones"]]
    if observaciones:
        lineas += ["", "### Observaciones", "", *observaciones]

    if evaluadas:
        con_valor = [clave for clave in cuenta
                     if cuenta[clave] or any(e["recuentos"][clave] for _, e in evaluadas)]
        lineas += ["", "## Recuentos", "",
                   "| Qué se cuenta | Original | " + " | ".join(metodo for metodo, _ in evaluadas) + " |",
                   "|---|---|" + "---|" * len(evaluadas)]
        for clave in con_valor:
            lineas.append(f"| {clave[0].upper()}{clave[1:]} | {cuenta[clave]} | "
                          + " | ".join(str(e["recuentos"][clave]) for _, e in evaluadas) + " |")

    if avisos:
        lineas += ["", "## Avisos de la biblioteca al abrir el libro", "",
                   *(f"- {aviso}" for aviso in avisos)]
    return "\n".join(lineas) + "\n"


def main():
    analizador = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analizador.add_argument("libro", type=Path)
    analizador.add_argument("--hoja", required=True)
    analizador.add_argument("--filas", type=int, default=3)
    analizador.add_argument("--salidas", type=Path, default=Path(__file__).parent / "salidas")
    args = analizador.parse_args()
    args.salidas.mkdir(parents=True, exist_ok=True)

    filas = filas_ficticias(leer_hoja(args.libro, args.hoja), args.filas)
    evaluaciones = []
    with warnings.catch_warnings(record=True) as capturados:
        warnings.simplefilter("always")
        destino = args.salidas / "biblioteca-sin-cambios.xlsx"
        ida_y_vuelta_con_biblioteca(args.libro, destino)
        evaluaciones.append(("Biblioteca, sin cambiar nada", evaluar(args.libro, destino, args.hoja, [])))
        destino = args.salidas / "biblioteca-con-filas.xlsx"
        insertar_con_biblioteca(args.libro, destino, args.hoja, filas)
        evaluaciones.append(("Biblioteca, con filas nuevas", evaluar(args.libro, destino, args.hoja, filas)))
    avisos = sorted({str(aviso.message) for aviso in capturados})

    destino = args.salidas / "edicion-localizada.xlsx"
    destino.unlink(missing_ok=True)
    try:
        insertar_con_edicion_localizada(args.libro, destino, args.hoja, filas)
        evaluaciones.append(("Edición localizada, con filas nuevas",
                             evaluar(args.libro, destino, args.hoja, filas)))
    except EstructuraNoAdmitida as rechazo:
        evaluaciones.append(("Edición localizada, con filas nuevas", {"rechazo": str(rechazo)}))

    print(informe(args.libro, args.hoja, evaluaciones, avisos), end="")


if __name__ == "__main__":
    main()
