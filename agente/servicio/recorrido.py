"""El recorrido de las cuentas: un solo pedido las actualiza todas y deja el resultado en Drive y en el Excel.

    Adobe → Amazon → LifeMiles → Drive → Excel

- El orden lo pone este archivo, no el modelo. Si una cuenta falla o no tiene acceso, se anota y se sigue con la próxima.
- Si un sitio pide un código o «soy humano», espera a la persona (`RECORRIDO_ESPERA_PERSONA` segundos) y después sigue.
- Un recorrido a la vez. Si el servicio se reinicia a mitad, se cierra y se puede pedir otra vez: lo ya bajado no se repite.

LifeMiles no da facturas: actualiza la actividad de puntos en su propia memoria. Lo que se responde no lleva importes.
"""

import json
import os
import sqlite3
import threading
import time
import uuid
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

NOMBRES = {"adobe": "Adobe", "amazon": "Amazon", "lifemiles": "LifeMiles", "drive": "Drive", "excel": "el Excel"}
ACTIVOS = ("en_proceso", "esperando_persona")
DE_LA_PERSONA = ("esperando_codigo", "esperando_inicio_sesion")
TOPE = 45 * 60  # segundos: lo más que se espera a una cuenta
BIEN = "completado"


def _ahora():
    return datetime.now(UTC).isoformat(timespec="seconds")


class Recorrido:
    def __init__(self, base, pasos, anotar=lambda *_: None):
        """`pasos`: pares de nombre y función. Cada función recibe `avisar(mensaje, trabajo)`, para cuando hace falta la
        persona, y devuelve `resultado` y `mensaje`. `anotar(tipo, mensaje, paso)`: la bitácora."""
        self._anotar = anotar
        Path(base).mkdir(parents=True, exist_ok=True)
        self._ruta, self._pasos, self._cerrojo = str(Path(base) / "recorridos.sqlite"), pasos, threading.RLock()
        self._sql("CREATE TABLE IF NOT EXISTS recorridos (trabajo TEXT PRIMARY KEY, estado TEXT, mensaje TEXT, pasos TEXT, espera TEXT, "
                  "creado TEXT, actualizado TEXT)")
        self._sql("UPDATE recorridos SET estado = 'detenido', espera = NULL, mensaje = 'El servicio se reinició antes de terminar. Se puede "
                  "pedir otra vez: lo ya bajado no se repite.' WHERE estado IN (?, ?)", *ACTIVOS)

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._ruta, timeout=30)) as c, c:
            c.row_factory = sqlite3.Row
            return c.execute(consulta, valores).fetchall()

    def _cambiar(self, trabajo, estado, mensaje, pasos, espera=None):
        # Solo si sigue activo: el hilo de un servicio anterior no revive un recorrido ya cerrado.
        self._sql("UPDATE recorridos SET estado = ?, mensaje = ?, pasos = ?, espera = ?, actualizado = ? WHERE trabajo = ? AND "
                  "estado IN (?, ?)", estado, mensaje, json.dumps(pasos, ensure_ascii=False), espera, _ahora(), trabajo, *ACTIVOS)

    @staticmethod
    def _sobre(fila):
        sobre = {"ruta": "cuentas", **{c: fila[c] for c in ("trabajo", "estado", "mensaje", "creado", "actualizado")},
                 "pasos": json.loads(fila["pasos"])}
        return {**sobre, "espera": fila["espera"]} if fila["espera"] else sobre

    def ver(self, trabajo):
        filas = self._sql("SELECT * FROM recorridos WHERE trabajo = ?", trabajo)
        return self._sobre(filas[0]) if filas else None

    def listar(self, estado=None, limite=20):
        return [self._sobre(f) for f in self._sql("SELECT * FROM recorridos WHERE (? IS NULL OR estado = ?) ORDER BY rowid DESC LIMIT ?",
                                                  estado, estado, limite)]

    def iniciar(self):
        with self._cerrojo:
            activo = self._sql("SELECT trabajo FROM recorridos WHERE estado IN (?, ?)", *ACTIVOS)
            if activo:
                return {"ruta": "cuentas", "estado": "espera_turno", "trabajo": activo[0]["trabajo"],
                        "mensaje": "Ya se están actualizando las cuentas."}
            trabajo, ahora = f"u-{uuid.uuid4().hex[:12]}", _ahora()
            self._sql("INSERT INTO recorridos VALUES (?, 'en_proceso', 'Actualizando las cuentas.', '[]', NULL, ?, ?)", trabajo, ahora, ahora)
            sobre = self.ver(trabajo)
        threading.Thread(target=self._recorrer, args=(trabajo,), daemon=True).start()
        return sobre

    def _contar(self, tipo, mensaje, paso):
        try:
            self._anotar(tipo, mensaje, paso)
        except Exception:  # noqa: BLE001 - la bitácora nunca frena el recorrido
            pass

    def _recorrer(self, trabajo):
        hechos = []
        for nombre, hacer in self._pasos:
            enseguida = f"Va por {NOMBRES.get(nombre, nombre)}."
            self._cambiar(trabajo, "en_proceso", enseguida, hechos)

            def avisar(mensaje=None, espera=None, enseguida=enseguida, nombre=nombre):
                if mensaje:
                    self._contar("necesita_persona", mensaje, nombre)
                self._cambiar(trabajo, "esperando_persona" if mensaje else "en_proceso", mensaje or enseguida, hechos, espera)
            try:
                hecho = hacer(avisar)
            except Exception as error:  # noqa: BLE001 - se dice en qué paso falló; el texto podría traer datos
                hecho = {"resultado": "detenido", "mensaje": f"Falló ({type(error).__name__})."}
            hechos.append({"paso": nombre, **hecho, "hora": _ahora()})
            self._contar({BIEN: "listo", "esperando_persona": "necesita_persona"}.get(hecho["resultado"], "fallo"), hecho["mensaje"], nombre)
        faltan = [p for p in hechos if p["resultado"] != BIEN]
        if not faltan:
            estado, mensaje = "completado", "Las cuentas quedaron al día."
        else:
            estado = "incompleto" if len(faltan) < len(hechos) else "detenido"
            mensaje = "Quedó pendiente: " + " ".join(f"{NOMBRES.get(p['paso'], p['paso'])}: {p['mensaje']}" for p in faltan)
        self._cambiar(trabajo, estado, mensaje, hechos)


def _seguir(iniciar, ver, avisar, pausa=0.2):
    """Pide un trabajo, espera su turno si hay otro igual, y lo sigue hasta el final."""
    fin, espera = time.monotonic() + TOPE, float(os.environ.get("RECORRIDO_ESPERA_PERSONA") or 900)
    while (inicio := iniciar())["estado"] == "espera_turno":
        if inicio.get("trabajo_pendiente"):  # es la misma revisión, de un pedido anterior: se retoma
            inicio = {"trabajo": inicio["trabajo_pendiente"]}
            break
        if time.monotonic() > fin:
            return {"resultado": "detenido", "mensaje": "Había otro trabajo igual en curso y no terminó a tiempo."}
        time.sleep(pausa)
    trabajo, desde = inicio["trabajo"], None
    while True:
        visto = ver(trabajo)
        if visto["estado"] in DE_LA_PERSONA:
            if desde is None:
                desde = time.monotonic()
                avisar(visto["mensaje"], trabajo)
            if time.monotonic() - desde > espera:
                return {"resultado": "esperando_persona", "mensaje": visto["mensaje"], "trabajo": trabajo}
        elif visto["estado"] != "en_proceso":
            return {"resultado": visto["estado"], "mensaje": visto["mensaje"], "trabajo": trabajo}
        elif desde is not None:
            desde = None
            avisar()
        if time.monotonic() > fin:
            return {"resultado": "detenido", "mensaje": "No terminó a tiempo.", "trabajo": trabajo}
        time.sleep(pausa)


def pasos_de_cuentas(facturas, millas, destinos, subir, publicar):
    """Los pasos del servicio. `destinos`: función que dice qué cuenta pedir de cada proveedor."""
    def de_facturas(cual):
        return lambda avisar: _seguir(lambda: facturas.iniciar(destinos()[cual], pidio="actualizar_todas"), facturas.ver, avisar)

    def drive(_avisar):
        hecho = subir()
        if hecho["drive"] == "pendiente":  # sin dirección: es un ajuste, no un fallo
            return {"resultado": BIEN, "mensaje": f"La subida está apagada; hay {hecho['pendientes']} por subir."}
        return {"resultado": BIEN if hecho["drive"] == "subidas" else "detenido",
                "mensaje": f"{hecho['subidas']} subidas, {hecho['pendientes']} por subir."}

    def excel(_avisar):
        hecho = publicar()
        if hecho["estado"] != "publicado":
            return {"resultado": "detenido", "mensaje": f"{hecho['motivo']} Se conserva el anterior."}
        return {"resultado": BIEN, "excel": hecho["excel"], "mensaje": f"{hecho['facturas']} facturas, {hecho['por_revisar']} por revisar."}
    return [("adobe", de_facturas("adobe")), ("amazon", de_facturas("amazon")),
            ("lifemiles", lambda avisar: _seguir(lambda: millas.iniciar("lifemiles"), millas.ver, avisar)), ("drive", drive), ("excel", excel)]
