"""El agente: un grafo de LangGraph que lleva un archivo de movimientos hasta una copia aprobada.

    procesar → (si escribió) pedir aprobación → aplicar la decisión

Las reglas, la escritura y la comprobación son las de `t4.Lote`: deterministas, sin modelo de
lenguaje. El grafo aporta la pausa: el estado queda en SQLite y la aprobación puede llegar
horas después, aunque el servicio se haya apagado en el medio.
"""

import hashlib
import json
import os
import shutil
import sqlite3
import threading
import uuid
from contextlib import closing
from datetime import UTC, date, datetime
from pathlib import Path
from typing import TypedDict

from datos_ficticios import DATOS, crear_libro, crear_politica
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt
from t4 import COLUMNAS, RESULTADOS, Lote, huella

from .rutas import CUENTAS, FALTA_CANCELACIONES, POR_HABILITAR

ABIERTOS = ("procesando", "esperando_aprobacion")
MENSAJES = {
    "procesando": "El archivo se está procesando.",
    "esperando_aprobacion": "La copia se actualizó y se comprobó. Falta que el Project Manager la apruebe.",
    "aprobado": "El Project Manager aprobó esta versión de la copia. El libro principal no se toca.",
    "rechazado": "Se rechazó. La copia volvió a como estaba y el archivo no se tomó.",
    "copia_cambio": "La copia cambió después de mostrarla. Hay que revisarla antes de decidir.",
    "detenido": "El archivo no se pudo usar. La copia no cambió.",
    "ocupado": "Otra ejecución estaba usando la copia. La copia no cambió.",
    "efecto_incierto": "La copia no coincide con lo que se iba a escribir. Hay que revisarla.",
    **RESULTADOS,
}


class Estado(TypedDict, total=False):
    trabajo: str
    cuenta: str
    archivo: str
    resultado: dict
    huella: str
    decision: dict
    final: str


def _ahora():
    return datetime.now(UTC).isoformat(timespec="seconds")


def _copiar(origen, destino):
    """Copia completa o ninguna: primero a un temporal y después se reemplaza."""
    temporal = Path(destino).with_name(Path(destino).name + ".tmp")
    shutil.copyfile(origen, temporal)
    os.replace(temporal, destino)


def _resumir(resultado):
    """Lo que se cuenta afuera: recuentos e identificadores, sin importes ni descripciones."""
    filas = resultado.get("filas") or []
    por = {d: [f for f in filas if f["disposicion"] == d] for d in ("nuevo", "repetido", "pendiente")}
    entregado = resultado["estado"] == "entregado"
    return {"estado": resultado["estado"], "lote": resultado.get("lote"), "motivo": resultado.get("motivo"),
            "leidas": len(filas), "escritas": len(por["nuevo"]) if entregado else 0,
            "repetidas": len(por["repetido"]), "pendientes": len(por["pendiente"]),
            "detalle_pendientes": [{"cuenta": f["cuenta"], "id": f["id"] or "sin id", "fecha": str(f["fecha"]),
                                    "motivo": f["motivo"]} for f in por["pendiente"]]}


class Agente:
    def __init__(self, base, hoy=date.today):
        self.base, self.hoy = Path(base), hoy
        self.caso = self.base / "caso"
        self.entrada, self.salida = self.caso / "entrada", self.caso / "salida"
        self.politica = self.caso / "politica.json"
        self.recibidos, self.versiones = self.base / "recibidos", self.base / "versiones"
        self._preparar()
        self._cerrojo = threading.RLock()
        self._tabla = self.base / "trabajos.sqlite"
        with closing(sqlite3.connect(self._tabla)) as c, c:
            c.execute("CREATE TABLE IF NOT EXISTS avisos (mensaje_id TEXT PRIMARY KEY, aerolinea TEXT, "
                      "fecha TEXT, asunto TEXT, recibido TEXT)")
            c.execute("CREATE TABLE IF NOT EXISTS trabajos (trabajo TEXT PRIMARY KEY, archivo TEXT UNIQUE NOT NULL, "
                      "cuenta TEXT, nombre TEXT, estado TEXT NOT NULL, huella TEXT, resumen TEXT, "
                      "creado TEXT, actualizado TEXT)")
        self._conexion = sqlite3.connect(self.base / "grafo.sqlite", check_same_thread=False)
        self.grafo = self._construir(SqliteSaver(self._conexion))
        self._retomar()

    # --- El caso de prueba ------------------------------------------------------------------

    def _preparar(self):
        """La primera vez deja el libro de prueba, las reglas y la autorización de escribir en la copia."""
        for carpeta in (self.entrada, self.salida, self.recibidos, self.versiones):
            carpeta.mkdir(parents=True, exist_ok=True)
        if not (self.entrada / "libro.xlsx").exists():
            shutil.copyfile(DATOS / "evaluacion" / "reglas.json", self.entrada / "reglas.json")
            for cuenta in CUENTAS:
                (self.entrada / f"{cuenta}.csv").write_text(",".join(COLUMNAS) + "\n", encoding="utf-8")
            crear_libro(self.entrada / "libro.xlsx")
        if not self.politica.exists():
            # Autoriza escribir solo en la copia. La aprobación del Project Manager es aparte.
            crear_politica(self.politica, self.entrada / "reglas.json", vence="2027-01-31")

    def lote(self):
        return Lote(self.entrada, self.salida, self.politica, self.hoy())

    # --- El grafo ---------------------------------------------------------------------------

    def _construir(self, guardado):
        def procesar(estado):
            trabajo, lote = estado["trabajo"], self.lote()
            antes_copia = self.versiones / f"{trabajo}-copia.xlsx"
            antes_archivo = self.versiones / f"{trabajo}-{estado['cuenta']}.csv"
            destino = self.entrada / f"{estado['cuenta']}.csv"
            if not antes_copia.exists():
                _copiar(lote.copia if lote.copia.exists() else lote.original, antes_copia)
                _copiar(destino, antes_archivo)
            _copiar(estado["archivo"], destino)
            resultado = lote.publicar()
            if resultado["estado"] == "sin_cambios" and huella(lote.copia) != huella(antes_copia):
                # Un corte después de escribir y antes de guardar este paso: el lote ya está en la copia.
                resultado = self._ya_escrito(lote) or resultado
            if resultado["estado"] != "entregado":
                _copiar(antes_archivo, destino)
                return {"resultado": _resumir(resultado), "final": resultado["estado"]}
            return {"resultado": _resumir(resultado), "huella": huella(lote.copia)}

        def pedir_aprobacion(estado):
            # Antes de la pausa no hay efectos: al reanudar, este paso se ejecuta otra vez.
            return {"decision": interrupt({"trabajo": estado["trabajo"], "huella": estado["huella"]})}

        def aplicar(estado):
            trabajo, lote, accion = estado["trabajo"], self.lote(), estado["decision"]["accion"]
            antes_copia = self.versiones / f"{trabajo}-copia.xlsx"

            def hacer(registro):
                actual = huella(lote.copia)
                if accion == "rechazar" and actual == huella(antes_copia):
                    return {"final": "rechazado"}  # ya se había revertido antes de un corte
                if actual != estado["huella"]:
                    return {"final": "copia_cambio"}
                if accion == "aprobar":
                    return {"final": "aprobado"}
                _copiar(antes_copia, lote.copia)
                _copiar(self.versiones / f"{trabajo}-{estado['cuenta']}.csv",
                        self.entrada / f"{estado['cuenta']}.csv")
                for nombre, _, base, esperada, filas in registro.en_estado("entregado"):
                    if nombre == estado["resultado"]["lote"]:
                        registro.guardar(nombre, "revertido", base, esperada, filas)
                return {"final": "rechazado"}

            hecho = lote._paso(hacer)
            return {"final": hecho["final"] if "final" in hecho else hecho.get("estado", "detenido")}

        grafo = StateGraph(Estado)
        grafo.add_node("procesar", procesar)
        grafo.add_node("pedir_aprobacion", pedir_aprobacion)
        grafo.add_node("aplicar", aplicar)
        grafo.add_edge(START, "procesar")
        grafo.add_conditional_edges("procesar", lambda e: "pedir_aprobacion" if e.get("huella") else END,
                                    ["pedir_aprobacion", END])
        grafo.add_edge("pedir_aprobacion", "aplicar")
        grafo.add_edge("aplicar", END)
        return grafo.compile(checkpointer=guardado)

    @staticmethod
    def _ya_escrito(lote):
        """El lote entregado cuya copia es la que hay ahora, aunque después se haya anotado otro intento."""
        def hacer(registro):
            actual = huella(lote.copia)
            hallados = [(nombre, filas) for nombre, _, _, esperada, filas in registro.en_estado("entregado")
                        if esperada == actual]
            return {"hallado": hallados[-1] if hallados else None}
        hallado = lote._paso(hacer).get("hallado")
        if not hallado:
            return None
        nombre, filas = hallado
        for fila in filas:
            fila["fecha"] = date.fromisoformat(fila["fecha"]) if isinstance(fila["fecha"], str) else fila["fecha"]
        return {"estado": "entregado", "lote": nombre, "filas": filas}

    @staticmethod
    def _hilo(trabajo):
        return {"configurable": {"thread_id": trabajo}}

    # --- La tabla de trabajos -------------------------------------------------------------

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._tabla)) as c, c:
            return c.execute(consulta, valores).fetchall()

    def _anotar(self, trabajo):
        """Pasa a la tabla lo que dice el grafo, que es la fuente de verdad del trabajo."""
        estado = self.grafo.get_state(self._hilo(trabajo))
        valores = estado.values
        if estado.interrupts:
            final = "esperando_aprobacion"
        elif estado.next:
            final = "procesando"
        else:
            final = valores.get("final", "procesando")
        self._sql("UPDATE trabajos SET estado = ?, huella = ?, resumen = ?, actualizado = ? WHERE trabajo = ?",
                  final, valores.get("huella"), json.dumps(valores.get("resultado")), _ahora(), trabajo)
        return self.ver(trabajo)

    def _retomar(self):
        """Al encender, termina lo que un corte dejó a medias. Lo que espera aprobación sigue esperando."""
        for (trabajo,) in self._sql("SELECT trabajo FROM trabajos WHERE estado = 'procesando'"):
            if self.grafo.get_state(self._hilo(trabajo)).next:
                self.grafo.invoke(None, self._hilo(trabajo), durability="sync")
            else:
                self.grafo.invoke(self._entrada_de(trabajo), self._hilo(trabajo), durability="sync")
            self._anotar(trabajo)

    def _entrada_de(self, trabajo):
        cuenta, = self._sql("SELECT cuenta FROM trabajos WHERE trabajo = ?", trabajo)[0]
        return {"trabajo": trabajo, "cuenta": cuenta, "archivo": str(self.recibidos / f"{trabajo}-{cuenta}.csv")}

    # --- Lo que pide n8n ------------------------------------------------------------------

    def ver(self, trabajo):
        filas = self._sql("SELECT trabajo, cuenta, nombre, estado, huella, resumen, creado, actualizado "
                          "FROM trabajos WHERE trabajo = ?", trabajo)
        if not filas:
            return None
        trabajo, cuenta, nombre, estado, huella_, resumen, creado, actualizado = filas[0]
        return {"trabajo": trabajo, "estado": estado, "mensaje": MENSAJES.get(estado, estado),
                "cuenta": cuenta, "archivo": nombre, "huella": huella_, "resumen": json.loads(resumen or "null"),
                "repetido": False, "creado": creado, "actualizado": actualizado}

    def recibir(self, contenido, nombre, cuenta):
        with self._cerrojo:
            clave = f"{cuenta}:{hashlib.sha256(contenido).hexdigest()}"
            previo = self._sql("SELECT trabajo FROM trabajos WHERE archivo = ?", clave)
            if previo:
                return {**self.ver(previo[0][0]), "repetido": True,
                        "mensaje": "Este archivo ya se había recibido. No se procesa otra vez."}
            abierto = self._sql("SELECT trabajo FROM trabajos WHERE estado IN (?, ?)", *ABIERTOS)
            if abierto:
                return {"estado": "espera_turno", "trabajo_pendiente": abierto[0][0],
                        "mensaje": "Hay otro archivo esperando aprobación. Este se procesa cuando se decida aquel."}
            trabajo = uuid.uuid4().hex[:12]
            (self.recibidos / f"{trabajo}-{cuenta}.csv").write_bytes(contenido)
            self._sql("INSERT INTO trabajos (trabajo, archivo, cuenta, nombre, estado, creado, actualizado) "
                      "VALUES (?, ?, ?, ?, 'procesando', ?, ?)", trabajo, clave, cuenta, nombre, _ahora(), _ahora())
            self.grafo.invoke(self._entrada_de(trabajo), self._hilo(trabajo), durability="sync")
            return self._anotar(trabajo)

    def listar(self, estado=None, limite=20):
        """Los últimos trabajos, del más nuevo al más viejo. Los mismos datos que `ver`, sin importes."""
        if estado:
            filas = self._sql("SELECT trabajo FROM trabajos WHERE estado = ? ORDER BY rowid DESC LIMIT ?", estado, limite)
        else:
            filas = self._sql("SELECT trabajo FROM trabajos ORDER BY rowid DESC LIMIT ?", limite)
        return {"trabajos": [self.ver(trabajo) for (trabajo,) in filas]}

    def rutas(self):
        """Qué hace hoy cada ruta y qué le falta. Es lo que consulta el asistente de n8n."""
        total, = self._sql("SELECT COUNT(*) FROM avisos")[0]
        return {
            "movimientos": {"estado": "funciona",
                            "mensaje": "Escribe los movimientos en la copia de Excel y espera la aprobación por correo. "
                                       "Acepta CSV y PDF; un PDF pasa antes por el control de saldos.",
                            "falta": "Validar las reglas reales con el Project Manager y agregar las reglas de cada "
                                     "banco con un PDF real (P-33)."},
            "cancelaciones": {"estado": "registra_avisos", "avisos_registrados": total,
                              "mensaje": "Registra cada aviso de cancelación una sola vez, sin el cuerpo del correo.",
                              "falta": FALTA_CANCELACIONES},
            "millas": {"estado": "en_prueba",
                       "mensaje": "LifeMiles: el agente abre la cuenta en el equipo, la persona inicia sesión y él compara "
                                  "vuelo por vuelo. AAdvantage la mira una persona.",
                       "falta": "Probarlo con una cuenta real y conectar en n8n la espera de la sesión."},
            **{ruta: {"estado": "por_habilitar", **datos} for ruta, datos in POR_HABILITAR.items()},
        }

    def registrar_aviso(self, aviso):
        """Guarda un aviso de cancelación una sola vez, por el identificador del mensaje. Nunca el cuerpo."""
        with self._cerrojo:
            previo = self._sql("SELECT mensaje_id FROM avisos WHERE mensaje_id = ?", aviso["mensaje_id"])
            if not previo:
                self._sql("INSERT INTO avisos VALUES (?, ?, ?, ?, ?)", aviso["mensaje_id"], aviso["aerolinea"],
                          aviso["fecha"], aviso["asunto"], _ahora())
            total, = self._sql("SELECT COUNT(*) FROM avisos")[0]
            return {"estado": "aviso_registrado", "aviso": aviso["mensaje_id"], "repetido": bool(previo),
                    "avisos_registrados": total, "falta": FALTA_CANCELACIONES,
                    "mensaje": "Este aviso ya estaba registrado." if previo else
                               "El aviso de cancelación quedó registrado. Falta buscar su abono."}

    def decidir(self, trabajo, accion, huella_):
        """Devuelve (código HTTP, respuesta). Solo se acepta si hay una pausa y la huella es la que se mostró."""
        with self._cerrojo:
            actual = self.ver(trabajo)
            if actual is None:
                return 404, {"error": "no existe ese trabajo"}
            if accion not in ("aprobar", "rechazar"):
                return 422, {"error": "la acción es aprobar o rechazar"}
            if actual["estado"] != "esperando_aprobacion" or not self.grafo.get_state(self._hilo(trabajo)).interrupts:
                return 409, {**actual, "error": "este trabajo no está esperando una aprobación"}
            if not huella_ or huella_ != actual["huella"]:
                return 409, {**actual, "error": "la huella no es la de la versión que se mostró"}
            self.grafo.invoke(Command(resume={"accion": accion, "huella": huella_}), self._hilo(trabajo),
                              durability="sync")
            return 200, self._anotar(trabajo)

    def copia_de(self, trabajo):
        """La copia, solo si sigue siendo la versión de este trabajo."""
        actual = self.ver(trabajo)
        copia = self.salida / "copia.xlsx"
        if actual and actual["huella"] and copia.exists() and huella(copia) == actual["huella"] \
                and actual["estado"] in ("esperando_aprobacion", "aprobado"):
            return copia
        return None

    def estado(self):
        with self._cerrojo:
            verificacion = self.lote().verificar()
            cuenta = dict(self._sql("SELECT estado, COUNT(*) FROM trabajos GROUP BY estado"))
            return {"copia_verificada": verificacion["estado"] == "verificada",
                    "comprobaciones": verificacion.get("comprobaciones", {}),
                    "recalculo": verificacion.get("recalculo"), "trabajos": cuenta}
