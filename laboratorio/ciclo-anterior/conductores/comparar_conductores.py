"""Cinco casos iguales con Hermes y con LangGraph, sobre el mismo núcleo y los mismos datos ficticios.

    comparar_conductores.py SALIDA PYTHON_CON_LANGGRAPH [--veces 3] [--solo hermes|langgraph]

Nadie inicia los ciclos: cada conductor despierta una vez por minuto. Deja `resultados.json`.
"""

import argparse
import json
import os
import signal
import subprocess
import sys
import time
from collections import Counter
from datetime import date
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
# Las piezas comunes viven en agente/. Instalado con instalar-local.sh, todo queda en una sola carpeta.
AGENTE = LAB if (LAB / "procesos").is_dir() else LAB.parents[1] / "agente"
for carpeta in (AGENTE, AGENTE / "comun", AGENTE / "procesos", AGENTE / "procesos/demo", AGENTE / "integraciones/conectores", LAB / "registro"):
    sys.path.insert(0, str(carpeta))

from caso_llc import crear_caso, extractos  # noqa: E402
from comprobar_registro import comprobar  # noqa: E402
from finanzas import Caso  # noqa: E402

lector = argparse.ArgumentParser()
lector.add_argument("salida", type=Path)
lector.add_argument("python")
lector.add_argument("--veces", type=int, default=3)
lector.add_argument("--solo", choices=("hermes", "langgraph"))
op = lector.parse_args()
MOTOR = Path(os.environ.get("HERMES_T4", Path.home() / "hermes-ensayo-t4"))


def preparar(base):
    crear_caso(base, date.today(), con_extractos=False)
    textos = extractos(date.today())
    (base / "entrada/corriente.csv").write_text(textos["corriente"], encoding="utf-8")
    (base / "extracto-por-llegar.csv").write_text(textos["tarjeta"], encoding="utf-8")
    politica = json.loads((LAB / "conductores/politica.json").read_text(encoding="utf-8"))
    politica["modo"], politica["fuentes"]["portal"] = "copia", False
    (base / "politica-ciclo.json").write_text(json.dumps(politica), encoding="utf-8")
    (base / "accesos.json").write_text((AGENTE / "integraciones/conectores/accesos.ejemplo.json").read_text(encoding="utf-8"), encoding="utf-8")


def correo(base, clase):
    subprocess.run([sys.executable, LAB / "conductores/crear_correo.py", base, clase], check=True, stdout=subprocess.DEVNULL)


def buscar(patron):
    return [int(p) for p in subprocess.run(["pgrep", "-f", patron], capture_output=True, text=True).stdout.split()]


class Hermes:
    patron = f"^{MOTOR}/.* gateway run --quiet$"

    def __init__(self, base):
        self.base, self.entorno = base, {**os.environ, "CADA": "* * * * *"}

    def orden(self, cual):
        subprocess.run([LAB / "agente.sh", cual, self.base], env=self.entorno, check=True, capture_output=True)

    def iniciar(self):
        self.orden("iniciar")

    def detener(self):
        self.orden("detener")

    def procesos(self):
        return buscar(self.patron) + buscar(f"ciclo.py {self.base}")


class LangGraph(Hermes):
    def __init__(self, base):
        self.base = base
        self.patron = f"con_langgraph.py {base}"

    def iniciar(self):
        with open(self.base / "langgraph.log", "a") as log:
            subprocess.Popen([op.python, LAB / "conductores/con_langgraph.py", self.base], stdout=log, stderr=log, start_new_session=True)

    def detener(self):
        for pid in buscar(self.patron):
            os.kill(pid, signal.SIGTERM)
        time.sleep(1)

    def procesos(self):
        return buscar(self.patron)


def cierres(base):
    registro = base / "salida/registro"
    return [json.loads((p / "cierre.json").read_text(encoding="utf-8"))
            for p in sorted(registro.iterdir()) if p.is_dir() and p.name[0] != "."] if registro.exists() else []


def esperar(base, antes, limite=200):
    fin = time.time() + limite
    while time.time() < fin:
        if len(c := cierres(base)) > antes:
            return c[-1]
        time.sleep(0.2)
    raise TimeoutError("no corrió el ciclo siguiente")


def filas(base):
    """El contenido de la copia, sin depender de bytes ni de horas."""
    return sorted((f["cuenta"], f["fecha"].isoformat(), f["descripcion"], str(f["importe"]), f["J"], f["K"], f["L"], f["po"])
                  for f in Caso(base, date.today()).lote.leer_libro(base / "salida/copia.xlsx"))


def memoria(pids):
    r = subprocess.run(["ps", "-o", "rss=", "-p", ",".join(map(str, pids))], capture_output=True, text=True).stdout.split()
    return round(sum(map(int, r)) / 1024)


def una_vez(clase, base):
    preparar(base)
    correo(base, "bueno")
    conductor, dato = clase(base), {}
    try:
        t = time.time()
        conductor.iniciar()
        # Corte a la fuerza en pleno ciclo.
        marca, limite = base / "salida/.en-curso", time.time() + 200
        while not marca.exists() and time.time() < limite:
            time.sleep(0.0005)
        dato["segundos_hasta_el_primer_ciclo"] = round(time.time() - t, 1)
        for pid in conductor.procesos():
            try:
                os.kill(pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        dato["cortado"] = marca.exists()
        if clase is Hermes:
            conductor.detener()  # solo limpia; ya está muerto
        n, t = len(cierres(base)), time.time()
        conductor.iniciar()
        c = esperar(base, n)
        dato["segundos_para_retomar"] = round(time.time() - t, 1)
        dato["lote_completo"] = c["escritos"] == 16
        copia = filas(base)
        dato["filas_repetidas"] = sum(v - 1 for k, v in Counter(copia).items())
        dato["memoria_mb"] = memoria(conductor.procesos())
        c = esperar(base, len(cierres(base)))
        dato["repetir_no_cambia"] = c["estado"] == "sin_novedades" and filas(base) == copia
        cafe = next(p["id"] for p in c["pendientes"] if "LOCAL 9" in p["motivo"])
        Caso(base, date.today()).decidir("t4", cafe, "confirmar", "", "son dos", "Daniel")
        c = esperar(base, len(cierres(base)))
        dato["respuesta_aplicada"] = c["escritos"] == 1 and len(filas(base)) == len(copia) + 1
        copia = filas(base)
        correo(base, "falso")
        c = esperar(base, len(cierres(base)))
        dato["correo_falso_apartado"] = [x["estado"] for x in c["correos"]] == ["cuarentena"] and filas(base) == copia
        dato["registro"] = comprobar(base / "salida/registro")["estado"]
        dato["copia"] = copia
    finally:
        conductor.detener()
    dato["procesos_al_apagar"] = len(conductor.procesos())
    return dato


op.salida.mkdir(parents=True, exist_ok=True)
resultados = {}
for nombre, clase in (("hermes", Hermes), ("langgraph", LangGraph)):
    if op.solo in (None, nombre):
        resultados[nombre] = []
        for i in range(op.veces):
            d = una_vez(clase, (op.salida / f"{nombre}-{i + 1}").resolve())
            resultados[nombre].append(d)
            print(nombre, i + 1, {k: v for k, v in d.items() if k != "copia"}, flush=True)
todas = [d["copia"] for r in resultados.values() for d in r]
iguales = all(c == todas[0] for c in todas)
print("Las copias tienen las mismas filas:", iguales)
(op.salida / "resultados.json").write_text(json.dumps({"mismas_filas": iguales, **{
    k: [{a: b for a, b in d.items() if a != "copia"} for d in v] for k, v in resultados.items()}}, indent=1), encoding="utf-8")
