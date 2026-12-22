"""Lee la exportación en CSV del módulo de gastos: una fila normalizada por gasto. Sin modelo.

El módulo reúne los cargos del banco y lo que registra cada persona, con el estado del recibo, la categoría y el
PO. Todavía no es la fuente que manda: hoy manda el libro del Project Manager. Mientras no haya lectura por API, la exportación la hace una persona con el botón
«Export CSV» y la deja en una carpeta fuera del repositorio.

Las columnas se reconocen por su nombre (`COLUMNAS`). Lo que no se reconoce se informa en `sin_reconocer`; lo que
falta, en `faltan`. Sin fecha o sin valor no se lee nada: no se adivina. La forma exacta del archivo real se
confirma con la primera exportación.
"""

import csv
import hashlib
import re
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
FECHAS = ("%Y-%m-%d", "%b %d, %Y", "%B %d, %Y", "%m/%d/%Y", "%d/%m/%Y")
# Cómo dice el módulo el estado del recibo → cómo lo usa el agente. El orden importa: se toma el primero que aparece.
RECIBO = (("falta", ("waiting for the receipt", "waiting for receipt", "missing receipt", "pending_receipt",
                     "pending receipt")),
          ("espera_cargo", ("waiting for charge", "waiting for the charge", "pending_charge")),
          ("descartado", ("dismissed",)),
          ("tiene", ("matched",)))


def _fecha(texto):
    texto = str(texto or "").strip()
    for forma in FECHAS:
        try:
            return datetime.strptime(texto[:10] if forma == "%Y-%m-%d" else texto, forma).date().isoformat()
        except ValueError:
            continue
    return None


def _recibo(estado):
    texto = str(estado or "").strip().lower()
    return next((nombre for nombre, formas in RECIBO if any(f in texto for f in formas)), "otro")


def _ultimos4(cuenta):
    digitos = re.findall(r"\d{4}", str(cuenta or ""))
    return digitos[-1] if digitos else ""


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
    resultado = {"gastos": [], "ilegibles": 0, "columnas": encabezados,
                 "sin_reconocer": [e for e in encabezados if e not in usados],
                 "faltan": [c for c in COLUMNAS if c not in mapa and c not in OPCIONALES]}
    if "fecha" not in mapa or "importe" not in mapa:
        return resultado
    for i, fila in enumerate(filas):
        def de(campo, fila=fila):
            return str(fila.get(mapa[campo]) or "").strip() if campo in mapa else ""
        fecha, importe = _fecha(de("fecha")), numero(de("importe"))
        if fecha is None or importe is None:
            resultado["ilegibles"] += 1
            continue
        huella = hashlib.sha256("|".join([str(i), fecha, de("comercio"), de("tarjeta"), str(importe)]).encode()).hexdigest()[:12]
        resultado["gastos"].append({
            "id": de("id") or f"fila-{huella}", "fecha": fecha, "comercio": de("comercio"),
            "tarjeta": _ultimos4(de("tarjeta")), "persona": de("persona"), "categoria": de("categoria"), "po": de("po"),
            "importe": str(importe), "moneda": de("moneda"), "estado": de("estado"), "recibo": _recibo(de("estado")),
            "origen": de("origen")})
    return resultado


def mas_reciente(ruta):
    """La exportación más nueva de una carpeta, o el archivo mismo si se indica uno."""
    ruta = Path(ruta)
    if ruta.is_file():
        return ruta
    archivos = sorted(ruta.glob("*.csv"), key=lambda a: a.stat().st_mtime) if ruta.is_dir() else []
    return archivos[-1] if archivos else None
