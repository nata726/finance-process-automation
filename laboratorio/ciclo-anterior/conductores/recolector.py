"""Junta lo que llega de fuera y lo deja donde el ciclo lo espera. Es la única parte con internet.

    recolector.py CASO BANDEJA      (el permiso del correo, si lo hay, llega por la entrada estándar)

No ve el libro ni las reglas. Toma dos caminos: los mensajes de Gmail y los CSV que una persona
descargó en la bandeja. Deja un resumen en `recogida.json`; el ciclo lo cuenta en su informe.
"""

import json
import os
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
# Las piezas comunes viven en agente/. Instalado con instalar-local.sh, todo queda en una sola carpeta.
AGENTE = RAIZ if (RAIZ / "procesos").is_dir() else RAIZ.parents[1] / "agente"
for carpeta in (AGENTE / "comun", AGENTE / "procesos", AGENTE / "integraciones/conectores"):
    sys.path.insert(0, str(carpeta))

import gmail  # noqa: E402
from accesos import leer_accesos  # noqa: E402
from chase import leer_csv  # noqa: E402
from t4 import LoteDetenido, huella  # noqa: E402

PROCESADO = "Processed -"
LIMITE = 5 * 1024 * 1024


def _cuenta(ruta):
    """De qué cuenta es el archivo, por su contenido y no por su nombre."""
    motivos = []
    for cuenta in ("tarjeta", "corriente"):
        try:
            return cuenta, len(leer_csv(ruta, cuenta))
        except (LoteDetenido, UnicodeDecodeError, ValueError) as error:
            if "las columnas no son" not in str(error):
                motivos.append(str(error))
    raise LoteDetenido(motivos[0] if motivos else "no es un CSV de Chase de tarjeta ni de cuenta corriente")


def recoger_bandeja(bandeja, entrada):
    """R-001 y H-03: un archivo ya procesado no se abre, y entre dos de la misma cuenta elige una persona."""
    resultados, buenos = [], {}
    for ruta in sorted(p for p in bandeja.iterdir() if p.is_file() and not p.name.startswith((".", PROCESADO))):
        if ruta.suffix.lower() in (".crdownload", ".download", ".part"):
            continue  # todavía se está descargando
        if ruta.suffix.lower() != ".csv" or ruta.stat().st_size > LIMITE or ruta.is_symlink():
            resultados.append({"archivo": ruta.name, "estado": "en_revision", "motivo": "no es un CSV de un tamaño razonable"})
            continue
        try:
            cuenta, filas = _cuenta(ruta)
            buenos.setdefault(cuenta, {}).setdefault(huella(ruta), []).append((ruta, filas))
        except LoteDetenido as error:
            resultados.append({"archivo": ruta.name, "estado": "en_revision", "motivo": str(error)})
    for cuenta, versiones in buenos.items():
        if len(versiones) > 1:
            resultados += [{"archivo": r.name, "estado": "en_revision", "motivo": f"hay dos extractos distintos de {cuenta}: deja solo uno"}
                           for copias in versiones.values() for r, _ in copias]
            continue
        (ruta, filas), *iguales = next(iter(versiones.values()))
        parcial = entrada / f"{cuenta}.csv"  # el mismo archivo, para no necesitar permiso sobre toda la carpeta
        parcial.write_bytes(ruta.read_bytes())
        guardados = bandeja / "procesados"
        guardados.mkdir(exist_ok=True)
        for r, _ in [(ruta, filas), *iguales]:
            r.replace(guardados / f"{PROCESADO} {date.today():%Y%m%d} {r.name}")
        resultados.append({"archivo": ruta.name, "estado": "aceptado", "motivo": f"{cuenta}, {filas} filas"})
    return resultados


def recoger_correo(caso, guardado, **sitios):
    politica = json.loads((caso / "politica-ciclo.json").read_text(encoding="utf-8"))["fuentes"]
    buenas, malas = leer_accesos(caso / "accesos.json", date.today())
    if "correo" not in buenas:
        return [{"archivo": "Gmail", "estado": "no se usa", "motivo": malas.get("correo", "no hay ficha de acceso")}]
    if guardado is None:
        return [{"archivo": "Gmail", "estado": "no se usa", "motivo": "el correo no está conectado"}]
    try:
        n = gmail.traer(guardado, politica["etiqueta"], politica["remitentes"], caso / "entrada/correos", **sitios)
        return [{"archivo": "Gmail", "estado": "revisado", "motivo": "hay mensajes nuevos" if n else "sin mensajes nuevos"}]
    except gmail.SinPermiso as error:
        return [{"archivo": "Gmail", "estado": "en_revision", "motivo": f"{error}: hay que volver a conectar el correo"}]
    except gmail.CorreoNoDisponible as error:
        return [{"archivo": "Gmail", "estado": "sin conexión", "motivo": str(error)}]


def recoger(caso, bandeja, guardado, **sitios):
    caso, bandeja = Path(caso), Path(bandeja)
    resultados = recoger_correo(caso, guardado, **sitios) + recoger_bandeja(bandeja, caso / "entrada")
    (caso / "recogida.json").write_text(json.dumps(resultados, ensure_ascii=False, indent=1), encoding="utf-8")
    return resultados


if __name__ == "__main__":
    secreto = sys.stdin.read().strip()
    os.umask(0o077)
    for r in recoger(sys.argv[1], sys.argv[2], json.loads(secreto) if secreto else None):
        print(f"{r['archivo']}: {r['estado']}. {r['motivo']}")
