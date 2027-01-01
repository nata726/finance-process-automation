"""El registro central de las facturas: una fila por factura, sin repetir. SQLite local, fuera de Git.

Una factura es la misma si coinciden el proveedor y el número (o la huella del PDF), aunque la página la muestre de otra
forma. Si llega con otros datos, se conserva la primera, la nueva queda en `versiones` y la revisa una persona.
Estados: descargada → leída → en Drive → sincronizada; o por revisar.

El importe se guarda aquí para poder emparejar la factura con su cargo, pero no sale en lo que ve el agente.
"""

import copy
import hashlib
import re
import sqlite3
import uuid
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

from .hechos import HECHO, SIN_DATO, TIPOS, contar, nuevo, palabra
from .novedades import NOVEDAD, de_la_corrida, hora_local, juntar, limpiar, quien_pidio, trabajo_en_curso
from .proveedores import exigir_destino

VISIBLES = ("proveedor", "cuenta", "fecha", "numero", "desde", "hasta", "moneda", "archivo", "enlace", "lectura",
            "validacion", "motivo")

CORRIDA = ("corrida", "proveedor", "cuenta", "inicio", "fin", "dias", "estado", "pantallas", "codigo_por", "motivo_codigo",
           "ejecucion", "comprobacion", "vistos", "nuevas", "ya_estaban", "digitales", "en_camino", "sin_leer", "por_revisar",
           # Quién la pidió; si se cayó, en qué pantalla y con qué clase de error; del código, cuánto tardó y si sirvió. Nunca el número.
           "pidio", "paso", "error", "codigo_segundos", "codigo_sirvio", "alcance",
           "trabajo")  # el pedido del que salió

# La entrega de cada mes. La llave lleva el proveedor; un registro anterior conserva la suya hasta que se migre (`migrar.py`).
ENTREGA = ("proveedor", "cuenta", "mes", "factura", "recibo", "motivo", "enlace_factura", "enlace_recibo", "actualizada", "claves")
# La bandeja de salida: una fila por versión de documento y destino. Se escribe antes de enviar, así un corte no pierde el rastro.
SALIDA = ("entrega", "destino", "empresa", "proveedor", "cuenta", "periodo", "tipo", "referencia", "version", "clave", "carpeta", "nombre", "archivo",
          "huella", "estado", "resultado", "enlace", "remoto", "origen_huella", "motivo", "intentos", "trabajo", "corrida", "creada", "actualizada",
          "confirmada")
CUENTA = ("cuenta", "proveedor", "empresa", "carpeta", "estado", "motivo", "actualizada")
MAXIMO_DE_ENVIOS = 5  # el horario no insiste más; una persona sí puede

OTROS_DATOS = "Llegó otra vez con otros datos: hay que decidir cuál vale."


def _ahora():
    return datetime.now(UTC).isoformat(timespec="seconds")


def titular_de(correo):
    """Distingue dos cuentas que al taparlas se ven igual, sin guardar el correo. Solo vive en el registro."""
    return hashlib.sha256(f"finanzas|{str(correo).strip().lower()}".encode()).hexdigest()[:16]


def crear_entregas(por_proveedor=True):
    llave = "proveedor, cuenta, mes" if por_proveedor else "cuenta, mes"
    return f"CREATE TABLE entregas ({', '.join(f'{c} TEXT' for c in ENTREGA)}, PRIMARY KEY ({llave}))"


class Registro:
    _corrida, _pidio, _vistas, _cuenta, _trabajo, _titular = None, None, None, None, None, None

    def __init__(self, ruta):
        self._ruta, self._pidio, self._trabajo = str(ruta), quien_pidio(), trabajo_en_curso()
        self._sql("CREATE TABLE IF NOT EXISTS facturas (proveedor TEXT NOT NULL, clave TEXT NOT NULL, cuenta TEXT, "
                  "fecha TEXT, numero TEXT, pedido TEXT, desde TEXT, hasta TEXT, moneda TEXT, total TEXT, archivo TEXT, "
                  "bajada TEXT, PRIMARY KEY (proveedor, clave))")
        if "enlace" not in {c["name"] for c in self._sql("PRAGMA table_info(facturas)")}:
            self._sql("ALTER TABLE facturas ADD COLUMN enlace TEXT")  # el enlace de Drive, cuando ya se subió
        columnas = {c["name"] for c in self._sql("PRAGMA table_info(facturas)")}
        # cargo y tarjeta: el cargo del módulo de gastos con el que se emparejó. lectura, validacion y motivo: cómo
        # se leyó (texto u OCR) y si sus sumas cuadran.
        for nueva in ("cargo", "tarjeta", "lectura", "validacion", "motivo", "corrida", "neto", "impuestos", "huella", "leida", "subida", "sincronizada",
                      "titular", "entrega", "entregada"):  # entrega: su enlace en la carpeta compartida, por mes y cuenta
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

        # Las líneas de una factura que no viene por envíos, como las de Adobe.
        self._sql("CREATE TABLE IF NOT EXISTS lineas (proveedor TEXT NOT NULL, clave TEXT NOT NULL, linea INTEGER NOT NULL, "
                  "descripcion TEXT, cantidad TEXT, precio TEXT, descuento TEXT, neto TEXT, impuestos TEXT, total TEXT, "
                  "PRIMARY KEY (proveedor, clave, linea))")
        # Otras formas en que la página ha mostrado una factura que ya está, y sus versiones con otros datos.
        self._sql("CREATE TABLE IF NOT EXISTS claves_vistas (proveedor TEXT NOT NULL, vista TEXT NOT NULL, clave TEXT NOT NULL, "
                  "PRIMARY KEY (proveedor, vista))")
        self._sql("CREATE TABLE IF NOT EXISTS versiones (proveedor TEXT NOT NULL, clave TEXT NOT NULL, huella TEXT, archivo TEXT, "
                  "fecha TEXT, moneda TEXT, total TEXT, corrida TEXT, vista_en TEXT)")

        # El recibo de cada factura, con su propio estado: descargado, por revisar o falta.
        self._sql("CREATE TABLE IF NOT EXISTS recibos (proveedor TEXT NOT NULL, clave TEXT NOT NULL, estado TEXT, archivo TEXT, huella TEXT, "
                  "motivo TEXT, vista TEXT, entrega TEXT, entregada TEXT, PRIMARY KEY (proveedor, clave))")
        # tarjeta y pagado: con qué tarjeta (su terminación) y qué día se pagó, para encontrar el cargo.
        self._agregar("recibos", "tarjeta", "pagado", "corrida")  # corrida: la que lo bajó
        # Cómo va la entrega de cada cuenta y mes, para el reporte. Sin importes ni correos.
        if not self._sql("SELECT 1 FROM sqlite_master WHERE name = 'entregas'"):
            self._sql(crear_entregas().replace("CREATE TABLE", "CREATE TABLE IF NOT EXISTS"))
        self._agregar("entregas", "proveedor", "claves")  # claves: las facturas de ese mes, una por línea

        # Las cuentas autorizadas, su empresa y su carpeta; y cada documento que sale hacia una carpeta.
        self._sql(f"CREATE TABLE IF NOT EXISTS cuentas ({', '.join(f'{c} TEXT' for c in CUENTA)}, PRIMARY KEY (cuenta))")
        self._sql(f"CREATE TABLE IF NOT EXISTS salidas ({', '.join(c + (' INTEGER' if c in ('version', 'intentos') else ' TEXT') for c in SALIDA)}, "
                  "PRIMARY KEY (entrega), UNIQUE (destino, proveedor, cuenta, periodo, tipo, referencia, version))")

        # Qué filas de la hoja de seguimiento ya confirmó Drive, y con qué contenido.
        self._sql("CREATE TABLE IF NOT EXISTS seguimiento (hoja TEXT, fila TEXT, huella TEXT, actualizada TEXT, PRIMARY KEY (hoja, fila))")

        # La traza: una fila por corrida, también de las que fallan. Sin clave, código ni importes.
        self._sql(f"CREATE TABLE IF NOT EXISTS corridas ({', '.join(f'{c} TEXT' for c in CORRIDA)}, PRIMARY KEY (corrida))")
        self._agregar("corridas", *CORRIDA, "con_hechos", "titular")  # con_hechos: desde que se anotan; de las anteriores no se sabe si entraron

        # Los hechos de cada corrida (`hechos.py`). Solo se agregan.
        self._sql(f"CREATE TABLE IF NOT EXISTS hechos ({', '.join(f'{c} TEXT' for c in HECHO)}, PRIMARY KEY (hecho))")
        self._sql("CREATE INDEX IF NOT EXISTS hechos_por_cuenta ON hechos (cuenta, hora)")
        self._sql("CREATE UNIQUE INDEX IF NOT EXISTS una_confirmacion ON hechos (entrega) WHERE tipo = 'entrega_confirmada'")

        # La bitácora: cada aviso, en orden. No se borra ni se reemplaza.
        self._sql(f"CREATE TABLE IF NOT EXISTS novedades (id INTEGER PRIMARY KEY AUTOINCREMENT, {', '.join(f'{c} TEXT' for c in NOVEDAD)})")

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._ruta, timeout=30)) as c, c:  # espera su turno: un aviso no se pierde por otro que escribe
            c.row_factory = sqlite3.Row
            return c.execute(consulta, valores).fetchall()

    def _en_una(self, *pasos):
        """Varias escrituras que valen todas o ninguna. Cada paso: la consulta y sus valores."""
        with closing(sqlite3.connect(self._ruta, timeout=30)) as c, c:
            for consulta, valores in pasos:
                c.execute(consulta, valores)

    def version(self):
        """2: la entrega distingue el proveedor. 1: todavía no, y dos proveedores no pueden compartir nombre de cuenta."""
        return 2 if any(c["name"] == "proveedor" and c["pk"] for c in self._sql("PRAGMA table_info(entregas)")) else 1

    def de(self, correo):
        """El mismo registro, que además marca de qué titular es lo que guarda."""
        propio = copy.copy(self)
        propio._titular = titular_de(correo)
        if self._corrida:
            self._sql("UPDATE corridas SET titular = ? WHERE corrida = ?", propio._titular, self._corrida)
        return propio

    def _agregar(self, tabla, *columnas):
        hay = {c["name"] for c in self._sql(f"PRAGMA table_info({tabla})")}
        for nueva in columnas:
            if nueva not in hay:
                self._sql(f"ALTER TABLE {tabla} ADD COLUMN {nueva} TEXT")

    def tiene(self, proveedor, clave, carpeta=None):
        """¿Ya está? Con `carpeta`, solo si su PDF sigue ahí o ya quedó en Drive: si se perdió, hay que bajarlo otra vez."""
        filas = self._sql("SELECT archivo, enlace FROM facturas WHERE proveedor = ? AND clave = COALESCE((SELECT clave FROM claves_vistas "
                          "WHERE proveedor = ? AND vista = ?), ?)", proveedor, proveedor, clave, clave)
        if not filas:
            return False
        return carpeta is None or bool(filas[0]["enlace"]) or (Path(carpeta) / (filas[0]["archivo"] or "")).is_file()

    def misma(self, proveedor, numero, huella=None):
        """La factura ya registrada con ese número o ese PDF, o None."""
        filas = self._sql("SELECT * FROM facturas WHERE proveedor = ? AND ((? <> '' AND numero = ?) OR huella = ?) LIMIT 1", proveedor,
                          numero or "", numero, huella)
        return dict(filas[0]) if filas else None

    def reconocer(self, proveedor, cuenta, clave, fecha, pedido):
        """Si esa fecha y ese pedido son de una sola factura de la cuenta, anota que `clave` es otra forma de verla."""
        filas = self._sql("SELECT clave FROM facturas WHERE proveedor = ? AND cuenta = ? AND fecha = ? AND pedido = ?", proveedor, cuenta,
                          fecha, pedido) if fecha and pedido else []
        if len(filas) != 1:
            return False
        self._ver_como(proveedor, clave, filas[0]["clave"])
        return True

    def _ver_como(self, proveedor, vista, clave):
        if vista != clave:
            self._sql("INSERT OR REPLACE INTO claves_vistas VALUES (?, ?, ?)", proveedor, vista, clave)

    def registrar(self, proveedor, cuenta, clave, datos, archivo, lectura=None, validacion=None, huella=None):
        """Guarda la factura si es nueva. Devuelve «nueva», «repetida» o «distinta» (el mismo número con otros datos)."""
        previa = self.misma(proveedor, datos.get("numero"), huella)
        if previa is None:
            return "nueva" if self.guardar(proveedor, cuenta, clave, datos, archivo, lectura, validacion, huella) else "repetida"
        self._ver_como(proveedor, clave, previa["clave"])
        texto = lambda v: None if v is None else str(v)  # noqa: E731
        nuevos = {c: texto(datos.get(c)) for c in ("fecha", "moneda", "total")}
        cambia = lambda otra: any(None not in (otra[c], v) and otra[c] != v for c, v in nuevos.items())  # noqa: E731
        if not cambia(previa) or not all(cambia(v) for v in self.versiones(proveedor, previa["clave"])):
            return "repetida"
        self._sql("INSERT INTO versiones VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", proveedor, previa["clave"], huella, archivo, *nuevos.values(),
                  self._corrida, _ahora())
        self.anotar_validacion(proveedor, previa["clave"], previa["lectura"],
                               {"estado": previa["validacion"], "motivos": [previa["motivo"]] if previa["motivo"] else []})
        return "distinta"

    def versiones(self, proveedor, clave):
        return [dict(f) for f in self._sql("SELECT * FROM versiones WHERE proveedor = ? AND clave = ? ORDER BY rowid", proveedor, clave)]

    def guardar(self, proveedor, cuenta, clave, datos, archivo, lectura=None, validacion=None, huella=None):
        """Guarda la factura, con cómo se leyó y si cuadra. Devuelve False si ya estaba."""
        if self.tiene(proveedor, clave):
            return False
        texto = lambda v: None if v is None else str(v)
        self.guardar_detalle(proveedor, clave, datos)  # antes que la factura: si algo se corta, el pedido se vuelve a bajar
        self._sql("INSERT INTO facturas (proveedor, clave, cuenta, fecha, numero, pedido, desde, hasta, moneda, total, "
                  "archivo, neto, impuestos, huella, bajada, corrida, titular) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", proveedor, clave, cuenta,
                  texto(datos.get("fecha")), datos.get("numero"), datos.get("pedido"), texto(datos.get("desde")),
                  texto(datos.get("hasta")), datos.get("moneda"), texto(datos.get("total")), archivo,
                  texto(datos.get("neto")), texto(datos.get("impuestos")), huella, _ahora(), self._corrida, self._titular)
        if lectura or validacion:
            self.anotar_validacion(proveedor, clave, lectura, validacion or {})
        return True

    # --- La entrega por mes y cuenta ---------------------------------------------------------------------------------

    def clave_de(self, proveedor, vista):
        filas = self._sql("SELECT clave FROM claves_vistas WHERE proveedor = ? AND vista = ?", proveedor, vista)
        return filas[0]["clave"] if filas else vista

    def con_recibo(self, proveedor, cuenta, titular=None):
        """Las facturas de una cuenta con lo que se sabe de su recibo. Trae el total: no es para el modelo.

        `cuenta` es el correo tapado, y dos cuentas pueden verse igual: con `titular` no entran las que son de otra. Las que se
        bajaron antes de guardarlo no lo dicen, y se siguen viendo."""
        titular = titular or self._titular
        return [dict(f) for f in self._sql(
            "SELECT f.*, r.estado AS r_estado, r.archivo AS r_archivo, r.motivo AS r_motivo, r.entrega AS r_entrega, r.corrida AS r_corrida FROM facturas f "
            "LEFT JOIN recibos r ON r.proveedor = f.proveedor AND r.clave = f.clave WHERE f.proveedor = ? AND f.cuenta = ? "
            "AND (? IS NULL OR f.titular IS NULL OR f.titular = ?) ORDER BY f.fecha, f.clave", proveedor, cuenta, titular, titular)]

    def titular_de_la_corrida(self, corrida):
        filas = self._sql("SELECT titular FROM corridas WHERE corrida = ?", corrida)
        return filas[0]["titular"] if filas else None

    def anotar_recibo(self, proveedor, clave, estado, archivo=None, huella=None, motivo=None):
        self._sql("INSERT INTO recibos (proveedor, clave, estado, archivo, huella, motivo, vista, corrida) VALUES (?, ?, ?, ?, ?, ?, ?, ?) "
                  "ON CONFLICT (proveedor, clave) DO UPDATE SET estado = excluded.estado, archivo = excluded.archivo, huella = excluded.huella, "
                  "motivo = excluded.motivo, vista = excluded.vista, corrida = excluded.corrida", proveedor, clave, estado, archivo, huella, motivo,
                  _ahora(), self._corrida)

    def recibo_de_otra(self, proveedor, clave, huella):
        """¿Ese mismo archivo ya es el recibo de otra factura?"""
        return bool(self._sql("SELECT 1 FROM recibos WHERE proveedor = ? AND clave <> ? AND huella = ? LIMIT 1", proveedor, clave, huella))

    def anotar_entrega(self, proveedor, clave, tipo, enlace):
        """El documento quedó en la carpeta compartida."""
        tabla = {"factura": "facturas", "recibo": "recibos"}[tipo]
        self._sql(f"UPDATE {tabla} SET entrega = ?, entregada = ? WHERE proveedor = ? AND clave = ?", enlace, _ahora(), proveedor, clave)

    def anotar_situacion(self, filas):
        vieja = self.version() == 1
        for f in filas:
            f = {**f, "proveedor": f.get("proveedor") or "", "actualizada": _ahora()}
            if vieja and any(e["proveedor"] and f["proveedor"] and e["proveedor"] != f["proveedor"] for e in self._sql(
                    "SELECT proveedor FROM entregas WHERE cuenta = ? AND mes = ?", f["cuenta"], f["mes"])):
                self.anotar_novedad("necesita_persona", f"No se anotó la entrega de {f['proveedor']} {f['cuenta']} {f['mes']}: otro proveedor usa ese "
                                    "nombre y el registro tiene la llave anterior. Qué hacer: migrarlo.", f["cuenta"], f["mes"], origen="entrega")
                continue
            self._sql(f"INSERT OR REPLACE INTO entregas ({', '.join(ENTREGA)}) VALUES ({', '.join('?' * len(ENTREGA))})", *(f.get(c) for c in ENTREGA))

    def entregas(self):
        return [dict(f) for f in self._sql("SELECT * FROM entregas ORDER BY mes, cuenta, proveedor")]

    def recibos_sin_leer(self):
        """Los recibos comprobados a los que les falta la tarjeta o el día."""
        return [dict(f) for f in self._sql("SELECT proveedor, clave, archivo FROM recibos WHERE estado = 'descargado' AND archivo IS NOT NULL "
                                           "AND (tarjeta IS NULL OR pagado IS NULL)")]

    def anotar_pago(self, proveedor, clave, tarjeta, pagado):
        self._sql("UPDATE recibos SET tarjeta = ?, pagado = ? WHERE proveedor = ? AND clave = ?", tarjeta, pagado, proveedor, clave)

    def entregas_con_pago(self):
        """Una fila por factura entregada, con lo que hace falta para encontrar su cargo. Trae importes: solo para el Excel."""
        pagos = {(f["proveedor"], f["clave"]): dict(f) for f in self._sql(
            "SELECT f.proveedor, f.clave, f.numero, f.fecha, f.moneda, f.total, r.tarjeta, r.pagado, "
            "f.corrida AS corrida_de_la_factura, r.corrida AS corrida_del_recibo FROM facturas f "
            "LEFT JOIN recibos r ON r.proveedor = f.proveedor AND r.clave = f.clave")}
        return [{**e, **pagos.get((e["proveedor"], clave), {})} for e in self.entregas() for clave in (e["claves"] or "").split("\n")]

    # --- Las cuentas autorizadas ---------------------------------------------------------------------------------------

    def anotar_cuentas(self, filas):
        for f in filas:
            f = {**f, "actualizada": _ahora()}
            self._sql(f"INSERT OR REPLACE INTO cuentas ({', '.join(CUENTA)}) VALUES ({', '.join('?' * len(CUENTA))})", *(f.get(c) for c in CUENTA))

    def cuentas(self):
        return [dict(f) for f in self._sql("SELECT * FROM cuentas ORDER BY cuenta")]

    # --- La bandeja de salida ------------------------------------------------------------------------------------------

    def salidas(self, estado=None):
        return [dict(f) for f in self._sql("SELECT * FROM salidas WHERE (? IS NULL OR estado = ?) ORDER BY rowid", estado, estado)]

    def salida(self, entrega):
        filas = self._sql("SELECT * FROM salidas WHERE entrega = ?", entrega)
        return dict(filas[0]) if filas else None

    def preparar_salida(self, **datos):
        """La fila de ese documento para ese destino. La misma versión es siempre la misma fila, también después de un corte.

        Otro contenido con la misma referencia es otra versión: si la anterior pudo llegar a Drive, la decide una persona."""
        exigir_destino(datos["proveedor"], datos["destino"], datos["tipo"])
        lugar = tuple(datos[c] for c in ("destino", "proveedor", "cuenta", "periodo", "tipo", "referencia"))
        previas = self._sql("SELECT * FROM salidas WHERE destino = ? AND proveedor = ? AND cuenta = ? AND periodo = ? AND tipo = ? AND referencia = ? "
                            "ORDER BY version", *lugar)
        misma = next((p for p in previas if p["huella"] == datos["huella"]), None)
        if misma:
            return dict(misma)
        choca = any(p["estado"] in ("confirmada", "enviando", "por_verificar") for p in previas)
        empresa = self._sql("SELECT empresa FROM cuentas WHERE cuenta = ?", datos["cuenta"])
        fila = {**dict.fromkeys(SALIDA), **datos, "entrega": f"e-{hashlib.sha256('|'.join((*lugar, datos['huella'])).encode()).hexdigest()[:16]}",
                "empresa": empresa[0]["empresa"] if empresa else None, "version": len(previas) + 1, "intentos": 0, "trabajo": self._trabajo,
                "estado": "conflicto" if choca else "pendiente", "motivo": "Ya se entregó otro archivo con esa referencia." if choca else None,
                "creada": _ahora(), "actualizada": _ahora()}
        self._sql(f"INSERT OR IGNORE INTO salidas ({', '.join(SALIDA)}) VALUES ({', '.join('?' * len(SALIDA))})", *(fila[c] for c in SALIDA))
        if choca:
            self.anotar_hecho("entrega_en_conflicto", fila["cuenta"], entrega=fila["entrega"], motivo="otra_version")
        else:  # las que no salieron ya no van: vale el último contenido
            self._sql("UPDATE salidas SET estado = 'descartada', actualizada = ? WHERE entrega <> ? AND destino = ? AND proveedor = ? AND cuenta = ? "
                      "AND periodo = ? AND tipo = ? AND referencia = ? AND estado IN ('pendiente', 'fallida')", _ahora(), fila["entrega"], *lugar)
        return fila

    def es_del_horario(self):
        return self._pidio == "horario"

    def puede_salir(self, fila):
        return not self.es_del_horario() or fila["intentos"] < MAXIMO_DE_ENVIOS

    def empezar_salida(self, fila):
        """Queda escrito antes de enviar: si algo se corta aquí, la próxima vez se pregunta en Drive antes de repetir."""
        self._sql("UPDATE salidas SET estado = 'enviando', intentos = intentos + 1, actualizada = ? WHERE entrega = ?", _ahora(), fila["entrega"])
        self.anotar_hecho("entrega_iniciada", fila["cuenta"], entrega=fila["entrega"], corrida=fila["corrida"])

    def confirmar_salida(self, entrega, resultado, enlace, remoto, origen):
        """Drive lo tiene. La entrega, la factura y el hecho se anotan juntos. Repetirlo no suma otra."""
        fila, hora = dict(self._sql("SELECT * FROM salidas WHERE entrega = ?", entrega)[0]), _ahora()
        hecho = self._hecho("entrega_confirmada", fila["cuenta"], entrega=entrega, corrida=fila["corrida"], motivo=resultado, evidencia=origen)
        tabla = {"factura": "facturas", "recibo": "recibos"}.get(fila["tipo"])  # los movimientos de millas no tienen tabla aquí
        suya = [(f"UPDATE {tabla} SET entrega = ?, entregada = ? WHERE proveedor = ? AND clave = ?",
                 (enlace, hora, fila["proveedor"], fila["clave"]))] if tabla else []
        self._en_una(
            ("UPDATE salidas SET estado = 'confirmada', resultado = ?, enlace = ?, remoto = ?, origen_huella = ?, motivo = NULL, actualizada = ?, "
             "confirmada = COALESCE(confirmada, ?) WHERE entrega = ?", (resultado, enlace, remoto, origen, hora, hora, entrega)),
            *suya,
            (f"INSERT OR IGNORE INTO hechos ({', '.join(HECHO)}) VALUES ({', '.join('?' * len(HECHO))})", [hecho[c] for c in HECHO]))

    def dejar_salida(self, fila, estado, motivo, clase):
        """No quedó confirmada. `motivo`: para la persona; `clase`: de la lista corta."""
        self._sql("UPDATE salidas SET estado = ?, motivo = ?, actualizada = ? WHERE entrega = ?", estado, motivo, _ahora(), fila["entrega"])
        self.anotar_hecho({"conflicto": "entrega_en_conflicto", "fallida": "entrega_fallida"}.get(estado, "entrega_por_verificar"), fila["cuenta"],
                          entrega=fila["entrega"], corrida=fila["corrida"], motivo=clase)

    # --- Las vistas y la hoja de seguimiento ---------------------------------------------------------------------------

    def corridas_con_hechos(self):
        return {f["corrida"] for f in self._sql("SELECT corrida FROM corridas WHERE con_hechos IS NOT NULL")}

    def documentos(self):
        """Cada factura y cada recibo que se bajó, con su entrega. Sin importes. `tapado`: el correo, que no debe salir en ninguna vista."""
        return [dict(f) for f in self._sql(
            "SELECT proveedor, clave, 'factura' AS tipo, substr(fecha, 1, 7) AS periodo, numero AS referencia, corrida, cuenta AS tapado, bajada, entrega, entregada, "
            "CASE WHEN validacion IS NOT NULL AND validacion <> 'consistente' THEN 'por revisar' ELSE 'descargado' END AS estado FROM facturas "
            "UNION ALL SELECT r.proveedor, r.clave, 'recibo', substr(f.fecha, 1, 7), f.numero, r.corrida, f.cuenta, r.vista, r.entrega, r.entregada, r.estado "
            "FROM recibos r JOIN facturas f ON f.proveedor = r.proveedor AND f.clave = r.clave WHERE r.archivo IS NOT NULL OR r.entrega IS NOT NULL")]

    def en_la_hoja(self):
        return {(f["hoja"], f["fila"]): f["huella"] for f in self._sql("SELECT hoja, fila, huella FROM seguimiento")}

    def anotar_en_la_hoja(self, filas):
        self._en_una(*(("INSERT OR REPLACE INTO seguimiento VALUES (?, ?, ?, ?)", (*f, _ahora())) for f in filas))

    # --- La bitácora ---------------------------------------------------------------------------------------------------

    def anotar_novedad(self, tipo, mensaje, cuenta=None, mes=None, origen="cuentas"):
        """Guarda un aviso. Si no se puede, el trabajo sigue: la bitácora nunca frena una entrega."""
        try:
            self._sql(f"INSERT INTO novedades ({', '.join(NOVEDAD)}) VALUES ({', '.join('?' * len(NOVEDAD))})", _ahora(), self._corrida, origen,
                      cuenta, mes, tipo, limpiar(mensaje))
        except sqlite3.Error:
            return False
        return True

    def contando(self, decir, cuenta):
        """El mismo `decir`, que además deja cada aviso en la bitácora y recuerda por qué pantallas pasó, por si la corrida se cae."""
        def dice(texto):
            if self._vistas is not None and str(texto).startswith("Pantalla: "):
                self._vistas.append(str(texto).removeprefix("Pantalla: "))
            self.anotar_novedad("necesita_persona" if re.search(r"pasa tú|escríbelo|lo escribe la persona", str(texto), re.I) else "aviso", texto, cuenta)
            decir(texto)
        return dice

    def novedades(self, desde=None, cuenta=None, limite=50, otras=()):
        """Lo que ha pasado, de lo más viejo a lo más nuevo. `otras`: las de n8n. Las corridas anteriores a la bitácora también salen."""
        propias = [{c: f[c] for c in NOVEDAD} for f in self._sql("SELECT * FROM novedades ORDER BY id DESC LIMIT 5000")][::-1]
        anotadas = {f["corrida"] for f in propias}
        viejas = [{"hora": c["fin"] or c["inicio"], "corrida": c["corrida"], "origen": "cuentas", "cuenta": c["proveedor"], "mes": None,
                   "tipo": tipo, "mensaje": mensaje} for c in self.corridas(limite=500)[::-1] if c["corrida"] not in anotadas
                  for tipo, mensaje in [de_la_corrida(c["estado"], c["nuevas"], c["ya_estaban"])]]
        return juntar(viejas, propias, otras, desde=desde, cuenta=cuenta, limite=limite)

    # --- La traza de cada corrida -----------------------------------------------------------------------------------

    def empezar_corrida(self, proveedor, dias=None):
        """Anota que empezó y devuelve el registro que marca con ella cada factura nueva."""
        propio = copy.copy(self)
        propio._corrida, propio._vistas, propio._cuenta = f"c-{uuid.uuid4().hex[:12]}", [], proveedor
        self._sql("INSERT INTO corridas (corrida, proveedor, inicio, dias, estado, pidio, trabajo, con_hechos) VALUES (?, ?, ?, ?, 'en_curso', ?, ?, '1')",
                  propio._corrida, proveedor, _ahora(), dias, self._pidio, self._trabajo)
        return propio, propio._corrida

    def cerrar_corrida(self, corrida, **datos):
        datos["fin"] = _ahora()
        campos = [c for c in CORRIDA if c in datos]
        self._sql(f"UPDATE corridas SET {', '.join(f'{c} = ?' for c in campos)} WHERE corrida = ?",
                  *[None if datos[c] is None else str(datos[c]) for c in campos], corrida)

    def cerrar_cortadas(self):
        """Las corridas que quedaron abiertas porque se apagó el equipo o se mató el proceso. Solo con el turno tomado."""
        for f in self._sql("SELECT corrida, proveedor FROM corridas WHERE estado = 'en_curso'"):
            self.cerrar_corrida(f["corrida"], estado="interrumpida")
            suya = copy.copy(self)
            suya._corrida = f["corrida"]
            suya.anotar_novedad(*de_la_corrida("interrumpida"), f["proveedor"])

    def corridas(self, proveedor=None, limite=50):
        """Las últimas, la más reciente primero."""
        cuentas = ("vistos", "nuevas", "ya_estaban", "digitales", "en_camino", "sin_leer", "por_revisar", "dias")
        filas = self._sql("SELECT * FROM corridas WHERE (? IS NULL OR proveedor = ? OR proveedor LIKE ? || ':%') "
                          "ORDER BY inicio DESC, rowid DESC LIMIT ?", proveedor, proveedor, proveedor, limite)
        return [{c: int(f[c]) if c in cuentas and f[c] is not None else f[c] for c in CORRIDA} for f in filas]

    def pantallas(self):
        """Por dónde pasó esta corrida, aunque no haya terminado."""
        return list(self._vistas or [])

    # --- Los hechos: visitas, intentos y accesos -----------------------------------------------------------------------

    def anotar_hecho(self, tipo, cuenta=None, **datos):
        """Agrega un hecho. Como la bitácora, si no se puede escribir el trabajo sigue: devuelve False."""
        fila = self._hecho(tipo, cuenta, **datos)
        try:
            self._sql(f"INSERT INTO hechos ({', '.join(HECHO)}) VALUES ({', '.join('?' * len(HECHO))})", *(fila[c] for c in HECHO))
        except sqlite3.Error:
            return False
        return True

    def _hecho(self, tipo, cuenta=None, **datos):
        if tipo not in TIPOS:
            raise ValueError(f"No es un hecho conocido: {tipo}")
        return {"hecho": nuevo("h"), "hora": datetime.now(UTC).isoformat(timespec="milliseconds"), "tipo": tipo, "cuenta": cuenta or self._cuenta,
                "trabajo": self._trabajo, "corrida": datos.get("corrida") or self._corrida, **{c: datos.get(c) for c in ("visita", "intento", "reto", "entrega")},
                **{c: palabra(datos.get(c)) for c in ("motivo", "evidencia", "responsable")}}

    def hechos(self, cuenta=None, desde=None, corrida=None):
        """En el orden en que pasaron. `desde`: una hora en UTC."""
        return [dict(f) for f in self._sql("SELECT * FROM hechos WHERE (? IS NULL OR cuenta = ?) AND (? IS NULL OR hora >= ?) AND (? IS NULL OR "
                                           "corrida = ?) ORDER BY rowid", cuenta, cuenta, desde, desde, corrida, corrida)]

    def resumen_por_cuenta(self):
        """Cómo va cada cuenta: cuántas corridas hubo, cuántas de verdad entraron, cómo terminó la última y cuántos fallos seguidos lleva.

        `corridas` no son accesos: también cuentan las que fallaron antes de abrir el portal. Los accesos salen de los hechos; de
        las corridas anteriores a ellos no se sabe, y eso se dice en vez de suponerlo."""
        cuentas, hechos = {}, {}
        for h in self.hechos():
            hechos.setdefault(h["cuenta"], []).append(h)
        for f in self._sql("SELECT corrida, proveedor, inicio, fin, estado, nuevas, ya_estaban, con_hechos FROM corridas ORDER BY inicio, rowid"):
            c = cuentas.setdefault(f["proveedor"], {"cuenta": f["proveedor"], "corridas": 0, "corridas_sin_dato": 0, "con_dato_desde": None, "bien": 0,
                                                    "fallos_seguidos": 0, "ultimo_bueno": None})
            c["corridas"] += 1
            if f["con_hechos"]:
                c["con_dato_desde"] = c["con_dato_desde"] or hora_local(f["inicio"])
            else:
                c["corridas_sin_dato"] += 1
            if f["estado"] == "completado":
                c.update(bien=c["bien"] + 1, fallos_seguidos=0, ultimo_bueno=hora_local(f["fin"]))
            elif f["estado"] != "en_curso":
                c["fallos_seguidos"] += 1
            c.update(ultimo=f["estado"], ultima_vez=hora_local(f["fin"] or f["inicio"]), _ultima=f)
        for c in cuentas.values():
            f, suyos = c.pop("_ultima"), contar(hechos.get(c["cuenta"], []))
            c.update(suyos if c["con_dato_desde"] else dict.fromkeys(suyos, SIN_DATO))
            dicho = self._sql("SELECT mensaje FROM novedades WHERE corrida = ? AND origen = 'cuentas' AND tipo <> 'empezo' ORDER BY id DESC LIMIT 1",
                              f["corrida"]) if f["estado"] != "en_curso" else []
            c["que_paso"] = dicho[0]["mensaje"] if dicho else de_la_corrida(f["estado"], f["nuevas"], f["ya_estaban"])[1]
        return [cuentas[c] for c in sorted(cuentas)]

    def guardar_detalle(self, proveedor, clave, datos):
        """Las líneas de la factura, o los envíos y artículos del pedido. Repetirlo deja lo mismo."""
        texto, linea = lambda v: None if v is None else str(v), 0
        for i, una in enumerate(datos.get("lineas") or [], start=1):
            self._sql("INSERT OR REPLACE INTO lineas VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", proveedor, clave, i, *(texto(una[c]) for c in (
                "descripcion", "cantidad", "precio", "descuento", "neto", "impuestos", "total")))
        for i, envio in enumerate(datos.get("envios") or [], start=1):
            self._sql("INSERT OR REPLACE INTO envios VALUES (?, ?, ?, ?, ?, ?, ?)", proveedor, clave, i, texto(envio["fecha"]),
                      texto(envio["neto"]), texto(envio["impuestos"]), texto(envio["total"]))
            for articulo in envio["articulos"]:
                linea += 1
                self._sql("INSERT OR REPLACE INTO articulos VALUES (?, ?, ?, ?, ?, ?, ?)", proveedor, clave, linea, i,
                          articulo["descripcion"], articulo["cantidad"], texto(articulo["precio"]))

    def pedidos(self, proveedor):
        """Los pedidos con sus envíos y artículos, para el cruce y el inventario. Trae importes: no es para el modelo."""
        salida = [dict(f) for f in self._sql("SELECT clave AS pedido, cuenta, fecha, moneda, total, enlace, archivo, lectura, validacion, corrida "
                                             "FROM facturas WHERE proveedor = ? ORDER BY fecha, clave", proveedor)]
        for pedido in salida:
            pedido["envios"] = [dict(f) for f in self._sql("SELECT envio, fecha, neto, impuestos, total FROM envios WHERE proveedor = ? "
                                                          "AND clave = ? ORDER BY envio", proveedor, pedido["pedido"])]
            pedido["articulos"] = [dict(f) for f in self._sql("SELECT linea, envio, descripcion, cantidad, precio FROM articulos WHERE "
                                                             "proveedor = ? AND clave = ? ORDER BY linea", proveedor, pedido["pedido"])]
        return salida

    def anotar_validacion(self, proveedor, clave, lectura, validacion):
        estado, motivos = validacion.get("estado"), list(validacion.get("motivos") or [])
        if self.versiones(proveedor, clave):  # llegó con otros datos: lo decide una persona, aunque sus sumas cuadren
            estado, motivos = "requiere_revision", [*(m for m in motivos if m != OTROS_DATOS), OTROS_DATOS]
        self._sql("UPDATE facturas SET lectura = ?, validacion = ?, motivo = ?, leida = COALESCE(leida, ?) WHERE proveedor = ? "
                  "AND clave = ?", lectura, estado, "; ".join(motivos) or None, _ahora(), proveedor, clave)

    def completar(self, proveedor, clave, datos, huella):
        """Llena lo que faltaba con lo leído del PDF guardado. No cambia lo que ya estaba."""
        campos = {c: datos.get(c) for c in ("fecha", "pedido", "desde", "hasta", "moneda", "total", "neto", "impuestos")}
        self._sql(f"UPDATE facturas SET {', '.join(f'{c} = COALESCE({c}, ?)' for c in campos)}, huella = ? WHERE proveedor = ? AND clave = ?",
                  *(None if v is None else str(v) for v in campos.values()), huella, proveedor, clave)
        self.guardar_detalle(proveedor, clave, datos)

    def sin_completar(self, proveedor):
        return [dict(f) for f in self._sql("SELECT clave, archivo FROM facturas WHERE proveedor = ? AND huella IS NULL", proveedor)]

    def completas(self):
        """Cada factura con sus líneas y su estado, para el Excel. Trae importes: no es para el modelo."""
        salida = []
        for fila in self._sql("SELECT * FROM facturas ORDER BY proveedor, fecha, numero, clave"):
            f = dict(fila)
            revisar = f["validacion"] not in (None, "consistente") or f["lectura"] not in (None, "texto")
            f["estado"] = ("por revisar" if revisar else "descargada" if f["validacion"] is None else "leída" if not f["enlace"]
                           else "sincronizada" if f["sincronizada"] else "en Drive")
            f["lineas"] = [dict(x) for x in self._sql("SELECT * FROM lineas WHERE proveedor = ? AND clave = ? ORDER BY linea", f["proveedor"],
                                                      f["clave"])] or [dict(x) for x in self._sql(
                "SELECT * FROM articulos WHERE proveedor = ? AND clave = ? ORDER BY linea", f["proveedor"], f["clave"])]
            salida.append(f)
        return salida

    def anotar_sincronizadas(self, llaves):
        for proveedor, clave in llaves:
            self._sql("UPDATE facturas SET sincronizada = ? WHERE proveedor = ? AND clave = ?", _ahora(), proveedor, clave)

    def para_revalidar(self, proveedor):
        return [dict(f) for f in self._sql("SELECT clave, archivo FROM facturas WHERE proveedor = ?", proveedor)]

    def listar(self, proveedor=None, con_importes=False):
        campos = (*VISIBLES, "total") if con_importes else VISIBLES
        filas = self._sql(f"SELECT {', '.join(campos)} FROM facturas WHERE (? IS NULL OR proveedor = ?) "
                          "ORDER BY fecha DESC", proveedor, proveedor)
        return [dict(f) for f in filas]

    def sin_subir(self, proveedor):
        return [dict(f) for f in self._sql("SELECT clave, archivo, huella FROM facturas WHERE proveedor = ? AND enlace IS NULL "
                                           "ORDER BY fecha", proveedor)]

    def anotar_enlace(self, proveedor, clave, enlace):
        self._sql("UPDATE facturas SET enlace = ?, subida = ?, sincronizada = NULL WHERE proveedor = ? AND clave = ?", enlace, _ahora(), proveedor, clave)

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

    def soltar_cruce(self, proveedor, clave, cargo):
        """Deja libre una factura cuyo vínculo con ese cargo ya no vale. No toca lo aprendido de la tarjeta."""
        self._sql("UPDATE facturas SET cargo = NULL WHERE proveedor = ? AND clave = ? AND cargo = ?", proveedor, clave, cargo)

    def conocidas(self, proveedor):
        return [dict(f) for f in self._sql("SELECT cuenta, tarjeta, dia, veces FROM cuentas_tarjetas WHERE proveedor = ? "
                                           "ORDER BY cuenta, tarjeta", proveedor)]
