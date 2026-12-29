# Automatización de funciones de PM — InflightLLC

## Orquestación

El proyecto ya tiene un producto en prueba. **Su núcleo es un agente persistente** ([`laboratorio/finanzas/cerebro/`](laboratorio/finanzas/cerebro/README.md)):
- orquesta, vigila las ejecuciones y explica los resultados;
- responde al Project Manager;
- aprende solo con aprobación.

Las demás piezas son sus entradas y sus manos:
- **n8n** trae el trabajo.
- **El servicio de Finanzas** lo hace con reglas fijas.
- **Un agente de login** revisa LifeMiles.

```mermaid
flowchart LR
    subgraph client ["Project Manager"]
        correoPm["Correo: aprobar y avisos"]
        chatPm["Chat con el registro"]
    end
    subgraph gateway ["Entradas"]
        n8nFlujos["n8n: correo, carpeta, horario"]
    end
    subgraph service ["Núcleo y manos"]
        nucleo["Núcleo: agente persistente"]
        servicioFinanzas["Servicio con reglas fijas"]
        agenteLogin["Agente de login de millas"]
    end
    subgraph datastore ["Datos en el equipo"]
        memoriaNucleo["Conversaciones y lecciones"]
        trabajosEventos["Trabajos, eventos y millas"]
    end
    correoPm <-->|"Aprueba y recibe resultados"| n8nFlujos
    chatPm <-->|"Pregunta y ve cada paso"| nucleo
    n8nFlujos -->|"Pide trabajos y cuenta errores"| servicioFinanzas
    nucleo <-->|"Vigila, consulta y explica"| servicioFinanzas
    servicioFinanzas -->|"Encarga la revisión"| agenteLogin
    nucleo -->|"Recuerda y propone"| memoriaNucleo
    servicioFinanzas -->|"Guarda cada trabajo"| trabajosEventos
```

- **El detalle de punta a punta:** [orquestación](docs/06-propuesta-final/orquestacion.md), con las secuencias de un extracto, de millas y de la vigilancia, los estados de cada trabajo y los contratos entre piezas.
- **La propuesta completa:** [propuesta final](docs/06-propuesta-final/README.md).
- **El código:** [`laboratorio/finanzas/`](laboratorio/finanzas/README.md#estructura).

## Propósito

Este proyecto documenta con rigor el entendimiento, el modelado, el diseño, la construcción y la validación de la automatización del trabajo manual que hoy hace **Daniel en Finanzas** de InflightLLC.

En este proyecto, **«funciones de PM» se refiere a ese trabajo**. No se refiere al desarrollo de *project management* que lleva el equipo técnico.

El objetivo no es la solución más rápida, sino un proceso serio de automatización con productos sólidos y explicables. Por eso el orden es siempre el mismo: entender a fondo, modelar y, solo entonces, construir. La rapidez se consigue avanzando tarea por tarea, sin saltarse fases. El método completo está en [docs/00-metodologia.md](docs/00-metodologia.md).

## Para revisar el proyecto

Si vienes a revisar, empieza por la **[guía de revisión](docs/00-guia-de-revision.md)** y por **[qué tenemos hoy](docs/00-que-tenemos-hoy.md)**.

## Alcance actual

- **Dentro:**
  - las tareas manuales de Daniel en Finanzas;
  - los encargos de la reunión de arranque (2026-12-09) en los que participan Natalia o Daniel.
  - Ver el [inventario de tareas](docs/02-entendimiento/inventario-de-tareas.md).
- **Fuera:**
  - los pendientes del módulo de gastos que lleva el equipo técnico;
  - el desarrollo de *project management*;
  - el resto de temas de esa reunión.
  - Están listados en la [ficha de la reunión](docs/01-contexto/2026-12-09-reunion-arranque.md) solo para trazabilidad.

## Principios de trabajo

1. **Entender antes de automatizar.** Primero se observa y se documenta cómo se hace hoy cada tarea, con una línea base medida.
2. **Modelar antes de construir.** Cada tarea se representa con cuatro modelos: proceso, datos, reglas y control. La solución sale de esos modelos, y el modelo de reglas tiene que reproducir casos reales.
3. **Trazabilidad.** Cada requisito remite a su fuente (reunión, sesión, persona, fecha). Cada decisión queda registrada con las alternativas que se consideraron y el porqué.
4. **Hechos separados de supuestos.** Todo se etiqueta como *Explícito*, *Inferido* o *Por confirmar* hasta validarlo.
5. **Personas en el ciclo.** Ninguna automatización envía, publica, borra o modifica información de otras personas sin un punto de aprobación definido.
6. **Mínimo acceso y confidencialidad.** Las cifras de la empresa son confidenciales incluso dentro de ella: no aparecen en esta documentación y los ejemplos usan datos sintéticos.
7. **Reversibilidad.** Toda automatización tiene una forma documentada de apagarse y de volver al proceso manual.
8. **Medición.** Se mide la línea base antes de construir y se compara después.
9. **Explicabilidad.** Todo producto en operación tiene una ficha de producto que explica qué hace, con qué datos y reglas, dónde decide una persona y cómo se comprobó que funciona.

## Documentación

La columna «Vigencia» dice si el documento se usa hoy (vigente), está en pausa (respaldo) o se guarda como registro (histórico). Cada nota lo repite en su propiedad `vigencia`.

| Documento | Contenido | Vigencia |
|-----------|-----------|----------|
| [Inicio](docs/00-inicio.md) | Punto de entrada: dónde estamos, los seis procesos y qué leer | vigente |
| [Qué tenemos hoy](docs/00-que-tenemos-hoy.md) | Resumen para la revisión: qué existe, qué funciona, qué es prototipo y qué falta | vigente |
| [Orquestación](docs/06-orquestacion/README.md) | Cómo se coordinan las piezas del asistente: proceso, datos, reglas y control; con la [guía de operación desde la terminal](docs/06-orquestacion/operacion-desde-la-terminal.md) | vigente |
| Procesos | Una nota guía por proceso, en el orden de trabajo: [1. recibos pendientes](docs/procesos/1-recibos-pendientes.md), [2. QuickBooks sin categorizar](docs/procesos/2-quickbooks-sin-categorizar.md), [3. inventario](docs/procesos/3-inventario.md), [4. puntos de fidelidad](docs/procesos/4-puntos-de-fidelidad.md), [5. gastos de TI](docs/procesos/5-gastos-de-ti.md) y [6. caja semanal](docs/procesos/6-caja-semanal.md) | vigente |
| Expedientes de los seis procesos | Fase 1, en borrador; los valida Daniel. [T10, recibos](docs/tareas/T10-informe-sin-recibo/1-entendimiento.md), [T17, QuickBooks](docs/tareas/T17-categorias-quickbooks/1-entendimiento.md), [T1, inventario](docs/tareas/T1-inventario/1-entendimiento.md), [T6, puntos](docs/tareas/T6-millas-y-puntos/1-entendimiento.md), [T18, gastos de TI](docs/tareas/T18-gastos-de-ti/1-entendimiento.md) y [T2, caja](docs/tareas/T2-flujo-de-caja/1-entendimiento.md) | vigente |
| Expedientes fuera del orden actual | [T4, categorización](docs/tareas/T4-categorizacion/1-entendimiento.md), en pausa desde el 2026-12-21, y [T9, vuelos cancelados](docs/tareas/T9-vuelos-cancelados/1-entendimiento.md) | respaldo |
| [Requisitos por reporte](docs/02-entendimiento/requisitos-por-reporte.md) | Qué hace falta para cada reporte y a quién se le pide | vigente |
| [Alineación por proceso](docs/04-propuesta-agentica/alineacion-por-proceso.md) | Contradicciones entre documentos y lo que decide Natalia | vigente |
| [Aplicabilidad por proceso](docs/04-propuesta-agentica/aplicabilidad-por-proceso.md) | Qué tan difícil es automatizar cada proceso y por dónde se puede empezar | vigente |
| [Inventario de tareas](docs/02-entendimiento/inventario-de-tareas.md) | Tareas T1–T12 y candidatas T13–T18, lo que se sabe y lo que falta | vigente |
| [Metodología](docs/00-metodologia.md) | Fases por tarea, condiciones para avanzar, modelos, explicabilidad, papeles | vigente |
| [Bitácora](docs/00-bitacora.md) | Registro cronológico de sesiones, decisiones, validaciones y pendientes | vigente |
| [Preguntas abiertas](docs/01-contexto/preguntas-abiertas.md) | Lista viva de preguntas, a quién hacerlas y para qué sirven | vigente |
| [Actores](docs/01-contexto/actores.md) y [glosario](docs/01-contexto/glosario.md) | Personas y su papel; términos y correcciones a la transcripción | vigente |
| Sesiones | [Arranque, 9 de diciembre](docs/01-contexto/2026-12-09-reunion-arranque.md), [observación, 9](docs/02-entendimiento/sesiones/2026-12-09-observacion.md), [avance, 16](docs/02-entendimiento/sesiones/2026-12-16-avance-del-agente.md), [módulo de gastos y QuickBooks, 18](docs/02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md) y [reportes del Gerente, 21](docs/02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md) | vigente |
| [Guía de observación](docs/02-entendimiento/guia-observacion-daniel.md) | Protocolo para observar el trabajo de Daniel y validar el entendimiento | vigente |
| [Mapa de procesos de Finanzas](docs/02-entendimiento/mapa-de-procesos.md) | Los nueve procesos que describen los archivos de Daniel, con una ficha por proceso | vigente, salvo el orden por olas |
| [Levantamiento de IFCORE-619](docs/02-entendimiento/IFCORE-619-levantamiento.md) | Criterios de aceptación del ticket: qué está documentado y qué falta | vigente, salvo el orden y el alcance |
| [Mapa de flujos y accesos](docs/02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) | Cuentas por tarea y su acceso; hay una nota por cuenta en `docs/02-entendimiento/cuentas/` | vigente, salvo el MVP y las olas |
| [Restricciones y criterios](docs/03-restricciones-y-riesgos/restricciones-y-criterios.md) | Restricciones, criterios de priorización y de éxito | vigente |
| [Riesgos iniciales](docs/03-restricciones-y-riesgos/riesgos-iniciales.md) | Riesgos generales y sus controles | vigente |
| [Criterios de viabilidad](docs/04-propuesta-agentica/criterios-de-viabilidad.md) y [conceptos](docs/04-propuesta-agentica/conceptos-de-la-arquitectura.md) | Cómo se revisa un diseño y qué significa cada término técnico | vigente |
| [Propuesta agéntica](docs/04-propuesta-agentica/propuesta-agentica.md) | Hipótesis del 11 de diciembre, con T4 primero. La acompañan la [arquitectura mínima](docs/04-propuesta-agentica/arquitectura-minima.md), las [herramientas por proceso](docs/04-propuesta-agentica/herramientas-por-proceso.md), el [acceso del agente](docs/04-propuesta-agentica/acceso-del-agente.md), la [tecnología del agente](docs/04-propuesta-agentica/viabilidad/2026-12-17-tecnologia-agente-persistente.md) y la [viabilidad por proceso](docs/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md) | respaldo |
| [Prueba de concepto](docs/05-prueba-de-concepto/README.md) | Agente persistente con datos ficticios, del 16 de diciembre, y [comparativa de alternativas](docs/05-prueba-de-concepto/6-comparativa.md) | respaldo |
| [Propuesta final](docs/06-propuesta-final/README.md) | Propuesta del 17 de diciembre con lo que ya funcionaba: estado de los procesos, arquitectura, controles y su [orquestación](docs/06-propuesta-final/orquestacion.md). La visión actual está en «Qué tenemos hoy» y en «Orquestación» | respaldo |
| [Informe de procesos](docs/02-entendimiento/IFCORE-619-informe-de-procesos.md) | Lo que se sabía el 14 de diciembre, con el orden anterior | histórico |
| [Cómo contribuir](CONTRIBUTING.md) | Flujo de git: ramas, commits, pull requests, revisores y confidencialidad, y el modo actual de una sola responsable | vigente |

## Estructura

| Carpeta | Qué tiene | Se versiona |
|---|---|---|
| `docs/` | **El expediente con el método:** contexto, entendimiento, restricciones, propuesta agéntica, prueba de concepto (`05`) y propuesta final con su orquestación (`06`) | Sí |
| `laboratorio/finanzas/` | **El producto en prueba.** El núcleo en `cerebro/`, el servicio y los workflows de n8n en `servicio/`, el agente de login en `puntos/`, las reglas en `procesos/`, y sus pruebas | Sí |
| `laboratorio/facturas/` | Exploración técnica separada: recuperación de facturas (T7), con datos ficticios | Sí |
| `laboratorio/viabilidad/` | Pruebas de viabilidad con datos ficticios: escritura en el Excel, pausa y reanudación | Sí |
| `investigacion/` | Insumo de la investigación: plataformas, diseño, modelos y referencias. Lo que se valida pasa a `docs/` | Sí |
| `.github/` | Plantilla de pull request y pruebas automáticas (`workflows/pruebas.yml`) | Sí |
| `fuentes/` | Originales confidenciales: transcripciones y extractos | **Nunca** |

```
docs/
  00-inicio.md                  punto de entrada en Obsidian
  00-tablero.base               tableros de Obsidian (Obsidian Bases)
  00-metodologia.md
  00-bitacora.md
  01-contexto/                  contexto común: reunión, actores, glosario, preguntas abiertas
  02-entendimiento/             visión de conjunto: inventario de tareas, mapa de procesos, guía de observación, notas de sesiones
    cuentas/                    una nota por cuenta de donde sale la información
  03-restricciones-y-riesgos/   restricciones, criterios y riesgos generales
  04-propuesta-agentica/        alineación y aplicabilidad por proceso; de respaldo, la propuesta agéntica, sus agentes y sus revisiones
  05-prueba-de-concepto/        agente persistente con datos ficticios (respaldo)
  06-orquestacion/              modelo de la orquestación del asistente y guía de operación desde la terminal
  06-propuesta-final/           propuesta del 17 de diciembre y su orquestación (respaldo)
  plantillas/                   plantillas de nota de cuenta, de agente y de revisión de viabilidad
  procesos/                     una nota guía por cada uno de los seis procesos
  tareas/Tn-nombre/             expediente por tarea: los seis en orden (T10, T17, T1, T6, T18, T2) y, de respaldo, T4 y T9; en la fase 1 (borrador)
investigacion/                  investigación de apoyo: plataformas, hipótesis técnicas, diseño del agente, fuentes externas, borradores de modelos
laboratorio/                    pruebas técnicas con datos ficticios: facturas (T7), finanzas y viabilidad
```

## Investigación y laboratorio

- [Investigación](investigacion/README.md): material de trabajo que sostiene el modelado. Lo que se valida pasa a `docs/` por pull request. Lo más reciente es la [automatización por proceso](investigacion/automatizacion-por-proceso/README.md).
- [Laboratorio de Finanzas](laboratorio/finanzas/README.md): el producto en prueba, con su núcleo.
- [Laboratorio de facturas](laboratorio/facturas/README.md): prueba técnica con cuentas y documentos ficticios. No es una implementación aprobada ni valida los procesos de Finanzas.
- La carpeta del proyecto es también una bóveda de Obsidian. Se entra por el [inicio](docs/00-inicio.md); el [mapa del proyecto](investigacion/mapa-del-proyecto.canvas) recorre la investigación, el [tablero de la investigación](investigacion/tablero.base) agrupa pedidos, modelos y temas, y el [canvas de la propuesta](docs/04-propuesta-agentica/propuesta-agentica.canvas) une cuentas y agentes.

## Convenciones

- Fechas en formato `AAAA-MM-DD`.
- Cada documento indica su estado: **borrador**, **revisado** o **aprobado**.
- Las fuentes se citan con la marca de tiempo de la transcripción `[mm:ss]` o con la fecha de la sesión.
- Diagramas en Mermaid dentro del Markdown; reglas en tablas de decisión.
- Control de versiones con git y GitHub según [CONTRIBUTING.md](CONTRIBUTING.md):
  - `dev` es la rama de integración y `main` la versión estable;
  - una rama por cambio, que sale de `dev` y vuelve por pull request a `dev`;
  - pull requests pequeños, con dos revisores;
  - nunca un commit directo en `dev` ni en `main`.
- `fuentes/` nunca se versiona.
