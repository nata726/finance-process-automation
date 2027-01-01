# Automatización de procesos de Finanzas — InflightLLC

Un agente que ayuda con el trabajo manual que hoy hace el **Project Manager de Finanzas** de InflightLLC: los reportes que pide la Gerencia y las tareas que los alimentan. Aquí están el agente, sus pruebas y toda la documentación del proyecto.

> **Estado al 2026-12-31.** El agente funciona en un equipo del proyecto y se conversa con él desde la terminal o un chat. Ya entra a cuentas reales de Adobe y LifeMiles, baja lo que falta y lleva el registro. Los seis reportes tienen su modelo en borrador. **Lo que falta para pasar a operación:** la validación del Project Manager, la autorización de la Gerencia para usar los gastos reales, un servidor y un plan de n8n.

## Empieza aquí

| Si quieres… | Abre |
|---|---|
| Leer la documentación completa | [Inicio](docs/00-inicio.md) |
| Entender el agente y encenderlo | [El agente](agente/README.md) · [Operación desde la terminal](docs/05-orquestacion/operacion-desde-la-terminal.md) |
| Ver qué puede hacer el agente y qué pide permiso | [La orquestación del agente](docs/05-orquestacion/orquestacion-del-agente.md) |
| Crear una habilidad para el agente | [Las habilidades del agente](docs/05-orquestacion/habilidades/README.md) |
| Saber qué se decidió y cuándo | [Decisiones](docs/00-decisiones.md) · [Bitácora](docs/00-bitacora.md) |
| Saber qué está sin responder | [Preguntas abiertas](docs/01-contexto/preguntas-abiertas.md) |

El nombre interno del proyecto es «Automatización de funciones de PM». **«Funciones de PM» se refiere a ese trabajo de Finanzas,** no al desarrollo de *project management* que lleva el equipo técnico.

## Qué hay hasta hoy

| Pieza | Qué hace | Hasta dónde llegó |
|---|---|---|
| **El agente** | Conversa, planifica, usa sus herramientas, recuerda y explica qué falló | Encendido con cuentas reales, en un equipo del proyecto |
| **Adobe** | Entra a cada cuenta, baja las facturas que faltan y no repite las que ya tiene | Con cuentas reales: ocho de diez. Faltan dos por su acceso |
| **LifeMiles** | Lee la actividad y la guarda en CSV y Excel | Con una cuenta real. Falta entender por qué tres meses no se leyeron completos |
| **Entrega a Drive** | Deja factura y recibo por proveedor, mes y cuenta. Solo agrega: no borra ni reemplaza | Noviembre y parte de diciembre entregados. En pausa: el periodo de prueba de n8n terminó |
| **Recibos pendientes** | Lleva la exportación de gastos hasta un Excel por revisar, con controles | Con datos inventados: pasan 20 de sus 22 casos |
| **QuickBooks** | Se conecta por su API, solo para leer | Con la compañía de prueba del proveedor. Faltan las reales |
| **Amazon** | Baja los pedidos y propone filas para el inventario | Con datos inventados. Falta la primera lectura real |
| **Registro y bitácora** | Anota a qué cuenta se entró, qué se bajó, qué falló y qué falta | En uso |
| **Habilidades** | Diez guías que el agente abre cuando las necesita. Puede proponer nuevas; una persona las aprueba | Cinco vistas en conversaciones reales |
| **Supervisor** | Vigila y lleva el único horario | Construido. Apagado hasta que se autorice |

## Cómo encaja

```mermaid
flowchart LR
    persona["Persona de Finanzas"] -->|"Pide y aprueba"| chat["Terminal o chat"]
    chat -->|"Abre la conversación"| agente["Agente"]
    agente -->|"Abre la que necesita"| habilidades["Habilidades"]
    agente -->|"Encarga el trabajo"| servicio["Servicio de reglas"]
    servicio -->|"Manda a entrar"| cuentas["Acceso a las cuentas"]
    servicio -->|"Anota y calcula"| registro["Registro y Excel"]
    servicio -->|"Entrega y pide códigos"| n8n["n8n: correo y Drive"]
```

- **Las cifras no las calcula el modelo de lenguaje.** Salen del servicio, con reglas fijas y pruebas.
- **Directo, cuando una persona lo pide en su conversación:** entrar a las cuentas de Adobe, Amazon y LifeMiles, bajar lo que falta y dejarlo en Drive.
- **Con permiso:** dar por bueno un reporte, confirmar un cruce, cambiar categorías, ordenar algo a n8n y leer un extracto con el modelo.
- **Nunca:** pedir claves o códigos en el chat, insistir con una clave rechazada, pasar un captcha, o borrar y reemplazar en Drive.

## Cómo se usa

Desde la carpeta `agente/`:

```bash
make preparar      # la primera vez
make real          # enciende el agente con las cuentas reales; lo corre una persona autorizada
make conversar     # habla con él
make habilidades   # las habilidades que propuso
make apagar-real   # lo apaga
make pruebas       # pruebas automáticas, sin red y sin cuentas
```

Algunas preguntas para empezar: «¿qué falta hoy?», «¿cómo van las cuentas?», «¿qué falló y por qué?», «actualiza las cuentas».

## Los seis procesos

Son los reportes que pidió el Gerente, en el orden en que se trabajan. Todos están en la primera fase, con el modelo en borrador y **ninguno validado todavía** por el Project Manager.

| # | Proceso | Qué hay | Qué falta |
|---|---|---|---|
| 1 | [Recibos pendientes](docs/procesos/1-recibos-pendientes/README.md) | El más avanzado: modelo automatizado y programa | Gastos reales, la regla del falso pendiente y compararlo con el reporte del Project Manager |
| 2 | [QuickBooks sin categorizar](docs/procesos/2-quickbooks-sin-categorizar/README.md) | Modelo y [conexión de prueba](docs/procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/README.md) | Que el Gerente defina qué se cuenta, y una vía para leer los pendientes del banco: la API no los entrega |
| 3 | [Inventario de activos](docs/procesos/3-inventario/README.md) | Modelo y pedidos de Amazon | Saber si lo llevará el ERP y una copia vigente del libro |
| 4 | [Puntos de fidelidad](docs/procesos/4-puntos-de-fidelidad/README.md) | Modelo, lectura de LifeMiles y comparación por vuelo | La forma del reporte y cuánto esperar antes de decir «sin puntos» |
| 5 | [Gastos de TI](docs/procesos/5-gastos-de-ti/README.md) | Modelo | Va después de recibos; falta el alcance y el periodo |
| 6 | [Caja semanal](docs/procesos/6-caja-semanal/README.md) | Modelo | Va al final; el reporte sigue en Excel |

En pausa, como respaldo: la [categorización de extractos](docs/procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) y los [vuelos cancelados](docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md).

## Qué falta y de quién depende

| De quién | Qué |
|---|---|
| Project Manager de Finanzas | Validar los modelos con casos reales. Sin eso, ningún proceso sale de la primera fase |
| Gerente | Definir qué cuenta como «sin categorizar», la forma del reporte de puntos y el alcance de los gastos de TI |
| Gerencia | Autorizar el uso de los gastos reales y la lectura de los códigos que llegan al correo de cada cuenta, y decidir qué datos puede recibir el modelo de lenguaje |
| Tecnología | Un servidor, un gestor de claves y la lectura del ERP en producción |
| Responsable del proyecto y Tecnología | El plan de n8n: sin él no sube nada a Drive ni salen avisos |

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
5. **Personas en el ciclo.** Nada se aprueba, se envía ni se cambia en los libros sin que una persona decida. Entrar a una cuenta, bajar y entregar en Drive corre directo solo cuando una persona lo pide (decisión del 2026-12-31). Nada se borra.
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
- **Una persona decide** antes de que algo se apruebe, se envíe o se registre en los libros.
- **El repositorio es público.** Por eso tampoco lleva correos, direcciones de servidores ni identificadores de carpetas.

## Documentación

La columna «Vigencia» dice si el documento se usa hoy (vigente), está en pausa (respaldo) o se guarda como registro (histórico). Cada nota lo repite en su propiedad `vigencia`.

| Documento | Contenido | Vigencia |
|-----------|-----------|----------|
| [Inicio](docs/00-inicio.md) | Punto de entrada: dónde estamos, los seis procesos y qué leer | vigente |
| [Qué tenemos hoy](docs/00-que-tenemos-hoy.md) | Resumen para la revisión: qué existe, qué funciona, qué es prototipo y qué falta | vigente |
| [Decisiones](docs/00-decisiones.md) | Decisiones vigentes y abiertas, con fecha, responsable y referencia a la bitácora | vigente |
| [Documentación](docs/README.md) | Por dónde empezar, cómo está organizado y mapa rápido de `docs/` | vigente |
| [Orquestación](docs/05-orquestacion/README.md) | Cómo se coordinan las piezas del asistente: proceso, datos, reglas y control; con la [guía de operación desde la terminal](docs/05-orquestacion/operacion-desde-la-terminal.md), el [recorrido de una cuenta](docs/05-orquestacion/recorrido-de-una-cuenta.md), el [agente en un servidor](docs/05-orquestacion/agente-en-servidor.md) y el [registro de credenciales](docs/05-orquestacion/registro-de-credenciales.md) | vigente |
| [Habilidades del agente](docs/05-orquestacion/habilidades/README.md) | Cómo se crea una, cómo se prueba y de dónde salió cada una | vigente |
| [Flujos de n8n](agente/integraciones/n8n/README.md) | Cada flujo, qué hace y si está publicado | vigente |
| [Plataforma de datos](docs/04-automatizacion/plataforma-de-datos/README.md) | Propuesta: cómo saldrían los reportes de los procesos 1 a 4 | vigente, sin aprobar |
| [Lectura del ERP](docs/04-automatizacion/lectura-del-erp-por-proceso.md) y [auditoría](docs/04-automatizacion/auditoria-y-hoja-de-ruta.md) | Qué se puede leer del ERP en los procesos 1 a 4 y qué hay de verdad en cada uno | vigente |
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
| Sesiones | [Arranque, 9 de diciembre](docs/01-contexto/2026-12-09-reunion-arranque.md), [observación, 9](docs/02-entendimiento/sesiones/2026-12-09-observacion.md), [avance, 16](docs/02-entendimiento/sesiones/2026-12-16-avance-del-agente.md), [módulo de gastos y QuickBooks, 18](docs/02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md), [reportes del Gerente, 21](docs/02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md), [entrega del Project Manager, 29](docs/02-entendimiento/sesiones/2026-12-29-entrega-del-project-manager.md) y [suscripciones y QuickBooks, 30](docs/02-entendimiento/sesiones/2026-12-30-suscripciones-y-quickbooks.md) | vigente |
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
| `docs/` | **El expediente con el método:** contexto, entendimiento, restricciones, automatización, orquestación y un expediente por proceso. Lo anterior está en `archivo/` | Sí |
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
  04-automatizacion/            alineación, aplicabilidad, conceptos, viabilidad y plataforma de datos
  05-orquestacion/              cómo se coordina y se opera el agente, credenciales y servidor
    habilidades/                cómo se crea y se prueba una habilidad, con su registro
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
