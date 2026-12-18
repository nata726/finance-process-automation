"""La memoria de millas: cada movimiento leído de una cuenta se guarda una sola vez, ya normalizado.

Cada movimiento tiene una huella: programa, fecha, concepto, ruta, tiquete y millas, ya normalizados, más
el número de vez que aparece igual en la misma lectura. Así, leer la cuenta otra vez no duplica nada, y dos
movimientos idénticos del mismo día siguen siendo dos.
También recuerda qué meses se leyeron con todo su detalle: lo leído un día cuenta en las comparaciones
siguientes, aunque la página ya no lo muestre.
Vive en el equipo, junto a los demás datos del agente; no se versiona.
"""

import hashlib
import json
import os
import re
import sqlite3
import unicodedata
from collections import Counter
from contextlib import closing
from datetime import datetime, timezone


def _llano(texto):
    sin_tildes = unicodedata.normalize("NFKD", str(texto or "")).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", sin_tildes).strip().lower()


def _ruta(ruta):
    if not ruta:
        return []
    partes = ruta if isinstance(ruta, (list, tuple)) else re.split(r"[\s\-–>/]+", str(ruta))
    return [p.strip().upper() for p in partes if p and p.strip()]


def normalizar(fila):
    return {"fecha": str(fila["fecha"])[:10], "concepto": _llano(fila.get("concepto")),
            "ruta": _ruta(fila.get("ruta")), "tiquete": re.sub(r"\D", "", str(fila.get("tiquete") or "")),
            "millas": int(fila["millas"])}


class Memoria:
    def __init__(self, ruta):
        self.ruta = ruta
        with closing(sqlite3.connect(self.ruta)) as c, c:
            c.execute("CREATE TABLE IF NOT EXISTS movimientos (programa TEXT, clave TEXT, fecha TEXT, mes TEXT, "
                      "concepto TEXT, ruta TEXT, tiquete TEXT, millas INTEGER, visto_primero TEXT, visto_ultimo TEXT, "
                      "PRIMARY KEY (programa, clave))")
            c.execute("CREATE TABLE IF NOT EXISTS meses (programa TEXT, mes TEXT, leido TEXT, PRIMARY KEY (programa, mes))")
        os.chmod(self.ruta, 0o600)  # son datos de una cuenta personal

    def guardar(self, programa, filas, meses_completos):
        """Agrega lo que no estaba. Devuelve cuántos movimientos son nuevos y cuántos ya se conocían."""
        ahora = datetime.now(timezone.utc).isoformat(timespec="seconds")
        vistas, nuevos = Counter(), 0
        with closing(sqlite3.connect(self.ruta)) as c, c:
            for fila in map(normalizar, filas):
                base = json.dumps([programa, fila["fecha"], fila["concepto"], fila["ruta"], fila["tiquete"],
                                   fila["millas"]], ensure_ascii=True)
                vistas[base] += 1
                clave = hashlib.sha256(f"{base}#{vistas[base]}".encode()).hexdigest()[:32]
                agregado = c.execute(
                    "INSERT OR IGNORE INTO movimientos VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (programa, clave, fila["fecha"], fila["fecha"][:7], fila["concepto"], "-".join(fila["ruta"]),
                     fila["tiquete"], fila["millas"], ahora, ahora)).rowcount
                if agregado:
                    nuevos += 1
                else:
                    c.execute("UPDATE movimientos SET visto_ultimo = ? WHERE programa = ? AND clave = ?",
                              (ahora, programa, clave))
            for mes in meses_completos:
                c.execute("INSERT INTO meses VALUES (?, ?, ?) ON CONFLICT (programa, mes) DO UPDATE SET leido = ?",
                          (programa, mes, ahora, ahora))
        return {"nuevos": nuevos, "ya_vistos": sum(vistas.values()) - nuevos}

    def movimientos(self, programa):
        with closing(sqlite3.connect(self.ruta)) as c:
            filas = c.execute("SELECT fecha, concepto, ruta, tiquete, millas FROM movimientos WHERE programa = ? "
                              "ORDER BY fecha, clave", (programa,)).fetchall()
        return [{"fecha": f, "concepto": co, "ruta": r.split("-") if r else None, "tiquete": t, "millas": m}
                for f, co, r, t, m in filas]

    def meses_completos(self, programa):
        with closing(sqlite3.connect(self.ruta)) as c:
            return [m for (m,) in c.execute("SELECT mes FROM meses WHERE programa = ? ORDER BY mes", (programa,))]
