---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Herramientas y controles de ingeniería para la operación de T4

## Recomendación técnica

**Inferido — hipótesis para revisión:** conservar LangGraph y create_agent como núcleo; incorporar contratos tipados, cálculo determinista y persistencia duradera. Las tools financieras son funciones propias que debemos implementar y probar. Las bibliotecas y plataformas facilitan su ejecución; no contienen las reglas de Daniel ni conceden permisos. Fuentes: R1–R4 y O1–O6 del [registro del proyecto](fuentes-y-trazabilidad.md).

**Inferido:** primer ensayo con Python, Pydantic, csv, Decimal, SQLite y un adaptador de copia del Excel si el libro es compatible. La skill es de solo lectura. La activación es manual durante el ensayo; n8n y PostgreSQL se evalúan para operación. FastAPI es una opción de interfaz si el servicio independiente la necesita. El recálculo del Excel permanece como condición técnica abierta. Fuentes: R1–R5 y H1–H10, abajo.

**Por confirmar:** versiones instaladas, rendimiento, permisos, compatibilidad del libro y aceptación. Una capacidad documentada no demuestra integración viable con la empresa.

## Matriz de implementación y selección

Todas las aplicaciones y criterios de la tabla son **Inferidos**. El estado propuesto no equivale a aprobación ni a prueba superada.

| Responsabilidad | Mecanismo requerido | Herramienta y estado propuesto | Evidencia para aceptarla | Respaldo |
| --- | --- | --- | --- | --- |
| Obtener movimientos | Adaptador de lectura con origen y corte declarados | Módulo/MCP o exportación autorizada como primera vía; contrato Por confirmar | Acceso de consulta y comparación con el archivo fuente; definir si hace falta extracto oficial | D3, D9; R4 |
| Activar trabajos | Un único dueño del horario; registrar y deduplicar eventos | Ensayo manual; n8n Schedule Trigger o programador del runtime, condicionados | Zona horaria explícita, caída y recuperación de activaciones; mismo evento no duplica efecto | R2; H4 |
| Recibir y consultar | Contrato de servicio, identidad confiable y respuesta tipada | Funciones Python; FastAPI opcional al exponer HTTP | Rechazar esquema y ámbito inválidos; separar recepción de ejecución duradera | H1, H5; R4 |
| Conducir | Estado explícito, interrupción y reanudación | LangGraph recomendado | Recuperar lote y condición pendiente tras reiniciar el proceso | O4–O6; R2 |
| Elegir modelo | Tool calling, salida estructurada y política de datos compatibles | Modelo y versión Por confirmar; sin selección comercial en esta entrega | Evaluación reservada, límites y tratamiento de datos aceptados antes de usar información real | R1; D9 P-03 |
| Analizar evidencia | Tools de consulta permitidas, límites y skill versionada | create_agent y SkillsMiddleware recomendados a probar | Inventario efectivo de tools; abstención ante falta de evidencia; límites sin falso éxito | O1–O3; R1, R3 |
| Normalizar y calcular | Parser declarado, validación y aritmética con política de redondeo | csv, Pydantic y Decimal como base propuesta | Rechazar esquema desconocido y valores inválidos; conciliación reproducible con casos reservados | H1–H2, H10; D2 |
| Autorizar ejecución | Política vigente y revocable comprobada por el servicio | Código de aplicación por construir; no se añade otro motor de políticas inicialmente | Caso elegible se ejecuta; fuera de alcance o revocado no produce efecto desde ningún cliente | D2; R3–R4 |
| Conservar estado | Transacciones y registros separados de checkpoints y memoria | SQLite en ensayo; PostgreSQL y Store duradero condicionados para operación | Restauración, aislamiento, eventos repetidos y concurrencia; nunca una aprobación solo en el chat | H3, H9; O4–O5 |
| Navegar y descargar | Orígenes permitidos, sesión aislada y recorrido programado | Playwright por etapa; MCP de navegador opcional | Descarga verificada; acceso pendiente o cambio de página detiene la ruta | O7; D1, D5; R5 |
| Preparar el Excel | Copia aislada, control de cambios y preservación de estructura | openpyxl candidato si el formato lo permite; motor de recálculo Por confirmar | Probar fórmulas, referencias y resultados con el libro representativo | H6–H7; D3 E-5; R4 |
| Publicar | Permiso escritor mínimo, exclusión del destino, verificación y conciliación | Publicador propio; escritura ERP condicionada a su contrato | Conflicto bloqueado; caída después de escribir no duplica la publicación | H3; R4; D3 P-29 |
| Recuperar memoria | Contexto aprobado con ámbito, fuente y vigencia | Lectura exacta y Store; Pinecone condicionado a una mejora medida | Aislamiento entre titulares, revocación y evidencia válida; memoria no cambia políticas | O5, O8; R4 |
| Observar operación | Eventos depurados, correlación y alertas de pendientes | Registro estructurado local; OpenTelemetry candidato; Grafana/LangSmith condicionados | Reconstruir qué ocurrió sin secretos ni razonamiento interno; probar alerta y recuperación | H8; R3, R5 |

## Contratos de las tools de negocio

Los nombres son **Inferidos**, conceptuales; no se afirma que existan en el código. El contexto del servicio fija identidad, organización, lote y versiones. Las entradas expuestas al modelo no contienen credenciales ni autoridad. Fuentes: R3–R4.

| Capacidad | Implementación candidata | Contrato y resultado exigido | Quién puede invocarla |
| --- | --- | --- | --- |
| obtener_movimientos | Adaptador ERP/MCP, exportación o Playwright autorizado | Referencia al origen admitido → entrada aislada, manifiesto y procedencia | Flujo programado con permiso lector |
| normalizar | csv y modelos Pydantic | Referencia al archivo y esquema → filas válidas y rechazos; sin adivinar columnas | Flujo; mismo servicio validado si se expone |
| categorizar | Funciones Python y reglas versionadas | Lote y versión → categoría sustentada o pendiente; Decimal para cálculos | Flujo; no interpretación libre de cifras |
| consultar_evidencia | Consultas acotadas al historial, Store o retriever | Caso autorizado → evidencia con fuente, vigencia y conflictos | Modelo con tools seleccionadas |
| evaluar_elegibilidad | Control determinista de política | Caso, versiones y contexto confiable → permitir, revisar o denegar, con motivos | Flujo y publicador; no decisión de autoridad del modelo |
| registrar | Adaptador de copia o futuro ERP | Efecto permitido y versión esperada → resultado comprobado o efecto incierto | Solo publicador autorizado |
| verificar_y_reportar | Lectura posterior y resumen estructurado; redacción opcional del modelo | Resultado observado → evidencia de publicación y estado de entrega separados | Flujo; entrega a destino interno autorizado |

**Inferido:** las tres capacidades principales siguen siendo normalizar, categorizar y registrar. Los contratos auxiliares hacen comprobables acceso, elegibilidad y evidencia; no obligan a desplegar un servicio o agente por fila. Respaldo: D1 y R1–R4.

## Controles que siguen siendo trabajo propio

**Inferido:** cada ejecución conserva un manifiesto que vincula entrada y corte, esquema, reglas, política, skill, configuración del modelo, memoria consultada, destino y resultado. Cambiar una versión relevante obliga a revisar su vigencia antes del efecto; no se reutiliza una autorización por copiar texto al prompt. Respaldo: R2–R4.

**Inferido:** la publicación necesita exclusión por destino y verificación de versión durante el efecto. Un bloqueo SQL entre trabajadores cooperantes no bloquea a una persona que edite el Excel por otra vía. Hay que definir una ventana de escritura exclusiva o un mecanismo de control de versiones del almacenamiento. Si eso no se puede demostrar, se conserva la copia y se deriva a revisión. Fuente: H3 y R4; solución del entorno Por confirmar.

**Inferido:** el diario de aplicación distingue intento, efecto incierto y confirmación. Una transacción de SQLite/PostgreSQL no convierte el Excel o el ERP en la misma transacción. No se mantiene un bloqueo de base de datos esperando aprobación humana. Fuentes: H3, H9 y R4.

**Inferido:** separar identidad lectora, identidad del publicador y autoridad que aprueba la política. Usar el gestor de secretos y autenticación que autorice la empresa; producto y configuración Por confirmar. La autorización se comprueba dentro del servicio, aunque una llamada llegue desde n8n, MCP u otro cliente. Fuentes: D1–D3, R3–R4.

## Límites documentados que afectan a la elección

- **Explícito:** Pydantic valida tipos y restricciones y puede realizar conversiones. **Inferido:** configurar validación explícita y modo estricto donde corresponda; un objeto válido no demuestra que el dato sea verdadero. Fuente: H1.
- **Explícito:** csv normalmente entrega campos de texto; Decimal permite control de precisión y redondeo. **Inferido:** construir valores desde representación decimal validada, sin una conversión intermedia a float; definir moneda, escala y redondeo con el negocio. Fuentes: H2, H10.
- **Explícito:** openpyxl no evalúa fórmulas. **Por confirmar:** motor y compatibilidad del recálculo del libro real. Fuente: H6.
- **Explícito:** workbookApplication calculate de Microsoft Graph admite permisos delegados de cuenta laboral o educativa y no admite permisos de aplicación. **Inferido:** no seleccionarlo como solución ya resuelta de recálculo con identidad de servicio; evaluar el caso autorizado o un motor compatible cuando se conozca el libro. Fuente: H7.
- **Explícito:** los advisory locks de PostgreSQL dependen del uso correcto por la aplicación. **Inferido:** no presentarlos como protección universal del archivo. Fuente: H3.
- **Explícito:** Schedule Trigger de n8n depende de la zona horaria y de publicar el flujo. **Inferido:** configurar y probar el entorno operativo sin activar horarios reales en este ensayo. Fuente: H4.

## Criterios para resolver con Fabián

| Decisión pendiente | Evidencia que falta | Consecuencia |
| --- | --- | --- |
| Entrada principal y equivalencia | Acceso de consulta, operaciones MCP, corte y necesidad del extracto oficial | Elegir adaptador sin duplicar la plataforma |
| Compatibilidad del libro y recálculo | Estructura, fórmulas, dependencias y motor autorizado | Aceptar publicación automática o mantener revisión |
| Identidades y políticas | Quién autoriza, qué operaciones y qué credencial escritora se permite | Delimitar la ejecución automática |
| Servicio y operación | Infraestructura, supervisor del proceso, responsable, respaldo y restauración | Elegir interfaz, persistencia y activador |
| Memoria y proveedores externos | Ámbitos, retención y tratamiento de datos | Mantener consulta local o habilitar Store/RAG/trazas |

Todas son **Por confirmar** y remiten a D3 E-1–E-14, D9 P-03/P-05/P-29/P-30/P-33 y D7. No se crea un registro oficial paralelo.

**Inferido:** cada componente se conserva solo si supera su prueba y tiene responsable de mantenimiento. Recepción HTTP, activación, conducción, RAG, diario de efectos y conciliación son responsabilidades distintas que se verifican por separado. Respaldo: responsabilidades de esta propuesta y R1–R5.

## Fuentes oficiales adicionales

Consulta: **2026-12-11**. Capacidades documentadas Explícitas; aplicación a T4 Inferida; comportamiento instalado y aceptación Por confirmar.

| ID | Fuente | Qué se comprobó |
| --- | --- | --- |
| H1 | [Pydantic models](https://pydantic.dev/docs/validation/latest/concepts/models/) | Tipos, restricciones y conversiones |
| H2 | [Python Decimal](https://docs.python.org/3/library/decimal.html) | Precisión y redondeo decimal |
| H3 | [PostgreSQL explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html) | Bloqueos y límites de cooperación |
| H4 | [n8n Schedule Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/) | Programación y zona horaria |
| H5 | [FastAPI features](https://fastapi.tiangolo.com/features/) | Contratos HTTP, OpenAPI y modelos |
| H6 | [openpyxl formulae](https://openpyxl.readthedocs.io/en/stable/simple_formulae.html) | Ausencia de evaluación de fórmulas |
| H7 | [Microsoft Graph calculate](https://learn.microsoft.com/en-us/graph/api/workbookapplication-calculate?view=graph-rest-1.0) | Recálculo y permisos admitidos |
| H8 | [OpenTelemetry Python](https://opentelemetry.io/docs/languages/python/) | Instrumentación y señales |
| H9 | [SQLite isolation](https://www.sqlite.org/isolation.html) | Transacciones y un escritor a la vez |
| H10 | [Python csv](https://docs.python.org/3/library/csv.html) | Lectura tabular y campos de texto |

**Estado:** investigación de ingeniería para revisión. No se instalaron estas herramientas, no se ejecutó el agente y no se habilitaron credenciales ni destinos.
