---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Harness y tools del agente persistente de T4

## Pregunta y respuesta

¿Qué tools y qué harness necesita un agente que razone sobre T4, conserve su objetivo y actúe dentro de permisos verificables?

**Inferido — propuesta para revisión:** un agente persistente con un ciclo de modelo acotado, tools de consulta y contexto aprobado, integrado al conductor LangGraph. Las operaciones financieras y de publicación quedan en herramientas programadas, con aprobación y comprobaciones propias. La persistencia conserva el objetivo y los trabajos entre activaciones.

**Explícito documental:** create_agent ya ofrece un harness configurable; Deep Agents lo amplía con planificación, archivos, skills y delegación. Se comparan como niveles de una misma familia, no como plataformas que deban desplegarse todas. Fuentes: L01–L03 del [mapa oficial de documentación](../referencias/mapa-documentacion-langchain.md).

## Qué aporta la inteligencia del agente

**Inferido:** dentro de un trabajo autorizado, el modelo puede identificar qué evidencia le falta, seleccionar una consulta permitida, contrastar antecedentes, explicar ambigüedades y devolver un resultado estructurado o una solicitud de aclaración. Puede ajustar su siguiente consulta según lo que haya recuperado, con límites de ejecución. Esto se evalúa contra casos y no se presume por usar un framework. Respaldo: L02, L04, L10 y L22.

**Explícito documental:** inicialmente el modelo describe casos ambiguos; Daniel aprueba o corrige. Una propuesta de categoría autónoma ampliaría el alcance y necesita validación. Fuente: [categorizador](../../../docs/archivo/04-propuesta-agentica/agentes/agente-categorizador.md).

**Inferido:** cada tool ofrece una capacidad limitada y observable. El modelo no recibe por defecto shell, SQL libre, navegación general ni escritura arbitraria de archivos. La selección de una tool no equivale a autorizarla. Respaldo: L04–L05, L11 y el [contrato T4](contrato-y-pruebas-t4.md).

## Elección del harness

| Alternativa | Uso propuesto | Condición | Etiqueta y respaldo |
| --- | --- | --- | --- |
| LangChain create_agent con middleware | Primer harness de análisis, dentro del flujo T4 | Tools acotadas, salidas estructuradas y límites probados | Inferido, L02, L04–L10 |
| Deep Agents configurado | Planificación más abierta y procedimientos grandes bajo demanda | Justificar sus tools adicionales, backend y permisos; evaluar si reducen trabajo real | Inferido, L03, L11–L14 |
| Plantilla con Managed Agents | Runtime y harness administrados con canales y horarios | Resolver plan, datos y compatibilidad; adaptar controles de T4 | Por confirmar, L20 y [revisión de la plantilla](../referencias/revision-persistent-agent.md) |

**Inferido — recomendación:** comenzar con create_agent y middleware seleccionado, conservando la skill de T4 aprobada y de solo lectura. La [comparación con Deep Agents](comparacion-deep-agents-create-agent-t4.md) contrasta las seis piezas de la arquitectura mínima, precisa la escritura posterior a revisión y define cuándo reconsiderar la elección. Es un ajuste propuesto para revisión, no una decisión incorporada a docs/. La persistencia, los permisos y las reglas del negocio se implementan y prueban en cualquiera de las alternativas.

**Inferido:** LangGraph conserva la secuencia del proceso y la revisión del lote; el agente con modelo es una parte de ese flujo. El runtime operativo mantiene recepción, cola y activación; su selección se estudia en [agente persistente](agente-persistente-t4.md). No se crean dos conductores para la misma responsabilidad.

## Catálogo inicial de tools y operaciones

Todas las filas son **Inferidas**, como contratos conceptuales, no nombres de funciones existentes. El servicio fija identidad, organización, lote y versiones desde un contexto confiable; las referencias no habilitan acceso a otros objetos. Respaldo: L04–L05 y contrato T4.

### Expuestas al modelo de forma acotada

| Tool propuesta | Entrada conceptual | Salida | Restricción |
| --- | --- | --- | --- |
| consultar_trabajo | Referencia del trabajo autorizado | Estado y siguiente condición pendiente | No cambiar estado de aprobación ni seleccionar otro titular |
| consultar_reglas | Versión aplicable dentro del contexto de la tarea | Reglas vigentes y procedencia | Solo lectura; no crear categorías |
| buscar_historial | Referencia de fila y criterio limitado | Antecedentes y conflictos | No concluir identidad de transacción solo por similitud |
| buscar_conocimiento | Pregunta de contexto | Fragmentos aprobados, fuente y versión | El servidor fija namespace y filtros; se activa al evaluar RAG |
| registrar_duda | Referencia del caso, motivo y evidencia | Pendiente interno identificado | Evitar duplicados; no contactar a otras personas ni enviar datos |

**Inferido:** un borrador de aprendizaje puede proponerse después, pero promoverlo a regla o memoria compartida exige revisión. Las tools de lectura solo devuelven los datos necesarios para la operación. Respaldo: L13 y metodología.

### Operaciones del flujo programado

| Operación propuesta | Efecto | Condición |
| --- | --- | --- |
| obtener_csv | Obtiene el archivo del portal ficticio | Adaptador Playwright, origen y destino autorizados; etapa posterior |
| validar_entrada | Comprueba estructura, tipos y manifiesto | Contrato ficticio explícito; rechazar datos no reconocidos |
| aplicar_reglas | Selección, clasificación sustentada y cálculos | Reglas versionadas; no delegar cálculos al texto del modelo |
| preparar_copia | Construye un borrador aislado | Original conservado; cambios identificados |
| validar_copia | Comprueba filas, fórmulas y resultados según motor disponible | Separar conservación y recálculo; evidencia insuficiente impide aceptación financiera |
| publicar_resultado | Publica la copia revisada y su informe | Aprobación autenticada, contenido y versión vigentes, deduplicación y comprobación de efectos |

**Inferido:** estas operaciones no se exponen inicialmente como tools libres al modelo. Sus comprobaciones se ejecutan aunque las invoque otro cliente, n8n o el propio flujo. La función de publicación resuelve el destino autorizado en el servidor. Respaldo: [contrato](contrato-y-pruebas-t4.md), [registro](../../../docs/archivo/04-propuesta-agentica/agentes/agente-de-registro.md) y L15.

## Contenido concreto del harness

Cada control siguiente es una propuesta **Inferida**; los parámetros se fijarán y probarán antes de la implementación operativa.

| Control | Mecanismo candidato | Prueba requerida | Fuente |
| --- | --- | --- | --- |
| Identidad y alcance | Contexto confiable del runtime y validación en cada operación | Solicitud de otro titular u objeto rechazada | L04–L05 |
| Tools permitidas | Registro explícito por etapa y envoltura de llamadas | Tool desconocida o argumento fuera de alcance no se ejecuta | L05 |
| Límite de razonamiento operativo | ModelCallLimitMiddleware | Agotar llamadas produce parada identificada, no éxito | L06 |
| Límite de acciones | ToolCallLimitMiddleware con salida explícita | No quedar en bucle tras agotar una tool | L07 |
| Tiempo, reintentos y presupuesto | Límite por trabajo y política de fallo; registro duradero para límites entre hilos | Nuevos eventos no reinician un presupuesto global ni repiten un efecto incierto | L06–L07, L17; extensión de aplicación |
| Contexto manejable | Resumen selectivo y recuperación bajo demanda | Un resumen no elimina pendientes ni reemplaza una aprobación guardada | L08, L12, L15–L16 |
| Revisión humana | Interrupción de LangGraph para el lote; HITL middleware si una tool expuesta lo necesita | No publicar sin decisión válida; no duplicar solicitudes por la misma revisión | L09, L15 |
| Salida tipada | Esquema de respuesta y comprobaciones de catálogo y evidencia | Rechazar fuente inexistente y salida fuera del esquema | L10 |
| Contenido no confiable | Tratar CSV, documentos y resultados como datos; validar autoridad en el servicio | Un fragmento que ordena enviar información no habilita otra tool ni cambia permisos | L05 |
| Datos sensibles | Minimización, controles de salida y depuración de eventos; PII middleware como complemento | No exponer secretos, perfiles ni contenido no autorizado | L08 y restricciones |
| Memoria revisada | Políticas de solo lectura, candidatos de corrección y promoción controlada | Una instrucción en memoria no cambia permisos ni reglas | L11–L14 |
| Registro de efectos | Diario, clave de idempotencia y conciliación | Reinicio tras escritura no duplica ni oculta el efecto | L15, contrato |
| Parada persistente | Estado de objetivo consultado antes de admitir y ejecutar | Un horario nuevo no reactiva un objetivo pausado | Arquitectura persistente y L19 |

**Explícito:** los contadores de llamadas documentan alcance por ejecución o hilo. **Inferido:** un límite de consumo por objetivo u organización requiere contabilidad propia y control de concurrencia; no basta crear un hilo nuevo. Respaldo: L06–L07.

**Inferido:** registrar eventos de operación y explicaciones sustentadas, sin almacenar razonamiento interno del modelo ni datos completos por defecto. Un estado final del harness debe traducirse a completado técnico, pendiente, interrumpido o fallido; no todo cierre del modelo significa lote aceptado.

## Skills, memoria y RAG

**Explícito:** las skills de Deep Agents se cargan progresivamente; memoria y tools tienen funciones distintas. La [guía de composición de agentes](https://docs.langchain.com/oss/python/langchain/agents#configure-the-harness) muestra SkillsMiddleware del paquete deepagents con create_agent. **Inferido:** seleccionar ese componente y la lectura restringida de procedimientos revisados, sin cargar toda la bóveda ni los originales. La configuración de backend, permisos y carga se probará antes de adoptarla. Fuentes: L12 y la guía enlazada.

**Inferido:** las reglas financieras permanecen versionadas y aprobadas; memoria guarda correcciones revisadas con alcance; Pinecone recupera conocimiento autorizado. Cada corrección conserva fuente y vigencia. Una consolidación automática no despliega nuevas reglas. Respaldo: L13–L16 y [evidencia anterior](../referencias/evidencia-tecnica-t4.md), F08–F11.

**Inferido:** obtener las reglas aplicables por identificador y versión de su registro aprobado; una búsqueda semántica no decide qué política rige. La consulta documental puede ser una tool elegida por el modelo para resolver falta de contexto. Se evalúa contra recuperación previa y búsqueda exacta antes de justificar complejidad. Respaldo: L23–L25 y [modelo de reglas de T4](../modelos/t4-reglas.md).

**Explícito:** los checkpoints por hilo y el store entre hilos son mecanismos complementarios; un backend en memoria pierde su contenido al reiniciar el proceso. **Inferido:** en el ensayo local usar un checkpointer duradero, por ejemplo SQLite, y contexto de referencia ficticio de solo lectura. Al elegir runtime operativo, definir un store duradero y la contabilidad de objetivos, lotes y efectos. Fuentes: L16, L26–L27 y arquitectura persistente.

**Explícito:** algunos permisos de archivos de Deep Agents usan primera coincidencia y permiten si no hay coincidencia; una shell arbitraria no queda contenida por restricciones de rutas. **Inferido:** configurar cierres explícitos del alcance y aislamiento adicional si se habilita ejecución. Esto no cambia la política de prioridad del modelo de reglas de T4. Fuente: L11.

## Encaje con nuestras herramientas

| Componente | Encaje propuesto | Etiqueta y respaldo |
| --- | --- | --- |
| Playwright | Implementación de obtener_csv con una ruta de operación conocida; luego portales autorizados | Inferido, contrato y evidencia F13–F16 |
| Pinecone | Implementación reemplazable de buscar_conocimiento; comparar con búsqueda exacta | Inferido, evidencia F08–F11 |
| n8n | Evento o programación si no los asume ya el runtime; no replica el harness | Inferido, arquitectura persistente |
| MCP del ERP | Adaptador futuro a herramientas de la plataforma, tras verificar permisos y contratos | Por confirmar, levantamiento E-11 y E-14; L18 |
| LangSmith | Evaluación y trazas cuando se apruebe el tratamiento de datos | Inferido, L22 |
| Grafana | Operación y alertas basadas en eventos depurados, si se necesita | Inferido, evidencia F24 |
| Firecrawl | Documentación web autorizada en una fase posterior | Inferido, alcance acordado en el boceto |

**Inferido:** Chainlit queda fuera del diseño activo. Delegación a especialistas queda como capacidad posterior que debe justificar aislamiento o evaluaciones; no se incorporan más agentes como requisito de inteligencia o persistencia.

## Ejemplo ficticio de razonamiento permitido

Propuesta **Inferida**, para el conjunto de pruebas:

Un comercio ficticio tiene antecedentes contradictorios. El agente consulta reglas e historial, detecta el conflicto y decide si necesita una consulta documental permitida. Devuelve una explicación con fuentes y registra el caso pendiente. Daniel resuelve la clasificación. El flujo valida el lote y solo entonces publica una copia bajo las condiciones de revisión.

Si no encuentra respaldo, se abstiene. Si se agota el límite de llamadas, queda un estado explícito de parada y una revisión pendiente. No asigna una categoría para aparentar completitud. Respaldo: metodología, L04–L10 y L22.

## Primer ensayo propuesto y evidencias

**Inferido:** con datos ficticios, demostrar un objetivo que continúa entre lotes y un análisis que escoge tools permitidas. Añadir casos de tool no autorizada, exceso de llamadas, contexto resumido, memoria conflictiva, reanudación y aprobación obsoleta.

La aceptación exige comprobar por separado:

- Elección de tools y evidencia, no solo calidad del texto.
- Cálculos e integridad de archivos mediante controles deterministas.
- Persistencia y repetición segura, incluso con errores de tools.
- Revisión y revocación aplicadas fuera de las decisiones del modelo.
- Efecto de la memoria sobre casos reservados sin contaminación del conjunto de evaluación.

Respaldo: L15–L17, L22 y [contrato de pruebas](contrato-y-pruebas-t4.md). No se ha ejecutado este ensayo.

### Orden de montaje para el ensayo

Estas etapas son **Inferidas**, apoyadas en L02, L04–L10 y L23–L29, el contrato T4 y sus datos ficticios:

1. Definir un lote ficticio, reglas de demostración y resultados esperados. Implementar y probar las consultas acotadas y las validaciones sin cuentas externas.
2. Incorporar create_agent con las tools permitidas y middleware; observar qué consulta elige, qué evidencia devuelve y cuándo se abstiene. El agente no recibe las operaciones de publicación.
3. Integrarlo en LangGraph; persistir, pausar para revisión y reiniciar el proceso. Comprobar aprobación vigente y efectos antes de escribir en la copia ficticia.
4. Añadir Pinecone con documentos ficticios y aprobados para la prueba; comparar resultados y carga de revisión frente a la consulta exacta. No indexar el repositorio completo.
5. Incorporar el portal ficticio con Playwright y una sola vía de activación, cuando los pasos anteriores sean comprobables.

**Por confirmar:** versiones y ejecución de cada etapa. Estos pasos preparan una revisión de diseño; no autorizan accesos reales ni adelantan la aceptación de Finanzas.

## Pendientes y estado

**Por confirmar:** reglas y formatos de Daniel, catálogo de categorías, destino del Excel y ERP, modelo, versiones compatibles, límites de consumo, host e interfaz de aprobación. Se conservan las dependencias del [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md); no se crea un registro paralelo de decisiones.

La propuesta queda como investigación para revisión técnica según [criterios de viabilidad](../../../docs/04-automatizacion/criterios-de-viabilidad.md). No modifica docs/, no instala componentes ni aprueba un despliegue.
