"""El trabajo «obtener facturas de una cuenta»: entra a la cuenta del proveedor y baja las facturas que faltan.

Es un trabajo largo: el servicio responde enseguida y el navegador corre en un hilo aparte (`integraciones/cuentas/`).
Si el sitio pide un código de verificación, el trabajo queda en `esperando_codigo` y el servicio avisa una vez a n8n
(`pedir_codigo_a`), que lo busca en el correo de la cuenta. Espera hasta que alguien lo entrega por
`POST /trabajos/{id}/codigo`, o hasta que la persona lo escribe en la ventana. El código vive solo en memoria,
se usa una vez y no se guarda en ninguna tabla ni registro. Un solo trabajo a la vez. Con «<proveedor>:todas», ese
trabajo recorre varias cuentas a la vez, cada una en su ventana, y dice qué pasó con cada una.
"""

import json
import sqlite3
import threading
import uuid
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

from integraciones.cuentas.novedades import de_la_caida, pidiendo

ACTIVOS = ("en_proceso", "esperando_codigo")
MENSAJES = {
    "en_proceso": "Entrando a la cuenta en la ventana de Chrome del agente. Si ahí pide «soy humano», lo marca la persona.",
    "esperando_codigo": "El sitio pidió un código de verificación. Se espera el código que llega al correo de la "
                        "cuenta; también se puede escribir en la ventana de Chrome del agente.",
    "espera_turno": "Ya hay una descarga de facturas en curso. Se puede pedir otra cuando termine.",
    "interrumpido": "Se cortó antes de terminar. Se retoma una vez, con este mismo número; lo ya bajado no se repite.",
}
# Cómo terminó el agente de cuentas → estado del trabajo y lo que se le dice a la persona.
FINALES = {
    "captcha": ("bloqueado", "El sitio mostró una comprobación de seguridad. El agente se detuvo y no insiste."),
    "clave_rechazada": ("detenido", "El sitio no aceptó la clave guardada. No se reintenta: hay que revisarla en el "
                                    "Llavero."),
    "falta_codigo": ("detenido", "El código de verificación no llegó a tiempo. Se puede pedir otra vez."),
    "otro_sitio": ("detenido", "El ingreso llevó a un sitio que no es el del proveedor. No se escribió el acceso: "
                               "esa cuenta entra con otro servicio y hay que revisarla."),
    "otra_cuenta": ("detenido", "La ventana tenía abierta la sesión de otra persona. No se bajó nada: hay que cerrar esa sesión y pedirla otra vez."),
    "no_se_pudo_escribir": ("detenido", "No se pudo escribir en el formulario de ingreso. Hay que revisarlo en la "
                                        "ventana."),
    "lista_ilegible": ("detenido", "Entró, pero la lista de pedidos no tiene la forma esperada. Hay que ajustar el agente."),
    "sesion_cerrada": ("detenido", "El sitio volvió a pedir el ingreso a mitad de la descarga. Se puede pedir otra vez."),
    "sin_terminar": ("detenido", "El ingreso no terminó a tiempo. Se puede pedir otra vez."),
    "ventana_cerrada": ("detenido", "La ventana del agente se cerró antes de terminar. Lo ya bajado queda guardado."),
    "sin_acceso": ("detenido", "No hay acceso guardado en el Llavero para esta cuenta."),
    "sin_cuentas": ("detenido", "No hay cuentas en la lista del servicio (FACTURAS_CUENTAS)."),
    "espera_turno": ("interrumpido", "Había otra corrida en curso y no se entró. Se retoma cuando termine."),
    "ninguna": ("detenido", "Ninguna cuenta terminó. No se subió nada."),
    "fallo": ("detenido", "La descarga falló en esta cuenta."),
    "sin_ventana": ("detenido", "No se pudo abrir la ventana de Chrome del agente."),
}


def _ahora():
    return datetime.now(UTC).isoformat(timespec="seconds")


def _plural(n, uno, varios):
    return f"{n} {uno if n == 1 else varios}"


def _de_la_entrega(resultado):
    """Estado, mensaje y resumen de la entrega a la carpeta compartida: qué está y qué no, por cuenta y mes."""
    filas = resultado["entregas"]
    faltan = [f for f in filas if not {f["factura"], f["recibo"]} <= {"en Drive", "no hay"}]
    mensaje = f"{resultado['motivo']} " if resultado.get("motivo") else ""
    mensaje += f"Entrega a Drive: {len(filas) - len(faltan)} de {len(filas)} meses completos."
    if faltan:
        mensaje += " Falta: " + "; ".join(f"{f['cuenta']} {f['mes']} ({f['motivo'] or f['factura']})" for f in faltan)
    estado = resultado["estado"] if resultado["estado"] in ("completado", "incompleto") else "detenido"
    if resultado["estado"] == "espera_turno":
        estado, mensaje = FINALES["espera_turno"]
    return estado, mensaje, {"entregas": filas}


def correr_con_navegador(proveedor, pedir_codigo):
    from integraciones.cuentas.correr import correr  # el navegador solo se carga cuando hace falta

    return correr(proveedor, pedir_codigo, decir=lambda _: None)


class Facturas:
    def __init__(self, base, correr=None, pedir_codigo_a=None, anotar=lambda *_: None):
        """`anotar(tipo, mensaje, proveedor)`: la bitácora."""
        self._contar = anotar
        Path(base).mkdir(parents=True, exist_ok=True)
        self._ruta, self._correr_cuenta = str(Path(base) / "facturas-trabajos.sqlite"), correr or correr_con_navegador
        self._cerrojo, self._codigos, self._pedir_codigo_a = threading.RLock(), {}, pedir_codigo_a
        self._sql("CREATE TABLE IF NOT EXISTS trabajos (trabajo TEXT PRIMARY KEY, proveedor TEXT, estado TEXT, "
                  "mensaje TEXT, resumen TEXT, creado TEXT, actualizado TEXT)")
        if "clave" not in {c["name"] for c in self._sql("PRAGMA table_info(trabajos)")}:
            self._sql("ALTER TABLE trabajos ADD COLUMN clave TEXT")
        if "retomado" not in {c["name"] for c in self._sql("PRAGMA table_info(trabajos)")}:
            self._sql("ALTER TABLE trabajos ADD COLUMN retomado INTEGER")
        if "pidio" not in {c["name"] for c in self._sql("PRAGMA table_info(trabajos)")}:
            self._sql("ALTER TABLE trabajos ADD COLUMN pidio TEXT")
        if "otra_vez" not in {c["name"] for c in self._sql("PRAGMA table_info(trabajos)")}:
            self._sql("ALTER TABLE trabajos ADD COLUMN otra_vez INTEGER")
        for f in self._sql(f"SELECT * FROM trabajos WHERE estado IN ({', '.join('?' * len(ACTIVOS))})", *ACTIVOS):
            self._cortado(f)

    def _cortado(self, fila):
        """Lo que quedó a medias por un reinicio: se puede retomar una vez. Si esperaba un código, no: lo ve una persona."""
        if fila["estado"] == "esperando_codigo":
            estado, mensaje = "detenido", "El servicio se reinició mientras esperaba el código. Se puede pedir otra vez."
        elif fila["retomado"]:
            estado, mensaje = "detenido", "Se cortó otra vez al retomarlo. Hay que revisarlo antes de pedirlo de nuevo."
        else:
            estado, mensaje = "interrumpido", MENSAJES["interrumpido"]
        self._anotar(fila["trabajo"], estado, mensaje)
        self._avisar_bitacora("fallo", f"El trabajo {fila['trabajo']} quedó {estado}. {mensaje}", fila["proveedor"])

    def _avisar_bitacora(self, tipo, mensaje, proveedor):
        try:
            self._contar(tipo, mensaje, proveedor)
        except Exception:  # noqa: BLE001, S110 - la bitácora nunca frena un trabajo
            pass

    def retomar(self, trabajo):
        """Sigue un trabajo que cortó un reinicio, con su mismo número y una sola vez. El registro sabe qué faltaba."""
        with self._cerrojo:
            visto = self.ver(trabajo)
            if visto is None or visto["estado"] != "interrumpido":
                return {"error": "Ese trabajo no quedó interrumpido: no hay nada que retomar."}
            activos = self._sql(f"SELECT trabajo FROM trabajos WHERE estado IN ({', '.join('?' * len(ACTIVOS))})", *ACTIVOS)
            if activos:
                return {"ruta": "facturas", "estado": "espera_turno", "trabajo": activos[0]["trabajo"], "mensaje": MENSAJES["espera_turno"]}
            self._sql("UPDATE trabajos SET retomado = 1 WHERE trabajo = ?", trabajo)
            self._anotar(trabajo, "en_proceso", MENSAJES["en_proceso"])
            sobre = self.ver(trabajo)
        self._avisar_bitacora("aviso", f"Se retomó el trabajo {trabajo}.", visto["proveedor"])
        threading.Thread(target=self._correr, args=(trabajo, visto["proveedor"]), daemon=True).start()
        return sobre

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._ruta)) as c, c:
            c.row_factory = sqlite3.Row
            return c.execute(consulta, valores).fetchall()

    @staticmethod
    def _sobre(fila):
        return {"ruta": "facturas", "trabajo": fila["trabajo"], "proveedor": fila["proveedor"],
                "estado": fila["estado"], "mensaje": fila["mensaje"], "resumen": json.loads(fila["resumen"] or "{}"),
                "creado": fila["creado"], "actualizado": fila["actualizado"]}

    def ver(self, trabajo):
        filas = self._sql("SELECT * FROM trabajos WHERE trabajo = ?", trabajo)
        return self._sobre(filas[0]) if filas else None

    def listar(self, estado=None, limite=20):
        filas = self._sql("SELECT * FROM trabajos WHERE (? IS NULL OR estado = ?) ORDER BY creado DESC LIMIT ?",
                          estado, estado, limite)
        return [self._sobre(f) for f in filas]

    def _anotar(self, trabajo, estado, mensaje, resumen=None):
        self._sql("UPDATE trabajos SET estado = ?, mensaje = ?, resumen = COALESCE(?, resumen), actualizado = ? "
                  "WHERE trabajo = ?", estado, mensaje, json.dumps(resumen) if resumen is not None else None,
                  _ahora(), trabajo)

    def iniciar(self, proveedor, clave=None, pidio="servicio", otra_vez=False):
        """`otra_vez`: entrar aunque la cuenta ya esté al día, porque la persona insistió. `pidio`: quién lo pidió, para la traza. `clave` identifica el pedido (la agenda usa cuenta y día): repetirla devuelve el mismo trabajo, haya
        terminado como haya terminado. Sin clave, como cuando lo pide una persona, siempre es un trabajo nuevo."""
        with self._cerrojo:
            previo = clave and self._sql("SELECT * FROM trabajos WHERE clave = ? AND proveedor = ?", clave, proveedor)
            if previo:
                return {**self._sobre(previo[0]), "repetido": True}
            activos = self._sql(f"SELECT trabajo FROM trabajos WHERE estado IN ({', '.join('?' * len(ACTIVOS))})",
                                *ACTIVOS)
            if activos:
                return {"ruta": "facturas", "estado": "espera_turno", "trabajo": activos[0]["trabajo"],
                        "mensaje": MENSAJES["espera_turno"]}
            trabajo, ahora = f"f-{uuid.uuid4().hex[:12]}", _ahora()
            self._sql("INSERT INTO trabajos (trabajo, proveedor, estado, mensaje, resumen, creado, actualizado, clave, pidio, otra_vez) "
                      "VALUES (?, ?, 'en_proceso', ?, '{}', ?, ?, ?, ?, ?)", trabajo, proveedor, MENSAJES["en_proceso"], ahora,
                      ahora, clave, pidio, int(bool(otra_vez)))
            sobre = self.ver(trabajo)  # la respuesta se arma antes de lanzar: siempre dice «en_proceso»
        threading.Thread(target=self._correr, args=(trabajo, proveedor), daemon=True).start()
        return sobre

    def _pedir_codigo(self, trabajo, simulado=None):
        """Lo llama el agente de cuentas mientras ve la pantalla del código. Entrega el código una sola vez.

        La primera vez avisa a n8n para que lo busque en el correo. `simulado` solo llega del portal de práctica:
        es el código que ese portal «manda por correo», y viaja en el aviso sin guardarse aquí.
        """
        with self._cerrojo:
            codigo = self._codigos.pop(trabajo, None)
            if codigo:
                self._anotar(trabajo, "en_proceso", MENSAJES["en_proceso"])
                return codigo
            visto = self.ver(trabajo)
            if visto["estado"] == "esperando_codigo":
                return None
            self._anotar(trabajo, "esperando_codigo", MENSAJES["esperando_codigo"])
        if self._pedir_codigo_a is not None:
            aviso = {"trabajo": trabajo, "proveedor": visto["proveedor"], "desde": _ahora()}
            if simulado:
                aviso["codigo_simulado"] = simulado
            threading.Thread(target=self._avisar, args=(aviso,), daemon=True).start()
        return None

    def _avisar(self, aviso):
        try:
            self._pedir_codigo_a(aviso)
        except Exception:  # noqa: BLE001 - si n8n no responde, la persona todavía puede escribir el código
            self._avisar_bitacora("necesita_persona", f"n8n no respondió cuando se le pidió el código (trabajo {aviso['trabajo']}). "
                                  "Qué hacer: escribirlo en la ventana y revisar que n8n esté encendido.", aviso["proveedor"])

    def _correr(self, trabajo, proveedor):
        pedido = self._sql("SELECT pidio, otra_vez FROM trabajos WHERE trabajo = ?", trabajo)[0]
        try:
            with pidiendo(pedido["pidio"] or "servicio", pedido["otra_vez"], trabajo):
                resultado = self._correr_cuenta(proveedor, lambda simulado=None: self._pedir_codigo(trabajo, simulado))
        except Exception as error:  # noqa: BLE001 - un fallo del navegador no debe dejar el trabajo colgado
            if not getattr(error, "anotado", None):  # si la corrida ya lo dejó en la bitácora, no se repite
                self._avisar_bitacora("fallo", f"El trabajo {trabajo} se cayó. {de_la_caida(error)}", proveedor)
            self._anotar(trabajo, "detenido", f"La descarga falló ({type(error).__name__}). Se puede pedir otra vez.")
            return
        finally:
            with self._cerrojo:
                self._codigos.pop(trabajo, None)
        if resultado.get("estado") == "espera_turno":  # no se intentó nada: no cuenta como retomado
            self._sql("UPDATE trabajos SET retomado = NULL WHERE trabajo = ?", trabajo)
        if "entregas" in resultado:
            self._anotar(trabajo, *_de_la_entrega(resultado))
            return
        cuentas = [c if c["estado"] == "completado" else {**c, "motivo": FINALES.get(c["estado"], FINALES["fallo"])[1]}
                   for c in resultado.get("cuentas") or []]
        if resultado.get("estado") not in ("completado", "incompleto"):
            estado, mensaje = FINALES.get(resultado.get("estado"), ("detenido", "La descarga no terminó."))
            if resultado.get("nuevas"):
                mensaje += f" Antes de parar guardó {_plural(resultado['nuevas'], 'factura', 'facturas')}."
            self._anotar(trabajo, estado, mensaje, {"cuentas": cuentas} if cuentas else None)
            return
        drive = resultado.get("drive") or {}
        resumen = {"nuevas": resultado.get("nuevas", 0), "ya_estaban": resultado.get("ya_estaban", 0),
                   "drive": drive.get("drive", "pendiente"), "subidas": drive.get("subidas", 0)}
        mensaje = (f"{_plural(resumen['nuevas'], 'factura nueva', 'facturas nuevas')}; "
                   f"{resumen['ya_estaban']} ya estaban. Drive: {resumen['drive']}.")
        if resultado.get("al_dia"):  # se respondió de memoria
            mensaje = resultado["al_dia"]
        if cuentas:
            resumen["cuentas"] = cuentas
            faltan = [c["cuenta"] for c in cuentas if c["estado"] != "completado"]
            mensaje = f"{len(cuentas) - len(faltan)} de {len(cuentas)} cuentas terminaron. {mensaje}"
            de_memoria = [c["cuenta"] for c in cuentas if c.get("al_dia")]
            if de_memoria:
                mensaje += f" No se entró a {', '.join(de_memoria)}: ya se habían pedido y están al día."
            if faltan:
                mensaje += f" No terminaron: {', '.join(faltan)}."
        if resultado.get("por_revisar"):  # no cuadran o se leyeron con OCR: las mira una persona antes de usarlas
            resumen["por_revisar"] = resultado["por_revisar"]
            mensaje += f" Por revisar: {resultado['por_revisar']}."
        if resultado.get("vistos") == 0:
            mensaje += " Sin pedidos en el periodo."
        for campo, texto in (("en_camino", "Pedidos que todavía no salen completos"), ("sin_leer", "Pedidos sin una factura legible")):
            if resultado.get(campo):
                resumen[campo] = resultado[campo]
                mensaje += f" {texto}: {resultado[campo]}."
        vista = resultado.get("vista")
        if vista:  # el archivo que lee Excel; si se bloqueó, aquí queda anotado por qué
            resumen["vista"] = vista
            motivo = f" ({vista['motivo']}). Se conserva el anterior." if vista["estado"] == "bloqueado" else "."
            mensaje += f" Archivo para Excel: {vista['estado'].replace('_', ' ')}{motivo}"
        self._anotar(trabajo, resultado["estado"], mensaje, resumen)

    def entregar_codigo(self, trabajo, codigo):
        """El código que llegó al correo de la cuenta. Solo se acepta si el trabajo lo está esperando."""
        with self._cerrojo:
            visto = self.ver(trabajo)
            if visto is None:
                return 404, {"error": "no existe ese trabajo"}
            if visto["estado"] != "esperando_codigo":
                return 409, {"error": "ese trabajo no espera un código", "estado": visto["estado"]}
            self._codigos[trabajo] = codigo
        return 200, {"trabajo": trabajo, "estado": "esperando_codigo", "mensaje": "Código recibido."}
