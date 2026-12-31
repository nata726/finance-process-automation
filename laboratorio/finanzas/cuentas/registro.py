"""El registro central de las facturas: una fila por factura, sin repetir. SQLite local, fuera de Git.

Una factura es la misma si coinciden el proveedor y el número (o la huella del PDF), aunque la página la muestre de otra
forma. Si llega con otros datos, se conserva la primera, la nueva queda en `versiones` y la revisa una persona.
Estados: descargada → leída → en Drive → sincronizada; o por revisar.

El importe se guarda aquí para poder emparejar la factura con su cargo, pero no sale en lo que ve el agente.
"""

import copy
import re
import sqlite3
import uuid
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

from .novedades import NOVEDAD, de_la_corrida, hora_local, juntar, limpiar, quien_pidio

VISIBLES = ("proveedor", "cuenta", "fecha", "numero", "desde", "hasta", "moneda", "archivo", "enlace", "lectura",
            "validacion", "motivo")

CORRIDA = ("corrida", "proveedor", "cuenta", "inicio", "fin", "dias", "estado", "pantallas", "codigo_por", "motivo_codigo",
           "ejecucion", "comprobacion", "vistos", "nuevas", "ya_estaban", "digitales", "en_camino", "sin_leer", "por_revisar",
           # Quién la pidió; si se cayó, en qué pantalla y con qué clase de error; del código, cuánto tardó y si sirvió. Nunca el número.
           "pidio", "paso", "error", "codigo_segundos", "codigo_sirvio")

OTROS_DATOS = "Llegó otra vez con otros datos: hay que decidir cuál vale."


def _ahora():
    return datetime.now(UTC).isoformat(timespec="seconds")


class Registro:
    _corrida, _pidio, _vistas = None, None, None

    def __init__(self, ruta):
        self._ruta, self._pidio = str(ruta), quien_pidio()
        self._sql("CREATE TABLE IF NOT EXISTS facturas (proveedor TEXT NOT NULL, clave TEXT NOT NULL, cuenta TEXT, "
                  "fecha TEXT, numero TEXT, pedido TEXT, desde TEXT, hasta TEXT, moneda TEXT, total TEXT, archivo TEXT, "
                  "bajada TEXT, PRIMARY KEY (proveedor, clave))")
        if "enlace" not in {c["name"] for c in self._sql("PRAGMA table_info(facturas)")}:
            self._sql("ALTER TABLE facturas ADD COLUMN enlace TEXT")  # el enlace de Drive, cuando ya se subió
        columnas = {c["name"] for c in self._sql("PRAGMA table_info(facturas)")}
        # cargo y tarjeta: el cargo del módulo de gastos con el que se emparejó. lectura, validacion y motivo: cómo
        # se leyó (texto u OCR) y si sus sumas cuadran.
        for nueva in ("cargo", "tarjeta", "lectura", "validacion", "motivo", "corrida", "neto", "impuestos", "huella", "leida", "subida", "sincronizada",
                      "entrega", "entregada"):  # entrega: su enlace en la carpeta compartida, por mes y cuenta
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
        self._sql("CREATE TABLE IF NOT EXISTS entregas (cuenta TEXT NOT NULL, mes TEXT NOT NULL, factura TEXT, recibo TEXT, motivo TEXT, "
                  "enlace_factura TEXT, enlace_recibo TEXT, actualizada TEXT, PRIMARY KEY (cuenta, mes))")
        self._agregar("entregas", "proveedor", "claves")  # claves: las facturas de ese mes, una por línea

        # La traza: una fila por corrida, también de las que fallan. Sin clave, código ni importes.
        self._sql(f"CREATE TABLE IF NOT EXISTS corridas ({', '.join(f'{c} TEXT' for c in CORRIDA)}, PRIMARY KEY (corrida))")
        self._agregar("corridas", *CORRIDA)

        # La bitácora: cada aviso, en orden. No se borra ni se reemplaza.
        self._sql(f"CREATE TABLE IF NOT EXISTS novedades (id INTEGER PRIMARY KEY AUTOINCREMENT, {', '.join(f'{c} TEXT' for c in NOVEDAD)})")

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._ruta, timeout=30)) as c, c:  # espera su turno: un aviso no se pierde por otro que escribe
            c.row_factory = sqlite3.Row
            return c.execute(consulta, valores).fetchall()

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
                  "archivo, neto, impuestos, huella, bajada, corrida) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", proveedor, clave, cuenta,
                  texto(datos.get("fecha")), datos.get("numero"), datos.get("pedido"), texto(datos.get("desde")),
                  texto(datos.get("hasta")), datos.get("moneda"), texto(datos.get("total")), archivo,
                  texto(datos.get("neto")), texto(datos.get("impuestos")), huella, _ahora(), self._corrida)
        if lectura or validacion:
            self.anotar_validacion(proveedor, clave, lectura, validacion or {})
        return True

    # --- La entrega por mes y cuenta ---------------------------------------------------------------------------------

    def clave_de(self, proveedor, vista):
        filas = self._sql("SELECT clave FROM claves_vistas WHERE proveedor = ? AND vista = ?", proveedor, vista)
        return filas[0]["clave"] if filas else vista

    def con_recibo(self, proveedor, cuenta):
        """Las facturas de una cuenta con lo que se sabe de su recibo. Trae el total: no es para el modelo."""
        return [dict(f) for f in self._sql(
            "SELECT f.*, r.estado AS r_estado, r.archivo AS r_archivo, r.motivo AS r_motivo, r.entrega AS r_entrega FROM facturas f "
            "LEFT JOIN recibos r ON r.proveedor = f.proveedor AND r.clave = f.clave WHERE f.proveedor = ? AND f.cuenta = ? "
            "ORDER BY f.fecha, f.clave", proveedor, cuenta)]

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
        for f in filas:
            self._sql("INSERT OR REPLACE INTO entregas (cuenta, mes, factura, recibo, motivo, enlace_factura, enlace_recibo, proveedor, claves, "
                      "actualizada) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", *(f.get(c) for c in (
                          "cuenta", "mes", "factura", "recibo", "motivo", "enlace_factura", "enlace_recibo", "proveedor", "claves")), _ahora())

    def entregas(self):
        return [dict(f) for f in self._sql("SELECT * FROM entregas ORDER BY mes, cuenta")]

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
        propio._corrida, propio._vistas = f"c-{uuid.uuid4().hex[:12]}", []
        self._sql("INSERT INTO corridas (corrida, proveedor, inicio, dias, estado, pidio) VALUES (?, ?, ?, ?, 'en_curso', ?)", propio._corrida,
                  proveedor, _ahora(), dias, self._pidio)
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

    def resumen_por_cuenta(self):
        """Cómo va cada cuenta: cuántas veces se entró, cómo terminó la última y cuántos fallos seguidos lleva."""
        cuentas = {}
        for f in self._sql("SELECT corrida, proveedor, inicio, fin, estado, nuevas, ya_estaban FROM corridas ORDER BY inicio, rowid"):
            c = cuentas.setdefault(f["proveedor"], {"cuenta": f["proveedor"], "ingresos": 0, "bien": 0, "fallos_seguidos": 0, "ultimo_bueno": None})
            c["ingresos"] += 1
            if f["estado"] == "completado":
                c.update(bien=c["bien"] + 1, fallos_seguidos=0, ultimo_bueno=hora_local(f["fin"]))
            elif f["estado"] != "en_curso":
                c["fallos_seguidos"] += 1
            c.update(ultimo=f["estado"], ultima_vez=hora_local(f["fin"] or f["inicio"]), _ultima=f)
        for c in cuentas.values():
            f = c.pop("_ultima")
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
