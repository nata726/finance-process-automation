"""Crea la carpeta de entrada del ensayo. Todo es inventado.

El libro se genera con una biblioteca: no sustituye al libro hecho en Excel que
pide la prueba de escritura.
"""

import json
import shutil
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import PatternFill
from t4 import huella

DATOS = Path(__file__).resolve().parent.parent / "datos"


def crear_libro(ruta):
    libro = Workbook()
    hoja = libro.active
    hoja.title = "Movimientos"
    hoja.append(["Id", "Cuenta", "Fecha", "Descripción", "Importe", "Categoría"])
    hoja.append(["M-001", "tarjeta", date(2026, 12, 10), "CAFE FARO FICTICIO", -3.25, "Comidas"])
    hoja.append(["C-001", "corriente", date(2026, 12, 10), "APORTE INICIAL FICTICIO", 100, "Aportes"])
    # Corregida a mano: la regla F-01 diría «Papelería».
    hoja.append(["M-008", "tarjeta", date(2026, 12, 9), "PAPEL LUNA FICTICIO", -7.5, "Regalos"])
    hoja["F4"].fill = PatternFill("solid", fgColor="FFFF00")
    hoja.auto_filter.ref = "A1:F4"
    resumen = libro.create_sheet("Resumen")
    resumen["A1"] = "Total"
    resumen["B1"] = "=SUM(Movimientos!E:E)"
    libro.save(ruta)


def crear_entrada(carpeta, conjunto="evaluacion"):
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    for origen in (DATOS / conjunto).iterdir():
        if origen.name != "esperado.json":
            shutil.copy(origen, carpeta / origen.name)
    crear_libro(carpeta / "libro.xlsx")
    return carpeta


def crear_politica(ruta, ruta_reglas, **cambios):
    """La autorización vive fuera de la carpeta del lote: el proceso solo la lee."""
    politica = {"version": "politica-ficticia-1", "activa": True, "vence": "2026-12-31",
                "reglas": huella(ruta_reglas), "destino": "copia.xlsx", "lotes": "rutina", **cambios}
    Path(ruta).write_text(json.dumps(politica), encoding="utf-8")
    return Path(ruta)


# Un extracto de cuenta corriente de un banco inventado, en el formato de muchos bancos de la región: fecha
# día/mes/año y números con punto de miles y coma decimal. Las fechas van después del corte del libro de prueba.
EXTRACTO_PDF = {
    "inicial": "100,00", "final": "1.081,75",
    "filas": [("11/12/2026", "PAPEL LUNA FICTICIO", "-25,00", "75,00"),
              ("12/12/2026", "ABONO CLIENTE FICTICIO", "1.010,00", "1.085,00"),
              ("13/12/2026", "CAFE FARO FICTICIO", "-3,25", "1.081,75")],
}


def crear_extracto_pdf(ruta=None, filas=None, inicial=None, final=None, banco="BANCO PRUEBA FICTICIO",
                       titulo="Estado de cuenta corriente", moneda="USD", en_blanco=False):
    """Un PDF inventado con texto real (no una imagen), como los que descarga un banco. Devuelve los bytes."""
    from fpdf import FPDF  # solo para pruebas: no es una dependencia del servicio

    pdf = FPDF()
    pdf.add_page()
    if not en_blanco:
        pdf.set_font("Helvetica", size=10)
        renglon = lambda texto: pdf.cell(0, 6, texto, new_x="LMARGIN", new_y="NEXT")
        for linea in (banco, titulo, "Cuenta: ****0000", f"Moneda: {moneda}",
                      f"Saldo inicial: {inicial or EXTRACTO_PDF['inicial']}", "Fecha  Descripción  Importe  Saldo"):
            renglon(linea)
        for fecha, descripcion, importe, saldo in filas or EXTRACTO_PDF["filas"]:
            pdf.cell(28, 6, fecha)
            pdf.cell(82, 6, descripcion)
            pdf.cell(32, 6, importe, align="R")
            pdf.cell(32, 6, saldo, align="R", new_x="LMARGIN", new_y="NEXT")
        renglon(f"Saldo final: {final or EXTRACTO_PDF['final']}")
    contenido = bytes(pdf.output())
    if ruta:
        Path(ruta).write_bytes(contenido)
    return contenido


if __name__ == "__main__":
    base = Path(sys.argv[1])
    if base.exists():
        sys.exit(f"{base} ya existe: usa otra carpeta")
    entrada = crear_entrada(base / "entrada", sys.argv[2] if len(sys.argv) > 2 else "completo")
    crear_politica(base / "politica.json", entrada / "reglas.json")
    print(f"Carpeta ficticia creada en {base}")
