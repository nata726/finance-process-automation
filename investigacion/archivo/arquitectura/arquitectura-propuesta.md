---
tipo: nota
estado: propuesta
actualizado: 2026-12-10
proyecto: Inflight
vigencia: historico
---

# Arquitectura propuesta

> **Vigencia (2026-12-23).** Histórico. Es la arquitectura de la exploración de facturas del 10 de diciembre. La comparación actual está en [piezas transversales](../../automatizacion-por-proceso/transversal.md), y lo que falta decidir, en la [alineación por proceso](../../../docs/04-automatizacion/alineacion-por-proceso.md).

## Resumen

n8n inicia solicitudes; LangGraph conduce el trabajo; el harness aplica límites; las tools de Playwright actúan en el navegador; la verificación comprueba el soporte antes de registrarlo e informar.


```mermaid
flowchart LR
    fuentes["Portales y archivos autorizados"] --> acceso["Cuenta y sesión verificadas"]
    acceso --> herramientas["Tools de Playwright"]
    n8n["n8n"] --> conductor["LangGraph y harness"]
    conductor --> herramientas
    herramientas --> validacion["Validación y deduplicación"]
    validacion --> informe["Soporte e informe"]
    informe -.-> entrega["Asistente de IA por MCP: pendiente"]
    conductor --> estado["Estado de ejecución"]
    rag["RAG aprobado: futuro"] -.-> conductor
    correo["Correo autorizado: futuro"] -.-> validacion
```

## Componentes

- [n8n](n8n.md)
- [LangGraph y conductor](langgraph-y-conductor.md)
- [Harness](harness.md)
- [Tools Playwright](tools-playwright.md)
- [Cuentas y sesiones](cuentas-y-sesiones.md)
- [Memoria y RAG](memoria-y-rag.md)
- [Validación y evidencia](validacion-y-evidencia.md)
- Entrega de informes al asistente de IA (pendiente)

El [mapa de Canvas](../mapa-del-proyecto.canvas) muestra las categorías y los vínculos con sus notas. Es una arquitectura objetivo; solo el tramo local con datos ficticios está validado.
