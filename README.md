# Automatización de funciones de PM — InflightLLC

## Propósito

Este proyecto documenta con rigor el entendimiento, el modelado, el diseño, la construcción y la validación de la automatización del trabajo manual que hoy hace **Daniel en Finanzas** de InflightLLC.

En este proyecto, **«funciones de PM» se refiere a ese trabajo**. No se refiere al desarrollo de *project management* que lleva el equipo técnico.

El objetivo no es la solución más rápida, sino un proceso serio de automatización con productos sólidos y explicables. Por eso el orden es siempre el mismo: entender a fondo, modelar y, solo entonces, construir. La rapidez se consigue avanzando tarea por tarea, sin saltarse fases. El método completo está en [docs/00-metodologia.md](docs/00-metodologia.md).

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

| Documento | Contenido |
|-----------|-----------|
| [Inicio](docs/00-inicio.md) | Punto de entrada en Obsidian: dónde estamos, mapas de contenido y tableros de cuentas, agentes y expedientes |
| [Metodología](docs/00-metodologia.md) | Fases por tarea, condiciones para avanzar, modelos, explicabilidad, papeles |
| [Bitácora](docs/00-bitacora.md) | Registro cronológico de sesiones, decisiones, validaciones y pendientes |
| [Reunión de arranque](docs/01-contexto/2026-12-09-reunion-arranque.md) | Ficha de la reunión del 2026-12-09 centrada en Natalia y Daniel |
| [Actores](docs/01-contexto/actores.md) | Personas y su papel |
| [Glosario](docs/01-contexto/glosario.md) | Términos y correcciones a la transcripción |
| [Preguntas abiertas](docs/01-contexto/preguntas-abiertas.md) | Lista viva de preguntas, a quién hacerlas y para qué sirven |
| [Inventario de tareas](docs/02-entendimiento/inventario-de-tareas.md) | Tareas T1–T12 y candidatas T13–T16, lo que se sabe y lo que falta |
| [Mapa de procesos de Finanzas](docs/02-entendimiento/mapa-de-procesos.md) | Los nueve procesos que describen los archivos de Daniel, la cadena entre ellos, una ficha SIPOC por proceso y lo que falta por persona |
| [Guía de observación](docs/02-entendimiento/guia-observacion-daniel.md) | Protocolo y plantilla para observar el trabajo de Daniel |
| [Sesión de observación](docs/02-entendimiento/sesiones/2026-12-09-observacion.md) | Lo que se observó del trabajo de Daniel el 2026-12-09: tareas, reglas candidatas, datos, controles y excepciones |
| [Levantamiento de IFCORE-619](docs/02-entendimiento/IFCORE-619-levantamiento.md) | Seguimiento de los criterios de aceptación del ticket: qué está documentado y qué falta |
| [Mapa de flujos y accesos de IFCORE-619](docs/02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) | Vista gráfica del contexto del asistente de Daniel, las cuentas por tarea, el orden para revisarlas y el inicio de sesión |
| [Cuentas](docs/02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) | Una nota por cuenta en `docs/02-entendimiento/cuentas/`, con su segmento, ola y nivel de acceso; la tabla está en la sección 3 del mapa |
| [Expedientes por tarea](docs/tareas/T4-categorizacion/1-entendimiento.md) | Fase 1, en borrador: T4 con su [modelo](docs/tareas/T4-categorizacion/2-modelo.md), [T6](docs/tareas/T6-millas-y-puntos/1-entendimiento.md) y [T9](docs/tareas/T9-vuelos-cancelados/1-entendimiento.md). Los valida Daniel |
| [**Propuesta final**](docs/06-propuesta-final.md) | **Lo que ya funciona y cómo sigue:** estado de los 11 procesos, arquitectura (entradas, reglas fijas, agente y memoria), controles, decisiones pendientes y olas. Borrador para validar con Daniel y aprobar con Miki |
| [Propuesta agéntica](docs/04-propuesta-agentica/propuesta-agentica.md) | Hipótesis por validar: agentes para T1–T12, olas, principios y tensiones abiertas; una nota por agente y un [canvas](docs/04-propuesta-agentica/propuesta-agentica.canvas). La acompañan la [arquitectura mínima](docs/04-propuesta-agentica/arquitectura-minima.md), los [criterios de viabilidad](docs/04-propuesta-agentica/criterios-de-viabilidad.md) con sus revisiones, entre ellas la [viabilidad de la propuesta por proceso](docs/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md), y una guía de [conceptos](docs/04-propuesta-agentica/conceptos-de-la-arquitectura.md) |
| [Restricciones y criterios](docs/03-restricciones-y-riesgos/restricciones-y-criterios.md) | Restricciones, criterios de priorización y de éxito |
| [Riesgos iniciales](docs/03-restricciones-y-riesgos/riesgos-iniciales.md) | Riesgos generales y sus controles |
| [Cómo contribuir](CONTRIBUTING.md) | Flujo de git: ramas, commits, pull requests, revisores y confidencialidad, y el modo actual de una sola responsable |

## Estructura

```
README.md
CONTRIBUTING.md                 flujo de git y de pull requests
.github/                        plantilla de pull request
fuentes/                        originales confidenciales (transcripciones, extractos); nunca se versiona
docs/
  00-inicio.md                  punto de entrada en Obsidian
  00-tablero.base               vistas de cuentas, agentes y expedientes (Obsidian Bases)
  00-metodologia.md
  00-bitacora.md
  01-contexto/                  contexto común: reunión, actores, glosario, preguntas abiertas
  02-entendimiento/             visión de conjunto: inventario de tareas, mapa de procesos, guía de observación, notas de sesiones
    cuentas/                    una nota por cuenta de donde sale la información
  03-restricciones-y-riesgos/   restricciones, criterios y riesgos generales
  04-propuesta-agentica/        propuesta agéntica (hipótesis), una nota por agente, revisiones de viabilidad y su canvas
  plantillas/                   plantillas de nota de cuenta, de agente y de revisión de viabilidad
  tareas/Tn-nombre/             expediente por tarea: T4, T6 y T9, en la fase 1 (borrador)
investigacion/                  investigación de apoyo: plataformas, hipótesis técnicas, diseño del agente, fuentes externas, borradores de modelos
laboratorio/facturas/           exploración técnica de la recuperación de facturas (T7), con datos ficticios
```

## Investigación y laboratorio

- [Investigación](investigacion/README.md): material de trabajo que sostiene el modelado. Lo que se valida pasa a `docs/` por pull request.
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
