"""La orden `finanzas`: usar el agente instalado en este equipo. La llama la persona, nunca el agente.

Todo vive en una carpeta, ~/AgenteFinanzas, fuera del repositorio y de la nube.
"""

import argparse
import csv
import json
import os
import plistlib
import re
import subprocess
import sys
import time
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

PROGRAMA = Path(__file__).resolve().parent
# Las piezas comunes viven en agente/. Instalado con instalar-local.sh, todo queda en una sola carpeta.
AGENTE = PROGRAMA if (PROGRAMA / "procesos").is_dir() else PROGRAMA.parents[1] / "agente"
for carpeta in (AGENTE / "comun", AGENTE / "procesos", AGENTE / "procesos/demo", AGENTE / "integraciones/conectores", AGENTE / "integraciones/portales", AGENTE, PROGRAMA / "conductores", PROGRAMA / "registro"):
    sys.path.insert(0, str(carpeta))

import gmail  # noqa: E402
import t6  # noqa: E402
from ciclo import PoliticaIncompleta, leer_politica  # noqa: E402
from finanzas import Caso  # noqa: E402
from prioridad import ordenar  # noqa: E402
from salida_unica import abrir as abrir_salida  # noqa: E402
from t4 import LoteDetenido  # noqa: E402

BASE = Path(os.environ.get("AGENTE_FINANZAS", Path.home() / "AgenteFinanzas"))
MOTOR, CASO, BANDEJA = BASE / "motor", BASE / "caso", BASE / "bandeja"
REGISTRO, PY = CASO / "salida/registro", MOTOR / "entorno-nucleo/bin/python"
SERVICIO = "com.inflight.agente-finanzas" + ("" if "AGENTE_FINANZAS" not in os.environ else ".prueba")
PARTES = ("", ".recoger", ".avisar")
FICHAS = Path.home() / "Library/LaunchAgents"
DOMINIO = f"gui/{os.getuid()}"

# La persona entra y descarga, o mira y anota. Aquí no hay automatización: ver integraciones/portales/ENLACES.md.
PLATAFORMAS = {
    "chase": ("https://www.chase.com/", "Descarga la actividad de la tarjeta y de la cuenta corriente en CSV. Después: finanzas ahora"),
    "lifemiles": ("https://www.lifemiles.com/account/overview", "Mira si aparece el vuelo y anótalo con: finanzas anotar"),
    "american": ("https://aadvantagebusiness.aa.com/app/login", "Mira si aparece el vuelo y anótalo con: finanzas anotar"),
    "expedia": ("https://www.expedia.com/login", "Descarga o copia los datos de la reserva a caso/entrada/reservas.csv"),
}


def llavero():
    return gmail.Llavero(servicio=f"{SERVICIO}.correo")


def ultimo_cierre():
    cierres = sorted(p for p in REGISTRO.iterdir() if p.is_dir() and p.name[0] != ".") if REGISTRO.exists() else []
    return json.loads((cierres[-1] / "cierre.json").read_text(encoding="utf-8")) if cierres else None


# --- Recoger: la única parte con internet, y solo hacia Google ------------------------------------

def _jaula_del_recolector():
    """Ve la bandeja y los permisos. No ve el libro, las reglas ni los archivos personales."""
    python = Path(os.path.realpath(PY)).parent.parent
    leer = "".join(f' (subpath "{r}")' for r in (PROGRAMA, AGENTE, MOTOR / "entorno-nucleo", python, BANDEJA, CASO / "entrada/correos"))
    leer += "".join(f' (literal "{CASO / n}")' for n in ("politica-ciclo.json", "accesos.json"))
    escribir = f'(subpath "{BANDEJA}") (subpath "{CASO / "entrada/correos"}") (subpath "/dev")' + "".join(
        f' (literal "{CASO / n}")' for n in ("entrada/tarjeta.csv", "entrada/corriente.csv", "recogida.json"))
    return f'''(version 1)
(allow default)
(deny file-read-data (subpath "/Users") (subpath "{BASE}"))
(allow file-read-data (literal "/Users"){leer})
(deny file-write*)
(allow file-write* {escribir})
(deny network*)
(allow network-outbound (remote ip "localhost:*") (remote unix-socket))
'''


def recoger():
    escucha, _ = abrir_salida(gmail.SITIOS, BASE / "red.log")
    puerto = escucha.getsockname()[1]
    jaula = MOTOR / "jaula-recolector.sb"
    jaula.write_text(_jaula_del_recolector(), encoding="utf-8")
    permiso = llavero().leer()
    r = subprocess.run(["/usr/bin/sandbox-exec", "-f", jaula, PY, PROGRAMA / "conductores/recolector.py", CASO, BANDEJA],
                       input=json.dumps(permiso) if permiso else "", text=True, capture_output=True, cwd="/",
                       env={"PATH": "/usr/bin:/bin", "LANG": "es_ES.UTF-8", "PYTHONDONTWRITEBYTECODE": "1",
                            "HTTPS_PROXY": f"http://127.0.0.1:{puerto}"})
    escucha.close()
    print(r.stdout, end="")
    if r.returncode:
        print("No se pudo recoger:", r.stderr.strip().splitlines()[-1] if r.stderr.strip() else r.returncode, file=sys.stderr)
    return r.returncode


# --- El ciclo --------------------------------------------------------------------------------------

def _motor():
    return {**os.environ, "HERMES_T4": str(MOTOR), "PYTHONDONTWRITEBYTECODE": "1"}


def ahora(_):
    recoger()
    subprocess.run([PROGRAMA / "conductores/conductor-hermes.sh", CASO, "agente", "preparar"], env=_motor(), check=True)
    r = subprocess.run([PROGRAMA / "agente.sh", "ahora", CASO], env=_motor(), cwd="/", capture_output=True, text=True)
    if r.returncode:
        print(r.stdout + r.stderr, file=sys.stderr)
    estado(_)
    return r.returncode


def encendido():
    return subprocess.run(["launchctl", "print", f"{DOMINIO}/{SERVICIO}"], capture_output=True).returncode == 0


def estado(_):
    c = ultimo_cierre()
    print("Encendido: arranca solo al iniciar sesión." if encendido() else "Apagado: solo corre cuando lo pides.")
    if not c:
        print("Todavía no ha corrido ningún ciclo. Empieza con: finanzas ahora")
        return 0
    print(f"\nCiclo {c['numero']} · {c['fin'][:16].replace('T', ' ')} · modo {c['modo']} · {c['estado'].replace('_', ' ')}"
          + (f" · {c['motivo']}" if c["motivo"] else ""))
    print(f"Escritos en la copia: {c['escritos']}. Pendientes: {len(c['pendientes'])}.")
    grupo = None
    erp = [p for p in c["pendientes"] if p["proceso"] == "ERP"]  # son señales, no decisiones: aquí solo se cuentan
    for p in ordenar([p for p in c["pendientes"] if p["proceso"] != "ERP"]):
        if p["por_que_este_orden"] != grupo:
            grupo = p["por_que_este_orden"]
            print(f"\n{grupo[0].upper() + grupo[1:]}")
        print(f"  {p['proceso']} · {p['id']} · {p['motivo']}")
    if erp:
        print(f"\nAdemás, {len(erp)} cargos no coinciden con el ERP. El detalle está en el informe: finanzas abrir")
    return 0


def abrir(_):
    c = ultimo_cierre()
    if not c:
        print("Todavía no hay nada que abrir.")
        return 1
    copia = CASO / "salida" / ("copia.xlsx" if c["modo"] == "copia" else "sombra/copia.xlsx")
    subprocess.run(["open", "-t", REGISTRO / c["carpeta"] / "INFORME.md"])
    if copia.exists():
        subprocess.run(["open", copia])
    return 0


def modo(op):
    ruta = CASO / "politica-ciclo.json"
    politica = json.loads(ruta.read_text(encoding="utf-8"))
    politica["modo"] = op.cual
    ruta.write_text(json.dumps(politica, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Sombra: propone y no escribe." if op.cual == "sombra" else "Copia: escribe en la copia del Excel, nunca en el original.")
    return 0


def decidir(op):
    Caso(CASO, date.today(), CASO / "salida" / ("sombra" if leer_politica(CASO)["modo"] == "sombra" else "")).decidir(
        op.proceso, op.id, op.decision, op.referencia, op.motivo, op.quien)
    print("Anotado. Entra en el próximo ciclo, o ya mismo con: finanzas ahora")
    return 0


def anotar(op):
    ruta = CASO / "entrada/evidencia.csv"
    nueva = not ruta.exists()
    with open(ruta, "a", encoding="utf-8", newline="") as archivo:
        escritor = csv.writer(archivo, lineterminator="\n")
        if nueva:
            escritor.writerow(t6.EVIDENCIA)
        escritor.writerow([op.id, op.cuenta, date.today().isoformat(), "si", op.aparece, op.puntos])
    print("Anotado.")
    return 0


# --- Correo y plataformas ----------------------------------------------------------------------------

def conectar_correo(op):
    print("Se abre Google en tu navegador. Entra con el buzón de prueba y autoriza solo la lectura.\n"
          "Recuerda: el permiso alcanza todo el buzón, aunque aquí solo se mire una etiqueta.")
    permiso = gmail.autorizar(gmail.leer_credencial(Path(op.credencial).expanduser()), lambda u: subprocess.run(["open", u], check=True))
    llavero().guardar(permiso)
    print("Conectado. El permiso quedó en el llavero del Mac. Ya puedes borrar el archivo de la credencial de Descargas.")
    return 0


def desconectar_correo(_):
    guardado = llavero().leer()
    if not guardado:
        print("El correo no estaba conectado.")
        return 0
    try:
        gmail.revocar(guardado)
        print("Google retiró el permiso.")
    except (gmail.SinPermiso, gmail.CorreoNoDisponible) as error:
        print(f"No se pudo retirar en Google ({error}). Hazlo en myaccount.google.com/permissions")
    llavero().borrar()
    print("Borrado del llavero.")
    return 0


def entrar(op):
    url, despues = PLATAFORMAS[op.plataforma]
    perfil = BASE / "navegador"
    preferencias = perfil / "Default/Preferences"
    if not preferencias.exists():
        preferencias.parent.mkdir(parents=True)
        preferencias.write_text(json.dumps({"download": {"default_directory": str(BANDEJA), "prompt_for_download": False}}), encoding="utf-8")
    subprocess.run(["open", "-na", "Google Chrome", "--args", f"--user-data-dir={perfil}", "--no-first-run", "--no-default-browser-check", url], check=True)
    print(f"Se abrió {url}\nLa clave y el código los escribes tú; el agente no los ve.\n{despues}\nLas descargas deben quedar en {BANDEJA}")
    return 0


# --- Arranque automático --------------------------------------------------------------------------------

def _fichas():
    politica = leer_politica(CASO)["disparador"]
    if not (m := re.fullmatch(r"(\d{1,2}) (\d{1,2}) \* \* \*", politica["horario"])):
        raise PoliticaIncompleta("el arranque automático solo admite un horario diario, como «0 7 * * *»")
    aqui = datetime.now(ZoneInfo(politica["zona"])).replace(hour=int(m[2]), minute=int(m[1])).astimezone()
    antes = (aqui.hour * 60 + aqui.minute - 10) % 1440
    entorno = {"HERMES_T4": str(MOTOR), "PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "LANG": "es_ES.UTF-8",
               **({"AGENTE_FINANZAS": str(BASE)} if "AGENTE_FINANZAS" in os.environ else {}), **({"CADA": os.environ["CADA"]} if "CADA" in os.environ else {})}
    comun = {"EnvironmentVariables": entorno, "StandardOutPath": str(BASE / "servicio.log"), "StandardErrorPath": str(BASE / "servicio.log"),
             "WorkingDirectory": str(BASE)}
    propia = [str(PY), str(PROGRAMA / "finanzas_local.py")]
    return {
        "": {**comun, "ProgramArguments": ["/bin/bash", str(PROGRAMA / "conductores/conductor-hermes.sh"), str(CASO), "agente"],
             "RunAtLoad": True, "KeepAlive": {"SuccessfulExit": False}, "ThrottleInterval": 30},
        ".recoger": {**comun, "ProgramArguments": [*propia, "recoger"],
                     "StartCalendarInterval": {"Hour": antes // 60, "Minute": antes % 60}},
        ".avisar": {**comun, "ProgramArguments": [*propia, "avisar"], "WatchPaths": [str(REGISTRO)]}}


def _apagar():
    for parte in PARTES:
        subprocess.run(["launchctl", "bootout", f"{DOMINIO}/{SERVICIO}{parte}"], capture_output=True)
        (FICHAS / f"{SERVICIO}{parte}.plist").unlink(missing_ok=True)
    patron, limite = f"^{MOTOR}/.* gateway run --quiet$", time.time() + 20
    while subprocess.run(["pgrep", "-f", patron], capture_output=True).returncode == 0 and time.time() < limite:
        time.sleep(0.3)
    return subprocess.run(["pgrep", "-f", patron], capture_output=True).returncode != 0


def encender(_):
    fichas = _fichas()
    REGISTRO.mkdir(parents=True, exist_ok=True)
    _apagar()
    FICHAS.mkdir(exist_ok=True)
    for parte, ficha in fichas.items():
        ruta = FICHAS / f"{SERVICIO}{parte}.plist"
        ruta.write_bytes(plistlib.dumps({"Label": f"{SERVICIO}{parte}", **ficha}))
        subprocess.run(["launchctl", "bootstrap", DOMINIO, ruta], check=True)
    hora = leer_politica(CASO)["disparador"]
    print(f"Encendido. Arranca solo al iniciar sesión y corre según «{hora['horario']}», hora de {hora['zona']}.")
    return 0


def apagar(_):
    bien = _apagar()
    print("Apagado. No volverá a arrancar solo." if bien else "Se quitó el arranque, pero queda un proceso cerrándose.")
    return 0 if bien else 1


def avisar(_):
    """Un aviso del Mac al cerrar cada ciclo, sin importes ni nombres."""
    c, marca = ultimo_cierre(), BASE / ".avisado"
    if not c or (marca.exists() and marca.read_text() == c["carpeta"]):
        return 0
    marca.write_text(c["carpeta"])
    if c["estado"] != "sin_novedades":
        texto = f"{c['estado'].replace('_', ' ').capitalize()}. Pendientes: {len(c['pendientes'])}"
        subprocess.run(["osascript", "-e", f'display notification "{texto}" with title "Agente de Finanzas"'])
    return 0


def asistente(_):
    dato = {"mcpServers": {"finanzas-consulta": {"command": str(PY), "args": [str(PROGRAMA / "conductores/servidor_consulta.py"), str(REGISTRO)]}}}
    ruta = BASE / "conexion-del-asistente.json"
    ruta.write_text(json.dumps(dato, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{ruta.read_text(encoding='utf-8')}\nAgrega este bloque a la configuración del asistente, sin borrar lo que ya tiene. Quedó en {ruta}")
    return 0


# --- Revisar ------------------------------------------------------------------------------------------------

def revisar(_):
    def politica():
        return f"modo {leer_politica(CASO)['modo']}"

    def reglas():
        lote = Caso(CASO, date.today()).lote
        return f"versión {lote._configuracion().cruda['version']}" if hasattr(lote, "_configuracion") else "formato del ensayo"

    def extractos():
        filas = {c: len((CASO / f"entrada/{c}.csv").read_text(encoding="utf-8-sig").splitlines()) - 1 for c in ("tarjeta", "corriente")}
        return ", ".join(f"{c}: {n} filas" for c, n in filas.items())

    def reposo():
        texto = subprocess.run(["pmset", "-g", "custom"], capture_output=True, text=True).stdout.split("AC Power:")[-1]
        minutos = re.search(r"^\s*sleep\s+(\d+)", texto, re.M)
        if minutos and minutos[1] != "0":
            raise ValueError(f"enchufado, se duerme a los {minutos[1]} min sin uso: Ajustes, Batería, Opciones")
        return "enchufado, no se duerme solo"

    def existe(ruta, si):
        if not ruta.exists():
            raise ValueError("falta")
        return si
    fallos = 0
    for obligatorio, nombre, mirar in (
            (True, "Motor", lambda: existe(MOTOR / "hermes-v1.0.4/.venv/bin/hermes", "instalado")),
            (True, "Política", politica), (True, "Reglas", reglas),
            (True, "Libro", lambda: existe(CASO / "entrada/libro.xlsx", "está")), (True, "Extractos", extractos),
            (False, "Correo", lambda: "conectado" if llavero().leer() else (_ for _ in ()).throw(ValueError("sin conectar: finanzas conectar-correo"))),
            (False, "Chrome", lambda: existe(Path("/Applications/Google Chrome.app"), "instalado")),
            (False, "Arranque automático", lambda: "encendido" if encendido() else (_ for _ in ()).throw(ValueError("apagado: finanzas encender"))),
            (False, "Reposo del equipo", reposo)):
        try:
            print(f"  bien   {nombre}: {mirar()}")
        except (OSError, ValueError, KeyError, LoteDetenido, PoliticaIncompleta) as error:
            fallos += obligatorio
            print(f"  {'FALTA ' if obligatorio else 'aviso '} {nombre}: {error}")
    return 1 if fallos else 0


def main():
    lector = argparse.ArgumentParser(prog="finanzas", description="El agente de Finanzas en este equipo.")
    o = lector.add_subparsers(dest="orden", required=True)
    for nombre, hacer, ayuda in (
            ("revisar", revisar, "qué está listo y qué falta"), ("ahora", ahora, "recoger y correr un ciclo"),
            ("estado", estado, "último resultado y pendientes, en orden"), ("abrir", abrir, "abrir el informe y la copia del Excel"),
            ("encender", encender, "arrancar solo al iniciar sesión"), ("apagar", apagar, "quitar el arranque automático"),
            ("desconectar-correo", desconectar_correo, "retirar el permiso de lectura"), ("asistente", asistente, "configuración para consultar el registro"),
            ("recoger", lambda _: recoger(), "traer correo y archivos, sin procesar"), ("avisar", avisar, "mostrar el aviso del último ciclo")):
        o.add_parser(nombre, help=ayuda).set_defaults(hacer=hacer)
    p = o.add_parser("modo", help="sombra (propone) o copia (escribe la copia)")
    p.add_argument("cual", choices=("sombra", "copia"))
    p.set_defaults(hacer=modo)
    p = o.add_parser("entrar", help="abrir una plataforma para que entre la persona")
    p.add_argument("plataforma", choices=PLATAFORMAS)
    p.set_defaults(hacer=entrar)
    p = o.add_parser("conectar-correo", help="autorizar la lectura de Gmail")
    p.add_argument("credencial", help="el archivo JSON que entrega Google Cloud")
    p.set_defaults(hacer=conectar_correo)
    p = o.add_parser("decidir", help="responder un pendiente")
    p.add_argument("proceso", choices=("t4", "t9", "t6"), help="t4 categorización, t9 vuelos cancelados, t6 millas")
    p.add_argument("id")
    p.add_argument("decision", choices=("confirmar", "cerrar"))
    p.add_argument("--quien", required=True)
    p.add_argument("--referencia", default="", help="el abono que se confirma")
    p.add_argument("--motivo", default="")
    p.set_defaults(hacer=decidir)
    p = o.add_parser("anotar", help="anotar si un vuelo aparece en la cuenta de millas")
    p.add_argument("id")
    p.add_argument("--cuenta", choices=("empresa", "personal"), required=True)
    p.add_argument("--aparece", choices=("si", "no"), required=True)
    p.add_argument("--puntos", choices=("si", "no", "no_se_ve"), required=True)
    p.set_defaults(hacer=anotar)
    op = lector.parse_args()
    try:
        return op.hacer(op)
    except (OSError, ValueError, gmail.SinPermiso, gmail.CorreoNoDisponible, PoliticaIncompleta, LoteDetenido, subprocess.CalledProcessError) as error:
        print(f"No se pudo: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
