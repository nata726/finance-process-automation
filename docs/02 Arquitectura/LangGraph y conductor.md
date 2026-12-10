---
tipo: nota
estado: propuesta
actualizado: 2026-12-10
proyecto: Inflight
---

# LangGraph y conductor

## Resumen

El conductor mantiene el orden del proceso y su estado. Las decisiones de autorización y las condiciones para guardar un resultado se aplican en código.

## Laboratorio

Etapas prepare, collect, verify, persist y report. Se conservan checkpoints por ejecución. El trabajador actual es local y único.

## Proyección

Interrupción con needs_input, reanudación explícita, separación por organización/cuenta y recuperación de trabajos. Un paso con modelo podrá ayudar a clasificar o decidir entre tools permitidas; no ampliará permisos.

Ver [Harness](Harness.md), [Memoria](Memoria%20y%20RAG.md) y [Conceptos de Abad](../05%20Reuniones%20y%20fuentes/Conceptos%20de%20Abad.md).
