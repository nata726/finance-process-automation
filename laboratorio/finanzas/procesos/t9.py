"""T9, vuelos cancelados: abre casos, busca el abono y lleva la lista.

Las reglas son las del modelo (docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md) y están
sin validar. No guarda estado propio: la lista se calcula cada vez desde los avisos, los
movimientos y las decisiones de la persona, así que repetir o cortar no cambia nada.
"""

from tablas import decisiones_de

AVISOS = {"fuente": {"socio", "notificacion", "itinerario", "t6"},
          "contenido": {"cancelacion_comprador", "cancelacion_aerolinea", "reserva", "otro"}, "fecha": "fecha",
          "cargo_id": "id", "aerolinea": None, "importe_cancelado": "importe",
          "devolucion": {"dinero", "credito", "desconocida"}}
ABIERTOS = {"recibido", "pendiente", "por_verificar", "propuesto", "en_revision", "credito", "vencido"}


def evaluar(avisos, movimientos, pendientes_t4, decisiones, hoy, plazo=None, aerolineas=()):
    """`plazo` en días; sin él, nada se declara vencido (U-T9-01)."""
    grupos = {}
    for a in avisos:
        if a["contenido"] != "reserva":  # R-T9-001
            grupos.setdefault(a["cargo_id"], []).append(a)  # R-T9-003: la misma cancelación no abre dos casos
    decididos = decisiones_de(decisiones, "t9")
    por_id = {m["id"]: m for m in movimientos if m["id"]}
    casos = {cargo: {"cargo_id": cargo, "desde": min(a["fecha"] for a in g), "aerolinea": g[0]["aerolinea"],
                     "importes": {a["importe_cancelado"] for a in g}, "contenidos": {a["contenido"] for a in g},
                     "credito": any(a["devolucion"] == "credito" for a in g)} for cargo, g in grupos.items()}

    def abonos(caso, filas):
        return [m for m in filas if m["importe"] is not None and m["importe"] > 0
                and m["descripcion"] == caso["aerolinea"] and m["fecha"] >= caso["desde"]]

    def exactos(caso):
        """Abonos que coinciden con lo cancelado y con el cargo: los tres importes de RC-11."""
        cargo = por_id.get(caso["cargo_id"])
        if len(caso["importes"]) != 1 or cargo is None:
            return []
        cancelado = next(iter(caso["importes"]))
        return [m for m in abonos(caso, movimientos) if m["importe"] == cancelado == -cargo["importe"]]

    iguales = {cargo: [m["id"] for m in exactos(c)] for cargo, c in casos.items()}
    usados = {}
    for cargo in casos:
        d = decididos.get(cargo)
        if d and d["decision"] == "confirmar" and d["referencia"] in iguales[cargo]:
            usados.setdefault(d["referencia"], cargo)  # K-5: un abono cierra un solo caso

    def una(cargo, caso):
        d = decididos.get(cargo)
        if d and d["decision"] == "cerrar":
            return "cerrado", "decisión", f"lo cerró {d['quien']}: {d['motivo'] or 'sin motivo'}", ""
        if d and d["decision"] == "confirmar":
            if usados.get(d["referencia"]) == cargo:
                return "conciliado", "R-T9-104", f"lo confirmó {d['quien']}", d["referencia"]
            if d["referencia"] in usados:
                return "en_revision", "R-T9-101", "ese abono ya cerró otro caso", d["referencia"]
            return "en_revision", "R-T9-199", "la confirmación no corresponde a un abono que coincida", d["referencia"]
        if caso["contenidos"] == {"cancelacion_aerolinea"}:
            return "recibido", "R-T9-002", "la canceló la aerolínea: falta decidir si entra", ""
        if caso["contenidos"] == {"otro"}:
            return "recibido", "R-T9-099", "el aviso no se reconoce", ""
        if len(caso["contenidos"]) > 1 or len(caso["importes"]) > 1:
            return "en_revision", "R-T9-199", "los avisos del mismo vuelo no coinciden", ""
        if caso["credito"]:
            return "credito", "R-T9-102", "se comunicó un crédito para otro viaje, no dinero", ""
        libres = [i for i in iguales[cargo] if i not in usados]
        rivales = {i for otro, ids in iguales.items() if otro != cargo and decididos.get(otro, {}).get("decision") != "cerrar"
                   for i in ids}
        if len(libres) == 1 and libres[0] not in rivales:
            return "propuesto", "R-T9-104", "cargo, cancelación y abono coinciden: falta que Daniel confirme", libres[0]
        if len(libres) == 1:
            return "en_revision", "R-T9-199", "ese abono también coincide con otro caso", libres[0]
        if len(libres) > 1:
            return "en_revision", "R-T9-103", "hay varios abonos posibles y no se elige", ", ".join(libres)
        if iguales[cargo]:
            return "en_revision", "R-T9-101", "el único abono que coincide ya cerró otro caso", iguales[cargo][0]
        otros = [m["id"] or "sin id" for m in abonos(caso, movimientos) if m["id"] not in rivales | set(usados)]
        if otros:
            return "en_revision", "R-T9-103", "hay un abono, pero los tres importes no coinciden", ", ".join(otros)
        if cargo not in por_id:
            return "en_revision", "R-T9-199", "no se encuentra el cargo original", ""
        if abonos(caso, pendientes_t4):
            return "por_verificar", "R-T9-105", "hay un abono que la categorización dejó pendiente", ""
        if max((m["fecha"] for m in movimientos), default=caso["desde"]) < caso["desde"]:
            return "por_verificar", "R-T9-105", "los movimientos no llegan a la fecha de la cancelación", ""
        dias = (hoy - caso["desde"]).days
        if plazo is not None and dias > plazo:
            return "vencido", "R-T9-106", f"pasaron {dias} días sin abono", ""
        return "pendiente", "R-T9-105", f"lleva {dias} días sin abono", ""

    salida = []
    for cargo, caso in casos.items():
        estado, regla, motivo, abono = una(cargo, caso)
        salida.append({"id": cargo, "estado": estado, "regla": regla, "motivo": motivo, "abono": abono,
                       "desde": caso["desde"].isoformat()})
    vistos = {i.strip() for c in salida for i in c["abono"].split(",")}
    senales = [{"regla": "R-T9-201", "id": m["id"] or "sin id", "motivo": "abono de una aerolínea sin caso: quizá nadie avisó"}
               for m in movimientos if m["descripcion"] in aerolineas and m["importe"] > 0 and m["id"] not in vistos]
    return {"estado": "hecho", "casos": salida, "senales": senales}
