"""De la descarga al archivo que lee Excel. Todo inventado: sin navegador, sin cuentas y sin facturas reales."""

import csv
import time
from contextlib import nullcontext
from types import SimpleNamespace

import openpyxl
import pytest
from analitica import adobe_csv, adobe_excel

from integraciones.cuentas import correr
from servicio.facturas import Facturas


def anotar(registro, numero, cuenta="na…@ejemplo.test", validacion="consistente"):
    datos = {"numero": numero, "fecha": "2026-12-01", "desde": "2026-12-01", "hasta": "2026-12-31", "moneda": "USD",
             "total": "12.50"}
    registro.guardar("adobe", cuenta, f"clave-{numero}", datos, f"{numero}.pdf", "texto", {"estado": validacion})


@pytest.fixture
def equipo(tmp_path, monkeypatch):
    """Una corrida con el navegador de mentira: `llegan` dice qué facturas trae cada vez."""
    base, vista, llegan = tmp_path / "facturas", tmp_path / "vista", []
    monkeypatch.setenv("FACTURAS_BASE", str(base))
    monkeypatch.setenv("FACTURAS_VISTA", str(vista))
    monkeypatch.delenv("FACTURAS_SUBIR_URL", raising=False)
    monkeypatch.setattr(adobe_csv, "pdf_checker", lambda *_: lambda fila: "a" * 64)
    monkeypatch.setattr(correr, "ventana", lambda _: {"llavero": "x", "perfil": tmp_path, "puerto": 1})
    monkeypatch.setattr(correr, "acceso_guardado", lambda _: ("inventado@ejemplo.test", "x"))
    monkeypatch.setattr(correr, "abrir_ventana", lambda *_: True)
    monkeypatch.setattr(correr, "_clave", lambda: "")
    pagina = SimpleNamespace(bring_to_front=lambda: None)
    navegador = SimpleNamespace(contexts=[SimpleNamespace(new_page=lambda: pagina)])
    chromium = SimpleNamespace(connect_over_cdp=lambda _: navegador)
    monkeypatch.setattr(correr, "sync_playwright", lambda: nullcontext(SimpleNamespace(chromium=chromium)))

    def obtener(_pagina, _proveedor, _acceso, registro, *_, **__):
        for factura in llegan:
            anotar(registro, **factura)
        return {"proveedor": "adobe", "estado": "completado", "nuevas": len(llegan), "ya_estaban": 0}

    monkeypatch.setattr(correr, "obtener", obtener)
    return SimpleNamespace(vista=vista, llegan=llegan)


def test_la_descarga_publica_y_repetirla_no_duplica(equipo):
    equipo.llegan[:] = [{"numero": "demo-1"}]
    assert correr.correr("adobe")["vista"] == {"estado": "publicado", "nuevas": 1, "modificadas": 0}
    assert correr.correr("adobe")["vista"]["estado"] == "sin_cambios"
    equipo.llegan[:] = [{"numero": "demo-2"}]
    assert correr.correr("adobe")["vista"]["nuevas"] == 1
    assert len(adobe_csv.read_csv(equipo.vista / "actual.csv")) == 2


def test_una_factura_mala_conserva_el_corte_y_dice_por_que(equipo):
    equipo.llegan[:] = [{"numero": "demo-1"}]
    correr.correr("adobe")
    antes = (equipo.vista / "actual.csv").read_bytes()
    equipo.llegan[:] = [{"numero": "demo-2", "validacion": "requiere_revision"}]
    resultado = correr.correr("adobe")
    assert resultado["estado"] == "completado"
    assert resultado["vista"] == {"estado": "bloqueado", "motivo": "Factura pendiente de validación"}
    assert (equipo.vista / "actual.csv").read_bytes() == antes


def test_un_fallo_inesperado_no_dana_la_descarga_ni_muestra_su_texto(equipo, monkeypatch):
    def romper(*_):
        raise RuntimeError("/ruta/privada")

    monkeypatch.setattr(adobe_csv, "publicar_registro", romper)
    resultado = correr.correr("adobe")
    assert resultado["estado"] == "completado"
    assert resultado["vista"] == {"estado": "bloqueado", "motivo": "RuntimeError"}


def test_sin_carpeta_configurada_no_cambia_nada(equipo, monkeypatch):
    monkeypatch.delenv("FACTURAS_VISTA")
    equipo.llegan[:] = [{"numero": "demo-1"}]
    assert "vista" not in correr.correr("adobe")
    assert not equipo.vista.exists()


def test_cada_cuenta_del_corte_tiene_su_nombre_enmascarado(equipo):
    equipo.llegan[:] = [{"numero": "demo-1"}, {"numero": "demo-2", "cuenta": "ot…@ejemplo.test"}]
    correr.correr("adobe")
    with (equipo.vista / "cuentas.csv").open(encoding="utf-8-sig", newline="") as archivo:
        nombres = {f["cuenta_id"]: f["cuenta"] for f in csv.DictReader(archivo)}
    assert set(nombres.values()) == {"na…@ejemplo.test", "ot…@ejemplo.test"}
    assert {f["cuenta_id"] for f in adobe_csv.read_csv(equipo.vista / "actual.csv")} == nombres.keys()


@pytest.mark.parametrize(("vista", "texto"), [
    ({"estado": "publicado", "nuevas": 1, "modificadas": 0}, "Archivo para Excel: publicado."),
    ({"estado": "sin_cambios", "nuevas": 0, "modificadas": 0}, "Archivo para Excel: sin cambios."),
    ({"estado": "bloqueado", "motivo": "Factura pendiente de validación"},
     "Archivo para Excel: bloqueado (Factura pendiente de validación). Se conserva el anterior.")])
def test_el_trabajo_guarda_como_quedo_la_publicacion(tmp_path, vista, texto):
    final = {"estado": "completado", "nuevas": 1, "ya_estaban": 0, "vista": vista}
    trabajo = Facturas(tmp_path, lambda *_: final).iniciar("adobe")["trabajo"]
    fin = time.monotonic() + 5
    while (visto := Facturas.ver(guardado := _abrir(tmp_path), trabajo))["estado"] == "en_proceso":
        assert time.monotonic() < fin
        time.sleep(0.02)
    assert guardado and visto["resumen"]["vista"] == vista and texto in visto["mensaje"]


def _abrir(carpeta):
    """Otra lectura de la misma base, sin el arranque, que daría por detenido lo que está en curso."""
    otro = Facturas.__new__(Facturas)
    otro._ruta = str(carpeta / "facturas-trabajos.sqlite")
    return otro


def libro(ruta, filas, columnas=("mes", "moneda", "Facturas", "Facturacion")):
    hoja = (wb := openpyxl.Workbook()).active
    for fila in (columnas, *filas):
        hoja.append(fila)
    wb.save(ruta)
    return ruta


def test_el_ensayo_agrega_una_sola_factura_y_el_libro_se_compara(tmp_path):
    salida = tmp_path / "ensayo"
    assert adobe_excel.ensayo(salida, 1)["estado"] == "publicado"
    uno = [tuple(f) for f in adobe_excel.por_mes(salida)]
    assert adobe_excel.comprobar(libro(tmp_path / "a.xlsx", uno), salida) == []
    assert adobe_excel.ensayo(salida, 2)["nuevas"] == 1
    diferencias = adobe_excel.comprobar(tmp_path / "a.xlsx", salida)
    assert diferencias and not any("12.5" in d for d in diferencias)
    assert adobe_excel.comprobar(libro(tmp_path / "b.xlsx", adobe_excel.por_mes(salida)), salida) == []


def test_comparar_detecta_un_total_distinto_sin_mostrarlo(tmp_path):
    adobe_excel.ensayo(tmp_path / "e", 1)
    filas = adobe_excel.por_mes(tmp_path / "e")
    filas[0][3] += 987
    (diferencia,) = adobe_excel.comprobar(libro(tmp_path / "a.xlsx", filas), tmp_path / "e")
    assert "total" in diferencia and "987" not in diferencia


def test_las_consultas_quedan_con_la_ruta_puesta_y_en_orden(tmp_path):
    adobe_excel.consultas(tmp_path)
    textos = {a.name: a.read_text(encoding="utf-8") for a in (tmp_path / "consultas").glob("*.txt")}
    assert set(textos) == {"01_Origen_Adobe.txt", "02_Cuentas.txt", "04_ReporteMensual.txt", "04_ReportePorCuenta.txt",
                           "05_Controles.txt"}
    assert str(tmp_path.resolve() / "actual.csv") in textos["01_Origen_Adobe.txt"]
    assert str(tmp_path.resolve() / "cuentas.csv") in textos["02_Cuentas.txt"]
    assert not any("pRuta" in t for t in textos.values())


def test_el_libro_trae_las_consultas_adentro_y_no_se_sobrescribe(tmp_path):
    adobe_excel.ensayo(tmp_path, 1)
    ruta = adobe_excel.libro_con_consultas(tmp_path)
    wb = openpyxl.load_workbook(ruta)
    assert [h.title for h in wb] == ["Por mes", "Por cuenta", "Controles"]
    assert [c.value for c in wb["Por mes"][1]][:4] == list(adobe_excel.COLUMNAS)
    formulas = adobe_excel.formulas_del_libro(ruta)
    assert formulas.count("shared ") == 5 and "pRuta" not in formulas
    assert str(tmp_path.resolve() / "actual.csv") in formulas
    assert adobe_excel.comprobar(ruta, tmp_path)  # sin actualizar en Excel, no puede decir que coincide
    with pytest.raises(adobe_csv.ControlError):
        adobe_excel.libro_con_consultas(tmp_path)
