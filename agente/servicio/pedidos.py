"""Los pedidos de Amazon ya bajados: con qué cargo se unen y qué filas de inventario proponen.

- `ver`: recuentos y estado de cada cargo, sin importes ni nombres de artículos. No anota nada.
- `exportar`: el Excel de trabajo del Project Manager, con importes. No pasa por el modelo.

Es una propuesta: no escribe en el libro, en el inventario ni en el ERP. Sin la exportación de gastos también sirve:
propone las filas y avisa que falta la cuenta contable de cada compra.
"""

from collections import Counter
from datetime import datetime
from pathlib import Path

from cruce_pedidos import MARGEN, confiable, cruzar_pedidos, filas_inventario
from openpyxl import Workbook

from integraciones.cuentas.registro import CORRIDA

from .origen import REAL, marca

PROVEEDOR = "amazon"
VISIBLES = ("tipo", "estado", "motivo", "cargo", "fecha_cargo", "pedido", "candidatos")
DEL_CRUCE = ("tipo", "estado", "pedido", "candidatos", "fecha_cargo", "comercio", "tarjeta", "importe", "moneda", "categoria", "motivo")
DEL_PEDIDO = ("pedido", "fecha", "envio", "articulo", "cantidad", "precio", "moneda", "total_del_pedido", "factura", "validacion", "corrida")
DEL_INVENTARIO = ("clave", "pedido", "comercio", "fecha", "articulo", "cantidad", "costo_unitario", "moneda", "cuenta_contable",
                  "subcategoria", "estado", "ubicacion", "serial", "revisar")
NUMEROS = ("importe", "costo_unitario", "precio", "total_del_pedido")


def _hoja(libro, titulo, columnas, filas, numeros=NUMEROS):
    hoja = libro.create_sheet(titulo)
    hoja.append([c.replace("_", " ").capitalize() for c in columnas])
    for n, fila in enumerate(filas, start=2):
        for m, columna in enumerate(columnas, start=1):
            valor = fila.get(columna)
            if columna in numeros and valor not in (None, ""):
                valor = float(valor)
            celda = hoja.cell(row=n, column=m, value=", ".join(valor) if isinstance(valor, list) else valor)
            if isinstance(celda.value, str):
                celda.data_type = "s"  # un nombre que empiece por «=» es texto, no una fórmula
    hoja.freeze_panes = "A2"


class Pedidos:
    def __init__(self, registro, leer_cargos, carpeta, origen=REAL):
        """`leer_cargos` es None cuando no hay de dónde leer los cargos."""
        self._registro, self._leer_cargos, self._carpeta, self._origen = registro, leer_cargos, Path(carpeta), origen

    def _calcular(self):
        pedidos = self._registro().pedidos(PROVEEDOR)
        cargos = [{**c, "tarjeta": str(c.get("tarjeta") or "")[-4:]} for c in self._leer_cargos()] if self._leer_cargos else []
        cruce = cruzar_pedidos(cargos, pedidos)
        return pedidos, cruce, filas_inventario(pedidos, cruce)

    def _resumen(self, pedidos, cruce, filas):
        return {"pedidos": len(pedidos), "facturas_por_revisar": sum(1 for p in pedidos if not confiable(p)),
                "cargos": dict(sorted(Counter(f["estado"] for f in cruce if f["tipo"] == "cargo").items())),
                "inventario": {"filas": len(filas), "por_revisar": sum(1 for f in filas if f["revisar"])}}

    def ver(self):
        pedidos, cruce, filas = self._calcular()
        if not pedidos:
            return {"estado": "sin_pedidos", "mensaje": "Todavía no se ha bajado ningún pedido de Amazon.", **marca(self._origen)}
        aviso = {} if self._leer_cargos else {"falta": "La exportación de gastos, para unir cada pedido con su cargo y saber su cuenta contable."}
        return {"estado": "listo", "margen_dias": MARGEN, **self._resumen(pedidos, cruce, filas), **aviso,
                "filas": [{c: f.get(c) for c in VISIBLES} for f in cruce], **marca(self._origen)}

    def exportar(self, ahora=None, archivo=None, corridas=None):
        """`archivo`: un nombre fijo, que se reemplaza en cada corrida. Sin él, queda uno por fecha y hora.
        `corridas`: la traza de la descarga, en su propia hoja; con ella el Excel sale aunque no haya pedidos."""
        pedidos, cruce, filas = self._calcular()
        if not pedidos and not corridas:
            return {"estado": "sin_pedidos", **marca(self._origen)}
        self._carpeta.mkdir(parents=True, exist_ok=True)
        libro = Workbook()
        libro.remove(libro.active)
        _hoja(libro, "Pedidos", DEL_PEDIDO, [
            {"pedido": p["pedido"], "fecha": p["fecha"], "envio": a["envio"], "articulo": a["descripcion"], "cantidad": a["cantidad"],
             "precio": a["precio"], "moneda": p["moneda"], "total_del_pedido": p["total"], "factura": p["archivo"], "corrida": p["corrida"],
             "validacion": p["validacion"]} for p in pedidos for a in p["articulos"]])
        _hoja(libro, "Inventario propuesto", DEL_INVENTARIO, filas)
        _hoja(libro, "Cargos y pedidos", DEL_CRUCE, cruce)
        if corridas:
            _hoja(libro, "Corridas", CORRIDA, corridas)
        ruta = self._carpeta / (archivo or f"pedidos-amazon-{(ahora or datetime.now()).strftime('%Y-%m-%d-%H%M')}.xlsx")
        temporal = ruta.with_name(f".{ruta.name}.parcial")
        libro.save(temporal)
        temporal.replace(ruta)
        return {"estado": "listo", "excel": str(ruta), **self._resumen(pedidos, cruce, filas), **marca(self._origen)}
