"""Lo que una persona decidió sobre una pareja de cargo y factura: quién, cuándo, por qué y qué estaba viendo.

- `mostrar` guarda las parejas que se enseñaron y devuelve su huella. Confirmar o rechazar solo vale para una de esas.
- Cada decisión queda con la huella de la pareja. Si el cargo o la factura cambian, la huella ya no coincide y la decisión
  deja de valer: vuelve a revisión. Nada se borra; manda la última.

Aquí no hay importes ni comercios: solo identificadores, huellas y lo que escribió la persona.
"""

import hashlib
import json
import sqlite3
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

CONFIRMADA, RECHAZADA = "confirmada", "rechazada"


def huella(*partes):
    return hashlib.sha256(json.dumps(partes, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


def _ahora():
    return datetime.now(UTC).isoformat(timespec="seconds")


class Decisiones:
    def __init__(self, ruta):
        self._ruta = Path(ruta)
        self._ruta.parent.mkdir(parents=True, exist_ok=True)
        self._sql("CREATE TABLE IF NOT EXISTS vistas (huella TEXT PRIMARY KEY, proveedor TEXT, parejas TEXT, hora TEXT)")
        self._sql("CREATE TABLE IF NOT EXISTS decisiones (id INTEGER PRIMARY KEY AUTOINCREMENT, proveedor TEXT, cargo TEXT, "
                  "clave TEXT, decision TEXT, huella TEXT, motivo TEXT, quien TEXT, hora TEXT)")

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._ruta)) as c, c:
            c.row_factory = sqlite3.Row
            return c.execute(consulta, valores).fetchall()

    def mostrar(self, proveedor, parejas):
        """`parejas`: la huella de cada pareja propuesta, por cargo. Devuelve la huella del conjunto, o vacío si no hay."""
        if not parejas:
            return ""
        una = huella(proveedor, parejas)
        self._sql("INSERT OR IGNORE INTO vistas VALUES (?, ?, ?, ?)", una, proveedor, json.dumps(parejas), _ahora())
        return una

    def vista(self, proveedor, una):
        """Las parejas que se enseñaron con esa huella, o `None` si nunca se enseñó."""
        filas = self._sql("SELECT parejas FROM vistas WHERE huella = ? AND proveedor = ?", una, proveedor)
        return json.loads(filas[0]["parejas"]) if filas else None

    def anotar(self, proveedor, cargo, clave, decision, una, quien="", motivo=""):
        self._sql("INSERT INTO decisiones (proveedor, cargo, clave, decision, huella, motivo, quien, hora) "
                  "VALUES (?, ?, ?, ?, ?, ?, ?, ?)", proveedor, cargo, clave, decision, una, str(motivo or "").strip()[:300],
                  str(quien or "").strip()[:80], _ahora())

    def ultimas(self, proveedor):
        """La última decisión de cada pareja, por (cargo, factura)."""
        return {(f["cargo"], f["clave"]): dict(f) for f in
                self._sql("SELECT * FROM decisiones WHERE proveedor = ? ORDER BY id", proveedor)}
