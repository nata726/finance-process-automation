"""QuickBooks: las categorías por preparar y lo que se ve por su conexión."""

import json

from langchain_core.tools import tool

from . import conexion

VISIBLES_CATEGORIA = ("gasto", "estado", "motivo", "fecha", "tarjeta", "categoria", "cuenta_actual", "cuenta_nueva")
SIGUIENTE_CATEGORIAS = {
    "esperando_aprobacion": "Falta que una persona lo revise y decida aprobar o rechazar. Tú no decides. Di dónde está el "
                            "archivo con el detalle.",
    "sin_cambios": "No hay nada que aprobar: QuickBooks ya coincide con el módulo.",
    "aplicado_con_pendientes": "Di cuántos quedaron pendientes: entran en el lote siguiente.",
}


def _lote_de_categorias(sobre):
    if not sobre.get("trabajo"):
        return {k: sobre.get(k) for k in ("estado", "mensaje", "error", "origen", "aviso") if sobre.get(k)}
    salida = {k: sobre.get(k) for k in ("trabajo", "estado", "mensaje", "desde", "hasta", "resumen", "solo_en_quickbooks",
                                        "aplicados", "pendientes", "detalle", "origen", "aviso") if sobre.get(k) is not None}
    salida["filas"] = [{k: f.get(k) for k in VISIBLES_CATEGORIA if f.get(k) not in (None, "")} for f in sobre.get("filas") or []]
    salida["siguiente"] = SIGUIENTE_CATEGORIAS.get(sobre.get("estado"), "")
    return salida


@tool
def ver_categorias_quickbooks(trabajo: str = "") -> str:
    """El lote semanal que lleva a QuickBooks la categoría de cada gasto del módulo: su estado, cuántos gastos se
    van a cambiar y de qué cuenta a cuál, cuántos quedaron sin tocar y por qué, y dónde está el archivo con el
    detalle. Sin importes ni nombres de comercios. Sin `trabajo`, muestra el lote más reciente."""
    if not trabajo:
        lotes = conexion.pedir("GET", "/trabajos").get("categorias") or []
        if not lotes:
            return json.dumps({"estado": "sin_lotes", "mensaje": "Todavía no se ha preparado ningún lote de categorías."},
                              ensure_ascii=False)
        trabajo = lotes[0]["trabajo"]
    return json.dumps(_lote_de_categorias(conexion.pedir("GET", f"/trabajos/{trabajo}")), ensure_ascii=False)


@tool
def preparar_categorias_quickbooks(desde: str = "", hasta: str = "") -> str:
    """Prepara el lote de categorías para QuickBooks de una semana (fechas AAAA-MM-DD; vacías, la semana anterior).
    Lee el módulo de gastos y QuickBooks, compara las cuentas y deja el lote esperando la aprobación de una persona.
    No escribe nada en QuickBooks."""
    datos = {"ruta": "categorias", **({"desde": desde, "hasta": hasta} if desde and hasta else {})}
    return json.dumps(_lote_de_categorias(conexion.pedir("POST", "/trabajos", data=datos)), ensure_ascii=False)


@tool
def ver_quickbooks() -> str:
    """Lo que la conexión con QuickBooks lee hoy por cada compañía: cuántas cuentas tiene y cuántos movimientos ya
    asentados están en cuentas sin categoría. Solo lee y no trae importes. Hoy lee la compañía de prueba del proveedor,
    no las de Inflight. No es el reporte de los lunes: los pendientes de la bandeja del banco no llegan por aquí."""
    return json.dumps(conexion.pedir("GET", "/quickbooks", plazo=180), ensure_ascii=False)
