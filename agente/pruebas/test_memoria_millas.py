"""La memoria de millas: guarda cada movimiento una sola vez y recuerda qué meses ya se leyeron completos.

Datos inventados.
"""

import sqlite3

from memoria import Memoria

BOG_MDE = {"fecha": "2026-11-03", "concepto": "Vuelo  Avianca ", "ruta": ["BOG", "MDE"], "tiquete": "", "millas": 500}
BOG_CTG = {"fecha": "2026-11-12", "concepto": "Vuelo Avianca", "ruta": ["BOG", "CTG"], "tiquete": "1340000000001",
           "millas": 700}


def test_la_misma_lectura_dos_veces_no_duplica(tmp_path):
    memoria = Memoria(tmp_path / "memoria.sqlite")
    primera = memoria.guardar("lifemiles", [BOG_MDE, BOG_CTG], meses_completos=["2026-11"])
    segunda = memoria.guardar("lifemiles", [BOG_MDE, BOG_CTG], meses_completos=["2026-11"])
    assert (primera["nuevos"], segunda["nuevos"]) == (2, 0)
    assert segunda["ya_vistos"] == 2
    assert len(memoria.movimientos("lifemiles")) == 2


def test_dos_movimientos_iguales_el_mismo_dia_se_guardan_como_dos(tmp_path):
    memoria = Memoria(tmp_path / "memoria.sqlite")
    assert memoria.guardar("lifemiles", [BOG_MDE, dict(BOG_MDE)], meses_completos=[])["nuevos"] == 2
    assert memoria.guardar("lifemiles", [BOG_MDE, dict(BOG_MDE)], meses_completos=[])["nuevos"] == 0


def test_los_textos_se_normalizan_antes_de_comparar(tmp_path):
    memoria = Memoria(tmp_path / "memoria.sqlite")
    memoria.guardar("lifemiles", [BOG_MDE], meses_completos=[])
    otra_forma = {**BOG_MDE, "concepto": "vuelo avianca", "ruta": "BOG-MDE"}
    assert memoria.guardar("lifemiles", [otra_forma], meses_completos=[])["nuevos"] == 0
    guardado, = memoria.movimientos("lifemiles")
    assert guardado["ruta"] == ["BOG", "MDE"] and guardado["millas"] == 500


def test_lo_que_ya_se_leyo_se_recuerda_aunque_hoy_no_se_vea(tmp_path):
    memoria = Memoria(tmp_path / "memoria.sqlite")
    memoria.guardar("lifemiles", [BOG_MDE], meses_completos=["2026-11"])
    hoy = memoria.guardar("lifemiles", [], meses_completos=[])
    assert hoy["nuevos"] == 0
    assert [m["fecha"] for m in memoria.movimientos("lifemiles")] == ["2026-11-03"]
    assert memoria.meses_completos("lifemiles") == ["2026-11"]


def test_cada_programa_tiene_su_memoria(tmp_path):
    memoria = Memoria(tmp_path / "memoria.sqlite")
    memoria.guardar("lifemiles", [BOG_MDE], meses_completos=["2026-11"])
    assert memoria.movimientos("aadvantage") == [] and memoria.meses_completos("aadvantage") == []


def test_no_guarda_nombres_ni_textos_sueltos(tmp_path):
    ruta = tmp_path / "memoria.sqlite"
    Memoria(ruta).guardar("lifemiles", [BOG_MDE], meses_completos=[])
    with sqlite3.connect(ruta) as c:
        columnas = {fila[1] for fila in c.execute("PRAGMA table_info(movimientos)")}
    assert columnas == {"programa", "clave", "fecha", "mes", "concepto", "ruta", "tiquete", "millas",
                        "visto_primero", "visto_ultimo"}


def test_un_mes_completo_sin_movimientos_tambien_se_recuerda(tmp_path, monkeypatch):
    import agente_millas as agente
    monkeypatch.setattr(agente, "BASE", tmp_path)
    (tmp_path / "datos").mkdir()
    leida = {"filas": [BOG_MDE], "sinEntender": [], "mesesSinDetalle": ["2026-09"],
             "meses": {"2026-11": True, "2026-10": True, "2026-09": False}}
    recordado = agente._recordar({"modo": "lifemiles"}, leida)
    assert recordado["nuevos"] == 1 and recordado["mesesSinDetalle"] == ["2026-09"]
    assert Memoria(tmp_path / "datos/memoria-millas.sqlite").meses_completos("lifemiles") == ["2026-10", "2026-11"]


def test_la_memoria_solo_la_lee_el_usuario_del_equipo(tmp_path):
    ruta = tmp_path / "memoria.sqlite"
    Memoria(ruta)
    assert ruta.stat().st_mode & 0o777 == 0o600
