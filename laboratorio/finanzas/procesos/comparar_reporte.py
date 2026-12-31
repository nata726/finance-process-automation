"""Compara el recuento del módulo de gastos con el reporte del Project Manager y dice por qué no coinciden. Sin modelo.

    uv run python procesos/comparar_reporte.py CORTE.csv REPORTE.xlsx [--salida CARPETA]

Los dos tienen que ser del mismo día y de la misma compañía. El reporte puede traer solo los totales (Titular, Pendientes)
o una fila por cargo (Titular, Fecha, Importe y, si están, Comercio y Tarjeta). El formato es una propuesta hasta ver el real.

- Con detalle, cada diferencia es un cargo con su causa probable. Con totales, la causa es solo posible.
- Lo que no encaja en ninguna causa queda «sin explicar» y la prueba no pasa.
- En pantalla salen recuentos. Los nombres y los importes van solo en el Excel, fuera del repositorio.
- Un cargo que estaba resuelto y volvió a faltar cuenta aquí como pendiente: un solo corte no lo distingue.
"""

import argparse
import csv
from collections import Counter
from datetime import date, datetime
from pathlib import Path

from control_saldos import numero
from gastos_csv import AMBIGUA, _fecha, falta_declarar, leer
from openpyxl import Workbook, load_workbook
from reporte_gastos import REVISAR, nombre_del_titular

MARGEN = 3  # días entre la fecha del módulo y la del reporte, como la guía del Project Manager
REPOSITORIO = Path(__file__).resolve().parents[3]
LOCAL = Path(__file__).resolve().parents[1] / "salidas"  # nunca se versiona
# Causa → qué significa y quién la resuelve. Es la tabla de la «Prueba mínima» del modelo.
CAUSAS = {
    "ya_en_el_libro": ("El libro ya tiene el recibo, o el Project Manager lo cerró", "Project Manager confirma; Tecnología corrige el módulo"),
    "sin_regla": ("Es un pago de tarjeta, un interés o un reembolso: falta la regla (P-64)", "Project Manager"),
    "repetido": ("Distinta cantidad del mismo cargo: fila repetida o dos compras iguales", "Project Manager"),
    "titular": ("Distinto titular: tarjeta sin persona en el módulo, o nombre escrito distinto", "Project Manager; Tecnología asigna la tarjeta"),
    "por_revisar": ("El módulo lo tiene por revisar y el reporte lo cuenta: falta la regla (PM-1.3)", "Project Manager"),
    "otra_hora": ("El módulo ya no lo espera: los dos se sacaron a distinta hora", "Project Manager"),
    "otro_periodo": ("Está fuera de las fechas del corte", "Project Manager"),
    "sin_explicar": ("Sin explicar: no encaja en ninguna causa conocida", "Responsable del proyecto"),
}
NOMBRES = {"titular": ("titular", "persona", "cardholder"), "pendientes": ("pendientes", "sin recibo", "recibos pendientes"),
           "fecha": ("fecha", "date"), "comercio": ("comercio", "merchant", "expense"), "tarjeta": ("tarjeta", "card", "account"),
           "importe": ("importe", "amount", "valor")}


# --- Leer el reporte --------------------------------------------------------------------------------------------------

def _tabla(ruta):
    if ruta.suffix.lower() == ".csv":
        with open(ruta, encoding="utf-8-sig", newline="") as archivo:
            return list(csv.reader(archivo))
    libro = load_workbook(ruta, read_only=True, data_only=True)
    return [list(f) for f in libro.worksheets[0].iter_rows(values_only=True)]


def leer_reporte(ruta):
    encabezados, *filas = _tabla(Path(ruta)) or [[]]
    lugar = {campo: i for i, e in enumerate(encabezados) for campo, nombres in NOMBRES.items()
             if str(e or "").strip().lower() in nombres}
    detalle = {"titular", "fecha", "importe"} <= set(lugar)
    if not detalle and not {"titular", "pendientes"} <= set(lugar):
        raise SystemExit("El reporte tiene que traer las columnas Titular y Pendientes, o Titular, Fecha e Importe.")
    salida = []
    for n, fila in enumerate(filas, start=2):
        def de(campo, fila=fila):
            valor = fila[lugar[campo]] if campo in lugar and lugar[campo] < len(fila) else None
            return "" if valor is None else valor
        titular = nombre_del_titular(de("titular"))
        if titular.casefold() == "total" or not any(str(c or "").strip() for c in fila):
            continue
        if not detalle:
            cuantos = numero(de("pendientes"))
            if cuantos is None or cuantos != int(cuantos):
                raise SystemExit(f"Fila {n} del reporte: los pendientes no son un número entero.")
            salida.append({"titular": titular, "pendientes": int(cuantos)})
            continue
        cruda, importe = de("fecha"), numero(de("importe"))
        fecha = cruda.date().isoformat() if isinstance(cruda, datetime) else _fecha(cruda)
        if fecha in (None, AMBIGUA) or importe is None:
            raise SystemExit(f"Fila {n} del reporte: la fecha o el importe no se entienden. Escribe la fecha como año-mes-día.")
        salida.append({"titular": titular, "fecha": fecha, "importe": str(abs(importe)), "comercio": str(de("comercio")),
                       "tarjeta": str(de("tarjeta"))[-4:]})
    return {"detalle": detalle, "filas": salida}


# --- Comparar ---------------------------------------------------------------------------------------------------------

def _quien(nombre):
    return nombre_del_titular(nombre).casefold()


def _dias(a, b):
    return abs((date.fromisoformat(a) - date.fromisoformat(b)).days)


def _es_el_mismo(gasto, fila):
    return (abs(numero(gasto["importe"])) == numero(fila["importe"]) and _dias(gasto["fecha"], fila["fecha"]) <= MARGEN
            and (not fila["tarjeta"] or not gasto["tarjeta"] or fila["tarjeta"] == gasto["tarjeta"]))


def _parejas(gastos, filas):
    """Uno a uno, primero la fecha más cercana y, a igual fecha, el mismo titular."""
    posibles = sorted((_dias(g["fecha"], f["fecha"]), _quien(g["persona"]) != _quien(f["titular"]), i, j)
                      for i, g in enumerate(gastos) for j, f in enumerate(filas) if _es_el_mismo(g, f))
    por_gasto, por_fila = {}, {}
    for _, _, i, j in posibles:
        if i not in por_gasto and j not in por_fila:
            por_gasto[i], por_fila[j] = j, i
    return por_gasto, por_fila


def _diferencia(causa, titular, lado, cuantos=1, certeza="probable", cargo=None):
    cargo = cargo or {}
    return {"causa": causa, "titular": titular or "Sin titular", "lado": lado, "cuantos": cuantos, "certeza": certeza,
            **{c: str(cargo.get(c) or "").lstrip("-") if c == "importe" else cargo.get(c, "") for c in ("fecha", "comercio", "tarjeta", "importe")}}


def _con_detalle(gastos, pendientes, filas):
    def igual(x):
        return numero(x["importe"]).copy_abs(), x["fecha"]
    por_gasto, por_fila = _parejas(pendientes, filas)
    unidos, unidas = {igual(pendientes[i]) for i in por_gasto}, {igual(filas[j]) for j in por_fila}
    for i, g in enumerate(pendientes):
        if i in por_gasto:
            if _quien(g["persona"]) != _quien(filas[por_gasto[i]]["titular"]):
                yield _diferencia("titular", filas[por_gasto[i]]["titular"], "los dos", cargo=g)
        else:
            causa = "sin_regla" if g["tipo"] != "cargo" else "repetido" if igual(g) in unidos else "ya_en_el_libro"
            yield _diferencia(causa, nombre_del_titular(g["persona"]), "solo el módulo", cargo=g)
    sueltas = [f for j, f in enumerate(filas) if j not in por_fila]
    otros = [g for g in gastos if g["recibo"] != "falta"]
    _, con_otro = _parejas(otros, sueltas)
    fechas = [g["fecha"] for g in gastos]
    for j, f in enumerate(sueltas):
        if igual(f) in unidas:
            causa = "repetido"
        elif j in con_otro:
            causa = "por_revisar" if otros[con_otro[j]]["trato"] in REVISAR else "otra_hora"
        else:
            causa = "sin_explicar" if fechas and min(fechas) <= f["fecha"] <= max(fechas) else "otro_periodo"
        yield _diferencia(causa, f["titular"], "solo el reporte", cargo=f)


def _con_totales(gastos, pendientes, titulares):
    def cuenta(cuales):
        return Counter(_quien(g["persona"]) for g in cuales)
    aparte, revisar = cuenta(g for g in pendientes if g["tipo"] != "cargo"), cuenta(g for g in gastos if g["trato"] in REVISAR)
    sin_persona = cuenta(pendientes)[""]
    solo_modulo = [t for t in titulares if t["titular"] and not t["en_reporte"]]
    for t in titulares:
        quien, diferencia = _quien(t["titular"]), t["modulo"] - t["reporte"]
        if not quien:
            continue
        otro = next((m for m in solo_modulo if m["modulo"] == t["reporte"]), None) if t["en_reporte"] and not t["modulo"] else None
        if otro:  # nadie con ese nombre en el módulo, y alguien con los mismos pendientes que no está en el reporte
            solo_modulo.remove(otro)
            t["explicado"] = otro["explicado"] = True
            yield _diferencia("titular", t["titular"], "los dos", t["reporte"], "posible")
    for t in titulares:
        quien, diferencia = _quien(t["titular"]), t["modulo"] - t["reporte"]
        if not quien or t.get("explicado"):
            continue
        lado, resto = ("solo el módulo" if diferencia > 0 else "solo el reporte"), abs(diferencia)
        partes = [("sin_regla", aparte[quien])] if diferencia > 0 else [("por_revisar", revisar[quien]), ("titular", sin_persona)]
        for causa, hay in (*partes, ("ya_en_el_libro" if diferencia > 0 else "sin_explicar", resto)):
            if parte := min(resto, hay):
                resto -= parte
                sin_persona -= parte if causa == "titular" else 0
                yield _diferencia(causa, t["titular"], lado, parte, "posible")
    en_reporte = sum(t["reporte"] for t in titulares if not _quien(t["titular"]))
    if sin_persona > en_reporte:
        yield _diferencia("titular", "", "solo el módulo", sin_persona - en_reporte, "posible")
    elif en_reporte > cuenta(pendientes)[""]:
        yield _diferencia("sin_explicar", "", "solo el reporte", en_reporte - cuenta(pendientes)[""], "posible")


def comparar(gastos, reporte):
    """`gastos`: los del lector. `reporte`: el de `leer_reporte`. Trae nombres e importes: es para el Excel."""
    pendientes, filas = [g for g in gastos if g["recibo"] == "falta"], reporte["filas"]
    modulo, del_reporte, nombres = Counter(_quien(g["persona"]) for g in pendientes), Counter(), {}
    for nombre, cuantos in [*((g["persona"], 0) for g in pendientes), *((f["titular"], f.get("pendientes", 1)) for f in filas)]:
        nombres.setdefault(_quien(nombre), nombre_del_titular(nombre))
        del_reporte[_quien(nombre)] += cuantos
    nombrados = {_quien(f["titular"]) for f in filas}
    titulares = [{"titular": nombres[q], "modulo": modulo[q], "reporte": del_reporte[q], "en_reporte": q in nombrados} for q in sorted(nombres)]
    diferencias = list(_con_detalle(gastos, pendientes, filas) if reporte["detalle"] else _con_totales(gastos, pendientes, titulares))
    sin_explicar = sum(d["cuantos"] for d in diferencias if d["causa"] == "sin_explicar")
    return {"titulares": titulares, "diferencias": diferencias, "sin_explicar": sin_explicar, "coincide": not diferencias,
            "pasa": not sin_explicar, "total": {"modulo": len(pendientes), "reporte": sum(del_reporte.values())}}


# --- Escribir ---------------------------------------------------------------------------------------------------------

def escribir(resultado, carpeta, ahora=None):
    carpeta = Path(carpeta).resolve()
    if carpeta.is_relative_to(REPOSITORIO) and not carpeta.is_relative_to(LOCAL):
        raise SystemExit("El resultado lleva nombres e importes: no puede quedar dentro del repositorio. Usa --salida con otra carpeta.")
    causas = Counter()
    for d in resultado["diferencias"]:
        causas[d["causa"]] += d["cuantos"]
    hojas = {
        "Resumen": [["Qué", "Cuántos", "Quién lo resuelve"], ["Pendientes en el módulo", resultado["total"]["modulo"], None],
                    ["Pendientes en el reporte", resultado["total"]["reporte"], None],
                    *[[CAUSAS[c][0], n, CAUSAS[c][1]] for c, n in causas.most_common()]],
        "Por titular": [["Titular", "En el módulo", "En el reporte", "Diferencia"],
                        *[[t["titular"] or "Sin titular", t["modulo"], t["reporte"], t["modulo"] - t["reporte"]] for t in resultado["titulares"]]],
        "Diferencias": [["Titular", "Dónde está", "Cuántos", "Fecha", "Comercio", "Tarjeta", "Importe", "Causa", "Certeza", "Quién lo resuelve"],
                        *[[d["titular"], d["lado"], d["cuantos"], d["fecha"], d["comercio"], d["tarjeta"], d["importe"], CAUSAS[d["causa"]][0],
                           d["certeza"], CAUSAS[d["causa"]][1]] for d in resultado["diferencias"]]]}
    libro = Workbook()
    libro.remove(libro.active)
    for titulo, tabla in hojas.items():
        hoja = libro.create_sheet(titulo)
        for n, fila in enumerate(tabla, start=1):
            for m, valor in enumerate(fila, start=1):
                celda = hoja.cell(row=n, column=m, value=valor)
                if isinstance(valor, str):
                    celda.data_type = "s"  # un nombre que empiece por «=» es texto, no una fórmula
    carpeta.mkdir(parents=True, exist_ok=True)
    ruta = carpeta / f"comparacion-{(ahora or datetime.now()).strftime('%Y-%m-%d-%H%M%S')}.xlsx"
    libro.save(ruta)
    return ruta, causas


def main(argumentos=None):
    pide = argparse.ArgumentParser(description="Compara el recuento del módulo con el reporte del Project Manager.")
    pide.add_argument("corte", type=Path)
    pide.add_argument("reporte", type=Path)
    pide.add_argument("--salida", type=Path, help="por defecto, la carpeta del reporte")
    datos = pide.parse_args(argumentos)
    for ruta in (datos.corte, datos.reporte):
        if not ruta.is_file():
            raise SystemExit(f"No está el archivo {ruta.name}.")
    leido = leer(datos.corte)
    if aclarar := falta_declarar(leido):
        raise SystemExit(aclarar)
    if leido["ilegibles"] or not leido["gastos"]:
        raise SystemExit("El corte no trae cargos o tiene filas que no se pueden leer: no sirve para comparar.")
    resultado = comparar(leido["gastos"], leer_reporte(datos.reporte))
    ruta, causas = escribir(resultado, datos.salida or datos.reporte.parent)
    print(f"Pendientes: {resultado['total']['modulo']} en el módulo y {resultado['total']['reporte']} en el reporte.")
    for causa, n in causas.most_common():
        print(f"  {n:>4}  {CAUSAS[causa][0]}")
    print("Coincide todo." if resultado["coincide"] else "Cada diferencia tiene una causa; falta que la confirme quien corresponde."
          if resultado["pasa"] else f"No pasa: hay {resultado['sin_explicar']} sin explicar.")
    print(f"Detalle: {ruta}")
    return 0 if resultado["pasa"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
