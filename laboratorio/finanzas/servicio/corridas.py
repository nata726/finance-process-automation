"""La corrida de un reporte: un pedido recorre todos los pasos y lo deja por revisar.

    fuente → controles → cruce → recuento → excel → revisión

- El orden lo pone este archivo, no el modelo. Cada paso queda anotado con su resultado y su hora.
- Si un control no pasa, la corrida se detiene, dice cuál fue y el corte anterior sigue vigente.
- `decidir`: una persona lo da por bueno o lo rechaza con un motivo. Solo vale para lo que vio: si la exportación o
  las facturas cambiaron después, hay que prepararlo otra vez.
- El mismo archivo no crea dos corridas, y la misma `clave` de pedido tampoco.

Lo que se responde no lleva importes ni nombres de personas: eso queda en el Excel. Hoy solo se prepara el reporte de
recibos pendientes. Los controles son una propuesta: los valida el Project Manager.
"""

import hashlib
import json
import sqlite3
import threading
import uuid
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

from cruce_facturas import ALIAS
from gastos_csv import DECLARACION, falta_declarar, leer

from .origen import PRACTICA, REAL, SIN_FUENTE, marca

REPORTES = ("recibos",)
# Sin estas columnas el recuento o el cruce saldrían mal. Las demás solo quitan detalle.
NECESARIAS = ("fecha", "comercio", "tarjeta", "persona", "importe", "moneda", "estado")
MENSAJES = {
    "en_proceso": "El reporte se está preparando.",
    "por_revisar": "El reporte está listo para revisar. Hasta que una persona lo dé por bueno, es un borrador.",
    "revisado": "Una persona dio por bueno el reporte. Es el corte vigente.",
    "rechazado": "Una persona rechazó el reporte.",
    "reemplazado": "Llegaron datos más nuevos y se preparó otro reporte.",
    "sin_cambios": "La exportación y las facturas son las mismas del reporte ya revisado. No hay nada nuevo que preparar.",
    "detenido": "El reporte no se terminó.",
}
SIGUE = {"revisado": " El corte anterior sigue vigente.",
         "por_revisar": " El reporte anterior se conserva por revisar; para aprobarlo hace falta una exportación que pase "
                        "los controles."}
RESUELTOS = ("tiene", "descartado", "sin_recibo_aceptado", "reabierto")
INTERRUMPIDA = "El servicio se apagó mientras se preparaba. Se puede pedir otra vez."


class NoPasa(Exception):
    """Un control encontró algo que impide seguir. El mensaje dice qué, sin importes ni nombres de personas."""


def _ahora():
    return datetime.now(UTC).isoformat(timespec="seconds")


def _huella(*partes):
    return hashlib.sha256(json.dumps(partes, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


def controlar(leido, hora, anterior):
    """Los motivos por los que este corte no puede reemplazar al anterior. Vacío: pasa."""
    if aclarar := falta_declarar(leido):
        return [aclarar]  # mientras no se aclare, lo demás se estaría midiendo sobre un archivo mal leído
    fallas = []
    if faltan := [c for c in NECESARIAS if c in leido["faltan"]]:
        fallas.append(f"Al archivo le faltan columnas: {', '.join(faltan)}.")
    elif not leido["gastos"] and not leido["ilegibles"]:
        fallas.append("El archivo no trae cargos.")
    if leido["ilegibles"]:
        fallas.append(f"Hay {leido['ilegibles']} fila(s) sin fecha o sin importe que se puedan leer.")
    if anterior and hora < anterior["hora_archivo"]:
        fallas.append("El archivo es más viejo que el del corte anterior.")
    if anterior and leido["gastos"]:
        perdidos = set(json.loads(anterior["cargos"])) - {g["id"] for g in leido["gastos"]}
        if perdidos:
            fallas.append(f"Faltan {len(perdidos)} cargo(s) que estaban en el corte anterior: la exportación puede estar "
                          "incompleta o traer otras fechas.")
    return fallas


class Corridas:
    def __init__(self, base, gastos, facturas, practica=False, anotar=lambda *_: None):
        """`facturas`: una función que devuelve el registro de facturas bajadas. `anotar(tipo, mensaje, reporte)`: la bitácora."""
        self._contar = anotar
        Path(base).mkdir(parents=True, exist_ok=True)
        self._ruta, self._gastos, self._facturas = str(Path(base) / "corridas.sqlite"), gastos, facturas
        self._origen, self._cerrojo = PRACTICA if practica else REAL, threading.RLock()
        self._sql("CREATE TABLE IF NOT EXISTS corridas (trabajo TEXT PRIMARY KEY, reporte TEXT, origen TEXT, estado TEXT, "
                  "mensaje TEXT, archivo TEXT, hora_archivo REAL, firma TEXT, huella TEXT, clave TEXT, pasos TEXT, "
                  "cargos TEXT, resumen TEXT, excel TEXT, vigente TEXT, repetible INTEGER, motivo TEXT, quien TEXT, "
                  "creado TEXT, actualizado TEXT)")
        # Nada sigue corriendo al encender: lo que quedó a mitad se cierra y se puede pedir otra vez.
        self._sql("UPDATE corridas SET estado = 'detenido', mensaje = ?, repetible = 1, actualizado = ? "
                  "WHERE estado = 'en_proceso'", INTERRUMPIDA, _ahora())

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._ruta)) as c, c:
            c.row_factory = sqlite3.Row
            return c.execute(consulta, valores).fetchall()

    def _cambiar(self, trabajo, **campos):
        columnas = ", ".join(f"{c} = ?" for c in campos)
        self._sql(f"UPDATE corridas SET {columnas}, actualizado = ? WHERE trabajo = ?",  # noqa: S608 - nombres fijos
                  *campos.values(), _ahora(), trabajo)

    def _una(self, donde, *valores):
        filas = self._sql(f"SELECT * FROM corridas WHERE {donde} ORDER BY rowid DESC LIMIT 1", *valores)  # noqa: S608
        return filas[0] if filas else None

    # --- Lo que se responde ---------------------------------------------------------------------------------------

    def _sobre(self, fila, **mas):
        sobre = {"ruta": "reporte", "reporte": fila["reporte"], "trabajo": fila["trabajo"], "estado": fila["estado"],
                 "mensaje": fila["mensaje"], "pasos": json.loads(fila["pasos"]), "archivo": fila["archivo"],
                 "exportado": datetime.fromtimestamp(fila["hora_archivo"]).isoformat(timespec="minutes"),
                 "creado": fila["creado"], "actualizado": fila["actualizado"], **marca(fila["origen"])}
        for campo in ("huella", "excel", "motivo"):
            if fila[campo]:
                sobre[campo] = fila[campo]
        if fila["vigente"] and self._una("trabajo = ? AND estado = 'revisado'", fila["vigente"]):
            sobre["vigente"] = fila["vigente"]
        if fila["resumen"]:
            sobre["resumen"] = json.loads(fila["resumen"])
        return {**sobre, **mas}

    def ver(self, trabajo):
        fila = self._una("trabajo = ?", trabajo)
        return self._sobre(fila) if fila else None

    def listar(self, estado=None, limite=20):
        filas = self._sql("SELECT * FROM corridas WHERE (? IS NULL OR estado = ?) ORDER BY rowid DESC LIMIT ?", estado,
                          estado, limite)
        return [{k: f[k] for k in ("trabajo", "reporte", "estado", "mensaje", "origen", "creado", "actualizado")}
                for f in filas]

    def ultimas(self):
        """La última corrida de cada reporte, de la misma procedencia que los datos de ahora, y si después llegó otra
        exportación u otras facturas que nadie ha preparado (`datos_nuevos`)."""
        archivo, salida = self._gastos.archivo(), {}
        firma = self._firma(archivo) if archivo else None
        for reporte in REPORTES:
            if fila := self._una("reporte = ? AND origen = ?", reporte, self._origen):
                salida[reporte] = {**{k: fila[k] for k in ("trabajo", "estado", "mensaje", "actualizado")},
                                   "datos_nuevos": firma is not None and firma != fila["firma"]}
        return salida

    # --- Preparar -------------------------------------------------------------------------------------------------

    def _firma(self, archivo):
        """Qué datos entran: el contenido de la exportación, lo declarado sobre ella y qué facturas hay bajadas."""
        try:
            facturas = {p: sorted(str(f["clave"]) for f in self._facturas().para_cruce(p)) for p in ALIAS}
        except Exception:  # noqa: BLE001 - si no se pueden leer, el paso del cruce lo dirá
            facturas = None
        dice = archivo.with_name(DECLARACION)
        declarado = [hashlib.sha256(dice.read_bytes()).hexdigest()] if dice.is_file() else []
        return _huella(hashlib.sha256(archivo.read_bytes()).hexdigest(), facturas, *declarado)

    def _anterior(self, reporte="recibos"):
        """El último corte que pasó los controles, de la misma procedencia que los datos de ahora."""
        return self._una("reporte = ? AND origen = ? AND estado IN ('por_revisar', 'revisado')", reporte, self._origen)

    def reabiertos(self, gastos):
        """Los que en el corte anterior estaban resueltos y ahora vuelven a faltar. Siguen marcados hasta que se resuelvan."""
        anterior = self._anterior()
        antes = json.loads(anterior["cargos"]) if anterior else {}
        if not isinstance(antes, dict):  # los cortes de antes solo guardaban los identificadores
            return set()
        return {g["id"] for g in gastos if g["recibo"] == "falta" and antes.get(g["id"]) in RESUELTOS}

    def _como_quedan(self, gastos):
        """Lo que se guarda de cada cargo para compararlo con el corte siguiente."""
        vuelven = self.reabiertos(gastos)
        return {g["id"]: "reabierto" if g["id"] in vuelven else g.get("trato") or g["recibo"] for g in gastos}

    def _ya_hecha(self, reporte, firma, hora, clave, vigente):
        """La corrida que ya responde a este pedido, o `None`. Las que fallaron a mitad se pueden repetir."""
        propia = "reporte = ? AND origen = ? AND repetible = 0 AND "
        if clave and (fila := self._una(propia + "clave = ?", reporte, self._origen, clave)):
            return self._sobre(fila, repetido=True)
        fila = self._una(propia + "firma = ? AND estado != 'reemplazado'", reporte, self._origen, firma)
        if fila is None:
            return None
        if fila["estado"] == "revisado":
            return self._sobre(fila, estado="sin_cambios", mensaje=MENSAJES["sin_cambios"], repetido=True)
        if fila["estado"] == "rechazado" and hora != fila["hora_archivo"]:
            return None  # se exportó otra vez después del rechazo
        if fila["estado"] == "detenido" and fila["vigente"] != vigente:
            return None  # se comparó con un corte que ya no es el vigente
        return self._sobre(fila, repetido=True)

    def preparar(self, reporte, clave=None):
        with self._cerrojo:
            archivo = self._gastos.archivo()
            if archivo is None:
                return {"ruta": "reporte", "reporte": reporte, "estado": SIN_FUENTE,
                        "mensaje": self._gastos.fuente()["mensaje"], **marca(self._origen)}
            firma, hora = self._firma(archivo), archivo.stat().st_mtime
            anterior = self._anterior(reporte)
            vigente = anterior["trabajo"] if anterior else None
            if hecha := self._ya_hecha(reporte, firma, hora, clave, vigente):
                return hecha
            trabajo, ahora = f"r-{uuid.uuid4().hex[:12]}", _ahora()
            self._sql("INSERT INTO corridas (trabajo, reporte, origen, estado, mensaje, archivo, hora_archivo, firma, clave, "
                      "pasos, vigente, repetible, creado, actualizado) VALUES (?, ?, ?, 'en_proceso', ?, ?, ?, ?, ?, '[]', ?, "
                      "0, ?, ?)", trabajo, reporte, self._origen, MENSAJES["en_proceso"], archivo.name, hora, firma, clave,
                      vigente, ahora, ahora)
            self._recorrer(trabajo, archivo, firma, hora, anterior)
            visto = self.ver(trabajo)
            if visto["estado"] == "detenido":
                try:
                    self._contar("fallo", f"No se pudo preparar el reporte. {visto['mensaje']}", reporte)
                except Exception:  # noqa: BLE001, S110 - la bitácora nunca frena un reporte
                    pass
            return visto

    def _recorrer(self, trabajo, archivo, firma, hora, anterior):
        hechos, datos = [], {}

        def anotar(paso, resultado, **mas):
            hechos.append({"paso": paso, "resultado": resultado, "hora": _ahora(), **mas})
            self._cambiar(trabajo, pasos=json.dumps(hechos, ensure_ascii=False))

        def fuente():
            datos["leido"] = leer(archivo)
            return {"filas": len(datos["leido"]["gastos"])}

        def controles():
            if fallas := controlar(datos["leido"], hora, anterior):
                raise NoPasa(" ".join(fallas))
            return {}

        def cruce():
            return {"por_proveedor": self._gastos.cruzado()}

        def recuento():
            cuenta = self._gastos.pendientes()
            datos["resumen"] = {k: v for k, v in cuenta.items() if k not in ("estado", "archivo", "exportado")}
            return {}

        def excel():
            datos["excel"] = self._gastos.exportar_pendientes(corrida=trabajo)["excel"]
            if self._gastos.archivo() != archivo or self._firma(archivo) != firma:
                raise NoPasa("Los datos cambiaron mientras se preparaba el reporte. Hay que pedirlo otra vez.")
            return {}

        for paso in (fuente, controles, cruce, recuento, excel):
            try:
                detalle = paso()
            except NoPasa as error:
                anotar(paso.__name__, "no pasa", detalle=str(error))
                sigue = "" if anterior is None else SIGUE[anterior["estado"]]
                self._cambiar(trabajo, estado="detenido", mensaje=f"{error}{sigue}", repetible=int(paso is excel))
                return
            except Exception as error:  # noqa: BLE001 - se dice en qué paso falló; el texto podría traer datos
                anotar(paso.__name__, "falló", detalle=type(error).__name__)
                self._cambiar(trabajo, estado="detenido", repetible=1,
                              mensaje=f"Falló el paso «{paso.__name__}» ({type(error).__name__}). Se puede pedir otra vez.")
                return
            anotar(paso.__name__, "bien", **detalle)
        anotar("revision", "espera")
        resumen, cargos = json.dumps(datos["resumen"], ensure_ascii=False), json.dumps(self._como_quedan(datos["leido"]["gastos"]))
        self._sql("UPDATE corridas SET estado = 'reemplazado', mensaje = ?, actualizado = ? WHERE estado = 'por_revisar' "
                  "AND reporte = (SELECT reporte FROM corridas WHERE trabajo = ?) AND origen = ?", MENSAJES["reemplazado"],
                  _ahora(), trabajo, self._origen)
        self._cambiar(trabajo, estado="por_revisar", mensaje=MENSAJES["por_revisar"], resumen=resumen, excel=datos["excel"],
                      cargos=cargos, huella=_huella(trabajo, firma, resumen))

    # --- Decidir --------------------------------------------------------------------------------------------------

    def decidir(self, trabajo, accion, huella, motivo="", quien=""):
        motivo = str(motivo or "").strip()[:300]
        if accion not in ("aprobar", "rechazar"):
            return 422, {"error": "la accion es aprobar o rechazar"}
        if accion == "rechazar" and not motivo:
            return 422, {"error": "para rechazar hace falta el motivo"}
        with self._cerrojo:
            fila = self._una("trabajo = ?", trabajo)
            if fila is None:
                return 404, {"error": "no existe esa corrida"}
            if fila["estado"] != "por_revisar":
                return 409, {"error": "esa corrida no espera una decisión", "estado": fila["estado"]}
            if huella != fila["huella"]:
                return 409, {"error": "la huella no es la de esta corrida: hay que mirarla otra vez antes de decidir"}
            if accion == "aprobar":
                if fila["origen"] != self._origen:
                    return 409, {"error": "esa corrida se armó con otra fuente de datos: hay que prepararla otra vez"}
                archivo = self._gastos.archivo()
                if archivo is None or self._firma(archivo) != fila["firma"]:
                    return 409, {"error": "la exportación o las facturas cambiaron después de preparar el reporte: hay que "
                                          "prepararlo y revisarlo otra vez"}
            estado = "revisado" if accion == "aprobar" else "rechazado"
            pasos = json.loads(fila["pasos"])
            pasos[-1].update(resultado=estado, hora=_ahora())
            self._cambiar(trabajo, estado=estado, mensaje=MENSAJES[estado], motivo=motivo or None, quien=str(quien or "")[:80],
                          pasos=json.dumps(pasos, ensure_ascii=False))
            return 200, self.ver(trabajo)
