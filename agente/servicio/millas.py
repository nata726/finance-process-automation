"""El agente de login de millas: abre la cuenta, entra con el acceso guardado, lee y compara.

    abrir → revisar la sesión → (si falta) entrar, una vez → (si piden un código) esperar a la persona,
    hasta 3 veces → leer y comparar

El navegador lo maneja `integraciones/puntos/agente_millas.py` (Playwright). El acceso sale del Llavero del Mac y no se guarda en
ningún otro lado. El código de verificación lo escribe la persona. Si el sitio bloquea o rechaza el acceso,
se detiene y no insiste.
Es un trabajo largo: el servicio responde enseguida y avisa a n8n cuando hace falta la persona y cuando termina.
"""

import json
import sqlite3
import threading
import time
import urllib.request
import uuid
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from typing import TypedDict
from urllib.parse import urlsplit

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

INTENTOS = 3
ACTIVOS = ("en_proceso", "esperando_inicio_sesion")
MENSAJES = {
    "en_proceso": "Abriendo la cuenta de LifeMiles en la ventana de Chrome de este equipo.",
    "esperando_inicio_sesion": "Falta iniciar sesión. Entra tú en la ventana de Chrome de este equipo, abre tu "
                               "actividad y responde «Listo». La clave y el código los escribes tú; no se guardan.",
    "sin_sesion": f"No se inició sesión después de {INTENTOS} intentos. Se puede pedir otra vez más tarde.",
}
PIDE_CODIGO = ("LifeMiles pidió un código de verificación. Escríbelo tú en la ventana de Chrome de este equipo y "
               "responde «Listo». El agente ya escribió el acceso guardado.")
PIDE_CAPTCHA = ("LifeMiles pide marcar «soy humano». Márcalo tú en la ventana de Chrome de este equipo, termina de entrar y "
                "responde «Listo».")
COPIAR_AADVANTAGE = ("Entra tú a AAdvantage en tu navegador, abre tu actividad, copia todo y mándalo como archivo "
                     "(o usa el script paso a paso). El agente no abre el sitio de American.")
FALTA_AADVANTAGE = ("Una persona pega la actividad en el formulario de n8n. American exige un permiso escrito "
                    "para leer su sitio con programas.")


def _ahora():
    return datetime.now(UTC).isoformat(timespec="seconds")


def _es(error, nombre):
    """Reconoce los avisos del lector por su nombre, sin importar el lector (Docker no trae el navegador)."""
    return any(clase.__name__ == nombre for clase in type(error).__mro__)


def avisar_por_http(url, sobre):
    """Le cuenta a n8n cómo va el trabajo. Si n8n no contesta, el trabajo sigue igual."""
    pedido = urllib.request.Request(url, data=json.dumps(sobre).encode("utf-8"), method="POST",
                                    headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(pedido, timeout=10).read()
    except OSError:
        pass


def aviso_permitido(url, permitidos):
    partes = urlsplit(url or "")
    sitio = partes.hostname or ""
    return partes.scheme in ("http", "https") and any(sitio == p or sitio.endswith("." + p) for p in permitidos if p)


class LectorPuntos:
    """El lector real, `integraciones/puntos/agente_millas.py`. Usa la cuenta de práctica o LifeMiles, según sus ajustes o `modo`.

    Las páginas reales tardan en cargar y redirigen al ingreso: si la página todavía está en blanco, espera
    y vuelve a mirar antes de decidir, hasta `espera` segundos.
    """

    def __init__(self, modo=None, espera=30, pausa=2, dormir=time.sleep):
        self.modo, self.espera, self.pausa, self.dormir = modo, espera, pausa, dormir

    def _con_paciencia(self, hacer):
        intentos = max(1, int(self.espera / self.pausa))
        for vez in range(intentos):
            try:
                return hacer()
            except Exception as error:  # noqa: BLE001
                if not _es(error, "Cargando") or vez == intentos - 1:
                    raise
                self.dormir(self.pausa)

    def _lector(self):
        import agente_millas as agente  # se importa al usarlo: el contenedor no trae el navegador
        ajustes = {**agente.ajustes(), "abrir_archivos": False}
        if self.modo:
            ajustes["modo"] = self.modo
        return agente, ajustes

    def abrir(self):
        lector, ajustes = self._lector()
        return lector.abrir(ajustes)

    def sesion(self):
        lector, ajustes = self._lector()
        return self._con_paciencia(lambda: lector.sesion(ajustes))

    def comparar(self):
        lector, ajustes = self._lector()
        return self._con_paciencia(lambda: lector.comparar(ajustes))

    def comparar_texto(self, texto, programa):
        lector, ajustes = self._lector()
        return lector.comparar_texto(ajustes, texto, programa)

    def ingresar(self):
        lector, ajustes = self._lector()
        if ajustes["modo"] == "practica":
            from portal_millas import CLAVE, USUARIO  # datos inventados de la cuenta de práctica
            acceso = (USUARIO, CLAVE)
        else:
            acceso = lector.acceso_guardado()
        # Sin paciencia: repetir el ingreso vuelve a enviar el acceso y puede bloquear la cuenta.
        return lector.ingresar(ajustes, acceso)


class Estado(TypedDict, total=False):
    trabajo: str
    programa: str
    intentos: int
    sesion: bool
    ingreso: bool
    pide: str
    final: str
    mensaje: str
    resumen: dict
    resultados: list


def _fallo(error):
    if _es(error, "Bloqueo"):
        return {"final": "bloqueado", "mensaje": str(error)}
    if _es(error, "Alto"):
        return {"final": "detenido", "mensaje": str(error)}
    return {"final": "detenido", "mensaje": "El navegador falló: " + (str(error).splitlines() or [""])[0][:160]}


class Millas:
    def __init__(self, base, lector, avisar=avisar_por_http, anotar=lambda *_: None):
        """`anotar(tipo, mensaje, programa)`: la bitácora."""
        self._contar = anotar
        self.base, self.lector, self.avisar = Path(base), lector, avisar
        self.base.mkdir(parents=True, exist_ok=True)
        self._tabla = self.base / "millas.sqlite"
        self._cerrojo, self._grafo_cerrojo = threading.RLock(), threading.Lock()
        with closing(sqlite3.connect(self._tabla)) as c, c:
            c.execute("CREATE TABLE IF NOT EXISTS trabajos (trabajo TEXT PRIMARY KEY, programa TEXT, estado TEXT, "
                      "mensaje TEXT, resumen TEXT, resultados TEXT, aviso_url TEXT, creado TEXT)")
        self._conexion = sqlite3.connect(self.base / "grafo-millas.sqlite", check_same_thread=False)
        self.grafo = self._construir(SqliteSaver(self._conexion))
        self._retomar()

    # --- El grafo ----------------------------------------------------------------------------

    def _construir(self, guardado):
        lector = self.lector

        def abrir(estado):
            try:
                lector.abrir()
            except Exception as error:  # noqa: BLE001 - cualquier fallo del navegador cierra el trabajo con su motivo
                return _fallo(error)
            return {"intentos": 0}

        def revisar(estado):
            try:
                lector.sesion()
            except Exception as error:  # noqa: BLE001
                return {"sesion": False} if _es(error, "FaltaSesion") else _fallo(error)
            return {"sesion": True}

        def ingresar(estado):
            # Una sola vez por trabajo: si el sitio rechaza el acceso, repetirlo puede bloquear la cuenta.
            try:
                lector.ingresar()
            except Exception as error:  # noqa: BLE001
                if _es(error, "FaltaCodigo"):
                    return {"ingreso": True, "pide": "codigo"}
                if _es(error, "Captcha"):  # antes que un bloqueo: este lo resuelve la persona
                    return {"ingreso": True, "pide": "captcha"}
                if _es(error, "SinAcceso"):
                    return {"ingreso": True, "pide": "sesion"}
                return {"ingreso": True, **_fallo(error)}
            return {"ingreso": True, "pide": ""}

        def esperar(estado):
            # Antes de la pausa no hay efectos: al reanudar, este paso se ejecuta otra vez.
            interrupt({"trabajo": estado["trabajo"], "pide": "iniciar_sesion"})
            return {"intentos": estado.get("intentos", 0) + 1}

        def agotado(estado):
            return {"final": "sin_sesion", "mensaje": MENSAJES["sin_sesion"]}

        def leer(estado):
            try:
                datos = lector.comparar()
            except Exception as error:  # noqa: BLE001
                return _fallo(error)
            if datos.get("sin_vuelos"):
                leidas, nuevas = len(datos["cuenta"].get("filas", [])), datos["cuenta"].get("nuevos", 0)
                return {"final": "completado", "resultados": [], "resumen": {"vuelos": 0, "registrados": 0, "leidas": leidas, "nuevas": nuevas},
                        "mensaje": f"Actividad al día: {leidas} movimientos guardados, {nuevas} movimientos nuevos. Falta la lista de vuelos "
                                   "para comparar."}
            vuelos = [{"vuelo": v["vuelo"], "resultado": v["resultado"], "motivo": v["motivo"]} for v in datos["vuelos"]]
            registrados = sum(v["resultado"] == "Registrado" for v in vuelos)
            return {"final": "completado", "resultados": vuelos,
                    "mensaje": f"{registrados} de {len(vuelos)} vuelos tienen sus puntos registrados.",
                    "resumen": {"vuelos": len(vuelos), "registrados": registrados,
                                "leidas": len(datos["cuenta"].get("filas", [])),
                                "nuevas": datos["cuenta"].get("nuevos", 0)}}

        def despues_de_revisar(estado):
            if estado.get("final"):
                return END
            if estado.get("sesion"):
                return "leer"
            if not estado.get("ingreso"):
                return "ingresar"
            return "agotado" if estado.get("intentos", 0) >= INTENTOS else "esperar"

        grafo = StateGraph(Estado)
        for nombre, paso in (("abrir", abrir), ("revisar", revisar), ("ingresar", ingresar), ("esperar", esperar),
                             ("agotado", agotado), ("leer", leer)):
            grafo.add_node(nombre, paso)
        grafo.add_edge(START, "abrir")
        grafo.add_conditional_edges("abrir", lambda e: END if e.get("final") else "revisar", ["revisar", END])
        grafo.add_conditional_edges("revisar", despues_de_revisar, ["leer", "ingresar", "agotado", "esperar", END])
        grafo.add_conditional_edges("ingresar", lambda e: END if e.get("final") else ("esperar" if e.get("pide") else "revisar"),
                                    ["esperar", "revisar", END])
        grafo.add_edge("esperar", "revisar")
        grafo.add_edge("agotado", END)
        grafo.add_edge("leer", END)
        return grafo.compile(checkpointer=guardado)

    @staticmethod
    def _hilo(trabajo):
        return {"configurable": {"thread_id": trabajo}}

    # --- La tabla y los avisos ------------------------------------------------------------------

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._tabla)) as c, c:
            return c.execute(consulta, valores).fetchall()

    def ver(self, trabajo):
        filas = self._sql("SELECT trabajo, programa, estado, mensaje, resumen, resultados, creado FROM trabajos "
                          "WHERE trabajo = ?", trabajo)
        if not filas:
            return None
        trabajo, programa, estado, mensaje, resumen, resultados, creado = filas[0]
        return {"ruta": "millas", "programa": programa, "trabajo": trabajo, "estado": estado,
                "mensaje": mensaje or MENSAJES.get(estado, estado), "resumen": json.loads(resumen or "{}"),
                "resultados": json.loads(resultados or "[]"), "creado": creado}

    def listar(self, estado=None, limite=20):
        """Los últimos trabajos de millas, sin la lista de vuelos (para eso, `ver`)."""
        if estado:
            filas = self._sql("SELECT trabajo FROM trabajos WHERE estado = ? ORDER BY creado DESC LIMIT ?", estado, limite)
        else:
            filas = self._sql("SELECT trabajo FROM trabajos ORDER BY creado DESC LIMIT ?", limite)
        return [{k: v for k, v in self.ver(t).items() if k != "resultados"} for (t,) in filas]

    def _anotar(self, trabajo):
        estado = self.grafo.get_state(self._hilo(trabajo))
        valores = estado.values
        if estado.interrupts:
            final = "esperando_inicio_sesion"
        elif estado.next:
            final = "en_proceso"
        else:
            final = valores.get("final", "detenido")
        mensaje = valores.get("mensaje") if final not in MENSAJES else MENSAJES[final]
        if final == "esperando_inicio_sesion" and valores.get("pide") == "codigo":
            mensaje = PIDE_CODIGO
        elif final == "esperando_inicio_sesion" and valores.get("pide") == "captcha":
            mensaje = PIDE_CAPTCHA
        self._sql("UPDATE trabajos SET estado = ?, mensaje = ?, resumen = ?, resultados = ? WHERE trabajo = ?",
                  final, mensaje,
                  json.dumps(valores.get("resumen", {})), json.dumps(valores.get("resultados", [])), trabajo)
        return self.ver(trabajo)

    def _correr(self, trabajo, entrada):
        try:
            with self._grafo_cerrojo:
                self.grafo.invoke(entrada, self._hilo(trabajo), durability="sync")
        except Exception as error:  # noqa: BLE001 - un fallo inesperado se anota, no deja el trabajo colgado
            self._sql("UPDATE trabajos SET estado = 'detenido', mensaje = ? WHERE trabajo = ?",
                      "El agente falló: " + (str(error).splitlines() or [""])[0][:160], trabajo)
            sobre = self.ver(trabajo)
        else:
            sobre = self._anotar(trabajo)
        aviso, = self._sql("SELECT aviso_url FROM trabajos WHERE trabajo = ?", trabajo)[0]
        if aviso and sobre["estado"] != "en_proceso":
            self.avisar(aviso, sobre)
        self._a_la_bitacora(sobre)  # después de avisar: escribir no retrasa a quien espera

    def _a_la_bitacora(self, sobre):
        """Cómo terminó, o qué espera. Del error del navegador no se copia el texto: puede traer datos."""
        if sobre["estado"] == "en_proceso":
            return
        tipo = {"completado": "listo", "esperando_inicio_sesion": "necesita_persona"}.get(sobre["estado"], "fallo")
        mensaje = sobre["mensaje"]
        if " falló: " in mensaje:
            mensaje = f"{mensaje.split(' falló: ')[0]} falló. Qué hacer: pedirla otra vez; si se repite, revisar el agente."
        try:
            self._contar(tipo, mensaje, sobre["programa"])
        except Exception:  # noqa: BLE001, S110 - la bitácora nunca frena un trabajo
            pass

    def _lanzar(self, trabajo, entrada):
        threading.Thread(target=self._correr, args=(trabajo, entrada), daemon=True).start()

    def _retomar(self):
        """Al encender, termina lo que un corte dejó a medias. Lo que espera la sesión sigue esperando."""
        for (trabajo,) in self._sql("SELECT trabajo FROM trabajos WHERE estado = 'en_proceso'"):
            estado = self.grafo.get_state(self._hilo(trabajo))
            if estado.interrupts:
                self._anotar(trabajo)
            else:
                self._lanzar(trabajo, None if estado.next else {"trabajo": trabajo, "programa": "lifemiles"})

    # --- Lo que pide n8n ---------------------------------------------------------------------

    def iniciar(self, programa, aviso_url=None):
        with self._cerrojo:
            activo = self._sql("SELECT trabajo FROM trabajos WHERE estado IN (?, ?)", *ACTIVOS)
            if activo:
                return {"ruta": "millas", "estado": "espera_turno", "trabajo_pendiente": activo[0][0],
                        "mensaje": "Ya hay una revisión de millas en curso. Esta se puede pedir cuando termine."}
            trabajo = "m-" + uuid.uuid4().hex[:10]
            self._sql("INSERT INTO trabajos (trabajo, programa, estado, aviso_url, creado) VALUES (?, ?, 'en_proceso', ?, ?)",
                      trabajo, programa, aviso_url, _ahora())
            self._lanzar(trabajo, {"trabajo": trabajo, "programa": programa})
            return self.ver(trabajo)

    def procesar_copiada(self, programa, texto):
        """La actividad que la persona copió de su cuenta: se compara y queda como un trabajo completado."""
        trabajo = "m-" + uuid.uuid4().hex[:10]
        try:
            datos = self.lector.comparar_texto(texto, programa)
        except Exception as error:  # noqa: BLE001
            fallo = _fallo(error)
            self._sql("INSERT INTO trabajos (trabajo, programa, estado, mensaje, creado) VALUES (?, ?, ?, ?, ?)",
                      trabajo, programa, fallo["final"], fallo["mensaje"], _ahora())
            return self.ver(trabajo)
        vuelos = [{"vuelo": v["vuelo"], "resultado": v["resultado"], "motivo": v["motivo"]} for v in datos["vuelos"]]
        registrados = sum(v["resultado"] == "Registrado" for v in vuelos)
        resumen = {"vuelos": len(vuelos), "registrados": registrados, "leidas": len(datos["cuenta"].get("filas", [])),
                   "nuevas": datos["cuenta"].get("nuevos", 0)}
        self._sql("INSERT INTO trabajos (trabajo, programa, estado, mensaje, resumen, resultados, creado) "
                  "VALUES (?, ?, 'completado', ?, ?, ?, ?)", trabajo, programa,
                  f"{registrados} de {len(vuelos)} vuelos tienen sus puntos registrados.", json.dumps(resumen),
                  json.dumps(vuelos), _ahora())
        return self.ver(trabajo)

    def sesion_lista(self, trabajo, aviso_url=None):
        """La persona dice que ya entró. Solo vale si el trabajo está esperando su sesión."""
        with self._cerrojo:
            actual = self.ver(trabajo)
            if actual is None:
                return 404, {"error": "no existe ese trabajo"}
            if actual["estado"] != "esperando_inicio_sesion" or not self.grafo.get_state(self._hilo(trabajo)).interrupts:
                return 409, {**actual, "error": "este trabajo no está esperando que inicies sesión"}
            self._sql("UPDATE trabajos SET estado = 'en_proceso', mensaje = NULL, aviso_url = COALESCE(?, aviso_url) "
                      "WHERE trabajo = ?", aviso_url, trabajo)
            self._lanzar(trabajo, Command(resume="listo"))
            return 200, self.ver(trabajo)
