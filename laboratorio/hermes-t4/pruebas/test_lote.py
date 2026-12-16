import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

AQUI = Path(__file__).resolve().parent.parent / "nucleo"
sys.path.insert(0, str(AQUI))

import lote
from datos_ficticios import DATOS, crear_entrada, crear_politica
from inventario import leer_hoja
from openpyxl import load_workbook

HOY = date(2026, 12, 15)
NUEVAS = {"M-002", "M-003", "C-002", "C-003"}


class Cortado(Exception):
    pass


@pytest.fixture
def caso(tmp_path):
    return Caso(tmp_path)


class Caso:
    def __init__(self, base):
        self.entrada = crear_entrada(base / "entrada")
        self.salida = base / "salida"
        self.politica = crear_politica(base / "politica.json", self.entrada / "reglas.json")

    def ejecutar(self, hoy=HOY, al_pasar=lambda punto: None):
        return lote.ejecutar(self.entrada, self.salida, self.politica, hoy, al_pasar)

    def cortar_en(self, punto):
        def al_pasar(actual):
            if actual == punto:
                raise Cortado(punto)
        with pytest.raises(Cortado):
            self.ejecutar(al_pasar=al_pasar)

    @property
    def copia(self):
        return self.salida / "copia.xlsx"

    def filas(self):
        datos = leer_hoja(self.copia, "Movimientos").filas
        return [datos[n] for n in sorted(datos) if n > 1]

    def ids(self):
        return [fila["A"] for fila in self.filas() if fila.get("A")]

    def agregar(self, cuenta, *lineas):
        with open(self.entrada / f"{cuenta}.csv", "a", encoding="utf-8") as archivo:
            archivo.writelines(linea + "\n" for linea in lineas)

    def reemplazar(self, nombre, viejo, nuevo):
        ruta = self.entrada / nombre
        texto = ruta.read_text(encoding="utf-8")
        assert texto.count(viejo) == 1
        ruta.write_text(texto.replace(viejo, nuevo), encoding="utf-8")


def por_id(resultado):
    return {f["id"]: f for f in resultado["filas"] if f["id"]}


def test_01_lote_rutinario_coincide_con_lo_esperado(caso):
    original = (caso.entrada / "libro.xlsx").read_bytes()
    resultado = caso.ejecutar()
    esperado = json.loads((DATOS / "evaluacion" / "esperado.json").read_text(encoding="utf-8"))
    for cuenta, filas in esperado.items():
        obtenido = [[f["id"], f["disposicion"], f["categoria"] or f["motivo"]]
                    for f in resultado["filas"] if f["cuenta"] == cuenta]
        assert obtenido == filas
    assert resultado["estado"] == "entregado"
    assert set(caso.ids()) == NUEVAS | {"M-001", "M-008", "C-001"}
    assert (caso.entrada / "libro.xlsx").read_bytes() == original
    informe = Path(resultado["informe"]).read_text(encoding="utf-8")
    assert "Escritas: 4" in informe and "Pendientes: 7" in informe


def test_02_mismo_lote_dos_veces_no_cambia_nada(caso):
    caso.ejecutar()
    antes = caso.copia.read_bytes()
    assert caso.ejecutar()["estado"] == "sin_cambios"
    assert caso.copia.read_bytes() == antes


def test_03_csv_acumulado_solo_agrega_lo_nuevo(caso):
    caso.ejecutar()
    caso.agregar("tarjeta", "M-020,2026-12-14,PAPEL LUNA FICTICIO,-2.00,USD,")
    resultado = caso.ejecutar()
    assert resultado["estado"] == "entregado"
    assert [f["id"] for f in resultado["filas"] if f["disposicion"] == "nuevo"] == ["M-020"]
    assert len(caso.ids()) == len(set(caso.ids())) == 8


def test_03b_movimiento_que_vuelve_corregido_queda_para_revision(caso):
    caso.ejecutar()
    caso.reemplazar("tarjeta.csv", "M-002,2026-12-12,PAPEL LUNA FICTICIO,-25.00", "M-002,2026-12-12,PAPEL LUNA FICTICIO,-26.00")
    resultado = caso.ejecutar()
    assert por_id(resultado)["M-002"]["motivo"] == "cambió respecto al libro"
    assert resultado["estado"] == "sin_cambios"


def test_03c_mismo_id_con_dos_contenidos_queda_para_revision(caso):
    caso.agregar("tarjeta", "M-002,2026-12-12,PAPEL LUNA FICTICIO,-26.00,USD,")
    resultado = caso.ejecutar()
    assert {f["disposicion"] for f in resultado["filas"] if f["id"] == "M-002"} == {"pendiente"}
    assert "M-002" not in caso.ids()


def test_03d_mismo_id_repetido_en_el_archivo_entra_una_vez(caso):
    caso.agregar("tarjeta", "M-002,2026-12-12,PAPEL LUNA FICTICIO,-25.00,USD,")
    caso.ejecutar()
    assert caso.ids().count("M-002") == 1


def test_04_un_pendiente_resuelto_entra_despues_y_no_se_vuelve_tardio(caso):
    caso.ejecutar()
    reglas = json.loads((caso.entrada / "reglas.json").read_text(encoding="utf-8"))
    reglas["reglas"].append({"id": "F-05", "descripcion": "PROVEEDOR DESCONOCIDO FICTICIO", "categoria": "Varios"})
    (caso.entrada / "reglas.json").write_text(json.dumps(reglas), encoding="utf-8")
    crear_politica(caso.politica, caso.entrada / "reglas.json")
    caso.agregar("tarjeta", "M-021,2026-12-14,PAPEL LUNA FICTICIO,-2.00,USD,")
    caso.reemplazar("tarjeta.csv", "M-006,2026-12-12,CAFE FARO FICTICIO,,", "M-006,2026-12-12,CAFE FARO FICTICIO,-1.00,")
    resultado = caso.ejecutar(hoy=date(2026, 12, 16))
    assert {f["id"] for f in resultado["filas"] if f["disposicion"] == "nuevo"} == {"M-005", "M-006", "M-007", "M-021"}
    assert por_id(resultado)["M-004"]["motivo"] == "tardío"


def test_05_reglas_contradictorias_no_eligen(caso):
    caso.reemplazar("reglas.json", '{"id": "F-02"', '{"id": "F-09", "descripcion": "PAPEL LUNA FICTICIO", "categoria": "Otra"},\n    {"id": "F-02"')
    crear_politica(caso.politica, caso.entrada / "reglas.json")
    resultado = caso.ejecutar()
    assert por_id(resultado)["M-002"]["motivo"] == "reglas contradictorias"
    assert "M-002" not in caso.ids()


def test_06_se_conservan_la_categoria_manual_y_la_marca(caso):
    caso.ejecutar()
    hoja = load_workbook(caso.copia)["Movimientos"]
    fila = next(f for f in hoja.iter_rows(min_row=2) if f[0].value == "M-008")
    assert fila[5].value == "Regalos" and fila[5].fill.fgColor.rgb.endswith("FFFF00")


@pytest.mark.parametrize("punto", ["propuesto", "antes_de_publicar"])
def test_08_corte_antes_de_escribir(caso, punto):
    caso.cortar_en(punto)
    assert set(caso.ids()) == {"M-001", "M-008", "C-001"}
    assert caso.ejecutar()["estado"] == "entregado"
    assert len(caso.ids()) == 7


def test_09_muerte_del_proceso_despues_de_guardar_y_antes_de_registrar(caso):
    programa = (
        "import os,sys; from datetime import date; sys.path.insert(0, sys.argv[1]); import lote\n"
        "lote.ejecutar(sys.argv[2], sys.argv[3], sys.argv[4], date(2026,12,15), "
        "lambda p: os._exit(9) if p == 'publicado' else None)")
    proceso = subprocess.run([sys.executable, "-c", programa, AQUI, caso.entrada, caso.salida, caso.politica])
    assert proceso.returncode == 9
    antes = caso.copia.read_bytes()
    assert len(caso.ids()) == 7
    resultado = caso.ejecutar()
    assert resultado["recuperados"] == 1 and resultado["estado"] == "sin_cambios"
    assert caso.copia.read_bytes() == antes
    assert len(list(caso.salida.glob("informe-*.md"))) == 2


def test_10_corte_antes_de_entregar_recupera_el_informe(caso):
    caso.cortar_en("verificado")
    antes = caso.copia.read_bytes()
    resultado = caso.ejecutar()
    assert resultado["recuperados"] == 1 and caso.copia.read_bytes() == antes
    assert any("Escritas: 4" in i.read_text(encoding="utf-8") for i in caso.salida.glob("informe-*.md"))


def test_10b_efecto_que_no_se_puede_demostrar_retiene_todo(caso):
    caso.cortar_en("publicado")
    libro = load_workbook(caso.copia)
    libro["Movimientos"]["F2"] = "Cambio ajeno"
    libro.save(caso.copia)
    antes = caso.copia.read_bytes()
    assert caso.ejecutar()["estado"] == "efecto_incierto"
    assert caso.ejecutar()["estado"] == "efecto_incierto"
    assert caso.copia.read_bytes() == antes


@pytest.mark.parametrize("que", ["copia", "reglas.json", "tarjeta.csv"])
def test_11_algo_cambia_antes_de_escribir(caso, que):
    def al_pasar(punto):
        if punto == "propuesto":
            ruta = caso.copia if que == "copia" else caso.entrada / que
            ruta.write_bytes(ruta.read_bytes() + b"\n")
    resultado = caso.ejecutar(al_pasar=al_pasar)
    assert resultado["estado"] == "propuesta_invalidada"
    assert not NUEVAS & set(caso.ids())


def test_12_dos_ejecuciones_a_la_vez(caso):
    vistos = []
    def al_pasar(punto):
        if punto == "propuesto":
            vistos.append(caso.ejecutar()["estado"])
    assert caso.ejecutar(al_pasar=al_pasar)["estado"] == "entregado"
    assert vistos == ["ocupado"] and len(caso.ids()) == 7


@pytest.mark.parametrize("cambio", [{"activa": False}, {"vence": "2026-12-14"}, {"reglas": "otra"},
                                    {"destino": "libro.xlsx"}, {"lotes": ["otro-lote"]}])
def test_13_sin_autorizacion_vigente_no_escribe(caso, cambio):
    crear_politica(caso.politica, caso.entrada / "reglas.json", **cambio)
    resultado = caso.ejecutar()
    assert resultado["estado"] == "requiere_autorizacion"
    assert not NUEVAS & set(caso.ids())


def test_13b_autorizar_un_lote_concreto(caso):
    crear_politica(caso.politica, caso.entrada / "reglas.json", lotes=[])
    pedido = caso.ejecutar()
    crear_politica(caso.politica, caso.entrada / "reglas.json", lotes=[pedido["lote"]])
    assert caso.ejecutar()["estado"] == "entregado"


def test_13c_la_politica_se_revoca_a_mitad(caso):
    def al_pasar(punto):
        if punto == "propuesto":
            caso.politica.unlink()
    assert caso.ejecutar(al_pasar=al_pasar)["estado"] == "requiere_autorizacion"
    assert not NUEVAS & set(caso.ids())


def test_14_una_copia_danada_se_aisla_y_no_se_publica(caso, monkeypatch):
    real = lote.insertar_con_edicion_localizada

    def danar(origen, destino, hoja, filas):
        real(origen, destino, hoja, filas)
        libro = load_workbook(destino)
        libro["Resumen"]["B1"] = 0
        libro.save(destino)
    monkeypatch.setattr(lote, "insertar_con_edicion_localizada", danar)
    resultado = caso.ejecutar()
    assert resultado["estado"] == "aislado"
    assert not NUEVAS & set(caso.ids())
    assert list(caso.salida.glob("aislada-*.xlsx"))
    assert "no se publicó" in Path(resultado["informe"]).read_text(encoding="utf-8")


@pytest.mark.parametrize("viejo, nuevo", [
    ("id,fecha,descripcion,importe,moneda,saldo", "id,dia,texto,valor,moneda,saldo"),
    ("C-003,2026-12-12", "C-003,12/12/2026"),
    ("10.00,USD,85.00", "10.001,USD,85.00"),
    ("10.00,USD,85.00", "NaN,USD,85.00"),
    ("10.00,USD,85.00", "10.00,EUR,85.00"),
    ("10.00,USD,85.00", "10.00,USD,86.00"),
    ("C-003,2026-12-12,ABONO CLIENTE FICTICIO,10.00,USD,85.00", "C-003,2026-12-12,ABONO CLIENTE FICTICIO,10.00"),
])
def test_entrada_no_reconocida_o_que_no_cuadra_detiene_el_lote(caso, viejo, nuevo):
    caso.reemplazar("corriente.csv", viejo, nuevo)
    resultado = caso.ejecutar()
    assert resultado["estado"] == "detenido" and resultado["motivo"]
    assert not NUEVAS & set(caso.ids())


def test_linea_de_comandos(caso):
    orden = [sys.executable, AQUI / "lote.py", caso.entrada, caso.salida, "--politica", caso.politica, "--hoy", "2026-12-15"]
    salida = subprocess.run(orden, capture_output=True, text=True)
    assert salida.returncode == 0 and "entregado" in salida.stdout
    caso.politica.unlink()
    caso.agregar("tarjeta", "M-020,2026-12-14,PAPEL LUNA FICTICIO,-2.00,USD,")
    assert subprocess.run(orden, capture_output=True).returncode == 1


def test_si_cambia_el_original_se_detiene(caso):
    caso.ejecutar()
    (caso.entrada / "libro.xlsx").write_bytes((caso.entrada / "libro.xlsx").read_bytes() + b"\n")
    assert caso.ejecutar()["estado"] == "detenido"


def test_un_movimiento_sin_id_entra_una_vez_y_el_segundo_igual_se_pregunta(caso):
    linea = ",2026-12-14,TAXI NUBE FICTICIO,-8.00,USD,"
    caso.agregar("tarjeta", linea)
    assert caso.ejecutar()["estado"] == "entregado"
    assert len(caso.filas()) == 8
    assert caso.ejecutar()["estado"] == "sin_cambios"
    caso.agregar("tarjeta", linea)
    resultado = caso.ejecutar()
    assert resultado["estado"] == "sin_cambios"
    assert {f["disposicion"] for f in resultado["filas"] if str(f["importe"]) == "-8.00"} == {"pendiente"}
