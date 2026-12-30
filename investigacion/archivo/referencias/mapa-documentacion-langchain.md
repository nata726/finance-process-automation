---
fecha: '2026-12-11'
tipo: investigacion
tema: referencias
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Mapa de documentación LangChain para el agente persistente

## Pregunta y alcance de lectura

¿Qué partes de la documentación oficial sirven al agente persistente, sus tools y su harness?

**Explícito sobre la investigación:** se recorrieron el [índice general](https://docs.langchain.com/llms.txt) y el [índice Python](https://docs.langchain.com/_llms/agent-runtime/build/python.txt), y se consultaron las páginas y secciones listadas abajo. Esto no significa haber leído todas las páginas del sitio ni haber probado sus APIs instaladas. Consulta: 2026-12-11.

**Inferido:** la revisión se concentra en ejecución, herramientas, contexto, memoria, revisión humana, gobernanza y evaluación de T4. No se añaden funcionalidades solo porque aparezcan en el catálogo. La propuesta resultante está en [harness y tools](../arquitectura/harness-y-tools-t4.md).

## Harness, tools y control

| ID | Fuente oficial leída | Capacidad documentada | Aplicación propuesta y límite |
| --- | --- | --- | --- |
| L01 | [Runtimes, frameworks y harnesses](https://docs.langchain.com/oss/python/concepts/products) | Explícito: distingue LangGraph, LangChain y Deep Agents y sus relaciones | Inferido: escoger el nivel adecuado; no tratarlos como tres agentes independientes |
| L02 | [LangChain overview](https://docs.langchain.com/oss/python/langchain/overview) | Explícito: create_agent proporciona un harness configurable con modelo, tools y middleware | Inferido: base candidata para análisis acotado de T4; no aporta reglas empresariales por sí mismo |
| L03 | [Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview) | Explícito: planificación, contexto en archivos, memoria y delegación sobre LangChain y LangGraph | Inferido: alternativa para tareas más abiertas; no requisito para ser persistente |
| L04 | [Tools](https://docs.langchain.com/oss/python/langchain/tools) | Explícito: argumentos tipados y contexto de ejecución; el parámetro runtime no forma parte del esquema visible al modelo | Inferido: fijar identidad y alcance desde el servicio, sin pedir al modelo que los genere |
| L05 | [Custom middleware](https://docs.langchain.com/oss/python/langchain/middleware/custom) | Explícito: hooks alrededor de llamadas al modelo y a tools | Inferido: validar llamadas, filtrar herramientas y registrar resultado; los controles de negocio se aplican también dentro de la operación |
| L06 | [ModelCallLimitMiddleware](https://reference.langchain.com/python/langchain/agents/middleware/model_call_limit/ModelCallLimitMiddleware) | Explícito: límites de llamadas por ejecución o hilo y comportamiento de salida | Inferido: límites finitos y estado de parada explícito; no es un presupuesto global entre todos los hilos |
| L07 | [ToolCallLimitMiddleware](https://reference.langchain.com/python/langchain/agents/middleware/tool_call_limit/ToolCallLimitMiddleware) | Explícito: límites de tools; el comportamiento por defecto puede bloquear llamadas excedidas y dejar continuar al modelo | Inferido: configurar salida apropiada y probarla; no asumir parada global por defecto |
| L08 | [Middleware preconstruido](https://docs.langchain.com/oss/python/langchain/middleware/built-in) | Explícito: resumen de contexto, reintentos, manejo de fallos y detección de información personal, entre otros | Inferido: seleccionar solo lo necesario; no reintentar escrituras inciertas ni convertir un resumen en autorización |
| L09 | [Human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) | Explícito: middleware de revisión por tool, interrupción y reanudación; requiere checkpointing | Inferido: útil para tools expuestas al modelo que requieran revisión. La aprobación de un lote de negocio sigue su propio contrato |
| L10 | [Structured output](https://docs.langchain.com/oss/python/langchain/structured-output) | Explícito: salida validada contra esquemas mediante estrategias compatibles con el modelo | Inferido: comprobar forma y catálogo; una estructura válida no demuestra evidencia correcta |
| L11 | [Permissions](https://docs.langchain.com/oss/python/deepagents/permissions) | Explícito: evaluación por primera coincidencia; si ninguna regla coincide se permite. Las restricciones de rutas no contienen por sí solas una shell arbitraria | Inferido: cerrar explícitamente el alcance y probar los backends; no confundir estas reglas técnicas con la prioridad de reglas financieras |
| L12 | [Skills](https://docs.langchain.com/oss/python/deepagents/skills) | Explícito: descripción inicial y carga progresiva de instrucciones y recursos | Inferido: procedimientos T4 aprobados bajo demanda; una skill no concede acceso ni reemplaza funciones verificables |

## Persistencia, memoria y recuperación

| ID | Fuente oficial leída | Capacidad documentada | Aplicación propuesta y límite |
| --- | --- | --- | --- |
| L13 | [Memoria de Deep Agents](https://docs.langchain.com/oss/python/deepagents/memory) | Explícito: memoria por alcance, lectura y escritura configurables; escrituras concurrentes pueden entrar en conflicto | Inferido: políticas empresariales de solo lectura; propuestas de memoria separadas de correcciones aprobadas |
| L14 | [Backends](https://docs.langchain.com/oss/python/deepagents/backends) | Explícito: StateBackend guarda archivos en el estado del hilo; otros backends permiten separar almacenamiento y rutas | Inferido: elegir persistencia explícita; archivos en un hilo no equivalen a memoria compartida entre todos los trabajos |
| L15 | [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | Explícito: al reanudar se vuelve a ejecutar el nodo; pueden repetirse efectos | Inferido: separar revisión y escritura, revalidar el mundo externo y reconciliar |
| L16 | [Stores](https://docs.langchain.com/oss/python/langgraph/stores) | Explícito: memoria entre hilos, complementaria a checkpoints | Inferido: separar conocimiento de registro de trabajos y aprobaciones; validar acceso por organización y usuario |
| L17 | [Fault tolerance](https://docs.langchain.com/oss/python/langgraph/fault-tolerance) | Explícito: políticas de reintento, tiempos y manejo de errores | Inferido: clasificar fallos recuperables; el límite agotado no es éxito del lote |
| L18 | [MCP](https://docs.langchain.com/oss/python/langchain/mcp/index) | Explícito: adaptador para incorporar tools de servidores; el namespace documentado está en beta | Inferido: seleccionar explícitamente tools y probar compatibilidad. Para funciones locales no es obligatorio añadir un servidor |

## Runtime, gestión y evaluación

| ID | Fuente oficial leída | Capacidad documentada | Aplicación propuesta y límite |
| --- | --- | --- | --- |
| L19 | [Agent Server](https://docs.langchain.com/langsmith/agent-server) | Explícito: API, cola, ejecuciones, cron, persistencia y transmisión; inyecta checkpointer y store del despliegue | Inferido: candidato para operación persistente. Su configuración sustituye el cableado de persistencia local; no mezclar ambos sin probar |
| L20 | [Managed Agents](https://docs.langchain.com/langsmith/python/managed-agents-overview) | Explícito: integra Deep Agents y runtime con memoria, canales y horarios; está en beta | Por confirmar: plan, datos, permisos y costo; adoptar la plantilla completa es una opción de despliegue, no una consecuencia de clonar |
| L21 | [Tool Gateway](https://docs.langchain.com/langsmith/tool-gateway) | Explícito: capa administrada para identidad, políticas y credenciales de tools; está en beta | Inferido: alternativa si se elige ese entorno; no obliga a adquirir otro componente en el ensayo local |
| L22 | [Evaluation](https://docs.langchain.com/langsmith/evaluation) | Explícito: datasets, criterios y comparación de versiones | Inferido: medir resultados, selección de tools y permisos con pruebas; un juez de lenguaje no sustituye conciliaciones deterministas |

## Contexto, recuperación y pruebas específicas

| ID | Fuente oficial leída | Capacidad documentada | Aplicación propuesta y límite |
| --- | --- | --- | --- |
| L23 | [Context engineering](https://docs.langchain.com/oss/python/langchain/context-engineering) | Explícito: distingue contexto del runtime, estado y store; permite seleccionar mensajes, instrucciones y tools | Inferido: cargar lo necesario para la etapa y conservar identidad fuera de lo generado por el modelo |
| L24 | [Retrieval](https://docs.langchain.com/oss/python/deepagents/retrieval) | Explícito: recuperación previa, decidida por el agente y combinada; componentes intercambiables | Inferido: evaluar si la consulta documental ayuda frente a una búsqueda exacta; las reglas vigentes se obtienen directamente por versión |
| L25 | [Integración Pinecone](https://docs.langchain.com/oss/python/integrations/vectorstores/pinecone) | Explícito: PineconeVectorStore, metadatos y conversión a retriever | Inferido: adaptador detrás de buscar_conocimiento; el ejemplo no valida residencia, acceso ni configuración del proyecto |
| L26 | [Persistencia](https://docs.langchain.com/oss/python/langgraph/persistence) | Explícito: checkpointer por hilo y store entre hilos; las implementaciones en memoria no sobreviven a reinicios | Inferido: persistencia duradera en el ensayo de reinicio; Pinecone no sustituye checkpoints ni aprobaciones |
| L27 | [Checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers) | Explícito: estado por pasos y distintas operaciones para entrada nueva, recuperación, respuesta a una interrupción y replay | Inferido: conservar las operaciones diferenciadas; reutilizar un identificador de hilo no equivale a reanudar |
| L28 | [Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents) | Explícito: diferencia recorridos programados y elección dinámica de procesos y tools | Inferido: flujo de negocio controlado con análisis agéntico acotado en su interior |
| L29 | [Test de LangGraph](https://docs.langchain.com/oss/python/langgraph/test) | Explícito: pruebas de nodos y ejecuciones parciales; invocar un nodo aislado omite checkpointing | Inferido: combinar controles de tools con ensayos reales de pausa y reinicio; una prueba aislada no demuestra persistencia |

**Explícito sobre navegación:** algunas rutas anteriores redirigen a nuevas secciones. Se enlaza el destino observado para recuperación y persistencia; conviene comprobar compatibilidad al fijar versiones.

## Selección propuesta para T4

**Inferido:** comenzar por L02, L04–L10 y L15–L17 para el harness acotado y el flujo; conservar L03, L11–L14 como alternativa de harness más amplio; decidir L19–L21 según el entorno de operación. Incorporar L23–L29 para contexto, recuperación y pruebas. Usar L22 como disciplina de evaluación, con datos ficticios mientras no haya autorización y modelo de negocio validado.

**Por confirmar:** parámetros de límites, compatibilidad de versiones, proveedor del modelo, infraestructura y permiso de datos externos. No se instaló ni configuró ninguna de estas capacidades en esta revisión.

## Relación con la documentación del proyecto

- [Metodología](../../../docs/00-metodologia.md): cálculos en código, validación y autonomía.
- [Criterios de viabilidad](../../../docs/04-automatizacion/criterios-de-viabilidad.md): evaluación formal posterior.
- [Contrato T4](../arquitectura/contrato-y-pruebas-t4.md): invariantes del proceso.
- [Revisión de la plantilla](revision-persistent-agent.md): hallazgos fijados al código examinado.
- [Evidencia técnica anterior](evidencia-tecnica-t4.md): Playwright, Pinecone y límites del Excel.

**Explícito sobre esta entrega:** mapa de lectura y conclusiones de investigación. No son una auditoría de todas las versiones, una implementación ni un veredicto formal de viabilidad.
