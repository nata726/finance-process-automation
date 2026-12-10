---
tipo: nota
estado: propuesta
actualizado: 2026-12-10
proyecto: Inflight
---

# Memoria y RAG

## Resumen

Separar estado de ejecución, registro de resultados, conocimiento aprobado y secretos. Obsidian organiza documentación humana; no conecta automáticamente sus notas a un agente.

| Capa | Contenido | Estado |
| --- | --- | --- |
| Checkpoints | Etapa y avance por ejecución | SQLite local en el laboratorio |
| Registro de trabajos | Documentos, eventos y deduplicación | SQLite local en el laboratorio |
| RAG | Procedimientos aprobados, versiones y procedencia | Pendiente |
| Memoria a largo plazo | Hechos y reglas validados, con alcance y retención | Por diseñar |
| Gestor de secretos | Tokens y sesiones autenticadas | Por definir para cuentas reales |

Una nota nueva no se incorpora automáticamente al RAG. Se propondrá un conjunto aprobado, separado por organización, con fuente, vigencia y exclusión de secretos. Las entradas externas nunca podrán cambiar permisos por sí mismas.

Ver [Abad](../05%20Reuniones%20y%20fuentes/Conceptos%20de%20Abad.md) y [persistencia de LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence).
