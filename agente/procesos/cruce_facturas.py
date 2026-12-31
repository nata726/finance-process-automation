"""De qué cuenta del proveedor es cada cargo: cruza los cargos sin recibo con las facturas bajadas. Sin modelo.

El cargo del módulo de gastos trae el comercio, la fecha, la tarjeta y el valor, pero no la cuenta del proveedor.
La factura trae la cuenta, la fecha y el total, pero no la tarjeta. Se emparejan por valor, moneda y fecha: el cargo
cae el día de la factura o pocos días después (`margen_dias`). Cada cuenta cobra en su propio día del mes,
y eso es lo que las distingue.

Lo que no es claro no se adivina:
- `emparejado`: una sola factura posible para ese cargo, y ese cargo es el único que la pide. Es una propuesta hasta
  que una persona la confirma (`confirmado`).
- `ambiguo`: varias facturas posibles, o varios cargos iguales para una factura. Decide una persona.
- `sin_factura`: ninguna factura bajada corresponde. Si ya se sabe qué cuenta suele cobrar ese día en esa
  tarjeta, se sugiere.
- `por_revisar`: al cargo le falta el valor, la fecha o la moneda, o su comercio se parece al proveedor sin ser uno de
  sus nombres conocidos.
- `aparte`: es un reembolso, un pago o un interés. Una factura no lo respalda.
- `sin_cargo` (fila de factura): una factura del periodo que ningún cargo pide.

La regla es una propuesta por validar con el Project Manager; parte de la que ya usa su asistente (mismo importe,
misma tarjeta y tres días de margen).
"""

import re
from collections import Counter
from datetime import date

from control_saldos import numero

MARGEN = 3   # días que puede tardar el cargo en aparecer después de la fecha de la factura
ANTES = 1    # el cargo puede figurar un día antes, por diferencia de horario
# Los nombres con que el banco escribe a cada proveedor. Se comparan enteros: «Adobe Brick Supply» es otro comercio.
ALIAS = {"adobe": ("adobe", "adobe inc", "adobe com", "adobe systems", "adobe systems inc", "adobe systems incorporated",
                   "adobe creative cloud", "adobe acrobat pro")}
APARTE = {"reembolso": "Es un reembolso", "pago_tarjeta": "Es un pago de la tarjeta", "interes": "Es un interés"}


def _valor(importe):
    leido = numero(importe)
    return None if leido is None else abs(leido)


def _nombre(comercio):
    """El nombre del comercio sin lo que añade el banco: lo que sigue a un «*», un «#» o un número."""
    return " ".join(re.sub(r"[^\w\s]", " ", re.split(r"[*#\d]", str(comercio or "").lower(), maxsplit=1)[0]).split())


def _dia(fecha):
    try:
        return date.fromisoformat(str(fecha)[:10])
    except ValueError:
        return None


def _fila_de_cargo(cargo, estado, motivo="", factura=None, candidatas=(), sugerida=None):
    factura = factura or {}
    return {"tipo": "cargo", "estado": estado, "motivo": motivo, "cargo": cargo.get("id"),
            "fecha_cargo": str(cargo.get("fecha") or "")[:10], "comercio": cargo.get("comercio"),
            "tarjeta": str(cargo.get("tarjeta") or ""), "importe": cargo.get("importe"), "moneda": cargo.get("moneda"),
            "cuenta": factura.get("cuenta"), "numero": factura.get("numero"),
            "fecha_factura": factura.get("fecha"), "enlace": factura.get("enlace"), "clave": factura.get("clave"),
            "confirmado": False,
            "candidatas": [{"cuenta": f.get("cuenta"), "numero": f.get("numero"), "fecha": f.get("fecha")}
                           for f in candidatas],
            "cuenta_sugerida": sugerida}


def _sugerir(cargo, dia, conocidas, margen_dias):
    """La cuenta que suele cobrar cerca de ese día del mes en esa tarjeta, si es una sola."""
    def cerca(otro):
        distancia = abs(dia.day - int(otro))
        return min(distancia, 31 - distancia) <= margen_dias
    posibles = {k["cuenta"] for k in conocidas if str(k.get("tarjeta")) == str(cargo.get("tarjeta")) and cerca(k["dia"])}
    return posibles.pop() if len(posibles) == 1 else None


def cruzar(proveedor, cargos, facturas, margen_dias=MARGEN, conocidas=(), rechazadas=()):
    """`rechazadas`: parejas (cargo, clave de la factura) que una persona descartó. No se vuelven a proponer."""
    alias, rechazadas = ALIAS.get(proveedor, (proveedor,)), set(rechazadas)
    propios = [c for c in cargos if proveedor in str(c.get("comercio") or "").lower() or _nombre(c.get("comercio")) in alias]
    fijas = {f["cargo"]: f for f in facturas if f.get("cargo")}
    libres = [f for f in facturas if not f.get("cargo")]

    posibles, filas = {}, {}
    for cargo in propios:
        valor, dia = _valor(cargo.get("importe")), _dia(cargo.get("fecha"))
        if cargo.get("id") in fijas:
            filas[cargo["id"]] = _fila_de_cargo(cargo, "emparejado", "Ya estaba emparejado.", fijas[cargo["id"]])
            filas[cargo["id"]]["confirmado"] = True
        elif cargo.get("tipo") in APARTE:
            filas[cargo.get("id")] = _fila_de_cargo(cargo, "aparte", f"{APARTE[cargo['tipo']]}: no se empareja con una factura.")
        elif _nombre(cargo.get("comercio")) not in alias:
            filas[cargo.get("id")] = _fila_de_cargo(cargo, "por_revisar", "El comercio se parece al proveedor, pero no es uno "
                                                    "de sus nombres conocidos.")
        elif valor is None or dia is None:
            filas[cargo.get("id")] = _fila_de_cargo(cargo, "por_revisar", "Al cargo le falta el valor o la fecha.")
        else:
            posibles[cargo["id"]] = [
                f for f in libres
                if numero(f.get("total")) == valor and cargo.get("moneda") in (None, "", f.get("moneda"))
                and (cargo["id"], f["clave"]) not in rechazadas
                and _dia(f.get("fecha")) is not None and -ANTES <= (dia - _dia(f.get("fecha"))).days <= margen_dias]

    pedidas = Counter(f["clave"] for lista in posibles.values() for f in lista)
    for cargo in propios:
        if cargo.get("id") not in posibles:
            continue
        lista, dia = posibles[cargo["id"]], _dia(cargo.get("fecha"))
        if not lista:
            sugerida = _sugerir(cargo, dia, conocidas, margen_dias)
            motivo = ("Ninguna factura bajada corresponde. Por su tarjeta y su día de cobro parece de la cuenta "
                      "sugerida: falta bajar su factura." if sugerida else
                      "Ninguna factura bajada corresponde: falta bajar otra cuenta o el recibo llega por otra vía.")
            fila = _fila_de_cargo(cargo, "sin_factura", motivo, sugerida=sugerida)
        elif not cargo.get("moneda"):
            fila = _fila_de_cargo(cargo, "por_revisar", "El cargo no trae la moneda: el valor y la fecha coinciden, pero no "
                                  "alcanza para emparejarlo.", candidatas=lista)
        elif len(lista) == 1 and pedidas[lista[0]["clave"]] == 1:
            fila = _fila_de_cargo(cargo, "emparejado", "Mismo valor y fecha dentro del margen.", lista[0])
        elif len(lista) == 1:
            fila = _fila_de_cargo(cargo, "ambiguo", "Hay más de un cargo igual para una sola factura.", candidatas=lista)
        else:
            de_la_tarjeta = [f for f in lista if any(k["cuenta"] == f.get("cuenta") and str(k.get("tarjeta")) ==
                                                     str(cargo.get("tarjeta")) for k in conocidas)]
            if len(de_la_tarjeta) == 1 and pedidas[de_la_tarjeta[0]["clave"]] == 1:
                fila = _fila_de_cargo(cargo, "emparejado", "Varias facturas iguales; se eligió la cuenta que ya "
                                      "cobró antes en esta tarjeta.", de_la_tarjeta[0])
            else:
                fila = _fila_de_cargo(cargo, "ambiguo", "Varias facturas tienen el mismo valor y fechas cercanas.",
                                      candidatas=lista)
        filas[cargo["id"]] = fila

    salida = [filas[c.get("id")] for c in propios]
    dias = [d for d in (_dia(c.get("fecha")) for c in propios) if d]
    if dias:
        usadas = {f["clave"] for f in salida if f["clave"]} | set(pedidas)
        inicio = min(dias).toordinal() - margen_dias
        for factura in libres:
            dia = _dia(factura.get("fecha"))
            if factura["clave"] not in usadas and dia and dia.toordinal() >= inicio:
                salida.append({"tipo": "factura", "estado": "sin_cargo", "cargo": None, "clave": factura["clave"],
                               "motivo": "Ningún cargo pendiente la pide: aún no se cobró, es de otra tarjeta o ya "
                                         "tiene recibo.", "cuenta": factura.get("cuenta"),
                               "numero": factura.get("numero"), "fecha_factura": factura.get("fecha"),
                               "enlace": factura.get("enlace"), "importe": factura.get("total"),
                               "moneda": factura.get("moneda")})
    return salida
