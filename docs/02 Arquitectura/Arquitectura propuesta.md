---
tipo: nota
estado: propuesta
actualizado: 2026-12-10
proyecto: Inflight
---

# Arquitectura propuesta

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
    informe -.-> claude["Claude por MCP: pendiente"]
    conductor --> estado["Estado de ejecución"]
    rag["RAG aprobado: futuro"] -.-> conductor
    correo["Correo autorizado: futuro"] -.-> validacion
```

## Componentes

- [n8n](n8n.md)
- [LangGraph y conductor](LangGraph%20y%20conductor.md)
- [Harness](Harness.md)
- [Tools Playwright](Tools%20Playwright.md)
- [Cuentas y sesiones](Cuentas%20y%20sesiones.md)
- [Memoria y RAG](Memoria%20y%20RAG.md)
- [Validación y evidencia](Validacion%20y%20evidencia.md)
- [Entrega a Claude](Entrega%20a%20Claude.md)

El [mapa de Canvas](Mapa%20del%20proyecto.canvas) muestra las categorías y los vínculos con sus notas. Es una arquitectura objetivo; solo el tramo local con datos ficticios está validado.
