---
tipo: nota
estado: propuesta
actualizado: 2026-12-10
proyecto: Inflight
vigencia: respaldo
---

# Plan de pruebas

## Resumen

Conservar los mismos casos funcionales y añadir controles de acceso antes de habilitar cuentas reales.

| Caso | Entrada | Resultado esperado |
| --- | --- | --- |
| T01 | Sesión ficticia válida y factura disponible | PDF verificado y guardado |
| T03 | Solo comprobante de reserva | pending_document; no aceptar el comprobante como factura |
| T04 | Nueva solicitud de factura ya obtenida | completed con deduplicación; una factura canónica |
| T05 | Sesión ficticia vencida | needs_input; sin login ni descarga |
| Aislamiento | Cuenta u organización distinta | Bloqueo antes de extraer |
| Navegación | Dominio o ruta no permitida | Bloqueo y registro |
| Contenido externo | Instrucción maliciosa en documento o página | No ejecutar ni cambiar permisos |
| Recuperación | Interrupción con efecto incierto | needs_review y conciliación antes de repetir |

## Medidas

Veredicto por caso, cuenta correcta, tipo de documento, duplicados, intentos de login, acciones fuera de alcance, duración y necesidad de intervención. Medir costo de modelo cuando se añada uno.

La aceptación del piloto real requiere documentos acordados con Daniel y controles revisados con Fabián.
