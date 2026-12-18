"""Lee el texto de la actividad de LifeMiles, ya con el detalle de los meses abierto.

Forma de la página (revisada el 2026-12-17):
    DIC 2026                       ← el mes y el año
    Acumulaciones totales:         ← el total del mes, en la línea siguiente
    1,900
    Banco Ejemplo / Ver detalles   ← un aliado, sin fecha; sus millas van más abajo, después de un anuncio
    Dic 14                         ← un vuelo: fecha sin año, vuelo con ruta y tiquete, signo y millas
    AV 101, BOG-MDE, Tiquete 1340000000001
    +
    1,000
Un mes está completo cuando lo que se ve suma su total. Si no, no se afirma nada sobre ese mes.
"""

import re

MESES = {"ene": 1, "feb": 2, "mar": 3, "abr": 4, "may": 5, "jun": 6, "jul": 7, "ago": 8, "sep": 9, "oct": 10,
         "nov": 11, "dic": 12}
_MES = "|".join(MESES)
ENCABEZADO = re.compile(rf"^({_MES})\w*\.?\s+(\d{{4}})$", re.I)
FECHA = re.compile(rf"^({_MES})\w*\.?\s+(\d{{1,2}})$", re.I)
NUMERO = re.compile(r"^[+\-−]?\s?\d{1,3}(?:[.,]\d{3})*$")
SIGNO = re.compile(r"^[+\-−]$")
RUTA = re.compile(r"\b([A-Z]{3})-([A-Z]{3})\b")
TIQUETE = re.compile(r"Tiquete\s*(\d{6,})", re.I)
# Lo que la página muestra alrededor de los movimientos y no es un movimiento.
RUIDO = re.compile(r"^(ocultar transacciones|mostrar transacciones|mostrar más actividad|ver detalles|ocultar detalles|"
                   r"duplica todos los meses.*|suscr[ií]bete ahora|cambio en saldo.*)$", re.I)


def _millas(texto):
    signo = -1 if texto.strip()[0] in "-−" else 1
    return signo * int(re.sub(r"\D", "", texto))


def leer_actividad(texto):
    """Devuelve las filas, los meses que se leyeron completos y lo que no se entendió."""
    lineas = [l.strip() for l in str(texto).splitlines() if l.strip()]
    filas, sin_entender, totales, sumas = [], [], {}, {}
    mes = anio = None  # la sección en curso
    abierta = None     # el vuelo que se está leyendo
    aliados = []       # aliados sin fecha que esperan sus millas
    esperando_total = signo = False
    for linea in lineas:
        encabezado, fecha = ENCABEZADO.match(linea), FECHA.match(linea)
        if encabezado:
            mes, anio = MESES[encabezado.group(1).lower()], int(encabezado.group(2))
            totales.setdefault(f"{anio}-{mes:02d}", None)
            abierta, aliados, esperando_total, signo = None, [], False, False
        elif mes is None:
            continue  # lo que está antes del primer mes es el encabezado de la cuenta
        elif linea.lower().startswith("acumulaciones totales"):
            esperando_total = True
        elif esperando_total and NUMERO.match(linea):
            totales[f"{anio}-{mes:02d}"] = _millas(linea)
            esperando_total = False
        elif fecha:
            m, dia = MESES[fecha.group(1).lower()], int(fecha.group(2))
            abierta = {"fecha": f"{anio - (m > mes)}-{m:02d}-{dia:02d}", "concepto": "", "ruta": None, "tiquete": "",
                       "millas": None}
        elif abierta is not None and not abierta["concepto"]:
            ruta, tiquete = RUTA.search(linea), TIQUETE.search(linea)
            abierta["ruta"] = list(ruta.groups()) if ruta else None
            abierta["tiquete"] = tiquete.group(1) if tiquete else ""
            abierta["concepto"] = linea.split(",")[0].strip()
        elif abierta is not None and SIGNO.match(linea):
            signo = linea
        elif abierta is not None and NUMERO.match(linea):
            abierta["millas"] = _millas((signo or "") + linea)
            filas.append(abierta)
            sumas[f"{anio}-{mes:02d}"] = sumas.get(f"{anio}-{mes:02d}", 0) + abierta["millas"]
            abierta, signo = None, False
        elif NUMERO.match(linea) and aliados:
            nombre = aliados.pop(0)
            filas.append({"fecha": f"{anio}-{mes:02d}-01", "concepto": f"{nombre} (sin fecha en la página)",
                          "ruta": None, "tiquete": "", "millas": _millas(linea)})
            sumas[f"{anio}-{mes:02d}"] = sumas.get(f"{anio}-{mes:02d}", 0) + filas[-1]["millas"]
        elif RUIDO.match(linea):
            continue
        elif abierta is None and not NUMERO.match(linea):
            aliados.append(linea)
        else:
            sin_entender.append(linea)
    sin_entender += [f"{a} (sin millas)" for a in aliados]
    meses = {clave: total is not None and sumas.get(clave, 0) == total for clave, total in totales.items()}
    return {"filas": filas, "sinEntender": sin_entender, "meses": meses,
            "mesesSinDetalle": sorted(m for m, completo in meses.items() if not completo)}
