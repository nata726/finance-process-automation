"""Las categorías en QuickBooks desde el chat: el agente ve el lote y puede prepararlo, pero nunca lo aprueba."""

import json

import agente

import herramientas

LOTE = {"ruta": "categorias", "trabajo": "c-1", "estado": "esperando_aprobacion", "mensaje": "El lote está listo.",
        "desde": "2026-12-14", "hasta": "2026-12-20", "huella": "abc", "resumen": {"cambiar": 2, "sin_par": 1},
        "solo_en_quickbooks": 1, "aplicados": 0, "pendientes": 0, "detalle": {"csv": "/tmp/c.csv", "excel": "/tmp/c.xlsx"},
        "cambios": [], "filas": [{"gasto": "m-1", "estado": "cambiar", "motivo": "QuickBooks tiene otra cuenta.",
                                  "fecha": "2026-12-14", "comercio": "PAGO A PERSONA UNO", "tarjeta": "••1111",
                                  "categoria": "Comidas", "cuenta_actual": "6200", "cuenta_nueva": "6100", "qb": "q-1",
                                  "importe": "6.40"}]}


def test_ver_el_lote_trae_recuentos_y_filas_sin_importes_ni_comercios(monkeypatch):
    pedidos = []

    def pedir(metodo, ruta, **opciones):
        pedidos.append((metodo, ruta))
        return {"categorias": [{"trabajo": "c-1"}]} if ruta == "/trabajos" else LOTE
    monkeypatch.setattr(herramientas.conexion, "pedir", pedir)
    texto = herramientas.ver_categorias_quickbooks.invoke({})
    assert pedidos == [("GET", "/trabajos"), ("GET", "/trabajos/c-1")]
    salida = json.loads(texto)
    assert salida["resumen"] == {"cambiar": 2, "sin_par": 1} and salida["detalle"]["excel"] == "/tmp/c.xlsx"
    assert salida["filas"][0] == {"gasto": "m-1", "estado": "cambiar", "motivo": "QuickBooks tiene otra cuenta.",
                                  "fecha": "2026-12-14", "tarjeta": "••1111", "categoria": "Comidas",
                                  "cuenta_actual": "6200", "cuenta_nueva": "6100"}
    assert "6.40" not in texto and "PERSONA" not in texto and "aprobar" in salida["siguiente"].lower()


def test_sin_lotes_lo_dice(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: {"categorias": []})
    assert json.loads(herramientas.ver_categorias_quickbooks.invoke({}))["estado"] == "sin_lotes"


def test_preparar_pide_permiso_y_llama_al_servicio(monkeypatch):
    pedidos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: pedidos.append((m, r, o)) or LOTE)
    json.loads(herramientas.preparar_categorias_quickbooks.invoke({}))
    herramientas.preparar_categorias_quickbooks.invoke({"desde": "2026-12-01", "hasta": "2026-12-07"})
    assert pedidos[0] == ("POST", "/trabajos", {"data": {"ruta": "categorias"}})
    assert pedidos[1][2] == {"data": {"ruta": "categorias", "desde": "2026-12-01", "hasta": "2026-12-07"}}
    assert agente.PERMISOS.get("preparar_categorias_quickbooks") is True


def test_el_agente_no_tiene_ninguna_herramienta_para_aprobar_el_lote():
    nombres = {h.name for h in (*herramientas.GENERALES, *herramientas.DE_MILLAS)}
    assert {"ver_categorias_quickbooks", "preparar_categorias_quickbooks"} <= nombres
    # `decidir_reporte` solo acepta corridas de reportes («r-…») y pide permiso: ver test_corridas.py.
    assert [n for n in nombres if "aprobar" in n or "decidir" in n] == ["decidir_reporte"]
    assert "error" in herramientas.decidir_reporte.invoke({"trabajo": "c-1", "huella": "x", "accion": "aprobar"})
