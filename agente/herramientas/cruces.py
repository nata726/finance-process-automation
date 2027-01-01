"""Cada cargo con su factura o su pedido: ver las parejas propuestas, confirmarlas y rechazarlas."""

import json

from langchain_core.tools import tool

from . import conexion

DESDE_EL_CHAT = "desde el chat"  # el chat no sabe quién escribe: solo por dónde llegó la decisión
VISIBLES_CRUCE = ("tipo", "estado", "motivo", "cargo", "fecha_cargo", "comercio", "tarjeta", "cuenta", "numero",
                  "fecha_factura", "enlace", "candidatas", "cuenta_sugerida", "confirmado", "decidido")


@tool
def ver_cruce_facturas(proveedor: str = "adobe", exportar: bool = False) -> str:
    """De qué cuenta del proveedor es cada cargo que espera recibo: cruza los cargos del módulo de gastos con las
    facturas bajadas, por valor y fecha de cobro. Devuelve, sin importes, cada cargo con su estado (`emparejado`,
    `ambiguo`, `sin_factura`, `por_revisar`, `aparte`), la cuenta, el número de factura y el enlace; y las facturas sin
    cargo. `emparejado` sin `confirmado` es una propuesta. La `huella` identifica lo que la persona está viendo: hace
    falta para confirmar o rechazar.
    Con `exportar=True` deja además el CSV y el Excel de trabajo en la carpeta del equipo y devuelve sus rutas."""
    cruce = conexion.pedir("GET", "/cruce", params={"proveedor": proveedor})
    if "filas" not in cruce:
        return json.dumps(cruce, ensure_ascii=False)
    salida = {k: cruce.get(k) for k in ("proveedor", "estado", "mensaje", "margen_dias", "resumen", "huella",
                                       "vinculos_antiguos", "origen", "aviso") if cruce.get(k) is not None}
    salida["filas"] = [{k: f.get(k) for k in VISIBLES_CRUCE if f.get(k) not in (None, [], "")} for f in cruce["filas"]]
    if exportar and cruce.get("estado") == "listo":
        archivos = conexion.pedir("POST", "/cruce/exportar", json={"proveedor": proveedor})
        if archivos.get("excel"):
            salida["archivos"] = {"csv": archivos.get("csv"), "excel": archivos["excel"]}
            conexion.abrir_en_finder(archivos["excel"])
        else:
            salida["archivos"] = archivos
    return json.dumps(salida, ensure_ascii=False)


@tool
def confirmar_cruce_facturas(huella: str, proveedor: str = "adobe") -> str:
    """Da por buenas las parejas que la persona vio: cada factura queda anotada con su cargo y el registro aprende en
    qué tarjeta y qué día cobra cada cuenta, para sugerirla la próxima vez. Solo cuando la persona lo pide después de
    ver el cruce. `huella` es la de ese cruce: lo que cambió o llegó después no se confirma, y la respuesta dice cuánto
    fue. No toca los ambiguos ni el módulo de gastos, y el cargo sigue pendiente hasta que el recibo se suba."""
    return json.dumps(conexion.pedir("POST", "/cruce/confirmar", json={"proveedor": proveedor, "huella": huella, "quien": DESDE_EL_CHAT}),
                      ensure_ascii=False)


@tool
def rechazar_pareja_factura(cargo: str, huella: str, motivo: str, proveedor: str = "adobe") -> str:
    """Descarta una pareja propuesta de cargo y factura, con el motivo en palabras de la persona. No se vuelve a proponer
    mientras no cambie. Solo cuando la persona lo pide después de ver el cruce; `huella` es la de ese cruce."""
    return json.dumps(conexion.pedir("POST", "/cruce/rechazar", json={"proveedor": proveedor, "cargo": cargo, "huella": huella,
                                                              "motivo": motivo, "quien": DESDE_EL_CHAT}), ensure_ascii=False)


@tool
def ver_pedidos_amazon(exportar: bool = False) -> str:
    """Los pedidos de Amazon ya bajados: cuántos hay, con qué cargo se une cada uno (`emparejado`, `ambiguo`, `sin_pedido`,
    `por_revisar`) y cuántas filas de inventario proponen. Sin importes ni nombres de artículos. No entra a la cuenta: para
    traer lo nuevo está `obtener_facturas(proveedor="amazon")`. Con `exportar=True` deja el Excel con una fila por unidad en
    la carpeta del equipo y devuelve su ruta. Es una propuesta: no escribe en el inventario."""
    visto = conexion.pedir("GET", "/pedidos")
    if exportar and visto.get("estado") == "listo":
        archivo = conexion.pedir("POST", "/pedidos/exportar")
        visto["archivo"] = archivo.get("excel") or archivo
        if archivo.get("excel"):
            conexion.abrir_en_finder(archivo["excel"])
    return json.dumps(visto, ensure_ascii=False)
