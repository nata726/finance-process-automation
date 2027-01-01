"""La exportación de millas: escribe CSV y Excel desde la memoria, sin que el modelo toque las cifras. Datos inventados."""

import csv
import json
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

import exportar
import httpx
from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "integraciones" / "puntos"))
from memoria import Memoria  # noqa: E402

MOVS = [{"fecha": "2026-11-21", "concepto": "AV 234", "ruta": ["MDE", "MEX"], "tiquete": "1340000000001", "millas": 2620},
        {"fecha": "2026-12-01", "concepto": "Banco Ejemplo (sin fecha en la página)", "ruta": None, "tiquete": "",
         "millas": 649}]
SOBRE = {"trabajo": "m-abc", "estado": "completado", "mensaje": "0 de 1 vuelos tienen sus puntos registrados.",
         "resumen": {"vuelos": 1, "registrados": 0, "leidas": 2, "nuevas": 0},
         "resultados": [{"vuelo": "2026-11-20  BOG-MDE", "resultado": "No registrado",
                         "motivo": "No aparece en la cuenta. Se puede reclamar hasta el 2027-11-20."}]}
AHORA = datetime(2026, 12, 18, 9, 30)


def memoria(tmp_path):
    ruta = tmp_path / "memoria.sqlite"
    Memoria(ruta).guardar("lifemiles", MOVS, ["2026-11", "2026-12"])
    return ruta


def test_escribe_csv_y_excel_con_las_mismas_cifras_de_la_memoria(tmp_path):
    movimientos, meses = exportar.leer_memoria(memoria(tmp_path))
    rutas = exportar.escribir(tmp_path / "salida", SOBRE, movimientos, meses, ahora=AHORA)
    assert Path(rutas["excel"]).name == "millas-2026-12-18-0930.xlsx"
    with open(rutas["movimientos"], encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    assert [(f["fecha"], f["tipo"], f["origen"], f["destino"], f["tiquete"], f["millas"]) for f in filas] == [
        ("2026-11-21", "vuelo", "MDE", "MEX", "1340000000001", "2620"), ("2026-12-01", "aliado", "", "", "", "649")]
    assert filas[1]["aliado"] == "Banco Ejemplo" and filas[1]["fecha_exacta"] == "no"
    libro = load_workbook(rutas["excel"])
    hoja = libro["Movimientos"]
    titulos = [c.value for c in hoja[1]]
    assert titulos[:4] == ["fecha", "fecha_exacta", "mes", "tipo"] and "lineas_mismo_tramo" in titulos
    tiquete = hoja.cell(row=2, column=titulos.index("tiquete") + 1)
    assert tiquete.value == "1340000000001" and tiquete.data_type == "s"  # el tiquete como texto
    assert hoja.cell(row=2, column=titulos.index("millas") + 1).value == 2620
    assert libro["Vuelos"]["B2"].value == "No registrado"
    assert libro["Resumen"]["A2"].value == "m-abc"


def test_los_csv_traen_marca_para_que_excel_lea_las_tildes(tmp_path):
    movimientos, meses = exportar.leer_memoria(memoria(tmp_path))
    con_tildes = {**SOBRE, "resultados": [{"vuelo": "2026-11-20  BOG-MDE", "resultado": "No registrado",
                                           "motivo": "No aparece; reclámalo antes del año."}]}
    rutas = exportar.escribir(tmp_path, con_tildes, movimientos, meses, ahora=AHORA)
    assert Path(rutas["movimientos"]).read_bytes().startswith(b"\xef\xbb\xbf")
    assert "reclámalo antes del año" in Path(rutas["vuelos"]).read_text(encoding="utf-8-sig")


def test_sin_trabajo_toma_el_ultimo_de_millas_completado(tmp_path):
    ruta = tmp_path / "millas.sqlite"
    with sqlite3.connect(ruta) as c:
        c.execute("CREATE TABLE trabajos (trabajo TEXT, programa TEXT, estado TEXT, mensaje TEXT, resumen TEXT, "
                  "resultados TEXT, aviso_url TEXT, creado TEXT)")
        c.executemany("INSERT INTO trabajos (trabajo, estado, creado) VALUES (?, ?, ?)",
                      [("m-viejo", "completado", "2026-12-17T01:00:00"), ("m-nuevo", "completado", "2026-12-18T01:00:00"),
                       ("m-detenido", "detenido", "2026-12-18T02:00:00")])
    assert exportar.ultimo_trabajo(ruta) == "m-nuevo"


def test_sin_direccion_de_drive_lo_dice_y_no_falla(tmp_path):
    assert exportar.subir({"excel": str(tmp_path / "x.xlsx")}, url="", clave="c") == {"drive": "pendiente"}


def test_sube_cada_archivo_al_webhook_con_su_clave(tmp_path):
    archivo = tmp_path / "millas.xlsx"
    archivo.write_bytes(b"datos")
    vistos = []

    def responder(pedido):
        vistos.append(pedido)
        return httpx.Response(200, json={"enlace": "https://drive.example/archivo"})

    salida = exportar.subir({"excel": str(archivo)}, url="https://n8n.example/webhook/finanzas-subir", clave="clave-x",
                            transporte=httpx.MockTransport(responder))
    assert salida == {"drive": [{"archivo": "millas.xlsx", "enlace": "https://drive.example/archivo"}]}
    assert vistos[0].headers["Authorization"] == "Bearer clave-x"
    assert b'filename="millas.xlsx"' in vistos[0].read()


def test_la_herramienta_escribe_abre_y_no_pasa_cifras_por_el_modelo(tmp_path, monkeypatch):
    import herramientas
    monkeypatch.setattr(herramientas.millas, "MEMORIA_MILLAS", memoria(tmp_path))
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: SOBRE)
    monkeypatch.setattr(exportar, "CARPETA", tmp_path / "Millas")
    abiertos = []
    monkeypatch.setattr(exportar, "abrir_en_finder", abiertos.append)
    monkeypatch.delenv("N8N_SUBIR_URL", raising=False)
    monkeypatch.setenv("AGENTE_CLAVE", "clave-de-prueba")
    salida = json.loads(herramientas.exportar_millas.invoke({"trabajo": "m-abc"}))
    assert Path(salida["archivos"]["excel"]).exists() and abiertos == [salida["archivos"]["excel"]]
    assert salida["drive"] == "pendiente"
    assert "2620" not in json.dumps(salida)  # al modelo solo le llegan rutas y recuentos


def test_revisar_aadvantage_sin_actividad_dice_que_hacer_y_no_llama_al_servicio(tmp_path, monkeypatch):
    import herramientas
    monkeypatch.setattr(herramientas.millas, "ACTIVIDAD_AADVANTAGE", tmp_path)
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: (_ for _ in ()).throw(AssertionError("no debe llamar")))
    salida = json.loads(herramientas.revisar_aadvantage.invoke({}))
    assert salida["estado"] == "falta_actividad" and "no abre el sitio" in salida["mensaje"]


def test_revisar_aadvantage_manda_la_actividad_mas_reciente(tmp_path, monkeypatch):
    import herramientas
    (tmp_path / "actividad-2026-12-17-2000.txt").write_text("vieja")
    reciente = tmp_path / "actividad-2026-12-18-0900.txt"
    reciente.write_text("12/02/2026 MIA-DFW 1,200 miles")
    import os
    os.utime(reciente, (9999999999, 9999999999))
    vistos = []
    monkeypatch.setattr(herramientas.millas, "ACTIVIDAD_AADVANTAGE", tmp_path)
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: vistos.append(k) or {"trabajo": "m-1", "estado": "completado"})
    salida = json.loads(herramientas.revisar_aadvantage.invoke({}))
    assert salida["estado"] == "completado" and vistos[0]["files"]["archivo"][0] == reciente.name
    assert "MIA-DFW" not in json.dumps(salida)  # el texto copiado no vuelve al modelo


def test_para_drive_van_solo_los_movimientos_y_el_mismo_contenido_da_el_mismo_archivo(tmp_path):
    movimientos, _ = exportar.leer_memoria(memoria(tmp_path))
    uno = exportar.para_drive(tmp_path / "a", movimientos, ahora=AHORA)
    otro = exportar.para_drive(tmp_path / "b", movimientos, ahora=datetime(2026, 12, 18, 9, 31))
    assert [Path(r).name for r in uno] == ["LifeMiles-2026-12-18-0930.csv", "LifeMiles-2026-12-18-0930.xlsx"]
    assert load_workbook(uno[1]).sheetnames == ["Movimientos"]  # ni vuelos ni resumen: esos no salen de la cuenta
    assert [Path(r).read_bytes() for r in uno] == [Path(r).read_bytes() for r in otro]


def test_subir_a_drive_pide_permiso_y_no_pasa_cifras(tmp_path, monkeypatch):
    import agente

    import herramientas
    assert "subir_millas_a_drive" in agente.PERMISOS
    monkeypatch.setattr(herramientas.millas, "MEMORIA_MILLAS", memoria(tmp_path))
    monkeypatch.setattr(exportar, "CARPETA", tmp_path / "Millas")
    vistos = []
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: vistos.append((a, k)) or {"estado": "completado"})
    salida = json.loads(herramientas.subir_millas_a_drive.invoke({}))
    assert salida["estado"] == "completado" and salida["movimientos"] == 2 and "2620" not in json.dumps(salida)
    assert vistos[0][0] == ("POST", "/millas/drive") and [Path(n).suffix for n in vistos[0][1]["json"]["archivos"]] == [".csv", ".xlsx"]


def test_subir_a_drive_sin_movimientos_no_llama_al_servicio(tmp_path, monkeypatch):
    import herramientas
    monkeypatch.setattr(herramientas.millas, "MEMORIA_MILLAS", tmp_path / "no-hay.sqlite")
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda *a, **k: (_ for _ in ()).throw(AssertionError("no debe llamar")))
    assert "error" in json.loads(herramientas.subir_millas_a_drive.invoke({}))
