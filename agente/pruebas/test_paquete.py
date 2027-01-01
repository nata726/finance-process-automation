"""El paquete completo: una orden, tres procesos y un informe escrito por el código."""

import json
import os
import shutil
import subprocess
from datetime import date
from pathlib import Path

import pytest
from datos_ficticios import DATOS, crear_entrada, crear_politica
from finanzas import Caso, NoDisponible, catalogo

ESPERADO = json.loads((DATOS / "completo/esperado.json").read_text(encoding="utf-8"))
HOY = date(2026, 12, 15)
LAB = Path(__file__).resolve().parent.parent
# El intérprete que usa `finanzas.sh`: existe solo donde se instaló el laboratorio.
INSTALADO = Path(os.environ.get("HERMES_T4") or Path.home() / "hermes-ensayo-t4") / "entorno-nucleo/bin/python"


@pytest.fixture
def caso(tmp_path):
    entrada = crear_entrada(tmp_path / "entrada", "completo")
    crear_politica(tmp_path / "politica.json", entrada / "reglas.json")
    return Caso(tmp_path, HOY)


def vista(resultado):
    return {"t9": {c["id"]: [c["estado"], c["regla"], c["abono"]] for c in resultado["t9"]["casos"]},
            "t6": {v["id"]: [v["estado"], v["regla"]] for v in resultado["t6"]["vuelos"]}}


def test_todo_coincide_con_lo_esperado_y_repetir_no_cambia(caso):
    primero = caso.correr("todo")
    assert {f["id"]: f["disposicion"] for f in primero["t4"]["filas"]} == ESPERADO["t4"]
    assert vista(primero) == {"t9": ESPERADO["t9"], "t6": ESPERADO["t6"]}
    copia = (caso.salida / "copia.xlsx").read_bytes()
    segundo = caso.correr("todo")
    assert segundo["t4"]["estado"] == "sin_cambios" and vista(segundo) == vista(primero)
    assert (caso.salida / "copia.xlsx").read_bytes() == copia


def test_informe_lo_escribe_el_codigo_y_muestra_todo_lo_pendiente(caso):
    caso.correr("todo")
    informe = (caso.salida / "INFORME.md").read_text(encoding="utf-8")
    for pendiente in ("M-007", "V-03", "V-04", "V-06", "V-07"):
        assert pendiente in informe
    assert "datos ficticios" in informe and "propuesta" in informe and "https://ejemplo.invalid/empresa/entrar" not in \
        informe.split("## Terminado")[-1]


def test_decision_de_daniel_cierra_el_caso(caso):
    caso.correr("todo")
    caso.decidir("t9", "V-02", "confirmar", "A-01", "coincide", "Daniel")
    assert vista(caso.correr("todo"))["t9"]["V-02"][0] == "conciliado"
    with pytest.raises(ValueError):
        caso.decidir("t9", "V-02", "pagar", "", "", "Daniel")


def test_t9_y_t6_no_siguen_si_t4_no_esta_al_dia(caso):
    (caso.base / "politica.json").unlink()
    resultado = caso.correr("todo")
    assert resultado["t4"]["estado"] == "requiere_autorizacion"
    assert resultado["t9"]["estado"] == resultado["t6"]["estado"] == "en_espera"
    assert "Miki" in (caso.salida / "INFORME.md").read_text(encoding="utf-8")


def test_entrada_mala_se_dice_y_no_se_adivina(caso):
    (caso.entrada / "avisos.csv").write_text("otra,cosa\n1,2\n", encoding="utf-8")
    resultado = caso.correr("todo")
    assert resultado["t9"]["estado"] == "detenido" and resultado["t6"]["estado"] == "hecho"


@pytest.mark.parametrize("cual", ["recibos", "caja", "pr-09", "inventado"])
def test_un_proceso_sin_modelo_se_niega_y_dice_que_falta(caso, cual):
    with pytest.raises(NoDisponible) as error:
        caso.correr(cual)
    assert str(error.value)
    assert not caso.salida.exists()


def test_catalogo_empieza_por_los_seis_reportes_y_conserva_lo_demas():
    assert [p["grupo"] for p in catalogo()] == ["reporte"] * 6 + ["en_pausa"] * (len(catalogo()) - 6)
    assert {"t4", "t9"} <= {p["id"] for p in catalogo()}


@pytest.mark.skipif(not INSTALADO.exists(), reason="Necesita la instalación local del laboratorio")
def test_linea_de_comandos(caso, tmp_path):
    orden = [LAB / "procesos/demo/finanzas.sh"]
    assert "Recibos" in subprocess.run([*orden, "catalogo"], capture_output=True, text=True, check=True).stdout
    assert subprocess.run([*orden, "correr", "inventario", "--caso", tmp_path], capture_output=True).returncode == 2
    bien = subprocess.run([*orden, "correr", "todo", "--caso", tmp_path, "--hoy", "2026-12-15"], capture_output=True, text=True)
    assert bien.returncode == 0 and "V-06" in bien.stdout


def test_por_pasos_y_de_una_vez_informan_igual(tmp_path):
    """Un conductor que publica y luego revisa los viajes obtiene el mismo informe que la orden única."""
    casos = []
    for nombre in ("a", "b"):
        entrada = tmp_path / nombre / "entrada"
        if nombre == "a":
            crear_entrada(entrada, "completo")
        else:
            shutil.copytree(tmp_path / "a/entrada", entrada)
        crear_politica(tmp_path / nombre / "politica.json", entrada / "reglas.json")
        casos.append(Caso(tmp_path / nombre, HOY))
    una, pasos = casos
    for _ in range(2):
        una.correr("todo")
        pasos.lote.publicar(pasos.lote.preparar()["lote"])
        pasos.correr("viajes")
        assert (una.salida / "INFORME.md").read_text(encoding="utf-8") == (pasos.salida / "INFORME.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("punto", ["antes_de_publicar", "publicado", "verificado"])
def test_un_corte_en_t4_no_cambia_el_resultado_final(caso, punto):
    def cortar(actual):
        if actual == punto:
            raise KeyboardInterrupt
    caso.lote.al_pasar = cortar
    with pytest.raises(KeyboardInterrupt):
        caso.correr("todo")
    resultado = Caso(caso.base, HOY).correr("todo")
    assert vista(resultado) == {"t9": ESPERADO["t9"], "t6": ESPERADO["t6"]}
    assert resultado["verificacion"]["estado"] == "verificada"
