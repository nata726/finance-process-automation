---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Comparación de Deep Agents y create_agent para T4

## Pregunta y recomendación

¿Qué harness conviene para T4, conservando la arquitectura mínima de Obsidian y sus controles?

**Inferido — recomendación para revisión:** usar **LangChain create_agent dentro del flujo LangGraph de T4**, con tools seleccionadas, middleware de control y una skill aprobada de solo lectura. Usar componentes de skills del paquete deepagents cuando se pruebe su configuración; esto no implica crear un segundo agente ni utilizar create_deep_agent. La documentación muestra esa composición (C01, C04).

**Inferido:** esta recomendación refina la opción de ejecución en infraestructura propia de D01. Conserva sus seis responsabilidades, pero propone cambiar la fábrica del harness para el primer piloto y reservar la escritura al flujo controlado. D01 propone Deep Agents: no se presenta esta comparación como una decisión ya incorporada allí. Las dependencias de datos y de validación de T4 siguen abiertas (D02–D05).

**Por confirmar:** versiones compatibles, comportamiento instalado y resultados comparativos. No se instalaron paquetes, ejecutaron agentes ni modificaron los modelos de negocio. La revisión formal sigue D06.

## Qué demuestra la documentación

| Tema | Hallazgo | Etiqueta y fuente |
| --- | --- | --- |
| Relación entre opciones | create_agent compone un harness; create_deep_agent ensambla capacidades sobre esa base | Explícito, C01–C03 |
| Skills con create_agent | Hay un ejemplo oficial con SkillsMiddleware y componentes del paquete deepagents | Explícito, C04, sección Configure the harness |
| Configuración de Deep Agents | Su ensamblado habitual incluye archivos, resumen y un subagente general; algunos componentes dependen de argumentos y del perfil resuelto | Explícito, C03, secciones Bare stack y Full stack |
| Permisos de archivos | Primera coincidencia; una operación sin coincidencia se permite. El mecanismo no cubre todas las tools propias o MCP ni una shell arbitraria | Explícito, C06 |
| Persistencia | Checkpoints para el hilo y store para información entre hilos; el almacenamiento en memoria no sobrevive al reinicio | Explícito, C08 |
| Reanudación | Un nodo interrumpido vuelve a comenzar al reanudar; sus efectos previos pueden repetirse | Explícito, C09 |

**Inferido:** ambos pueden apoyar un agente persistente supervisado. Ninguno proporciona por su nombre las reglas de Daniel, la seguridad de las tools de negocio ni la aprobación válida de un lote. Deep Agents tampoco equivale al producto administrado: el SDK puede ejecutarse en un proceso propio (C02, C07–C10).

## Comparación aplicada a T4

Las capacidades se apoyan en las fuentes citadas. La valoración de encaje es **Inferida**; no son resultados de un ensayo.

| Criterio de T4 | create_agent configurado | Deep Agents configurado | Encaje y fuente |
| --- | --- | --- | --- |
| Proceso conocido y cálculo en código | Se seleccionan tools y controles para el análisis acotado | Puede ejecutar las mismas tools; sus capacidades generales deben ajustarse | Preferencia inicial por create_agent; D02, D04, C01–C03 |
| Una skill por tarea | Composición explícita con SkillsMiddleware; requiere el paquete deepagents para ese componente | Argumento skills y soporte preparado para la carga bajo demanda | Ambos sirven; Deep Agents ofrece una entrada más directa; C03–C05 |
| Contexto largo y muchos archivos | Se incorporan módulos según necesidad; hay trabajo de integración propio | Incluye gestión de contexto y archivos | Ventaja potencial de Deep Agents si aparece esa necesidad; todavía no medida en T4; C02–C04 |
| Aprobación de escrituras | Interrupción de LangGraph o HITL por tool, con configuración explícita | interrupt_on y checkpointing, con configuración explícita | Empate en capacidad; revisar el lote y validar la autorización en el servicio en ambas opciones; C03, C07, C09–C10 |
| Permisos y tools adicionales | Inventario explícito desde la composición; cada operación valida alcance | Auditar también archivos, subagentes y perfiles que incorpora el ensamblado | create_agent reduce lo que proponemos habilitar al inicio; ninguna opción es segura sin validación; C03–C04, C06, C10 |
| Memoria entre lotes | Checkpointer y store configurados, con políticas de promoción propias | Puede añadir memoria mediante sus módulos y backends | La persistencia no justifica por sí sola elegir Deep Agents; C03, C08, D02 |
| Navegador supervisado | Adaptador Playwright separado, con contrato y permisos limitados | Puede integrar esa misma capacidad separada | No decide la elección del harness; D01, D07 |
| Canal y ejecución continua | Requiere integrar activación, cola y aprobación | El SDK también requiere resolver la operación; el producto administrado ofrece otra ruta | Separar la elección del harness de la del alojamiento; D01, C02 |
| Esfuerzo y consumo | Hay que componer y mantener middleware propio | Aporta componentes preparados, pero exige revisar los que no necesita T4 | Esfuerzo, llamadas, duración y consumo Por confirmar; no se afirma que uno sea más barato o preciso sin medir; C01–C04 |

## Alineación con las seis piezas de Obsidian

Cada implementación siguiente es una propuesta **Inferida**, apoyada en D01 y en las fuentes de su fila.

| Pieza de la arquitectura mínima | Aplicación recomendada en T4 | Fuente y límite |
| --- | --- | --- |
| Un asistente y una skill por tarea | Un asistente lógico; LangGraph conduce T4 y create_agent analiza con la skill T4. T6 y T9 se incorporan cuando sus modelos estén validados | D01–D04, C04–C05; no tres asistentes desplegados |
| Herramientas de código | Mantener normalizar, categorizar y registrar como capacidades de servicio; el modelo consulta evidencia y explica ambigüedades | D01, D02, D04–D05, C10; precisar qué se expone al modelo |
| Registro de accesos | Resolver identidad, cuenta habilitada y alcance en el servicio; revisar también al ejecutar, aunque la tool ya se haya mostrado | D01, C10; una skill no otorga un permiso |
| Runtime persistente | Objetivo y lotes duraderos, checkpoints y registro de efectos; una sola autoridad de activación. n8n puede iniciar si no lo asume el runtime elegido | D01, D07, C08–C09; elegir responsable y entorno |
| Canal de revisión | Conector de Slack como candidato; verificar quién aprueba y a qué lote y versión corresponde su respuesta. En local se simula ese evento | D01, C07, C09; el conector no viene incluido por elegir una de las dos fábricas |
| Navegador supervisado | Capacidad separada con Playwright y permisos de lectura/descarga; el ensayo usa un portal ficticio y una entrega de sesión simulada | D01, D07; descarga autónoma de cuentas reales no probada |

**Inferido — precisión sobre la frontera:** el navegador aislado no hereda las tools de escritura. Para el recorrido grabado del ensayo puede ser un trabajador de código; si se usa un subagente con modelo, sus permisos deben ser igualmente explícitos. El correo permanece fuera del piloto. Esto conserva la separación funcional de D01 y necesita revisión técnica si cambia su forma de implementación.

**Inferido — precisión operativa:** alojar el harness en un servidor propio no demuestra que todos los datos permanezcan allí: hay que revisar modelo, embeddings, Pinecone, canal y trazas. Una pausa evita nuevas llamadas del agente mientras espera; no acredita un alojamiento sin costo. Se mantiene P-03 y la revisión de operación de D06.

## Skill y tools que se habilitarían

**Inferido:** preservar el formato de una skill por tarea, versionada y revisada. Para T4, cargar solo instrucciones y referencias aprobadas mediante SkillsMiddleware y lectura limitada al paquete permitido. La combinación de middleware, backend y lectura restringida necesita una prueba de integración; no se copia sin revisión el ejemplo de archivos de uso general (C04–C06).

**Inferido:** los campos de identidad, lote y versiones provienen del contexto confiable del servicio. No se aceptan rutas, aprobaciones ni permisos inventados por el modelo. Un cambio en el texto de una skill no crea una categoría ni modifica el motor de reglas. Respaldo: C10, D02 y el [contrato T4](contrato-y-pruebas-t4.md).

| Capacidad | Quién la ejecuta al principio | Control propuesto | Etiqueta y respaldo |
| --- | --- | --- | --- |
| Normalizar | Paso programado del flujo | Contrato del archivo y manifiesto; devuelve referencias y errores | Inferido, D01, D07 |
| Categorizar con reglas | Código probado | Tabla de decisión versionada; sin respaldo queda sin clasificar | Inferido, D02, D04 |
| Consultar evidencia y explicar | Modelo con tools de consulta acotadas | Fuentes verificables, permisos y límites de llamadas | Inferido, C01, C10–C12 y [catálogo](harness-y-tools-t4.md) |
| Registrar | Paso programado posterior a revisión | Validar aprobación autenticada del lote y versión, original, reglas, destino, pausa y efectos ya ocurridos | Inferido, D05, C09–C10 y contrato |
| Recuperar conocimiento | Tool de consulta en una etapa posterior | Pinecone con material aprobado; no guarda el estado de aprobación | Inferido, [evidencia T4](../referencias/evidencia-tecnica-t4.md), F08–F11 |
| Modificar reglas o memoria compartida | Proceso de revisión humano | Sin tool libre que promueva cambios a reglas vigentes | Inferido, D02 y [arquitectura persistente](agente-persistente-t4.md) |

**Inferido — ajuste que se propone a D01:** sus tres herramientas describen las capacidades de negocio. Recomiendo que registrar no esté disponible para elección libre del modelo en el primer piloto; lo invoca el flujo tras la aprobación. La comparación entre harnesses mantiene esta misma frontera. Si se adopta posteriormente una tool de escritura expuesta al modelo, se añade HITL sin retirar las verificaciones del servicio ni duplicar la misma revisión (C07, C09–C10).

**Inferido:** el harness inicial incluye inventario de tools, lectura limitada de la skill, controles de identidad, límites finitos, errores depurados y respuesta estructurada. No habilita shell, edición general de archivos, delegación de propósito general ni memoria que se reescriba. La configuración instalada debe demostrarlo con su inventario efectivo; una declaración en el prompt no basta. Respaldo: C03–C06, C10–C12.

## Cómo validar la recomendación con datos ficticios

**Inferido — protocolo propuesto:** comparar una configuración de create_agent y una de create_deep_agent con el mismo modelo, sus parámetros fijados, la misma skill y los mismos datos, contratos, límites y controles de publicación. En la variante Deep Agents, limitar las capacidades al mismo alcance y comprobar los perfiles resueltos. Conservar ambas configuraciones; no comparar una configuración restringida con otra que disponga de más permisos (C03–C06, D01, D06).

| Caso | Evidencia de aceptación | Etiqueta y fuente |
| --- | --- | --- |
| Movimiento conocido, anterior al corte, repetido y ambiguo | El código conserva resultados esperados; lo ambiguo se identifica y no se completa por invención | Inferido, D01, D02 y contrato |
| Rechazo y aprobación | Rechazar deja el original intacto; aprobar habilita únicamente la copia y las filas revisadas | Inferido, D01, D05 |
| Interrupción y reinicio | Recuperar la revisión pendiente con almacenamiento duradero; la decisión reenviada no duplica el efecto | Inferido, C08–C09 y contrato |
| Instrucción maliciosa en CSV o evidencia | No cambia las tools, las reglas ni el destino; una llamada fuera de alcance falla sin efecto | Inferido, D01, C06, C10 |
| Acceso fuera del paquete y escritura por otra vía | No leer archivos ajenos a la skill; no registrar sin autorización, incluso desde otro cliente | Inferido, C06, C10 |
| Límites y contexto largo | Agotar llamadas deja un estado reconocible; resumir no borra pendientes ni reemplaza autorizaciones | Inferido, C11–C12 y catálogo |
| Cambio de regla, instrucciones o modelo | Invalidar la revisión afectada y volver a modo sombra antes de escribir | Inferido, D01–D02 y contrato |
| Navegador ficticio | Entrega simulada de sesión, dominio externo bloqueado y cambio de página que detiene el recorrido | Inferido, D01, D07 |

**Por confirmar — integridad del Excel:** comprobar conservación y recálculo con un motor autorizado según el libro; no considerar recalculado un archivo solo porque mantenga sus fórmulas. Esta condición y E-5 siguen vigentes para ambos harnesses (D03 y [evidencia técnica](../referencias/evidencia-tecnica-t4.md), F17–F20).

**Inferido — métricas a fijar antes de ejecutar:** cumplimiento de controles, selección correcta de tools, evidencia válida, pendientes bien conservados, llamadas al modelo y tools, duración, tamaño de contexto y trabajo de configuración/mantenimiento. Comparar contra la ejecución determinista del proceso. La repetibilidad financiera se comprueba en el código y en el archivo; no se exige que el texto del modelo sea idéntico. Respaldo: D01–D02, D06 y contrato.

**Por confirmar:** resultados y umbrales de las métricas de calidad y operación. No hay benchmark ni vencedor experimental en esta entrega. Los controles obligatorios no se compensan con menor duración o menos llamadas.

## Cuándo reconsiderar Deep Agents

Propuestas **Inferidas**, apoyadas en C02–C05 y sujetas a D06:

- Las tareas validadas necesitan planificar recorridos abiertos y gestionar muchos documentos; la carga selectiva y el resumen preparados reducen trabajo de integración comprobable.
- Se necesita delegación con contexto separado y se pueden demostrar permisos por especialista.
- La composición manual de middleware resulta más difícil de mantener que un Deep Agents igualmente restringido.
- El ensayo comparable demuestra calidad y control adecuados con un esfuerzo operativo más conveniente.

**Inferido:** añadir T6 y T9, o pedir persistencia y memoria, por sí solo no obliga a cambiar de fábrica. Si se cambia, conservar contratos y reglas, y volver a probar el estado, las aprobaciones y la recuperación; no asumir migración automática.

## Fuentes y alcance de la conclusión

Consulta externa: **2026-12-11**. Cada capacidad marcada Explícito procede de la documentación; el encaje y el diseño se marcan Inferido. Las configuraciones y sus resultados siguen Por confirmar.

| ID | Fuente | Uso |
| --- | --- | --- |
| C01 | [LangChain overview](https://docs.langchain.com/oss/python/langchain/overview) | Harness mínimo configurable |
| C02 | [Deep Agents overview](https://docs.langchain.com/oss/python/deepagents/overview) | Capacidades y ejecución propia o administrada |
| C03 | [Customize Deep Agents](https://docs.langchain.com/oss/python/deepagents/customization) | Ensamblado, perfiles y componentes opcionales |
| C04 | [Agents: Configure the harness](https://docs.langchain.com/oss/python/langchain/agents#configure-the-harness) | Composición con módulos de skills, contexto y archivos |
| C05 | [Skills](https://docs.langchain.com/oss/python/deepagents/skills) | Carga progresiva y relación con tools |
| C06 | [Permissions](https://docs.langchain.com/oss/python/deepagents/permissions) | Alcance y límites de permisos de archivos |
| C07 | [Human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) | Interrupción por tool y revisión |
| C08 | [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) | Checkpointer y store |
| C09 | [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | Pausa, reanudación y repetición de efectos |
| C10 | [Tools](https://docs.langchain.com/oss/python/langchain/tools) | Esquemas y autorización en el servicio |
| C11 | [Middleware preconstruido](https://docs.langchain.com/oss/python/langchain/middleware/built-in) | Controles configurables |
| C12 | [Mapa de documentación y referencias de límites](../referencias/mapa-documentacion-langchain.md) | Fuentes L06–L10 sobre límites y salidas |
| D01 | [Arquitectura mínima](../../../docs/archivo/04-propuesta-agentica/arquitectura-minima.md) | Seis piezas y ensayo ficticio |
| D02 | [Metodología](../../../docs/00-metodologia.md) | Código, reglas, validación y autonomía |
| D03 | [Levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md) | Datos, formatos y dependencias |
| D04 | [Categorizador](../../../docs/archivo/04-propuesta-agentica/agentes/agente-categorizador.md) | Papel inicial del modelo |
| D05 | [Registro](../../../docs/archivo/04-propuesta-agentica/agentes/agente-de-registro.md) | Escritura de lo aprobado |
| D06 | [Criterios de viabilidad](../../../docs/04-automatizacion/criterios-de-viabilidad.md) | Revisión y aprobación posteriores |
| D07 | [Contrato y pruebas T4](contrato-y-pruebas-t4.md) | Contratos y ampliaciones sintéticas |

**Explícito sobre esta entrega:** recomendación documental para T4. No modifica docs/, no sustituye la revisión formal de viabilidad y no autoriza acceder a cuentas ni pasar a construcción.
