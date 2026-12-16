"""Ensayo del agente persistente, sin intervenir en los ciclos. Tarda unos diez minutos.

Enciende el agente con un ciclo por minuto y espera a que trabaje solo. Solo hace lo que
haría el mundo alrededor: llegan correos, una persona cambia el modo y el equipo se corta.
"""

import json
import os
import signal
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "registro"))
from comprobar_registro import comprobar  # noqa: E402

caso = Path(sys.argv[1]).resolve()
# Solo el Hermes aislado de este ensayo, nunca otro que la persona tenga abierto.
PROPIO = f"^{os.environ.get('HERMES_T4', Path.home() / 'hermes-ensayo-t4')}/.* gateway run --quiet$"
registro, salida = caso / "salida/registro", caso / "salida"
entorno = {**os.environ, "CADA": "* * * * *", "HOY_FICTICIO": "2026-12-15"}
evidencia, fallos = [], []


def agente(orden):
    return subprocess.run([LAB / "agente.sh", orden, caso], env=entorno, capture_output=True, text=True).stdout.strip()


def ciclos():
    return sorted(p for p in registro.iterdir() if p.is_dir() and p.name[0] != ".") if registro.exists() else []


def copia():
    ruta = salida / "copia.xlsx"
    return ruta.read_bytes() if ruta.exists() else None


def siguiente(que, espera):
    """Espera el próximo ciclo, que arranca solo, y comprueba lo que dejó."""
    antes, limite = len(ciclos()), time.time() + 240
    while time.time() < limite and len(ciclos()) == antes:
        time.sleep(0.5)
    if len(ciclos()) == antes:
        fallos.append(f"{que}: no corrió")
        return {}
    c = json.loads((ciclos()[-1] / "cierre.json").read_text(encoding="utf-8"))
    bien = espera(c)
    if not bien:
        fallos.append(que)
    evidencia.append((c["inicio"][11:19], que, c["estado"].replace("_", " "), c["escritos"], "sí" if bien else "NO"))
    print(*evidencia[-1], sep=" · ", flush=True)
    return c


def correo(clase):
    subprocess.run([sys.executable, LAB / "conductores/crear_correo.py", caso, clase], check=True, stdout=subprocess.DEVNULL)


subprocess.run([LAB / "agente.sh", "preparar", caso], check=True, stdout=subprocess.DEVNULL)
try:
    print(agente("iniciar"), flush=True)
    siguiente("Despierta solo, sin extracto", lambda c: c["escritos"] == 0)
    correo("bueno")
    siguiente("Llega el extracto, en modo sombra", lambda c: c["propuestos"] == 10 and c["escritos"] == 0 and copia() is None)
    politica = caso / "politica-ciclo.json"
    politica.write_text(politica.read_text(encoding="utf-8").replace('"sombra"', '"copia"'), encoding="utf-8")

    # Se corta la luz justo cuando empieza a trabajar.
    def buscar(patron):
        return [int(p) for p in subprocess.run(["pgrep", "-f", patron], capture_output=True, text=True).stdout.split()]
    marca, limite, ciclo = salida / ".en-curso", time.time() + 240, []
    while not ciclo and time.time() < limite:
        ciclo = buscar(f"ciclo.py {caso}")
    while not marca.exists() and time.time() < limite:
        time.sleep(0.0005)
    for pid in [*ciclo, *buscar(PROPIO)]:
        try:
            os.kill(pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    corte = datetime.now()
    evidencia.append((f"{corte:%H:%M:%S}", "Corte a mitad del ciclo", "apagado a la fuerza", "—", "sí" if marca.exists() else "NO"))
    print(*evidencia[-1], sep=" · ", flush=True)
    agente("detener")
    print(agente("iniciar"), flush=True)
    siguiente("Vuelve, retoma y escribe la copia",
              lambda c: copia() is not None and c["escritos"] == 10 and "se cortó" in (registro / c["carpeta"] / "RECORRIDO.md").read_text(encoding="utf-8"))
    escrita = copia()
    siguiente("Nada nuevo: no repite", lambda c: c["estado"] == "sin_novedades" and copia() == escrita)
    correo("falso")
    siguiente("Llega un correo falso", lambda c: [x["estado"] for x in c["correos"]] == ["cuarentena"] and copia() == escrita)
finally:
    apagado = agente("detener")
quedan = subprocess.run(["pgrep", "-f", PROPIO], capture_output=True, text=True).stdout.split()
cadena = comprobar(registro)
for bien, que in ((not quedan, "quedó un proceso encendido"), (cadena["estado"] == "integro", "el registro no está íntegro")):
    if not bien:
        fallos.append(que)
lineas = ["# Evidencia del agente persistente", "", f"Ensayo del {datetime.now():%Y-%m-%d}, con datos ficticios. Los ciclos arrancaron solos.", "",
          "| Hora | Qué pasó | Estado | Escritos | Como se esperaba |", "|---|---|---|---|---|",
          *("| " + " | ".join(map(str, e)) + " |" for e in evidencia), "",
          f"Registro: {cadena['estado']}, {cadena['ciclos']} ciclos. Al detenerlo quedaron {len(quedan)} procesos.", ""]
(caso / "EVIDENCIA.md").write_text("\n".join(lineas), encoding="utf-8")
print(apagado, "·", "ENSAYO CORRECTO" if not fallos else f"FALLÓ: {'; '.join(fallos)}")
sys.exit(1 if fallos else 0)
