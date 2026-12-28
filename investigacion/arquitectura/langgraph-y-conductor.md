---
tipo: nota
estado: propuesta
actualizado: 2026-12-10
proyecto: Inflight
vigencia: respaldo
---

# LangGraph y conductor

## Resumen

El conductor mantiene el orden del proceso y su estado. Las decisiones de autorización y las condiciones para guardar un resultado se aplican en código.

## Laboratorio

Etapas prepare, collect, verify, persist y report. Se conservan checkpoints por ejecución. El trabajador actual es local y único.

## Proyección

Interrupción con needs_input, reanudación explícita, separación por organización/cuenta y recuperación de trabajos. Un paso con modelo podrá ayudar a clasificar o decidir entre tools permitidas; no ampliará permisos.

Ver [Harness](harness.md), [Memoria](memoria-y-rag.md) y Conceptos de Abad.
