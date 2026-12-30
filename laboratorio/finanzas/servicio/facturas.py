"""El trabajo «obtener facturas de una cuenta»: entra a la cuenta del proveedor y baja las facturas que faltan.

Es un trabajo largo: el servicio responde enseguida y el navegador corre en un hilo aparte (`cuentas/`).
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

ACTIVOS = ("en_proceso", "esperando_codigo")
MENSAJES = {
    "en_proceso": "Entrando a la cuenta en la ventana de Chrome del agente.",
    "esperando_codigo": "El sitio pidió un código de verificación. Se espera el código que llega al correo de la "
                        "cuenta; también se puede escribir en la ventana de Chrome del agente.",
    "espera_turno": "Ya hay una descarga de facturas en curso. Se puede pedir otra cuando termine.",
}
# Cómo terminó el agente de cuentas → estado del trabajo y lo que se le dice a la persona.
FINALES = {
    "captcha": ("bloqueado", "El sitio mostró una comprobación de seguridad. El agente se detuvo y no insiste."),
    "clave_rechazada": ("detenido", "El sitio no aceptó la clave guardada. No se reintenta: hay que revisarla en el "
                                    "Llavero."),
    "falta_codigo": ("detenido", "El código de verificación no llegó a tiempo. Se puede pedir otra vez."),
    "otro_sitio": ("detenido", "El ingreso llevó a un sitio que no es el del proveedor. No se escribió el acceso: "
                               "esa cuenta entra con otro servicio y hay que revisarla."),
    "no_se_pudo_escribir": ("detenido", "No se pudo escribir en el formulario de ingreso. Hay que revisarlo en la "
                                        "ventana."),
    "sin_terminar": ("detenido", "El ingreso no terminó a tiempo. Se puede pedir otra vez."),
    "ventana_cerrada": ("detenido", "La ventana del agente se cerró antes de terminar. Lo ya bajado queda guardado."),
    "sin_acceso": ("detenido", "No hay acceso guardado en el Llavero para esta cuenta."),
    "sin_cuentas": ("detenido", "No hay cuentas en la lista del servicio (FACTURAS_CUENTAS)."),
    "ninguna": ("detenido", "Ninguna cuenta terminó. No se subió nada."),
    "fallo": ("detenido", "La descarga falló en esta cuenta."),
    "sin_ventana": ("detenido", "No se pudo abrir la ventana de Chrome del agente."),
}


def _ahora():
    return datetime.now(UTC).isoformat(timespec="seconds")


def _plural(n, uno, varios):
    return f"{n} {uno if n == 1 else varios}"


def correr_con_navegador(proveedor, pedir_codigo):
    from cuentas.correr import correr  # el navegador solo se carga cuando hace falta

    return correr(proveedor, pedir_codigo, decir=lambda _: None)


class Facturas:
    def __init__(self, base, correr=None, pedir_codigo_a=None):
        Path(base).mkdir(parents=True, exist_ok=True)
        self._ruta, self._correr_cuenta = str(Path(base) / "facturas-trabajos.sqlite"), correr or correr_con_navegador
        self._cerrojo, self._codigos, self._pedir_codigo_a = threading.RLock(), {}, pedir_codigo_a
        self._sql("CREATE TABLE IF NOT EXISTS trabajos (trabajo TEXT PRIMARY KEY, proveedor TEXT, estado TEXT, "
                  "mensaje TEXT, resumen TEXT, creado TEXT, actualizado TEXT)")
        if "clave" not in {c["name"] for c in self._sql("PRAGMA table_info(trabajos)")}:
            self._sql("ALTER TABLE trabajos ADD COLUMN clave TEXT")
        # Un trabajo que quedó a medias por un reinicio no puede seguir: su ventana y su código ya no existen.
        self._sql(f"UPDATE trabajos SET estado = 'detenido', mensaje = ?, actualizado = ? WHERE estado IN "
                  f"({', '.join('?' * len(ACTIVOS))})", "El servicio se reinició antes de terminar. Se puede pedir "
                  "otra vez.", _ahora(), *ACTIVOS)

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

    def iniciar(self, proveedor, clave=None):
        """`clave` identifica el pedido (la agenda usa cuenta y día): repetirla devuelve el mismo trabajo, haya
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
            self._sql("INSERT INTO trabajos (trabajo, proveedor, estado, mensaje, resumen, creado, actualizado, clave) "
                      "VALUES (?, ?, 'en_proceso', ?, '{}', ?, ?, ?)", trabajo, proveedor, MENSAJES["en_proceso"], ahora,
                      ahora, clave)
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
        except Exception:  # noqa: BLE001, S110 - si n8n no responde, la persona todavía puede escribir el código
            pass

    def _correr(self, trabajo, proveedor):
        try:
            resultado = self._correr_cuenta(proveedor, lambda simulado=None: self._pedir_codigo(trabajo, simulado))
        except Exception as error:  # noqa: BLE001 - un fallo del navegador no debe dejar el trabajo colgado
            self._anotar(trabajo, "detenido", f"La descarga falló ({type(error).__name__}). Se puede pedir otra vez.")
            return
        finally:
            with self._cerrojo:
                self._codigos.pop(trabajo, None)
        cuentas = [c if c["estado"] == "completado" else {**c, "motivo": FINALES.get(c["estado"], FINALES["fallo"])[1]}
                   for c in resultado.get("cuentas") or []]
        if resultado.get("estado") not in ("completado", "incompleto"):
            estado, mensaje = FINALES.get(resultado.get("estado"), ("detenido", "La descarga no terminó."))
            self._anotar(trabajo, estado, mensaje, {"cuentas": cuentas} if cuentas else None)
            return
        drive = resultado.get("drive") or {}
        resumen = {"nuevas": resultado.get("nuevas", 0), "ya_estaban": resultado.get("ya_estaban", 0),
                   "drive": drive.get("drive", "pendiente"), "subidas": drive.get("subidas", 0)}
        mensaje = (f"{_plural(resumen['nuevas'], 'factura nueva', 'facturas nuevas')}; "
                   f"{resumen['ya_estaban']} ya estaban. Drive: {resumen['drive']}.")
        if cuentas:
            resumen["cuentas"] = cuentas
            faltan = [c["cuenta"] for c in cuentas if c["estado"] != "completado"]
            mensaje = f"{len(cuentas) - len(faltan)} de {len(cuentas)} cuentas terminaron. {mensaje}"
            if faltan:
                mensaje += f" No terminaron: {', '.join(faltan)}."
        if resultado.get("por_revisar"):  # no cuadran o se leyeron con OCR: las mira una persona antes de usarlas
            resumen["por_revisar"] = resultado["por_revisar"]
            mensaje += f" Por revisar: {resultado['por_revisar']}."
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
