---
tipo: nota
estado: propuesta
actualizado: 2026-12-10
proyecto: Inflight
vigencia: respaldo
---

# Tools Playwright

## Resumen

Son herramientas acotadas para observar sesión, consultar datos y descargar un soporte permitido. El modelo no recibe navegación libre por cualquier cuenta o dominio.

## Contratos previstos

| Tool conceptual | Entrada | Resultado |
| --- | --- | --- |
| Verificar sesión | Referencia de cuenta autorizada | Identidad y estado |
| Consultar soporte | Reserva y periodo acotados | Documento disponible o pendiente |
| Descargar soporte | Referencia verificada del documento | Archivo y metadatos |
| Capturar evidencia | Referencia de trabajo | Evidencia sin secretos |

Los nombres son contratos de diseño, no afirmaciones de endpoints ya publicados. El laboratorio tiene herramientas deterministas para su portal ficticio.

Playwright no resuelve por sí solo el MFA ni convierte un recibo en factura. Ver [Sesiones](cuentas-y-sesiones.md) y [Validación](validacion-y-evidencia.md).
