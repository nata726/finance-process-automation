"""El registro de las facturas bajadas: una fila por factura, sin repetir. SQLite local, fuera de Git.

El importe se guarda aquí para poder emparejar la factura con su cargo, pero no sale en lo que ve el agente.
"""

import sqlite3
from contextlib import closing
from datetime import UTC, datetime

VISIBLES = ("proveedor", "cuenta", "fecha", "numero", "desde", "hasta", "moneda", "archivo", "enlace")


class Registro:
    def __init__(self, ruta):
        self._ruta = str(ruta)
        self._sql("CREATE TABLE IF NOT EXISTS facturas (proveedor TEXT NOT NULL, clave TEXT NOT NULL, cuenta TEXT, "
                  "fecha TEXT, numero TEXT, pedido TEXT, desde TEXT, hasta TEXT, moneda TEXT, total TEXT, archivo TEXT, "
                  "bajada TEXT, PRIMARY KEY (proveedor, clave))")
        if "enlace" not in {c["name"] for c in self._sql("PRAGMA table_info(facturas)")}:
            self._sql("ALTER TABLE facturas ADD COLUMN enlace TEXT")  # el enlace de Drive, cuando ya se subió

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._ruta)) as c, c:
            c.row_factory = sqlite3.Row
            return c.execute(consulta, valores).fetchall()

    def tiene(self, proveedor, clave):
        return bool(self._sql("SELECT 1 FROM facturas WHERE proveedor = ? AND clave = ?", proveedor, clave))

    def guardar(self, proveedor, cuenta, clave, datos, archivo):
        """Guarda la factura. Devuelve False si ya estaba."""
        if self.tiene(proveedor, clave):
            return False
        texto = lambda v: None if v is None else str(v)
        self._sql("INSERT INTO facturas (proveedor, clave, cuenta, fecha, numero, pedido, desde, hasta, moneda, total, "
                  "archivo, bajada) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", proveedor, clave, cuenta,
                  texto(datos.get("fecha")), datos.get("numero"), datos.get("pedido"), texto(datos.get("desde")),
                  texto(datos.get("hasta")), datos.get("moneda"), texto(datos.get("total")), archivo,
                  datetime.now(UTC).isoformat(timespec="seconds"))
        return True

    def listar(self, proveedor=None, con_importes=False):
        campos = (*VISIBLES, "total") if con_importes else VISIBLES
        filas = self._sql(f"SELECT {', '.join(campos)} FROM facturas WHERE (? IS NULL OR proveedor = ?) "
                          "ORDER BY fecha DESC", proveedor, proveedor)
        return [dict(f) for f in filas]

    def sin_subir(self, proveedor):
        return [dict(f) for f in self._sql("SELECT clave, archivo FROM facturas WHERE proveedor = ? AND enlace IS NULL "
                                           "ORDER BY fecha", proveedor)]

    def anotar_enlace(self, proveedor, clave, enlace):
        self._sql("UPDATE facturas SET enlace = ? WHERE proveedor = ? AND clave = ?", enlace, proveedor, clave)
