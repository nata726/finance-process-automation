"""Dos exportaciones sucesivas del módulo de gastos: qué se conserva entre un corte y el siguiente. Datos inventados.

Son pruebas de caracterización: fijan lo que el lector y el recuento hacen hoy cuando llega un segundo corte, para
saber qué falta antes de usar una exportación real. Las que empiezan por `test_hoy_` describen un vacío conocido, no
un comportamiento deseado: cuando el vacío se cierre, esa prueba cambia.

Lo que aquí no se puede probar porque no existe todavía: dónde se guardan las decisiones de una persona entre dos
cortes, y la comparación con el reporte del Project Manager en una misma fecha.
"""

import csv
import os
import random

from gastos_csv import leer, mas_reciente
from reporte_gastos import pendientes_por_titular

ENCABEZADOS = ["ID", "Date", "Expense", "Account", "Person", "Category", "PO", "Amount", "Currency", "Status", "Source"]
FALTA, TIENE = "Waiting for the receipt", "Matched"


def fila(ident, fecha, comercio, tarjeta, persona, importe, estado, moneda="USD"):
    return [ident, fecha, comercio, tarjeta, persona, "", "", importe, moneda, estado, "Bank charge"]


def corte(carpeta, nombre, filas, encabezados=ENCABEZADOS):
    ruta = carpeta / nombre
    with open(ruta, "w", encoding="utf-8-sig", newline="") as archivo:
        csv.writer(archivo).writerows([encabezados, *filas])
    return ruta


PRIMERO = [
    fila("x-001", "2026-11-03", "COMERCIO UNO", "1111", "Persona Uno", "-10.00", FALTA),
    fila("x-002", "2026-11-04", "COMERCIO DOS", "1111", "Persona Uno", "-20.00", FALTA),
    fila("", "2026-11-05", "COMERCIO TRES", "2222", "Persona Dos", "-30.00", FALTA),
    fila("", "2026-11-05", "COMERCIO TRES", "2222", "Persona Dos", "-30.00", FALTA),
    fila("", "2026-11-06", "COMERCIO CUATRO", "2222", "Persona Dos", "-40.00", TIENE),
]
NUEVA = fila("x-003", "2026-11-10", "COMERCIO CINCO", "1111", "Persona Uno", "-50.00", FALTA)


def ids(leido):
    return sorted(g["id"] for g in leido["gastos"])


def test_el_segundo_corte_conserva_los_identificadores_del_primero_y_solo_agrega_lo_nuevo(tmp_path):
    antes = leer(corte(tmp_path, "c1.csv", PRIMERO))
    despues = leer(corte(tmp_path, "c2.csv", [NUEVA, *PRIMERO]))
    assert set(ids(antes)) < set(ids(despues))
    assert set(ids(despues)) - set(ids(antes)) == {"x-003"}


def test_leer_dos_veces_el_mismo_corte_no_cambia_nada(tmp_path):
    ruta = corte(tmp_path, "c1.csv", PRIMERO)
    assert leer(ruta) == leer(ruta)


def test_el_orden_de_las_filas_no_cambia_ningun_identificador(tmp_path):
    antes = leer(corte(tmp_path, "c1.csv", PRIMERO))
    revuelto = PRIMERO[:]
    random.Random(7).shuffle(revuelto)
    assert ids(leer(corte(tmp_path, "c2.csv", revuelto))) == ids(antes)


def test_dos_compras_iguales_siguen_siendo_dos_en_el_segundo_corte_y_una_tercera_no_las_mueve(tmp_path):
    iguales = [g["id"] for g in leer(corte(tmp_path, "c1.csv", PRIMERO))["gastos"] if g["comercio"] == "COMERCIO TRES"]
    assert len(iguales) == 2 and len(set(iguales)) == 2
    tercera = fila("", "2026-11-05", "COMERCIO TRES", "2222", "Persona Dos", "-30.00", FALTA)
    despues = [g["id"] for g in leer(corte(tmp_path, "c2.csv", [tercera, *PRIMERO]))["gastos"]
               if g["comercio"] == "COMERCIO TRES"]
    assert len(despues) == 3 and set(iguales) < set(despues)


def test_el_recibo_que_llega_despues_cambia_el_estado_y_no_el_identificador(tmp_path):
    antes = leer(corte(tmp_path, "c1.csv", PRIMERO))
    con_recibo = [fila("x-001", "2026-11-03", "COMERCIO UNO", "1111", "Persona Uno", "-10.00", TIENE), *PRIMERO[1:]]
    despues = leer(corte(tmp_path, "c2.csv", con_recibo))
    assert ids(despues) == ids(antes)
    assert {g["id"]: g["recibo"] for g in despues["gastos"]}["x-001"] == "tiene"
    assert (pendientes_por_titular(antes["gastos"])["total"]["sin_recibo"],
            pendientes_por_titular(despues["gastos"])["total"]["sin_recibo"]) == (4, 3)


def test_hoy_entre_dos_compras_iguales_no_se_sabe_cual_recibio_el_recibo(tmp_path):
    """Límite de la huella: las dos filas son idénticas, así que el número de repetición solo las cuenta."""
    una_con_recibo = [PRIMERO[0], PRIMERO[1], PRIMERO[2],
                      fila("", "2026-11-05", "COMERCIO TRES", "2222", "Persona Dos", "-30.00", TIENE), PRIMERO[4]]
    antes = leer(corte(tmp_path, "c1.csv", PRIMERO))
    despues = leer(corte(tmp_path, "c2.csv", una_con_recibo))
    assert ids(despues) == ids(antes)
    estados = sorted(g["recibo"] for g in despues["gastos"] if g["comercio"] == "COMERCIO TRES")
    assert estados == ["falta", "tiene"]


def test_hoy_un_corte_mas_nuevo_y_truncado_reemplaza_al_anterior_sin_aviso(tmp_path):
    """Vacío conocido: nada compara un corte con el anterior, así que uno incompleto pasa por completo."""
    completo = corte(tmp_path, "c1.csv", PRIMERO)
    truncado = corte(tmp_path, "c2.csv", PRIMERO[:2])
    os.utime(completo, (1_000, 1_000))
    os.utime(truncado, (2_000, 2_000))
    assert mas_reciente(tmp_path) == truncado
    leido = leer(truncado)
    avisos = {clave: leido[clave] for clave in ("ilegibles", "repetidos", "iguales_sin_id", "ids_en_conflicto", "faltan")}
    assert avisos == {"ilegibles": 0, "repetidos": 0, "iguales_sin_id": 0, "ids_en_conflicto": 0, "faltan": []}
    assert pendientes_por_titular(leido["gastos"])["total"]["sin_recibo"] == 2


def test_hoy_sin_columna_de_persona_el_recuento_no_se_puede_repartir_por_titular(tmp_path):
    """Si la exportación real trae los encabezados de pantalla, sin titular, todo lo pendiente queda sin dueño."""
    sin_persona = [e for e in ENCABEZADOS if e != "Person"]
    filas = [[celda for celda, e in zip(f, ENCABEZADOS) if e != "Person"] for f in PRIMERO]
    leido = leer(corte(tmp_path, "c1.csv", filas, sin_persona))
    assert "persona" in leido["faltan"]
    pendientes = pendientes_por_titular(leido["gastos"])
    assert pendientes["total"]["titulares"] == 0 and pendientes["sin_titular"] == pendientes["total"]["sin_recibo"] == 4
