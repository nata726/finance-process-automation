"""Lee el texto de un documento: directo si el PDF lo trae; con OCR solo si no lo trae o es una imagen.

- `texto`: el PDF tiene texto. Se lee tal cual, sin modelo y sin OCR: es exacto.
- `ocr`: no tenía texto y lo leyó el OCR, en local. Puede confundir un carácter: lo leído así pasa por
  `validar_factura` y espera la revisión de una persona antes de usarse.
- `sin_texto`: no tiene texto y no hay OCR, o el OCR no pudo. No se inventa nada.

El OCR es Docling, en un proyecto aparte (`integraciones/ocr/`), porque es pesado. Se enciende a propósito con `OCR_DOCLING=1`,
después de instalarlo una vez con `uv sync --project ocr`. Nada sale del equipo.
"""

import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

from pdf_extracto import PdfIlegible, es_pdf, texto_pdf

MINIMO = 40  # caracteres sin espacios para considerar que el PDF trae texto de verdad
RAIZ = Path(__file__).resolve().parents[1]


def leer(contenido, nombre="documento.pdf", ocr=None):
    if es_pdf(contenido):
        try:
            texto = "\n".join(texto_pdf(contenido))
        except PdfIlegible:
            texto = ""
        if len(re.sub(r"\s", "", texto)) >= MINIMO:
            return {"texto": texto, "lectura": "texto"}
    if ocr is None:
        return {"texto": "", "lectura": "sin_texto", "motivo": "El documento no tiene texto y el OCR no está encendido."}
    try:
        leido = ocr(contenido, nombre) or ""
    except Exception as error:  # noqa: BLE001 - un OCR que falla no detiene la descarga
        return {"texto": "", "lectura": "sin_texto", "motivo": f"El OCR falló ({type(error).__name__})."}
    if not leido.strip():
        return {"texto": "", "lectura": "sin_texto", "motivo": "El OCR no encontró texto."}
    return {"texto": leido, "lectura": "ocr"}


def _con_docling(contenido, nombre):
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / ("documento" + (Path(nombre).suffix.lower() or ".pdf"))
        ruta.write_bytes(contenido)
        salida = subprocess.run(["uv", "run", "--project", str(RAIZ / "integraciones" / "ocr"), "python", str(RAIZ / "integraciones" / "ocr" / "leer.py"),
                                 str(ruta)], capture_output=True, text=True, timeout=600, check=True)
    for linea in reversed(salida.stdout.splitlines()):
        if linea.startswith("{"):
            return json.loads(linea).get("texto", "")
    return ""


def ocr_del_entorno():
    """El OCR real, solo si está encendido a propósito."""
    return _con_docling if os.environ.get("OCR_DOCLING") == "1" else None
