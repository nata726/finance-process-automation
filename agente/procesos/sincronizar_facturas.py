"""Del registro central a un solo Excel: qué se extrajo de cada cuenta y el detalle de cada factura.

    registro → controles → Facturas.xlsx (se reemplaza entero, o queda el anterior)

- Una fila por factura. Las que no cuadran van a «Por revisar» y no a «Facturas».
- Antes de publicar se vuelve a leer el archivo: la cantidad y el total por moneda tienen que ser los del registro.
- Si el registro perdió facturas que el Excel anterior tenía, no se reemplaza.

Trae importes: es para personas, no para el modelo. No escribe en el libro del Project Manager.
"""

from collections import Counter
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

from openpyxl import Workbook, load_workbook

from integraciones.cuentas.actividad import (
    DOCUMENTO,
    ESTADO,
    INGRESO,
    PENDIENTE,
    cuentas,
    documentos,
    ingresos,
    pendientes,
)
from integraciones.cuentas.novedades import NOVEDAD, hora_local
from integraciones.cuentas.registro import CORRIDA
from servicio.pedidos import _hoja

DE_CUENTA = ("proveedor", "nombre", "cuenta", "ultima_corrida", "ultimo_resultado", "registradas", "nuevas", "en_drive",
             "pendientes_de_drive", "por_revisar")
DE_FACTURA = ("proveedor", "cuenta", "numero", "fecha", "desde", "hasta", "pedido", "moneda", "neto", "impuestos", "total", "estado", "enlace",
              "archivo", "corrida")
DE_LINEA = ("proveedor", "numero", "fecha", "linea", "envio", "descripcion", "cantidad", "precio", "descuento", "neto", "impuestos", "total", "moneda")
POR_REVISAR = ("proveedor", "cuenta", "numero", "fecha", "moneda", "total", "motivo", "lectura", "enlace", "archivo", "corrida")
DE_ENTREGA = ("cuenta", "mes", "factura", "recibo", "numero", "fecha", "pagado", "tarjeta", "total", "moneda", "motivo", "enlace_factura", "enlace_recibo", "actualizada",
              "corrida_de_la_factura", "corrida_del_recibo")
IMPORTES = ("neto", "impuestos", "total", "cantidad", "precio", "descuento")


HORAS = ("ultima_corrida", "actualizada", "inicio", "fin", "hora")


def _con_hora(filas):
    return [{c: hora_local(v) if c in HORAS else v for c, v in f.items()} for f in filas]


class ControlError(ValueError):
    """El Excel no se publicó. El mensaje no trae importes ni datos de las facturas."""


def _cuentas(facturas, corridas):
    """Una fila por cuenta, también las que nunca terminaron de entrar. `corridas`: la más reciente primero."""
    de_quien = {c["proveedor"]: c["cuenta"] for c in reversed(corridas) if c["cuenta"]}
    filas = {}
    for f in facturas:
        fila = filas.setdefault((f["proveedor"], f["cuenta"]), Counter())
        fila["registradas"] += 1
        fila["en_drive" if f["enlace"] or f["entrega"] else "pendientes_de_drive"] += 1
        fila["por_revisar"] += f["estado"] == "por revisar"
    ultimas = {}
    for c in corridas:
        proveedor = "amazon" if c["proveedor"] == "practica:amazon" else c["proveedor"].split(":")[0]
        ultimas.setdefault((proveedor, c["cuenta"] or de_quien.get(c["proveedor"]) or c["proveedor"]), c)
    salida = []
    for llave in sorted({*filas, *ultimas}, key=lambda x: (x[0], x[1] or "")):
        cuenta, ultima = filas.get(llave, Counter()), ultimas.get(llave) or {}
        salida.append({"proveedor": llave[0], "cuenta": llave[1], "nombre": ultima.get("proveedor"), "ultima_corrida": ultima.get("inicio"),
                       "ultimo_resultado": ultima.get("estado"), "nuevas": ultima.get("nuevas") or 0,
                       **{c: cuenta[c] for c in ("registradas", "en_drive", "pendientes_de_drive", "por_revisar")}})
    return salida


def por_cuenta(registro):
    return _cuentas(registro.completas(), registro.corridas(limite=500))


def _releer(ruta):
    """Las facturas que de verdad quedaron en un Excel ya escrito."""
    libro = load_workbook(ruta, read_only=True)
    try:
        titulos, *filas = libro["Facturas"].iter_rows(values_only=True)
        return [dict(zip(titulos, f, strict=True)) for f in filas]
    finally:
        libro.close()


def _resumen(filas, proveedor, numero, moneda, total):
    """Quién es cada factura y cuánto suman por moneda."""
    suma = Counter()
    for f in filas:
        suma[f[moneda]] += Decimal(str(f[total] or 0)).quantize(Decimal("0.0001"))
    return Counter((f[proveedor], f[numero]) for f in filas), dict(suma)


def _identidades(ruta):
    libro = load_workbook(ruta, read_only=True)
    try:
        return {(f[0], f[2]) for hoja in ("Facturas", "Por revisar") for f in libro[hoja].iter_rows(min_row=2, values_only=True) if f[2]}
    finally:
        libro.close()


def sincronizar(registro, ruta):
    """Actualiza el Excel con todo lo que hay en el registro. Lanza ControlError, y deja el anterior, si algo no cuadra."""
    ruta = Path(ruta)
    facturas, corridas = registro.completas(), registro.corridas(limite=500)
    buenas = [f for f in facturas if f["estado"] not in ("por revisar", "descargada")]
    revisar = [{**f, "motivo": f["motivo"] or ("Se leyó con OCR." if f["lectura"] not in (None, "texto") else "Falta leer el PDF.")}
               for f in facturas if f["estado"] in ("por revisar", "descargada")]
    for f in buenas:
        f["estado"] = "sincronizada" if f["enlace"] or f["entrega"] else f["estado"]
    esperado = _resumen(buenas, "proveedor", "numero", "moneda", "total")
    if any(veces > 1 for veces in esperado[0].values()):
        raise ControlError("Hay una factura repetida en el registro.")
    if ruta.exists():
        try:
            antes = _identidades(ruta)
        except Exception:  # noqa: BLE001 - dañado o editado: no se pisa sin que alguien lo vea
            raise ControlError("No se pudo leer el Excel anterior. Muévelo a otra carpeta y vuelve a sincronizar.") from None
        if antes - {(f["proveedor"], f["numero"]) for f in facturas}:
            raise ControlError("Al registro le faltan facturas que estaban en el Excel anterior.")
    por_cuenta_ = _cuentas(facturas, corridas)
    libro = Workbook()
    libro.remove(libro.active)
    _hoja(libro, "Cuentas", DE_CUENTA, _con_hora(por_cuenta_))
    entregas = registro.entregas_con_pago()
    if entregas:
        _hoja(libro, "Entrega", DE_ENTREGA, _con_hora(entregas), IMPORTES)
    _hoja(libro, "Facturas", DE_FACTURA, buenas, IMPORTES)
    _hoja(libro, "Detalle", DE_LINEA, [{**{c: f[c] for c in ("numero", "fecha", "moneda")}, **linea} for f in facturas for linea in f["lineas"]],
          IMPORTES)
    _hoja(libro, "Por revisar", POR_REVISAR, revisar, IMPORTES)
    _hoja(libro, "Corridas", CORRIDA, _con_hora(corridas))
    _hoja(libro, "Bitácora", NOVEDAD, _con_hora(registro.novedades(limite=1000)[::-1]))  # lo más nuevo arriba
    # Para Power Query: una tabla por tema, con los mismos nombres siempre. «Corte» dice de cuándo es lo que se ve.
    vistas = (("Estado", ESTADO, cuentas(registro)), ("Ingresos", INGRESO, ingresos(registro)), ("Documentos", DOCUMENTO, documentos(registro)),
              ("Pendientes", PENDIENTE, pendientes(registro)))
    for titulo, columnas, filas in vistas:
        _hoja(libro, titulo, columnas, filas)
    _hoja(libro, "Corte", ("vista", "filas", "corte"), [{"vista": t, "filas": len(f), "corte": hora_local(datetime.now(UTC).isoformat())} for t, _, f in vistas],
          ("filas",))
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = ruta.with_name(f".{ruta.stem}.parcial.xlsx")
    try:
        libro.save(temporal)
        temporal.chmod(0o600)
        if _resumen(_releer(temporal), "Proveedor", "Numero", "Moneda", "Total") != esperado:
            raise ControlError("Lo que quedó en el Excel no coincide con el registro.")
        temporal.replace(ruta)
    finally:
        temporal.unlink(missing_ok=True)
    registro.anotar_sincronizadas((f["proveedor"], f["clave"]) for f in buenas)
    return {"estado": "publicado", "excel": str(ruta), "cuentas": len(por_cuenta_), "facturas": len(buenas), "por_revisar": len(revisar),
            "en_drive": sum(1 for f in facturas if f["enlace"] or f["entrega"])}
