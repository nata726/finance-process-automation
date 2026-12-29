---
tipo: evidencia
estado: validado_ficticio
actualizado: 2026-12-10
proyecto: Inflight
vigencia: respaldo
---

# Laboratorio y evidencia

## Resumen

El laboratorio existente utiliza facturas, cuentas y sesiones ficticias. n8n inicia trabajos, LangGraph conduce las etapas y Playwright ejecuta la consulta y descarga local.

## Evidencia registrada

La serie guardada del 10 de diciembre contiene T01, T03, T04, repetición de T04 y T05 con veredicto pass, tanto por API como desde n8n. Se trata de evidencia de un entorno ficticio.

- T01: factura disponible, completed.
- T03: solo comprobante, pending_document.
- T04: repetición sin nueva factura canónica.
- T05: sesión vencida, needs_input y sin intentos de login.

Ver [Resumen depurado de la evidencia](evidencia/resumen-de-validacion.json).

## Abrir el laboratorio

Los enlaces requieren que los servicios locales estén iniciados:

- [Panel del laboratorio](http://127.0.0.1:8766)
- [Portal ficticio](http://127.0.0.1:8765)
- [Flujo n8n](http://127.0.0.1:5678/workflow/InflightInvoiceLab01)
- [Guía técnica y comandos del laboratorio](../../../laboratorio/facturas/README.md)

## Límites

Un trabajador local y una cuenta ficticia. Sin login real, supervisor con modelo, RAG semántico, multicuenta de producción ni conexión final con el asistente de IA de la empresa. Los archivos de ejecución, bases y sesiones no se versionan en GitHub.
