---
tipo: indice
estado: documento vivo
fecha: 2026-12-31
vigencia: vigente
---

# Inicio

Aquí se empieza a leer. Esta bóveda es la **fuente principal** del proyecto: si otro documento, un PDF o un mensaje dice algo distinto, vale lo que diga aquí, con su fecha.

> **Prioritario: [conexión con QuickBooks](procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/README.md).** Desde el 2026-12-31 lee la compañía de prueba del proveedor. Cómo funciona, guía paso a paso, pruebas y lo que falta para las compañías reales.

## Dónde estamos (2026-12-31)

- **Orden de trabajo:** los reportes del correo del Gerente, uno a la vez. La caja semanal va al final, porque se pidió aparte ([decisión del 2026-12-22](00-bitacora.md)).
- **Fase:** los seis están en la fase 1, entendimiento. Para salir de ella, el Project Manager recorre de 3 a 5 casos reales, uno excepcional, y valida; también hacen falta la línea base y las incidencias abiertas aceptadas por escrito ([metodología](00-metodologia.md)).
- **Lo logrado:** los seis modelos están en borrador; existe un prototipo técnico que funciona con datos ficticios, y el acceso a las cuentas de un proveedor se probó con cuentas reales (ocho de diez entran y descargan). Las decisiones vigentes y las abiertas están en [decisiones](00-decisiones.md).
- **Lo último (2026-12-31):** el código del reporte de recibos ya sigue su [modelo automatizado](procesos/1-recibos-pendientes/modelo-automatizado.md#8-con-qué-se-prueba): 20 de los 22 casos pasan con datos ficticios, y ya se puede comparar con el reporte del Project Manager. Falta el permiso del Gerente para usar gastos reales (P-03) y la lectura en producción (P-73).
- **También el 2026-12-31:** primera lectura de QuickBooks por su API, en la compañía de prueba. No entrega la bandeja del banco, así que el Gerente tiene que definir qué se cuenta.
- **Lo propuesto (2026-12-29):** cómo quedarían automatizados los procesos 1 a 4 sobre una [plataforma de datos](04-automatizacion/plataforma-de-datos/README.md) común. Espera la validación del Project Manager y de Tecnología.
- **Lo que frena:** ninguna validación del Project Manager está registrada todavía. Los modelos de los procesos 1 a 4 se compartieron en el grupo el 2026-12-22; no consta respuesta.
- **Lo que sigue:** validar el proceso 1 con el Project Manager.

## Los seis procesos

| Proceso | Tareas | Cómo está | Expediente |
|---|---|---|---|
| [1. Recibos pendientes](procesos/1-recibos-pendientes/README.md) | T10, T7 | Modelo y diseño en borrador | [Cómo se hace hoy](procesos/1-recibos-pendientes/1-entendimiento.md) · [Modelo](procesos/1-recibos-pendientes/2-modelo.md) · [Diseño](procesos/1-recibos-pendientes/3-requisitos-y-diseno.md) · [Automatizado](procesos/1-recibos-pendientes/modelo-automatizado.md) |
| [2. QuickBooks sin categorizar](procesos/2-quickbooks-sin-categorizar/README.md) | T17 | Modelo en borrador | [Cómo se hace hoy](procesos/2-quickbooks-sin-categorizar/1-entendimiento.md) · [Modelo](procesos/2-quickbooks-sin-categorizar/2-modelo.md) · [Automatizado](procesos/2-quickbooks-sin-categorizar/modelo-automatizado.md) |
| [3. Inventario](procesos/3-inventario/README.md) | T1 | Modelo en borrador | [Cómo se hace hoy](procesos/3-inventario/1-entendimiento.md) · [Modelo](procesos/3-inventario/2-modelo.md) · [Automatizado](procesos/3-inventario/modelo-automatizado.md) |
| [4. Puntos de fidelidad](procesos/4-puntos-de-fidelidad/README.md) | T6 | Modelo en borrador | [Cómo se hace hoy](procesos/4-puntos-de-fidelidad/1-entendimiento.md) · [Modelo](procesos/4-puntos-de-fidelidad/2-modelo.md) · [Automatizado](procesos/4-puntos-de-fidelidad/modelo-automatizado.md) |
| [5. Gastos de TI](procesos/5-gastos-de-ti/README.md) | T18 | Modelo en borrador | [Cómo se hace hoy](procesos/5-gastos-de-ti/1-entendimiento.md) · [Modelo](procesos/5-gastos-de-ti/2-modelo.md) |
| [6. Caja semanal](procesos/6-caja-semanal/README.md) | T2 | Modelo en borrador | [Cómo se hace hoy](procesos/6-caja-semanal/1-entendimiento.md) · [Modelo](procesos/6-caja-semanal/2-modelo.md) |

**En pausa:** la [categorización de extractos, T4](procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md), queda como respaldo desde el 2026-12-21. Los [vuelos cancelados, T9](procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md), no están en el orden actual.

## Qué leer según lo que busques

| Si buscas… | Abre |
|---|---|
| Qué existe hoy y qué falta | [Qué tenemos hoy](00-que-tenemos-hoy.md) |
| Dónde está el agente y desde dónde se llama | [`agente/`](../agente/README.md), el mapa de su carpeta |
| Cómo se coordinan las piezas y cómo se opera | [Orquestación](05-orquestacion/README.md), [acceso del agente](05-orquestacion/acceso-del-agente.md) y [operación desde la terminal](05-orquestacion/operacion-desde-la-terminal.md) |
| Qué hace el agente en cada cuenta y qué queda registrado | [El recorrido de una cuenta](05-orquestacion/recorrido-de-una-cuenta.md) (2026-12-31, propuesto) |
| Todas las herramientas del agente y la hoja que deja cada sesión | [La orquestación del agente](05-orquestacion/orquestacion-del-agente.md) (2026-12-31, borrador) |
| Qué habilidades tiene el agente, cómo se crea una y cómo se probó cada una | [Las habilidades del agente](05-orquestacion/habilidades/README.md) (2026-12-31, borrador) |
| Cómo se registran las contraseñas y qué cuentas ya funcionan | [Registro de credenciales](05-orquestacion/registro-de-credenciales.md) |
| Cómo se conecta QuickBooks y qué lee | [Conexión con QuickBooks](procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/README.md) |
| Qué flujos de n8n hay | [Índice de flujos](../agente/integraciones/n8n/README.md) |
| Qué falta y a quién pedírselo | [Qué necesitamos de cada reporte](02-entendimiento/requisitos-por-reporte.md) |
| Cómo observar y validar con Daniel | [Guía de observación](02-entendimiento/guia-observacion-daniel.md) |
| Qué está sin responder | [Preguntas abiertas](01-contexto/preguntas-abiertas.md) |
| Qué se decidió y cuándo | [Decisiones](00-decisiones.md) (vigentes y abiertas) · [Bitácora](00-bitacora.md) (lo último, al final) |
| Qué tiene que decidir la responsable | [Decisiones, sección «Abiertas»](00-decisiones.md#abiertas) · [Alineación por proceso](04-automatizacion/alineacion-por-proceso.md) |
| Cómo quedarían los reportes automatizados | [Plataforma de datos](04-automatizacion/plataforma-de-datos/README.md) (propuesta) y el «modelo automatizado» de los procesos 1 a 4 |
| Qué hay de verdad en los procesos 1 a 4 y qué se puede avanzar ya | [Auditoría y hoja de ruta](04-automatizacion/auditoria-y-hoja-de-ruta.md) (borrador) |
| Si sirve la lectura de gastos que ya tiene el ERP | [Revisión de viabilidad](04-automatizacion/viabilidad/2026-12-30-lectura-de-gastos-del-erp.md): viable con condiciones, para recibos (2026-12-30) |
| El paso a paso de los cuatro primeros procesos y qué se puede leer del ERP | [Recorrido de los diagramas](04-automatizacion/lectura-del-erp-por-proceso.md), caja por caja (2026-12-30) |
| Qué tan automatizable es cada proceso | [Aplicabilidad por proceso](04-automatizacion/aplicabilidad-por-proceso.md) |
| Qué dice la investigación externa | [Automatización por proceso](../investigacion/automatizacion-por-proceso/README.md) |
| Las dieciocho tareas | [Inventario de tareas](02-entendimiento/inventario-de-tareas.md) |
| Quién es quién y qué significa cada término | [Actores](01-contexto/actores.md) · [Glosario](01-contexto/glosario.md) |
| Cuentas y accesos | [Mapa de flujos y accesos](02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) · [Tablero](00-tablero.base) |
| Qué se probó en el laboratorio | [Prueba de concepto](archivo/05-prueba-de-concepto/README.md) |

## Las sesiones

- [2026-12-09, reunión de arranque](01-contexto/2026-12-09-reunion-arranque.md)
- [2026-12-09, observación a Daniel](02-entendimiento/sesiones/2026-12-09-observacion.md)
- [2026-12-16, avance del agente](02-entendimiento/sesiones/2026-12-16-avance-del-agente.md)
- [2026-12-18, módulo de gastos y QuickBooks](02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md)
- [2026-12-21, los reportes del Gerente](02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md)
- [2026-12-29, la entrega del Project Manager](02-entendimiento/sesiones/2026-12-29-entrega-del-project-manager.md)
- [2026-12-30, suscripciones y QuickBooks](02-entendimiento/sesiones/2026-12-30-suscripciones-y-quickbooks.md)

## Cómo saber si una nota sigue valiendo

Cada nota lleva la propiedad `vigencia`:

- **vigente:** se usa hoy.
- **respaldo:** en pausa; puede volver a hacer falta.
- **historico:** se conserva como registro; no se usa para decidir.

El [tablero](00-tablero.base) las agrupa por proceso y por vigencia.

## Cómo se mantiene al día

1. Lo que se decide o se aprende se escribe aquí primero: en el proceso, en su expediente y en la bitácora.
2. Al cerrar cada bloque se actualizan esta página y la nota del proceso.
3. Lo que está en una rama sin integrar no cuenta como vigente hasta traerlo a la bóveda. El código del agente ya está dentro desde el 2026-12-28: es un prototipo que funciona en pruebas y espera la validación de Finanzas.

## Tablero de los procesos

```base
filters:
  and:
  - file.inFolder("docs/procesos")
  - note.tipo == "proceso"
properties:
  note.reporte:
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
  - note.reporte
  - note.estado
  - note.espera_a
  - note.siguiente
  sort:
  - property: note.proceso
    direction: ASC
```
