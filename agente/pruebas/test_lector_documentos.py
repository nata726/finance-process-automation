"""El lector de documentos: si el PDF trae texto, se lee tal cual; solo si no lo trae se usa el OCR. Datos inventados."""

import io
import os
from datetime import date
from pathlib import Path

import pytest
from fpdf import FPDF
from lector_documentos import leer, ocr_del_entorno
from PIL import Image
from validar_factura import validar

from integraciones.cuentas.factura_pdf import leer_adobe
from integraciones.cuentas.registro import Registro

LINEAS = ("INVOICE", "Numero de factura 9990001234", "Fecha de la factura 23-NOV-2026", "Orden de compra AB00000000000CUS",
          "Service Term: 23-NOV-2026 to 22-DEC-2026", "65000001   Plan de practica   2 EA   5.00   10.00   7.00%   0.70   10.70",
          "NET AMOUNT (USD) 10.00", "IMPUESTOS (VER LOS TIPOS) 0.70", "GRAND TOTAL (USD) 10.70")


def con_texto():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=11)
    for linea in LINEAS:
        pdf.cell(0, 8, linea, new_x="LMARGIN", new_y="NEXT")
    return bytes(pdf.output())


def sin_texto():
    """Un PDF que solo tiene una imagen, como un documento escaneado."""
    imagen = io.BytesIO()
    Image.new("RGB", (200, 100), "white").save(imagen, "PNG")
    pdf = FPDF()
    pdf.add_page()
    pdf.image(imagen, x=10, y=10, w=100)
    return bytes(pdf.output())


def test_un_pdf_con_texto_se_lee_directo_y_no_llama_al_ocr():
    def ocr(*_):
        raise AssertionError("no debe usar el OCR")
    leido = leer(con_texto(), "factura.pdf", ocr)
    assert leido["lectura"] == "texto" and "GRAND TOTAL" in leido["texto"]


def test_un_pdf_sin_texto_va_al_ocr_y_queda_marcado():
    vistos = []
    leido = leer(sin_texto(), "escaneada.pdf", lambda contenido, nombre: vistos.append(nombre) or "\n".join(LINEAS))
    assert leido["lectura"] == "ocr" and vistos == ["escaneada.pdf"]
    assert validar(leer_adobe(leido["texto"]))["estado"] == "consistente"


def test_una_imagen_va_al_ocr():
    imagen = io.BytesIO()
    Image.new("RGB", (50, 50), "white").save(imagen, "PNG")
    assert leer(imagen.getvalue(), "foto.png", lambda *_: "texto leído")["lectura"] == "ocr"


def test_sin_ocr_o_con_un_ocr_que_falla_dice_sin_texto_y_no_inventa():
    assert leer(sin_texto(), "escaneada.pdf")["lectura"] == "sin_texto"

    def roto(*_):
        raise RuntimeError("se cayó")
    fallo = leer(sin_texto(), "escaneada.pdf", roto)
    assert fallo["lectura"] == "sin_texto" and fallo["texto"] == "" and "OCR" in fallo["motivo"]
    assert leer(sin_texto(), "escaneada.pdf", lambda *_: "  ")["lectura"] == "sin_texto"
    assert leer(b"esto no es un pdf ni una imagen", "raro.pdf")["lectura"] == "sin_texto"


def test_el_ocr_solo_se_enciende_a_proposito(monkeypatch):
    monkeypatch.delenv("OCR_DOCLING", raising=False)
    assert ocr_del_entorno() is None
    monkeypatch.setenv("OCR_DOCLING", "1")
    assert callable(ocr_del_entorno())


def test_el_registro_guarda_como_se_leyo_y_solo_cruza_lo_confiable(tmp_path):
    r = Registro(tmp_path / "facturas.sqlite")
    datos = {"fecha": date(2026, 11, 23), "numero": "901", "moneda": "USD", "total": "10.70"}
    r.guardar("adobe", "aa…@ejemplo.com", "c-1", datos, "a.pdf", lectura="texto", validacion={"estado": "consistente", "motivos": []})
    r.guardar("adobe", "aa…@ejemplo.com", "c-2", {**datos, "numero": "902"}, "b.pdf", lectura="ocr",
              validacion={"estado": "consistente", "motivos": []})
    r.guardar("adobe", "aa…@ejemplo.com", "c-3", {**datos, "numero": "903"}, "c.pdf", lectura="texto",
              validacion={"estado": "requiere_revision", "motivos": ["Las líneas no suman el total."]})
    r.guardar("adobe", "aa…@ejemplo.com", "c-4", {**datos, "numero": "904"}, "d.pdf")  # bajada antes de que hubiera validación
    assert sorted(f["numero"] for f in r.para_cruce("adobe")) == ["901", "904"]
    vistas = {f["numero"]: f for f in r.listar("adobe")}
    assert (vistas["903"]["validacion"], vistas["903"]["motivo"]) == ("requiere_revision", "Las líneas no suman el total.")
    assert vistas["902"]["lectura"] == "ocr"
    r.anotar_validacion("adobe", "c-4", "texto", {"estado": "consistente", "motivos": []})
    assert {f["numero"]: f for f in r.listar("adobe")}["904"]["validacion"] == "consistente"


@pytest.mark.skipif(os.environ.get("OCR_DOCLING") != "1" or not (Path(__file__).resolve().parents[1] / "integraciones" / "ocr" / ".venv").exists(),
                    reason="El OCR real es pesado: solo con OCR_DOCLING=1 y el proyecto ocr instalado.")
def test_el_ocr_real_lee_una_factura_inventada_en_imagen(tmp_path):
    import subprocess

    origen = tmp_path / "inventada.pdf"
    origen.write_bytes(con_texto())
    raiz = Path(__file__).resolve().parents[1]
    salida = subprocess.run(["uv", "run", "--project", str(raiz / "integraciones" / "ocr"), "python", str(raiz / "integraciones" / "ocr" / "leer.py"),
                             "--como-imagen", str(origen)], capture_output=True, text=True, timeout=600, check=True)
    import json
    datos = leer_adobe(json.loads(salida.stdout.splitlines()[-1])["texto"])
    assert datos["numero"] == "9990001234" and validar(datos)["estado"] == "consistente"
