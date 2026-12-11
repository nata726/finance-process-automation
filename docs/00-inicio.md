---
tipo: indice
estado: documento vivo
---

# Inicio

Punto de entrada a la bóveda en Obsidian. En GitHub, el índice es el [README](../README.md).

## Dónde estamos

- **Fase:** las doce tareas están en la fase 1, entendimiento ([inventario](02-entendimiento/inventario-de-tareas.md)).
- **Ticket IFCORE-619:** es el levantamiento de T4, T6 y T9. La validación con Finanzas está prevista antes del 2026-12-18 ([levantamiento](02-entendimiento/IFCORE-619-levantamiento.md)).
- **Esperando de Daniel:** el contexto de su asistente, la lista de cuentas, el Excel y los extractos.
- **Propuesta agéntica:** es una hipótesis por validar ([propuesta](04-propuesta-agentica/propuesta-agentica.md), [canvas](04-propuesta-agentica/propuesta-agentica.canvas)).

## Mapas de contenido

| Área | Empieza por | Después |
|---|---|---|
| Método | [Metodología](00-metodologia.md) | [Bitácora](00-bitacora.md) |
| Contexto | [Reunión de arranque](01-contexto/2026-12-09-reunion-arranque.md) | [Actores](01-contexto/actores.md), [glosario](01-contexto/glosario.md), [preguntas abiertas](01-contexto/preguntas-abiertas.md) |
| Entendimiento | [Inventario de tareas](02-entendimiento/inventario-de-tareas.md) | [Sesión de observación](02-entendimiento/sesiones/2026-12-09-observacion.md), [levantamiento de IFCORE-619](02-entendimiento/IFCORE-619-levantamiento.md), [guía de observación](02-entendimiento/guia-observacion-daniel.md) |
| Cuentas y accesos | [Mapa de flujos y accesos](02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) | Una nota por cuenta en `02-entendimiento/cuentas/` |
| Restricciones y riesgos | [Restricciones y criterios](03-restricciones-y-riesgos/restricciones-y-criterios.md) | [Riesgos](03-restricciones-y-riesgos/riesgos-iniciales.md) |
| Propuesta agéntica | [Propuesta](04-propuesta-agentica/propuesta-agentica.md) | [Canvas](04-propuesta-agentica/propuesta-agentica.canvas), [arquitectura mínima](04-propuesta-agentica/arquitectura-minima.md), [criterios de viabilidad](04-propuesta-agentica/criterios-de-viabilidad.md), [revisión de la plantilla Persistent-Agent](04-propuesta-agentica/viabilidad/2026-12-11-plantilla-persistent-agent.md) y una nota por agente en `04-propuesta-agentica/agentes/` |
| Investigación | [Índice de la investigación](../investigacion/README.md) | [Laboratorio de facturas](../laboratorio/facturas/README.md) |
| Tableros | [Tablero de cuentas y agentes](00-tablero.base) | El de la investigación se enlaza cuando entre al repositorio |

## Cuentas por segmento

```base
filters:
  and:
  - file.inFolder("docs/02-entendimiento/cuentas")
  - note.tipo == "cuenta"
properties:
  file.name:
    displayName: Cuenta
  note.ola:
    displayName: Ola
  note.tareas:
    displayName: Tareas
  note.acceso_actual:
    displayName: Acceso hoy
  note.acceso_objetivo:
    displayName: Acceso objetivo
views:
- type: table
  name: Cuentas por segmento
  groupBy:
    property: note.segmento
    direction: ASC
  order:
  - file.name
  - note.tareas
  - note.ola
  - note.acceso_actual
  - note.acceso_objetivo
```

## Agentes por ola

```base
filters:
  and:
  - file.inFolder("docs/04-propuesta-agentica/agentes")
  - note.tipo == "agente"
properties:
  file.name:
    displayName: Agente
  note.tareas:
    displayName: Tareas
  note.autonomia_inicial:
    displayName: Autonomía inicial
views:
- type: table
  name: Agentes por ola
  groupBy:
    property: note.ola
    direction: ASC
  order:
  - file.name
  - note.tareas
  - note.autonomia_inicial
```

Las vistas completas están en el [tablero de cuentas y agentes](00-tablero.base).
