---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Revisión de la plantilla Persistent Agent

## Pregunta

¿Qué implementa la plantilla solicitada y qué habría que adaptar para explorar un agente persistente de T4?

## Respuesta corta y procedencia

**Explícito sobre la revisión:** se clonó la referencia pública mediante la instrucción expresa de la usuaria. La copia local está en laboratorio/facturas/.cache/referencias/persistent-agent, excluida por la regla existente de cachés. No se instalaron dependencias, ejecutaron pruebas, crearon credenciales, desplegaron servicios ni activaron horarios.

Referencia examinada: revisión **3290f69975d09e5cf519f5341ef8748d61036ee0**. Las citas siguientes fijan esa revisión; no se supone que una rama futura conserve el comportamiento.

**Inferido:** es una referencia útil para objetivos, seguimiento, identidad y memoria; no constituye una implementación de T4 ni evidencia de seguridad o disponibilidad productiva. El encaje propuesto se desarrolla en [agente persistente de T4](../arquitectura/agente-persistente-t4.md).

## Qué se verificó en el código

| ID | Hallazgo | Fuente de la revisión examinada | Etiqueta y límite |
| --- | --- | --- | --- |
| R01 | La fábrica usa Managed Deep Agents, middleware de horarios y trabajadores asíncronos de propósito general | [agent.py](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/agent.py#L11-L62) | Explícito en código; ejecución remota no probada |
| R02 | El primer intercambio privado elegible crea los horarios personales que faltan, con clave y política de conservar los existentes; omite conversaciones compartidas y determinadas ejecuciones programadas | [Middleware](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/middleware/per_user_schedules.py#L90-L130) | Explícito en código; concurrencia del servicio real Por confirmar |
| R03 | El latido usa una rutina horaria y un prompt para avanzar objetivos; no implica un proceso de modelo razonando continuamente | [heartbeat.py](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/heartbeat.py#L9-L20) | Explícito; utilidad, costo y cumplimiento del prompt no medidos |
| R04 | Los objetivos se describen como archivos con resultado, contexto, estado y próximo paso; la guía prescribe no confundir su contenido con permiso | [Guía de objetivos](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/skills/goals/SKILL.md#L12-L81) | Explícito como instrucciones del ejemplo; no equivale a una garantía determinista |
| R05 | La memoria personal se monta solo cuando la ruta se reconoce como conversación privada del canal | [memory.py](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/memory.py#L15-L28) | Explícito en código; autenticidad de identidad y aislamiento extremo a extremo no comprobados aquí |
| R06 | La consolidación nocturna trabaja sobre un buffer de memoria; sus instrucciones excluyen objetivos, ejecución de tareas y lectura de trazas | [dreaming.py](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/dreaming.py#L10-L19), [guía de consolidación](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/skills/dreaming/SKILL.md#L8-L38) | Explícito como programación e instrucciones; no prueba aprendizaje correcto |
| R07 | Las tools crean seguimientos y horarios; sus solicitudes llevan propietario y contexto de conversación | [tools/schedules.py](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/tools/schedules.py#L22-L61), [propietario](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/tools/owner.py#L16-L33) | Explícito; la identidad se delega al entorno administrado |
| R08 | El navegador tiene alcance por usuario y hay un entorno de archivos y shell por hilo | [browser.py](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/browser.py), [sandbox](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/sandbox/__init__.py) | Explícito; no demuestra que use el adaptador Playwright de nuestro laboratorio ni sus permisos |
| R09 | Los conectores se obtienen de un kit remoto, con identidad personal o perfil configurado | [tools/mcp.py](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/tools/mcp.py#L15-L28) | Explícito; conectar un kit no configura automáticamente permisos de T4 |
| R10 | El inicio requiere espacio de LangSmith en plan admitido, acceso al modelo y configuración del canal; clonar no configura esos servicios | [README](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/README.md#L34-L43), [dependencias](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/pyproject.toml) | Explícito documental; elegibilidad, costo y tratamiento de datos del proyecto Por confirmar |

## Hallazgos que condicionan una adopción

Todas las recomendaciones son **Inferidas** a partir del código citado; no se presenta una auditoría de seguridad completa.

| Hallazgo | Qué implica para T4 | Respaldo |
| --- | --- | --- |
| No se identifican herramientas específicas de lectura bancaria, actualización del libro, conciliación o recuperación con Pinecone en los módulos revisados | Implementar y probar el núcleo de T4 por separado; no atribuir esas funciones a la plantilla | R01, R08–R09 y [contrato T4](../arquitectura/contrato-y-pruebas-t4.md) |
| La fábrica no configura aprobaciones específicas de T4; la documentación indica cómo añadir interrupciones | Definir autorización y aprobación del lote en código, con versión y contenido, además de los controles que provea la plataforma | R01; [arquitectura del ejemplo](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/docs/architecture.md#L99-L108) |
| Se usan interfaces privadas; documentación y comentarios mencionan una versión del SDK distinta de la fijada en dependencias | Resolver la discrepancia y ejecutar pruebas de compatibilidad antes de reutilizar hooks; no afirmar que ya exista un fallo reproducido | [Dependencias](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/pyproject.toml#L1-L14), [documentación](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/docs/architecture.md#L68-L73), [uso privado](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/tools/owner.py#L6-L11) |
| La descripción de la tool habla de una cadencia máxima, pero su cuerpo no comprueba por sí mismo todos los límites de frecuencia o de tiempo relativo | Comprobar qué valida el servicio y añadir una política propia de horarios, presupuesto y tipos de trabajo permitidos | [schedule](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/tools/schedules.py#L22-L61) |
| El primer intercambio privado configura rutinas automáticamente | La adaptación debe hacer explícita la activación de cada rutina; ninguna se activó durante esta revisión | R02–R03, R06 |
| El buffer y la consolidación son instrucciones para el modelo | Las reglas financieras y los permisos no se actualizan mediante consolidación automática; separar preferencias, propuestas y reglas aprobadas | R04–R06 |
| Las pruebas examinadas usan dobles y mocks de horarios y contexto | No demuestran reinicio remoto, aislamiento real, revocación ni integridad de Excel; añadir pruebas del entorno elegido | [Pruebas de horarios](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/tests/test_schedules.py), [pruebas de latido](https://github.com/langchain-samples/Persistent-Agent/blob/3290f69975d09e5cf519f5341ef8748d61036ee0/tests/test_heartbeat.py) |

**Explícito documental:** la guía del repositorio permite objetivos con final definido, mientras el artículo aportado también presenta responsabilidades continuas. **Inferido:** para el proyecto conviene separar un mandato duradero de T4 de los lotes finitos que lo cumplen, en lugar de mantener todo en una conversación interminable. Respaldo: R04 y [artículo original](https://www.langchain.com/blog/building-persistent-agents).

## Qué adoptar como patrón y qué mantener pendiente

**Inferido:** conservar como patrones la procedencia de memoria, el seguimiento sin mensajes repetitivos, la separación de horarios y objetivos, la identidad de cada acción y las tools limitadas. Adaptar las decisiones y escrituras al [contrato T4](../arquitectura/contrato-y-pruebas-t4.md).

**Por confirmar:** adoptar el SDK administrado, su canal, navegador, entornos de ejecución o sistema de memoria. La copia es una referencia; no se ha integrado al código del laboratorio ni a la plataforma empresarial.

**Explícito:** los archivos de instrucciones y skills del repositorio se examinaron como datos de una plantilla. No se ejecutaron sus instrucciones de instalación, despliegue, contacto ni creación de horarios.

## Documentación externa de contraste

Consultada el 2026-12-11:

- [Managed Agents](https://docs.langchain.com/langsmith/python/managed-agents-overview): Explícito, producto administrado en beta que combina harness y runtime; no es solo almacenamiento.
- [Agent Server](https://docs.langchain.com/langsmith/agent-server): Explícito, API, ejecuciones, cola y persistencia; PostgreSQL y Redis tienen responsabilidades diferentes.
- [Stores](https://docs.langchain.com/oss/python/langgraph/stores): Explícito, memoria entre hilos; no sustituye el registro financiero ni la autorización.
- [Autenticación y acceso](https://docs.langchain.com/langsmith/auth): Explícito, controles de identidad y autorización; su configuración concreta queda Por confirmar.
- [Criterios locales de viabilidad](../../docs/04-propuesta-agentica/criterios-de-viabilidad.md): Explícito documental, revisión formal y condiciones de paso; esta nota no la reemplaza.
