"""En qué orden conviene mirar los pendientes. Reglas fijas y visibles, sin un modelo."""

NIVELES = (
    ("detiene el lote: lo demás depende de esto",
     lambda p: p["id"] in ("el lote", "la lista")),
    ("posible correo falso: conviene mirarlo pronto",
     lambda p: p["estado"] == "cuarentena"),
    ("coincide todo lo que se compara: solo falta confirmar",
     lambda p: p["estado"] == "propuesto"),
    ("hay una diferencia o falta un dato: hay que revisarlo",
     lambda p: not p["quien"].startswith("Nadie")),
    ("solo hay que esperar",
     lambda p: True),
)


def ordenar(pendientes):
    """Devuelve los pendientes del primero al último, con el motivo del puesto."""
    def nivel(p):
        return next(i for i, (_, cumple) in enumerate(NIVELES) if cumple(p))
    return [{"orden": n, **p, "por_que_este_orden": NIVELES[nivel(p)][0]}
            for n, p in enumerate(sorted(pendientes, key=nivel), start=1)]
