"""La prueba de concepto de recibos: el corte, el Excel y la comprobación del libro. Datos inventados."""

import csv
import re
import sys
from datetime import date
from pathlib import Path

import pytest
from openpyxl import Workbook, load_workbook

CARPETA = Path(__file__).resolve().parents[1] / "procesos" / "analitica" / "recibos"
sys.path.insert(0, str(CARPETA))
import prueba_recibos as pr

FALTA = pr.SITUACION["falta"]


def exportar(tmp_path, filas, nombre="e.csv", encabezados=pr.ENCABEZADOS):
    ruta = tmp_path / nombre
    with open(ruta, "w", encoding="utf-8-sig", newline="") as archivo:
        csv.writer(archivo).writerows([encabezados, *filas])
    return ruta


@pytest.fixture
def con_corte(tmp_path):
    salida = tmp_path / "salida"
    assert pr.main(["--salida", str(salida), "corte", "1"]) == 0
    return salida


def test_los_pendientes_son_los_de_la_exportacion_contados_aparte(con_corte):
    crudos = [f for f in pr.exportacion(1) if f[9] == "Waiting for the receipt"]
    corte = pr.leer_corte(con_corte / "actual.csv")
    assert sum(f["situacion"] == FALTA for f in corte) == len(crudos) == int(corte[0]["pendientes"])
    for titular, cuenta in pr.por_titular(corte).items():
        assert sum(cuenta.values()) == sum(f[4] == titular for f in crudos)


def test_el_excel_dice_lo_mismo_que_el_corte(con_corte):
    libro = load_workbook(con_corte / "Reporte de recibos pendientes.xlsx")
    esperado = {t: sum(c.values()) for t, c in pr.por_titular(pr.leer_corte(con_corte / "actual.csv")).items()}
    filas = list(libro["Resumen"].iter_rows(min_row=5, max_row=4 + len(esperado), values_only=True))
    assert {f[0]: f[1] for f in filas} == esperado
    assert libro["Detalle"].max_row - 1 == sum(esperado.values())
    assert "Recibos" in libro["Detalle"].tables
    assert [f[1] for f in libro["Control"].iter_rows(values_only=True)][-1] == "Coinciden"


def test_dos_compras_iguales_sin_identificador_son_dos(con_corte):
    assert sum(f["comercio"] == "TAXI DE PRUEBA" and f["fecha"] == "2026-12-10" and f["importe"] == "12.00"
               for f in pr.leer_corte(con_corte / "actual.csv")) == 2


def test_un_estado_desconocido_no_se_vuelve_pendiente(con_corte):
    assert [f["situacion"] for f in pr.leer_corte(con_corte / "actual.csv") if f["id"] == "p-063"] == ["Por revisar"]


def test_en_el_segundo_corte_se_van_los_recibos_que_llegaron_y_no_se_duplica_nada(con_corte, capsys):
    antes = {f["id"]: f for f in pr.leer_corte(con_corte / "actual.csv")}
    assert pr.main(["--salida", str(con_corte), "corte", "2"]) == 0
    filas = pr.leer_corte(con_corte / "actual.csv")
    despues = {f["id"]: f for f in filas}
    assert len(despues) == len(filas) == len(antes) + 6
    assert sum(antes[i]["situacion"] == FALTA and despues[i]["situacion"] == "Tiene recibo" for i in antes) == 5
    assert "Recibos que llegaron: 5" in capsys.readouterr().out


def test_repetir_el_corte_o_cambiar_el_orden_no_cambia_nada(con_corte, tmp_path):
    antes = (con_corte / "actual.csv").read_bytes()
    pr.publicar(exportar(tmp_path, pr.exportacion(1)[::-1]), pr.FECHAS[1], con_corte)
    assert (con_corte / "actual.csv").read_bytes() == antes


@pytest.mark.parametrize("dano", ["vacia", "truncada", "sin_columna", "importe", "vieja", "futura"])
def test_un_corte_danado_no_reemplaza_al_anterior(con_corte, tmp_path, dano):
    filas, encabezados, dia = pr.exportacion(1), pr.ENCABEZADOS, pr.FECHAS[1]
    if dano == "vacia":
        filas = []
    elif dano == "truncada":
        filas = filas[:20]
    elif dano == "sin_columna":
        filas, encabezados = [f[:4] + f[5:] for f in filas], [e for e in encabezados if e != "Person"]
    elif dano == "importe":
        filas[0][7] = "no es un número"
    elif dano == "vieja":
        dia = date(2026, 12, 20)
    else:
        filas.append(["p-999", "2027-01-01", *filas[0][2:]])
    antes = [(p.name, p.read_bytes()) for p in sorted(con_corte.glob("*.*"))]
    with pytest.raises(pr.CorteRechazado):
        pr.publicar(exportar(tmp_path, filas, encabezados=encabezados), dia, con_corte)
    assert [(p.name, p.read_bytes()) for p in sorted(con_corte.glob("*.*"))] == antes


def test_no_escribe_dentro_del_repositorio(capsys):
    dentro = pr.REPO / "no-debe-existir"
    assert pr.main(["--salida", str(dentro), "corte", "1"]) == 1
    assert not dentro.exists()


def test_comprobar_distingue_un_libro_igual_de_uno_viejo(con_corte, tmp_path):
    libro = Workbook()
    libro.active.append(["titular", "Pendientes"])
    for titular, cuenta in pr.por_titular(pr.leer_corte(con_corte / "actual.csv")).items():
        libro.active.append([titular, sum(cuenta.values())])
    ruta = tmp_path / "libro.xlsx"
    libro.save(ruta)
    assert pr.comprobar(ruta, con_corte) == []
    pr.main(["--salida", str(con_corte), "corte", "2"])
    assert pr.comprobar(ruta, con_corte)
    Workbook().save(ruta)
    assert "no se encontró" in pr.comprobar(ruta, con_corte)[0]


def test_las_consultas_usan_los_mismos_nombres_que_el_corte():
    origen = (CARPETA / "Recibos_Origen.pq").read_text(encoding="utf-8")
    assert tuple(re.findall(r'\{"(\w+)", (?:type \w+|Currency\.Type|Int64\.Type)\}', origen)) == pr.CAMPOS
    titular = (CARPETA / "Recibos_PorTitular.pq").read_text(encoding="utf-8")
    assert all(f'= "{t}"' in titular for t in (*pr.TRAMOS, FALTA))


def test_las_consultas_para_pegar_llevan_la_ruta_del_corte(con_corte):
    texto = (con_corte / "consultas" / "Recibos_Origen.txt").read_text(encoding="utf-8")
    assert f'File.Contents("{(con_corte / "actual.csv").resolve()}")' in texto and "pRutaRecibos" not in texto
    assert "Recibos_Origen" in (con_corte / "consultas" / "Recibos_PorTitular.txt").read_text(encoding="utf-8")


def test_se_puede_empezar_de_nuevo(con_corte):
    antes = (con_corte / "actual.csv").read_bytes()
    assert pr.main(["--salida", str(con_corte), "corte", "2"]) == 0
    assert pr.main(["--salida", str(con_corte), "corte", "1"]) == 1
    assert pr.main(["--salida", str(con_corte), "corte", "1", "--desde-cero"]) == 0
    assert (con_corte / "actual.csv").read_bytes() == antes
