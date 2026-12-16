"""Valida las copias sanitizadas de la prueba de Lifemiles."""

import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent


def _filas(nombre):
    with (BASE / nombre).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def test_resumen_coincide_con_el_detalle():
    detalle = _filas("actividad_lifemiles.csv")
    resumen = _filas("resumen_mensual.csv")

    por_mes = {}
    for fila in detalle:
        mes = fila["Mes"]
        acum, red = por_mes.get(mes, (0, 0))
        if fila["Tipo"] == "Acumulación":
            acum += int(fila["Millas"])
        else:
            red += int(fila["Millas"])
        por_mes[mes] = (acum, red)

    cuerpo = {f["Mes"]: (int(f["Acumulaciones"]), int(f["Redenciones"]))
              for f in resumen if f["Mes"] != "TOTAL"}
    for mes, valores in cuerpo.items():
        assert por_mes.get(mes, (0, 0)) == valores

    total = next(f for f in resumen if f["Mes"] == "TOTAL")
    assert int(total["Acumulaciones"]) == sum(v[0] for v in cuerpo.values())
    assert int(total["Redenciones"]) == sum(v[1] for v in cuerpo.values())
    assert int(total["Neto"]) == int(total["Acumulaciones"]) + int(total["Redenciones"])
    assert sum(int(f["Millas"]) for f in detalle) == int(total["Neto"])


def test_datos_sanitizados():
    detalle = _filas("actividad_lifemiles.csv")
    assert len(detalle) == 22
    for fila in detalle:
        ref = fila["Ticket/PNR"]
        if ref and any(ch.isdigit() for ch in ref) and len(ref) >= 8:
            assert ref == "[redactado]"
