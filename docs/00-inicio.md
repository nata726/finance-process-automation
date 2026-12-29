---
tipo: indice
estado: documento vivo
fecha: 2026-12-23
vigencia: vigente
---

# Inicio

Aquí se empieza a leer. Esta bóveda es la **fuente principal** del proyecto: si otro documento, un PDF o un mensaje dice algo distinto, vale lo que diga aquí, con su fecha.

## Dónde estamos (2026-12-23)

- **Orden de trabajo:** los reportes del correo del Gerente, uno a la vez. La caja semanal va al final, porque se pidió aparte ([decisión del 2026-12-22](00-bitacora.md)).
- **Fase:** los seis están en la fase 1, entendimiento. Para salir de ella, Daniel recorre de 3 a 5 casos reales, uno excepcional, y valida; también hacen falta la línea base y las incidencias abiertas aceptadas por escrito ([metodología](00-metodologia.md)).
- **Lo que frena:** ninguna validación está registrada todavía.
- **Lo que sigue:** validar el proceso 1 con Daniel. Los modelos de los procesos 1 a 4 se compartieron en el grupo el 2026-12-22; no consta respuesta.

## Los seis procesos

| Proceso | Tareas | Cómo está | Expediente |
|---|---|---|---|
| [1. Recibos pendientes](procesos/1-recibos-pendientes.md) | T10, T7 | Modelo y diseño en borrador | [Cómo se hace hoy](tareas/T10-informe-sin-recibo/1-entendimiento.md) · [Modelo](tareas/T10-informe-sin-recibo/2-modelo.md) · [Diseño](tareas/T10-informe-sin-recibo/3-requisitos-y-diseno.md) |
| [2. QuickBooks sin categorizar](procesos/2-quickbooks-sin-categorizar.md) | T17 | Modelo en borrador | [Cómo se hace hoy](tareas/T17-categorias-quickbooks/1-entendimiento.md) · [Modelo](tareas/T17-categorias-quickbooks/2-modelo.md) |
| [3. Inventario](procesos/3-inventario.md) | T1 | Modelo en borrador | [Cómo se hace hoy](tareas/T1-inventario/1-entendimiento.md) · [Modelo](tareas/T1-inventario/2-modelo.md) |
| [4. Puntos de fidelidad](procesos/4-puntos-de-fidelidad.md) | T6 | Modelo en borrador | [Cómo se hace hoy](tareas/T6-millas-y-puntos/1-entendimiento.md) · [Modelo](tareas/T6-millas-y-puntos/2-modelo.md) |
| [5. Gastos de TI](procesos/5-gastos-de-ti.md) | T18 | Modelo en borrador | [Cómo se hace hoy](tareas/T18-gastos-de-ti/1-entendimiento.md) · [Modelo](tareas/T18-gastos-de-ti/2-modelo.md) |
| [6. Caja semanal](procesos/6-caja-semanal.md) | T2 | Modelo en borrador | [Cómo se hace hoy](tareas/T2-flujo-de-caja/1-entendimiento.md) · [Modelo](tareas/T2-flujo-de-caja/2-modelo.md) |

**En pausa:** la [categorización de extractos, T4](tareas/T4-categorizacion/1-entendimiento.md), queda como respaldo desde el 2026-12-21. Los [vuelos cancelados, T9](tareas/T9-vuelos-cancelados/1-entendimiento.md), no están en el orden actual.

## Qué leer según lo que busques

| Si buscas… | Abre |
|---|---|
| Qué existe hoy y qué falta | [Qué tenemos hoy](00-que-tenemos-hoy.md) |
| Cómo se coordinan las piezas y cómo se opera | [Orquestación](06-orquestacion/README.md) y [operación desde la terminal](06-orquestacion/operacion-desde-la-terminal.md) |
| Cómo se registran las contraseñas y qué cuentas ya funcionan | [Registro de credenciales](06-orquestacion/registro-de-credenciales.md) |
| Qué flujos de n8n hay | [Índice de flujos](../laboratorio/finanzas/servicio/n8n/README.md) |
| Qué falta y a quién pedírselo | [Qué necesitamos de cada reporte](02-entendimiento/requisitos-por-reporte.md) |
| Cómo observar y validar con Daniel | [Guía de observación](02-entendimiento/guia-observacion-daniel.md) |
| Qué está sin responder | [Preguntas abiertas](01-contexto/preguntas-abiertas.md) |
| Qué se decidió y cuándo | [Bitácora](00-bitacora.md) (lo último, al final) |
| Qué tiene que decidir Natalia | [Alineación por proceso](04-propuesta-agentica/alineacion-por-proceso.md) |
| Qué tan automatizable es cada proceso | [Aplicabilidad por proceso](04-propuesta-agentica/aplicabilidad-por-proceso.md) |
| Qué dice la investigación externa | [Automatización por proceso](../investigacion/automatizacion-por-proceso/README.md) |
| Las dieciocho tareas | [Inventario de tareas](02-entendimiento/inventario-de-tareas.md) |
| Quién es quién y qué significa cada término | [Actores](01-contexto/actores.md) · [Glosario](01-contexto/glosario.md) |
| Cuentas y accesos | [Mapa de flujos y accesos](02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) · [Tablero](00-tablero.base) |
| Qué se probó en el laboratorio | [Prueba de concepto](05-prueba-de-concepto/README.md) |

## Las sesiones

- [2026-12-09, reunión de arranque](01-contexto/2026-12-09-reunion-arranque.md)
- [2026-12-09, observación a Daniel](02-entendimiento/sesiones/2026-12-09-observacion.md)
- [2026-12-16, avance del agente](02-entendimiento/sesiones/2026-12-16-avance-del-agente.md)
- [2026-12-18, módulo de gastos y QuickBooks](02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md)
- [2026-12-21, los reportes del Gerente](02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md)

## Cómo saber si una nota sigue valiendo

Cada nota lleva la propiedad `vigencia`:

- **vigente:** se usa hoy.
- **respaldo:** en pausa; puede volver a hacer falta.
- **historico:** se conserva como registro; no se usa para decidir.

El [tablero](00-tablero.base) las agrupa por proceso y por vigencia.

## Cómo se mantiene al día

1. Lo que se decide o se aprende se escribe aquí primero: en el proceso, en su expediente y en la bitácora.
2. Al cerrar cada bloque se actualizan esta página y la nota del proceso.
3. Lo que está en una rama sin integrar no cuenta como vigente hasta traerlo a la bóveda. El laboratorio de Finanzas ya está dentro desde el 2026-12-28: es un prototipo que funciona en pruebas y espera la validación de Finanzas.

## Tablero de los procesos

```base
filters:
  and:
  - file.inFolder("docs/procesos")
  - note.tipo == "proceso"
properties:
  file.name:
    displayName: Proceso
  note.estado:
    displayName: Estado
  note.espera_a:
    displayName: Espera a
  note.siguiente:
    displayName: Siguiente paso
views:
- type: table
  name: Los seis procesos
  order:
  - file.name
  - note.estado
  - note.espera_a
  - note.siguiente
  sort:
  - property: note.proceso
    direction: ASC
```
