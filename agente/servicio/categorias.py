"""El lote semanal de categorías: lleva a QuickBooks la cuenta que cada gasto tiene en el módulo de gastos.

    preparar  lee el módulo y QuickBooks (solo lectura), arma el lote y lo deja en `esperando_aprobacion`.
              No escribe nada. Deja el detalle, con importes, en un archivo para quien aprueba.
    decidir   una persona aprueba o rechaza. Al aprobar se escriben solo las filas `cambiar` de ese lote, una por
              una y con la versión que se leyó. Si un registro cambió entretanto, no se fuerza: queda pendiente.
              Cada cambio se anota con la cuenta anterior, la nueva, quién aprobó y cuándo.

El agente nunca aprueba. Sin accesos reales responde `sin_fuente`; el módulo y el QuickBooks inventados solo se usan en
el modo de práctica (`origen.py`). Lo real entra cuando Tecnología dé los accesos, primero en la empresa de prueba.
"""

import csv
import json
import sqlite3
import sys
import threading
import uuid
from contextlib import closing
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

from openpyxl import Workbook
from sincronizar_categorias import MARGEN, armar_lote

from .origen import REAL, SIN_FUENTE, marca

_CONECTORES = str(Path(__file__).resolve().parents[1] / "integraciones" / "conectores")
if _CONECTORES not in sys.path:
    sys.path.insert(0, _CONECTORES)
from quickbooks import ConflictoDeVersion, QuickBooksFicticio  # noqa: E402

VISIBLES = ("gasto", "estado", "motivo", "fecha", "comercio", "tarjeta", "categoria", "cuenta_actual", "cuenta_nueva", "qb")
DETALLE = ("gasto", "fecha", "comercio", "tarjeta", "importe", "categoria", "estado", "cuenta_actual", "cuenta_nueva",
           "qb", "motivo")
MENSAJES = {
    "esperando_aprobacion": "El lote está listo. Una persona debe aprobarlo o rechazarlo; hasta entonces no se escribe nada.",
    "sin_cambios": "QuickBooks ya tiene las mismas cuentas que el módulo para esos gastos. No hay nada que aprobar.",
    "rechazado": "El lote se rechazó. No se escribió nada en QuickBooks.",
    "aplicado": "Se escribieron en QuickBooks todos los cambios aprobados.",
    "aplicado_con_pendientes": "Se escribió una parte. Algunos registros cambiaron en QuickBooks después de preparar "
                               "el lote y no se forzaron: entran en el lote siguiente.",
    "sin_fuente": "No hay acceso al módulo de gastos ni a QuickBooks. No se armó ningún lote.",
    "sin_datos": "No se pudieron leer los gastos del módulo o de QuickBooks. No se armó ningún lote.",
}


def _ahora():
    return datetime.now(UTC).isoformat(timespec="seconds")


def semana_anterior(hoy):
    """De lunes a domingo, la semana que terminó antes de `hoy`."""
    lunes = hoy - timedelta(days=hoy.weekday() + 7)
    return lunes, lunes + timedelta(days=6)


def leer_categorizados_ficticios(ruta):
    """Los gastos con su categoría, del ERP inventado, por el cliente MCP de solo lectura del laboratorio."""
    import mcp_lectura
    return mcp_lectura.leer(sys.executable, [str(Path(_CONECTORES) / "erp_ficticio.py"), str(ruta)], "listar_gastos",
                            {"listar_gastos"})


def quickbooks_ficticio(base, semilla):
    """Una copia de trabajo del QuickBooks inventado, para que las escrituras no toquen el archivo del repositorio."""
    copia = Path(base) / "quickbooks-ficticio.json"
    return QuickBooksFicticio(copia, None if copia.exists() else json.loads(Path(semilla).read_text(encoding="utf-8")))


class Categorias:
    def __init__(self, base, leer_gastos, quickbooks, carpeta, hoy=date.today, margen_dias=MARGEN, origen=REAL):
        self.origen = origen
        Path(base).mkdir(parents=True, exist_ok=True)
        self._ruta, self._leer_gastos, self._qb = str(Path(base) / "categorias.sqlite"), leer_gastos, quickbooks
        self._carpeta, self._hoy, self._margen, self._cerrojo = Path(carpeta), hoy, margen_dias, threading.RLock()
        self._sql("CREATE TABLE IF NOT EXISTS lotes (trabajo TEXT PRIMARY KEY, desde TEXT, hasta TEXT, estado TEXT, "
                  "huella TEXT, resumen TEXT, filas TEXT, detalle TEXT, solo_qb INTEGER, creado TEXT, actualizado TEXT)")
        self._sql("CREATE TABLE IF NOT EXISTS cambios (trabajo TEXT, qb TEXT, gasto TEXT, anterior TEXT, nueva TEXT, "
                  "resultado TEXT, quien TEXT, hora TEXT)")
        if "origen" not in {c["name"] for c in self._sql("PRAGMA table_info(lotes)")}:
            # Los lotes anteriores a esta columna se armaron todos con datos inventados.
            self._sql("ALTER TABLE lotes ADD COLUMN origen TEXT DEFAULT 'practica'")

    def _sql(self, consulta, *valores):
        with closing(sqlite3.connect(self._ruta)) as c, c:
            c.row_factory = sqlite3.Row
            return c.execute(consulta, valores).fetchall()

    def _sobre(self, fila, completo=True):
        cambios = [dict(c) for c in self._sql("SELECT qb, gasto, anterior, nueva, resultado, quien, hora FROM cambios "
                                              "WHERE trabajo = ? ORDER BY rowid", fila["trabajo"])]
        sobre = {"ruta": "categorias", "trabajo": fila["trabajo"], "estado": fila["estado"],
                 "mensaje": MENSAJES.get(fila["estado"], ""), "desde": fila["desde"], "hasta": fila["hasta"],
                 "huella": fila["huella"], "resumen": json.loads(fila["resumen"]), "solo_en_quickbooks": fila["solo_qb"],
                 "aplicados": sum(1 for c in cambios if c["resultado"] == "aplicado"),
                 "pendientes": sum(1 for c in cambios if c["resultado"] != "aplicado"),
                 "detalle": json.loads(fila["detalle"] or "{}"), "creado": fila["creado"], "actualizado": fila["actualizado"],
                 **marca(fila["origen"])}
        if completo:
            sobre["cambios"] = cambios
            sobre["filas"] = [{k: (f"••{f[k]}" if k == "tarjeta" and f.get(k) else f.get(k)) for k in VISIBLES}
                              for f in json.loads(fila["filas"]) if f["estado"] != "ya_igual"]
        return sobre

    def ver(self, trabajo):
        filas = self._sql("SELECT * FROM lotes WHERE trabajo = ?", trabajo)
        return self._sobre(filas[0]) if filas else None

    def listar(self, estado=None, limite=20):
        filas = self._sql("SELECT * FROM lotes WHERE (? IS NULL OR estado = ?) ORDER BY creado DESC LIMIT ?", estado,
                          estado, limite)
        return [self._sobre(f, completo=False) for f in filas]

    def _exportar(self, trabajo, filas):
        self._carpeta.mkdir(parents=True, exist_ok=True)
        base = self._carpeta / f"categorias-{trabajo}"
        tabla = [[("" if f.get(c) is None else str(f[c]).lstrip("-") if c == "importe" else str(f[c])) for c in DETALLE]
                 for f in filas]
        with open(base.with_suffix(".csv"), "w", encoding="utf-8-sig", newline="") as salida:
            csv.writer(salida).writerows([DETALLE, *tabla])
        libro = Workbook()
        hoja = libro.active
        hoja.title = "Categorías"
        for fila in [list(DETALLE), *tabla]:
            hoja.append(fila)
        libro.save(base.with_suffix(".xlsx"))
        return {"csv": str(base.with_suffix(".csv")), "excel": str(base.with_suffix(".xlsx"))}

    def preparar(self, desde=None, hasta=None):
        if desde is None or hasta is None:
            desde, hasta = semana_anterior(self._hoy())
        if self.origen == SIN_FUENTE:
            return {"ruta": "categorias", "estado": "sin_fuente", "mensaje": MENSAJES["sin_fuente"], **marca(self.origen)}
        with self._cerrojo:
            abierto = self._sql("SELECT * FROM lotes WHERE desde = ? AND hasta = ? AND estado = 'esperando_aprobacion' "
                                "AND origen = ?", desde.isoformat(), hasta.isoformat(), self.origen)
            if abierto:
                return {**self._sobre(abierto[0]), "repetido": True}
            try:
                gastos = [g for g in self._leer_gastos() if desde.isoformat() <= str(g.get("fecha"))[:10] <= hasta.isoformat()]
                margen = timedelta(days=self._margen)
                registros = self._qb.listar_gastos((desde - margen).isoformat(), (hasta + margen).isoformat())
                lote = armar_lote(gastos, registros, self._qb.listar_cuentas(), self._margen)
            except Exception as error:  # noqa: BLE001 - sin datos no se arma lote; se dice y no se inventa
                return {"ruta": "categorias", "estado": "sin_datos",
                        "mensaje": f"{MENSAJES['sin_datos']} ({type(error).__name__})"}
            trabajo, ahora = f"c-{uuid.uuid4().hex[:12]}", _ahora()
            estado = "esperando_aprobacion" if lote["resumen"].get("cambiar") else "sin_cambios"
            detalle = self._exportar(trabajo, lote["filas"])
            self._sql("INSERT INTO lotes VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", trabajo, desde.isoformat(),
                      hasta.isoformat(), estado, lote["huella"], json.dumps(lote["resumen"]),
                      json.dumps(lote["filas"], ensure_ascii=False), json.dumps(detalle), lote["solo_en_quickbooks"],
                      ahora, ahora, self.origen)
            return self.ver(trabajo)

    def decidir(self, trabajo, accion, huella, quien=""):
        if accion not in ("aprobar", "rechazar"):
            return 422, {"error": "la accion es aprobar o rechazar"}
        with self._cerrojo:
            filas = self._sql("SELECT * FROM lotes WHERE trabajo = ?", trabajo)
            if not filas:
                return 404, {"error": "no existe ese lote"}
            lote = filas[0]
            if lote["estado"] != "esperando_aprobacion":
                return 409, {"error": "ese lote ya no espera una decisión", "estado": lote["estado"]}
            if huella != lote["huella"]:
                return 409, {"error": "la huella no es la de este lote: hay que mirarlo otra vez antes de decidir"}
            if accion == "aprobar" and lote["origen"] != self.origen:  # un lote de práctica nunca se escribe en lo real
                return 409, {"error": "ese lote se armó con otra fuente de datos: hay que prepararlo otra vez"}
            estado = "rechazado"
            if accion == "aprobar":
                pendientes = 0
                for fila in (f for f in json.loads(lote["filas"]) if f["estado"] == "cambiar"):
                    try:
                        self._qb.cambiar_cuenta(fila["qb"], fila["version"], fila["cuenta_nueva_id"])
                        resultado = "aplicado"
                    except ConflictoDeVersion:
                        resultado = "cambio_en_quickbooks"
                    except Exception as error:  # noqa: BLE001 - un fallo no detiene el lote ni se reintenta
                        resultado = f"error ({type(error).__name__})"
                    pendientes += resultado != "aplicado"
                    self._sql("INSERT INTO cambios VALUES (?, ?, ?, ?, ?, ?, ?, ?)", trabajo, fila["qb"], fila["gasto"],
                              fila["cuenta_actual"], fila["cuenta_nueva"], resultado, str(quien or "")[:80], _ahora())
                estado = "aplicado_con_pendientes" if pendientes else "aplicado"
            self._sql("UPDATE lotes SET estado = ?, actualizado = ? WHERE trabajo = ?", estado, _ahora(), trabajo)
            return 200, self.ver(trabajo)
