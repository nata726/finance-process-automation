"""Comprueba que una factura leída sea coherente antes de confiar en ella. Sin modelo; todo con Decimal.

- el neto más los impuestos da el total;
- cada línea suma su total, y cantidad por precio (menos el descuento) da su valor;
- las líneas suman el neto y el total;
- si viene por envíos, los artículos suman cada envío y los envíos suman el total;
- el periodo no está al revés y no faltan el número, la fecha, la moneda ni el total.

Si algo no cuadra, la factura queda en `requiere_revision` con el motivo, sin importes. Un OCR puede confundir un
dígito; esta comprobación es la que lo detecta.
"""

OBLIGATORIOS = (("numero", "el número de factura"), ("fecha", "la fecha"), ("moneda", "la moneda"), ("total", "el total"))


def validar(factura):
    motivos = [f"Falta {nombre}." for campo, nombre in OBLIGATORIOS if factura.get(campo) in (None, "")]
    desde, hasta = factura.get("desde"), factura.get("hasta")
    if desde and hasta and desde > hasta:
        motivos.append("El periodo de servicio está al revés.")
    total, neto, impuestos = factura.get("total"), factura.get("neto"), factura.get("impuestos")
    lineas = factura.get("lineas") or []
    if total is not None:
        if neto is not None and impuestos is not None and neto + impuestos != total:
            motivos.append("El neto más los impuestos no da el total.")
        for i, linea in enumerate(lineas, start=1):
            if None in (linea["neto"], linea["impuestos"], linea["total"], linea["cantidad"], linea["precio"]):
                motivos.append(f"La línea {i} tiene un valor que no se pudo leer.")
                continue
            if linea["neto"] + linea["impuestos"] != linea["total"]:
                motivos.append(f"La línea {i} no suma su total.")
            bruto, descuento = linea["cantidad"] * linea["precio"], linea["descuento"] or 0
            if linea["neto"] not in (bruto - descuento, linea["cantidad"] * (linea["precio"] - descuento)):
                motivos.append(f"En la línea {i}, cantidad por precio no da su valor.")
        completas = [linea for linea in lineas if None not in (linea["neto"], linea["total"])]
        if completas and len(completas) == len(lineas):
            if neto is not None and sum(linea["neto"] for linea in completas) != neto:
                motivos.append("Las líneas no suman el neto.")
            if sum(linea["total"] for linea in completas) != total:
                motivos.append("Las líneas no suman el total.")
        for i, envio in enumerate(factura.get("envios") or [], start=1):
            articulos = envio["articulos"]
            if not articulos or None in (envio["subtotal"], envio["neto"], envio["impuestos"], envio["total"],
                                         *(a["precio"] for a in articulos)):
                motivos.append(f"El envío {i} tiene un valor que no se pudo leer.")
                continue
            if sum(a["cantidad"] * a["precio"] for a in articulos) != envio["subtotal"]:
                motivos.append(f"Los artículos del envío {i} no suman su subtotal.")
            if envio["neto"] + envio["impuestos"] != envio["total"]:
                motivos.append(f"El envío {i} no suma su total.")
        if not lineas and neto is None:
            motivos.append("No hay neto ni líneas para comprobar el total.")
    return {"estado": "requiere_revision" if motivos else "consistente", "motivos": motivos}
