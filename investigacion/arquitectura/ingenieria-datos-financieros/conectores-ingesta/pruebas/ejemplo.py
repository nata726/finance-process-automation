"""Prueba local con fuentes inventadas. Emite dos cargas JSON por salida estándar."""
import json
import sys
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

aqui = Path(__file__).resolve()
repo = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else aqui.parents[5]
sys.path[:0] = [str(aqui.parents[1])] + [str(repo / "agente" / p) for p in (
    "comun", "procesos", "integraciones", "integraciones/portales", "integraciones/conectores", "integraciones/puntos", ".")]

import openpyxl
from servicio.cruce import Cruce
from servicio.decisiones import Decisiones
from integraciones.cuentas.registro import Registro
from integraciones.conectores.quickbooks_api import QuickBooks
from adaptadores import (paginas_erp, leer_erp, pendientes_erp, leer_excel, evidencia_adobe,
                         mayor_qb, leer_qb, unidades)


class ContabilidadFicticia(QuickBooks):
    def __init__(self):
        pass

    def _leer(self, ruta, **kw):
        if ruta == "query":
            return {"QueryResponse": {"Account": [
                {"Id": "1", "Name": "Uncategorized Expense", "AccountType": "Expense"}]}}
        if ruta == "reports/GeneralLedger":
            return {"Header": {}, "Rows": {"Row": [{"Header": {"ColData": [{"id": "1"}]},
                    "Rows": {"Row": [{"ColData": [{"value": "2026-11-15"}]}]}}]}}
        raise AssertionError(ruta)


def comprobar_error(motivo, fn, *args):
    try:
        fn(*args)
    except ValueError as error:
        assert str(error) == motivo, error
    else:
        raise AssertionError(motivo)


def construir(tmp):
    dia = "2026-11-24"
    comercio = "ADOBE *000"
    persona = "Persona Uno"
    pagina = dict(org="ORG-A", total=1, expenses=[dict(
        expense_id="E1", date=dia, amount="10.70", currency="USD", status="pending_receipt",
        merchant=comercio, card_last4="1111", holder_name=persona)])
    comprobar_error("AMBITO_ERP", paginas_erp, [pagina], "ORG-B")
    comprobar_error("PAGINACION_ERP", leer_erp, [dict(pagina, total=2)], "ORG-A", "A")
    comprobar_error("ESCALA", unidades, "10.701", 2)
    lectura = leer_erp([pagina, pagina], "ORG-A", "A")
    assert len(lectura["gastos"]) == 1
    ref = dict(terminacion="1111", fecha_origen=dia, sentido="cargo", prueba_sentido="S1",
               origen="E1", evidencia="REF-E", tx="T1", titular="H1", tarjeta="C1")
    erp = pendientes_erp(lectura, {"E1": ref}, "A", "USD", 2)
    assert pendientes_erp(lectura, {"E1": dict(ref, prueba_sentido=None)},
                          "A", "USD", 2)[0]["direction"] == "desconocido"
    libro = openpyxl.Workbook()
    libro.active.append(["Titular", "Fecha", "Importe", "Comercio", "Tarjeta"])
    libro.active.append([persona, dia, "10.70", comercio, "1111"])
    ruta = tmp / "demo.xlsx"
    libro.save(ruta)
    linea = dict(ref, origen="D1", evidencia="REF-D", titular_origen=persona,
                 comercio=comercio, minor_control=1070)
    daniel = leer_excel(ruta, [linea], 2)
    comprobar_error("REFERENCIA_EXCEL", leer_excel, ruta, [dict(linea, minor_control=1)], 2)
    registro = Registro(tmp / "registro.sqlite")
    registro.guardar("adobe", "demo", "c-901", dict(numero="901", fecha=date(2026, 11, 23),
                     moneda="USD", total="10.70"), "f.pdf")
    cruce = Cruce(lambda: registro, lambda: lectura["gastos"], tmp / "cruce",
                  Decisiones(tmp / "dec.sqlite"))
    cruce.confirmar("adobe", cruce.ver("adobe")["huella"], "DEMO")
    filas = cruce.filas("adobe")
    vinculo = dict(cuenta="demo", numero="901", verificada=True, relacion="V1", cargo="E1",
                   version_pareja=filas[0]["pareja"], tx="T1", factura="F1", evidencia="REF-F")
    facturas = registro.para_cruce("adobe")
    adobe = evidencia_adobe(facturas, filas, {"c-901": vinculo}, "USD", 2)
    assert adobe[0]["tx"] == "T1"
    assert evidencia_adobe(facturas, [], {"c-901": vinculo}, "USD", 2)[0]["tx"] is None
    qb = ContabilidadFicticia()
    cuentas = qb.cuentas()
    informe = qb.sin_categorizar("2026-11-01", "2026-11-30", cuentas)
    comprobar_error("SIN_CANDIDATAS_O_NOMBRE_AMBIGUO", mayor_qb,
                    cuentas + [dict(cuentas[0], id="2")], informe)
    contable = leer_qb(qb, "2026-11-01", "2026-11-30")
    assert contable["total"] == 1
    comun = dict(version="v1", environment="demo", company="A")
    hora = "2026-12-01T00:00:00Z"

    def lote(nombre, filas, total):
        return dict(company="A", currency="USD", ref=nombre, observed=hora, complete=True,
                    expected=1, expected_minor=total, rows=filas)

    p1 = dict(comun, batch="P1-1", org="ORG-A", currency="USD", scale=2, revision=1,
              start="2026-11-01", end="2026-11-30", cutoff=hora, lots=dict(
                  ERP=lote("L1", erp, 1070), DANIEL=lote("L2", daniel, 1070),
                  ADOBE=lote("L3", adobe, None)))
    return dict(p1=p1, qb=dict(comun, batch="QB-1", realm="REALM-A", observed=hora,
                               evidence="REF-QB", **contable))


if __name__ == "__main__":
    with TemporaryDirectory() as carpeta:
        print(json.dumps(construir(Path(carpeta))))
