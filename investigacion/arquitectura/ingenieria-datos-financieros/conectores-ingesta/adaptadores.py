"""Proyección de salidas autorizadas. No abre conexiones, no aprueba y no escribe en el agente."""
import re
from datetime import date
from tempfile import TemporaryDirectory
from pathlib import Path
from decimal import Decimal, InvalidOperation


def exigir(condicion, codigo):
    if not condicion:
        raise ValueError(codigo)


def unidades(texto, escala):
    exigir(isinstance(texto, str) and re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", texto)
           and type(escala) is int and 0 <= escala <= 4, "FORMATO_IMPORTE")
    try:
        valor = Decimal(texto)
    except InvalidOperation:
        raise ValueError("FORMATO_IMPORTE") from None
    exigir(valor.is_finite() and 0 < valor < Decimal("1e18"), "IMPORTE_NO_POSITIVO")
    exigir(valor.as_tuple().exponent >= -escala, "ESCALA")
    entero = int(valor.scaleb(escala))
    exigir(entero <= 9223372036854775807, "FUERA_DE_RANGO")
    return entero


def paginas_erp(paginas, org):
    """Envoltorio propuesto. El llamador acredita la organización de cada respuesta."""
    salida = []
    for pagina in paginas:
        exigir(pagina["org"] == org and type(pagina["total"]) is int, "AMBITO_ERP")
        filas = []
        for g in pagina["expenses"]:
            exigir(isinstance(g["expense_id"], str) and g["expense_id"].strip(), "ID_ERP")
            exigir(isinstance(g["card_last4"], str) and len(g["card_last4"]) == 4
                   and g["card_last4"].isdigit(), "TARJETA_ERP")
            exigir(isinstance(g["amount"], str) and re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", g["amount"]), "DECIMAL_ERP")
            date.fromisoformat(g["date"])
            filas.append(dict(id=g["expense_id"], fecha=g["date"], importe=g["amount"],
                              moneda=g["currency"], estado=g["status"], comercio=g["merchant"],
                              tarjeta=g["card_last4"], persona=g.get("holder_name") or "",
                              categoria=g.get("category") or "", po=g.get("po_verificado") or "",
                              origen="ERP"))
        salida.append({"total": pagina["total"], "gastos": filas})
    return salida


def leer_erp(paginas, org, empresa):
    """Lee solo la exportación de este intento, sin recoger cortes anteriores."""
    import gastos_csv
    import lectura_erp
    with TemporaryDirectory() as tmp:
        ruta = Path(tmp) / "erp"
        estado = lectura_erp.publicar(paginas_erp(paginas, org), ruta, empresa)
        exigir(estado["estado"] == "listo", "PAGINACION_ERP")
        return gastos_csv.leer(ruta / estado["archivo"])


def movimiento(fila, identidad, escala):
    # El maestro y la correspondencia de casos se resuelven antes de este paso.
    exigir(fila["tarjeta"] and fila["tarjeta"] == identidad["terminacion"], "TARJETA")
    exigir(fila["fecha"] == identidad["fecha_origen"], "FECHA_ORIGEN")
    prueba = identidad.get("prueba_sentido")
    direccion = identidad["sentido"] if isinstance(prueba, str) and prueba.strip() else "desconocido"
    exigir(direccion in ("cargo", "abono", "desconocido"), "SENTIDO")
    return dict(origin=identidad["origen"], evidence=identidad["evidencia"], tx=identidad["tx"],
                holder=identidad["titular"], card=identidad["tarjeta"], day=fila["fecha"],
                minor=unidades(fila["importe"], escala), direction=direccion)


def pendientes_erp(lectura, identidades, empresa, moneda, escala):
    from gastos_csv import falta_declarar
    exigir(not falta_declarar(lectura) and not lectura["ilegibles"] and not lectura["ids_en_conflicto"]
           and not lectura["faltan"] and not lectura["repetidos"], "LECTURA_ERP")
    salida = []
    for g in lectura["gastos"]:
        exigir(g["compania"] == empresa, "EMPRESA_ERP")
        exigir(g["recibo"] != "otro" or bool(g["trato"]), "ESTADO_DESCONOCIDO")
        if g["recibo"] != "falta":
            continue
        exigir(g["estado"] == "pending_receipt" and g["tipo"] == "cargo", "REVISAR_PENDIENTE")
        exigir(g["moneda"] == moneda, "MONEDA_ERP")
        identidad = identidades[g["id"]]
        exigir(identidad["origen"] == g["id"], "ORIGEN_ERP")
        salida.append(movimiento(g, identidad, escala))
    return sorted(salida, key=lambda x: x["origin"])


def leer_excel(ruta, referencias, escala):
    from comparar_reporte import leer_reporte
    try:
        reporte = leer_reporte(ruta)
    except SystemExit:
        raise ValueError("FORMATO_EXCEL") from None
    return pendientes_excel(reporte, referencias, escala)


def pendientes_excel(reporte, referencias, escala):
    """Referencias en el orden de las filas efectivas, verificadas contra el original privado."""
    exigir(reporte["detalle"], "SOLO_TOTALES")
    salida = []
    for fila, ref in zip(reporte["filas"], referencias, strict=True):
        exigir(ref["titular_origen"] == fila["titular"] and ref["comercio"] == fila["comercio"]
               and ref["minor_control"] == unidades(fila["importe"], escala), "REFERENCIA_EXCEL")
        salida.append(movimiento(fila, ref, escala))
    return sorted(salida, key=lambda x: x["origin"])


def evidencia_adobe(facturas, cruces, referencias, moneda, escala):
    """Recibe exclusivamente la selección del periodo. Candidatas sin resolver quedan para Q05."""
    salida = []
    exigir(len(facturas) == len(referencias) and {f["clave"] for f in facturas} == set(referencias),
           "COBERTURA_ADOBE")
    for f in facturas:
        ref = referencias[f["clave"]]
        exigir(f["cuenta"] == ref["cuenta"] and f["numero"] == ref["numero"]
               and f["moneda"] == moneda, "FACTURA_ADOBE")
        pares = [x for x in cruces if x["tipo"] == "cargo" and x.get("clave") == f["clave"]
                 and x["estado"] == "emparejado" and x["confirmado"] is True]
        exigir(len(pares) <= 1, "AMBIGUEDAD_ADOBE")
        tx = relacion = cargo = None
        if pares and ref["verificada"] is True and ref.get("relacion"):
            exigir(pares[0]["cargo"] == f["cargo"] == ref["cargo"]
                   and pares[0]["pareja"] == ref["version_pareja"], "VINCULO_VENCIDO")
            tx, relacion, cargo = ref["tx"], ref["relacion"], ref["cargo"]
        salida.append(dict(origin=ref["factura"], evidence=ref["evidencia"], tx=tx,
                            erp_origin=cargo, relation=relacion, minor=unidades(f["total"], escala)))
    return sorted(salida, key=lambda x: x["origin"])


def leer_qb(cliente, desde, hasta):
    """Recibe un cliente ya autorizado por la aplicación, de una sola compañía."""
    exigir(date.fromisoformat(desde) <= date.fromisoformat(hasta), "PERIODO_QB")
    catalogo = cliente.cuentas()
    exigir(catalogo, "CATALOGO_VACIO")
    informe = cliente.sin_categorizar(desde, hasta, catalogo)
    exigir((informe["desde"], informe["hasta"]) == (desde, hasta), "PERIODO_QB")
    return mayor_qb(catalogo, informe)


def mayor_qb(catalogo, informe):
    from integraciones.conectores.quickbooks_api import SIN_CATEGORIA
    exigir(len({c["id"] for c in catalogo}) == len(catalogo), "ID_QB_REPETIDO")
    cuentas = [c for c in catalogo if SIN_CATEGORIA.match(c["nombre"])]
    exigir(cuentas and len({c["nombre"].strip().casefold() for c in cuentas}) == len(cuentas),
           "SIN_CANDIDATAS_O_NOMBRE_AMBIGUO")
    valores = informe["por_cuenta"]
    exigir(set(valores) == {c["nombre"] for c in cuentas} and informe["pendientes_del_banco"] is None,
           "COBERTURA_QB")
    exigir(all(type(n) is int and n >= 0 for n in valores.values())
           and sum(valores.values()) == informe["total"], "TOTAL_QB")
    return dict(start=informe["desde"], end=informe["hasta"], catalog_size=len(catalogo),
                total=informe["total"], bank_pending=None,
                accounts=sorted([dict(id=c["id"], type=c["tipo"], count=valores[c["nombre"]])
                                 for c in cuentas], key=lambda x: x["id"]))
