"""El control de saldos de un extracto: decide si lo leído cuadra, sin importar quién lo leyó.

Viene de una plantilla pública de n8n para extractos en PDF, pasada a Python y con pruebas:

- `numero` lee importes en cualquier formato (1.234,56 · 1,234.56 · (1.234,56) · 1.234,56-).
- `controlar` comprueba fila por fila que el saldo anterior más el movimiento dé el saldo de la fila, y que el
  saldo inicial más todos los movimientos dé el saldo final. Si el banco lista lo más reciente arriba, prueba
  también el orden inverso. Cada fila queda OK, DIFERENCIA, SIN SALDO o ERROR, y el extracto también.
- `unir_partes` junta lo leído por partes (un texto largo se lee en trozos que repiten unas líneas) sin repetir
  los movimientos del solape.

Solo un extracto en OK sigue a la copia de Excel y a la aprobación. El resto queda pendiente con su motivo.
"""

import re
from decimal import Decimal, InvalidOperation

CENTAVO = Decimal("0.01")
_LIMPIAR = re.compile(r"[^\d.,()\-]")
_MILES = {".": re.compile(r"\d{1,3}(\.\d{3})*"), ",": re.compile(r"\d{1,3}(,\d{3})*")}


def numero(valor):
    """El importe como Decimal con dos decimales, o None si no es un número que se pueda leer sin adivinar."""
    if valor is None or isinstance(valor, bool):
        return None
    if isinstance(valor, int | float | Decimal):
        try:
            return Decimal(str(valor)).quantize(CENTAVO)
        except InvalidOperation:
            return None
    texto = _LIMPIAR.sub("", str(valor))
    negativo = False
    if texto.startswith("(") and texto.endswith(")"):
        texto, negativo = texto[1:-1], True
    elif texto.endswith("-"):
        texto, negativo = texto[:-1], True
    elif texto.startswith("-"):
        texto, negativo = texto[1:], True
    if not texto or not re.fullmatch(r"[\d.,]+", texto) or not texto[0].isdigit():
        return None
    entero, decimales = _partir(texto)
    if entero is None:
        return None
    resultado = Decimal(f"{entero}.{decimales or '0'}").quantize(CENTAVO)
    return -resultado if negativo else resultado


def _partir(texto):
    """Separa la parte entera de los decimales. El separador decimal es el último, si deja uno o dos dígitos."""
    puntos, comas = texto.count("."), texto.count(",")
    if puntos and comas:
        decimal = "." if texto.rfind(".") > texto.rfind(",") else ","
    elif puntos == 1 or comas == 1:
        signo = "." if puntos else ","
        despues = len(texto) - texto.rfind(signo) - 1
        decimal = signo if despues in (1, 2) else None
        if despues > 3:
            return None, None  # 1.2345: no se sabe si son miles o decimales
    else:
        decimal = None
    if decimal:
        entero, decimales = texto.rsplit(decimal, 1)
        if not decimales.isdigit() or len(decimales) > 2:
            return None, None
    else:
        entero, decimales = texto, ""
    miles = "," if decimal == "." else "."
    if miles in entero:
        if not _MILES[miles].fullmatch(entero):
            return None, None
        entero = entero.replace(miles, "")
    return (entero, decimales) if entero.isdigit() else (None, None)


def _revisar(movimientos, inicial, signo, numerar):
    """El control de cada fila, en el orden dado. Después de una fila con saldo se sigue desde ese saldo."""
    filas, motivos, anterior = [], [], inicial
    for indice, m in enumerate(movimientos):
        importe, saldo = m.get("importe"), m.get("saldo")
        if m.get("error") or importe is None:
            filas.append("ERROR")
            motivos.append(f"fila {numerar(indice)}: {m.get('error') or 'el importe no se pudo leer'}")
            anterior = saldo
            continue
        esperado = None if anterior is None else anterior + signo * importe
        if saldo is None or esperado is None:
            filas.append("SIN SALDO")
        elif esperado == saldo:
            filas.append("OK")
        else:
            filas.append("DIFERENCIA")
            motivos.append(f"fila {numerar(indice)}: el saldo no encadena con el anterior")
        anterior = saldo if saldo is not None else esperado
    return filas, motivos


def controlar(movimientos, saldo_inicial=None, saldo_final=None, deuda=False):
    """Decide si el extracto cuadra. `deuda`: en una tarjeta el saldo es lo que se debe, y las compras lo suben."""
    movimientos = list(movimientos)
    if not movimientos:
        return {"estado": "SIN SALDO", "orden": "directo", "filas": [], "movimientos": [], "total": "SIN SALDO",
                "motivo": "El extracto no trae movimientos."}
    signo, cuantos = (-1 if deuda else 1), len(movimientos)
    directo = _revisar(movimientos, saldo_inicial, signo, lambda i: i + 1)
    inverso = _revisar(movimientos[::-1], saldo_inicial, signo, lambda i: cuantos - i)
    usar_inverso = inverso[0].count("DIFERENCIA") < directo[0].count("DIFERENCIA")
    filas, motivos = inverso if usar_inverso else directo
    ordenados = movimientos[::-1] if usar_inverso else movimientos

    if saldo_inicial is None or saldo_final is None or any(m.get("importe") is None for m in movimientos):
        total = "SIN SALDO"
    else:
        total = "OK" if saldo_inicial + signo * sum(m["importe"] for m in movimientos) == saldo_final else "DIFERENCIA"
    if total == "DIFERENCIA":
        motivos.append("el total no cuadra: el saldo inicial más los movimientos no da el saldo final")

    if "ERROR" in filas:
        estado = "ERROR"
    elif "DIFERENCIA" in filas or total == "DIFERENCIA":
        estado = "DIFERENCIA"
    elif total == "OK" or (saldo_inicial is not None and all(f == "OK" for f in filas)):
        estado = "OK"
    else:
        estado = "SIN SALDO"
        motivos.append("no hay saldos suficientes para comprobarlo: falta el saldo inicial, el final o el de cada fila")
    texto = "; ".join(motivos)
    motivo = "Cuadra fila por fila y en el total." if estado == "OK" else texto[:1].upper() + texto[1:] + "."
    return {"estado": estado, "orden": "inverso" if usar_inverso else "directo", "filas": filas,
            "movimientos": ordenados, "total": total, "motivo": motivo}


def _clave(m):
    descripcion = " ".join(str(m.get("descripcion") or "").upper().split())
    return (str(m.get("fecha")), descripcion, m.get("importe"), m.get("saldo"))


def _solape(anteriores, nuevos):
    """Cuántos movimientos del comienzo de `nuevos` repiten el final de `anteriores` (lo que se leyó dos veces)."""
    for k in range(min(len(anteriores), len(nuevos)), 0, -1):
        if [_clave(m) for m in anteriores[-k:]] == [_clave(m) for m in nuevos[:k]]:
            return k
    return 0


def unir_partes(partes):
    """Junta lo leído por partes. Solo se quita lo repetido en el borde entre partes, no dentro de una parte:
    dos compras iguales el mismo día son dos movimientos."""
    movimientos = []
    for parte in partes:
        nuevos = list(parte.get("movimientos") or [])
        movimientos.extend(nuevos[_solape(movimientos, nuevos):])
    primero = lambda campo, lista: next((p[campo] for p in lista if p.get(campo) is not None), None)
    return {"saldo_inicial": primero("saldo_inicial", partes), "saldo_final": primero("saldo_final", partes[::-1]),
            "moneda": primero("moneda", partes), "movimientos": movimientos}
