---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Exploración de un agente persistente para T4

## Pregunta y respuesta corta

¿Cómo convertir el [flujo de T4](boceto-propuesta-t4.md) en una responsabilidad que conserva objetivos, pendientes y conocimiento entre ejecuciones?

**Inferido — hipótesis de arquitectura:** mantener el flujo controlado de T4 como trabajador y añadir alrededor un objetivo duradero, una recepción de eventos, estado recuperable y memoria con procedencia. La disponibilidad continua depende del entorno elegido; la memoria o el RAG, por sí solos, no mantienen vivo un agente.

**Explícito documental:** el material aportado corresponde al artículo [Building Persistent Agents](https://www.langchain.com/blog/building-persistent-agents), publicado por LangChain. Presenta objetivos, activación, mejora y múltiples usuarios y superficies, junto con productos propios. Se utiliza como referencia conceptual; sus afirmaciones comerciales no se convierten en garantías del proyecto. El [análisis de la plantilla clonada](../referencias/revision-persistent-agent.md) distingue código, instrucciones y capacidades no probadas.

## Objetivo propuesto y autonomía

**Inferido:** mandato duradero: mantener los lotes autorizados de T4 preparados y trazables para revisión, conservar excepciones pendientes y registrar únicamente cambios aprobados. Cada lote es una tarea finita; el mandato puede continuar con el lote siguiente. Terminar un lote no borra el mandato ni resuelve automáticamente sus pendientes.

**Inferido:** el avance se mide por resultados verificados y esfuerzo de revisión, conservando el denominador de filas y pendientes. Reducir la cola ocultando errores no cuenta como progreso. Umbrales, periodicidad y responsable del mandato: **Por confirmar** según la [metodología](../../../docs/00-metodologia.md) y el [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md).

**Explícito documental:** el modelo empieza describiendo ambigüedades; registro exige aprobación. La persistencia no amplía esos permisos. Fuente: [categorizador](../../../docs/archivo/04-propuesta-agentica/agentes/agente-categorizador.md) y [registro](../../../docs/archivo/04-propuesta-agentica/agentes/agente-de-registro.md).

## Arquitectura lógica candidata

**Inferido:** los bloques representan responsabilidades, no una obligación de desplegar un servicio por bloque. Al principio basta un trabajador; no se requieren agentes de propósito general ni subagentes. Respaldo: [persistencia](https://docs.langchain.com/oss/python/langgraph/persistence), [Agent Server](https://docs.langchain.com/langsmith/agent-server) y el contrato existente.

```mermaid
flowchart TB
    eventos["Archivo autorizado, revisión o temporizador"]
    acceso["Identidad, permisos y registro del evento"]
    control["Objetivo persistente y cola de trabajo"]
    trabajador["Flujo T4 en LangGraph"]
    humano["Revisión humana autorizada"]
    tools["Tools limitadas y validación de efectos"]
    resultado["Copia e informe verificables"]
    estado["Objetivos, lotes, checkpoints y aprobaciones"]
    memoria["Conocimiento y correcciones aprobadas"]
    modelo["Modelo: explicación de ambigüedades"]

    eventos --> acceso --> control --> trabajador
    trabajador --> humano
    humano -->|"Decisión autenticada"| acceso
    trabajador -->|"Acción autorizada"| tools --> resultado
    control <--> estado
    trabajador <--> estado
    trabajador -.-> memoria
    trabajador -.-> modelo
```

**Inferido:** la flecha de revisión devuelve un evento; no implica que cada despertar reprocese el lote ni vuelva a solicitar una aprobación pendiente. La publicación sigue las condiciones del [contrato y pruebas](contrato-y-pruebas-t4.md).

## Qué persiste y dónde

| Capa propuesta | Información | Regla de separación | Etiqueta y respaldo |
| --- | --- | --- | --- |
| Mandato y trabajos | Objetivo, responsable, alcance, estado, próximo paso y momento elegible para revisar | Fuente de verdad fuera de la conversación y de Pinecone | Inferido, artículo y revisión R04 |
| Inbox de eventos | Identidad, tipo, origen, referencia al lote y clave de deduplicación | Registrar antes de confirmar recepción; no aceptar rutas o autoridad del modelo | Inferido, contrato T4 y revisión R02, R07 |
| Checkpoints | Estado de la ejecución y pausa del lote | Complementan el registro de efectos; no prueban escritura única | Explícito en capacidad; diseño Inferido, [persistencia](https://docs.langchain.com/oss/python/langgraph/persistence) |
| Memoria revisada | Preferencias permitidas, correcciones con alcance y procedencia | Separar usuario y organización; conflictos vuelven a revisión | Inferido, [stores](https://docs.langchain.com/oss/python/langgraph/stores), revisión R05–R06 |
| Índice opcional | Fragmentos de documentos aprobados con versiones | Pinecone recupera contexto; no decide permisos ni confirma transacciones | Inferido, [evidencia T4](../referencias/evidencia-tecnica-t4.md), F08–F11 |
| Artefactos y evidencia | Copias, manifiestos y resultado de controles | Almacenamiento protegido; no perfiles autenticados en notas o repositorio | Inferido, contrato y restricciones |
| Secretos y sesiones | Credenciales de los servicios y sesión del adaptador | Acceso controlado fuera del modelo, de memoria y del RAG | Inferido, evidencia T4 F14–F16 |

**Inferido:** durante la exploración local se puede probar con SQLite y archivos ficticios persistentes. Para el entorno disponible sin depender del equipo de Daniel, evaluar PostgreSQL y almacenamiento administrado o del entorno autorizado. No se seleccionan host, plan ni región en esta nota.

## Activación, espera y parada

Propuestas **Inferidas**, derivadas de la plantilla, de [cron de Agent Server](https://docs.langchain.com/langsmith/cron-jobs) y del contrato:

- Despertar por nuevo lote, decisión humana, solicitud explícita o revisión temporal autorizada.
- Registrar el evento y comprobar si el objetivo está activo antes de admitir trabajo. Repetir un evento no crea otro efecto.
- Usar una sola autoridad de programación. Si se elige el cron del runtime, n8n no mantiene un segundo horario equivalente.
- Una comprobación sin novedades puede resolverse leyendo estado; no requiere llamar al modelo ni enviar mensajes.
- Una aprobación pendiente libera el trabajador para otros trabajos permitidos. El estado permanece guardado; no es una llamada al modelo esperando durante días.
- Consultar progreso desde una interfaz no cancela el trabajo. Un cambio de instrucciones se valida como evento nuevo.
- Pausar el objetivo bloquea nuevas acciones y seguimientos, además de la ejecución actual. Antes de cada efecto se comprueba pausa, permiso y vigencia de la aprobación.
- Si la escritura ya pudo ocurrir, conservar el efecto incierto y conciliarlo. Cancelar no significa deshacer el mundo externo.

**Por confirmar:** disponibilidad, recuperación tras caída, respaldo y límites de consumo. Un servicio accesible y un historial guardado no prueban alta disponibilidad. Fuente: [criterios de operación](../../../docs/04-automatizacion/criterios-de-viabilidad.md).

## Memoria que mejora sin cambiar reglas sola

**Inferido:** separar evidencia de la experiencia, propuesta de aprendizaje y memoria aprobada. Daniel puede corregir un caso sin que el sistema generalice automáticamente esa corrección a otro comercio, entidad o periodo.

Una consolidación puede proponer resúmenes y señalar conflictos; las reglas financieras, permisos y criterios de aceptación se modifican por su proceso de revisión. El conjunto reservado de evaluación no se incorpora a memoria mientras se mide. Respaldo: metodología, contrato T4 y revisión R06.

**Explícito en la plantilla:** su rutina nocturna consolida un buffer y no lee trazas ni modifica objetivos, según sus instrucciones. **Por confirmar:** que esa conducta se cumpla en ejecución. No confundir ese patrón con el conjunto completo de aprendizaje y evaluación descrito en el artículo.

## Opciones de implementación y recomendación

| Ruta | Qué aporta | Qué hay que operar o verificar | Etiqueta y fuente |
| --- | --- | --- | --- |
| Núcleo T4 y LangGraph local | Prueba controlada de memoria, interrupción y reanudación | Recepción de eventos y registro de trabajos limitados al ensayo; no disponibilidad continua | Inferido, contrato T4 |
| LangGraph sobre Agent Server | API, ejecuciones en segundo plano, cola, persistencia y programación | Entorno y licencia admitidos; autorización; base y transporte del despliegue elegido | Explícito en [Agent Server](https://docs.langchain.com/langsmith/agent-server); encaje Por confirmar |
| Managed Agents y plantilla adaptada | Harness Deep Agents y runtime integrados, con canales y otros servicios | Producto en beta; plan, datos, permisos, hooks privados y compatibilidad del SDK | Explícito en [Managed Agents](https://docs.langchain.com/langsmith/python/managed-agents-overview) y revisión del repositorio; encaje Por confirmar |

**Explícito:** Agent Server documenta PostgreSQL para recursos duraderos y Redis para señalización y transmisión; no son dos nombres intercambiables para la misma persistencia. Su configuración depende del despliegue. Fuente: documentación de Agent Server.

**Inferido — recomendación provisional:** conservar el núcleo de T4 y probar primero la continuidad de un objetivo con varios lotes. Evaluar Agent Server para una operación persistente supervisada. Adoptar el harness de la plantilla solo si sus capacidades adicionales justifican adaptar una aplicación general al alcance de T4. Ninguna ruta está aprobada.

**Explícito documental:** la [guía de acceso de Agent Server](https://docs.langchain.com/langsmith/auth) indica que el autoalojamiento requiere configurar autenticación y autorización; no se presume protección por defecto. **Inferido:** antes de exponer una interfaz hay que probar identidad, acceso a cada hilo y revocación.

**Por confirmar:** restricciones contractuales y de datos, presupuesto y ubicación de ejecución. El autoalojamiento de la plataforma completa LangSmith se documenta como opción Enterprise; no se infiere que equivalga a usar las bibliotecas abiertas. Fuente: [self-hosted](https://docs.langchain.com/langsmith/self-hosted).

## Ensayo mínimo de persistencia

Todos los casos son **Inferidos** desde el contrato y la nueva responsabilidad persistente:

1. Registrar el objetivo de prueba y un primer lote ficticio; producir una propuesta y quedar esperando revisión.
2. Cerrar la interfaz y detener el trabajador. Reiniciarlo y recuperar exactamente el lote y la revisión pendiente.
3. Recibir la misma decisión dos veces; aplicarla solo al artefacto y versión aprobados.
4. Modificar el libro o retirar el permiso durante la espera; rechazar la aprobación obsoleta.
5. Completar el lote e incorporar otro después; conservar el objetivo y solo las correcciones aprobadas pertinentes.
6. Pausar el objetivo y simular otro temporizador; no ejecutar ni recrear horarios silenciosamente.
7. Simular fallos de modelo, índice y navegador; conservar pendientes sin inventar avance.
8. Consultar desde otro cliente autorizado; mantener estado y controles sin reutilizar credenciales de otra persona.

**Por confirmar:** resultados de estas pruebas. No se ejecutaron ni se creó una rutina real. La revisión formal y el paso a diseño siguen los [criterios locales](../../../docs/04-automatizacion/criterios-de-viabilidad.md).

## Referencias y alcance

- [Revisión del repositorio clonado](../referencias/revision-persistent-agent.md): fuentes fijadas a una revisión.
- [Boceto del trabajador T4](boceto-propuesta-t4.md): el flujo anterior continúa como pieza interna.
- [Contrato de herramientas y pruebas](contrato-y-pruebas-t4.md): controles que la persistencia no sustituye.
- [Pendientes para documentación](../../pendientes-para-documentacion.md): propuestas que se revisarán para integrar; esta nota no modifica docs/.

Consulta de fuentes: 2026-12-11. La propuesta es una exploración documentada; no una decisión de desplegar, activar cuentas ni ejecutar código de la referencia.

## Detalle del harness y las tools

**Inferido — ampliación para revisión:** el [catálogo de tools y controles](harness-y-tools-t4.md) concreta un primer harness de análisis dentro del trabajador T4. El [mapa de documentación](../referencias/mapa-documentacion-langchain.md) compara esa opción con Deep Agents y el runtime administrado. Mantiene las restricciones de autonomía y las dependencias de esta nota; no cambia su estado de hipótesis.
