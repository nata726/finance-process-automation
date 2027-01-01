# Automatización de procesos de Finanzas — InflightLLC

Documentación y prototipo de la automatización del trabajo manual que hoy hace el **Project Manager de Finanzas** de InflightLLC: los reportes que pide la Gerencia y las tareas que los alimentan.

> **Estado al 2026-12-29.** Los seis procesos tienen su modelo en borrador, a la espera de la validación del Project Manager. El prototipo técnico ya funciona de punta a punta con datos ficticios, y el acceso a las cuentas de un proveedor se probó con cuentas reales: de diez, siete entran y descargan sus facturas. **Lo que falta para pasar a operación** es esa validación y la autorización de la Gerencia.

## Empieza aquí

| Si quieres… | Abre |
|---|---|
| Una vista de conjunto en una página | [Qué tenemos hoy](docs/00-que-tenemos-hoy.md) |
| Revisar el proyecto con orden | [Documentación](docs/README.md) |
| Leer la documentación completa | [Inicio](docs/00-inicio.md) |
| Entender cómo se coordinan las piezas | [Orquestación](docs/05-orquestacion/README.md) |
| Saber qué se decidió y cuándo | [Decisiones](docs/00-decisiones.md) · [Bitácora](docs/00-bitacora.md) |

El nombre interno del proyecto es «Automatización de funciones de PM». **«Funciones de PM» se refiere a ese trabajo de Finanzas,** no al desarrollo de *project management* que lleva el equipo técnico.

## Los seis procesos

Son los reportes que pidió el Gerente, en el orden en que se trabajan. Todos están en la primera fase, con el modelo en borrador y a la espera de la validación del Project Manager.

| # | Proceso | Cómo está |
|---|---------|-----------|
| 1 | [Recibos pendientes](docs/procesos/1-recibos-pendientes/README.md) | El más avanzado: tiene un diseño preliminar y una guía para hacerlo a mano. Sin aprobar |
| 2 | [QuickBooks sin categorizar](docs/procesos/2-quickbooks-sin-categorizar/README.md) | Falta que el Gerente defina qué cuenta como «sin categorizar» |
| 3 | [Inventario de activos](docs/procesos/3-inventario/README.md) | Depende de recorrer compras reales; el proveedor pone límites de acceso |
| 4 | [Puntos de fidelidad](docs/procesos/4-puntos-de-fidelidad/README.md) | Falta que el Gerente defina el formato del reporte |
| 5 | [Gastos de TI](docs/procesos/5-gastos-de-ti/README.md) | Falta que el Gerente defina el alcance y el periodo |
| 6 | [Caja semanal](docs/procesos/6-caja-semanal/README.md) | Va al final; depende de que la categorización esté al día |

En pausa, como respaldo: la [categorización de extractos](docs/procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) y los [vuelos cancelados](docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md).

## Qué hay construido

Un prototipo para comprobar que el camino es viable. Las reglas y la interfaz se prueban con datos inventados; el acceso a las cuentas de un proveedor se probó con cuentas reales el 2026-12-28 (siete de diez entran y descargan). — Probado

- **Una interfaz de chat** para pedir el trabajo y aprobar cada paso.
- **El asistente,** que planifica y coordina, y se detiene a pedir permiso antes de entrar a una cuenta.
- **El servicio de reglas,** que calcula y escribe siempre de la misma forma. Las cifras y las decisiones no pasan por el modelo de lenguaje, y una persona aprueba antes de publicar.
- **El acceso a las cuentas,** que entra a los portales con el navegador para bajar los recibos. Las contraseñas quedan en el llavero del equipo, nunca en el proyecto.
- **La conexión con el correo y con Drive.**
- **Pruebas automáticas** de las reglas y del comportamiento del asistente.

```mermaid
flowchart LR
    pm["Project Manager"] -->|"Pide y aprueba"| chat["Interfaz de chat"]
    chat -->|"Encarga el trabajo"| agente["Asistente"]
    agente -->|"Aplica las reglas"| servicio["Servicio de reglas"]
    agente -->|"Pide permiso y entra"| cuentas["Acceso a las cuentas"]
    correo["Correo"] -->|"Códigos y avisos"| agente
    servicio -->|"Escribe lo aprobado"| excel["Copia de Excel"]
    cuentas -->|"Guarda los recibos"| drive["Drive de Finanzas"]
    agente -->|"Deja constancia"| registro["Registro y memoria"]
```

El detalle está en [qué tenemos hoy](docs/00-que-tenemos-hoy.md) y en la [orquestación](docs/05-orquestacion/README.md); cómo encenderlo y probarlo, en la [operación desde la terminal](docs/05-orquestacion/operacion-desde-la-terminal.md).

**Dónde está el código.** Todo lo del agente está en [`agente/`](agente/README.md), y se llama desde `agente/nucleo/agente.py`. Las pruebas de concepto viven aparte, en [`laboratorio/`](laboratorio/README.md). Cada pieza pasa a ser producto cuando su proceso esté validado y su diseño aprobado.

## Qué falta y de quién depende

| De quién | Qué |
|---|---|
| Project Manager de Finanzas | Validar los seis modelos con casos reales. Sin eso, ningún proceso sale de la primera fase |
| Gerente | Definir qué cuenta como «sin categorizar», el formato del reporte de puntos y el alcance de los gastos de TI |
| Gerencia | Autorizar el uso de datos reales y la lectura de los códigos que llegan al correo de cada cuenta; decidir qué datos puede recibir el modelo de lenguaje |
| Tecnología | Un servidor, para no depender de un equipo encendido, y un gestor de secretos |

La lista completa está en las [preguntas abiertas](docs/01-contexto/preguntas-abiertas.md).

## Cómo se trabaja

El objetivo no es la solución más rápida, sino un proceso serio de automatización con productos sólidos y explicables. El orden es siempre el mismo: entender a fondo, modelar y, solo entonces, construir. Cada tarea avanza por fases y no pasa a la siguiente sin cumplir su condición de salida:

| Fase | Qué se hace | Qué la cierra |
|---|---|---|
| 1. Entendimiento | Observar cómo se hace hoy y medir la línea base | El Project Manager lo valida con casos reales |
| 2. Modelado | Cuatro modelos por tarea: proceso, datos, reglas y control | El modelo reproduce casos reales y el modelo futuro está aprobado |
| 3. Requisitos y diseño | Criterios de aceptación y alternativas; «no automatizar» es un resultado válido | El diseño está aprobado |
| 4. Construcción | Incrementos pequeños, con pruebas | Lo acepta alguien distinto de quien lo construyó |
| 5. Validación en paralelo | El producto corre junto al proceso manual, que sigue siendo el oficial | Se cumplen los criterios fijados antes |
| 6. Operación | Uso normal, con responsable y ficha de producto | — |

El método completo está en la [metodología](docs/00-metodologia.md).

### Principios

1. **Entender antes de automatizar.** Primero se observa y se documenta cómo se hace hoy cada tarea, con una línea base medida.
2. **Modelar antes de construir.** Cada tarea se representa con cuatro modelos: proceso, datos, reglas y control. La solución sale de esos modelos, y el modelo de reglas tiene que reproducir casos reales.
3. **Trazabilidad.** Cada requisito remite a su fuente (reunión, sesión, persona, fecha). Cada decisión queda registrada con las alternativas que se consideraron y el porqué.
4. **Hechos separados de supuestos.** Todo se etiqueta como *Explícito*, *Inferido* o *Por confirmar* hasta validarlo.
5. **Personas en el ciclo.** Ninguna automatización envía, publica, borra o modifica información de otras personas sin un punto de aprobación definido.
6. **Mínimo acceso y confidencialidad.** Las cifras de la empresa son confidenciales incluso dentro de ella: no aparecen en esta documentación y los ejemplos usan datos sintéticos.
7. **Reversibilidad.** Toda automatización tiene una forma documentada de apagarse y de volver al proceso manual.
8. **Medición.** Se mide la línea base antes de construir y se compara después.
9. **Explicabilidad.** Todo producto en operación tiene una ficha de producto que explica qué hace, con qué datos y reglas, dónde decide una persona y cómo se comprobó que funciona.

## Alcance

- **Dentro:**
  - las tareas manuales del Project Manager de Finanzas;
  - los encargos de la reunión de arranque (2026-12-09) que corresponden a este proyecto.
  - Ver el [inventario de tareas](docs/02-entendimiento/inventario-de-tareas.md).
- **Fuera:**
  - los pendientes del módulo de gastos que lleva el equipo técnico;
  - el desarrollo de *project management*;
  - el resto de temas de esa reunión.
  - Están listados en la [ficha de la reunión](docs/01-contexto/2026-12-09-reunion-arranque.md) solo para trazabilidad.

## Confidencialidad y datos

- **Ninguna cifra financiera** aparece en la documentación, en los mensajes de commit ni en los pull requests. Los ejemplos usan datos sintéticos.
- **Las pruebas con datos reales se hacen fuera del repositorio;** aquí solo se registra el resultado.
- **`fuentes/` nunca se versiona:** guarda los originales (transcripciones, grabaciones, extractos) y se cita por marca de tiempo.
- **Claves, contraseñas, cookies y tokens no se guardan** en notas ni en el repositorio. Dónde viven está en [dónde se guardan las credenciales](docs/05-orquestacion/acceso-del-agente.md).
- **Una persona decide** antes de que algo se envíe, se publique, se borre o se registre.

## Documentación

La columna «Vigencia» dice si el documento se usa hoy (vigente), está en pausa (respaldo) o se guarda como registro (histórico). Cada nota lo repite en su propiedad `vigencia`.

| Documento | Contenido | Vigencia |
|-----------|-----------|----------|
| [Inicio](docs/00-inicio.md) | Punto de entrada: dónde estamos, los seis procesos y qué leer | vigente |
| [Qué tenemos hoy](docs/00-que-tenemos-hoy.md) | Resumen para la revisión: qué existe, qué funciona, qué es prototipo y qué falta | vigente |
| [Decisiones](docs/00-decisiones.md) | Decisiones vigentes y abiertas, con fecha, responsable y referencia a la bitácora | vigente |
| [Documentación](docs/README.md) | Por dónde empezar, cómo está organizado y mapa rápido de `docs/` | vigente |
| [Orquestación](docs/05-orquestacion/README.md) | Cómo se coordinan las piezas del asistente: proceso, datos, reglas y control; con la [guía de operación desde la terminal](docs/05-orquestacion/operacion-desde-la-terminal.md) | vigente |
| Procesos | Una nota guía por proceso, en el orden de trabajo: [1. recibos pendientes](docs/procesos/1-recibos-pendientes/README.md), [2. QuickBooks sin categorizar](docs/procesos/2-quickbooks-sin-categorizar/README.md), [3. inventario](docs/procesos/3-inventario/README.md), [4. puntos de fidelidad](docs/procesos/4-puntos-de-fidelidad/README.md), [5. gastos de TI](docs/procesos/5-gastos-de-ti/README.md) y [6. caja semanal](docs/procesos/6-caja-semanal/README.md) | vigente |
| Expedientes de los seis procesos | Fase 1, en borrador; los valida el Project Manager. [T10, recibos](docs/procesos/1-recibos-pendientes/1-entendimiento.md), [T17, QuickBooks](docs/procesos/2-quickbooks-sin-categorizar/1-entendimiento.md), [T1, inventario](docs/procesos/3-inventario/1-entendimiento.md), [T6, puntos](docs/procesos/4-puntos-de-fidelidad/1-entendimiento.md), [T18, gastos de TI](docs/procesos/5-gastos-de-ti/1-entendimiento.md) y [T2, caja](docs/procesos/6-caja-semanal/1-entendimiento.md) | vigente |
| Expedientes fuera del orden actual | [T4, categorización](docs/procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md), en pausa desde el 2026-12-21, y [T9, vuelos cancelados](docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) | respaldo |
| [Requisitos por reporte](docs/02-entendimiento/requisitos-por-reporte.md) | Qué hace falta para cada reporte y a quién se le pide | vigente |
| [Alineación por proceso](docs/04-automatizacion/alineacion-por-proceso.md) | Contradicciones entre documentos y lo que decide la responsable del proyecto | vigente |
| [Aplicabilidad por proceso](docs/04-automatizacion/aplicabilidad-por-proceso.md) | Qué tan difícil es automatizar cada proceso y por dónde se puede empezar | vigente |
| [Inventario de tareas](docs/02-entendimiento/inventario-de-tareas.md) | Tareas T1–T12 y candidatas T13–T18, lo que se sabe y lo que falta | vigente |
| [Metodología](docs/00-metodologia.md) | Fases por tarea, condiciones para avanzar, modelos, explicabilidad, papeles | vigente |
| [Bitácora](docs/00-bitacora.md) | Registro cronológico de sesiones, decisiones, validaciones y pendientes | vigente |
| [Preguntas abiertas](docs/01-contexto/preguntas-abiertas.md) | Lista viva de preguntas, a quién hacerlas y para qué sirven | vigente |
| [Actores](docs/01-contexto/actores.md) y [glosario](docs/01-contexto/glosario.md) | Personas y su papel; términos y correcciones a la transcripción | vigente |
| Sesiones | [Arranque, 9 de diciembre](docs/01-contexto/2026-12-09-reunion-arranque.md), [observación, 9](docs/02-entendimiento/sesiones/2026-12-09-observacion.md), [avance, 16](docs/02-entendimiento/sesiones/2026-12-16-avance-del-agente.md), [módulo de gastos y QuickBooks, 18](docs/02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md) y [reportes del Gerente, 21](docs/02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md) | vigente |
| [Guía de observación](docs/02-entendimiento/guia-observacion-daniel.md) | Protocolo para observar el trabajo del Project Manager y validar el entendimiento | vigente |
| [Mapa de procesos de Finanzas](docs/02-entendimiento/mapa-de-procesos.md) | Los nueve procesos que describen los archivos del Project Manager, con una ficha por proceso | vigente, salvo el orden por olas |
| [Levantamiento de IFCORE-619](docs/02-entendimiento/IFCORE-619-levantamiento.md) | Criterios de aceptación del ticket: qué está documentado y qué falta | vigente, salvo el orden y el alcance |
| [Mapa de flujos y accesos](docs/02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) | Cuentas por tarea y su acceso; hay una nota por cuenta en `docs/02-entendimiento/cuentas/` | vigente, salvo el MVP y las olas |
| [Restricciones y criterios](docs/03-restricciones-y-riesgos/restricciones-y-criterios.md) | Restricciones, criterios de priorización y de éxito | vigente |
| [Riesgos iniciales](docs/03-restricciones-y-riesgos/riesgos-iniciales.md) | Riesgos generales y sus controles | vigente |
| [Criterios de viabilidad](docs/04-automatizacion/criterios-de-viabilidad.md) y [conceptos](docs/04-automatizacion/conceptos-de-la-arquitectura.md) | Cómo se revisa un diseño y qué significa cada término técnico | vigente |
| [Propuesta agéntica](docs/archivo/04-propuesta-agentica/propuesta-agentica.md) | Hipótesis del 11 de diciembre, con T4 primero. La acompañan la [arquitectura mínima](docs/archivo/04-propuesta-agentica/arquitectura-minima.md), las [herramientas por proceso](docs/archivo/04-propuesta-agentica/herramientas-por-proceso.md), el [acceso del agente](docs/05-orquestacion/acceso-del-agente.md), la [tecnología del agente](docs/archivo/04-propuesta-agentica/viabilidad/2026-12-17-tecnologia-agente-persistente.md) y la [viabilidad por proceso](docs/archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md) | respaldo |
| [Prueba de concepto](docs/archivo/05-prueba-de-concepto/README.md) | Agente persistente con datos ficticios, del 16 de diciembre, y [comparativa de alternativas](docs/archivo/05-prueba-de-concepto/6-comparativa.md) | respaldo |
| [Propuesta final](docs/archivo/06-propuesta-final/README.md) | Propuesta del 17 de diciembre con lo que ya funcionaba: estado de los procesos, arquitectura, controles y su [orquestación](docs/archivo/06-propuesta-final/orquestacion.md). La visión actual está en «Qué tenemos hoy» y en «Orquestación» | respaldo |
| [Informe de procesos](docs/archivo/02-entendimiento/IFCORE-619-informe-de-procesos.md) | Lo que se sabía el 14 de diciembre, con el orden anterior | histórico |
| [Cómo contribuir](CONTRIBUTING.md) | Flujo de git: ramas, commits, pull requests, revisores y confidencialidad, y el modo actual de una sola responsable | vigente |

## Estructura

| Carpeta | Qué tiene | Se versiona |
|---|---|---|
| `docs/` | **El expediente con el método:** contexto, entendimiento, restricciones, propuesta agéntica, prueba de concepto (`05`) y propuesta final con su orquestación (`06`) | Sí |
| `agente/` | **El agente, en prueba.** Una carpeta por responsabilidad: el agente en `nucleo/`, lo que puede pedir en `herramientas/`, cómo trabaja en `instrucciones/`, las reglas fijas en `servicio/` y `procesos/`, y las conexiones, con los flujos de n8n, en `integraciones/` | Sí |
| `laboratorio/ciclo-anterior/` | Primer agente de prueba, ya reemplazado. Se conserva como referencia | Sí |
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
  04-automatizacion/             alineación, aplicabilidad, conceptos y criterios de viabilidad
  05-orquestacion/              modelo de la orquestación, acceso del agente, credenciales y guía de operación
  archivo/                      notas de respaldo: propuesta agéntica, prueba de concepto, propuesta final e informe de procesos
  plantillas/                   plantillas de nota de cuenta, de agente y de revisión de viabilidad
  procesos/N-nombre/            expediente por proceso (README, entendimiento, modelo); tareas de apoyo T4 y T9
investigacion/                  investigación de apoyo: plataformas, hipótesis técnicas, diseño del agente, fuentes externas, borradores de modelos
agente/                         el agente, una carpeta por responsabilidad: núcleo, herramientas, instrucciones, servicio, integraciones, procesos y pruebas
laboratorio/                    pruebas de concepto con datos ficticios: ciclo anterior, facturas (T7) y viabilidad
```

## Investigación y laboratorio

- [Investigación](investigacion/README.md): material de trabajo que sostiene el modelado. Lo que se valida pasa a `docs/` por pull request. Lo más reciente es la [automatización por proceso](investigacion/automatizacion-por-proceso/README.md).
- [El agente](agente/README.md): el producto en prueba, con su mapa y sus órdenes.
- [Laboratorio de facturas](laboratorio/facturas/README.md): prueba técnica con cuentas y documentos ficticios. No es una implementación aprobada ni valida los procesos de Finanzas.
- La carpeta del proyecto es también una bóveda de Obsidian. Se entra por el [inicio](docs/00-inicio.md); el [mapa del proyecto](investigacion/archivo/mapa-del-proyecto.canvas) recorre la investigación, el [tablero de la investigación](investigacion/tablero.base) agrupa pedidos, modelos y temas, y el [canvas de la propuesta](docs/archivo/04-propuesta-agentica/propuesta-agentica.canvas) une cuentas y agentes.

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
