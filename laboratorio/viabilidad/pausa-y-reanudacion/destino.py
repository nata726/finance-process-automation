"""Libro ficticio de destino: una tabla SQLite que hace de hoja."""

import sqlite3
from contextlib import closing

COLUMNAS = ("lote_id", "fila_id", "fecha", "descripcion", "importe", "categoria")


class Destino:
    def __init__(self, ruta):
        self._ruta = str(ruta)
        with closing(self._conectar()) as conexion, conexion:
            conexion.execute(
                "CREATE TABLE IF NOT EXISTS filas ("
                "lote_id TEXT NOT NULL, fila_id TEXT NOT NULL, fecha TEXT, descripcion TEXT, "
                "importe TEXT, categoria TEXT, PRIMARY KEY (lote_id, fila_id))"
            )
            conexion.execute(
                "CREATE TABLE IF NOT EXISTS lotes (lote_id TEXT PRIMARY KEY, huella TEXT NOT NULL)"
            )

    def _conectar(self):
        return sqlite3.connect(self._ruta)

    def escribir_lote(self, lote_id, huella, filas):
        """Escribe el lote una sola vez, en una sola transacción.

        Devuelve "escrito", "ya_escrito" si el mismo lote ya estaba aplicado, o
        "conflicto" si ese lote ya estaba aplicado con otro contenido. Solo el
        primer caso cambia el destino, así que repetir la llamada no duplica.
        """
        with closing(self._conectar()) as conexion, conexion:
            aplicado = conexion.execute(
                "SELECT huella FROM lotes WHERE lote_id = ?", (lote_id,)
            ).fetchone()
            if aplicado is not None:
                return "ya_escrito" if aplicado[0] == huella else "conflicto"
            conexion.execute("INSERT INTO lotes VALUES (?, ?)", (lote_id, huella))
            conexion.executemany(
                "INSERT INTO filas VALUES (?, ?, ?, ?, ?, ?)",
                [(lote_id, *(fila[columna] for columna in COLUMNAS[1:])) for fila in filas],
            )
            self._antes_de_confirmar()
            return "escrito"

    def _antes_de_confirmar(self):
        """Las filas están insertadas y la transacción, sin confirmar. Sirve para probar un corte aquí."""

    def filas(self):
        with closing(self._conectar()) as conexion:
            cursor = conexion.execute(f"SELECT {', '.join(COLUMNAS)} FROM filas ORDER BY rowid")
            return [dict(zip(COLUMNAS, fila)) for fila in cursor]
