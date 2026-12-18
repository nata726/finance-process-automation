"""Extractos en PDF: del archivo al control de saldos y, solo si cuadra, al mismo camino que un CSV.

    recibir      el PDF que manda n8n por la ruta de movimientos
    ver, listar  lo que ve el agente: estado, banco, control y motivo, sin importes
    partes       el texto en trozos, solo si el banco no tiene reglas fijas (lo pide el núcleo para el modelo)
    transcrito   lo que leyó el modelo: pasa por el mismo lector de números y el mismo control

Un PDF que cuadra se convierte al CSV interno y entra por `Agente.recibir`: la copia de Excel, la aprobación del
Project Manager y la tabla de trabajos son las mismas. Lo que no cuadra queda aquí, con su motivo.
"""

import hashlib
import json
import sqlite3
import threading
import uuid
from collections import Counter
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

from control_saldos import controlar, unir_partes
from pdf_extracto import BANCOS, PdfIlegible, a_csv, desde_modelo, leer, partir, reconocer, texto_pdf

from .rutas import CUENTAS

MONEDAS = ("USD",)  # las de la copia de prueba; otra moneda necesita su regla
MAX_PARTES = 200
MENSAJES = {
    "leyendo": "El PDF se está leyendo.",
    "enviado": "Los saldos cuadran. Los movimientos pasaron a la copia de Excel y siguen su aprobación.",
    "espera_turno": "Los saldos cuadran, pero hay otro archivo esperando aprobación. Cuando se decida, "
                    "se reenvía el PDF o se vuelve a leer con el modelo.",
    "formato_desconocido": "Este banco no tiene reglas fijas. El núcleo puede leerlo con el modelo, con permiso; "
                           "después lo revisa el control de saldos.",
    "control_diferencia": "Los saldos no cuadran. No se escribe en la copia: hay que revisar el extracto.",
    "control_sin_saldo": "El extracto no trae saldos suficientes para comprobarlo. No se escribe en la copia.",
    "control_error": "Hay filas que no se pudieron leer. No se escribe en la copia.",
    "falta_cuenta": "No se sabe si es la tarjeta o la cuenta corriente: mándalo con el campo cuenta.",
    "moneda_no_admitida": "La copia de prueba solo admite dólares (USD).",
    "sin_texto": "El PDF es una imagen escaneada y no trae texto. Hace falta reconocer el texto (OCR), que todavía "
                 "no está.",
    "pdf_ilegible": "El archivo no es un PDF que se pueda abrir, o tiene contraseña.",
}
POR_CONTROL = {"DIFERENCIA": "control_diferencia", "SIN SALDO": "control_sin_saldo", "ERROR": "control_error"}


def _ahora():
    return datetime.now(UTC).isoformat(timespec="seconds")


def _resumen(control):
    """Lo que se cuenta del control: estados y motivo, sin importes."""
    return {"control": control["estado"], "orden": control["orden"], "total": control["total"],
            "filas": dict(Counter(control["filas"])), "motivo": control["motivo"]}


def _espera_al_modelo(fila):
    """Un PDF sin reglas fijas espera al modelo; también si lo transcrito tuvo que esperar a otra copia."""
    estado, banco = fila[4], fila[3]
    return estado == "formato_desconocido" or (estado == "espera_turno" and banco is None)


class ExtractosPdf:
    def __init__(self, base, agente):
        self.base, self.agente = Path(base), agente
        self.carpeta = self.base / "pdfs"
        self.carpeta.mkdir(parents=True, exist_ok=True)
        self._tabla = self.base / "extractos-pdf.sqlite"
        self._cerrojo = threading.RLock()
        self._sql("CREATE TABLE IF NOT EXISTS pdfs (trabajo TEXT PRIMARY KEY, huella TEXT UNIQUE NOT NULL, "
                  "nombre TEXT, cuenta TEXT, banco TEXT, estado TEXT NOT NULL, leido_por TEXT, control TEXT, "
                  "partes TEXT, trabajo_movimientos TEXT, creado TEXT, actualizado TEXT)")

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._tabla)) as c, c:
            return c.execute(consulta, valores).fetchall()

    def _anotar(self, trabajo, **campos):
        campos["actualizado"] = _ahora()
        for clave in ("control", "partes"):
            if clave in campos and campos[clave] is not None:
                campos[clave] = json.dumps(campos[clave], ensure_ascii=False)
        asignar = ", ".join(f"{campo} = ?" for campo in campos)
        self._sql(f"UPDATE pdfs SET {asignar} WHERE trabajo = ?", *campos.values(), trabajo)

    # --- Lo que ve el agente --------------------------------------------------------------------

    def _fila(self, trabajo):
        filas = self._sql("SELECT trabajo, nombre, cuenta, banco, estado, leido_por, control, partes, "
                          "trabajo_movimientos, creado, actualizado FROM pdfs WHERE trabajo = ?", trabajo)
        return filas[0] if filas else None

    def ver(self, trabajo):
        fila = self._fila(trabajo)
        if fila is None:
            return None
        trabajo, nombre, cuenta, banco, estado, leido_por, control, partes, movimientos, creado, actualizado = fila
        return {"trabajo": trabajo, "estado": estado, "mensaje": MENSAJES.get(estado, estado), "archivo": nombre,
                "cuenta": cuenta, "banco": BANCOS[banco]["nombre"] if banco in BANCOS else None,
                "leido_por": leido_por, "control": json.loads(control or "null"),
                "partes": len(json.loads(partes or "[]")), "trabajo_movimientos": movimientos, "repetido": False,
                "creado": creado, "actualizado": actualizado}

    def _sobre(self, trabajo):
        visto = self.ver(trabajo)
        return {"trabajo": trabajo, "banco": visto["banco"], "leido_por": visto["leido_por"],
                "partes": visto["partes"], **(visto["control"] or {})}

    def _respuesta(self, trabajo):
        return {**self.ver(trabajo), "extracto_pdf": self._sobre(trabajo)}

    def listar(self, estado=None, limite=20):
        if estado:
            filas = self._sql("SELECT trabajo FROM pdfs WHERE estado = ? ORDER BY rowid DESC LIMIT ?", estado, limite)
        else:
            filas = self._sql("SELECT trabajo FROM pdfs ORDER BY rowid DESC LIMIT ?", limite)
        return [self.ver(trabajo) for (trabajo,) in filas]

    # --- Lo que pide n8n ----------------------------------------------------------------------

    def recibir(self, contenido, nombre, cuenta=None):
        with self._cerrojo:
            huella = hashlib.sha256(contenido).hexdigest()
            previo = self._sql("SELECT trabajo, estado, trabajo_movimientos FROM pdfs WHERE huella = ?", huella)
            if previo and previo[0][1] != "espera_turno":
                return self._repetido(*previo[0])
            if previo:
                trabajo = previo[0][0]
            else:
                trabajo = "p-" + uuid.uuid4().hex[:12]
                (self.carpeta / f"{trabajo}.pdf").write_bytes(contenido)
                self._sql("INSERT INTO pdfs (trabajo, huella, nombre, cuenta, estado, creado, actualizado) "
                          "VALUES (?, ?, ?, ?, 'leyendo', ?, ?)", trabajo, huella, nombre, cuenta, _ahora(), _ahora())
            try:
                texto = "\n".join(texto_pdf(contenido))
            except PdfIlegible as error:
                self._anotar(trabajo, estado="pdf_ilegible", control={"motivo": str(error)})
                return self._respuesta(trabajo)
            if not texto.strip():
                self._anotar(trabajo, estado="sin_texto")
                return self._respuesta(trabajo)
            banco = reconocer(texto)
            if banco is None:
                self._anotar(trabajo, estado="formato_desconocido", partes=partir(texto))
                return self._respuesta(trabajo)
            extracto = leer(banco, texto)
            self._anotar(trabajo, banco=banco)
            return self._controlar(trabajo, extracto, cuenta or extracto.get("cuenta"), "reglas")

    def _repetido(self, trabajo, estado, trabajo_movimientos):
        mensaje = "Este PDF ya se había recibido. No se procesa otra vez."
        if estado == "enviado" and trabajo_movimientos:
            movimientos = self.agente.ver(trabajo_movimientos)
            if movimientos:
                return {**movimientos, "repetido": True, "mensaje": mensaje, "extracto_pdf": self._sobre(trabajo)}
        return {**self._respuesta(trabajo), "repetido": True, "mensaje": mensaje}

    def _controlar(self, trabajo, extracto, cuenta, leido_por):
        """El mismo control para lo leído con reglas y para lo transcrito por el modelo."""
        nombre = self._fila(trabajo)[1]
        if cuenta not in CUENTAS:
            self._anotar(trabajo, estado="falta_cuenta", leido_por=leido_por)
            return self._respuesta(trabajo)
        control = controlar(extracto["movimientos"], extracto.get("saldo_inicial"), extracto.get("saldo_final"),
                            deuda=cuenta == "tarjeta")
        campos = {"cuenta": cuenta, "leido_por": leido_por, "control": _resumen(control)}
        if control["estado"] != "OK":
            self._anotar(trabajo, estado=POR_CONTROL[control["estado"]], **campos)
            return self._respuesta(trabajo)
        if extracto.get("moneda") not in MONEDAS:
            self._anotar(trabajo, estado="moneda_no_admitida", **campos)
            return self._respuesta(trabajo)
        contenido = a_csv(control["movimientos"], cuenta, extracto["moneda"], extracto.get("saldo_inicial"))
        respuesta = self.agente.recibir(contenido, nombre, cuenta)
        estado = "espera_turno" if respuesta.get("estado") == "espera_turno" else "enviado"
        self._anotar(trabajo, estado=estado, trabajo_movimientos=respuesta.get("trabajo"), **campos)
        return {**respuesta, "extracto_pdf": self._sobre(trabajo)}

    # --- Lo que pide el núcleo cuando el banco no tiene reglas ------------------------------

    def partes(self, trabajo):
        fila = self._fila(trabajo)
        if fila is None:
            return 404, {"error": "no existe ese trabajo"}
        if not _espera_al_modelo(fila):
            return 409, {"error": "este PDF no está esperando que lo lea el modelo", "estado": fila[4]}
        return 200, {"trabajo": trabajo, "partes": json.loads(fila[7] or "[]")}

    def transcrito(self, trabajo, datos):
        """Recibe lo que transcribió el modelo, trozo por trozo, y lo pasa por el mismo control."""
        with self._cerrojo:
            fila = self._fila(trabajo)
            if fila is None:
                return 404, {"error": "no existe ese trabajo"}
            if not _espera_al_modelo(fila):
                return 409, {"error": "este PDF no está esperando que lo lea el modelo", "estado": fila[4]}
            crudas = datos.get("partes") if isinstance(datos, dict) else None
            if not isinstance(crudas, list) or not crudas or len(crudas) > MAX_PARTES \
                    or not all(isinstance(p, dict) for p in crudas):
                return 422, {"error": f"se esperan las partes transcritas: una lista de 1 a {MAX_PARTES} objetos"}
            partes = [desde_modelo(p) for p in crudas]
            extracto = unir_partes(partes)
            pedida = datos.get("cuenta") if datos.get("cuenta") in CUENTAS else None
            cuenta = fila[2] or pedida or next((p["cuenta"] for p in partes if p["cuenta"]), None)
            return 200, self._controlar(trabajo, extracto, cuenta, "modelo")
