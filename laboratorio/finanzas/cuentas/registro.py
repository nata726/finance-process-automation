"""El registro de las facturas bajadas: una fila por factura, sin repetir. SQLite local, fuera de Git.

El importe se guarda aquí para poder emparejar la factura con su cargo, pero no sale en lo que ve el agente.
"""

import sqlite3
from contextlib import closing
from datetime import UTC, datetime

VISIBLES = ("proveedor", "cuenta", "fecha", "numero", "desde", "hasta", "moneda", "archivo", "enlace", "lectura",
            "validacion", "motivo")


class Registro:
    def __init__(self, ruta):
        self._ruta = str(ruta)
        self._sql("CREATE TABLE IF NOT EXISTS facturas (proveedor TEXT NOT NULL, clave TEXT NOT NULL, cuenta TEXT, "
                  "fecha TEXT, numero TEXT, pedido TEXT, desde TEXT, hasta TEXT, moneda TEXT, total TEXT, archivo TEXT, "
                  "bajada TEXT, PRIMARY KEY (proveedor, clave))")
        if "enlace" not in {c["name"] for c in self._sql("PRAGMA table_info(facturas)")}:
            self._sql("ALTER TABLE facturas ADD COLUMN enlace TEXT")  # el enlace de Drive, cuando ya se subió
        columnas = {c["name"] for c in self._sql("PRAGMA table_info(facturas)")}
        # cargo y tarjeta: el cargo del módulo de gastos con el que se emparejó. lectura, validacion y motivo: cómo
        # se leyó (texto u OCR) y si sus sumas cuadran.
        for nueva in ("cargo", "tarjeta", "lectura", "validacion", "motivo"):
            if nueva not in columnas:
                self._sql(f"ALTER TABLE facturas ADD COLUMN {nueva} TEXT")
        # Lo que se aprende de cada emparejamiento: en qué tarjeta y qué día del mes cobra cada cuenta.
        self._sql("CREATE TABLE IF NOT EXISTS cuentas_tarjetas (proveedor TEXT NOT NULL, cuenta TEXT NOT NULL, "
                  "tarjeta TEXT NOT NULL, dia INTEGER, veces INTEGER NOT NULL DEFAULT 0, "
                  "PRIMARY KEY (proveedor, cuenta, tarjeta))")

        # Lo que trae cada pedido: sus envíos y sus artículos, unidos a la factura por proveedor y clave.
        self._sql("CREATE TABLE IF NOT EXISTS envios (proveedor TEXT NOT NULL, clave TEXT NOT NULL, envio INTEGER NOT NULL, "
                  "fecha TEXT, neto TEXT, impuestos TEXT, total TEXT, PRIMARY KEY (proveedor, clave, envio))")
        self._sql("CREATE TABLE IF NOT EXISTS articulos (proveedor TEXT NOT NULL, clave TEXT NOT NULL, linea INTEGER NOT NULL, "
                  "envio INTEGER, descripcion TEXT, cantidad INTEGER, precio TEXT, PRIMARY KEY (proveedor, clave, linea))")

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._ruta)) as c, c:
            c.row_factory = sqlite3.Row
            return c.execute(consulta, valores).fetchall()

    def tiene(self, proveedor, clave):
        return bool(self._sql("SELECT 1 FROM facturas WHERE proveedor = ? AND clave = ?", proveedor, clave))

    def guardar(self, proveedor, cuenta, clave, datos, archivo, lectura=None, validacion=None):
        """Guarda la factura, con cómo se leyó y si cuadra. Devuelve False si ya estaba."""
        if self.tiene(proveedor, clave):
            return False
        texto = lambda v: None if v is None else str(v)
        self.guardar_detalle(proveedor, clave, datos)  # antes que la factura: si algo se corta, el pedido se vuelve a bajar
        self._sql("INSERT INTO facturas (proveedor, clave, cuenta, fecha, numero, pedido, desde, hasta, moneda, total, "
                  "archivo, bajada) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", proveedor, clave, cuenta,
                  texto(datos.get("fecha")), datos.get("numero"), datos.get("pedido"), texto(datos.get("desde")),
                  texto(datos.get("hasta")), datos.get("moneda"), texto(datos.get("total")), archivo,
                  datetime.now(UTC).isoformat(timespec="seconds"))
        if lectura or validacion:
            self.anotar_validacion(proveedor, clave, lectura, validacion or {})
        return True

    def guardar_detalle(self, proveedor, clave, datos):
        """Los envíos y artículos de un pedido. Repetirlo deja lo mismo."""
        texto, linea = lambda v: None if v is None else str(v), 0
        for i, envio in enumerate(datos.get("envios") or [], start=1):
            self._sql("INSERT OR REPLACE INTO envios VALUES (?, ?, ?, ?, ?, ?, ?)", proveedor, clave, i, texto(envio["fecha"]),
                      texto(envio["neto"]), texto(envio["impuestos"]), texto(envio["total"]))
            for articulo in envio["articulos"]:
                linea += 1
                self._sql("INSERT OR REPLACE INTO articulos VALUES (?, ?, ?, ?, ?, ?, ?)", proveedor, clave, linea, i,
                          articulo["descripcion"], articulo["cantidad"], texto(articulo["precio"]))

    def pedidos(self, proveedor):
        """Los pedidos con sus envíos y artículos, para el cruce y el inventario. Trae importes: no es para el modelo."""
        salida = [dict(f) for f in self._sql("SELECT clave AS pedido, cuenta, fecha, moneda, total, enlace, archivo, lectura, validacion "
                                             "FROM facturas WHERE proveedor = ? ORDER BY fecha, clave", proveedor)]
        for pedido in salida:
            pedido["envios"] = [dict(f) for f in self._sql("SELECT envio, fecha, neto, impuestos, total FROM envios WHERE proveedor = ? "
                                                          "AND clave = ? ORDER BY envio", proveedor, pedido["pedido"])]
            pedido["articulos"] = [dict(f) for f in self._sql("SELECT linea, envio, descripcion, cantidad, precio FROM articulos WHERE "
                                                             "proveedor = ? AND clave = ? ORDER BY linea", proveedor, pedido["pedido"])]
        return salida

    def anotar_validacion(self, proveedor, clave, lectura, validacion):
        self._sql("UPDATE facturas SET lectura = ?, validacion = ?, motivo = ? WHERE proveedor = ? AND clave = ?",
                  lectura, validacion.get("estado"), "; ".join(validacion.get("motivos") or []) or None, proveedor, clave)

    def para_revalidar(self, proveedor):
        return [dict(f) for f in self._sql("SELECT clave, archivo FROM facturas WHERE proveedor = ?", proveedor)]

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

    # --- El cruce con los cargos del módulo de gastos ---------------------------------------------------------------

    def para_cruce(self, proveedor):
        """Las facturas con lo que hace falta para emparejarlas. Trae el total: no es para el modelo.

        Solo entran las confiables: no las que piden revisión ni las leídas con OCR, que esperan a una persona.
        """
        return [dict(f) for f in self._sql(
            "SELECT clave, cuenta, numero, fecha, total, moneda, enlace, cargo FROM facturas WHERE proveedor = ? "
            "AND (validacion IS NULL OR validacion = 'consistente') AND (lectura IS NULL OR lectura = 'texto') "
            "ORDER BY fecha", proveedor)]

    def anotar_cruce(self, proveedor, clave, cargo, tarjeta, dia):
        """Anota con qué cargo quedó la factura y aprende la tarjeta y el día de cobro de su cuenta. Una sola vez."""
        fila = self._sql("SELECT cuenta, cargo FROM facturas WHERE proveedor = ? AND clave = ?", proveedor, clave)
        if not fila or fila[0]["cargo"]:
            return False
        self._sql("UPDATE facturas SET cargo = ?, tarjeta = ? WHERE proveedor = ? AND clave = ?", cargo, tarjeta,
                  proveedor, clave)
        self._sql("INSERT INTO cuentas_tarjetas (proveedor, cuenta, tarjeta, dia, veces) VALUES (?, ?, ?, ?, 1) "
                  "ON CONFLICT (proveedor, cuenta, tarjeta) DO UPDATE SET dia = excluded.dia, veces = veces + 1",
                  proveedor, fila[0]["cuenta"] or "", tarjeta, dia)
        return True

    def conocidas(self, proveedor):
        return [dict(f) for f in self._sql("SELECT cuenta, tarjeta, dia, veces FROM cuentas_tarjetas WHERE proveedor = ? "
                                           "ORDER BY cuenta, tarjeta", proveedor)]
