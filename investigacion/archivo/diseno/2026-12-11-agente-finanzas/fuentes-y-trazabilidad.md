---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Fuentes y trazabilidad de la investigación

## Convención

**Explícito:** contenido que aparece en la fuente citada; no demuestra por sí solo una ejecución. **Inferido:** propuesta o interpretación de ingeniería. **Por confirmar:** información o comportamiento que requiere datos, autorización o prueba.

**Explícito sobre esta entrega:** se consolidaron notas del proyecto y documentación oficial. Se verificaron las páginas O4–O6 y O8 el 2026-12-11; O1–O3 y O7 proceden de revisiones oficiales documentadas el mismo día en R1/R5. No se afirma lectura exhaustiva de todas las versiones de los productos.

## Documentación del proyecto, sin duplicarla

| ID | Fuente | Qué aporta |
| --- | --- | --- |
| D1 | [Arquitectura mínima](../../../../docs/archivo/04-propuesta-agentica/arquitectura-minima.md) | Seis responsabilidades, navegación supervisada y condiciones |
| D2 | [Metodología](../../../../docs/00-metodologia.md) | Modelado, validación, código y autonomía |
| D3 | [Levantamiento](../../../../docs/02-entendimiento/IFCORE-619-levantamiento.md) | Entradas reales pendientes y dependencias existentes |
| D4 | [Categorizador](../../../../docs/archivo/04-propuesta-agentica/agentes/agente-categorizador.md) y [registro](../../../../docs/archivo/04-propuesta-agentica/agentes/agente-de-registro.md) | Papel inicial del modelo y escritura de lo aprobado |
| D5 | [Posibilidades del navegador](../../../../docs/archivo/04-propuesta-agentica/viabilidad/2026-12-11-navegador-posibilidades.md) | Modos, límites y pruebas todavía necesarias |
| D6 | [Alcance del laboratorio vigente](../../../../laboratorio/facturas/README.md) | Playwright, datos ficticios y motores históricos |
| D8 | [Conceptos de arquitectura](../../../../docs/04-automatizacion/conceptos-de-la-arquitectura.md) | Glosario vigente; conserva Deep Agents como hipótesis |
| D9 | [Preguntas abiertas](../../../../docs/01-contexto/preguntas-abiertas.md) | P-05: acceso al módulo/MCP y P-33: extracto oficial |
| D10 | [Viabilidad de esta entrega](../../../../docs/archivo/04-propuesta-agentica/viabilidad/2026-12-11-diseno-agente-finanzas.md) | Revisión en borrador y condiciones pendientes |
| D7 | [Criterios de viabilidad](../../../../docs/04-automatizacion/criterios-de-viabilidad.md) | Revisión formal posterior |

## Notas originales de investigación

| ID | Fuente | Pregunta resuelta |
| --- | --- | --- |
| R1 | [Comparación de harnesses](../../arquitectura/comparacion-deep-agents-create-agent-t4.md) | Por qué recomendar create_agent para T4 y cuándo revisar esa elección |
| R2 | [Agente persistente](../../arquitectura/agente-persistente-t4.md) | Objetivo, activaciones, pausa y continuidad |
| R3 | [Harness y tools](../../arquitectura/harness-y-tools-t4.md) | Catálogo y controles que rodean al modelo |
| R4 | [Contrato y pruebas](../../arquitectura/contrato-y-pruebas-t4.md) | Integridad, efectos, datos ficticios y aprobación |
| R5 | [Evidencia técnica](../../referencias/evidencia-tecnica-t4.md) y [mapa LangChain](../../referencias/mapa-documentacion-langchain.md) | Capacidades, fuentes y límites por componente |
| R6 | [Revisión de la plantilla persistente](../../referencias/revision-persistent-agent.md) | Qué patrones se pueden tomar y qué no está probado |
| R7 | [Viabilidad T4](../../arquitectura/viabilidad-tecnica-t4.md) y [boceto previo](../../arquitectura/boceto-propuesta-t4.md) | Recorrido por incrementos y dependencias |
| R8 | [Modelos T4](../../modelos/t4-borradores.md) | Proceso, datos, reglas y control con sus citas originales |
| R10 | [Herramientas y controles](herramientas-y-controles.md) | Matriz de implementación, contratos y fuentes oficiales H1–H10 consultadas el 2026-12-11 |
| R9 | [Índice general](../../../README.md) | Resto de investigación, plataformas, pedidos y laboratorio separado |

## Fuentes oficiales

| ID | Fuente | Capacidad documentada |
| --- | --- | --- |
| O1 | [LangChain](https://docs.langchain.com/oss/python/langchain/overview) | Harness configurable create_agent |
| O2 | [Composición del harness](https://docs.langchain.com/oss/python/langchain/agents#configure-the-harness) y [Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview) | Componentes seleccionables frente al ensamblado preparado |
| O3 | [Skills](https://docs.langchain.com/oss/python/deepagents/skills) | Procedimientos y carga bajo demanda |
| O4 | [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) | Checkpointer y Store complementarios |
| O5 | [Stores](https://docs.langchain.com/oss/python/langgraph/stores) | Memoria entre hilos, namespaces y límites de consulta |
| O6 | [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | Pausa y reanudación; cuidado con efectos repetidos |
| O7 | [Descargas Playwright](https://playwright.dev/python/docs/downloads) | Obtención y conservación de archivos descargados |
| O8 | [Multitenancy Pinecone](https://docs.pinecone.io/guides/data/implement-multitenancy) | Separación por namespace para recuperación |

## Alcance de los materiales existentes

**Explícito documental:** el [laboratorio de facturas](../../../../laboratorio/facturas/README.md) documenta una exploración sintética distinta. **Inferido:** reutilizar sus patrones exige revisar el código y los controles específicos de T4; esta carpeta no atribuye a T4 sus resultados ni los vuelve a certificar.

**Explícito:** los borradores oficiales y las notas originales permanecen en sus ubicaciones; los anexos locales de entrega quedan fuera del contenido versionable y no copian docs/ ni materiales privados. **Por confirmar:** revisión de Fabián y validación de negocio. Las propuestas de integración se remiten al [archivo existente](../../../pendientes-para-documentacion.md).
