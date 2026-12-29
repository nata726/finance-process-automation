"""El normalizador de millas: convierte cada movimiento en columnas limpias y fijas. Datos inventados."""

from normalizar_millas import COLUMNAS, normalizar, normalizar_todo


def fila(concepto, millas, fecha="2026-12-02", ruta=None, tiquete=""):
    return {"fecha": fecha, "concepto": concepto, "ruta": ruta, "tiquete": tiquete, "millas": millas}


def test_un_vuelo_se_separa_en_aerolinea_numero_origen_y_destino():
    n = normalizar(fila("av 235", 325, ruta=["MEX", "MDE"], tiquete="1340000000001"))
    assert {k: n[k] for k in ("tipo", "aerolinea", "vuelo", "origen", "destino", "tiquete", "millas", "naturaleza")} == {
        "tipo": "vuelo", "aerolinea": "AV", "vuelo": "235", "origen": "MEX", "destino": "MDE",
        "tiquete": "1340000000001", "millas": 325, "naturaleza": "acumulación"}
    assert n["descripcion"] == "Vuelo AV 235 MEX-MDE" and n["fecha_exacta"] == "sí"


def test_codigos_de_aerolinea_con_numero():
    n = normalizar(fila("2K 56", 183, ruta="BOG-PTY"))
    assert (n["aerolinea"], n["vuelo"], n["origen"], n["destino"]) == ("2K", "56", "BOG", "PTY")


def test_un_aliado_sin_fecha_queda_marcado_como_fecha_aproximada():
    n = normalizar(fila("banco ejemplo (sin fecha en la pagina)", 497, fecha="2026-01-01"))
    assert (n["tipo"], n["aliado"], n["fecha_exacta"], n["mes"]) == ("aliado", "Banco Ejemplo", "no", "2026-01")
    assert n["descripcion"] == "Acumulación con Banco Ejemplo"


def test_una_redencion_trae_su_pnr():
    n = normalizar(fila("redencion aerea av pnr abc12x", -2440, fecha="2026-02-27"))
    assert (n["tipo"], n["aerolinea"], n["referencia"], n["naturaleza"], n["millas"]) == (
        "redención", "AV", "ABC12X", "redención", -2440)


def test_un_reverso_trae_la_actividad_y_la_fecha_que_reversa():
    n = normalizar(fila("cancelacion de acumulacion con banco ejemplo - 24-apr-2026 actividad act000000001", -145,
                        fecha="2026-06-10"))
    assert (n["tipo"], n["aliado"], n["referencia"], n["fecha_referida"], n["naturaleza"]) == (
        "reverso", "Banco Ejemplo", "ACT000000001", "2026-04-24", "reverso")


def test_lo_que_no_se_reconoce_queda_como_otro_con_su_texto():
    n = normalizar(fila("algo nuevo de la pagina", 10))
    assert (n["tipo"], n["descripcion"]) == ("otro", "algo nuevo de la pagina")


def test_lineas_del_mismo_tiquete_y_tramo_se_marcan_para_revisar_sin_borrarlas():
    filas = normalizar_todo([
        fila("av 235", 325, ruta=["MEX", "MDE"], tiquete="1340000000001"),
        fila("av 235", 3250, ruta=["MEX", "MDE"], tiquete="1340000000001"),
        fila("av 8441", 150, ruta=["ADZ", "MDE"], tiquete="1340000000002"),
    ])
    assert len(filas) == 3
    assert [f["lineas_mismo_tramo"] for f in filas] == [2, 2, 1]
    assert "revisar" in filas[0]["nota"] and filas[2]["nota"] == ""


def test_todas_las_filas_tienen_las_mismas_columnas_en_orden():
    filas = normalizar_todo([fila("av 1", 1, ruta=["BOG", "MDE"]), fila("redencion aerea av pnr x1y2z3", -1)])
    assert all(list(f) == COLUMNAS for f in filas)


def test_ordena_por_fecha():
    filas = normalizar_todo([fila("av 2", 1, fecha="2026-12-02", ruta=["A", "B"]),
                             fila("av 1", 1, fecha="2026-01-17", ruta=["C", "D"])])
    assert [f["fecha"] for f in filas] == ["2026-01-17", "2026-12-02"]
