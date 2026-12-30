"""Prepara la práctica: su configuración local y una exportación de gastos inventada.

    make configurar-practica MODELO=proveedor:modelo   crea lo que falte; no pisa lo que haya
    make datos-practica CORTE=1                        deja una exportación inventada: 1, 2 o danado

La clave del servicio se genera al azar y no se muestra. Nada de aquí lee configuración ni datos reales.
"""

import csv
import os
import secrets
import sys
from datetime import date
from pathlib import Path

from cuentas.registro import Registro

LAB = Path(__file__).resolve().parent
CARPETA = LAB / "salidas" / "practica"
ENCABEZADOS = ("ID", "Date", "Expense", "Account", "Person", "Category", "PO", "Amount", "Currency", "Status", "Source")
FALTA, TIENE, ESPERA = "Waiting for the receipt", "Matched", "Waiting for charge"
UNO, DOS, TRES = (("Persona Uno", "Banco Prueba 1111"), ("Persona Dos", "Banco Prueba 2222"), ("Persona Tres", "Banco Prueba 3333"))
# (identificador, día, comercio, titular, importe, estado)
CARGOS = (
    ("p-01", "2026-10-06", "HOTEL DE PRUEBA", UNO, "-101.00", FALTA),
    ("p-02", "2026-10-14", "TAXI DE PRUEBA", DOS, "-12.50", FALTA),
    ("p-03", "2026-10-20", "CAFETERIA INVENTADA", DOS, "-8.40", TIENE),
    ("p-04", "2026-11-03", "ADOBE *000", UNO, "-10.70", FALTA),
    ("p-05", "2026-11-09", "PAPELERIA INVENTADA", TRES, "-23.15", FALTA),
    ("p-06", "2026-11-17", "HOTEL DE PRUEBA", TRES, "-140.00", TIENE),
    ("p-07", "2026-11-25", "TAXI DE PRUEBA", UNO, "-9.90", FALTA),
    ("p-08", "2026-12-03", "ADOBE *000", UNO, "-10.80", FALTA),
    ("p-09", "2026-12-07", "SOFTWARE DE PRUEBA", DOS, "-45.00", FALTA),
    ("p-10", "2026-12-11", "CAFETERIA INVENTADA", TRES, "-6.30", TIENE),
    ("p-11", "2026-12-14", "TAXI DE PRUEBA", TRES, "-14.20", ESPERA),
    ("p-12", "2026-12-16", "HOTEL DE PRUEBA", DOS, "-99.00", FALTA),
)
NUEVOS = (("p-13", "2026-12-21", "TAXI DE PRUEBA", UNO, "-11.10", FALTA),
          ("p-14", "2026-12-22", "PAPELERIA INVENTADA", DOS, "-30.00", TIENE))
LLEGARON = ("p-01", "p-02")  # en el segundo corte ya tienen su recibo
FACTURAS = (("2026-11-03", "INV-PRUEBA-1", "10.70"), ("2026-12-03", "INV-PRUEBA-2", "10.80"))


def _escribir(ruta, texto):
    """Crea el archivo solo para la persona dueña del equipo. Si ya existe, lo deja como está."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    try:
        abierto = os.open(ruta, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        print(f"  ya existe   {ruta.name}: no se tocó")
        return
    with os.fdopen(abierto, "w", encoding="utf-8") as archivo:
        archivo.write(texto)
    print(f"  creado      {ruta.name}")


def _variable(modelo):
    proveedor = modelo.partition(":")[0]
    return f"{proveedor.removesuffix('_genai').upper()}_API_KEY" if proveedor else ""


def configurar(modelo="", servicio=LAB / "servicio/.env", asistente=LAB / "cerebro/prueba/.env.prueba"):
    _escribir(servicio, f"# Solo práctica.\nAGENTE_CLAVE={secrets.token_hex(32)}\n")
    texto = (LAB / "cerebro/prueba/ejemplo.env").read_text(encoding="utf-8")
    for marca, valor in (("@MODELO@", modelo), ("@VARIABLE@", _variable(modelo)), ("@CARPETA@", str(CARPETA)),
                         ("@LAB@", str(LAB))):
        texto = texto.replace(marca, valor)
    _escribir(asistente, texto)


def cargos(corte):
    if corte == "danado":  # la exportación se cortó a la mitad
        return CARGOS[:5]
    if corte == "2":
        return tuple((*c[:5], TIENE) if c[0] in LLEGARON else c for c in CARGOS) + NUEVOS
    return CARGOS


def sembrar(corte="1", carpeta=CARPETA):
    carpeta = Path(carpeta)
    (carpeta / "gastos").mkdir(parents=True, exist_ok=True)
    ruta = carpeta / "gastos" / f"corte-{corte}.csv"
    with open(ruta, "w", encoding="utf-8", newline="") as archivo:
        csv.writer(archivo).writerows([ENCABEZADOS, *(
            (ident, dia, comercio, cuenta, persona, "", "", importe, "USD", estado, "Bank charge")
            for ident, dia, comercio, (persona, cuenta), importe, estado in cargos(corte))])
    (carpeta / "facturas").mkdir(exist_ok=True)
    registro = Registro(carpeta / "facturas" / "facturas.sqlite")
    for dia, numero, total in FACTURAS:
        registro.guardar("adobe", "cuenta-de-prueba", numero, {"fecha": date.fromisoformat(dia), "numero": numero,
                                                               "moneda": "USD", "total": total}, f"{numero}.pdf")
    ajustes = carpeta / "puntos" / "datos" / "ajustes.json"  # millas de práctica, sin la carpeta de la cuenta real
    if not ajustes.exists():
        ajustes.parent.mkdir(parents=True, exist_ok=True)
        ajustes.write_text('{"modo": "practica"}\n', encoding="utf-8")
    return ruta


def main(argumentos):
    orden, valor = (argumentos + ["", ""])[:2]
    if orden == "configurar":
        if valor and ":" not in valor:
            raise SystemExit("El modelo va como proveedor:modelo")
        configurar(valor)
        if not valor:
            print("  falta el modelo: escribe AGENTE_MODELO y AGENTE_CLAVE_ENV en cerebro/prueba/.env.prueba, si no están")
    elif orden == "datos" and (valor or "1") in ("1", "2", "danado"):
        print(f"  exportación inventada: {sembrar(valor or '1').relative_to(LAB)}")
    else:
        raise SystemExit("Uso: python practica.py configurar [proveedor:modelo] | datos [1|2|danado]")


if __name__ == "__main__":
    main(sys.argv[1:])
