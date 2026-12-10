---
tipo: procedimiento
estado: activo
actualizado: 2026-12-10
proyecto: Inflight
---

# Trabajo entre Codex y Claude

## Resumen

GitHub conserva los archivos compartidos. Obsidian permite leerlos y editarlos. Codex y Claude Code usan esos mismos archivos como contexto de proyecto; no comparten automáticamente chats privados ni memoria interna.

## Entradas de contexto

- [AGENTS.md](../../AGENTS.md): reglas y mapa de lectura para Codex.
- [CLAUDE.md](../../CLAUDE.md): entrada de Claude Code que importa el contexto común.
- [Contexto común](../../CONTEXTO_COMPARTIDO.md): objetivos, decisiones, estado y límites.
- [Investigación y aportes de Codex](Aportes%20de%20Codex.md).
- [Contexto de Claude por integrar](Aportes%20de%20Claude.md).
- [Bitácora](Bitacora.md) y [Decisiones](../01%20Proyecto/Decisiones.md).

## Rutina

1. Actualizar la copia del repositorio antes de trabajar, conciliando cambios locales.
2. Leer el contexto común y el estado del piloto.
3. Identificar qué archivos modificará cada asistente; evitar escribir simultáneamente el mismo archivo.
4. Añadir evidencia y distinguir confirmado, propuesto y pendiente.
5. Registrar qué cambió, su validación y el siguiente paso.
6. Versionar los cambios y resolver diferencias antes del siguiente relevo.

No importar automáticamente toda la bóveda en un RAG. El conocimiento para el agente se aprueba por separado. No activar sincronización automática, plugins externos ni conexiones a cuentas empresariales como efecto de crear estas notas.
