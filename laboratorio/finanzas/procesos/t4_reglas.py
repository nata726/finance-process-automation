"""Las reglas de categorización de Inflight LLC, como las describe el modelo (secciones 3 y 9.7).

El orden y las condiciones están aquí. Los textos, las cuentas, los importes y los umbrales están
en un archivo de configuración: el del repositorio es inventado. Lo que la configuración no trae
no se supone: la fila queda con una duda para Daniel. El modelo está sin validar.
"""

import re
from collections import Counter
from datetime import date
from decimal import Decimal, InvalidOperation

from t4 import LoteDetenido

SIN = "SIN CLASIFICAR"
HOJAS = {"tarjeta": "CC", "corriente": "ChK"}
CAMPOS = {"id", "hoja", "patron", "sentido", "importes", "hasta", "tabla", "dia_de_corte", "banco", "I", "J", "K", "L",
          "L_despues", "M", "N", "duda"}
SECCIONES = {"version", "formato", "titulares", "titular_a", "titulares_internos", "titulares_a_mano", "corriente", "cuentas", "catalogo", "reglas",
             "umbrales", "palabras", "banco", "marcas", "suscripciones_en_colombia", "nube_en_colombia",
             "proveedores_de_suscripciones", "supresion"}
CUENTAS_CON_PAPEL = {"suscripciones", "servicios", "desarrollo", "nube", "fotografia", "colombia"}


class ConfiguracionInvalida(LoteDetenido):
    """La configuración tiene un error: no se categoriza nada con ella."""


class Configuracion:
    def __init__(self, cruda):
        self.cruda = cruda
        try:
            self._revisar(cruda)
        except (re.error, KeyError, TypeError, AttributeError, InvalidOperation, ValueError) as error:
            raise ConfiguracionInvalida(f"reglas: {type(error).__name__}: {error}") from error

    def _revisar(self, c):
        if faltan := SECCIONES - set(c):
            raise ConfiguracionInvalida(f"reglas: faltan {', '.join(sorted(faltan))}")
        if not c["titulares"]:
            raise ConfiguracionInvalida("reglas: no hay titulares de tarjeta")
        if faltan := CUENTAS_CON_PAPEL - set(c["cuentas"]):
            raise ConfiguracionInvalida(f"reglas: faltan las cuentas {', '.join(sorted(faltan))}")
        self.umbrales = {u: None if v is None else Decimal(v) for u, v in c["umbrales"].items()}
        self.reglas = []
        for r in c["reglas"]:
            if sobran := set(r) - CAMPOS:
                raise ConfiguracionInvalida(f"{r.get('id')}: no se reconoce {', '.join(sorted(sobran))}")
            if r["hoja"] not in HOJAS.values() or r.get("sentido") not in (None, "cargo", "abono"):
                raise ConfiguracionInvalida(f"{r['id']}: la hoja o el sentido no son válidos")
            if "J" not in r and "duda" not in r:
                raise ConfiguracionInvalida(f"{r['id']}: no dice la cuenta ni la duda")
            if "hasta" in r and r["hasta"] not in self.umbrales:
                raise ConfiguracionInvalida(f"{r['id']}: el umbral {r['hasta']} no existe")
            self._en_catalogo(r["id"], r, c["catalogo"])
            self.reglas.append({**r, "patron": re.compile(r["patron"]),
                                **({"importes": {Decimal(i) for i in r["importes"]}} if "importes" in r else {}),
                                **({"tabla": {Decimal(i): p for i, p in r["tabla"].items()}} if "tabla" in r else {})})
        for salida in (*c["palabras"], *c["banco"].values()):
            self._en_catalogo(salida.get("id", "R-140"), salida, c["catalogo"])
        for papel, cuenta in c["cuentas"].items():
            self._en_catalogo(f"cuenta «{papel}»", {"J": cuenta}, c["catalogo"])
        self.marcas = [(re.compile(m["patron"]), m["marca"]) for m in c["marcas"]]

    @staticmethod
    def _en_catalogo(quien, r, catalogo):
        """INV-04: el texto tiene que ser idéntico al del catálogo, con sus espacios."""
        if r.get("J") and r["J"] not in catalogo:
            raise ConfiguracionInvalida(f"{quien}: la cuenta no está en el catálogo, tal como está escrita")
        if r.get("K") and r["K"] not in catalogo.get(r.get("J"), []):
            raise ConfiguracionInvalida(f"{quien}: la subcuenta no está en el catálogo")


def normalizar(texto):
    """Quita lo que cambia entre dos cargos del mismo comercio. La función real está por recibir (HD-03)."""
    return " ".join(re.sub(r"[#*]|\b[\dX-]*\d[\dX-]*\b", " ", texto.upper()).split())


# --- Cuenta, subcuenta y proveedor -------------------------------------------------------------

def _regla_fija(f, conf, dudas):
    """N1: la primera regla que coincide. Una que depende de un umbral sin fijar se salta y lo dice."""
    texto, hoja = f["descripcion"].upper(), HOJAS[f["cuenta"]]
    for r in conf.reglas:
        if r["hoja"] != hoja or not (hallado := r["patron"].search(texto)):
            continue
        if r.get("sentido") and (f["importe"] < 0) != (r["sentido"] == "cargo"):
            continue
        if "banco" in r and r["banco"] != f["banco"]:
            continue
        if "importes" in r and f["importe"] not in r["importes"]:
            continue
        if "tabla" in r and f["importe"] not in r["tabla"]:
            continue
        if "hasta" in r:
            umbral = conf.umbrales[r["hasta"]]
            if umbral is None:
                dudas.append(f"{r['id']}: falta fijar el umbral {r['hasta']}")
                continue
            if abs(f["importe"]) > umbral:
                continue
        salida = {c: r.get(c, "") for c in "IJKLMN"}
        if "tabla" in r:
            salida["L"] = r["tabla"][f["importe"]]
        if "dia_de_corte" in r and f["fecha"].day > r["dia_de_corte"]:
            salida["L"] = r["L_despues"]
        for nombre, valor in hallado.groupdict().items():
            salida["N"] = salida["N"].replace("{" + nombre + "}", valor or "")
        if "duda" in r:
            dudas.append(f"{r['id']}: {r['duda']}")
        return {**salida, "J": salida["J"] or SIN, "regla": r["id"]}
    return None


def _historial(f, libro):
    """N2: lo que más se usó para la misma descripción. Con un empate no se elige."""
    clave = normalizar(f["descripcion"])
    usos = Counter((v["J"], v["K"], v["L"]) for v in libro if v["cuenta"] == f["cuenta"] and v["J"] not in ("", SIN)
                   and normalizar(v["descripcion"]) == clave) if clave else Counter()
    return [uso for uso, n in usos.items() if n == max(usos.values())]


def _categorizar(f, libro, conf, dudas):
    vacia = dict.fromkeys("IJKLMN", "")
    if fija := _regla_fija(f, conf, dudas):
        return fija
    dudas.clear()  # ninguna regla fija se aplicó: un umbral pendiente ya no cambia nada
    if f["cuenta"] == "tarjeta" and f["importe"] > 0:
        dudas.append("R-199: es un abono en la tarjeta y no hay una regla escrita (H-10)")
        return {**vacia, "J": SIN, "regla": "R-199"}
    modas = _historial(f, libro)
    if len(modas) == 1:
        return {**vacia, **dict(zip("JKL", modas[0])), "regla": "R-130"}
    if modas:
        dudas.append("R-130b: el historial empata entre dos categorías")
        return {**vacia, "J": SIN, "regla": "R-130b"}
    for p in conf.cruda["palabras"]:
        if p["texto"] in f["descripcion"].upper():
            return {**vacia, "J": p["J"], "K": p.get("K", ""), "regla": "R-140"}
    if f["cuenta"] == "tarjeta" and f["banco"] in conf.cruda["banco"]:
        b = conf.cruda["banco"][f["banco"]]
        dudas.append(f"{b['id']}: solo se usó la categoría del banco")
        return {**vacia, "J": b["J"], "K": b.get("K", ""), "regla": b["id"]}
    if f["cuenta"] == "tarjeta" and f["banco"]:
        dudas.append("R-157: esa categoría del banco no tiene una cuenta")
        return {**vacia, "J": SIN, "regla": "R-157"}
    dudas.append("R-199: movimiento sin una regla")
    return {**vacia, "J": SIN, "regla": "R-199"}


# --- Marcas y unidad de negocio -----------------------------------------------------------------

def _marcas(f, conf, titular):
    """R-161 a R-164. Un PO «ADM» nunca se asigna aquí: solo lo pone Daniel (R-160)."""
    if f["cuenta"] == "corriente":
        return {"recibo": "", "po": "Internal", "auxiliares": "Internal"}
    c = conf.cruda
    if titular in c["titulares_internos"] or f["J"] in (c["cuentas"]["suscripciones"], c["cuentas"]["servicios"]):
        return {"recibo": "Yes", "po": "Internal", "auxiliares": "Internal"}
    return {"recibo": "", "po": "", "auxiliares": "No Info" if titular else ""}


def _unidad(f, conf, titular, dudas):
    """R-170 a R-179. Es una etiqueta contable, no el lugar de la compra."""
    c, cuentas = conf.cruda, conf.cruda["cuentas"]
    if f["cuenta"] == "corriente":
        return {cuentas["fotografia"]: "Dubai", cuentas["colombia"]: "Colombia"}.get(f["J"], "USA")
    if "Colombia" in f["K"]:
        return "Colombia"
    if not titular:
        return SIN
    if titular != c["titular_a"]:
        if titular in c["titulares_a_mano"]:
            dudas.append("R-177: la unidad de este titular se decide a mano")
        return "USA"
    if f["J"] == cuentas["desarrollo"] or (f["J"] == cuentas["suscripciones"] and f["L"] in c["suscripciones_en_colombia"]) \
            or (f["J"] == cuentas["nube"] and f["L"] in c["nube_en_colombia"]):
        return "Colombia"
    return "USA"


def clasificar(f, libro, conf):
    """Todo lo que lleva una fila nueva, con la regla que lo decidió y las dudas para Daniel."""
    dudas = []
    f = {**f, **_categorizar(f, libro, conf, dudas)}
    f["L"] = next((marca for patron, marca in conf.marcas if patron.search(f["descripcion"].upper())), f["L"])
    titular = conf.cruda["titulares"].get(f["tarjeta"], "") if f["cuenta"] == "tarjeta" else conf.cruda["corriente"]["pic"]
    if not titular:
        dudas.append("R-169 y R-179: la tarjeta no está en la tabla de titulares")
    f.update(titular=titular, color="naranja", nota="", **_marcas(f, conf, titular))
    f["unidad"] = _unidad(f, conf, titular, dudas)
    if f["cuenta"] == "tarjeta":
        if not f["L"] and not dudas:
            dudas.append("R-139: no se identifica el proveedor")
        if f["J"] == conf.cruda["cuentas"]["suscripciones"] and f["L"] and f["L"] not in conf.cruda["proveedores_de_suscripciones"]:
            f.update(color="azul", nota="NEW")
            dudas.append("R-207: proveedor nuevo de suscripciones")
    if f["L"] and f["L"] not in conf.cruda["supresion"] and any(v["amarilla"] and v["L"] == f["L"] for v in libro):
        dudas.append("R-205: ese proveedor tiene una fila en amarillo. ¿Va también en amarillo?")
    return {**f, "dudas": dudas}


# --- Selección ----------------------------------------------------------------------------------

def clave_aplazada(f):
    """Para reconocer una fila que se aplazó sin importe y vuelve con él."""
    return f["cuenta"], f"{f['fecha'].isoformat()}|{f['descripcion']}"


def _firma(f):
    return f["cuenta"], f["fecha"], f["descripcion"], f["importe"]


def decidir(filas, libro, conf, hoy, vistas=frozenset(), decisiones=None):
    """R-002 a R-007: cada fila entra, ya estaba o espera. Ninguna se pierde sin decirlo.

    `vistas` son las aplazadas en otro ciclo. `decisiones`, lo que respondió una persona:
    «confirmar» la deja entrar y «cerrar» la omite.
    """
    decisiones = decisiones or {}
    en_libro = Counter(_firma(v) for v in libro)
    corte = {c: max((v["fecha"] for v in libro if v["cuenta"] == c), default=date.min) for c in HOJAS}
    repetidas, nuevas = Counter(), Counter()
    salida = []

    def esperar(f, regla, motivo):
        if decisiones.get(f["id"]) == "cerrar":
            return {**f, "disposicion": "omitido", "regla": regla, "motivo": "lo omitió una persona", "dudas": []}
        return {**f, "disposicion": "pendiente", "regla": regla, "motivo": motivo, "dudas": []}

    for f in filas:
        firma, confirmada = _firma(f), decisiones.get(f["id"]) == "confirmar"
        if f["importe"] is None:
            salida.append(esperar(f, "R-002", "todavía no tiene importe"))
            continue
        if f["fecha"] >= hoy:
            salida.append(esperar(f, "R-003", "el día no ha cerrado"))
            continue
        if repetidas[firma] < en_libro[firma]:
            repetidas[firma] += 1
            salida.append({**f, "disposicion": "repetido", "regla": "R-005", "motivo": "ya está en el libro", "dudas": []})
            continue
        if not confirmada:
            if en_libro[firma]:
                salida.append(esperar(f, "R-005", "el banco trae más filas iguales que el libro"))
                continue
            if f["fecha"] <= corte[f["cuenta"]] and clave_aplazada(f) not in vistas:
                salida.append(esperar(f, "R-004", "es anterior a lo último del libro y no está en él"))
                continue
            grande = conf.umbrales.get("U-06")
            if nuevas[firma] and (grande is None or abs(f["importe"]) >= grande):
                salida.append(esperar(f, "R-006", "es idéntica a otra del mismo extracto"))
                continue
        nuevas[firma] += 1
        f = clasificar(f, libro, conf)
        if confirmada:
            f["dudas"] = []
        salida.append({**f, "disposicion": "nuevo", "motivo": f["regla"], "categoria": f["J"]})
    return salida


# --- Qué está programado y qué no ---------------------------------------------------------------

def _cobertura():
    si, valor, fuera, no = "programada", "espera un valor", "no aplica al programa", "sin programar"
    t = {r: (si, "") for r in (
        *(f"R-{n:03d}" for n in (2, 3, 4, 5, 6, 7, 99)), *(f"R-{n}" for n in (*range(101, 130), 130, 140, *range(151, 158), 199)),
        *(f"R-{n}" for n in (131, 132, 133, 139, 161, 162, 163, 164, 169, *range(170, 180), 201, 202, 203, 204, 205, 207, 208)),
        "R-101b", "R-103b", "R-107b", "R-109b", "R-115b", "R-120b", "R-127b", "R-130b", "R-175b")}
    t["R-001"] = (si, "al recoger los archivos: uno marcado «Processed -» no se abre")
    t["R-160"] = (si, "una fila existente no se toca y el programa nunca asigna un ADM")
    t["R-206"] = (si, "entra en naranja con su pregunta; el amarillo lo pone Daniel")
    t["R-209"] = t["R-299"] = (si, "los rellenos existentes se conservan")
    t["R-134"] = (no, "necesita el recibo (P-T4-35)")
    t["R-185"] = t["R-186"] = t["R-189"] = (no, "dichas para el módulo de gastos; falta que Daniel diga si aplican")
    t |= {f"U-{n:02d}": (si, "con el valor de la configuración") for n in (1, 2, 3, 4, 5, 8)}
    t["U-07"] = (fuera, "el caso va siempre a «Ask My Accountant»")
    t |= {u: (valor, "nadie lo ha fijado: la fila se pregunta") for u in ("U-06", "U-09", "U-10")}
    return t


COBERTURA = _cobertura()
