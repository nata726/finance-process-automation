"""T6, millas y puntos: lista los vuelos pagados, dice dónde mirar y sigue los pendientes.

Las reglas son las del modelo (docs/procesos/4-puntos-de-fidelidad/2-modelo.md) y están sin
validar. No entra a ninguna cuenta: la persona mira y anota la evidencia.
"""

from tablas import decisiones_de

RESERVAS = {"cargo_id": "id", "tipo": {"vuelo", "hotel"}, "viajero": None, "titular": None, "recorrido": None,
            "fecha_vuelo": "fecha", "estado": {"vigente", "cancelado_comprador", "cancelado_aerolinea"}}
EVIDENCIA = {"cargo_id": "id", "cuenta": {"empresa", "personal"}, "fecha_consulta": "fecha", "acceso": {"si", "no"},
             "aparece": {"si", "no"}, "puntos": {"si", "no", "no_se_ve"}}
PASAJE, SERVICIO = "Pasajes aéreos", "Servicios de viaje"
ABIERTOS = {"por_revisar", "por_volar", "pendiente_de_acceso", "pendiente_de_acreditacion", "sin_puntos",
            "en_revision", "propuesto"}


def cancelados(reservas, movimientos):
    """Los vuelos que canceló quien los compró, como avisos para T9."""
    por_id = {m["id"]: m for m in movimientos if m["id"]}
    return [{"fuente": "t6", "contenido": "cancelacion_comprador", "fecha": por_id[r["cargo_id"]]["fecha"],
             "cargo_id": r["cargo_id"], "aerolinea": por_id[r["cargo_id"]]["descripcion"],
             "importe_cancelado": -por_id[r["cargo_id"]]["importe"], "devolucion": "desconocida"}
            for r in reservas if r["estado"] == "cancelado_comprador" and r["tipo"] == "vuelo" and r["cargo_id"] in por_id]


def evaluar(movimientos, reservas, evidencia, programas, decisiones, hoy, margen=None, en_t9=frozenset()):
    """`margen` en días; sin él, nunca se dice «sin puntos» (P-T6-M03)."""
    decididos = decisiones_de(decisiones, "t6")

    def una(m):
        d = decididos.get(m["id"], {})
        suyas = [r for r in reservas if r["cargo_id"] == m["id"]]
        miradas = {e["cuenta"]: e for e in sorted((e for e in evidencia if e["cargo_id"] == m["id"]),
                                                  key=lambda e: e["fecha_consulta"])}
        reserva = suyas[0] if len(suyas) == 1 else None
        if d.get("decision") == "cerrar":
            return "cerrado", "decisión", f"lo cerró {d['quien']}: {d['motivo'] or 'sin motivo'}"
        if m["id"] in en_t9 or (reserva and reserva["estado"] == "cancelado_comprador"):
            return "fuera", "R-T6-01", "cancelado: lo sigue vuelos cancelados"
        if len(suyas) > 1:
            return "en_revision", "R-T6-99", "el cargo tiene más de una reserva"
        if reserva is None:
            if m["categoria"] == SERVICIO:
                return "fuera", "R-T6-02", "no es un vuelo"
            if m["categoria"] == PASAJE:
                return "en_revision", "R-T6-05", "es un pasaje sin reserva: faltan viajero, recorrido y fecha"
            return "en_revision", "R-T6-99", "no se sabe si el cargo es un pasaje"
        if reserva["estado"] == "cancelado_aerolinea":
            return "en_revision", "R-T6-01", "lo canceló o cambió la aerolínea: decide Daniel"
        if reserva["tipo"] == "hotel":
            return "fuera", "R-T6-03", "es un hotel"
        if reserva["fecha_vuelo"] >= hoy:
            return "por_volar", "R-T6-04", f"vuela el {reserva['fecha_vuelo']}"
        for e in miradas.values():
            if e["acceso"] == "si" and e["aparece"] == "si":
                if e["puntos"] != "si":
                    return "en_revision", "R-T6-99", "el vuelo aparece, pero sin puntos visibles"
                if d.get("decision") == "confirmar":
                    return "confirmado", "R-T6-21", f"lo confirmó {d['quien']}"
                return "propuesto", "R-T6-21", "el vuelo aparece con puntos: falta que Daniel confirme"
        socio = {reserva["viajero"] == "socio", reserva["titular"] == "socio"}
        if len(socio) > 1:
            return "en_revision", "R-T6-99", "el viajero y el titular de la tarjeta no coinciden"
        if not programas[m["descripcion"]]["cuenta_empresa"]:
            return "en_revision", "R-T6-12", "la cuenta que toca es personal: la mira su titular"
        if True in socio:
            return "en_revision", "R-T6-14", "la cuenta que toca es la personal del socio"
        empresa, personal = miradas.get("empresa"), miradas.get("personal")
        if empresa is None:
            return "por_revisar", "R-T6-15", "falta mirar la cuenta de la empresa"
        if empresa["acceso"] == "no":
            return "pendiente_de_acceso", "R-T6-20", "no se pudo entrar a la cuenta de la empresa"
        dias = (hoy - reserva["fecha_vuelo"]).days
        if margen is None or dias <= margen:
            return "pendiente_de_acreditacion", "R-T6-22", f"todavía no aparece; voló hace {dias} días"
        if personal is None or personal["acceso"] == "no":
            return "en_revision", "R-T6-13", "pasó el margen y falta mirar la cuenta personal"
        return "sin_puntos", "R-T6-23", "pasó el margen y no aparece en ninguna cuenta"

    vuelos = []
    for m in movimientos:
        if m["id"] and m["descripcion"] in programas and m["importe"] < 0:
            estado, regla, motivo = una(m)
            vuelos.append({"id": m["id"], "estado": estado, "regla": regla, "motivo": motivo,
                           "enlace": programas[m["descripcion"]]["enlace"] if estado in
                           ("por_revisar", "pendiente_de_acceso", "pendiente_de_acreditacion") else ""})
    return {"estado": "hecho", "vuelos": vuelos}
