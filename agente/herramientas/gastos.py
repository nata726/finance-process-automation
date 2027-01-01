"""Los gastos del módulo: el reporte por tarjeta y mes, los recibos pendientes y los comprobantes que llegan por correo."""

import json

from langchain_core.tools import tool

from . import conexion

AVISOS_DE_LECTURA = ("repetidos", "iguales_sin_id", "ids_en_conflicto", "sin_cargo_o_abono")  # filas que alguien debería revisar


@tool
def ver_reporte_gastos(desde: str, hasta: str, exportar: bool = False) -> str:
    """El reporte de los gastos del módulo entre dos fechas (AAAA-MM-DD): por tarjeta y por mes, cuántos gastos hay,
    cuántos tienen o esperan recibo, cuántos tienen o no PO y categoría, y cuántos de los que esperan recibo ya se
    emparejan con una factura bajada. Solo recuentos: sin importes, sin personas y sin nombres de comercios.
    Con `exportar=True` deja el detalle en CSV y Excel en la carpeta del equipo y devuelve las rutas."""
    reporte = conexion.pedir("GET", "/gastos/reporte", params={"desde": desde, "hasta": hasta})
    if reporte.get("estado") != "listo":
        return json.dumps({k: reporte.get(k) for k in ("estado", "mensaje", "archivo", "faltan", "error") if reporte.get(k)},
                          ensure_ascii=False)
    salida = {k: reporte.get(k) for k in ("estado", "archivo", "exportado", "desde", "hasta", "ilegibles",
                                          "columnas_que_faltan", "total", "descartados", "por_revisar", "confirmados_sin_recibo", "otros_estados", "cruce", *AVISOS_DE_LECTURA)
              if k not in AVISOS_DE_LECTURA or reporte.get(k)}
    salida.update({k: reporte[k] for k in ("origen", "practica") if reporte.get(k)})
    salida["por_tarjeta_y_mes"] = [{**c, "tarjeta": f"••{c.get('tarjeta')}" if c.get("tarjeta") else "sin tarjeta"}
                                   for c in reporte.get("por_tarjeta_y_mes") or []]
    salida["comercios_distintos_sin_recibo"] = len(reporte.get("comercios_sin_recibo") or [])
    if exportar:
        archivos = conexion.pedir("POST", "/gastos/reporte/exportar", json={"desde": desde, "hasta": hasta})
        if archivos.get("excel"):
            salida["archivos"] = {"csv": archivos.get("csv"), "excel": archivos["excel"]}
            conexion.abrir_en_finder(archivos["excel"])
        else:
            salida["archivos"] = archivos
    return json.dumps(salida, ensure_ascii=False)


SEGUN_EL_MODULO = ("El recuento dice lo que dice el módulo de gastos, que todavía marca como pendientes recibos que el "
                   "libro del Project Manager ya tiene. Dilo al dar los números.")


@tool
def ver_recibos_pendientes(exportar: bool = False) -> str:
    """Cuántos cargos siguen sin recibo y de cuántos titulares, a la fecha de la exportación del módulo de gastos: la
    primera pregunta del correo del Gerente. Devuelve el total, el reparto por mes, cuántos ya tienen su recibo bajado
    de la cuenta del proveedor y cada titular por su número de fila («Titular 1»): sin nombres, sin importes y sin
    comercios. Los recibos que esperan su cargo van aparte y no suman. `por_revisar` tampoco suma; `aparte` sí está en el
    total y dice cuántos parecen un pago de tarjeta, un interés o un reembolso. Con `exportar=True` deja el Excel de trabajo
    (resumen por titular con nombres, recibos listos para subir y detalle) en la carpeta del equipo y devuelve su ruta."""
    pendientes = conexion.pedir("GET", "/gastos/pendientes")
    if pendientes.get("estado") != "listo":
        return json.dumps({k: pendientes.get(k) for k in ("estado", "mensaje", "archivo", "faltan", "error")
                           if pendientes.get(k)}, ensure_ascii=False)
    salida = {k: pendientes.get(k) for k in ("estado", "archivo", "exportado", "ilegibles", "columnas_que_faltan", "aviso",
                                             "total", "por_mes", "titulares", "sin_titular", "sin_titular_por_tarjeta", "por_revisar",
                                             "aparte", "confirmados_sin_recibo", "otros_estados", "origen",
                                             "practica", *AVISOS_DE_LECTURA)
              if pendientes.get(k) is not None}
    salida["segun_el_modulo"] = SEGUN_EL_MODULO
    if exportar:
        archivo = conexion.pedir("POST", "/gastos/pendientes/exportar")
        if archivo.get("excel"):
            salida["archivo_de_trabajo"] = {"excel": archivo["excel"], "listos_para_subir": archivo.get("listos_para_subir")}
            conexion.abrir_en_finder(archivo["excel"])
        else:
            salida["archivo_de_trabajo"] = archivo
    return json.dumps(salida, ensure_ascii=False)


VISIBLES_COMPROBANTE = ("proveedor", "tipo", "fecha", "referencia", "estado", "motivo")


@tool
def ver_comprobantes(estado: str = "") -> str:
    """Comprobantes de pago y cobro que llegaron por correo (Uber, Lyft, pagos, cobros) y si están en el ERP.
    `estado`: en_erp, falta_en_erp, por_revisar o sin_erp; vacío, todos. Sin importes: para las cifras, el archivo."""
    respuesta = conexion.pedir("GET", "/comprobantes", params={"estado": estado} if estado else None)
    lista = respuesta.get("comprobantes") or []
    resumen = {}
    for c in lista:
        resumen[c.get("estado")] = resumen.get(c.get("estado"), 0) + 1
    return json.dumps({"comprobantes": [{k: c.get(k) for k in VISIBLES_COMPROBANTE} for c in lista],
                       "resumen": resumen, **{k: respuesta[k] for k in ("origen", "aviso") if respuesta.get(k)}},
                      ensure_ascii=False)
