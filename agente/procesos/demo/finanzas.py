"""Una sola entrada para los procesos de Finanzas que ya tienen modelo. Datos ficticios.

Quien conduce (una persona, una tarea programada, Hermes o un flujo propio) solo llama a
`Caso.correr`. Las reglas, los importes, la escritura y el informe son de este código.
Las decisiones se anotan con `decidir`, que es de la persona: ningún conductor la recibe.
"""

import argparse
import csv
import json
import os
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
for carpeta in ("comun", "procesos", "integraciones/conectores"):
    sys.path.insert(0, str(RAIZ / carpeta))

import t6  # noqa: E402
import t9  # noqa: E402
from t4 import Lote, huella  # noqa: E402
from t4_llc import LoteLLC  # noqa: E402
from tablas import DECISIONES, TablaNoReconocida, leer_tabla  # noqa: E402

AL_DIA = {"entregado", "sin_cambios"}
QUIEN = {"requiere_autorizacion": "Miki", "ocupado": "Nadie: esperar", "propuesta_invalidada": "Nadie: volver a correr"}


NOMBRES = {"en_revision": "en revisión", "por_verificar": "por verificar", "credito": "crédito", "por_volar": "por volar",
           "por_revisar": "por revisar", "pendiente_de_acceso": "pendiente de acceso", "sin_puntos": "sin puntos",
           "pendiente_de_acreditacion": "pendiente de acreditación"}


class NoDisponible(Exception):
    """El proceso no tiene código, y se dice qué falta."""


def catalogo():
    return json.loads((RAIZ / "procesos/catalogo.json").read_text(encoding="utf-8"))


def _guardar(ruta, texto):
    parcial = ruta.with_name(f".{ruta.name}")
    parcial.write_text(texto, encoding="utf-8")
    os.replace(parcial, ruta)


class Caso:
    """Una carpeta con `entrada/`, `politica.json`, `decisiones.csv` y `salida/`."""

    def __init__(self, base, hoy, salida=None):
        self.base, self.hoy = Path(base), hoy
        self.entrada, self.salida = self.base / "entrada", Path(salida or self.base / "salida")
        self.lote = self._formato()(self.entrada, self.salida, self.base / "politica.json", hoy)

    def _formato(self):
        """El archivo de reglas dice de qué formato son el extracto y el libro."""
        try:
            reglas = json.loads((self.entrada / "reglas.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return Lote  # el lote se detendrá al leerlas y dirá por qué
        return LoteLLC if reglas.get("formato") == "inflight-llc" else Lote

    def correr(self, cual="todo"):
        if cual not in ("todo", "t4", "t9", "t6", "viajes"):
            ficha = next((p for p in catalogo() if p["id"] == cual), None)
            raise NoDisponible(f"{ficha['nombre']}: {ficha['estado']}. Falta: {ficha['falta']} ({ficha['resuelve']})."
                               if ficha else f"«{cual}» no está en el catálogo")
        # T9 y T6 leen lo que T4 deja escrito. Si T4 no está al día, esperan.
        recien = self.lote.ultimo() if cual == "viajes" else None
        resultado = {"t4": self.lote.publicar() if cual in ("todo", "t4") else self.lote.preparar()}
        filas = resultado["t4"].get("filas", [])
        if recien and resultado["t4"]["estado"] == "sin_cambios":
            resultado["t4"] = recien  # el conductor publicó justo antes: el informe cuenta lo que se escribió
        al_dia = resultado["t4"]["estado"] in AL_DIA
        espera = {"estado": "en_espera", "motivo": "la categorización no está al día"}
        if cual != "t4":
            resultado.update(self._viajes(cual, filas) if al_dia else
                             {p: espera for p in ("t9", "t6") if cual in ("todo", "viajes", p)})
        resultado["verificacion"] = self.lote.verificar()
        self.salida.mkdir(parents=True, exist_ok=True)
        _guardar(self.salida / "resultado.json", json.dumps(resultado, default=str, ensure_ascii=False, indent=1))
        _guardar(self.salida / "INFORME.md", informe(resultado, self))
        return resultado

    def _viajes(self, cual, filas):
        movimientos = self.lote.movimientos()
        pendientes = self.lote.para_viajes([f for f in filas if f["disposicion"] == "pendiente"])
        hechos = {}

        def intentar(proceso, hacer):
            try:
                hechos[proceso] = hacer()
            except (TablaNoReconocida, csv.Error, OSError, KeyError, ValueError) as error:
                hechos[proceso] = {"estado": "detenido", "motivo": str(error)}
        programas, decisiones, reservas = {}, [], []
        try:
            ruta = self.entrada / "programas.json"
            programas = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}
            decisiones = leer_tabla(self.base / "decisiones.csv", DECISIONES)
            reservas = leer_tabla(self.entrada / "reservas.csv", t6.RESERVAS)
        except (TablaNoReconocida, csv.Error, ValueError) as error:
            return {p: {"estado": "detenido", "motivo": str(error)} for p in ("t9", "t6") if cual in ("todo", "viajes", p)}
        aerolineas = programas.get("aerolineas", {})
        intentar("t9", lambda: t9.evaluar(
            leer_tabla(self.entrada / "avisos.csv", t9.AVISOS) + t6.cancelados(reservas, movimientos), movimientos,
            pendientes, decisiones, self.hoy, programas.get("plazo_devolucion_dias"), aerolineas))
        en_t9 = {c["id"] for c in hechos["t9"].get("casos", []) if c["estado"] != "recibido"}
        intentar("t6", lambda: t6.evaluar(
            movimientos, reservas, leer_tabla(self.entrada / "evidencia.csv", t6.EVIDENCIA), aerolineas, decisiones,
            self.hoy, programas.get("margen_dias"), en_t9))
        return {p: v for p, v in hechos.items() if cual in ("todo", "viajes", p)}

    def decidir(self, proceso, id_, decision, referencia, motivo, quien):
        """Anota lo que decidió una persona. Los conductores no tienen esta función."""
        if proceso not in DECISIONES["proceso"] or decision not in DECISIONES["decision"] or not quien:
            raise ValueError("la decisión no es válida")
        resultado = json.loads((self.salida / "resultado.json").read_text(encoding="utf-8"))
        r = resultado.get(proceso, {})
        lista = r.get("casos" if proceso == "t9" else "vuelos", []) if proceso != "t4" else \
            [f for f in r.get("filas", []) if f["disposicion"] == "pendiente"] + r.get("dudas", [])
        if id_ not in {x["id"] for x in lista}:
            raise ValueError(f"«{id_}» no está en la lista de {proceso}")
        ruta = self.base / "decisiones.csv"
        nueva = not ruta.exists()
        with open(ruta, "a", encoding="utf-8", newline="") as archivo:
            escritor = csv.writer(archivo)
            if nueva:
                escritor.writerow(DECISIONES)
            escritor.writerow([proceso, id_, decision, referencia, motivo, quien])


# --- Informe ------------------------------------------------------------------------------

def _celda(texto):
    return str(texto).replace("|", "/").replace("\n", " ")


def _tabla(encabezado, filas):
    return ["| " + " | ".join(encabezado) + " |", "|" + "---|" * len(encabezado),
            *("| " + " | ".join(map(_celda, f)) + " |" for f in filas)]


def _motivo(f):
    """Con reglas numeradas se dice cuál y de qué movimiento se trata; el identificador solo no le sirve a una persona."""
    return f"{f['descripcion'][:40]}: {f['motivo']} [{f['regla']}]" if f.get("regla") else f["motivo"]


def repasar(resultado):
    """Ordena el resultado en resumen, pendientes, terminado y señales."""
    pendientes, hechos, resumen = [], [], []
    t4 = resultado["t4"]
    filas = t4.get("filas", [])
    nuevas = [f for f in filas if f["disposicion"] == "nuevo"]
    if t4["estado"] in AL_DIA:
        resumen.append(f"- **Categorización:** {len(nuevas) if t4['estado'] == 'entregado' else 0} movimientos escritos en la "
                       f"copia, {sum(f['disposicion'] == 'repetido' for f in filas)} ya estaban.")
        hechos += [("Categorización", f["id"] or "sin id", f"escrito como {f['categoria']}", f["motivo"])
                   for f in nuevas if t4["estado"] == "entregado"]
    else:
        resumen.append(f"- **Categorización: no terminó** ({t4['estado']}). {t4.get('motivo', 'La copia no cambió')}.")
        pendientes.append(("Categorización", "el lote", t4["estado"], t4.get("motivo", "no se escribió nada"),
                           QUIEN.get(t4["estado"], "Daniel")))
    pendientes += [("Categorización", f["id"] or "sin id", "pendiente", _motivo(f), "Nadie: esperar" if f.get("regla") in
                    ("R-002", "R-003") else "Daniel") for f in filas if f["disposicion"] == "pendiente"]
    pendientes += [("Categorización", f["id"], "por revisar", f"{f['descripcion'][:40]}: {'; '.join(f['dudas'])}", "Daniel")
                   for f in t4.get("dudas", [])]
    for proceso, nombre, lista, abiertos in (("t9", "Vuelos cancelados", "casos", t9.ABIERTOS),
                                             ("t6", "Millas", "vuelos", t6.ABIERTOS)):
        if proceso not in resultado:
            continue
        r = resultado[proceso]
        if r["estado"] != "hecho":
            resumen.append(f"- **{nombre}: no se revisó.** {r['motivo']}.")
            pendientes.append((nombre, "la lista", r["estado"], r["motivo"], "Daniel"))
            continue
        quedan = [x for x in r[lista] if x["estado"] in abiertos]
        resumen.append(f"- **{nombre}:** {len(r[lista])} revisados, {len(quedan)} abiertos.")
        for x in r[lista]:
            motivo = x["motivo"] + (f" (abono {x['abono']})" if x.get("abono") else "") + \
                (f" — mirar en {x['enlace']}" if x.get("enlace") else "")
            if x in quedan:
                pendientes.append((nombre, x["id"], NOMBRES.get(x["estado"], x["estado"]), f"{motivo} [{x['regla']}]",
                                   "Nadie: esperar" if x["estado"] in ("por_volar", "pendiente") else "Daniel"))
            else:
                hechos.append((nombre, x["id"], x["estado"], f"{motivo} [{x['regla']}]"))
    return {"resumen": resumen, "pendientes": pendientes, "hechos": hechos,
            "senales": resultado.get("t9", {}).get("senales", [])}


def informe(resultado, caso):
    """Lo escribe el código a partir del resultado. Un modelo de lenguaje no interviene."""
    resumen, pendientes, hechos, senales = repasar(resultado).values()
    comprobaciones = resultado["verificacion"].get("comprobaciones", {})
    lineas = [f"# Informe del {caso.hoy}", "", "Ensayo con **datos ficticios**. Lo escribió el código, no un modelo de lenguaje.",
              "", "## En resumen", "", *resumen, "", "## Pendiente", ""]
    lineas += _tabla(("Proceso", "Id", "Estado", "Por qué", "Quién sigue"), pendientes) if pendientes else ["Nada pendiente."]
    if senales:
        lineas += ["", "## Para mirar", "", *(f"- {s['id']}: {s['motivo']} [{s['regla']}]" for s in senales)]
    lineas += ["", "## Terminado", "", *(_tabla(("Proceso", "Id", "Resultado", "Detalle"), hechos) if hechos else ["Nada nuevo."]),
               "", "## Comprobaciones de la copia", "",
               *([f"- {'Sí' if v else '**NO**'}: {k}." for k, v in comprobaciones.items()] or ["- Todavía no hay copia."]),
               "- Pendiente: recalcular las fórmulas al abrir el libro en Excel."]
    if caso.lote.copia.exists():
        lineas.append(f"- Huella de la copia: `{huella(caso.lote.copia)[:16]}`.")
    return "\n".join([*lineas, "", "Las reglas son una **propuesta**: ninguna está validada por Daniel ni por Miki.", ""])


# --- Terminal -----------------------------------------------------------------------------

def main():
    lector = argparse.ArgumentParser(prog="finanzas.sh", description="Procesos de Finanzas con datos ficticios.")
    ordenes = lector.add_subparsers(dest="orden", required=True)
    ordenes.add_parser("catalogo", help="qué existe y qué falta en cada reporte y en lo que está en pausa")
    correr = ordenes.add_parser("correr", help="t4, t9, t6 o todo")
    correr.add_argument("proceso")
    ver = ordenes.add_parser("informe", help="muestra el último informe")
    decidir = ordenes.add_parser("decidir", help="anota la decisión de una persona")
    for argumento in ("proceso", "id", "decision"):
        decidir.add_argument(argumento)
    decidir.add_argument("--referencia", default="", help="el abono que se confirma")
    decidir.add_argument("--motivo", default="")
    decidir.add_argument("--quien", required=True)
    for o in (correr, ver, decidir):
        o.add_argument("--caso", required=True)
        o.add_argument("--hoy", type=date.fromisoformat, default=date.today())
    op = lector.parse_args()
    if op.orden == "catalogo":
        print("\n".join(_tabla(("Proceso", "Nombre", "Estado", "Existe", "Falta", "Lo resuelve", "Preguntas"),
                               [(p["proceso"], p["nombre"], p["estado"], p["existe"], p["falta"], p["resuelve"], p["preguntas"])
                                for p in catalogo()])))
        return 0
    caso = Caso(op.caso, op.hoy)
    try:
        if op.orden == "correr":
            resultado = caso.correr(op.proceso)
        elif op.orden == "decidir":
            caso.decidir(op.proceso, op.id, op.decision, op.referencia, op.motivo, op.quien)
            print("Anotado. Vuelve a correr para ver el efecto.")
            return 0
        print((caso.salida / "INFORME.md").read_text(encoding="utf-8"))
    except (NoDisponible, ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 2
    return 0 if op.orden == "informe" or all(
        r["estado"] in AL_DIA | {"hecho"} for p, r in resultado.items() if p != "verificacion") else 1


if __name__ == "__main__":
    sys.exit(main())
