"""Muestra un caso: entrada, decisiones contra lo esperado, libro resultante y evidencia."""

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "nucleo"))

from datos_ficticios import DATOS  # noqa: E402
from lote import Lote, Registro, leer_libro  # noqa: E402


def pasos(caso, desde=0):
    """Lo que pidió el conductor, según las respuestas que recibió el modelo simulado."""
    registro = caso / "simulado.jsonl"
    if not registro.exists():
        return []
    lineas = [json.loads(linea) for linea in registro.read_text(encoding="utf-8").splitlines()]
    return [re.findall(r'mcp__t4__(\w+).*?estado[^a-z]+([a-z_]+)', r, re.S)[:1] for r in lineas[-1]["respuestas"]]


def main():
    lector = argparse.ArgumentParser()
    lector.add_argument("caso")
    lector.add_argument("--hoy", type=date.fromisoformat, default=date(2026, 12, 15))
    opciones = lector.parse_args()
    caso = Path(opciones.caso)
    entrada, salida = caso / "entrada", caso / "salida"

    print("\n1. ENTRADA (tarjeta.csv)")
    print((entrada / "tarjeta.csv").read_text(encoding="utf-8").rstrip())

    print("\n2. DECISIÓN POR MOVIMIENTO, frente a lo esperado")
    lotes = Registro(salida / "registro.sqlite").en_estado("entregado", "sin_cambios", "requiere_autorizacion")
    esperado = [tuple(f) for f in json.loads((DATOS / "demo/esperado.json").read_text(encoding="utf-8"))["tarjeta"]]
    primero = next((filas for _, estado, _, _, filas in lotes if estado == "entregado"), lotes[-1][4] if lotes else [])
    coincide = []
    for f in primero:
        obtenido = (f["id"], f["disposicion"], f["categoria"] or f["motivo"])
        coincide.append(obtenido in esperado)
        print(f"  {f['id']}  {f['descripcion'][:32]:<32}  {f['disposicion']:<10} {f['categoria'] or f['motivo']:<22}"
              f" {'como se esperaba' if coincide[-1] else 'NO COINCIDE'}")
    bien = len(primero) == len(esperado) and all(coincide)

    print("\n3. LIBRO RESULTANTE (salida/copia.xlsx)")
    for f in leer_libro(salida / "copia.xlsx"):
        print(f"  {f['id']}  {f['cuenta']:<9} {f['fecha']}  {f['descripcion'][:32]:<32} {f['importe']:>8}")

    print("\n4. VERIFICACIÓN")
    verificacion = Lote(entrada, salida, caso / "politica.json", opciones.hoy).verificar()
    for nombre, pasa in verificacion["comprobaciones"].items():
        print(f"  {'sí' if pasa else 'NO'}  {nombre}")
    print(f"  --  recálculo: {verificacion['recalculo']}")

    print("\n5. LOTES REGISTRADOS")
    for lote in Registro(salida / "registro.sqlite").resumen():
        print(f"  {lote['lote']}  {lote['estado']}")
    correcto = bien and verificacion["estado"] == "verificada"
    print(f"\n{'RESULTADO CORRECTO' if correcto else 'HAY DIFERENCIAS'}")
    return 0 if correcto else 1


if __name__ == "__main__":
    sys.exit(main())
