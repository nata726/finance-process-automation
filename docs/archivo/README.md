---
tipo: indice
estado: vigente
fecha: 2026-12-28
vigencia: vigente
---

# Archivo de documentación

Estas notas estuvieron activas en algún momento del proyecto y se conservan como referencia. Cada una indica qué la reemplaza.

## Raíz de docs/

| Nota | Qué es | Qué la reemplaza |
|---|---|---|
| [00-guia-de-revision](00-guia-de-revision.md) | Guía para revisar la documentación del proyecto: por dónde empezar, convenciones y mapa de archivos | [docs/README.md](../README.md) |

## 02-entendimiento

| Nota | Qué es | Por qué salió | Qué la reemplaza |
|---|---|---|---|
| [IFCORE-619-informe-de-procesos](02-entendimiento/IFCORE-619-informe-de-procesos.md) | Informe consolidado de los seis procesos, del 14 de diciembre, con propuesta de orden y herramientas | Ponía T4 primero y los recibos en la tercera ola; el orden del correo del Gerente lo cambió | Las carpetas individuales en [docs/procesos/](../procesos/) y los [requisitos por reporte](../02-entendimiento/requisitos-por-reporte.md) |

## 04-propuesta-agentica

La propuesta agéntica fue la primera hipótesis de diseño (11 de diciembre). Las cuatro notas que siguen vigentes pasaron a [docs/04-automatizacion/](../04-automatizacion/) y el acceso del agente pasó a [docs/05-orquestacion/](../05-orquestacion/acceso-del-agente.md).

### Documentos principales

| Nota | Qué es | Por qué salió | Qué la reemplaza |
|---|---|---|---|
| [propuesta-agentica](04-propuesta-agentica/propuesta-agentica.md) | Hipótesis de diez agentes, uno por tarea, con T4 como MVP | El enfoque se replanteó: un solo asistente con capacidades, no un agente por tarea | [Alineación por proceso](../04-automatizacion/alineacion-por-proceso.md) y [aplicabilidad](../04-automatizacion/aplicabilidad-por-proceso.md) |
| [arquitectura-minima](04-propuesta-agentica/arquitectura-minima.md) | Propuesta de un asistente, una skill por tarea, registro de accesos | Proponía empezar por T4, que está en pausa | [Alineación por proceso](../04-automatizacion/alineacion-por-proceso.md) |
| [herramientas-por-proceso](04-propuesta-agentica/herramientas-por-proceso.md) | Herramientas propuestas para T4, T6 y T9 | Solo cubría tres tareas; las herramientas siguen sin decidir | [Aplicabilidad por proceso](../04-automatizacion/aplicabilidad-por-proceso.md) |
| [propuesta-agentica.canvas](04-propuesta-agentica/propuesta-agentica.canvas) | Canvas de Obsidian que une cuentas y agentes | Refleja la propuesta original de diez agentes | Por confirmar |

### Notas de agentes

Borradores de las capacidades de cada agente, escritos como hipótesis. El diseño actual no asigna un agente por tarea.

| Nota | Tarea | Ola original |
|---|---|---|
| [agente-categorizador](04-propuesta-agentica/agentes/agente-categorizador.md) | T4 | MVP |
| [agente-de-captura](04-propuesta-agentica/agentes/agente-de-captura.md) | T4 | MVP |
| [agente-de-registro](04-propuesta-agentica/agentes/agente-de-registro.md) | T4 | MVP |
| [agente-de-millas-y-puntos](04-propuesta-agentica/agentes/agente-de-millas-y-puntos.md) | T6 | Segunda ola |
| [agente-de-reembolsos](04-propuesta-agentica/agentes/agente-de-reembolsos.md) | T9 | Segunda ola |
| [agente-de-facturas-y-recibos](04-propuesta-agentica/agentes/agente-de-facturas-y-recibos.md) | T7, T10 | Tercera ola |
| [agente-de-informes](04-propuesta-agentica/agentes/agente-de-informes.md) | T1, T2, T3 | Futuro |
| [agente-de-proyectos-y-po](04-propuesta-agentica/agentes/agente-de-proyectos-y-po.md) | T11 | Futuro |
| [agente-de-alertas](04-propuesta-agentica/agentes/agente-de-alertas.md) | T12 | Futuro |
| [agente-de-revision-de-gastos](04-propuesta-agentica/agentes/agente-de-revision-de-gastos.md) | T5 | Por definir |

### Revisiones de viabilidad

| Nota | Qué revisa | Veredicto | Qué la reemplaza |
|---|---|---|---|
| [diseño del agente](04-propuesta-agentica/viabilidad/2026-12-11-diseno-agente-finanzas.md) | Diseño del agente persistente con T4 como MVP | Viable con condiciones | [Alineación por proceso](../04-automatizacion/alineacion-por-proceso.md) |
| [posibilidades del navegador](04-propuesta-agentica/viabilidad/2026-12-11-navegador-posibilidades.md) | Navegador para traer extractos del banco | Viable con condiciones | Decisión en la alineación; la entrada al banco está en pausa |
| [plantilla Persistent-Agent](04-propuesta-agentica/viabilidad/2026-12-11-plantilla-persistent-agent.md) | Referencia externa como catálogo de patrones | Viable con condiciones | Referencia ya incorporada |
| [propuesta por proceso](04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md) | Automatización por proceso, solo para ensayo de T4 | Viable con condiciones | [Aplicabilidad por proceso](../04-automatizacion/aplicabilidad-por-proceso.md) |
| [tecnología del agente](04-propuesta-agentica/viabilidad/2026-12-17-tecnologia-agente-persistente.md) | Conductor, entorno y tecnología del agente | Viable con condiciones | El conductor y dónde corre siguen sin decidir |

## 05-prueba-de-concepto

La prueba de concepto del 16 de diciembre probó T4, T9 y T6 con datos ficticios usando Hermes como conductor. Hermes quedó descartado; el laboratorio actual es la implementación vigente.

| Nota | Qué es | Qué la reemplaza |
|---|---|---|
| [README](05-prueba-de-concepto/README.md) | Resumen de la prueba de concepto | [Qué tenemos hoy](../00-que-tenemos-hoy.md) y el [laboratorio](../../laboratorio/finanzas/README.md) |
| [1-agente-persistente](05-prueba-de-concepto/1-agente-persistente.md) | Qué significa «persistente» y qué falta | [Orquestación](../05-orquestacion/README.md) |
| [2-procesos](05-prueba-de-concepto/2-procesos.md) | Categorización, vuelos y millas con datos ficticios | Los expedientes en [docs/procesos/](../procesos/) |
| [3-conexiones-y-accesos](05-prueba-de-concepto/3-conexiones-y-accesos.md) | Diagrama de conectores de solo lectura | [Acceso del agente](../05-orquestacion/acceso-del-agente.md) y [registro de credenciales](../05-orquestacion/registro-de-credenciales.md) |
| [4-resultados-y-limites](05-prueba-de-concepto/4-resultados-y-limites.md) | Resultados del ensayo con datos ficticios | [Qué tenemos hoy](../00-que-tenemos-hoy.md) |
| [5-instalar-y-usar](05-prueba-de-concepto/5-instalar-y-usar.md) | Guía de instalación del agente con Hermes | [Operación desde la terminal](../05-orquestacion/operacion-desde-la-terminal.md) |
| [6-comparativa](05-prueba-de-concepto/6-comparativa.md) | Comparativa de Hermes, LangGraph y alternativas | [Alineación por proceso](../04-automatizacion/alineacion-por-proceso.md) |

## 06-propuesta-final

La propuesta del 17 de diciembre, preparada para la muestra del 18, con lo que funcionaba en ese momento.

| Nota | Qué es | Qué la reemplaza |
|---|---|---|
| [README](06-propuesta-final/README.md) | Propuesta final consolidada | [Qué tenemos hoy](../00-que-tenemos-hoy.md) y [orquestación](../05-orquestacion/README.md) |
| [orquestacion](06-propuesta-final/orquestacion.md) | Coordinación de piezas de punta a punta | [Orquestación](../05-orquestacion/README.md) |
| [credenciales](06-propuesta-final/credenciales.md) | Cómo se guardan las credenciales y opciones | [Registro de credenciales](../05-orquestacion/registro-de-credenciales.md) |
| [agentcore](06-propuesta-final/agentcore.md) | Exploración de Amazon Bedrock AgentCore | Decisión de dónde corre el agente aún pendiente |
