"""Crea el caso ficticio con el formato de Inflight LLC: dos CSV como los de Chase, libro, reservas y avisos.

Las fechas se calculan desde `hoy`, para que el ensayo tenga sentido cualquier día. Todo es inventado.
"""

import csv
import io
import json
import shutil
import sys
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
for carpeta in ("comun", "procesos", "integraciones/conectores"):
    sys.path.insert(0, str(RAIZ / carpeta))

from chase import COLUMNAS, leer_csv  # noqa: E402
from datos_ficticios import crear_politica  # noqa: E402
from libro_llc import AMARILLO, crear_libro_ficticio  # noqa: E402

# Días atrás, tarjeta, descripción, categoría del banco, importe («» = todavía sin importe).
TARJETA = [
    (0, "0303", "CAFE FARO LOCAL 4", "Food & Drink", "-4.00"), (1, "0303", "HOTEL PUERTO FICTICIO", "Travel", ""),
    (2, "0101", "AEROLINEA FARO FICTICIA 881", "Travel", "150.00"), (3, "0303", "CAFE FARO LOCAL 9", "Food & Drink", "-3.25"),
    (3, "0303", "CAFE FARO LOCAL 9", "Food & Drink", "-3.25"), (4, "0101", "APPLE.COM/BILL", "Shopping", "-2.10"),
    (4, "0101", "APPLE.COM/BILL", "Shopping", "-8.88"), (5, "0202", "AEROLINEA BRISA FICTICIA 17", "Travel", "-300.00"),
    (5, "0303", "COMERCIO NUNCA VISTO", "Gifts", "-12.00"), (6, "9999", "PARQUEO METRO FICTICIO", "Travel", "-6.00"),
    (7, "0101", "AEROLINEA FARO FICTICIA 777", "Travel", "-150.00"), (8, "0202", "AEROLINEA FARO FICTICIA 551", "Travel", "-200.00"),
    (9, "0303", "PATINETE FICTICIO", "Travel", "-2.00"),
    (20, "0303", "TARDIO FICTICIO", "Shopping", "-1.75"), (20, "0303", "CAFE FARO LOCAL 1", "Food & Drink", "-3.00"),
]
CORRIENTE = [
    (2, "CREDIT", "FEDWIRE CREDIT CLIENTE FICTICIO", "500.00"), (2, "CREDIT", "FEDWIRE CREDIT CLIENTE FICTICIO", "500.00"),
    (4, "DEBIT", "NOMINA FICTICIA ORIG 11", "-70.00"), (4, "DEBIT", "NOMINA FICTICIA ORIG 11", "-31.00"),
    (6, "DEBIT", "INTUIT FINANCING", "-40.00"), (8, "DEBIT", "ZELLE PAYMENT TO PERSONA UNO", "-25.00"),
    (9, "DEBIT", "INTL WIRE BANCO ANDINO FICTICIO", "-60.00"), (20, "DEBIT", "PAYMENT TO CHASE CARD", "-10.00"),
]
SALDO_ANTERIOR = 1010


def extractos(hoy):
    """Los dos CSV, con lo más reciente arriba."""
    dia = lambda n: f"{hoy - timedelta(days=n):%m/%d/%Y}"

    def texto(cuenta, filas):
        salida = io.StringIO()
        csv.writer(salida, lineterminator="\n").writerows([COLUMNAS[cuenta], *filas])
        return salida.getvalue()
    saldo, corriente = SALDO_ANTERIOR, []
    for n, sentido, descripcion, importe in reversed(CORRIENTE):
        saldo += float(importe)
        corriente.insert(0, [sentido, dia(n), descripcion, importe, "ACH_" + sentido, f"{saldo:.2f}", ""])
    return {"tarjeta": texto("tarjeta", [[t, dia(n), dia(n) if i else "", d, b, "Sale", i, ""] for n, t, d, b, i in TARJETA]),
            "corriente": texto("corriente", corriente)}


def crear_caso(base, hoy, con_extractos=True):
    base, entrada = Path(base), Path(base) / "entrada"
    (entrada / "correos").mkdir(parents=True)
    for nombre in ("reglas.json", "programas.json"):
        shutil.copy(RAIZ / "datos/llc-ficticio" / nombre, entrada / nombre)
    atras = lambda n: (hoy - timedelta(days=n)).isoformat()
    crear_libro_ficticio(entrada / "libro.xlsx", [
        {"cuenta": "tarjeta", "fecha": atras(20), "descripcion": "CAFE FARO LOCAL 1", "importe": -3.00, "J": "6200 Comidas", "L": "Café Faro"},
        {"cuenta": "tarjeta", "fecha": atras(21), "descripcion": "PATINETE FICTICIO", "importe": -1.00, "J": "6000 Viajes",
         "K": "Transporte terrestre", "L": "Patinete", "color": AMARILLO, "po": "ADM-01"},
        {"cuenta": "corriente", "fecha": atras(20), "descripcion": "PAYMENT TO CHASE CARD", "importe": -10.00, "saldo": 1000.00,
         "J": "Credit card payment", "titular": "InF ChK", "tarjeta": "0000"}])
    textos = extractos(hoy)
    ids = {}
    for cuenta, texto in textos.items():
        prueba = base / ".lectura"
        prueba.write_text(texto, encoding="utf-8")
        for f in leer_csv(prueba, cuenta):
            ids.setdefault(f["descripcion"], f["id"])
        prueba.unlink()
        (entrada / f"{cuenta}.csv").write_text(texto if con_extractos else texto.splitlines(keepends=True)[0], encoding="utf-8")
    faro, otro, brisa = ids["AEROLINEA FARO FICTICIA 777"], ids["AEROLINEA FARO FICTICIA 551"], ids["AEROLINEA BRISA FICTICIA 17"]

    def tabla(nombre, *filas):
        (entrada / nombre).write_text("".join(",".join(f) + "\n" for f in filas), encoding="utf-8")
    tabla("reservas.csv", ("cargo_id", "tipo", "viajero", "titular", "recorrido", "fecha_vuelo", "estado"),
          (faro, "vuelo", "miembro-b", "miembro-b", "Ciudad A - Ciudad C", atras(-5), "cancelado_comprador"),
          (otro, "vuelo", "miembro-b", "miembro-b", "Ciudad A - Ciudad B", atras(3), "vigente"),
          (brisa, "vuelo", "miembro-c", "miembro-c", "Ciudad B - Ciudad C", atras(-9), "vigente"))
    tabla("avisos.csv", ("fuente", "contenido", "fecha", "cargo_id", "aerolinea", "importe_cancelado", "devolucion"),
          ("socio", "cancelacion_comprador", atras(3), faro, "AEROLINEA FARO FICTICIA", "150.00", "dinero"))
    tabla("evidencia.csv", ("cargo_id", "cuenta", "fecha_consulta", "acceso", "aparece", "puntos"))
    (base / "erp-ficticio.json").write_text(json.dumps({"ingresos": [], "inventario": [], "gastos": [
        {"referencia": faro, "importe": "-150.00"}, {"referencia": otro, "importe": "-200.00"}]}), encoding="utf-8")
    crear_politica(base / "politica.json", entrada / "reglas.json", vence=atras(-365))
    return base


if __name__ == "__main__":
    destino = Path(sys.argv[1])
    if destino.exists():
        sys.exit(f"{destino} ya existe: usa otra carpeta")
    crear_caso(destino, date.today(), con_extractos="--vacio" not in sys.argv)
    print(f"Caso ficticio creado en {destino}")
