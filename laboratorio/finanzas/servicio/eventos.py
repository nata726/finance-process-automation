"""Lo que n8n cuenta al servicio sobre sus ejecuciones, sobre todo los errores (workflow Errores).

Así el agente persistente puede responder qué falló, dónde y cuándo. Solo se guardan textos cortos:
el nombre del workflow, la ejecución, el nodo y el mensaje de error, recortados. Nunca el cuerpo de un correo.
"""

import sqlite3
import threading
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

LARGOS = {"workflow": 200, "ejecucion": 60, "nodo": 200, "mensaje": 500, "hora": 40}


def _texto(valor, largo):
    return str(valor if valor is not None else "")[:largo]


class Eventos:
    def __init__(self, base):
        self._tabla = Path(base) / "eventos.sqlite"
        self._tabla.parent.mkdir(parents=True, exist_ok=True)
        self._cerrojo = threading.Lock()
        with closing(sqlite3.connect(self._tabla)) as c, c:
            c.execute("CREATE TABLE IF NOT EXISTS eventos (id INTEGER PRIMARY KEY, workflow TEXT, ejecucion TEXT, "
                      "nodo TEXT, mensaje TEXT, hora TEXT, recibido TEXT)")

    def registrar(self, datos):
        fila = {campo: _texto(datos.get(campo), largo) for campo, largo in LARGOS.items()}
        recibido = datetime.now(timezone.utc).isoformat(timespec="seconds")
        fila["hora"] = fila["hora"] or recibido
        with self._cerrojo, closing(sqlite3.connect(self._tabla)) as c, c:
            c.execute("INSERT INTO eventos (workflow, ejecucion, nodo, mensaje, hora, recibido) VALUES (?,?,?,?,?,?)",
                      (fila["workflow"], fila["ejecucion"], fila["nodo"], fila["mensaje"], fila["hora"], recibido))
        return {"registrado": True, **fila, "recibido": recibido}

    def listar(self, desde=None, limite=50):
        consulta = "SELECT workflow, ejecucion, nodo, mensaje, hora, recibido FROM eventos"
        valores = []
        if desde:
            consulta += " WHERE hora >= ?"
            valores.append(str(desde))
        consulta += " ORDER BY hora DESC, id DESC LIMIT ?"
        valores.append(int(limite))
        with closing(sqlite3.connect(self._tabla)) as c:
            filas = c.execute(consulta, valores).fetchall()
        campos = ("workflow", "ejecucion", "nodo", "mensaje", "hora", "recibido")
        return {"eventos": [dict(zip(campos, fila)) for fila in filas]}
