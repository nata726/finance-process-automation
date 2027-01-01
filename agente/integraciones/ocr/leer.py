"""Lee con OCR documentos sin texto (escaneados o en imagen) y entrega el texto. Corre en local, con Docling.

    uv run --project integraciones/ocr python integraciones/ocr/leer.py [--como-imagen] [--motor mac|rapid] ARCHIVO...

Imprime una línea JSON por archivo: {"archivo": …, "texto": …} o {"archivo": …, "error": …}.
`--como-imagen` convierte primero cada PDF en imágenes: sirve para medir el OCR con documentos que sí tienen texto.
El motor `mac` es el de Apple (solo macOS); `rapid` es portable, para el servidor.
Nada sale del equipo. Los modelos se descargan una vez, la primera vez que se usa.
"""

import json
import sys
import tempfile
from pathlib import Path


def _convertidor(motor):
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import OcrMacOptions, OcrMode, PdfPipelineOptions, RapidOcrOptions
    from docling.document_converter import DocumentConverter, ImageFormatOption, PdfFormatOption

    ocr = (OcrMacOptions if motor == "mac" else RapidOcrOptions)(mode=OcrMode.FULL_PAGE)
    opciones = PdfPipelineOptions(do_ocr=True, do_table_structure=True, ocr_options=ocr)
    return DocumentConverter(format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opciones),
                                             InputFormat.IMAGE: ImageFormatOption(pipeline_options=opciones)})


def _imagenes(ruta, carpeta, escala=2.5):
    """Cada página del PDF como PNG, sin capa de texto: lo que vería un escáner."""
    import pypdfium2

    salida = []
    documento = pypdfium2.PdfDocument(str(ruta))
    for i in range(len(documento)):
        destino = Path(carpeta) / f"{Path(ruta).stem}-{i + 1}.png"
        documento[i].render(scale=escala).to_pil().save(destino)
        salida.append(destino)
    return salida


def leer(rutas, motor="mac", como_imagen=False):
    convertidor = _convertidor(motor)
    with tempfile.TemporaryDirectory() as carpeta:
        for ruta in rutas:
            try:
                partes = _imagenes(ruta, carpeta) if como_imagen else [ruta]
                texto = "\n".join(convertidor.convert(str(p)).document.export_to_markdown() for p in partes)
                yield {"archivo": str(ruta), "texto": texto}
            except Exception as error:  # noqa: BLE001 - un archivo que falla no detiene a los demás
                yield {"archivo": str(ruta), "error": f"{type(error).__name__}: {error}"[:300]}


def main(argumentos):
    motor = "mac" if sys.platform == "darwin" else "rapid"
    if "--motor" in argumentos:
        i = argumentos.index("--motor")
        motor = argumentos[i + 1]
        del argumentos[i:i + 2]
    como_imagen = "--como-imagen" in argumentos
    for salida in leer([a for a in argumentos if not a.startswith("--")], motor, como_imagen):
        print(json.dumps(salida, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
