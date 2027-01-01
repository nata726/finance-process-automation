"""Un ciclo del agente: revisar entradas, procesar, comprobar, informar y registrar.

Lo despierta un programador (hoy, el de Hermes) o una persona. No usa un modelo de
lenguaje: quien decide es el código, dentro de la política que fijó una persona.
"""

import argparse
import fcntl
import json
import os
import shutil
import signal
import sys
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
# Las piezas comunes viven en agente/. Instalado con instalar-local.sh, todo queda en una sola carpeta.
AGENTE = RAIZ if (RAIZ / "procesos").is_dir() else RAIZ.parents[1] / "agente"
for carpeta_ in (AGENTE, AGENTE / "comun", AGENTE / "procesos", AGENTE / "procesos/demo", AGENTE / "integraciones/portales", AGENTE / "integraciones/conectores", RAIZ / "registro"):
    sys.path.insert(0, str(carpeta_))

import correo  # noqa: E402
from accesos import leer_accesos  # noqa: E402
from finanzas import AL_DIA, Caso, repasar  # noqa: E402
from t4 import huella  # noqa: E402

CAMPOS = {"version", "disparador", "modo", "procesos", "fuentes", "limites", "permisos", "retencion_dias"}
ATENCION = {"en_revision", "cuarentena"}


class PoliticaIncompleta(Exception):
    """Falta algo o pide más de lo permitido: el agente no enciende."""


class CicloVencido(BaseException):
    """Se acabó el tiempo. No es una Exception para que ningún paso la oculte."""


def leer_politica(base):
    """La política es de la persona. El agente solo la lee, y no acepta más permisos de los previstos."""
    try:
        p = json.loads((Path(base) / "politica-ciclo.json").read_text(encoding="utf-8"))
        minutos, reintentos = p["limites"]["minutos_por_ciclo"], p["limites"]["reintentos"]
        reglas = {
            "los campos no son los esperados": set(p) == CAMPOS,
            "el modo debe ser «sombra» o «copia»": p["modo"] in ("sombra", "copia"),
            "solo hay tres procesos con modelo": p["procesos"] == ["t4", "t9", "t6"],
            "el tiempo va de 1 a 30 minutos": isinstance(minutos, int) and 1 <= minutos <= 30,
            "se admite como mucho un reintento": reintentos in (0, 1),
            "las aprobaciones deben ser manuales": p["permisos"] == {"aprobaciones": "manual",
                                                                     "en_tareas_programadas": "deny"},
            "falta el horario": bool(p["disparador"]["horario"] and p["disparador"]["zona"]),
            "las cuentas no se reconocen": set(p["fuentes"]["remitentes"].values()) <= {"tarjeta", "corriente"},
            "falta el servidor de correo": bool(p["fuentes"]["servidor_de_correo"]),
        }
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        raise PoliticaIncompleta(f"la política no se puede leer o está incompleta ({type(error).__name__})") from error
    if malas := [motivo for motivo, bien in reglas.items() if not bien]:
        raise PoliticaIncompleta("; ".join(malas))
    return p


class Recorrido:
    """Cada paso, con su hora. Es lo que permite seguir después qué pasó."""

    def __init__(self):
        self.pasos = []

    def anotar(self, paso, resultado, detalle=""):
        self.pasos.append((datetime.now().astimezone().isoformat(timespec="seconds"), paso, resultado, detalle))

    def texto(self, numero):
        limpio = lambda t: str(t).replace("|", "/").replace("\n", " ")
        return "\n".join([f"# Recorrido del ciclo {numero}", "", "| Hora | Paso | Resultado | Detalle |", "|---|---|---|---|",
                          *("| " + " | ".join(map(limpio, p)) + " |" for p in self.pasos), ""])


def _entradas(base, modo, hoy):
    rutas = [*sorted(p for p in (base / "entrada").iterdir() if p.is_file()), *(base / n for n in ("decisiones.csv", "politica.json", "accesos.json", "erp-ficticio.json", "recogida.json"))]
    if modo == "copia":
        rutas.append(base / "salida/copia.xlsx")
    return {"modo": modo, "fecha": hoy.isoformat(), **{r.name: huella(r) for r in rutas if r.exists()}}


def _contrastar(base, movimientos, alcance):
    """Compara los cargos de la copia con los gastos del ERP. Solo señala: el banco manda sobre el dinero."""
    from mcp_lectura import ConsultaNoPermitida, RespuestaIncompleta, leer
    try:
        gastos = leer(sys.executable, [str(AGENTE / "integraciones/conectores/erp_ficticio.py"), str(base / "erp-ficticio.json")],
                      "listar_gastos", alcance)
        erp = {g["referencia"]: Decimal(g["importe"]) for g in gastos}
    except (ConsultaNoPermitida, RespuestaIncompleta) as error:
        return "sin concluir", str(error), []
    except (KeyError, TypeError, InvalidOperation):
        return "sin concluir", "la respuesta no tiene el formato esperado", []
    cargos = [m for m in movimientos if m["id"] and m["cuenta"] == "tarjeta" and m["importe"] < 0]
    notas = [(m["id"], "no está en el ERP" if m["id"] not in erp else "el importe del ERP es distinto")
             for m in cargos if erp.get(m["id"]) != m["importe"]]
    return "contrastado", f"{len(cargos)} cargos, {len(notas)} con diferencias", notas


def _recogida(base):
    """Lo que encontró el recolector, que corre aparte porque es el único con internet."""
    ruta = base / "recogida.json"
    return json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else []


def _cierres(registro):
    return sorted(p for p in registro.iterdir() if p.is_dir() and not p.name.startswith(".")) if registro.exists() else []


def un_ciclo(base, hoy, al_pasar=lambda paso: None, segundos=None):
    """`al_pasar` y `segundos` sirven para las pruebas."""
    base = Path(base)
    politica = leer_politica(base)
    salida = base / "salida"
    salida.mkdir(parents=True, exist_ok=True)
    with open(salida / ".ciclo", "w") as turno:
        try:
            fcntl.flock(turno, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return {"estado": "ocupado", "motivo": "otro ciclo está corriendo"}

        def vencer(*_):
            raise CicloVencido
        antes = signal.signal(signal.SIGALRM, vencer)
        signal.setitimer(signal.ITIMER_REAL, segundos or politica["limites"]["minutos_por_ciclo"] * 60)
        try:
            return _ciclo(base, salida, politica, hoy, al_pasar)
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, antes)


def _ciclo(base, salida, politica, hoy, al_pasar):
    registro, marca, ruta_vistos = salida / "registro", salida / ".en-curso", salida / f"correos-{politica['modo']}.json"
    recorrido, inicio = Recorrido(), datetime.now().astimezone()
    cortado = marca.exists()
    if cortado:
        recorrido.anotar("Arranque", "recuperado", "el ciclo anterior se cortó; se vuelve a mirar todo")
    marca.write_text(inicio.isoformat(), encoding="utf-8")
    hechos = _cierres(registro)
    previo = json.loads((hechos[-1] / "cierre.json").read_text(encoding="utf-8")) if hechos else {}
    vistos = json.loads(ruta_vistos.read_text(encoding="utf-8")) if ruta_vistos.exists() else []
    c = {"estado": "fallido", "motivo": "", "correos": [], "escritos": 0, "lotes": {}, "propuestos": 0, "pendientes": [],
         "comprobaciones": {}}
    claves, informe, detalle = [], "", {}
    recogida = _recogida(base)
    for r in recogida:
        recorrido.anotar("Bandeja", r["estado"], f"{r['archivo']}: {r['motivo']}")
    fuentes, cerradas = leer_accesos(base / "accesos.json", hoy)
    for fuente, motivo in cerradas.items():
        recorrido.anotar("Accesos", "no se usa", f"{fuente}: {motivo}")

    def intentar():
        nonlocal claves, informe
        al_pasar("correo")
        c["correos"], extractos, claves = correo.revisar(base / "entrada/correos", politica["fuentes"], set(vistos), salida,
                                                         Caso(base, hoy).lote.leer_extracto) \
            if "correo" in fuentes else ([], {}, [])
        for r in c["correos"]:
            recorrido.anotar("Correo", r["estado"], f"{r['archivo']}: {r['motivo']}")
        for cuenta, contenido in extractos.items():
            parcial = salida / ".extracto"
            parcial.write_bytes(contenido)
            os.replace(parcial, base / f"entrada/{cuenta}.csv")
        if politica["fuentes"]["portal"] and "portal" in fuentes and (base / "portal.json").exists():
            from navegador import traer_extracto
            direccion = json.loads((base / "portal.json").read_text(encoding="utf-8"))["url"]
            traido = traer_extracto(direccion, base / "entrada/tarjeta.csv", salida)
            recorrido.anotar("Portal", traido["estado"], traido.get("motivo", ""))
            if traido["estado"] != "descargado":
                c.update(estado="necesita_persona" if traido["estado"] == "requiere_persona" else "fallido",
                         motivo=f"portal: {traido['motivo']}")
                return c["estado"] == "necesita_persona"
        if previo.get("entradas") == _entradas(base, politica["modo"], hoy):
            c.update(estado="sin_novedades", pendientes=previo["pendientes"], comprobaciones=previo["comprobaciones"])
            recorrido.anotar("Procesar", "sin novedades", "las entradas son las mismas del ciclo anterior")
            informe = "# Sin novedades\n\nEnsayo con datos ficticios. Las entradas no cambiaron desde el ciclo anterior.\n"
            return True
        al_pasar("procesar")
        sombra = politica["modo"] == "sombra"
        if sombra:  # todo el proceso, sobre una copia que se desecha
            shutil.rmtree(salida / "sombra", ignore_errors=True)
        caso = Caso(base, hoy, salida / "sombra" if sombra else None)
        resultado = caso.correr("todo")
        detalle.update({p: {k: v for k, v in r.items() if k != "informe"} for p, r in resultado.items()})
        for proceso, r in resultado.items():
            recorrido.anotar({"t4": "Categorizar", "t9": "Vuelos cancelados", "t6": "Millas"}.get(proceso, "Comprobar la copia"),
                             r["estado"], r.get("motivo", ""))
        t4 = resultado["t4"]
        nuevos = sum(f["disposicion"] == "nuevo" for f in t4.get("filas", [])) if t4["estado"] == "entregado" else 0
        repaso = repasar(resultado)
        c.update(propuestos=nuevos,
                 comprobaciones=resultado["verificacion"].get("comprobaciones", {}),
                 pendientes=[dict(zip(("proceso", "id", "estado", "motivo", "quien"), p)) for p in repaso["pendientes"]])
        origen = (salida / "sombra" if sombra else salida) / "INFORME.md"
        informe = ("> Modo sombra: no se escribió en la copia de trabajo.\n\n" if sombra else "") + origen.read_text(encoding="utf-8")
        if t4["estado"] not in AL_DIA or resultado["verificacion"]["estado"] != "verificada":
            c.update(estado="fallido", motivo=t4.get("motivo") or f"categorización: {t4['estado']}")
            return t4["estado"] == "requiere_autorizacion"  # repetir no lo arregla
        if "erp" in fuentes and (base / "erp-ficticio.json").exists():
            como, resumen, notas = _contrastar(base, caso.lote.movimientos(), fuentes["erp"])
            recorrido.anotar("Contrastar con el ERP", como, resumen)
            c["pendientes"] += [{"proceso": "ERP", "id": i, "estado": "por revisar", "motivo": m, "quien": "Daniel"} for i, m in notas]
            informe += f"\n## Contraste con el ERP (ficticio)\n\n{como.capitalize()}: {resumen}.\n" + \
                "".join(f"\n- {i}: {m}." for i, m in notas) + ("\n" if notas else "")
        c.update(estado="con_pendientes" if c["pendientes"] else "completo", motivo="")
        return True

    try:
        for intento in range(politica["limites"]["reintentos"] + 1):
            try:
                if intentar():
                    break
            except Exception as error:  # cualquier fallo se anota; nunca se oculta ni se repite sin fin
                c.update(estado="fallido", motivo=f"{type(error).__name__}: {error}")
                recorrido.anotar("Ciclo", "falló", c["motivo"])
            if intento < politica["limites"]["reintentos"]:
                recorrido.anotar("Ciclo", "reintento", "un solo intento más")
    except CicloVencido:
        c.update(estado="fallido", motivo="se pasó del tiempo permitido")
        recorrido.anotar("Ciclo", "detenido", c["motivo"])
        claves = []
    if (salida / "registro.sqlite").exists():  # se cuenta lo escrito de verdad, aunque el ciclo fallara o se cortara
        contados = {lote for h in hechos for lote in json.loads((h / "cierre.json").read_text(encoding="utf-8"))["lotes"]}
        nuevos = {lote: filas for lote, filas in Caso(base, hoy).lote.entregados().items() if lote not in contados}
        c["lotes"] = {lote: len(filas) for lote, filas in nuevos.items()}
        detalle["escritos"] = [f for filas in nuevos.values() for f in filas]
        c["escritos"] = len(detalle["escritos"])
        if c["escritos"] and cortado and not c["propuestos"]:
            nota = f"{c['escritos']} movimientos: los escribió el ciclo que no alcanzó a cerrar"
            recorrido.anotar("Escritos antes del corte", "recuperado", nota)
            informe = f"> {nota}.\n\n" + informe
    c["pendientes"] += [{"proceso": "Correo", "id": r["archivo"], "estado": r["estado"], "motivo": r["motivo"], "quien": "Daniel"}
                        for r in c["correos"] if r["estado"] in ATENCION]
    ya = {(p["proceso"], p["id"]) for p in c["pendientes"]}
    c["pendientes"] += [{"proceso": "Bandeja", "id": r["archivo"], "estado": r["estado"], "motivo": r["motivo"], "quien": "Daniel"}
                        for r in recogida if r["estado"] in ATENCION and ("Bandeja", r["archivo"]) not in ya]
    if c["estado"] in ("completo", "sin_novedades") and any(r["estado"] in ATENCION for r in c["correos"]):
        c["estado"] = "con_pendientes"
    al_pasar("registrar")
    cierre = _registrar(registro, hechos, recorrido, inicio, informe, detalle, {
        **c, "modo": politica["modo"], "politica": politica["version"], "libro_maestro": "pendiente: lo copia Daniel",
        "entradas": _entradas(base, politica["modo"], hoy) if c["estado"] in ("completo", "con_pendientes", "sin_novedades") else {}})
    if c["estado"] not in ("fallido", "necesita_persona"):
        parcial = salida / ".vistos"
        parcial.write_text(json.dumps(sorted({*vistos, *claves})), encoding="utf-8")
        os.replace(parcial, ruta_vistos)
    marca.unlink()
    return cierre


def _registrar(registro, hechos, recorrido, inicio, informe, detalle, datos):
    """Agrega una carpeta nueva, encadenada con la anterior. Nunca cambia las que ya están."""
    numero = len(hechos) + 1
    anterior = huella(hechos[-1] / "cierre.json") if hechos else ""
    nombre = f"{numero:05d}-{inicio:%Y%m%d-%H%M%S}"
    registro.mkdir(exist_ok=True)
    temporal = registro / ".nuevo"
    shutil.rmtree(temporal, ignore_errors=True)
    temporal.mkdir()
    recorrido.anotar("Registrar", datos["estado"], datos["motivo"])
    if not informe:
        informe = f"# Ciclo {numero}: {datos['estado'].replace('_', ' ')}\n\nEnsayo con datos ficticios. {datos['motivo']}.\n\n" \
                  "No se escribió nada.\n"
    (temporal / "INFORME.md").write_text(informe, encoding="utf-8")
    (temporal / "RECORRIDO.md").write_text(recorrido.texto(numero), encoding="utf-8")
    (temporal / "detalle.json").write_text(json.dumps(detalle, default=str, ensure_ascii=False, indent=1), encoding="utf-8")
    cierre = {"numero": numero, "carpeta": nombre, "inicio": inicio.isoformat(timespec="seconds"),
              "fin": datetime.now().astimezone().isoformat(timespec="seconds"), **datos,
              "archivos": {n: huella(temporal / n) for n in ("INFORME.md", "RECORRIDO.md", "detalle.json")}, "anterior": anterior}
    (temporal / "cierre.json").write_text(json.dumps(cierre, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(temporal, registro / nombre)
    _indice(registro)
    return cierre


def _indice(registro):
    cierres = [json.loads((p / "cierre.json").read_text(encoding="utf-8")) for p in _cierres(registro)]
    ultimo = cierres[-1]
    lineas = ["# Historia del agente de Finanzas", "", "Ensayo con **datos ficticios**. Lo escribe el código al cerrar cada ciclo.", "",
              f"## Abierto al cierre del ciclo {ultimo['numero']}", "",
              *([f"- **{p['proceso']} · {p['id']}:** {p['motivo']} → {p['quien']}" for p in ultimo["pendientes"]] or ["Nada pendiente."]),
              "", f"Libro maestro: {ultimo['libro_maestro']}.", "", "## Ciclos", "",
              "| N.º | Inicio | Modo | Estado | Escritos | Pendientes | Detalle |", "|---|---|---|---|---|---|---|"]
    lineas += [f"| {c['numero']} | {c['inicio']} | {c['modo']} | {c['estado'].replace('_', ' ')} | {c['escritos']} | "
               f"{len(c['pendientes'])} | [informe]({c['carpeta']}/INFORME.md) · [recorrido]({c['carpeta']}/RECORRIDO.md) |"
               for c in reversed(cierres)]
    parcial = registro / ".INDICE.md"
    parcial.write_text("\n".join([*lineas, ""]), encoding="utf-8")
    os.replace(parcial, registro / "INDICE.md")


if __name__ == "__main__":
    lector = argparse.ArgumentParser()
    lector.add_argument("caso")
    lector.add_argument("--hoy", type=date.fromisoformat, default=date.today())
    lector.add_argument("--comprobar-politica", action="store_true")
    opciones = lector.parse_args()
    try:
        if opciones.comprobar_politica:
            p = leer_politica(opciones.caso)
            print(f"{p['disparador']['horario']}|{p['disparador']['zona']}|{p['modo']}")
            sys.exit(0)
        hecho = un_ciclo(opciones.caso, opciones.hoy)
    except PoliticaIncompleta as error:
        sys.exit(f"No enciende: {error}")
    print(f"Ciclo {hecho.get('numero', '-')}: {hecho['estado']}. Escritos: {hecho.get('escritos', 0)}. "
          f"Pendientes: {len(hecho.get('pendientes', []))}. {hecho.get('motivo', '')}".rstrip())
    sys.exit(1 if hecho["estado"] == "fallido" else 0)
