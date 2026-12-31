"""Lee un extracto bancario en PDF: el texto de cada página, el banco y los movimientos, con reglas fijas.

- Si el banco tiene reglas aquí (`BANCOS`), se lee sin modelo.
- Si no, no se adivina: el texto se parte en trozos que repiten unas líneas (`partir`), para que el núcleo lo
  transcriba con el modelo, con permiso. Lo que devuelve el modelo pasa por el mismo lector de números
  (`desde_modelo`).
- En los dos casos decide el control de saldos (`control_saldos.controlar`). Solo lo que cuadra se convierte al
  CSV que ya lee el lote de movimientos (`a_csv`) y sigue a la copia de Excel y a la aprobación.

Los bancos reales se agregan cuando haya un PDF real para mirar su forma, fuera del repositorio; antes hay que
saber si hace falta el extracto en archivo o basta lo que llega por Plaid (P-33). Hoy hay un banco inventado.
"""

import csv
import hashlib
import io
import re
from collections import Counter
from datetime import date

from control_saldos import numero
from pypdf import PdfReader

MAX_PAGINAS = 300
TAMANO, SOLAPE = 6000, 5  # como la plantilla: trozos de unos 6000 caracteres que repiten las últimas líneas


class PdfIlegible(Exception):
    """El archivo no es un PDF que se pueda abrir, tiene contraseña o es demasiado largo."""


def es_pdf(contenido):
    return contenido[:5] == b"%PDF-"


def texto_pdf(contenido):
    """El texto de cada página. Un PDF escaneado (solo imagen) devuelve páginas vacías."""
    try:
        lector = PdfReader(io.BytesIO(contenido))
        if lector.is_encrypted and not lector.decrypt(""):
            raise PdfIlegible("El PDF tiene contraseña.")
        if len(lector.pages) > MAX_PAGINAS:
            raise PdfIlegible(f"El PDF tiene más de {MAX_PAGINAS} páginas.")
        return [pagina.extract_text() or "" for pagina in lector.pages]
    except PdfIlegible:
        raise
    except Exception as error:  # el archivo viene de afuera: cualquier falla al abrirlo es «no se puede leer»
        raise PdfIlegible("El archivo no es un PDF que se pueda abrir.") from error


def partir(texto, tamano=TAMANO, solape=SOLAPE):
    """Trozos de hasta `tamano` caracteres, cortados en líneas enteras. Cada trozo repite las últimas `solape`
    líneas del anterior, para que un movimiento en el borde no se pierda; `unir_partes` quita lo repetido."""
    trozos, actual, largo = [], [], 0
    for linea in texto.splitlines():
        if actual and largo + len(linea) + 1 > tamano:
            trozos.append("\n".join(actual))
            actual = actual[-solape:] if solape else []
            largo = sum(len(l) + 1 for l in actual)
        actual.append(linea)
        largo += len(linea) + 1
    if actual:
        trozos.append("\n".join(actual))
    return trozos


def _fecha_iso(texto):
    try:
        valor = date.fromisoformat(str(texto or "").strip())
    except ValueError:
        return None
    return valor if valor.isoformat() == str(texto).strip() else None


def _cuenta(texto):
    bajo = texto.lower()
    halladas = [c for c, pista in (("corriente", "cuenta corriente"), ("tarjeta", "tarjeta")) if pista in bajo]
    return halladas[0] if len(halladas) == 1 else None


# --- Bancos con reglas fijas ----------------------------------------------------------------------

_FILA_PRUEBA = re.compile(r"^(\d{2})/(\d{2})/(\d{4})\s+(.+?)\s+(\S+)\s+(\S+)\s*$")
_EMPIEZA_CON_FECHA = re.compile(r"^\d{2}/\d{2}/\d{4}\b")


def _leer_banco_prueba(texto):
    """Banco inventado: fecha día/mes/año, descripción, importe con signo y saldo; números como 1.234,56."""
    def campo(nombre):
        hallado = re.search(rf"{nombre}:\s*(\S+)", texto)
        return hallado.group(1) if hallado else None

    movimientos = []
    for linea in texto.splitlines():
        linea = linea.strip()
        if not _EMPIEZA_CON_FECHA.match(linea):
            continue  # encabezados, pies de página y totales
        fila = _FILA_PRUEBA.match(linea)
        if not fila:
            movimientos.append({"fecha": None, "descripcion": linea[:200], "importe": None, "saldo": None,
                                "error": "la línea no trae importe y saldo"})
            continue
        dia, mes, anio, descripcion, importe, saldo = fila.groups()
        try:
            fecha = date(int(anio), int(mes), int(dia))
        except ValueError:
            fecha = None
        movimiento = {"fecha": fecha, "descripcion": descripcion.strip(), "importe": numero(importe),
                      "saldo": numero(saldo)}
        if fecha is None:
            movimiento["error"] = "la fecha no se pudo leer"
        elif movimiento["importe"] is None:
            movimiento["error"] = "el importe no se pudo leer"
        movimientos.append(movimiento)
    moneda = campo("Moneda")
    return {"cuenta": _cuenta(texto), "moneda": moneda.upper() if moneda else None,
            "saldo_inicial": numero(campo("Saldo inicial")), "saldo_final": numero(campo("Saldo final")),
            "movimientos": movimientos}


BANCOS = {
    "banco_prueba": {"nombre": "Banco Prueba (inventado)", "reconocer": re.compile(r"\bBANCO PRUEBA FICTICIO\b"),
                     "leer": _leer_banco_prueba},
}


def reconocer(texto):
    """El banco del extracto, si tiene reglas fijas. Si no se reconoce ninguno, o más de uno, None."""
    hallados = [clave for clave, banco in BANCOS.items() if banco["reconocer"].search(texto)]
    return hallados[0] if len(hallados) == 1 else None


def leer(banco, texto):
    return {"banco": banco, **BANCOS[banco]["leer"](texto)}


# --- Lo que transcribe el modelo --------------------------------------------------------------------

def desde_modelo(parte):
    """Convierte lo que transcribió el modelo de un trozo. El modelo copia los números como aparecen; aquí se
    leen. Un cargo es una salida de dinero y un abono una entrada; la fecha va como AAAA-MM-DD."""
    movimientos = []
    for crudo in (parte.get("movimientos") or [])[:2000]:
        if not isinstance(crudo, dict):
            continue
        cargo, abono = numero(crudo.get("cargo")), numero(crudo.get("abono"))
        if crudo.get("importe") not in (None, ""):
            importe = numero(crudo.get("importe"))
        elif cargo is None and abono is None:
            importe = None
        else:
            importe = (abs(abono) if abono is not None else 0) - (abs(cargo) if cargo is not None else 0)
        fecha = _fecha_iso(crudo.get("fecha"))
        movimiento = {"fecha": fecha, "descripcion": " ".join(str(crudo.get("descripcion") or "").split())[:200],
                      "importe": importe, "saldo": numero(crudo.get("saldo"))}
        if fecha is None:
            movimiento["error"] = "la fecha no se pudo leer"
        movimientos.append(movimiento)
    moneda = str(parte.get("moneda") or "").strip().upper()[:3]
    cuenta = parte.get("cuenta") if parte.get("cuenta") in ("corriente", "tarjeta") else None
    return {"saldo_inicial": numero(parte.get("saldo_inicial")), "saldo_final": numero(parte.get("saldo_final")),
            "moneda": moneda or None, "cuenta": cuenta, "movimientos": movimientos}


# --- Al CSV que ya lee el lote ----------------------------------------------------------------------

COLUMNAS = ["id", "fecha", "descripcion", "importe", "moneda", "saldo"]


def a_csv(movimientos, cuenta, moneda, saldo_inicial=None):
    """El CSV interno del lote (`t4.leer_csv`), en orden de fecha. El identificador sale del contenido, así el
    mismo movimiento recibido otra vez tiene el mismo id. En la cuenta corriente, el saldo de la fila que no lo
    trae se calcula desde el inicial (el control ya comprobó que cuadra)."""
    salida = io.StringIO()
    escritor = csv.writer(salida, lineterminator="\n")
    escritor.writerow(COLUMNAS)
    vistas, saldo = Counter(), saldo_inicial
    for m in movimientos:
        contenido = (cuenta, m["fecha"].isoformat(), m["descripcion"], str(m["importe"]))
        vistas[contenido] += 1
        resumen = hashlib.sha256("|".join([*contenido, str(vistas[contenido])]).encode()).hexdigest()[:6]
        if cuenta == "corriente":
            saldo = m["saldo"] if m.get("saldo") is not None else (saldo + m["importe"] if saldo is not None else None)
        escritor.writerow([f"P-{m['fecha']:%Y%m%d}-{resumen}", m["fecha"].isoformat(), m["descripcion"],
                           f"{m['importe']:.2f}", moneda, f"{saldo:.2f}" if cuenta == "corriente" and saldo is not None
                           else ""])
    return salida.getvalue().encode("utf-8")
