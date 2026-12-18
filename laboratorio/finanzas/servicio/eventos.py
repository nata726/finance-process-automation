"""Lo que n8n cuenta al servicio sobre su trabajo, para que el agente persistente lo supervise.

Tipos de evento:
- `entrada`: un correo o archivo que n8n detectó, con su ruta, remitente y el trabajo que creó.
- `notificacion`: un correo que n8n envió (`enviada`) o no pudo enviar (`fallida`).
- `ejecucion`: el inicio o el fin de una ejecución de un workflow.
- `error`: una ejecución que falló (workflow «Errores»). Es el tipo por omisión.

Solo se guardan textos cortos y recortados. Nunca el asunto ni el cuerpo de un correo.
"""

import sqlite3
import threading
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

TIPOS = ("entrada", "notificacion", "ejecucion", "error")
LARGOS = {"tipo": 20, "workflow": 200, "ejecucion": 60, "nodo": 200, "mensaje": 500, "hora": 40, "trabajo": 60,
          "ruta": 40, "estado": 40, "remitente": 200, "mensaje_id": 200}
CAMPOS = ("tipo", "workflow", "ejecucion", "nodo", "mensaje", "hora", "recibido", "trabajo", "ruta", "estado",
          "remitente", "mensaje_id")


class TipoDesconocido(ValueError):
    pass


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
            existentes = {fila[1] for fila in c.execute("PRAGMA table_info(eventos)")}
            for campo in CAMPOS:  # tablas creadas antes de los tipos: se agregan las columnas que faltan
                if campo not in existentes:
                    defecto = " DEFAULT 'error'" if campo == "tipo" else ""
                    c.execute(f"ALTER TABLE eventos ADD COLUMN {campo} TEXT{defecto}")

    def registrar(self, datos):
        fila = {campo: _texto(datos.get(campo), largo) for campo, largo in LARGOS.items()}
        fila["tipo"] = fila["tipo"] or "error"
        if fila["tipo"] not in TIPOS:
            raise TipoDesconocido(f"tipo desconocido: {fila['tipo']}")
        fila["recibido"] = datetime.now(UTC).isoformat(timespec="seconds")
        fila["hora"] = fila["hora"] or fila["recibido"]
        with self._cerrojo, closing(sqlite3.connect(self._tabla)) as c, c:
            c.execute(f"INSERT INTO eventos ({', '.join(CAMPOS)}) VALUES ({', '.join('?' * len(CAMPOS))})",
                      [fila[campo] for campo in CAMPOS])
        return {"registrado": True, **fila}

    def listar(self, desde=None, tipo=None, limite=100):
        condiciones, valores = [], []
        if desde:
            condiciones.append("hora >= ?")
            valores.append(str(desde))
        if tipo:
            condiciones.append("tipo = ?")
            valores.append(str(tipo))
        consulta = f"SELECT {', '.join(CAMPOS)} FROM eventos"
        if condiciones:
            consulta += " WHERE " + " AND ".join(condiciones)
        consulta += " ORDER BY hora DESC, id DESC LIMIT ?"
        valores.append(int(limite))
        with closing(sqlite3.connect(self._tabla)) as c:
            filas = c.execute(consulta, valores).fetchall()
        return {"eventos": [{campo: valor or "" for campo, valor in zip(CAMPOS, fila, strict=True)} for fila in filas]}
