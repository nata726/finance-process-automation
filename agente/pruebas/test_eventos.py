"""Lo que n8n le cuenta al servicio (errores de sus ejecuciones) y la lista que incluye las millas."""

import sqlite3
import sys
from datetime import date
from pathlib import Path

from starlette.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from servicio.app import crear_app  # noqa: E402

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}


def _cliente(tmp_path):
    return TestClient(crear_app(tmp_path, CLAVE, hoy=lambda: date(2026, 12, 18),
                                lector_millas=object(), avisar=lambda *_: None, avisos_permitidos=()))


def test_un_error_de_n8n_queda_registrado_y_se_puede_consultar(tmp_path):
    cliente = _cliente(tmp_path)
    r = cliente.post("/eventos", headers=CON_CLAVE, json={
        "workflow": "Finanzas · Flujo principal", "ejecucion": "1234", "nodo": "Pedir revisión de millas",
        "mensaje": "connect ECONNREFUSED", "hora": "2026-12-18T09:00:00Z"})
    assert r.status_code == 200 and r.json()["registrado"] is True
    eventos = cliente.get("/eventos", headers=CON_CLAVE).json()["eventos"]
    assert len(eventos) == 1
    assert eventos[0]["nodo"] == "Pedir revisión de millas"
    assert eventos[0]["workflow"] == "Finanzas · Flujo principal"
    assert eventos[0]["recibido"]


def test_los_eventos_piden_la_clave(tmp_path):
    cliente = _cliente(tmp_path)
    assert cliente.post("/eventos", json={"mensaje": "x"}).status_code == 401
    assert cliente.get("/eventos").status_code == 401


def test_lo_largo_se_recorta_y_lo_que_no_es_json_se_rechaza(tmp_path):
    cliente = _cliente(tmp_path)
    cliente.post("/eventos", headers=CON_CLAVE, json={"mensaje": "x" * 5000, "nodo": "y" * 5000})
    evento = cliente.get("/eventos", headers=CON_CLAVE).json()["eventos"][0]
    assert len(evento["mensaje"]) <= 500 and len(evento["nodo"]) <= 200
    assert cliente.post("/eventos", headers=CON_CLAVE, content=b"no es json").status_code == 422


def test_los_eventos_salen_del_mas_nuevo_al_mas_viejo_y_desde_una_hora(tmp_path):
    cliente = _cliente(tmp_path)
    for n in range(3):
        cliente.post("/eventos", headers=CON_CLAVE, json={"mensaje": f"error {n}", "hora": f"2026-12-18T0{n}:00:00Z"})
    eventos = cliente.get("/eventos", headers=CON_CLAVE).json()["eventos"]
    assert [e["mensaje"] for e in eventos] == ["error 2", "error 1", "error 0"]
    desde = cliente.get("/eventos?desde=2026-12-18T01:00:00Z", headers=CON_CLAVE).json()["eventos"]
    assert [e["mensaje"] for e in desde] == ["error 2", "error 1"]


def test_la_lista_de_trabajos_incluye_las_millas(tmp_path):
    cliente = _cliente(tmp_path)
    with sqlite3.connect(tmp_path / "millas" / "millas.sqlite") as c:
        c.execute("INSERT INTO trabajos (trabajo, programa, estado, mensaje, resumen, resultados, creado) "
                  "VALUES ('m-prueba0001', 'lifemiles', 'completado', '', '{}', '[]', '2026-12-18T08:00:00')")
    respuesta = cliente.get("/trabajos", headers=CON_CLAVE).json()
    assert [t["trabajo"] for t in respuesta["millas"]] == ["m-prueba0001"]
    assert "trabajos" in respuesta
    assert cliente.get("/trabajos?estado=completado", headers=CON_CLAVE).json()["millas"][0]["estado"] == "completado"


def test_n8n_cuenta_entradas_notificaciones_y_ejecuciones_y_se_filtran_por_tipo(tmp_path):
    cliente = _cliente(tmp_path)
    for datos in ({"tipo": "entrada", "ruta": "extractos", "remitente": "banco@ejemplo.com", "mensaje_id": "m1",
                   "trabajo": "t-1", "hora": "2026-12-18T09:00:00Z"},
                  {"tipo": "notificacion", "estado": "enviada", "trabajo": "t-1", "hora": "2026-12-18T09:01:00Z"},
                  {"tipo": "ejecucion", "estado": "fin", "ejecucion": "99", "hora": "2026-12-18T09:02:00Z"},
                  {"mensaje": "timeout", "nodo": "Enviar al agente", "hora": "2026-12-18T09:03:00Z"}):
        assert cliente.post("/eventos", headers=CON_CLAVE, json=datos).status_code == 200
    entradas = cliente.get("/eventos?tipo=entrada", headers=CON_CLAVE).json()["eventos"]
    assert [(e["ruta"], e["remitente"], e["mensaje_id"], e["trabajo"]) for e in entradas] == [
        ("extractos", "banco@ejemplo.com", "m1", "t-1")]
    assert cliente.get("/eventos?tipo=notificacion", headers=CON_CLAVE).json()["eventos"][0]["estado"] == "enviada"
    errores = cliente.get("/eventos?tipo=error", headers=CON_CLAVE).json()["eventos"]
    assert [e["nodo"] for e in errores] == ["Enviar al agente"]
    assert len(cliente.get("/eventos", headers=CON_CLAVE).json()["eventos"]) == 4


def test_un_tipo_desconocido_se_rechaza(tmp_path):
    cliente = _cliente(tmp_path)
    assert cliente.post("/eventos", headers=CON_CLAVE, json={"tipo": "cualquiera"}).status_code == 422


def test_la_tabla_vieja_se_migra_sin_perder_los_errores(tmp_path):
    (tmp_path).mkdir(exist_ok=True)
    with sqlite3.connect(tmp_path / "eventos.sqlite") as c:
        c.execute("CREATE TABLE eventos (id INTEGER PRIMARY KEY, workflow TEXT, ejecucion TEXT, nodo TEXT, "
                  "mensaje TEXT, hora TEXT, recibido TEXT)")
        c.execute("INSERT INTO eventos (workflow, nodo, mensaje, hora, recibido) VALUES "
                  "('Flujo principal', 'Enviar al agente', '502', '2026-12-17T10:00:00Z', '2026-12-17T10:00:01Z')")
    eventos = _cliente(tmp_path).get("/eventos?tipo=error", headers=CON_CLAVE).json()["eventos"]
    assert [e["mensaje"] for e in eventos] == ["502"]
