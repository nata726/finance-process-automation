"""Un lote ficticio de categorización, de los CSV a la copia verificada del libro.

Sin modelo de lenguaje y sin red. Los pasos son `preparar`, `conciliar`, `publicar`
y `verificar`; `ejecutar` los encadena. Quien conduce, sea una persona, una tarea
programada o un agente, no elige categorías, no escribe en el libro y no se
autoriza a sí mismo: cada paso vuelve a comprobar todo lo que necesita.
"""

import argparse
import csv
import fcntl
import hashlib
import json
import os
import re
import sqlite3
import sys
from collections import Counter
from contextlib import closing
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comun"))

from comparar import evaluar  # noqa: E402
from escritores import EstructuraNoAdmitida, insertar_con_edicion_localizada  # noqa: E402
from inventario import leer_hoja  # noqa: E402

HOJA = "Movimientos"
COPIA = "copia.xlsx"
CUENTAS = ("tarjeta", "corriente")
COLUMNAS = ["id", "fecha", "descripcion", "importe", "moneda", "saldo"]
ENCABEZADO = {"A": "Id", "B": "Cuenta", "C": "Fecha", "D": "Descripción", "E": "Importe", "F": "Categoría"}
DIA_CERO = date(1899, 12, 30)
IMPORTE = re.compile(r"-?\d{1,12}\.\d{2}")


class LoteDetenido(Exception):
    """La entrada no se reconoce o no cuadra. No se prepara nada."""


def huella(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


# --- Lectura ------------------------------------------------------------------------------

def _importe(texto, donde):
    if not IMPORTE.fullmatch(texto):
        raise LoteDetenido(f"{donde}: importe no reconocido")
    return Decimal(texto)


def _fecha(texto, donde):
    try:
        valor = date.fromisoformat(texto)
    except ValueError:
        valor = None
    if valor is None or valor.isoformat() != texto:
        raise LoteDetenido(f"{donde}: fecha no reconocida")
    return valor


def leer_csv(ruta, cuenta):
    filas, saldo_anterior = [], None
    with open(ruta, encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo, strict=True)
        if lector.fieldnames != COLUMNAS:
            raise LoteDetenido(f"{cuenta}: las columnas no son las esperadas")
        for numero, cruda in enumerate(lector, start=2):
            donde = f"{cuenta}, línea {numero}"
            if None in cruda or None in cruda.values():
                raise LoteDetenido(f"{donde}: número de columnas distinto")
            if cruda["moneda"] != "USD":
                raise LoteDetenido(f"{donde}: moneda no admitida")
            fila = {"cuenta": cuenta, "id": cruda["id"].strip(), "fecha": _fecha(cruda["fecha"], donde),
                    "descripcion": cruda["descripcion"],
                    "importe": _importe(cruda["importe"], donde) if cruda["importe"] else None}
            if cuenta == "corriente":
                saldo = _importe(cruda["saldo"], donde)
                if saldo_anterior is not None and saldo_anterior + (fila["importe"] or 0) != saldo:
                    raise LoteDetenido(f"{donde}: el saldo no encadena")
                saldo_anterior = saldo
            filas.append(fila)
    return filas


def leer_libro(ruta):
    datos = leer_hoja(ruta, HOJA).filas
    if datos.get(1) != ENCABEZADO:
        raise LoteDetenido("el encabezado del libro no es el esperado")
    filas = []
    for numero in sorted(n for n in datos if n > 1 and datos[n]):
        celda = datos[numero]
        if not isinstance(celda.get("C"), float) or not isinstance(celda.get("E"), float):
            raise LoteDetenido(f"libro, fila {numero}: fecha o importe que no es un número")
        filas.append({"cuenta": celda.get("B"), "id": celda.get("A") or "",
                      "fecha": DIA_CERO + timedelta(days=int(celda["C"])), "descripcion": celda.get("D"),
                      "importe": Decimal(repr(celda["E"])).quantize(Decimal("0.01"), ROUND_HALF_EVEN),
                      "categoria": celda.get("F") or ""})
    return filas


# --- Decisión por fila --------------------------------------------------------------------

def _contenido(fila):
    return (fila["cuenta"], fila["fecha"], fila["descripcion"], fila["importe"])


def _clave(fila):
    return (fila["cuenta"], fila["id"] or f"{fila['fecha']}|{fila['descripcion']}|{fila['importe']}")


def decidir(filas, libro, reglas, hoy, vistas):
    """Pone a cada fila una disposición: nuevo, repetido o pendiente, con su motivo.

    `vistas` son las claves que ya quedaron pendientes en otro lote por algo que no
    era su fecha: el corte avanzó después, así que no cuentan como tardías.
    """
    en_libro = {(f["cuenta"], f["id"]): f for f in libro if f["id"]}
    en_archivo = {}
    for f in filas:
        if f["id"]:
            en_archivo.setdefault((f["cuenta"], f["id"]), set()).add(_contenido(f))
    recuento_libro, recuento_archivo = Counter(map(_contenido, libro)), Counter(map(_contenido, filas))
    corte = {c: max((f["fecha"] for f in libro if f["cuenta"] == c), default=date.min) for c in CUENTAS}
    ya_tomadas = set()

    def una(f):
        clave = (f["cuenta"], f["id"])
        if f["id"]:
            if len(en_archivo[clave]) > 1:
                return "pendiente", "el archivo trae dos versiones", ""
            if clave in en_libro:
                if _contenido(en_libro[clave]) == _contenido(f):
                    return "repetido", "ya está en el libro", ""
                return "pendiente", "cambió respecto al libro", ""
        elif 0 < recuento_archivo[_contenido(f)] <= recuento_libro[_contenido(f)]:
            return "repetido", "ya está en el libro", ""
        if f["importe"] is None:
            return "pendiente", "importe vacío", ""
        if f["fecha"] >= hoy:
            return "pendiente", "día abierto", ""
        if f["fecha"] <= corte[f["cuenta"]] and _clave(f) not in vistas:
            return "pendiente", "tardío", ""
        if not f["id"] and recuento_archivo[_contenido(f)] + recuento_libro[_contenido(f)] > 1:
            return "pendiente", "ambiguo", ""
        categorias = {r["categoria"] for r in reglas if r["descripcion"] == f["descripcion"]}
        if len(categorias) != 1:
            return "pendiente", "reglas contradictorias" if categorias else "SIN CLASIFICAR", ""
        if f["id"] and clave in ya_tomadas:
            return "repetido", "el archivo la trae dos veces", ""
        ya_tomadas.add(clave)
        return "nuevo", "regla " + next(r["id"] for r in reglas if r["descripcion"] == f["descripcion"]), \
            categorias.pop()

    return [{**f, "disposicion": d, "motivo": m, "categoria": c} for f in filas for d, m, c in [una(f)]]


# --- Registro -----------------------------------------------------------------------------

class Registro:
    """Estado de cada lote. La intención de escribir se anota antes de tocar la copia."""

    def __init__(self, ruta):
        self._ruta = ruta
        with closing(sqlite3.connect(ruta)) as c, c:
            c.execute("CREATE TABLE IF NOT EXISTS lotes (lote TEXT PRIMARY KEY, estado TEXT NOT NULL, "
                      "base TEXT, esperada TEXT, detalle TEXT)")
            c.execute("CREATE TABLE IF NOT EXISTS vistas (cuenta TEXT, clave TEXT, PRIMARY KEY (cuenta, clave))")
            c.execute("CREATE TABLE IF NOT EXISTS original (unico INTEGER PRIMARY KEY CHECK (unico = 1), huella TEXT)")

    def _hacer(self, sql, *valores):
        with closing(sqlite3.connect(self._ruta)) as c, c:
            return c.execute(sql, valores).fetchall()

    def guardar(self, lote, estado, base, esperada=None, detalle=None):
        self._hacer("INSERT OR REPLACE INTO lotes VALUES (?, ?, ?, ?, ?)", lote, estado, base, esperada,
                    json.dumps(detalle, default=str, ensure_ascii=False))

    def en_estado(self, *estados):
        marcas = ",".join("?" * len(estados))
        return [(l, e, b, s, json.loads(d)) for l, e, b, s, d in self._hacer(
            f"SELECT * FROM lotes WHERE estado IN ({marcas}) ORDER BY rowid", *estados)]

    def resumen(self):
        return [{"lote": l, "estado": e} for l, e in self._hacer("SELECT lote, estado FROM lotes ORDER BY rowid")]

    def recordar(self, filas):
        self.recordar_claves(map(_clave, filas))

    def recordar_claves(self, claves):
        with closing(sqlite3.connect(self._ruta)) as c, c:
            c.executemany("INSERT OR IGNORE INTO vistas VALUES (?, ?)", list(claves))

    def vistas(self):
        return set(self._hacer("SELECT cuenta, clave FROM vistas"))

    def original(self, actual):
        """Guarda la huella del libro original la primera vez y devuelve la guardada."""
        self._hacer("INSERT OR IGNORE INTO original VALUES (1, ?)", actual)
        return self._hacer("SELECT huella FROM original")[0][0]


# --- Autorización e informe ---------------------------------------------------------------

def _autorizado(politica, lote, reglas, hoy):
    """Lee la política en el momento de escribir. Ante cualquier duda, no autoriza."""
    try:
        p = json.loads(Path(politica).read_text(encoding="utf-8"))
        return (p["activa"] is True and hoy <= date.fromisoformat(p["vence"]) and p["reglas"] == reglas
                and p["destino"] == COPIA
                and (p["lotes"] == "rutina" or (isinstance(p["lotes"], list) and lote in p["lotes"])))
    except (OSError, ValueError, KeyError, TypeError):
        return False


RESULTADOS = {
    "entregado": "La copia se actualizó y se verificó.",
    "sin_cambios": "No había movimientos nuevos que escribir. La copia no cambió.",
    "aislado": "El libro preparado no pasó la verificación y no se publicó. La copia no cambió.",
    "requiere_autorizacion": "No hay una autorización vigente para este lote. La copia no cambió.",
    "propuesta_invalidada": "Algo cambió mientras se preparaba el lote. La copia no cambió.",
}


def _informar(salida, lote, estado, filas, detalle=""):
    por = {d: [f for f in filas if f["disposicion"] == d] for d in ("nuevo", "repetido", "pendiente")}
    escritas = len(por["nuevo"]) if estado == "entregado" else 0
    lineas = [f"# Lote {lote}", "", f"**{estado}.** {RESULTADOS[estado]} {detalle}".rstrip(), "",
              f"- Filas leídas: {len(filas)}", f"- Escritas: {escritas}",
              f"- Preparadas sin escribir: {len(por['nuevo']) - escritas}",
              f"- Repetidas: {len(por['repetido'])}", f"- Pendientes: {len(por['pendiente'])}", "",
              "| Cuenta | Id | Fecha | Resultado | Motivo | Categoría |", "|---|---|---|---|---|---|"]
    lineas += [f"| {f['cuenta']} | {f['id'] or 'sin id'} | {f['fecha']} | {f['disposicion']} | {f['motivo']} "
               f"| {f['categoria']} |" for f in filas]
    ruta = Path(salida) / f"informe-{lote}.md"
    ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return str(ruta)


# --- El lote ------------------------------------------------------------------------------

def _recuperar(registro, salida, copia):
    """Cierra lo que un corte dejó a medias, mirando la copia y no el último estado."""
    recuperados = 0
    for lote, estado, base, esperada, filas in registro.en_estado("escribiendo", "verificado"):
        actual = huella(copia) if copia.exists() else None
        if actual == esperada:
            _informar(salida, lote, "entregado", filas, "Se recuperó después de un corte.")
            registro.guardar(lote, "entregado", base, esperada, filas)
            recuperados += 1
        elif estado == "escribiendo" and actual == base:
            registro.guardar(lote, "interrumpido", base, esperada, filas)
        else:
            registro.guardar(lote, "efecto_incierto", base, esperada, filas)
    return recuperados


class Lote:
    """Los pasos del lote sobre una carpeta fija. Cada paso toma el turno y relee el disco.

    Otro formato de extracto y de libro hereda de aquí y cambia solo los métodos de «El formato».
    """

    DISPOSICIONES = ("nuevo", "repetido", "pendiente")

    def __init__(self, entrada, salida, politica, hoy, al_pasar=lambda punto: None):
        """`al_pasar` solo sirve para simular cortes."""
        self.entrada, self.salida, self.politica = Path(entrada), Path(salida), Path(politica)
        self.hoy, self.al_pasar = hoy, al_pasar
        self.copia = self.salida / COPIA
        self.original = self.entrada / "libro.xlsx"

    @property
    def insumos(self):
        """Todo lo que decide el resultado. Las reglas van en tercer lugar y la copia, al final."""
        return [*(self.entrada / f"{c}.csv" for c in CUENTAS), self.entrada / "reglas.json", self.copia]

    # El formato

    leer_extracto = staticmethod(leer_csv)
    leer_libro = staticmethod(leer_libro)

    def _decidir(self, filas, registro):
        reglas = json.loads((self.entrada / "reglas.json").read_text(encoding="utf-8"))["reglas"]
        decididas = decidir(filas, self.leer_libro(self.copia), reglas, self.hoy, registro.vistas())
        registro.recordar([f for f in decididas if f["disposicion"] == "pendiente" and f["motivo"] != "tardío"])
        return decididas

    def _armar(self, preparada, nuevas):
        """Escribe las filas en `preparada` y devuelve lo que no pasó la comprobación."""
        valores = [[f["id"] or None, f["cuenta"], (f["fecha"] - DIA_CERO).days, f["descripcion"],
                    float(f["importe"]), f["categoria"]] for f in nuevas]
        insertar_con_edicion_localizada(self.copia, preparada, HOJA, valores)
        return no_pasan(evaluar(self.copia, preparada, HOJA, valores))

    def movimientos(self):
        """Los movimientos de la copia, como los esperan los otros procesos."""
        return self.leer_libro(self.copia)

    def para_viajes(self, filas):
        return filas

    # Los pasos

    def _paso(self, hacer):
        self.salida.mkdir(parents=True, exist_ok=True)
        with open(self.salida / ".turno", "w") as turno:
            try:
                fcntl.flock(turno, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                return {"estado": "ocupado", "motivo": "otra ejecución usa esta copia"}
            try:
                registro = Registro(self.salida / "registro.sqlite")
                recuperados = _recuperar(registro, self.salida, self.copia)
                if registro.en_estado("efecto_incierto"):
                    return {"estado": "efecto_incierto",
                            "motivo": "la copia no coincide con lo que se iba a escribir"}
                return {**hacer(registro), "recuperados": recuperados}
            except (LoteDetenido, EstructuraNoAdmitida, csv.Error, OSError, ValueError, KeyError) as error:
                return {"estado": "detenido", "motivo": str(error) or type(error).__name__}

    def _proponer(self, registro):
        if registro.original(huella(self.original)) != huella(self.original):
            raise LoteDetenido("el libro original cambió después de crear la copia")
        if not self.copia.exists():
            parcial = self.salida / ".copia-inicial"
            parcial.write_bytes(self.original.read_bytes())
            os.replace(parcial, self.copia)
        antes = [huella(ruta) for ruta in self.insumos]
        lote = hashlib.sha256("".join([*antes, self.hoy.isoformat()]).encode()).hexdigest()[:12]
        return lote, antes, self._decidir(self._leidas(), registro)

    def _leidas(self):
        return [f for c in CUENTAS for f in self.leer_extracto(self.entrada / f"{c}.csv", c)]

    def _cerrar(self, registro, estado, lote, antes, filas, detalle=""):
        informe = _informar(self.salida, lote, estado, filas, detalle)
        registro.guardar(lote, estado, antes[-1], huella(self.copia), filas)
        return {"estado": estado, "lote": lote, "filas": filas, "informe": informe}

    def leer(self):
        """Lee y valida los archivos de entrada, sin decidir nada."""
        def hacer(registro):
            return {"estado": "leido", "filas": self._leidas()}
        return self._paso(hacer)

    def preparar(self):
        """Lee, valida y decide cada fila. No escribe en la copia."""
        def hacer(registro):
            lote, antes, filas = self._proponer(registro)
            if not any(f["disposicion"] == "nuevo" for f in filas):
                return self._cerrar(registro, "sin_cambios", lote, antes, filas)
            registro.guardar(lote, "propuesto", antes[-1], None, filas)
            return {"estado": "propuesto", "lote": lote, "filas": filas}
        return self._paso(hacer)

    def conciliar(self):
        """Comprueba que cada fila leída terminó en algún sitio y que las sumas cuadran."""
        def hacer(registro):
            lote, _, filas = self._proponer(registro)
            return {"estado": "conciliado", "lote": lote, "cuentas": self._cuadre(filas)}
        return self._paso(hacer)

    def _cuadre(self, filas):
        cuadre = {}
        for cuenta in CUENTAS:
            leidas = self.leer_extracto(self.entrada / f"{cuenta}.csv", cuenta)
            suyas = [f for f in filas if f["cuenta"] == cuenta]
            partes_ = {d: [f["importe"] for f in suyas if f["disposicion"] == d]
                       for d in self.DISPOSICIONES}
            total = sum((f["importe"] for f in leidas if f["importe"] is not None), Decimal(0))
            sumas = {d: sum((i for i in v if i is not None), Decimal(0)) for d, v in partes_.items()}
            if len(leidas) != sum(map(len, partes_.values())) or total != sum(sumas.values()):
                raise LoteDetenido(f"{cuenta}: las filas o los importes no cuadran")
            cuadre[cuenta] = {"leidas": len(leidas), "importe_leido": str(total),
                              **{d: {"filas": len(v), "importe": str(sumas[d])} for d, v in partes_.items()}}
        return cuadre

    def publicar(self, pedido=None):
        """Escribe en la copia. `pedido` es el lote que se vio al preparar: si algo cambió, no coincide."""
        def hacer(registro):
            lote, antes, filas = self._proponer(registro)
            cerrar = lambda estado, detalle="": self._cerrar(registro, estado, lote, antes, filas, detalle)
            if pedido is not None and pedido != lote:
                return {"estado": "propuesta_invalidada", "motivo": "el lote pedido ya no es el vigente",
                        "lote": lote}
            nuevas = sorted((f for f in filas if f["disposicion"] == "nuevo"),
                            key=lambda f: f["fecha"], reverse=True)
            if not nuevas:
                return cerrar("sin_cambios")
            self._cuadre(filas)
            registro.guardar(lote, "propuesto", antes[-1], None, filas)
            self.al_pasar("propuesto")

            preparada = self.salida / f".preparada-{lote}.xlsx"
            fallas = self._armar(preparada, nuevas)
            if not fallas and self._suma(preparada) != self._suma(self.copia) + sum(f["importe"] for f in nuevas):
                fallas = ["La suma del libro es la anterior más lo nuevo"]
            if fallas:
                os.replace(preparada, self.salida / f"aislada-{lote}.xlsx")
                return cerrar("aislado", "Falló: " + "; ".join(fallas) + ".")
            if [huella(ruta) for ruta in self.insumos] != antes:
                preparada.unlink()
                return cerrar("propuesta_invalidada")
            if not _autorizado(self.politica, lote, antes[2], self.hoy):
                preparada.unlink()
                return cerrar("requiere_autorizacion")

            esperada = huella(preparada)
            registro.guardar(lote, "escribiendo", antes[-1], esperada, filas)
            self.al_pasar("antes_de_publicar")
            os.replace(preparada, self.copia)
            self.al_pasar("publicado")
            if huella(self.copia) != esperada:
                registro.guardar(lote, "efecto_incierto", antes[-1], esperada, filas)
                return {"estado": "efecto_incierto", "motivo": "la copia no coincide con lo que se iba a escribir"}
            registro.guardar(lote, "verificado", antes[-1], esperada, filas)
            self.al_pasar("verificado")
            return cerrar("entregado")
        return self._paso(hacer)

    def verificar(self):
        """Relee la copia y la compara con lo último que quedó registrado."""
        def hacer(registro):
            if not self.copia.exists():
                return {"estado": "sin_copia", "motivo": "todavía no se ha preparado ningún lote"}
            libro = self.leer_libro(self.copia)
            ids = Counter((f["cuenta"], f["id"]) for f in libro if f["id"])
            conocidas = {s for *_, s, _ in registro.en_estado("entregado", "sin_cambios", "requiere_autorizacion",
                                                              "aislado", "propuesta_invalidada")}
            escritas = [f for _, _, _, _, filas in registro.en_estado("entregado")
                        for f in filas if f["disposicion"] == "nuevo"]
            en_libro = Counter((f["cuenta"], f["id"], f["fecha"].isoformat(), f["descripcion"], str(f["importe"]))
                               for f in libro)
            pedidas = Counter((f["cuenta"], f["id"], str(f["fecha"]), f["descripcion"], str(f["importe"]))
                              for f in escritas)
            comprobaciones = {
                "la copia es la última que se registró": huella(self.copia) in conocidas | {huella(self.original)},
                "no hay identificadores repetidos": all(n == 1 for n in ids.values()),
                "están todas las filas escritas": not pedidas - en_libro,
                "el libro original no cambió": registro.original(huella(self.original)) == huella(self.original),
            }
            return {"estado": "verificada" if all(comprobaciones.values()) else "no_verificada",
                    "movimientos_en_la_copia": len(libro), "comprobaciones": comprobaciones,
                    "recalculo": "pendiente: se calcula al abrir el libro en Excel"}
        return self._paso(hacer)

    def ultimo(self):
        """El lote recién escrito, si fue lo último que pasó y la copia sigue igual. Sirve para informar."""
        def hacer(registro):
            lotes = registro.en_estado("entregado", "sin_cambios", "propuesto", "aislado", "requiere_autorizacion",
                                       "propuesta_invalidada")
            if not lotes or lotes[-1][1] != "entregado" or lotes[-1][3] != huella(self.copia):
                return {"estado": "nada"}
            return {"estado": "entregado", "lote": lotes[-1][0], "filas": lotes[-1][4]}
        hecho = self._paso(hacer)
        return hecho if hecho["estado"] == "entregado" else None

    def entregados(self):
        """Los movimientos que escribió cada lote entregado. Lo lee la historia del agente."""
        hecho = self._paso(lambda registro: {"lotes": {
            lote: [f for f in filas if f["disposicion"] == "nuevo"] for lote, _, _, _, filas in registro.en_estado("entregado")}})
        return hecho.get("lotes", {})

    def _suma(self, ruta):
        return sum((f["importe"] for f in self.leer_libro(ruta)), Decimal(0))

    def estado(self):
        """Resume el registro: qué lotes hubo y cómo terminó cada uno."""
        return self._paso(lambda registro: {"estado": "consultado", "lotes": registro.resumen()})


def no_pasan(evaluacion):
    return [nombre for nombre, resultado, _ in evaluacion["comprobaciones"] if resultado == "No pasa"]


def ejecutar(entrada, salida, politica, hoy, al_pasar=lambda punto: None):
    """El lote completo en una llamada, sin conductor. Es la referencia."""
    return Lote(entrada, salida, politica, hoy, al_pasar).publicar()


def main():
    lector = argparse.ArgumentParser(description="Ejecuta un lote ficticio.")
    lector.add_argument("entrada")
    lector.add_argument("salida")
    lector.add_argument("--politica", required=True)
    lector.add_argument("--hoy", type=date.fromisoformat, default=date.today())
    opciones = lector.parse_args()
    resultado = ejecutar(opciones.entrada, opciones.salida, opciones.politica, opciones.hoy)
    print(f"{resultado['estado']}: {resultado.get('informe') or resultado.get('motivo')}")
    return 0 if resultado["estado"] in ("entregado", "sin_cambios") else 1


if __name__ == "__main__":
    sys.exit(main())
