"""El reporte de gastos desde el chat: solo recuentos. Sin importes, sin personas y sin nombres de comercios."""

import json

from langchain_core.messages import AIMessage
from langgraph.store.memory import InMemoryStore
from test_nucleo import Guion

import agente
import herramientas

REPORTE = {"estado": "listo", "archivo": "export.csv", "exportado": "2026-12-21T16:00", "ilegibles": 1,
           "columnas_sin_reconocer": [], "columnas_que_faltan": [], "desde": "2026-11-01", "hasta": "2026-12-31",
           "total": {"gastos": 7, "con_recibo": 2, "sin_recibo": 4, "espera_cargo": 1, "con_po": 3, "sin_po": 4,
                     "con_categoria": 6, "sin_categoria": 1}, "descartados": 1, "otros_estados": 0,
           "por_tarjeta_y_mes": [{"tarjeta": "1111", "mes": "2026-11", "gastos": 2, "sin_recibo": 1, "sin_po": 1}],
           "comercios_sin_recibo": [{"comercio": "PAGO A PERSONA UNO", "gastos": 3}],
           "cruce": {"adobe": {"emparejado": 1, "sin_factura": 2}}}


def test_el_reporte_llega_con_recuentos_y_sin_comercios_ni_personas(monkeypatch):
    pedidos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: pedidos.append((m, r, o)) or REPORTE)
    texto = herramientas.ver_reporte_gastos.invoke({"desde": "2026-11-01", "hasta": "2026-12-31"})
    assert pedidos == [("GET", "/gastos/reporte", {"params": {"desde": "2026-11-01", "hasta": "2026-12-31"}})]
    salida = json.loads(texto)
    assert salida["total"]["sin_po"] == 4 and salida["por_tarjeta_y_mes"][0]["tarjeta"] == "••1111"
    assert salida["cruce"] == {"adobe": {"emparejado": 1, "sin_factura": 2}}
    assert salida["comercios_distintos_sin_recibo"] == 1 and "PERSONA" not in texto and "comercios_sin_recibo" not in salida


def test_con_exportar_deja_el_detalle_en_la_carpeta_y_devuelve_las_rutas(monkeypatch):
    pedidos = []

    def pedir(metodo, ruta, **opciones):
        pedidos.append((metodo, ruta, opciones))
        return REPORTE if metodo == "GET" else {"estado": "listo", "filas": 8, "csv": "/tmp/g.csv", "excel": "/tmp/g.xlsx"}
    monkeypatch.setattr(herramientas.conexion, "pedir", pedir)
    monkeypatch.setattr(herramientas.conexion, "abrir_en_finder", lambda ruta: None)
    salida = json.loads(herramientas.ver_reporte_gastos.invoke({"desde": "2026-11-01", "hasta": "2026-12-31", "exportar": True}))
    assert pedidos[1] == ("POST", "/gastos/reporte/exportar", {"json": {"desde": "2026-11-01", "hasta": "2026-12-31"}})
    assert salida["archivos"] == {"csv": "/tmp/g.csv", "excel": "/tmp/g.xlsx"}


def test_sin_exportacion_devuelve_el_mensaje_tal_cual(monkeypatch):
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: {"estado": "sin_exportacion", "mensaje": "No hay una exportación."})
    salida = json.loads(herramientas.ver_reporte_gastos.invoke({"desde": "2026-11-01", "hasta": "2026-12-31"}))
    assert salida == {"estado": "sin_exportacion", "mensaje": "No hay una exportación."}


def test_el_agente_tiene_la_herramienta_y_no_pide_permiso_para_leer():
    nombres = []

    class Mira(Guion):
        def bind_tools(self, tools, **_):
            nombres.extend(getattr(t, "name", None) or (t.get("name") if isinstance(t, dict) else "") for t in tools)
            return self
    agente.construir(model=Mira(messages=iter([AIMessage(content="ok")])), store=InMemoryStore()).invoke(
        {"messages": [{"role": "user", "content": "hola"}]})
    assert "ver_reporte_gastos" in nombres and "ver_reporte_gastos" not in agente.PERMISOS


# --- Los recibos pendientes por titular, a hoy -------------------------------------------------------------------

PENDIENTES = {"estado": "listo", "archivo": "export.csv", "exportado": "2026-12-21T16:00", "ilegibles": 0,
              "columnas_que_faltan": [], "total": {"titulares": 2, "sin_recibo": 4, "espera_cargo": 1, "con_recibo_bajado": 1},
              "titulares": [{"titular": "Titular 1", "tarjetas": 1, "sin_recibo": 3, "con_recibo_bajado": 1, "espera_cargo": 0,
                             "por_mes": {"2026-11": 1, "2026-12": 2}},
                            {"titular": "Titular 2", "tarjetas": 1, "sin_recibo": 1, "con_recibo_bajado": 0, "espera_cargo": 1,
                             "por_mes": {"2026-12": 1}}],
              "por_mes": {"2026-11": 1, "2026-12": 3}, "sin_titular": 0, "otros_estados": 0}
EXCEL = {"estado": "listo", "excel": "/tmp/p.xlsx", "titulares": 2, "sin_recibo": 4, "listos_para_subir": 1}


def test_los_pendientes_por_titular_llegan_con_recuentos_el_archivo_y_su_fecha(monkeypatch):
    pedidos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: pedidos.append((m, r, o)) or PENDIENTES)
    salida = json.loads(herramientas.ver_recibos_pendientes.invoke({}))
    assert pedidos == [("GET", "/gastos/pendientes", {})]
    assert salida["total"] == {"titulares": 2, "sin_recibo": 4, "espera_cargo": 1, "con_recibo_bajado": 1}
    assert salida["titulares"][0] == PENDIENTES["titulares"][0] and salida["por_mes"] == {"2026-11": 1, "2026-12": 3}
    assert (salida["archivo"], salida["exportado"]) == ("export.csv", "2026-12-21T16:00")
    assert "segun_el_modulo" in salida  # la advertencia de que el recuento dice lo que dice el módulo


def test_con_exportar_deja_el_excel_de_pendientes_y_devuelve_la_ruta(monkeypatch):
    pedidos, abiertos = [], []

    def pedir(metodo, ruta, **opciones):
        pedidos.append((metodo, ruta, opciones))
        return PENDIENTES if metodo == "GET" else EXCEL
    monkeypatch.setattr(herramientas.conexion, "pedir", pedir)
    monkeypatch.setattr(herramientas.conexion, "abrir_en_finder", abiertos.append)
    salida = json.loads(herramientas.ver_recibos_pendientes.invoke({"exportar": True}))
    assert pedidos[1] == ("POST", "/gastos/pendientes/exportar", {})
    assert salida["archivo_de_trabajo"] == {"excel": "/tmp/p.xlsx", "listos_para_subir": 1} and abiertos == ["/tmp/p.xlsx"]


def test_los_pendientes_sin_exportacion_devuelven_el_mensaje_y_no_piden_el_excel(monkeypatch):
    pedidos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: pedidos.append(m) or {
        "estado": "sin_exportacion", "mensaje": "No hay una exportación."})
    salida = json.loads(herramientas.ver_recibos_pendientes.invoke({"exportar": True}))
    assert salida == {"estado": "sin_exportacion", "mensaje": "No hay una exportación."} and pedidos == ["GET"]


def test_el_agente_tiene_la_herramienta_de_pendientes_y_no_pide_permiso_para_leer():
    assert herramientas.ver_recibos_pendientes in herramientas.GENERALES
    assert "ver_recibos_pendientes" not in agente.PERMISOS


def test_lo_que_no_es_un_pendiente_claro_llega_al_chat(monkeypatch):
    listas = {"por_revisar": {"reabierto": 1}, "aparte": {"interes": 2}, "confirmados_sin_recibo": 3,
              "sin_titular_por_tarjeta": [{"tarjeta": "••1111", "sin_recibo": 1}]}
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: {**PENDIENTES, **listas})
    salida = json.loads(herramientas.ver_recibos_pendientes.invoke({}))
    assert {k: salida.get(k) for k in listas} == listas
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: {**REPORTE, "por_revisar": 2, "confirmados_sin_recibo": 1})
    salida = json.loads(herramientas.ver_reporte_gastos.invoke({"desde": "2026-11-01", "hasta": "2026-12-31"}))
    assert (salida["por_revisar"], salida["confirmados_sin_recibo"]) == (2, 1)


def test_los_avisos_de_lectura_llegan_al_chat(monkeypatch):
    avisos = {"repetidos": 1, "iguales_sin_id": 2, "ids_en_conflicto": 3}
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: {**(PENDIENTES if "pendientes" in r else REPORTE), **avisos})
    for salida in (herramientas.ver_recibos_pendientes.invoke({}),
                   herramientas.ver_reporte_gastos.invoke({"desde": "2026-11-01", "hasta": "2026-12-31"})):
        assert {k: json.loads(salida).get(k) for k in avisos} == avisos
    cruce = {"proveedor": "adobe", "estado": "listo", "filas": [], "vinculos_antiguos": 1}
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda m, r, **o: cruce)
    assert json.loads(herramientas.ver_cruce_facturas.invoke({}))["vinculos_antiguos"] == 1
