"""El conductor más simple: trae el extracto y corre todo, sin agente. Es la referencia.

Contrato para cualquier conductor (Hermes, un flujo propio o una tarea programada):
puede pedir pasos; no recibe rutas, reglas, importes, autorizaciones ni decisiones.
"""

import argparse
import json
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
for carpeta in ("procesos/demo", "integraciones/portales"):
    sys.path.insert(0, str(RAIZ / carpeta))

from finanzas import Caso  # noqa: E402
from navegador import traer_extracto  # noqa: E402

lector = argparse.ArgumentParser()
lector.add_argument("caso")
lector.add_argument("--hoy", type=date.fromisoformat, required=True)
opciones = lector.parse_args()
caso = Caso(opciones.caso, opciones.hoy)
portal = caso.base / "portal.json"
if portal.exists():
    traido = traer_extracto(json.loads(portal.read_text(encoding="utf-8"))["url"], caso.entrada / "tarjeta.csv", caso.salida)
    if traido["estado"] != "descargado":
        sys.exit(f"{traido['estado']}: {traido['motivo']}")
resultado = caso.correr("todo")
print(", ".join(f"{p}: {r['estado']}" for p, r in resultado.items()))
