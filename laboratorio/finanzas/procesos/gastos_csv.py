"""Lee la exportación en CSV del módulo de gastos: una fila normalizada por gasto. Sin modelo.

El módulo reúne los cargos del banco y lo que registra cada persona, con el estado del recibo, la categoría y el
PO. Todavía no es la fuente que manda: hoy manda el libro del Project Manager. Mientras no haya lectura por API, la exportación la hace una persona con el botón
«Export CSV» y la deja en una carpeta fuera del repositorio.

Las columnas se reconocen por su nombre (`COLUMNAS`). Lo que no se reconoce se informa en `sin_reconocer`; lo que
falta, en `faltan`. Sin fecha o sin valor no se lee nada: no se adivina. La forma exacta del archivo real se
confirma con la primera exportación.

Cada cargo queda una sola vez. Si se repite, cuenta el estado más pendiente (`repetidos`). Sin identificador, la huella
sale del contenido y no del número de fila; dos cargos iguales se conservan, porque pueden ser dos compras
(`iguales_sin_id`). Un identificador en dos cargos distintos tampoco esconde ninguno (`ids_en_conflicto`).

Lo que el archivo no dice por sí solo se declara al lado, en `fuente.json`: la compañía, el formato de la fecha y qué
signo llevan los cargos. Si hace falta y no está, no se adivina: `falta_declarar` dice qué escribir y el corte se detiene.
"""

import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

from control_saldos import numero

# Campo normalizado → nombres de columna que se aceptan (en minúsculas).
COLUMNAS = {
    "id": ("id", "expense id", "transaction id"),
    "fecha": ("date", "transaction date", "fecha"),
    "comercio": ("expense", "merchant", "vendor", "description", "name", "comercio"),
    "tarjeta": ("account", "card", "cuenta", "tarjeta"),
    "persona": ("person", "cardholder", "card holder", "user", "persona"),
    "categoria": ("category", "categoria", "categoría"),
    "po": ("po", "po number", "purchase order"),
    "importe": ("amount", "total", "importe", "valor"),
    "moneda": ("currency", "moneda"),
    "estado": ("status", "receipt status", "estado"),
    "origen": ("source", "type", "origen"),
}
OPCIONALES = ("id",)
FECHAS = ("%Y-%m-%d", "%b %d, %Y", "%B %d, %Y")
CON_BARRAS = {"mes/dia": "%m/%d/%Y", "dia/mes": "%d/%m/%Y"}  # 03/04/2026 vale en los dos: decide lo declarado
DECLARACION = "fuente.json"
DECLARABLES = {"formato_fecha": tuple(CON_BARRAS), "signo_del_cargo": ("negativo", "positivo")}
POR_QUE = {"formato_fecha": "hay fechas que se pueden leer de dos maneras",
           "signo_del_cargo": "hay importes con los dos signos y no se sabe cuál es un cargo y cuál un reembolso"}
# Cómo dice el módulo el estado del recibo → cómo lo usa el agente. El orden importa: se toma el primero que aparece.
RECIBO = (("falta", ("waiting for the receipt", "waiting for receipt", "missing receipt", "pending_receipt",
                     "pending receipt")),
          ("espera_cargo", ("waiting for charge", "waiting for the charge", "pending_charge")),
          ("descartado", ("dismissed",)))
# Los otros estados del ERP, comparados enteros → el estado del recibo y qué se hace con él. Propuesto: lo valida el
# Project Manager. Uno que no esté aquí ni arriba queda como «otro», sin trato: desconocido, con aviso.
OTROS_ESTADOS = {"amount mismatch": ("otro", "importe_distinto"), "needs review": ("otro", "por_revisar"),
                 "matched without receipt": ("otro", "sin_recibo_aceptado"), "updated mismatch": ("tiene", "")}
# Movimientos que quizá nunca tengan recibo, por el texto del banco. Propuesto (P-64).
APARTE = (("pago_tarjeta", re.compile(r"\bpayment\b.{0,5}\bthank\b|\bauto ?pay\b|\b(automatic|online|mobile|credit card) payment\b"
                                      r"|\bpago de tarjeta\b", re.I)),
          ("interes", re.compile(r"\binterest charged?\b|\bpurchase interest\b|\bintereses\b", re.I)))
PREFIJO = "huella2-"  # sin identificador. Las «huella-» de antes no llevaban compañía ni moneda
CON_RECIBO = "matched"  # se compara entero: «Unmatched» o «Refund matched» no dicen que el recibo esté
AMBIGUA = "ambigua"
PRIORIDAD = ("falta", "espera_cargo", "otro", "tiene", "descartado")  # si un cargo llega dos veces, gana lo pendiente


def _con_forma(texto, forma):
    try:
        return datetime.strptime(texto, forma).date().isoformat()
    except ValueError:
        return None


def _fecha(texto, formato=None):
    """La fecha en ISO, `None` si no se puede leer o `AMBIGUA` si vale en dos formatos y ninguno está declarado."""
    texto = str(texto or "").strip()
    for forma in FECHAS:
        if leida := _con_forma(texto[:10] if forma == "%Y-%m-%d" else texto, forma):
            return leida
    formas = [CON_BARRAS[formato]] if formato else CON_BARRAS.values()
    posibles = {leida for forma in formas if (leida := _con_forma(texto, forma))}
    return AMBIGUA if len(posibles) > 1 else next(iter(posibles), None)


def _recibo(estado):
    """El estado del recibo y su trato: por revisar, aceptado sin recibo o nada."""
    texto = " ".join(str(estado or "").lower().split())
    if texto == CON_RECIBO:
        return "tiene", ""
    if conocido := OTROS_ESTADOS.get(texto.replace("_", " ")):
        return conocido
    return next((nombre for nombre, formas in RECIBO if any(f in texto for f in formas)), "otro"), ""


def declaracion(ruta):
    """Lo que `fuente.json` dice de esta exportación, y lo que no se entiende de él."""
    archivo = Path(ruta).with_name(DECLARACION)
    if not archivo.is_file():
        return {}, []
    try:
        dice = json.loads(archivo.read_text(encoding="utf-8"))
    except ValueError:
        dice = None
    if not isinstance(dice, dict):
        return {}, [f"{DECLARACION} no se entiende"]
    malas = [c for c, valores in DECLARABLES.items() if dice.get(c) not in (None, *valores)]
    return ({c: v for c, v in dice.items() if c not in malas},
            [f"{c} tiene que ser {' o '.join(f'«{v}»' for v in DECLARABLES[c])}" for c in malas])


def falta_declarar(leido):
    """Lo que alguien tiene que escribir en `fuente.json` antes de usar este archivo, o `None`."""
    faltas = [*leido["mal_declarado"], *(f"{c} ({' o '.join(f'«{v}»' for v in DECLARABLES[c])}), porque {POR_QUE[c]}"
                                         for c in leido["sin_declarar"])]
    return f"Falta aclarar en {DECLARACION}, junto a la exportación: {'; '.join(faltas)}." if faltas else None


def _clasificar(gastos, signo):
    """Pone en cada gasto si es un cargo, un reembolso, un pago de tarjeta o un interés. Devuelve si faltó el signo.

    Un recibo que espera su cargo no cuenta para el signo: lo escribió una persona, no el banco.
    """
    for g in gastos:
        g["tipo"] = "cargo" if g["recibo"] == "espera_cargo" else next(
            (tipo for tipo, forma in APARTE if forma.search(g["comercio"])), "cargo")
    del_banco = [g for g in gastos if g["tipo"] == "cargo" and g["recibo"] != "espera_cargo" and numero(g["importe"])]
    if signo is None:
        return len({g["importe"].startswith("-") for g in del_banco}) > 1
    for g in del_banco:
        if g["importe"].startswith("-") != (signo == "negativo"):
            g["tipo"] = "reembolso"
    return False


def _ultimos4(cuenta):
    digitos = re.findall(r"\d{4}", str(cuenta or ""))
    return digitos[-1] if digitos else ""


def _huella(gasto, vez=1):
    contenido = json.dumps([gasto["compania"], gasto["fecha"], gasto["comercio"], gasto["tarjeta"], gasto["importe"],
                            gasto["moneda"].upper(), vez])
    return hashlib.sha256(contenido.encode()).hexdigest()[:12]


def _una_vez(gastos):
    """Los gastos sin repetir, cada uno con un identificador que no depende del orden del archivo, y los avisos."""
    grupos, huellas_del_id = defaultdict(list), defaultdict(set)
    for gasto in gastos:
        huella = _huella(gasto)
        grupos[gasto["id"], huella].append(gasto)
        huellas_del_id[gasto["id"]].add(huella)
    unicos, avisos = [], Counter(repetidos=0, iguales_sin_id=0)
    avisos["ids_en_conflicto"] = sum(1 for i, huellas in huellas_del_id.items() if i and len(huellas) > 1)
    for (ident, huella), grupo in grupos.items():
        # El orden dentro del grupo sale del contenido, no de la posición en el archivo.
        grupo.sort(key=lambda g: (PRIORIDAD.index(g["recibo"]), json.dumps(g, sort_keys=True)))
        if ident:
            avisos["repetidos"] += len(grupo) - 1
            unicos.append({**grupo[0], "id": ident if len(huellas_del_id[ident]) == 1 else f"{ident}-{huella}"})
        else:
            avisos["iguales_sin_id"] += len(grupo) - 1
            unicos += [{**g, "id": f"{PREFIJO}{_huella(g, vez)}"} for vez, g in enumerate(grupo, 1)]
    return unicos, dict(avisos)


def leer(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        filas, encabezados = list(lector), [e for e in (lector.fieldnames or []) if e is not None]
    mapa, usados = {}, set()
    for campo, nombres in COLUMNAS.items():
        columna = next((e for e in encabezados if (e or "").strip().lower() in nombres and e not in usados), None)
        if columna is not None:
            mapa[campo] = columna
            usados.add(columna)
    dice, mal = declaracion(ruta)
    resultado = {"gastos": [], "ilegibles": 0, "fechas_ambiguas": 0, "mal_declarado": mal, "sin_declarar": [], "repetidos": 0, "iguales_sin_id": 0, "ids_en_conflicto": 0, "sin_cargo_o_abono": 0, "columnas": encabezados,
                 "sin_reconocer": [e for e in encabezados if e not in usados],
                 "faltan": [c for c in COLUMNAS if c not in mapa and c not in OPCIONALES]}
    if "fecha" not in mapa or "importe" not in mapa:
        return resultado
    for fila in filas:
        def de(campo, fila=fila):
            return str(fila.get(mapa[campo]) or "").strip() if campo in mapa else ""
        fecha, importe = _fecha(de("fecha"), dice.get("formato_fecha")), numero(de("importe"))
        if fecha == AMBIGUA:
            resultado["fechas_ambiguas"] += 1
            continue
        if fecha is None or importe is None:
            resultado["ilegibles"] += 1
            continue
        recibo, trato = _recibo(de("estado"))
        resultado["gastos"].append({
            "id": de("id"), "compania": str(dice.get("compania") or ""), "fecha": fecha, "comercio": de("comercio"),
            "tarjeta": _ultimos4(de("tarjeta")), "persona": de("persona"), "categoria": de("categoria"), "po": de("po"),
            "importe": str(importe), "moneda": de("moneda"), "estado": de("estado"), "recibo": recibo, "trato": trato,
            "origen": de("origen")})
    sin_signo = _clasificar(resultado["gastos"], dice.get("signo_del_cargo"))
    resultado["sin_declarar"] = [c for c, falta in (("formato_fecha", resultado["fechas_ambiguas"]), ("signo_del_cargo", sin_signo))
                                 if falta and not any(m.startswith(c) for m in mal)]
    gastos, avisos = _una_vez(resultado["gastos"])
    # La fuente que no dice si es cargo o abono lo declara: un reembolso puede estar contado como pendiente.
    sin_distinguir = len(gastos) if dice.get("distingue_abonos") is False else 0
    return {**resultado, **avisos, "sin_cargo_o_abono": sin_distinguir, "gastos": gastos}


def mas_reciente(ruta):
    """La exportación más nueva de una carpeta, o el archivo mismo si se indica uno."""
    ruta = Path(ruta)
    if ruta.is_file():
        return ruta
    archivos = sorted(ruta.glob("*.csv"), key=lambda a: a.stat().st_mtime) if ruta.is_dir() else []
    return archivos[-1] if archivos else None
