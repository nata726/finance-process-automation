# Lectura de documentos sin texto (OCR)

Proyecto aparte del servicio, porque es pesado: usa [Docling](https://github.com/docling-project/docling) para leer, en local, documentos escaneados o en imagen. Nada sale del equipo.

## Cuándo se usa

| El documento | Cómo se lee | Qué pasa después |
|---|---|---|
| PDF con texto (lo normal en facturas descargadas) | Directo, sin OCR. Es exacto | Se valida y entra al cruce con los cargos |
| PDF sin texto o imagen | OCR con Docling | Se valida y **espera la revisión de una persona** antes de usarse |
| Sin texto y sin OCR encendido | No se lee | Queda `sin_texto`; no se inventa nada |

La decisión está en [`procesos/lector_documentos.py`](../../procesos/lector_documentos.py). Lo leído pasa siempre por [`procesos/validar_factura.py`](../../procesos/validar_factura.py): las sumas y las fechas deben cuadrar.

## Instalar y encender

```bash
uv sync --project ocr          # una vez; descarga Docling y, al primer uso, sus modelos
export OCR_DOCLING=1           # el servicio solo usa el OCR si esta variable está encendida
```

Probar un archivo: `uv run --project ocr python integraciones/ocr/leer.py ARCHIVO`. Con `--como-imagen`, un PDF con texto se convierte primero en imagen, para medir el OCR contra la lectura exacta.

Motores: `mac` (el de Apple, solo macOS; es el que se usa por defecto en un Mac) y `rapid` (portable, para el servidor).

## Medición del 2026-12-21

Con las facturas reales ya descargadas de una cuenta, convertidas en imagen y leídas con el motor de Apple, se comparó cada campo con la lectura exacta del texto. La medición se hizo fuera del repositorio; aquí solo va el resultado. — Explícito

- Número de factura, fechas, periodo, moneda, neto, impuestos, total y valores de cada línea: coincidieron en todas.
- El código de pedido falló al principio en la mayoría: el OCR lee mezcladas las dos columnas del encabezado y lo separa de su etiqueta. Se corrigió reconociéndolo por su forma; después coincidió en todas.
- Todas pasaron la validación de sumas.
- El motor portable (`rapid`) no se midió todavía. — Por confirmar

Es un solo formato de un solo proveedor, con imágenes nítidas. Un documento fotografiado o de otro proveedor puede leerse peor: por eso lo leído con OCR no se da por bueno sin validación y sin una persona.

## Lo que no hace

- No extrae campos con un modelo de visión (`DocumentExtractor` de Docling): no se evaluó. Los campos salen de reglas fijas por proveedor.
- No envía documentos a ningún servicio externo.
