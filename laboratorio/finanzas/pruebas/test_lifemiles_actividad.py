"""El lector de la actividad de LifeMiles, sobre un texto inventado con la misma forma que la página."""

from lifemiles import leer_actividad

PAGINA = """Acumula millas
Tienes:
12,345
DIC 2026
Ocultar transacciones
Acumulaciones totales:
1,900
Cambio en saldo (desde Nov 30):   + LM 1,900
Banco Ejemplo
Ver detalles
Duplica todos los meses con club lifemiles
Suscribete ahora
400
Dic 14
AV 101, BOG-MDE, Tiquete 1340000000001
+
1,000
Dic 03
LR 202, MDE-BOG, Tiquete 1340000000002
+
500
NOV 2026
Ocultar transacciones
Acumulaciones totales:
800
Cambio en saldo (desde Oct 31):   + LM 800
Nov 12
AV 303, BOG-CTG, Tiquete 1340000000003
+
800
OCT 2026
Mostrar transacciones
Acumulaciones totales:
250
ENE 2027
Ocultar transacciones
Acumulaciones totales:
300
Dic 30
AV 404, CTG-BOG, Tiquete 1340000000004
+
300
"""


def test_lee_cada_vuelo_con_su_fecha_ruta_tiquete_y_millas():
    leida = leer_actividad(PAGINA)
    vuelos = [f for f in leida["filas"] if f["ruta"]]
    assert vuelos[0] == {"fecha": "2026-12-14", "concepto": "AV 101", "ruta": ["BOG", "MDE"],
                         "tiquete": "1340000000001", "millas": 1000}
    assert [v["fecha"] for v in vuelos] == ["2026-12-14", "2026-12-03", "2026-11-12", "2026-12-30"]


def test_un_vuelo_de_diciembre_en_la_seccion_de_enero_es_del_ano_anterior():
    assert leer_actividad(PAGINA)["filas"][-1]["fecha"] == "2026-12-30"


def test_los_movimientos_sin_fecha_cuentan_para_el_total_del_mes():
    leida = leer_actividad(PAGINA)
    banco, = [f for f in leida["filas"] if not f["ruta"]]
    assert banco == {"fecha": "2026-12-01", "concepto": "Banco Ejemplo (sin fecha en la página)", "ruta": None,
                     "tiquete": "", "millas": 400}


def test_un_mes_esta_completo_si_su_detalle_suma_el_total():
    leida = leer_actividad(PAGINA)
    assert leida["mesesSinDetalle"] == ["2026-10"]  # octubre está cerrado: no se ve su detalle
    assert leida["meses"] == {"2026-12": True, "2026-11": True, "2026-10": False, "2027-01": True}


def test_si_el_detalle_no_suma_el_total_el_mes_queda_incompleto():
    incompleta = PAGINA.replace("Acumulaciones totales:\n800", "Acumulaciones totales:\n900")
    assert "2026-11" in leer_actividad(incompleta)["mesesSinDetalle"]


def test_las_lineas_de_la_pagina_que_no_son_movimientos_no_estorban():
    assert leer_actividad(PAGINA)["sinEntender"] == []
