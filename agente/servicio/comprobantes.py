"""Comprobantes de pago y cobro que llegan por correo (Uber, Lyft, pagos y cobros), comparados con el ERP.

n8n manda el texto del correo, su remitente, su fecha y su id. El servicio extrae, siempre igual y sin modelo,
el proveedor, si es un pago o un cobro, el importe, la moneda y la referencia; lo guarda una sola vez por correo
y lo compara con lo registrado en el ERP (por MCP, de solo lectura):

- `en_erp`: la referencia está en el ERP.
- `por_revisar`: falta el importe, o hay un registro con el mismo importe y otra referencia.
- `falta_en_erp`: no aparece en el ERP.
- `sin_erp`: no se pudo leer el ERP; se compara en la próxima consulta.

El texto del correo no se guarda: solo lo extraído.
"""

import hashlib
import re
import sqlite3
import sys
import threading
from contextlib import closing
from decimal import Decimal, InvalidOperation
from pathlib import Path

from .origen import REAL, SIN_FUENTE, marca

SIN_ERP = "No hay lectura del ERP: el comprobante queda guardado, sin comparar."
PROVEEDORES = {"uber": "uber", "lyft": "lyft"}
IMPORTE = re.compile(r"(?i)\b(?:total(?: charged)?|valor|monto|importe)\b\s*:?\s*(US\$|USD|COP|\$)?\s?(\d[\d.,]*)")
REFERENCIA = re.compile(r"(?i)\b(?:referencia|ref\.|recibo|id del viaje)\s*[:#]?\s*([A-Z0-9][A-Z0-9-]{3,})")
COBRO = re.compile(r"(?i)\b(recibiste|pago recibido|te pagaron|abono)\b")
CAMPOS = ("huella", "mensaje_id", "proveedor", "tipo", "fecha", "importe", "moneda", "referencia", "estado",
          "motivo", "registrado")


def _numero(texto):
    """«23,40», «$18.75», «1,200.00» o «500.000» a un decimal con dos cifras."""
    t = texto.strip().rstrip(".,")
    if "," in t and "." in t:
        decimal = "," if t.rfind(",") > t.rfind(".") else "."
        t = t.replace("." if decimal == "," else ",", "").replace(",", ".")
    elif "," in t:
        t = t.replace(",", ".") if len(t) - t.rfind(",") - 1 == 2 else t.replace(",", "")
    elif t.count(".") >= 1 and len(t) - t.rfind(".") - 1 == 3:
        t = t.replace(".", "")
    try:
        return Decimal(t).quantize(Decimal("0.01"))
    except InvalidOperation:
        return None


def extraer(texto, remitente):
    dominio = (re.search(r"@([\w.-]+)", remitente or "") or re.search(r"([\w-]+\.[\w.]+)", remitente or ""))
    dominio = dominio.group(1).lower() if dominio else ""
    proveedor = next((p for clave, p in PROVEEDORES.items() if clave in dominio),
                     dominio.split(".")[-2] if dominio.count(".") >= 1 else dominio or "desconocido")
    hallado = IMPORTE.search(texto or "")
    importe = _numero(hallado.group(2)) if hallado else None
    simbolo = (hallado.group(1) or "").upper() if hallado else ""
    moneda = "USD" if simbolo in ("US$", "USD", "$") else "COP" if simbolo == "COP" else ""
    referencia = REFERENCIA.search(texto or "")
    return {"proveedor": proveedor, "tipo": "cobro" if COBRO.search(texto or "") else "pago",
            "importe": None if importe is None else str(importe), "moneda": moneda,
            "referencia": referencia.group(1).upper() if referencia else ""}


def comparar(comprobante, erp):
    if comprobante["importe"] is None:
        return "por_revisar", "No se encontró el importe en el correo."
    filas = erp.get("ingresos" if comprobante["tipo"] == "cobro" else "gastos", [])
    if comprobante["referencia"] and any(str(f.get("referencia", "")).upper() == comprobante["referencia"]
                                         for f in filas):
        return "en_erp", ""
    importe = Decimal(comprobante["importe"])
    if any(abs(_numero(str(f.get("importe", ""))) or Decimal(-1)) == importe for f in filas):
        return "por_revisar", "En el ERP hay un registro con el mismo importe y otra referencia."
    return "falta_en_erp", ""


def leer_erp_ficticio(ruta):
    """Lee gastos e ingresos del ERP ficticio con el cliente MCP de solo lectura que ya usa el laboratorio."""
    conectores = str(Path(__file__).resolve().parents[1] / "integraciones" / "conectores")
    if conectores not in sys.path:
        sys.path.insert(0, conectores)
    import mcp_lectura
    servidor = [str(Path(conectores) / "erp_ficticio.py"), str(ruta)]
    permitidas = {"listar_gastos", "listar_ingresos"}
    return {"gastos": mcp_lectura.leer(sys.executable, servidor, "listar_gastos", permitidas),
            "ingresos": mcp_lectura.leer(sys.executable, servidor, "listar_ingresos", permitidas)}


class Comprobantes:
    def __init__(self, base, leer_erp, origen=REAL):
        self.origen = origen
        self._tabla = Path(base) / "comprobantes.sqlite"
        self._tabla.parent.mkdir(parents=True, exist_ok=True)
        self._leer_erp, self._cerrojo = leer_erp, threading.Lock()
        with closing(sqlite3.connect(self._tabla)) as c, c:
            c.execute(f"CREATE TABLE IF NOT EXISTS comprobantes ({', '.join(CAMPOS)}, PRIMARY KEY (huella))")

    def _erp(self):
        try:
            return self._leer_erp()
        except Exception:  # noqa: BLE001 - el ERP caído no impide guardar el comprobante
            return None

    def registrar(self, datos, ahora):
        huella = hashlib.sha256(str(datos.get("mensaje_id") or datos.get("texto") or "").encode()).hexdigest()[:24]
        with closing(sqlite3.connect(self._tabla)) as c:
            previo = c.execute(f"SELECT {', '.join(CAMPOS)} FROM comprobantes WHERE huella = ?", (huella,)).fetchone()
        if previo:
            return {**dict(zip(CAMPOS, previo, strict=True)), "repetido": True}
        fila = {"huella": huella, "mensaje_id": str(datos.get("mensaje_id") or "")[:200],
                "fecha": str(datos.get("fecha") or "")[:40], "registrado": ahora,
                **extraer(str(datos.get("texto") or "")[:20000], str(datos.get("remitente") or ""))}
        erp = self._erp()
        fila["estado"], fila["motivo"] = (("sin_erp", "No se pudo leer el ERP.") if erp is None
                                          else comparar(fila, erp))
        with self._cerrojo, closing(sqlite3.connect(self._tabla)) as c, c:
            c.execute(f"INSERT OR IGNORE INTO comprobantes ({', '.join(CAMPOS)}) VALUES "
                      f"({', '.join('?' * len(CAMPOS))})", [fila[k] for k in CAMPOS])
        return {**fila, "repetido": False}

    def listar(self, estado=None):
        if self.origen == SIN_FUENTE:  # lo que se comparó antes pudo ser contra el ERP inventado: no se afirma
            filas = [] if estado not in (None, "sin_erp") else self._filas()
            return {"comprobantes": [{**f, "estado": "sin_erp", "motivo": SIN_ERP} for f in filas], **marca(self.origen)}
        return {"comprobantes": self._filas(estado), **marca(self.origen)}

    def _filas(self, estado=None):
        consulta = f"SELECT {', '.join(CAMPOS)} FROM comprobantes"
        valores = ()
        if estado:
            consulta, valores = consulta + " WHERE estado = ?", (estado,)
        with closing(sqlite3.connect(self._tabla)) as c:
            filas = c.execute(consulta + " ORDER BY fecha DESC", valores).fetchall()
        return [dict(zip(CAMPOS, f, strict=True)) for f in filas]

