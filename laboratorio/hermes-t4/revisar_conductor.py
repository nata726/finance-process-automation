"""Revisa a Hermes, no al núcleo: si terminó cada vuelta y si pidió los pasos en orden."""

import json
import os
import re
import sys
from pathlib import Path

caso, modo = Path(sys.argv[1]), sys.argv[2]
base = Path(os.environ.get("HERMES_T4", Path.home() / "hermes-ensayo-t4"))
bien = True
print("\n6. CONDUCTOR (Hermes)")
sesiones = {}
for linea in (base / f"perfiles/{modo}/logs/agent.log").read_text(encoding="utf-8", errors="replace").splitlines():
    if hallado := re.search(r"\[(local-\w+)\].*tool mcp__t4__(\w+) completed", linea):
        sesiones.setdefault(hallado[1], []).append(hallado[2])
for vuelta in (1, 2):
    uso = json.loads((caso / f"uso-{vuelta}.json").read_text(encoding="utf-8"))
    pasos = sesiones.get(uso.get("session_id"), [])
    termino, verifico = not uso.get("failed") and bool(uso.get("completed")), pasos[-1:] == ["verificar_copia"]
    bien = bien and termino and verifico
    print(f"  vuelta {vuelta}: {'terminó' if termino else 'NO TERMINÓ: ' + str(uso.get('failure'))}; "
          f"{'verificó al final' if verifico else 'NO VERIFICÓ'}; pasos: {', '.join(pasos)}")
print("CONDUCTOR CORRECTO" if bien else "EL CONDUCTOR FALLÓ")
sys.exit(0 if bien else 1)
