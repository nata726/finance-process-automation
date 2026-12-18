---
tipo: indice
estado: documento vivo
---

# Inicio

Punto de entrada a la bóveda en Obsidian. En GitHub, el índice es el [README](../README.md).

## Dónde estamos

- **Fase:** las doce tareas están en la fase 1, entendimiento ([inventario](02-entendimiento/inventario-de-tareas.md)).
- **Ticket IFCORE-619:** es el levantamiento de T4, T6 y T9. La entrega es hasta el 2026-12-18, fin del sprint ([plan día por día](02-entendimiento/IFCORE-619-levantamiento.md), en «Espacio para mejorar el entendimiento»).
- **Informe para Fabián y la dirección:** el [informe de procesos](02-entendimiento/IFCORE-619-informe-de-procesos.md) reúne en un solo documento el panorama, el material de Daniel, los tres procesos del ticket, las herramientas propuestas y las decisiones pendientes (2026-12-14).
- **Ingeniería de procesos:** la pidió Fabián el 2026-12-11. Hay un [mapa de procesos de Finanzas](02-entendimiento/mapa-de-procesos.md) y expedientes de [T4](tareas/T4-categorizacion/1-entendimiento.md), [T6](tareas/T6-millas-y-puntos/1-entendimiento.md) y [T9](tareas/T9-vuelos-cancelados/1-entendimiento.md), con entendimiento y modelo en borrador, listos para validar por mensajes con Daniel (2026-12-14). Las [herramientas por proceso](04-propuesta-agentica/herramientas-por-proceso.md) son una propuesta por validar. Para presentarlos a Fabián, el [tablero de FigJam](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=10-455) reúne los diagramas: la propuesta (secciones 1 a 6), la cadena de procesos (7), T4 por roles (8), T6 (9), T9 (10), las herramientas propuestas (11), el panorama de los procesos (12) y su incorporación por olas (13). El [mapa de procesos](02-entendimiento/mapa-de-procesos.md) abre con el panorama en una página.
- **Recibido de Daniel:** cuatro archivos MD de su asistente (2026-12-11).
- **Esperando de Daniel:** el motor de categorización con `rules/inflight.json`, el material de T6 y T9, la lista de cuentas, el Excel y los extractos.
- **Propuesta final (2026-12-17):** [lo que ya funciona y cómo sigue](06-propuesta-final/README.md) y su [orquestación](06-propuesta-final/orquestacion.md), en borrador para validar con Daniel y aprobar con Miki.
- **Propuesta agéntica:** es una hipótesis por validar ([propuesta](04-propuesta-agentica/propuesta-agentica.md), [canvas](04-propuesta-agentica/propuesta-agentica.canvas)).

## Mapas de contenido

| Área | Empieza por | Después |
|---|---|---|
| Método | [Metodología](00-metodologia.md) | [Bitácora](00-bitacora.md) |
| Contexto | [Reunión de arranque](01-contexto/2026-12-09-reunion-arranque.md) | [Actores](01-contexto/actores.md), [glosario](01-contexto/glosario.md), [preguntas abiertas](01-contexto/preguntas-abiertas.md) |
| Entendimiento | [Inventario de tareas](02-entendimiento/inventario-de-tareas.md) | [Informe de procesos](02-entendimiento/IFCORE-619-informe-de-procesos.md), [Mapa de procesos de Finanzas](02-entendimiento/mapa-de-procesos.md), [sesión de observación](02-entendimiento/sesiones/2026-12-09-observacion.md), [levantamiento de IFCORE-619](02-entendimiento/IFCORE-619-levantamiento.md), [guía de observación](02-entendimiento/guia-observacion-daniel.md) |
| Expedientes por tarea | [T4: categorización](tareas/T4-categorizacion/1-entendimiento.md) | [Modelo de T4](tareas/T4-categorizacion/2-modelo.md), [T6: millas y puntos](tareas/T6-millas-y-puntos/1-entendimiento.md), [T9: vuelos cancelados](tareas/T9-vuelos-cancelados/1-entendimiento.md) |
| Cuentas y accesos | [Mapa de flujos y accesos](02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) | Una nota por cuenta en `02-entendimiento/cuentas/` |
| Restricciones y riesgos | [Restricciones y criterios](03-restricciones-y-riesgos/restricciones-y-criterios.md) | [Riesgos](03-restricciones-y-riesgos/riesgos-iniciales.md) |
| Propuesta agéntica | [Propuesta](04-propuesta-agentica/propuesta-agentica.md) | [Herramientas por proceso](04-propuesta-agentica/herramientas-por-proceso.md), [Conceptos de la arquitectura](04-propuesta-agentica/conceptos-de-la-arquitectura.md), [canvas](04-propuesta-agentica/propuesta-agentica.canvas), [arquitectura mínima](04-propuesta-agentica/arquitectura-minima.md), [criterios de viabilidad](04-propuesta-agentica/criterios-de-viabilidad.md), [viabilidad de la propuesta por proceso](04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md), [revisión de la plantilla Persistent-Agent](04-propuesta-agentica/viabilidad/2026-12-11-plantilla-persistent-agent.md) y una nota por agente en `04-propuesta-agentica/agentes/` |
| Investigación | [Índice de la investigación](../investigacion/README.md) | [Laboratorio de facturas](../laboratorio/facturas/README.md) |
| Tableros | [Tablero de cuentas, agentes y expedientes](00-tablero.base) | [Tablero de la investigación](../investigacion/tablero.base): pedidos, modelos en borrador e investigación por tema; [tablero de FigJam](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=10-455) para presentar los diagramas |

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

## Expedientes por tarea

```base
filters:
  and:
  - file.inFolder("docs")
  - or:
    - note.tipo == "entendimiento"
    - note.tipo == "modelo"
    - note.tipo == "mapa"
properties:
  file.name:
    displayName: Nota
  note.tarea:
    displayName: Tarea
  note.tipo:
    displayName: Tipo
  note.estado:
    displayName: Estado
views:
- type: table
  name: Expedientes por tarea
  groupBy:
    property: note.tarea
    direction: ASC
  order:
  - file.name
  - note.tipo
  - note.estado
```

Las vistas completas están en el [tablero de cuentas, agentes y expedientes](00-tablero.base).
