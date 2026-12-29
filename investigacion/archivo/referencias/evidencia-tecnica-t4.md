---
fecha: '2026-12-11'
tipo: investigacion
tema: referencias
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Evidencia técnica para la viabilidad de T4

## Pregunta

¿Qué capacidades y límites oficiales sostienen la [propuesta mínima](../arquitectura/viabilidad-tecnica-t4.md), y qué queda por demostrar en el entorno del proyecto?

## Respuesta y alcance

**Explícito documental:** las fuentes siguientes describen capacidades de los productos y bibliotecas. **Inferido:** su combinación puede implementarse, pero la documentación de un fabricante no prueba compatibilidad con el Excel real, calidad de clasificación, ahorro, permisos ni disponibilidad operativa.

Fecha de consulta de todas las fuentes externas: **2026-12-11**. Se revisaron las secciones pertinentes, no la totalidad de cada sitio. No se abrieron originales sensibles, repositorios remotos ni cuentas de la empresa. Los ejemplos técnicos de los fabricantes no son configuración aprobada del proyecto.

## Base documental interna

| ID | Documento | Uso y límite | Etiqueta |
| --- | --- | --- | --- |
| D1 | [Observación](../../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md) y [borradores T4](../modelos/t4-borradores.md) | Proceso, reglas candidatas, controles y marcas de procedencia; no sustituye los MD completos ni la validación | Explícito documental |
| D2 | [Levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md) | Registra los faltantes de reglas, CSV, libro, destino e integración, especialmente E-1 a E-8 y E-11 a E-14 | Explícito documental |
| D3 | [Metodología](../../../docs/00-metodologia.md) | Primero entender y modelar; cálculo en código; pruebas reservadas; fases y responsables de validación | Explícito documental |
| D4 | [Restricciones y criterios](../../../docs/03-restricciones-y-riesgos/restricciones-y-criterios.md) | Confidencialidad, prioridad de entrega, alcance local, revisión, transferencia al ERP y evitar duplicación | Explícito documental |
| D5 | [Propuesta agéntica](../../../docs/archivo/04-propuesta-agentica/propuesta-agentica.md) y sus notas de captura, categorizador y registro | Hipótesis por roles: no login bancario, modelo inicialmente descriptivo en casos ambiguos y escritura revisada en copia | Explícito documental; despliegue e implementación Por confirmar |

## Conductor, herramientas y evaluación

| ID | Fuente oficial | Capacidad o límite verificado | Aplicación a T4 y lo que no demuestra |
| --- | --- | --- | --- |
| F01 | [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) | Explícito: grafo con estado que mezcla pasos programados y decisiones del modelo; LangChain es opcional | Inferido: adecuado para un flujo acotado. No justifica múltiples agentes ni demuestra una implementación existente |
| F02 | [Checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers) | Explícito: SQLite se orienta a experimentación local; los modos de durabilidad tienen compromisos distintos | Inferido: probar persistencia síncrona local y admisión del trabajo en un registro propio. No confundir checkpoint con garantía de escritura única en Excel |
| F03 | [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | Explícito: una reanudación vuelve a ejecutar el nodo; los efectos pueden repetirse y el estado externo puede cambiar mientras se espera | Inferido: separar aprobación y escritura, verificar versiones y reconciliar efectos. Una pausa no concede autorización por sí misma |
| F04 | [Fault tolerance](https://docs.langchain.com/oss/python/langgraph/fault-tolerance) | Explícito: permite políticas de reintento por tipo de fallo y configuración de tiempos | Inferido: reintentar lecturas transitorias con límite; no reintentar a ciegas una escritura con resultado incierto |
| F05 | [Structured output](https://docs.langchain.com/oss/python/langchain/structured-output) | Explícito: esquemas para devolver y validar estructura; estrategias dependen del modelo y proveedor | Inferido: validar propuesta, categoría admitida y referencias. El esquema no garantiza la verdad del contenido |
| F06 | [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) | Explícito: checkpointers guardan estado por hilo; stores guardan datos entre hilos | Inferido: separar ejecución, conocimiento y correcciones aprobadas. Ninguno equivale a entrenar el modelo automáticamente |
| F07 | [Tools](https://docs.langchain.com/oss/python/langchain/tools) | Explícito: herramientas con argumentos definidos y acceso al contexto de ejecución | Inferido: el servidor fija identidad, rutas y acciones permitidas; el modelo no elige su propio alcance |
| F25 | [Test](https://docs.langchain.com/oss/python/langgraph/test) | Explícito: pruebas de grafos y nodos; incluye uso de pytest y sustitución controlada de componentes | Inferido: separar pruebas de infraestructura de calidad del modelo. Una respuesta simulada no demuestra calidad de un servicio real |

## Recuperación y costo

| ID | Fuente oficial | Capacidad o límite verificado | Aplicación a T4 y lo que no demuestra |
| --- | --- | --- | --- |
| F08 | [Integración Pinecone](https://docs.langchain.com/oss/python/integrations/vectorstores/pinecone) | Explícito: integración mediante langchain-pinecone para añadir, consultar y eliminar documentos | Inferido: interfaz reemplazable para recuperación. No demuestra una conexión con el proyecto ni un aumento de precisión |
| F09 | [Multitenancy](https://docs.pinecone.io/guides/data/implement-multitenancy) | Explícito: operaciones dirigidas a un namespace para separar conjuntos de datos | Inferido: namespace impuesto por el servicio según identidad autorizada; no aceptar el que proponga un usuario o un modelo |
| F10 | [Filtros de metadatos](https://docs.pinecone.io/guides/search/filter-by-metadata) | Explícito: filtros que restringen documentos durante la búsqueda | Inferido: filtrar versión, estado aprobado y tarea. Conservar una lista autorizada fuera del índice para detectar resultados obsoletos o retirados |
| F11 | [Seguridad de Pinecone](https://docs.pinecone.io/admin/security/security-overview) | Explícito: claves y roles con alcance sobre recursos; controles de seguridad y su administración | Inferido: credenciales restringidas, sin acceso directo desde el modelo; revisar plan, región y tratamiento de datos antes de información real |
| F12 | [Planes y precios](https://www.pinecone.io/pricing/) | Explícito: planes con capacidades, límites, mínimos y modalidades de consumo diferentes | Por confirmar: plan apropiado y costo total para esta carga. No se presupone que el nivel gratuito cubra producción ni se incluyen cifras financieras |

**Inferido — propuesta de evaluación:** comparar reglas e historial exacto, modelo con contexto pequeño fijo y modelo con recuperación; usar los mismos casos reservados y separar acierto de recuperación de acierto de clasificación. Conocimiento recuperado, aunque sea parecido, no prueba identidad de una transacción. Respaldo: D3 y F05, F08–F10.

## Navegación y sesiones

| ID | Fuente oficial | Capacidad o límite verificado | Aplicación a T4 y lo que no demuestra |
| --- | --- | --- | --- |
| F13 | [Playwright Python](https://playwright.dev/python/docs/library) y [descargas](https://playwright.dev/python/docs/downloads) | Explícito: biblioteca programable y manejo de descarga con espera y guardado explícito | Inferido: adaptador Python limitado a obtener un CSV del portal ficticio; no añadir otro servicio solo para el navegador |
| F14 | [Autenticación](https://playwright.dev/docs/auth) | Explícito: se puede reutilizar estado autenticado; puede contener información que permite suplantar una sesión | Inferido: tratar ese estado como secreto, fuera del repositorio y RAG. No evita caducidad, MFA ni condiciones particulares del portal |
| F15 | [Playwright MCP](https://playwright.dev/mcp/introduction) | Explícito: herramientas para navegar e interactuar mediante representaciones de accesibilidad | Inferido: útil para explorar. Para descargas repetibles, comparar una función programada más acotada; no exponer navegación general al modelo por defecto |
| F16 | [Configuración de MCP](https://playwright.dev/mcp/configuration/options) | Explícito: ocultación de secretos y listas de orígenes son defensas de conveniencia, no fronteras de seguridad | Inferido: aislamiento de proceso, permisos y controles de red adicionales. Una opción de configuración no demuestra contención |

**Por confirmar:** qué portal autoriza automatización, quién administra cada cuenta y qué método de entrada permite. No se infiere de una sesión iniciada ni del éxito de una prueba ficticia. Respaldo: D2, cuentas y accesos, y D4.

## Integridad del libro y recálculo

| ID | Fuente oficial | Capacidad o límite verificado | Aplicación a T4 y lo que no demuestra |
| --- | --- | --- | --- |
| F17 | [Tutorial openpyxl](https://openpyxl.readthedocs.io/en/stable/tutorial.html) | Explícito: lectura y escritura de libros; guardar puede sobrescribir sin aviso; data_only lee valores almacenados, no recalcula | Inferido: trabajar en una copia con precondiciones y verificar el libro. No certificar compatibilidad completa del archivo real |
| F18 | [Fórmulas](https://openpyxl.readthedocs.io/en/stable/simple_formulae.html) | Explícito: openpyxl no evalúa fórmulas | Inferido: separar preservación de expresiones, actualización de referencias y validación de resultados calculados |
| F19 | [Inserción y movimiento de filas](https://openpyxl.readthedocs.io/en/stable/editing_worksheets.html) | Explícito: la biblioteca no gestiona todas las dependencias al insertar o borrar filas; mover fórmulas no actualiza todas las referencias externas al rango | Inferido: no reconstruir el libro ni insertar filas indiscriminadamente. Probar tablas, rangos, fórmulas y dependencias concretas |
| F20 | [Recálculo con Microsoft Graph](https://learn.microsoft.com/en-us/graph/api/workbookapplication-calculate?view=graph-rest-1.0) | Explícito: operación de recálculo; la tabla de permisos exige acceso delegado de cuenta profesional o educativa y no admite permisos de aplicación ni cuenta personal | Por confirmar: compatibilidad con ubicación, identidad y autorización del libro. No prometer recálculo desatendido mediante una identidad de aplicación |

**Inferido:** si el motor autorizado no está disponible, entregar una propuesta de cambios y un borrador técnico con recálculo pendiente, sin afirmar que el Excel financiero y los informes dependientes quedaron validados. Respaldo: D1 [S 15:06–15:28], D2 E-5 y F17–F20.

## Seguridad, operación y observabilidad

| ID | Fuente oficial | Capacidad o límite verificado | Aplicación a T4 y lo que no demuestra |
| --- | --- | --- | --- |
| F21 | [OWASP: prevención de inyección de instrucciones](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) | Explícito: aborda instrucciones maliciosas directas e indirectas y controles por capas | Inferido: contenido de páginas, CSV y RAG no modifica permisos; herramientas validan argumentos y efectos fuera del modelo |
| F22 | [Programación n8n](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger) y [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest) | Explícito: programación por tiempo y llamadas HTTP; la programación depende de configuración y publicación del flujo | Inferido: usar n8n como disparador y consulta de estado, con una clave de idempotencia y acceso autenticado. No duplicar lógica de clasificación |
| F23 | [Trazas LangSmith](https://docs.langchain.com/langsmith/observability-quickstart) | Explícito: registro de pasos, entradas y salidas para observación de una ejecución | Inferido: habilitar solo tras definir qué se envía y su retención; el seguimiento no sustituye pruebas de negocio |
| F24 | [Fundamentos Grafana](https://grafana.com/docs/grafana/latest/fundamentals/) | Explícito: consulta, visualización y alertas sobre datos de observabilidad; distingue Grafana y sus backends | Inferido: tablero posterior basado en eventos depurados. No hace falta desplegar todo el conjunto de observabilidad para validar T4 |

## Límites de esta investigación

**Explícito sobre el trabajo realizado:** revisión documental y contraste con notas permitidas. No se ejecutaron pruebas de clasificación, benchmarks, consultas a datos empresariales ni recálculo de un libro real; no se instalaron herramientas.

**Por confirmar:** versiones compatibles de dependencias, política de datos externos, capacidad y presupuesto, formato y ubicación real del libro, carga y responsables de operación. La disponibilidad de documentación no demuestra que estos puntos estén resueltos.

**Explícito sobre referencias locales:** las rutas CONTEXTO_COMPARTIDO.md y docs/00 Inicio.md mencionadas por las instrucciones del repositorio no estaban presentes en la ubicación examinada. No se recrearon ni se buscó contenido en originales restringidos.
