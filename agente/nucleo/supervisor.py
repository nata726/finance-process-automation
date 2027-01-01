"""El supervisor del núcleo: revisa que el proceso funcione, sin depender de n8n y sin usar el modelo.

Cada ciclo (lo lanza el programador del Mac cada 15 minutos, o el agente cuando le preguntan):
1. ¿Responden el servicio de Finanzas y el túnel por el que entra n8n?
2. ¿Los correos de la etiqueta autorizada llegaron al servicio? Compara los ids de Gmail (solo lectura, sin abrir
   el cuerpo) con las entradas que n8n contó.
3. ¿Hay avisos que n8n no pudo enviar, errores de n8n hoy o trabajos colgados?
4. Recupera solo lo seguro, con límites: pedir a n8n que lea el correo (una vez por hora) y reenviar un aviso
   fallido (una vez). Nunca entra a una cuenta, nunca aprueba ni registra nada financiero.
5. La agenda: a su hora, pide una vez al día la descarga de facturas de cada proveedor (FACTURAS_AGENDA, por
   ejemplo «adobe@7»). Si no termina, no se repite ese día: se avisa.
6. La agenda semanal: desde el lunes a su hora, prepara una vez el lote de categorías para QuickBooks
   (CATEGORIAS_LUNES_HORA) y avisa. Solo prepara: nunca aprueba ni escribe.
7. Lo que no puede resolver se lo pasa al núcleo para que lo analice y avisa a la persona una sola vez por día y
   por problema: por correo con n8n o, si n8n no responde, con una notificación del Mac.

Guarda cada ciclo en `supervision.sqlite`: es la memoria operativa con la que el agente responde
«¿cómo va todo hoy?».

En seco (`--en-seco`) el ciclo solo consulta el servicio local: no ordena nada a n8n, no pide descargas ni lotes,
no avisa, no consulta Gmail ni el túnel, no usa el modelo y no deja registro. Lo que habría hecho sale en `haria`.

    uv run python supervisor.py ciclo [--env configuracion/practica/.env.prueba]
    uv run python supervisor.py ciclo --en-seco [--env …]   mira y dice lo que haría, sin hacerlo
    uv run python supervisor.py vigilar [--env …]     un ciclo cada 15 minutos (SUPERVISOR_CADA, en segundos)
    uv run python supervisor.py informe [--env …]
    uv run python supervisor.py autorizar-gmail RUTA_DE_LA_CREDENCIAL.json
"""

import json
import os
import sqlite3
import subprocess
import sys
from contextlib import closing
from datetime import datetime, timedelta
from pathlib import Path

import raiz  # noqa: F401 - encuentra las carpetas hermanas

AQUI = Path(__file__).resolve().parent
MINUTOS_PARA_PENDIENTE = 30     # un correo de la etiqueta que n8n no contó en este tiempo es un pendiente
MINUTOS_ENTRE_LECTURAS = 60     # como mucho una orden de leer el correo por hora
MINUTOS_PARA_ESCALAR = 120      # un pendiente que sigue después de esto se avisa a la persona
MINUTOS_SIN_N8N = 30            # si n8n está programado y no corre en este tiempo, se avisa
VENTANA_HORAS = 48


def _cargar_env(ruta):
    """Lee un archivo KEY=valor sin sobrescribir lo que ya esté en el entorno."""
    for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if linea and not linea.startswith("#") and "=" in linea:
            clave, valor = linea.split("=", 1)
            os.environ.setdefault(clave.strip(), valor.strip().strip('"'))


def _hora(texto):
    try:
        momento = datetime.fromisoformat(str(texto).replace("Z", "+00:00"))
    except ValueError:
        return None
    return momento.astimezone().replace(tzinfo=None) if momento.tzinfo else momento


class Supervisor:
    def __init__(self, db, pedir, ordenar, gmail_ids=None, avisar_mac=None, analizar=None, chrome=None,
                 tunel=None, ahora=datetime.now, n8n_programado=False, agenda=(), lunes_categorias=None,
                 reportes=()):
        self.db, self.pedir, self.ordenar = Path(db), pedir, ordenar
        self.gmail_ids, self.avisar_mac, self.analizar = gmail_ids, avisar_mac, analizar
        self.chrome, self.tunel, self.ahora, self.n8n_programado = chrome, tunel, ahora, n8n_programado
        self.agenda, self.lunes_categorias, self.reportes = tuple(agenda), lunes_categorias, tuple(reportes)
        self.db.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(self.db)) as c, c:
            c.execute("CREATE TABLE IF NOT EXISTS ciclos (id INTEGER PRIMARY KEY, hora TEXT, estado TEXT, "
                      "hallazgos TEXT, acciones TEXT, correos TEXT)")
            c.execute("CREATE TABLE IF NOT EXISTS acciones (id INTEGER PRIMARY KEY, hora TEXT, accion TEXT, "
                      "trabajo TEXT, clave TEXT, resultado TEXT)")
            c.execute("CREATE TABLE IF NOT EXISTS gmail_vistos (id TEXT PRIMARY KEY, primera_vez TEXT)")
            c.execute("CREATE TABLE IF NOT EXISTS avisados (clave TEXT, dia TEXT, PRIMARY KEY (clave, dia))")

    # --- Memoria operativa -------------------------------------------------------------------------

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self.db)) as c, c:
            return c.execute(consulta, valores).fetchall()

    def _ultima_accion(self, accion, clave=None):
        filas = self._sql("SELECT hora FROM acciones WHERE accion = ? AND (? IS NULL OR clave = ?) "
                          "ORDER BY hora DESC LIMIT 1", accion, clave, clave)
        return _hora(filas[0][0]) if filas else None

    def _hacer(self, accion, trabajo="", clave="", mensaje=""):
        resultado = self.ordenar(accion, trabajo, mensaje)
        self._sql("INSERT INTO acciones (hora, accion, trabajo, clave, resultado) VALUES (?, ?, ?, ?, ?)",
                  self.ahora().isoformat(timespec="seconds"), accion, trabajo, clave,
                  json.dumps(resultado, ensure_ascii=False)[:500])
        return {"accion": accion, "trabajo": trabajo, "ok": "error" not in resultado}

    # --- Un ciclo ----------------------------------------------------------------------------------

    def _servicio_responde(self):
        try:
            return bool(self.pedir("GET", "/salud").get("ok"))
        except Exception:  # noqa: BLE001 - un servicio apagado es un hallazgo, no una caída del supervisor
            return False

    def ciclo(self, recuperar=True, avisar=True, en_seco=False):
        """`recuperar` y `avisar` son falsos cuando pregunta el modelo: entonces solo se mira.

        `en_seco` tampoco actúa, pero además anota en `haria` lo que un ciclo real habría hecho, no sale del
        servicio local (ni Gmail, ni túnel, ni n8n, ni modelo) y no guarda el ciclo."""
        ahora = self.ahora()
        hallazgos, acciones = [], []
        haria = [] if en_seco else None
        if en_seco:
            recuperar = avisar = False
        correos = {"estado": "sin_revisar"}

        def hallar(clave, texto, nivel="atencion"):
            hallazgos.append({"clave": clave, "texto": texto, "nivel": nivel})

        servicio_ok = self._servicio_responde()
        if not servicio_ok:
            hallar("servicio", "El servicio de Finanzas no responde: n8n y el agente no pueden pedirle nada.", "falla")
        else:
            if not en_seco and self.tunel is not None and not self.tunel():
                hallar("tunel", "El túnel no responde: n8n no llega al servicio. Hay que revisar su dirección.", "falla")
            desde = (ahora - timedelta(hours=VENTANA_HORAS)).date().isoformat()
            eventos = self.pedir("GET", "/eventos", params={"desde": desde}).get("eventos") or []
            if not en_seco:
                correos = self._revisar_correos(eventos, ahora, hallar, acciones, recuperar)
            self._revisar_avisos(eventos, hallar, acciones, recuperar, haria)
            self._revisar_trabajos(ahora, hallar)
            if recuperar:
                try:
                    self.pedir("POST", "/latido")  # quien vigile desde fuera sabe así que el supervisor sigue vivo
                except Exception:  # noqa: BLE001, S110 - sin la señal, el ciclo sigue
                    pass
            if recuperar or en_seco:
                self._retomar(ahora, acciones, haria)
                self._cumplir_agenda(ahora, acciones, haria)
                self._cumplir_semanal(ahora, acciones, haria)
                self._cumplir_reportes(ahora, acciones, haria)
            hoy = ahora.date().isoformat()
            for e in eventos:
                if e.get("tipo", "error") == "error" and str(e.get("hora", "")).startswith(hoy):
                    hallar(f"error:{e.get('hora')}:{e.get('nodo')}",
                           f"n8n: falló «{e.get('nodo')}» en «{e.get('workflow')}» a las {e.get('hora')}: "
                           f"{e.get('mensaje')}")
            if self.n8n_programado:
                ultima = max((_hora(e.get("hora")) for e in eventos if e.get("tipo") == "ejecucion"),
                             default=None, key=lambda h: h or datetime.min)
                if ultima is None or (ahora - ultima) > timedelta(minutes=MINUTOS_SIN_N8N):
                    hallar("n8n_quieto", f"n8n no ha corrido en los últimos {MINUTOS_SIN_N8N} minutos.", "falla")

        estado = ("falla" if any(h["nivel"] == "falla" for h in hallazgos)
                  else "atencion" if hallazgos else "ok")
        informe = {"hora": ahora.isoformat(timespec="seconds"), "estado": estado, "hallazgos": hallazgos,
                   "acciones": acciones, "correos": correos,
                   "chrome": None if self.chrome is None else ("abierto" if self.chrome() else "cerrado")}
        if en_seco:
            informe.update(en_seco=True, haria=haria)
            return informe
        if avisar and hallazgos:
            informe["aviso"] = self._avisar(hallazgos, servicio_ok, ahora)
        self._sql("INSERT INTO ciclos (hora, estado, hallazgos, acciones, correos) VALUES (?, ?, ?, ?, ?)",
                  informe["hora"], estado, json.dumps(hallazgos, ensure_ascii=False),
                  json.dumps(acciones, ensure_ascii=False), json.dumps(correos, ensure_ascii=False))
        return informe

    def _revisar_correos(self, eventos, ahora, hallar, acciones, recuperar):
        if self.gmail_ids is None:
            return {"estado": "sin_conectar"}
        try:
            ids = list(self.gmail_ids())
        except Exception as error:  # noqa: BLE001 - cualquier falla de Gmail se informa, no tumba el ciclo
            hallar("gmail", f"No se pudo consultar la etiqueta de Gmail: {type(error).__name__}.")
            return {"estado": "error"}
        procesados = {e.get("mensaje_id") for e in eventos if e.get("tipo") == "entrada" and e.get("mensaje_id")}
        for i in ids:
            self._sql("INSERT OR IGNORE INTO gmail_vistos (id, primera_vez) VALUES (?, ?)", i,
                      ahora.isoformat(timespec="seconds"))
        primera = dict(self._sql("SELECT id, primera_vez FROM gmail_vistos"))
        pendientes = [i for i in ids if i not in procesados
                      and (ahora - _hora(primera[i])) > timedelta(minutes=MINUTOS_PARA_PENDIENTE)]
        if pendientes:
            ultima = self._ultima_accion("leer_correo")
            if recuperar and (ultima is None or (ahora - ultima) > timedelta(minutes=MINUTOS_ENTRE_LECTURAS)):
                acciones.append(self._hacer("leer_correo"))
            viejos = [i for i in pendientes if (ahora - _hora(primera[i])) > timedelta(minutes=MINUTOS_PARA_ESCALAR)]
            if viejos:
                hallar("correos_sin_procesar", f"{len(viejos)} correo(s) de la etiqueta siguen sin procesar "
                       f"después de {MINUTOS_PARA_ESCALAR} minutos, aunque se pidió a n8n que los leyera.")
        return {"estado": "conectado", "en_etiqueta": len(ids), "procesados": len([i for i in ids if i in procesados]),
                "pendientes": pendientes}

    def _revisar_avisos(self, eventos, hallar, acciones, recuperar, haria=None):
        avisos = [e for e in eventos if e.get("tipo") == "notificacion"]
        enviados = {(e.get("trabajo"), e.get("hora")) for e in avisos if e.get("estado") == "enviada"}
        for e in avisos:
            if e.get("estado") != "fallida":
                continue
            clave = f"aviso:{e.get('trabajo') or e.get('ejecucion')}:{e.get('hora')}"
            despues = any(t == e.get("trabajo") and h > e.get("hora", "") for t, h in enviados if t)
            if despues or self._ultima_accion("reenviar", clave):
                continue
            if recuperar and e.get("trabajo"):
                acciones.append(self._hacer("reenviar", e.get("trabajo"), clave))
            elif haria is not None and e.get("trabajo"):
                haria.append({"accion": "reenviar", "trabajo": e.get("trabajo")})
            else:  # sin trabajo no se sabe qué reenviar: lo ve una persona
                hallar(clave, f"n8n no pudo enviar el aviso «{e.get('nodo') or 'sin nombre'}» del trabajo "
                       f"{e.get('trabajo') or '(sin trabajo)'} a las {e.get('hora')}.")

    def _revisar_trabajos(self, ahora, hallar):
        from herramientas.vigilancia import PLAZOS, minutos_desde
        lista = self.pedir("GET", "/trabajos")
        for t in lista.get("facturas") or []:
            if t.get("estado") in ("detenido", "bloqueado", "incompleto"):
                hallar(f"facturas:{t.get('trabajo')}", f"La descarga de facturas de {t.get('proveedor')} no terminó "
                       f"({t.get('trabajo')}): {t.get('mensaje')} No se repite sola hoy.")
        for t in (lista.get("trabajos") or []) + (lista.get("millas") or []) + (lista.get("facturas") or []):
            plazo, minutos = PLAZOS.get(t.get("estado")), minutos_desde(t.get("creado"), ahora)
            if plazo and minutos is not None and minutos > plazo:
                hallar(f"colgado:{t.get('trabajo')}", f"El trabajo {t.get('trabajo')} lleva {int(minutos)} minutos "
                       f"en «{t.get('estado')}» (plazo: {plazo}). No se reintenta solo.")

    def _retomar(self, ahora, acciones, haria=None):
        """Lo que cortó un reinicio en las últimas 24 horas se retoma una vez. El servicio decide si se puede: lo que rechazó
        el sitio, o esperaba a una persona, nunca llega aquí como «interrumpido»."""
        from herramientas.vigilancia import minutos_desde
        for t in self.pedir("GET", "/trabajos").get("facturas") or []:
            minutos = minutos_desde(t.get("creado"), ahora)
            if t.get("estado") != "interrumpido" or minutos is None or minutos > 24 * 60:
                continue
            if haria is not None:
                haria.append({"accion": "retomar", "trabajo": t["trabajo"]})
                continue
            respuesta = self.pedir("POST", "/trabajos", data={"ruta": "facturas", "retomar": t["trabajo"]})
            if respuesta.get("estado") == "espera_turno":
                continue  # hay otra en curso: se retoma en el siguiente ciclo
            self._sql("INSERT INTO acciones (hora, accion, trabajo, clave, resultado) VALUES (?, ?, ?, ?, ?)",
                      ahora.isoformat(timespec="seconds"), "retomar", t["trabajo"], t.get("proveedor", ""),
                      json.dumps({k: respuesta.get(k) for k in ("trabajo", "estado", "error")}, ensure_ascii=False)[:500])
            acciones.append({"accion": "retomar", "trabajo": t["trabajo"], "ok": "error" not in respuesta})

    def _cumplir_agenda(self, ahora, acciones, haria=None):
        """Una descarga por cuenta y por día, desde su hora. Una vez pedida, no se repite ese día pase lo que pase;
        si otra descarga estaba en curso, se pide en el siguiente ciclo."""
        hoy = ahora.date()
        for proveedor, hora in self.agenda:
            ultima = self._ultima_accion("facturas", proveedor)
            if ahora.hour < hora or (ultima is not None and ultima.date() == hoy):
                continue
            if haria is not None:
                haria.append({"accion": "facturas", "proveedor": proveedor})
                continue
            # Primero se anota la intención. Si el equipo se corta después de pedir, el siguiente ciclo repite el pedido
            # con la misma clave y el servicio responde con el mismo trabajo: nunca hay dos ingresos por un corte.
            clave = f"{proveedor}:{hoy.isoformat()}"
            if self._ultima_accion("facturas_intencion", clave) is None:
                self._sql("INSERT INTO acciones (hora, accion, trabajo, clave, resultado) VALUES (?, ?, ?, ?, ?)",
                          ahora.isoformat(timespec="seconds"), "facturas_intencion", "", clave, "{}")
            respuesta = self.pedir("POST", "/trabajos", data={"ruta": "facturas", "proveedor": proveedor, "clave": clave})
            if respuesta.get("estado") == "espera_turno":
                continue  # hay otra descarga en curso (una sola ventana a la vez): se intenta en el siguiente ciclo
            self._sql("INSERT INTO acciones (hora, accion, trabajo, clave, resultado) VALUES (?, ?, ?, ?, ?)",
                      ahora.isoformat(timespec="seconds"), "facturas", respuesta.get("trabajo", ""), proveedor,
                      json.dumps(respuesta, ensure_ascii=False)[:500])
            acciones.append({"accion": "facturas", "trabajo": respuesta.get("trabajo", ""),
                             "ok": "error" not in respuesta})

    def _cumplir_semanal(self, ahora, acciones, haria=None):
        """El lote de categorías para QuickBooks: una vez por semana, desde el lunes a su hora.

        Si el equipo estuvo apagado el lunes, se prepara cuando vuelve esa misma semana. Solo prepara y avisa:
        la decisión es de una persona."""
        if self.lunes_categorias is None:
            return
        lunes = (ahora - timedelta(days=ahora.weekday())).replace(hour=self.lunes_categorias, minute=0, second=0,
                                                                   microsecond=0)
        ultima = self._ultima_accion("categorias")
        if ahora < lunes or (ultima is not None and ultima >= lunes):
            return
        if haria is not None:
            haria.append({"accion": "categorias"})
            return
        respuesta = self.pedir("POST", "/trabajos", data={"ruta": "categorias"})
        trabajo = respuesta.get("trabajo", "")
        self._sql("INSERT INTO acciones (hora, accion, trabajo, clave, resultado) VALUES (?, ?, ?, ?, ?)",
                  ahora.isoformat(timespec="seconds"), "categorias", trabajo, lunes.date().isoformat(),
                  json.dumps({k: respuesta.get(k) for k in ("trabajo", "estado", "resumen")}, ensure_ascii=False)[:500])
        acciones.append({"accion": "categorias", "trabajo": trabajo, "ok": bool(trabajo)})
        if respuesta.get("estado") == "esperando_aprobacion":
            cambios = (respuesta.get("resumen") or {}).get("cambiar", 0)
            self.ordenar("notificar", trabajo, f"El lote de categorías para QuickBooks de la semana está listo: {cambios} "
                         "gasto(s) por cambiar. Falta aprobarlo o rechazarlo; hasta entonces no se escribe nada.")

    def _cumplir_reportes(self, ahora, acciones, haria=None):
        """Cada reporte, una vez al día desde su hora. Si se están bajando facturas espera al ciclo siguiente, para
        contarlas. Solo lo prepara y avisa: darlo por bueno es de una persona."""
        hoy = ahora.date()
        for reporte, hora in self.reportes:
            ultima = self._ultima_accion("reporte", reporte)
            if ahora.hour < hora or (ultima is not None and ultima.date() == hoy):
                continue
            facturas = self.pedir("GET", "/trabajos").get("facturas") or []
            if any(f.get("estado") in ("en_proceso", "esperando_codigo") for f in facturas):
                continue
            if haria is not None:
                haria.append({"accion": "reporte", "reporte": reporte})
                continue
            respuesta = self.pedir("POST", "/trabajos", data={"ruta": "reporte", "reporte": reporte,
                                                              "clave": f"{reporte}:{hoy.isoformat()}"})
            trabajo, estado = respuesta.get("trabajo", ""), respuesta.get("estado")
            self._sql("INSERT INTO acciones (hora, accion, trabajo, clave, resultado) VALUES (?, ?, ?, ?, ?)",
                      ahora.isoformat(timespec="seconds"), "reporte", trabajo, reporte,
                      json.dumps({k: respuesta.get(k) for k in ("trabajo", "estado", "mensaje", "error")},
                                 ensure_ascii=False)[:500])
            acciones.append({"accion": "reporte", "trabajo": trabajo, "ok": bool(trabajo)})
            if estado == "sin_cambios":
                continue
            como = "está listo para revisar" if estado == "por_revisar" else "no se pudo preparar"
            texto = f"El reporte «{reporte}» {como}. {respuesta.get('mensaje') or respuesta.get('error') or ''}".strip()
            if "error" in self.ordenar("notificar", trabajo, texto) and self.avisar_mac is not None:
                self.avisar_mac(texto)

    def _avisar(self, hallazgos, servicio_ok, ahora):
        dia = ahora.date().isoformat()
        nuevos = [h for h in hallazgos if not self._sql("SELECT 1 FROM avisados WHERE clave = ? AND dia = ?",
                                                         h["clave"], dia)]
        if not nuevos:
            return "ya avisado hoy"
        texto = "Supervisor de Finanzas:\n" + "\n".join(f"- {h['texto']}" for h in nuevos)
        if servicio_ok and self.analizar is not None:
            analisis = self.analizar(nuevos)
            if analisis:
                texto += "\n\nLo que analiza el agente:\n" + analisis
        resultado = self.ordenar("notificar", "", texto)
        canal = "correo"
        if "error" in resultado and self.avisar_mac is not None:
            self.avisar_mac(texto)
            canal = "mac"
        for h in nuevos:
            self._sql("INSERT OR IGNORE INTO avisados (clave, dia) VALUES (?, ?)", h["clave"], dia)
        return canal

    # --- Informe -----------------------------------------------------------------------------------

    def informe(self):
        """Lo que responde el agente a «¿cómo va todo hoy?». Solo datos registrados."""
        hoy = self.ahora().date().isoformat()
        ultimo = self._sql("SELECT hora, estado, hallazgos, acciones, correos FROM ciclos ORDER BY id DESC LIMIT 1")
        try:
            respuesta = self.pedir("GET", "/eventos", params={"desde": hoy})
        except Exception:  # noqa: BLE001 - con el servicio apagado se responde con lo que hay guardado
            respuesta = {"error": "El servicio no responde."}
        eventos = respuesta.get("eventos") or []

        def cuantos(tipo, estado=None):
            return sum(1 for e in eventos if e.get("tipo", "error") == tipo and (estado is None or e.get("estado") == estado))
        return {
            "servicio": "no responde" if "error" in respuesta else "responde",
            "ultimo_ciclo": None if not ultimo else {
                "hora": ultimo[0][0], "estado": ultimo[0][1], "hallazgos": json.loads(ultimo[0][2]),
                "acciones": json.loads(ultimo[0][3]), "correos": json.loads(ultimo[0][4])},
            "hoy": {"ciclos": self._sql("SELECT COUNT(*) FROM ciclos WHERE hora LIKE ?", hoy + "%")[0][0],
                    "entradas": cuantos("entrada"), "notificaciones_enviadas": cuantos("notificacion", "enviada"),
                    "notificaciones_fallidas": cuantos("notificacion", "fallida"),
                    "ejecuciones": cuantos("ejecucion"), "errores": cuantos("error"),
                    "acciones": self._sql("SELECT COUNT(*) FROM acciones WHERE accion != 'facturas_intencion' "
                                          "AND hora LIKE ?", hoy + "%")[0][0]},
        }


# --- Armado con el entorno real ----------------------------------------------------------------------

LLAVERO_GMAIL = "finanzas-gmail-lectura"


def _gmail():
    sys.path.insert(0, str(AQUI.parent / "integraciones" / "conectores"))
    import gmail
    return gmail


def _ids_de_gmail():
    etiqueta = os.environ.get("GMAIL_ETIQUETA", "")
    if not etiqueta:
        return None
    gmail = _gmail()
    guardado = gmail.Llavero(servicio=LLAVERO_GMAIL, cuenta="lectura").leer()
    if not guardado:
        return None
    return lambda: gmail.ids_de_etiqueta(guardado, etiqueta)


def _avisar_mac(texto):
    limpio = texto.replace('"', "'").replace("\\", " ")[:240]
    subprocess.run(["osascript", "-e", f'display notification "{limpio}" with title "Finanzas: supervisor"'],
                   capture_output=True)


def _tunel():
    url = os.environ.get("SUPERVISOR_TUNEL_URL", "")
    if not url:
        return None
    import httpx

    def responde():
        try:
            return httpx.get(f"{url}/salud", timeout=10).status_code == 200
        except httpx.HTTPError:
            return False
    return responde


def _analizar_con_el_nucleo(hallazgos):
    """Abre el hilo «Supervisión · fecha» en el servidor del agente y le pide que analice. Si no responde, nada."""
    import uuid

    import httpx
    servidor = os.environ.get("AGENTE_SERVIDOR", "http://127.0.0.1:2024")
    dia = datetime.now().date().isoformat()
    hilo = str(uuid.uuid5(uuid.NAMESPACE_URL, f"supervision:{dia}"))
    pedido = ("El supervisor encontró estos problemas:\n" + "\n".join(f"- {h['texto']}" for h in hallazgos) +
              "\n\nAnaliza la causa probable con tus herramientas (revisar_salud, ver_actividad_n8n, ver_trabajo) y "
              "di qué hacer en pocas líneas. No lances revisiones de millas, no ordenes nada a n8n y no apruebes nada.")
    try:
        with httpx.Client(base_url=servidor, timeout=120) as cliente:
            cliente.post("/threads", json={"thread_id": hilo, "if_exists": "do_nothing",
                                           "metadata": {"titulo": f"Supervisión · {dia}"}})
            salida = cliente.post(f"/threads/{hilo}/runs/wait", json={
                "assistant_id": "finanzas", "config": {"configurable": {"pedido_de": "programa"}},
                "input": {"messages": [{"role": "user", "content": pedido}]}}).json()
        contenido = (salida.get("messages") or [{}])[-1].get("content", "")
        if isinstance(contenido, list):
            contenido = " ".join(p.get("text", "") for p in contenido if isinstance(p, dict))
        return str(contenido)[:1500]
    except (httpx.HTTPError, ValueError):
        return ""


def _agenda(variable):
    agenda = []
    for parte in os.environ.get(variable, "").split(","):
        if "@" in parte:
            nombre, hora = parte.strip().split("@", 1)
            agenda.append((nombre.strip(), int(hora)))
    return tuple(agenda)


def agenda_del_entorno():
    """FACTURAS_AGENDA="adobe:todas@7, otro@9": proveedor o cuenta, y hora del día (0 a 23) de su descarga."""
    return _agenda("FACTURAS_AGENDA")


def reportes_del_entorno():
    """REPORTES_AGENDA="recibos@8": reporte y hora del día en que se prepara. Vacío: apagado."""
    return _agenda("REPORTES_AGENDA")


def lunes_del_entorno():
    """CATEGORIAS_LUNES_HORA="6": la hora del lunes (0 a 23) en que se prepara el lote de categorías. Vacío: apagado."""
    hora = os.environ.get("CATEGORIAS_LUNES_HORA", "").strip()
    return int(hora) if hora else None


def _solo_consulta(pedir):
    """En seco, al servicio solo se le pregunta: cualquier otra petición se rechaza antes de salir."""
    def pedir_sin_cambiar_nada(metodo, ruta, **opciones):
        if metodo != "GET":
            raise RuntimeError(f"En seco no se pide {metodo} {ruta} al servicio.")
        return pedir(metodo, ruta, **opciones)
    return pedir_sin_cambiar_nada


def _sin_ordenes(accion, *_resto, **_opciones):
    raise RuntimeError(f"En seco no se ordena «{accion}» a n8n.")


def desde_el_entorno(en_seco=False):
    from herramientas import conexion, vigilancia
    if en_seco:  # sin Gmail, sin túnel, sin modelo, sin avisos y sin órdenes: no hay con qué actuar
        return Supervisor(
            Path(os.environ.get("SUPERVISION_DB", AQUI / "datos" / "supervision.sqlite")),
            pedir=_solo_consulta(conexion.pedir), ordenar=_sin_ordenes, chrome=vigilancia.chrome_abierto,
            n8n_programado=os.environ.get("N8N_PROGRAMADO") == "1",
            agenda=agenda_del_entorno(), lunes_categorias=lunes_del_entorno(), reportes=reportes_del_entorno())
    return Supervisor(
        Path(os.environ.get("SUPERVISION_DB", AQUI / "datos" / "supervision.sqlite")),
        pedir=conexion.pedir, ordenar=conexion.ordenar, gmail_ids=_ids_de_gmail(),
        avisar_mac=_avisar_mac, analizar=_analizar_con_el_nucleo, chrome=vigilancia.chrome_abierto,
        tunel=_tunel(), n8n_programado=os.environ.get("N8N_PROGRAMADO") == "1",
        agenda=agenda_del_entorno(), lunes_categorias=lunes_del_entorno(), reportes=reportes_del_entorno())


def vigilar(supervisor, cada=900, veces=None, dormir=None):
    """Repite el ciclo cada `cada` segundos. Un ciclo que falla se registra y no detiene la vigilancia."""
    import time
    dormir = dormir or time.sleep
    n = 0
    while veces is None or n < veces:
        try:
            informe = supervisor.ciclo()
            print(json.dumps({"hora": informe["hora"], "estado": informe["estado"],
                              "hallazgos": len(informe["hallazgos"]), "acciones": len(informe["acciones"])},
                             ensure_ascii=False), flush=True)
        except Exception as error:  # noqa: BLE001 - la vigilancia sigue aunque un ciclo falle
            print(json.dumps({"error": f"{type(error).__name__}: {error}"[:300]}, ensure_ascii=False), flush=True)
        n += 1
        if veces is None or n < veces:
            dormir(cada)


def main(argumentos):
    if "--env" in argumentos:
        i = argumentos.index("--env")
        _cargar_env(AQUI / argumentos[i + 1])
        del argumentos[i:i + 2]
    en_seco = "--en-seco" in argumentos
    if en_seco:
        argumentos.remove("--en-seco")
    orden = argumentos[0] if argumentos else "ciclo"
    if en_seco:
        if orden != "ciclo":
            raise SystemExit("--en-seco solo vale con «ciclo».")
        print(json.dumps(desde_el_entorno(en_seco=True).ciclo(en_seco=True), ensure_ascii=False, indent=1))
        return
    if orden == "autorizar-gmail":
        gmail = _gmail()
        permiso = gmail.autorizar(gmail.leer_credencial(Path(argumentos[1]).expanduser()),
                                  lambda u: subprocess.run(["open", u], check=True))
        gmail.Llavero(servicio=LLAVERO_GMAIL, cuenta="lectura").guardar(permiso)
        print("Permiso de solo lectura de Gmail guardado en el Llavero.")
        return
    supervisor = desde_el_entorno()
    if orden == "vigilar":
        vigilar(supervisor, cada=int(os.environ.get("SUPERVISOR_CADA", "900")))
        return
    salida = supervisor.ciclo() if orden == "ciclo" else supervisor.informe()
    print(json.dumps(salida, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
