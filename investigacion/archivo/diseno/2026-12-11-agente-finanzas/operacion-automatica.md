---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Diseño de operación automática de T4

> **Vigencia (2026-12-23).** Respaldo. T4 está en pausa. Operar sin aprobar cada lote está sin decidir (contradicción 5 de la [alineación por proceso](../../../../docs/04-automatizacion/alineacion-por-proceso.md)).

**Explícito — objetivo solicitado:** Natalia pide que el proceso habitual ocurra automáticamente, sin iniciar cada ejecución ni aprobar manualmente cada lote. Fuente: instrucción de Natalia del 2026-12-11 sobre la imagen de arquitectura.

**Inferido — ajuste de diseño para revisión:** el agente obtiene, procesa, registra e informa automáticamente los casos cubiertos por una política previamente autorizada; conserva y deriva las excepciones. El piloto supervisado sigue siendo la forma inicial de comprobar el proceso. Las notas anteriores que exigen aprobación de cada lote describen ese piloto; no sustituyen este objetivo. Fuentes: D1–D4 y R1–R4 del [registro](fuentes-y-trazabilidad.md).

![Operación automática propuesta](diagramas/operacion-automatica.svg)

[Diagrama editable](diagramas/operacion-automatica.mmd) · [Piloto supervisado](primer-ensayo.md)

## Herramientas para implementar esta lógica

**Inferido — propuesta técnica:** separar las plataformas del núcleo, las tools de negocio que debemos construir y los controles obligatorios. La [matriz de herramientas y controles](herramientas-y-controles.md) detalla mecanismo, criterio de selección, evidencia pendiente y fuentes H1–H10. Recomendado significa candidato del diseño, no componente instalado.

| Responsabilidad | Herramienta viable o posible | Aplicación y límite | Estado y respaldo |
| --- | --- | --- | --- |
| Conductor y harness | LangGraph, create_agent y SkillsMiddleware | Estado, selección acotada de tools y procedimiento versionado; modelo/proveedor por evaluar | Inferido: núcleo recomendado; R1–R3, O1–O6 |
| Entrada | Lectura del módulo/MCP o exportación; Playwright cuando corresponda | Priorizar el acceso existente; navegador con recorrido y permisos delimitados | Inferido: contrato condicionado; D9, O7 |
| Contratos y cálculo | Python csv, Pydantic y Decimal | Esquemas explícitos, reglas propias y conciliaciones reproducibles; tipos válidos no garantizan datos correctos | Inferido: base propuesta; H1–H2, H10 |
| Estado y memoria | SQLite para ensayo; PostgreSQL y Store para evaluar operación | Separar trabajos, checkpoints, diario de efectos y memoria revisada | Inferido: backend operativo condicionado; O4–O5, H3, H9 |
| Copia y publicación | openpyxl si el libro es compatible; motor de recálculo por definir | Publicador propio con comprobación de política, versión, exclusión y efecto; openpyxl no recalcula | Inferido: condicionado al Excel; H6–H7, R4 |
| Autorización y secretos | Control determinista de aplicación y gestor corporativo autorizado | Identidad lectora separada del escritor; la autoridad no proviene del modelo | Inferido: desarrollo propio y producto por confirmar; D1–D3, R3–R4 |
| Operación automática | n8n o activador del runtime; FastAPI si hace falta HTTP | Un dueño del horario; recepción y consulta separadas de ejecución duradera | Inferido: opcionales tras el núcleo; H4–H5 |
| Contexto y observación | Consulta exacta y registros locales; Pinecone, OpenTelemetry, Grafana o LangSmith según necesidad | RAG solo con mejora medida; trazas/exportaciones sujetas a política de datos | Inferido: ampliaciones condicionadas; O8, H8, R5 |

**Por confirmar — bloqueos concretos:** acceso y contrato del módulo/MCP, estructura y recálculo del Excel, permisos del publicador, modelo autorizado y responsable operativo. Cada condición requiere evidencia antes de publicar en un destino real. Fuentes: D3, D7, D9 y criterios de la matriz.

## Cómo cambia el recorrido

| Tramo | Operación objetivo | Cuándo interviene una persona | Etiqueta y respaldo |
| --- | --- | --- | --- |
| Activación | Un horario o evento inicia el trabajo autorizado | Cambio de alcance o pausa | Inferido, R2 |
| Obtención | Lectura del módulo/MCP o exportación permitida; navegador donde corresponda | Acceso faltante, MFA o página cambiada | Inferido, D1, D9, R5 |
| Análisis | Código aplica reglas y concilia; el agente consulta evidencia y explica | Dato nuevo, conflicto o falta de respaldo | Inferido, D2, D4, R3–R4 |
| Decisión | Un control de código verifica que el caso está cubierto por la política | Caso fuera de política o control incumplido | Inferido, D2, R4 |
| Registro | Identidad escritora acotada publica automáticamente la salida permitida | Efecto incierto o integridad no demostrada | Inferido, R4 |
| Informe | Se prepara y deposita automáticamente en un destino interno autorizado | Entrega fallida o envío externo que requiere aprobación | Inferido, R3–R4, D2 |
| Continuidad | Guarda el resultado y espera el próximo evento sin perder pendientes | Incidente, revocación o cambio de política | Inferido, R2, O4–O6 |

**Inferido:** Daniel pasa de aprobar cada caso habitual a revisar excepciones y resultados. El porcentaje de casos que podrá procesarse sin intervención es **Por confirmar** con datos y evaluación; no se fija una promesa de automatización total.

## Qué sustituye la aprobación por lote

**Inferido:** una política versionada, vigente y revocable delimita tarea, tipos de caso, entidad/cuenta, origen, destino, operaciones, campos, límites y versiones admitidas. Es autoridad del servicio, no una instrucción que el modelo pueda ampliar. Su aprobación y sus responsables se acuerdan en el diseño; esta entrega no concede permisos reales. Fuente: D2, autonomía y control de datos; R4.

**Inferido:** ejecutar automáticamente exige todas estas condiciones, no solo una puntuación del modelo:

- Datos reconocidos y reglas aplicables sin ambigüedad.
- Corte, identidad de movimientos y duplicados resueltos.
- Conciliaciones y validaciones del libro satisfactorias, incluido el recálculo requerido.
- Política, permisos, versiones y objetivo activo comprobados inmediatamente antes del efecto.
- Exclusión por libro y comprobación de su versión durante publicación.
- Registro de efectos, verificación del resultado y recuperación sin repetición ciega.

Respaldo: D2–D4 y R4. Si una condición no se demuestra, ese trabajo conserva su estado y requiere resolución. Casos independientes solo avanzan por separado si el contrato permite esa unidad de publicación; si la excepción afecta la conciliación del conjunto, se detiene el conjunto.

## Accesos, memoria y casos excepcionales

**Inferido — ajuste explícito de D1:** una identidad lectora no basta para registrar automáticamente. Hace falta una capacidad escritora distinta, de alcance mínimo, llamada únicamente por el servicio de publicación tras verificar la política. El navegador y el futuro lector de correo no la heredan. Acceso y credenciales concretos: **Por confirmar** con los responsables.

**Inferido:** una corrección revisada se conserva con su alcance y procedencia. El agente no convierte esa corrección en regla general ni en ampliación de su política. Checkpoints, diario de efectos y memoria revisada siguen separados. Fuentes: [memoria y continuidad](memoria-y-continuidad.md), R2–R4 y O4–O6.

**Inferido:** sesión vencida que requiere al titular, MFA, formato desconocido, regla ambigua, efecto incierto o validación fallida son excepciones. Se guarda evidencia y siguiente condición; no se eluden controles ni se marca éxito para cerrar el trabajo. Fuentes: D1, R4–R5.

## Cómo llegar al modo automático

**Inferido:** validar reglas y casos; medir en modo sombra; operar con revisión del lote; habilitar ejecución por tipos de caso que superen criterios fijados antes; ampliar únicamente con evidencia. Un cambio de modelo, instrucciones, tools, fuente o un incidente provoca degradación del alcance afectado según la política. Fuente: D2, autonomía.

**Inferido — pruebas adicionales:** un caso elegible termina sin aprobación individual; una excepción no escribe; una política revocada bloquea; cambios de versión invalidan autorización; reinicio y concurrencia no duplican; los pendientes sobreviven; la entrega y la publicación se confirman por separado. Respaldo: R4 y [plan](plan-de-validacion.md). Resultados **Por confirmar**.

**Explícito documental:** la metodología reserva aprobación para pagos, envíos externos y alta de programas de fidelidad. **Inferido:** el objetivo automático de T4 se centra en lectura, tratamiento y registro permitido; esas otras acciones requieren su propio alcance. Fuente: D2.

**Estado:** objetivo y propuesta documental. No se activaron horarios, cuentas, escrituras ni comunicaciones reales. Las propuestas se remiten a [pendientes para documentación](../../../pendientes-para-documentacion.md), sin modificar docs/.
