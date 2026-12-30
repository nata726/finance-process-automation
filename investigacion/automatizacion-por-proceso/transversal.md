---
tipo: investigacion
estado: borrador — insumo, no decisión
fecha: 2026-12-23
proceso: transversal
vigencia: vigente
---

# Piezas transversales: orquestación, aprobación por lotes y conectores

Verificado el 2026-12-23 por una segunda revisión independiente: 86 afirmaciones revisadas, 73 confirmadas, 12 corregidas y 1 sin respaldo; el detalle está en verificacion.md.

**Alcance.** Este documento compara opciones frente a lo que ya existe en el laboratorio. No decide la arquitectura. Cada afirmación lleva una etiqueta:

- **Explícito:** lo dice la fuente citada.
- **Inferido:** es una deducción a partir de las fuentes.
- **Por confirmar:** no hay fuente o hay que probarlo.

**Cómo se citan las fuentes:**

- `[Fn]` remite a una fuente externa oficial de la lista final. Todas se consultaron el 2026-12-23.
- `[In]` remite a un documento del repositorio, leído en modo de solo lectura.
- **[P-03]** marca lo que depende de que la empresa autorice el uso de servicios externos.

**Regla del proyecto que enmarca todo:**

- nada se escribe en QuickBooks, en el ERP ni en los libros sin un lote aprobado por una persona;
- «no automatizar» y «automatizar una parte» son resultados válidos [I1][I2].

## En cinco líneas

1. **La pausa con aprobación ya se probó:** pasó con LangGraph y SQLite. La lección que vale para cualquier herramienta es que el destino debe registrar qué lote recibió y con qué huella, porque el estado guardado y el destino no forman una sola transacción [I3][I4]. — Explícito
2. **Las tres opciones pueden pausar un lote hasta que una persona lo apruebe:** n8n, LangGraph y una hoja con Apps Script. Ninguna evita por sí sola la doble escritura. Eso depende de una clave de idempotencia o de un registro en el destino, como el `requestid` de QuickBooks [F1][F14][F20][F32]. — Inferido
3. **La programación semanal existe en las tres:** n8n, el servidor de agentes y Apps Script. La diferencia está en dónde quedan los datos: nube del proveedor, servidor propio o equipo de una persona. Las nubes externas dependen de la autorización P-03 [F7][F17][F20][F18]. — Inferido
4. **Los conectores admiten lectura acotada, salvo la API contable de QuickBooks:**
   - en Google, Gmail, AWS, Azure y Microsoft Graph, por alcances o roles;
   - en QuickBooks, la API contable no tiene un alcance de solo lectura, y el MCP oficial, que sí lo tiene, está en beta y admite hasta cinco compañías por espacio de trabajo [F25][F27][F31][F33][F50]. — Explícito e Inferido
5. **El navegador con la persona presente es viable, con límites:** la persona entra y el programa lee. Nunca se elude un captcha. Las sesiones guardadas equivalen a credenciales, y Chrome ya no permite automatizar el perfil principal [F40][F41][F42][I7]. — Explícito

## (a) Aprobación humana por lotes

### Lo que el laboratorio ya probó

- **Pausa y reanudación (LangGraph, SQLite, modo `durability="sync"`):** 24 de 24 comprobaciones pasan en dos corridas [I4]. — Explícito. El lote:
  - espera la aprobación;
  - sobrevive a un corte del proceso;
  - no se escribe si se rechaza;
  - no se duplica si la aprobación se repite;
  - deja de estar aprobado si cambia.
- **Hallazgos para cualquier diseño** [I3][I4]. — Explícito
  - El destino registra el lote y su huella.
  - Comprobar la aprobación y escribir van en el mismo paso.
  - Una respuesta que llega sin una pausa pendiente se rechaza.
- **Lo que esa prueba no cubre** [I4]. — Explícito
  - quién aprueba ni por qué canal;
  - retirar una aprobación;
  - dos procesos a la vez;
  - pausas de días;
  - otro almacenamiento distinto de SQLite.
- **El montaje con n8n** [I5]. — Explícito
  - Aprobación por correo, con una espera de 48 horas: sin respuesta, cuenta como rechazo.
  - Una tabla de datos («entradas-vistas») evita procesar dos veces la misma entrada.
  - **Cualquiera que tenga el enlace del correo puede aprobar,** porque n8n no pide iniciar sesión.

### n8n

**Nodo Wait** [F1]. — Explícito

- Reanuda de cuatro formas:
  - tras un intervalo;
  - a una hora fija;
  - al recibir una llamada a su URL de reanudación;
  - al enviarse un formulario.
- La URL de reanudación es única por ejecución.
- Cuando el flujo se pausa, n8n guarda los datos de la ejecución en la base. La única excepción son las esperas por tiempo de menos de 65 segundos. Una espera por llamada a la URL o por formulario, como la de una aprobación, siempre se guarda [F1]. — Explícito
- Admite un tiempo máximo de espera.
- La llamada de reanudación puede exigir autenticación básica, por cabecera o JWT, o ninguna.

**Qué pasa si n8n se reinicia durante una espera:**

- esa página no lo documenta [F1]. — Por confirmar
- Que los datos queden en la base sugiere que la espera sobrevive al reinicio. — Inferido

**Gmail, «Send a message and wait for approval»** [F3]. — Explícito

- Ofrece «solo aprobar» o «aprobar y rechazar».
- Para aprobaciones complejas, la documentación sugiere usar el nodo Wait.
- No documenta cómo se protege el enlace. — Por confirmar
- En el laboratorio, el enlace no exige sesión [I5]. — Explícito

**Slack, «Send and Wait for Response», tipo Approval** [F2]. — Explícito

- Muestra botones dentro de Slack.
- Puede restringir quién aprueba («Restrict Who Can Approve»).
- Registra quién respondió: identificador, nombre y correo.
- Si la lista de aprobadores queda vacía, responde cualquiera que vea el mensaje.
- **Requisitos:**
  - una instancia accesible por HTTPS público;
  - «Interactivity» activada en la aplicación de Slack;
  - el secreto de firma en la credencial;
  - una aplicación de Slack por cada instancia de n8n.

**Revisión humana de herramientas del agente** [F4]. — Explícito

- El flujo se pausa antes de que el agente de IA use una herramienta marcada. La persona aprueba o rechaza desde Slack, Gmail, Teams, Telegram u otros canales.
- n8n no verifica versiones de política ni condiciones: o revisa la persona, o la herramienta trae sus propias comprobaciones.
- Encaja con «el agente propone, la persona aprueba» si la herramienta que escribe vuelve a comparar la huella del lote, como hizo el laboratorio [I4]. — Inferido

**Formularios (Form)** [F5]. — Explícito

- Permite formularios de varios pasos.
- Exige empezar el flujo con un Form Trigger.
- La página no documenta el control de acceso. — Por confirmar

**Errores y reintentos** [F6]. — Explícito

- El flujo de error empieza con un Error Trigger.
- El campo `retryOf` aparece cuando la ejecución es un reintento.
- La página oficial de «Retry On Fail» por nodo no se ubicó. — Por confirmar
- Que un reintento repita efectos externos se apoya solo en la comunidad, no en la documentación. — Por confirmar

**Varios ítems hacia un nodo de «send and wait»:** según una fuente de terceros, solo se registraría la primera respuesta. — Por confirmar. Agrupar el lote en un solo mensaje evita la duda. — Inferido

### LangGraph

**Interrupciones** [F14]. — Explícito

- `interrupt()` pausa el grafo, guarda el estado y devuelve una carga al que llamó.
- Se reanuda con `Command(resume=...)` y el **mismo** `thread_id`.
- La documentación recomienda un guardado durable en producción.

**Al reanudar, el nodo vuelve a ejecutarse desde su inicio** [F14]. — Explícito

- Lo que haya antes de la interrupción debe ser idempotente.
- Los efectos van después de la interrupción o en otro nodo.

**Aprobación fuera del grafo** [F14]. — Explícito. La documentación dice tres cosas:

- el valor de reanudación es un acuse, no la decisión misma;
- si la solicitud cambia, se envía un trabajo nuevo, no se reescribe el original;
- después de una pausa larga, se vuelve a leer el estado externo antes de escribir.

Coincide con la triple comparación de huellas del laboratorio [I4]. — Inferido

**Modos de guardado** [F15]. — Explícito

| Modo | Qué hace | Riesgo que documenta la fuente |
|---|---|---|
| `exit` | Guarda solo al terminar | Si el proceso se cae, se pierde lo intermedio |
| `async` | Guarda mientras corre el paso siguiente | Un riesgo pequeño de perder el último guardado si el proceso se cae |
| `sync` | Guarda antes de pasar al paso siguiente | La mayor durabilidad, a cambio de algo de rendimiento |

Un hilo nuevo que se cae antes de su primer guardado queda como si nunca se hubiera iniciado [F15]. — Explícito

**Escrituras pendientes** [F15]. — Explícito

- Los nodos que terminaron bien en un superpaso no se repiten al reanudar.
- **Guardado del estado:**
  - SQLite sirve para experimentar y para flujos locales;
  - PostgreSQL, MongoDB o Azure Cosmos DB sirven para producción.
- El estado guardado se puede cifrar con un serializador cifrado, cuya clave va en una variable de entorno.

**En el servidor de agentes (Agent Server)** [F17]. — Explícito

- Las corridas programadas usan por defecto `durability: async`.
- Existe `multitask_strategy`, con los valores reject, rollback, interrupt y enqueue; el defecto es enqueue.

**Qué implica para llevar el laboratorio al servidor** — Inferido

- Hay que fijar `sync` de forma explícita para conservar lo probado [I4].
- `multitask_strategy` ataca el caso «dos procesos a la vez», que la prueba no cubrió.

### Opciones simples: una hoja de aprobación con Google Apps Script

**Disparadores instalables** [F20]. — Explícito

- Hay disparadores por edición de celda y por horario.
- Corren con la cuenta de **quien los creó**.
- No se activan con usuarios de solo lectura.
- Si fallan, avisan por correo a quien los creó y quedan en el registro de ejecuciones.

**Las ejecuciones de scripts y las llamadas por API no disparan disparadores** [F20]. — Explícito

- Lo que escribe la automatización en la hoja no se dispara a sí mismo.
- La aprobación tiene que ser una edición humana.

— Inferido

**LockService** [F22]. — Explícito

- Ofrece bloqueos por script, por documento y por usuario.
- Un bloqueo por documento alrededor de «leer filas aprobadas, escribir y marcar como escrito» evita corridas simultáneas. — Inferido

**Límites** [F21]. — Explícito

- seis minutos por ejecución;
- un tiempo diario total de disparadores, según el tipo de cuenta;
- 20 disparadores por usuario y por script.

**Aplicación web** [F23]. — Explícito

- Corre como el dueño o como el usuario que la abre.
- Las opciones de acceso no están en esa página. — Por confirmar

**Patrón posible** — Inferido

- **Columnas:** lote, huella, «aprobado por» y fecha.
- **Pasos:**
  1. la persona marca «aprobado»;
  2. un disparador por horario lee lo aprobado;
  3. el disparador compara la huella;
  4. escribe;
  5. anota el lote como escrito.
- Proteger rangos de la hoja no se investigó. — Por confirmar

**Ventaja y límite:**

- usa Drive y Excel/Sheets, que el proceso ya usa;
- no tiene puntos de control de ejecución;
- depende de la cuenta de una persona, lo que choca con el criterio 6 [I2].

— Inferido

### Garantías ante cortes y reintentos

| Opción | Qué sobrevive a un corte | Qué no garantiza | Etiqueta y fuente |
|---|---|---|---|
| n8n, nodo Wait | Los datos de la ejecución en espera: siempre en las esperas por llamada o por formulario; en las esperas por tiempo, solo si duran 65 segundos o más | La reanudación tras un reinicio no está documentada. Un reintento crea otra ejecución, que puede repetir efectos | Explícito [F1][F6]; lo segundo, Por confirmar |
| LangGraph | El estado, guardado antes de cada paso en modo `sync`. Las escrituras de los nodos que terminaron bien | El estado y el destino no forman una sola transacción. El nodo con la pausa repite su inicio | Explícito [F14][F15][I4] |
| Hoja con Apps Script | Lo escrito en la hoja | No hay punto de control. Una ejecución cortada a los seis minutos puede quedar a medias | Inferido [F21] |

### Cómo evitar escribir dos veces

1. **Identificar el lote.** Cada lote lleva un identificador estable y la huella de su contenido. La aprobación queda atada a esa huella [I4]. — Explícito (laboratorio)
2. **Registrar el lote en el destino.** El destino guarda qué lote recibió: una tabla de control o una columna «lote» en la hoja. Se consulta antes de escribir [I4]. — Explícito (laboratorio)
3. **En QuickBooks** [F32]:
   - Usar `requestid` en toda escritura. Debe ser único por compañía (realm) y tiene un máximo de 50 caracteres, o de 36 en lotes. Si la escritura se reenvía con el mismo `requestid`, el servicio devuelve la respuesta original y no la repite. — Explícito
   - `DocNumber` no es una clave de idempotencia. Antes de reintentar una creación, se consulta si ya existe. — Explícito
   - En las actualizaciones, `SyncToken` funciona como bloqueo optimista: un valor desactualizado devuelve un error de objeto obsoleto [F35]. — Inferido. La fuente es un hilo de 2017 del foro de la comunidad de desarrolladores, no documentación de referencia. Conviene citar la referencia de la API sobre `SyncToken`
4. **En una API propia** (el servicio o el ERP), se puede usar la cabecera `Idempotency-Key`. Es un borrador de la IETF, todavía no es RFC [F53]. — Explícito sobre su estado; Inferido sobre su uso aquí
5. **Comprobar la aprobación y escribir en un mismo paso.** Una respuesta sin una pausa pendiente se rechaza [I4]. — Explícito (laboratorio)

## (b) Programación semanal y avisos

### Cron en n8n

**Schedule Trigger** [F7]. — Explícito

- Acepta intervalos y expresiones cron, con un campo opcional de segundos.
- **Zona horaria:** usa la del flujo; si no hay, la de la instancia.
  - En una instancia propia, el valor por defecto es America/New_York.
  - En la nube, n8n intenta detectar la zona de quien es dueño de la cuenta y, si no puede, usa GMT.
- El flujo tiene que estar publicado.
- La versión 1.4 permite decidir qué hacer con las ejecuciones perdidas, con el programador durable (activo por defecto desde n8n 2.45.0).

**En el laboratorio** [I5]. — Explícito

- Hay un solo disparador, cada 15 minutos.
- La ejecución programada usa la versión publicada del flujo: cada cambio hay que volver a publicarlo.

«Lunes a primera hora» se resuelve con un cron y la zona horaria del flujo fijada de forma explícita. — Inferido

### Servidor de agentes o servidor propio

**Cron del servidor de agentes** [F16][F17]. — Explícito

- Corre sobre un hilo o sobre hilos nuevos.
- Toma el horario en formato cron.
- La zona horaria es IANA y, por defecto, UTC.
- Tiene fecha de fin.
- Al terminar, puede borrar o conservar el hilo (`on_run_completed`).
- Al crearlo con un identificador fijo, `if_exists` evita duplicarlo.
- La documentación pide borrar los cron que ya no se usan, porque generan llamadas al modelo.

**Dónde se aloja** [F18]. — Explícito

| Opción | Qué es |
|---|---|
| Nube gestionada por el proveedor | En AWS, Azure o GCP. Requiere un plan de pago |
| Instancia propia con plano de control | Plan empresarial |
| Híbrido | El plano de datos queda en la infraestructura propia; las trazas van a la nube del proveedor o a una instancia propia |
| Servidor independiente | Docker, Compose o Kubernetes, con PostgreSQL, Redis y licencia propios. Sin plano de control. Las trazas son opcionales |

El servidor independiente no debe correr en entornos sin servidor, porque escalar a cero puede perder tareas [F19]. — Explícito

**El laboratorio hoy** [I6]. — Explícito

- Usa `langgraph dev` en local.
- Tiene un supervisor como tarea del Mac (launchd).

**Otras alternativas:**

- La biblioteca de LangGraph con un programador del sistema y guardado en PostgreSQL, sin servidor de agentes. — Inferido; las condiciones de licencia, Por confirmar
- En AWS, EventBridge Scheduler, según el documento interno sobre AgentCore [I8]. — Inferido en ese documento

### Disparadores de Apps Script

Por horario [F20]. — Explícito

- Corren desde cada minuto hasta una vez al mes, en la zona horaria del script.
- La hora de inicio se aleatoriza dentro de una ventana: un disparador de las 9 puede correr entre las 9 y las 10.

Sirve para «lunes a primera hora» si una ventana de una hora es aceptable. — Inferido

### Dónde corre y qué implica para los datos de la empresa

| Lugar | Ejemplos | Datos y residencia | Retención | Autorización |
|---|---|---|---|---|
| **Nube del proveedor de orquestación** | n8n Cloud; nube gestionada del servidor de agentes | **n8n Cloud:** la lista de subencargados nombra a Microsoft Azure, en la UE, como proveedor de nube [F10] — Inferido que ahí corre; la región exacta de cada instancia, Por confirmar. La telemetría no se puede apagar [F8]. — Explícito | El historial de ejecuciones se poda según el plan, de 7 a 30 días, sin límite de tiempo solo en el plan empresarial. Las copias de respaldo se borran a los 90 días de eliminar la cuenta [F8][F9]. — Explícito | **[P-03]** |
| **Nube de ofimática que ya se usa** | Apps Script sobre Drive y Gmail | Desde el 16 de septiembre de 2026, Apps Script admite regiones de datos, solo en algunas ediciones. En ellas, los proyectos, los metadatos de los disparadores y las propiedades quedan en la región: en Enterprise Plus y Frontline Plus, guardado y procesamiento; en Education Standard y Plus, solo guardado [F24]. — Explícito. Qué edición tiene la empresa: Por confirmar | Según la política de la cuenta de Workspace. — Por confirmar | **[P-03]**, Por confirmar: si la autorización ya cubre lo que vive en Drive |
| **Servidor propio de Tecnología** | n8n en instancia propia; servidor de agentes independiente o híbrido; programador del sistema | Los datos quedan en la infraestructura propia. En el modo híbrido, las trazas van al proveedor salvo que se alojen aparte [F18]. — Explícito. La telemetría de n8n se apaga con variables de entorno. Una instancia con licencia de pago sigue informando conteos de uso y el identificador de la licencia, y eso no se puede apagar [F8]. — Explícito | n8n poda por defecto a los 14 días o a las 10 000 ejecuciones, configurable [F11]. — Explícito | Sin [P-03] para la orquestación. Sí para cualquier llamada a un modelo externo. — Inferido |
| **Equipo del Project Manager** | El laboratorio hoy: Mac, launchd, Llavero, túnel temporal [I5][I6] | No salen del equipo, salvo por el túnel y por el modelo | Local | **No viable como destino:** el criterio 6 descarta lo que solo funciona en el equipo o la sesión de una persona [I2]. La excepción prevista es la ruta que necesita un navegador con la persona presente. Corre en un equipo de Finanzas con navegador, no solo en el de una persona, y cuál es ese equipo está por confirmar [I8]. — Explícito |

**Transversal a cualquier lugar**

- Toda llamada a un proveedor de modelos de lenguaje envía datos fuera. **[P-03]** — Inferido
- En el laboratorio, el núcleo no calcula ni escribe cifras: salen de las herramientas tal cual. Que el modelo no reproduzca tablas es una instrucción, no un bloqueo. La herramienta que hace transcribir un extracto al modelo está apagada por defecto y depende de P-03 [I6]. — Explícito

## (c) Conectores y su modo de acceso de solo lectura

### Google Drive y Sheets

**Alcances** [F25][F26]. — Explícito

| Alcance | Clasificación | Qué permite |
|---|---|---|
| `drive.file` | No sensible | Solo los archivos que la aplicación usa |
| `drive.readonly` | Restringido | Leer y descargar todo Drive |
| `spreadsheets.readonly` | Sensible | Leer todas las hojas |
| `spreadsheets` | Sensible | Crear, editar y borrar todas las hojas |

La recomendación es elegir el alcance más acotado y, si se puede, uno no sensible.

**Escritura limitada:**

- `drive.file` es la vía para escribir solo en los archivos que la aplicación usa. — Inferido
- Con un libro que ya existe, `drive.file` solo sirve si la persona lo abre con la aplicación o se lo comparte con el selector de archivos (Google Picker o el de la aplicación) [F25]. — Explícito. Sin ese paso, hace falta un alcance más amplio. — Inferido

**Verificación de Google** [F29]. — Explícito

- Una aplicación interna de la organización no necesita verificación.
- Si una aplicación externa guarda datos de alcances restringidos en servidores, requiere una evaluación de seguridad que se renueva cada 12 meses.

### Gmail

**Alcances** [F27]. — Explícito

| Alcance | Clasificación | Qué permite |
|---|---|---|
| `gmail.readonly` | Restringido | «View your email messages and settings» |
| `gmail.send` | Sensible | Enviar |
| `gmail.labels` | No sensible | Etiquetas |

**Filtros** [F28]. — Explícito

- El parámetro `q` usa casi la misma sintaxis que el buscador de Gmail.
- `labelIds` filtra por etiqueta.
- Las fechas se interpretan a medianoche, hora del Pacífico.
- La API no expande los alias.

**La etiqueta no limita el permiso** — Inferido

- La etiqueta y los remitentes son un filtro del programa, no un límite de permiso: `gmail.readonly` da acceso a todo el buzón. Ningún alcance de la lista limita el acceso a una etiqueta.
- Encaja con la regla del proyecto: un correo asociado al inicio de sesión no autoriza leer su bandeja.

**En el laboratorio** [I5][I6]

- Se usan una etiqueta de prueba y remitentes permitidos.
- En n8n, la credencial de Gmail se configura, si n8n lo permite, con «Custom Scopes»: `gmail.readonly` más el permiso de enviar para los avisos, en la misma credencial [I5]. — Explícito
- Solo el supervisor tiene su propio permiso de solo lectura [I6]. — Explícito
- Separar la identidad que lee de la que envía sigue pendiente. — Por confirmar

### QuickBooks Online

**OAuth 2.0 por compañía** [F30][F32]. — Explícito

- Los tokens quedan atados a la compañía autorizada (`realmId`).
- El `realmId` va en la URI de cada solicitud.
- El token de acceso dura 60 minutos.
- El token de renovación tiene su propia vigencia y un tope absoluto de cinco años. Si vence, hay que volver a autorizar.
- Existe un punto para revocar el acceso.

**Quién conecta** [F34]. — Explícito. Solo el administrador principal y los «Company Admin» pueden conectar y administrar aplicaciones.

**Seis compañías** — Inferido

- seis autorizaciones;
- cada una, por un administrador de esa compañía.

**Alcance de la API contable** [F31]. — Explícito

- `com.intuit.quickbooks.accounting` da acceso a la API contable.
- Según la página, los alcances definen qué puede «leer y actualizar» la aplicación.

**Sin solo lectura por alcance** — Inferido

- La lista no trae una variante de solo lectura para la API contable. La lectura sola la tiene que imponer el código o el rol de quien autoriza.
- Si el rol limita la API: Por confirmar

**MCP oficial de QuickBooks** [F31][F33]. — Explícito

- **Alcances:** tiene alcances de solo lectura, por ejemplo `foundations.tools.businessreports.read`, `payables.tools.bill.read` y `catalog.tools.item.read`, y uno de escritura para importar transacciones.
- **Estado:** está en beta y solo para las compañías de la propia organización, con un tope de cinco identificadores de compañía por espacio de trabajo.
- **Entorno:** no hay ambiente de prueba para las herramientas MCP, así que se trabaja sobre datos reales.
- **Alta:** pide aprobar un cuestionario de evaluación de la aplicación.
- **Escritura:** Intuit pide un flujo de confirmación del usuario para toda escritura.

**Lo que no se sabe todavía del MCP:**

- Seis compañías superan el tope de cinco identificadores por espacio de trabajo con el rol de dueño del negocio. La guía documenta otras vías [F33]. — Explícito
  - con el rol de contador se cargan hasta cinco identificadores de firma, y se conectan las compañías cliente vinculadas a esas firmas;
  - un cliente de Intuit Enterprise Suite carga la compañía matriz;
  - la lista se puede cambiar después.

  Cuál aplica a las seis compañías, o si hace falta un segundo espacio de trabajo: Por confirmar

- Qué herramientas sirven para categorizar transacciones. — Por confirmar
- Si las transacciones bancarias «por revisar» son accesibles por API. — Por confirmar; no se investigó

### Plaid, a través del ERP

**`/transactions/sync`** [F36]. — Explícito

- Funciona con un cursor y separa los movimientos en agregados, modificados y eliminados.
- Hay que traer todas las páginas. Si la paginación falla, se reinicia el ciclo.
- Avisa por webhook (`SYNC_UPDATES_AVAILABLE`).
- Los movimientos pendientes pueden cambiar. El movimiento contabilizado apunta al pendiente con `pending_transaction_id`.
- El token de acceso es por conexión (Item).

**Por qué leer por el ERP y no conectar Plaid aparte** — Inferido

- El ERP ya tiene la conexión con Plaid, y abrir otra duplicaría lo que hace Tecnología, que es justo lo que pide evitar el criterio 2 [I2]. Por eso, los cargos se leen del ERP por su MCP.
- Un reporte de pendientes tiene que manejar el paso de pendiente a contabilizado.

### MCP (Model Context Protocol) como forma de leer el ERP

**Qué es** [F39]. — Explícito

- Un protocolo para que un servidor exponga herramientas que un modelo de lenguaje puede invocar.
- La especificación recomienda que siempre haya una persona capaz de negar la invocación de una herramienta.
- La lista de herramientas puede variar según la autorización presentada: el servidor puede mostrar solo las que permiten los alcances concedidos.

Esto permite que el MCP del ERP exponga solo herramientas de lectura a la identidad de la automatización. — Inferido

**Cómo se autoriza** [F37]. Especificación vigente: 2026-07-28. — Explícito

- **Opcionalidad y transporte:**
  - La autorización es opcional.
  - En transporte HTTP se sigue la especificación, basada en OAuth 2.1.
  - En transporte stdio, las credenciales se toman del entorno.
- **Obligaciones del servidor:**
  - Actúa como servidor de recursos.
  - Debe publicar metadatos de recurso protegido (RFC 9728).
  - Debe validar que el token se emitió para él.
- **Obligaciones del cliente:**
  - Usa indicadores de recurso (RFC 8707).
  - Nunca pone el token en la URL.
- **Prohibido:** reenviar tokens de otros servicios.

**Buenas prácticas de seguridad** [F38]. — Explícito

- consentimiento por cliente, contra el «confused deputy»;
- prohibición de reenviar tokens;
- defensas contra SSRF: HTTPS, bloqueo de rangos privados y proxy de salida;
- no tratar un identificador de estado como autenticación;
- servidores locales por stdio o en entorno aislado;
- alcances mínimos, sin alcances que lo abarquen todo.

**Herramientas** [F39]. — Explícito

- Las anotaciones de una herramienta no son confiables, salvo que vengan de servidores confiables.
- **El servidor debe:**
  - validar entradas;
  - controlar el acceso;
  - limitar la frecuencia;
  - sanear salidas.
- **El cliente debería:**
  - confirmar las operaciones sensibles;
  - mostrar las entradas;
  - validar los resultados;
  - fijar tiempos límite;
  - registrar el uso.

**Nodo MCP Client de n8n** [F13]. — Explícito

- **Autenticación:** Bearer, por cabecera, varias cabeceras, OAuth2 o ninguna.
- **Herramientas:** todas, algunas o todas menos algunas.
- La página menciona un punto SSE.

**En el laboratorio** [I5]. — Explícito

- El nodo está apagado.
- La ruta del ERP responde «por habilitar».

### Amazon Business

**Reconciliation API** [F52]. — Explícito

- Da detalle por línea para conciliar compras, por medio de pago y con identificadores de factura.
- Exige el rol «Business Purchase Reconciliation».
- El acceso se da con un alta de desarrollador y un cliente de aplicación.

La API de reportes de pedidos no se abrió. — Por confirmar

## (d) Navegador con la persona presente

**Sesiones guardadas en Playwright** [F40]. — Explícito

- `storageState` guarda cookies y almacenamiento local. IndexedDB solo si se pide con una opción, porque por defecto no se incluye [F40]. — Explícito
- La documentación advierte que ese archivo puede contener cookies que permiten suplantar a la persona, y desaconseja con fuerza subirlo a un repositorio.
- No hay API para guardar el almacenamiento de sesión.
- El estado vence, y hay que borrarlo cuando vence.

**Perfiles persistentes** [F41]. — Explícito

- Por cambios de política de Chrome, no se admite automatizar el perfil principal; hay que usar un perfil aparte.
- No se pueden abrir dos instancias con el mismo directorio de datos.
- `connectOverCDP` tiene «significativamente menos fidelidad» que la conexión propia de Playwright.

**Chrome 136 en adelante** [F42]. — Explícito

- Las opciones de depuración remota se ignoran sobre el directorio de datos principal.
- El motivo: frenar el robo de cookies por programas espía.
- La recomendación es usar `--user-data-dir` en otro directorio, o Chrome for Testing para automatizar.

**El laboratorio se conecta por CDP** [I8]. — Explícito. Con lo anterior, el perfil de automatización tiene que ser aparte del perfil de la persona. — Inferido

**Por qué no se usa para saltar captchas:**

- **La herramienta:** la documentación de Playwright consultada no ofrece manejo de captchas. — Inferido
- **El servicio de captcha:** para pruebas automatizadas, reCAPTCHA ofrece claves de prueba en la v2, que siempre pasan y muestran un aviso, y una clave aparte para pruebas en la v3 [F43]. — Explícito. Las tiene que poner quien integra el sitio, así que no sirven para automatizar un sitio ajeno: ahí no hay una vía sancionada para pasar el captcha. — Inferido
- **Las reglas del proyecto:**
  - nunca se elude un captcha;
  - el navegador se detiene y no reintenta, para no bloquear la cuenta;
  - en sitios cuyas condiciones exigen permiso escrito, entra la persona.

  [I1][I5][I7] — Explícito

**Patrón «la persona entra, el programa lee»**, tal como está en el laboratorio [I5][I6][I7]. — Explícito

1. El agente pide permiso antes de abrir la cuenta.
2. Abre una ventana de Chrome.
3. Si falta la sesión, la persona entra y escribe el código de verificación.
4. Si aparece un captcha, se detiene.
5. Lee la actividad y la compara con reglas fijas.

**Variante sin automatizar el sitio** [I7]. — Explícito. La persona copia la actividad y la pega en un comprobador local.

**Para pasar a un servidor** [I7]. — Explícito, como propuesta

- una ventana remota;
- la sesión cifrada y guardada aparte, porque Playwright la exporta sin cifrar.

**Límites** — Inferido

- Con la persona presente no hay 24/7.
- Las sesiones vencen.
- Guardarlas requiere autorización, y por defecto no se guardan [I1].
- Cada cambio de la página rompe el recorrido grabado [I1].

## (e) Gastos de TI (proceso 5, sin modelar): fuentes disponibles por API

Solo se inventaría qué existe y con qué permiso. No es un diseño.

**AWS**

- **Exportaciones (Data Exports)** [F46]. — Explícito
  - El CUR 2.0 es la forma recomendada de recibir el detalle de costo y uso. También hay FOCUS 1.2.
  - Se exporta de forma recurrente a S3.
  - Se eligen columnas con SQL y se pueden quitar datos de costo sensibles.
- **API de Cost Explorer** [F44][F45]. — Explícito
  - Su punto es `ce.us-east-1.amazonaws.com` y exige un permiso explícito.
  - La política de ejemplo concede `ce:*`. Otros ejemplos usan solo acciones `ce:Get*`.
  - La cuenta de administración puede quitar a las cuentas vinculadas el acceso al costo.
- Un rol con solo `ce:Get*` alcanzaría para leer. — Inferido
- Si cada solicitud tiene un cargo: no se consultó la página de precios. — Por confirmar

**Google Cloud**

- **Exportación a BigQuery** [F47][F48]. — Explícito
  - **Tipos:** costo de uso estándar, costo de uso detallado, precios y FOCUS (en vista previa).
  - **Datos anteriores:** en conjuntos multirregión se recuperan el mes en curso y el anterior; en conjuntos regionales no se recupera nada anterior.
  - **Ubicación:** la del conjunto de datos no se puede cambiar después.
  - **Roles:** «Billing Account Costs Manager» o «Billing Account Administrator», más «BigQuery User» en el proyecto.

**Azure**

- **Exportaciones de Cost Management** [F49]. — Explícito
  - **Programación:** diaria o mensual, en hora UTC.
  - **Destino:** una cuenta de almacenamiento, en CSV o Parquet.
  - **Formatos:** costo real, amortizado o FOCUS.
  - **Roles por ámbito:** Owner, Contributor o Reader, con matices.
  - **Historia:** hasta 13 meses desde el portal y más desde la API.

**Proveedores de modelos de lenguaje**

- **API de administración** [F54]. — Por confirmar en el repositorio: la fuente nombra al proveedor y se guarda aparte, fuera del repositorio. Lo que sigue en este bloque queda con esa etiqueta. Al menos dos proveedores tienen una API de administración a nivel de organización:
  - el **uso**, en tokens por modelo, espacio de trabajo o clave, por minuto, hora o día;
  - el **costo**, por día.
- **La clave:** exige una clave de administración distinta de las claves normales. Uno de ellos documenta que esa clave no sirve para otros puntos.
- **Las brechas:** otro documenta que ciertos productos o niveles de servicio no aparecen en el reporte de costo, y que hay una API más nueva en beta.
- Los modelos que se consumen a través de una nube aparecen en la exportación de facturación de esa nube. — Inferido

**Licencias SaaS**

- **Microsoft Graph, `subscribedSkus`** [F50]. — Explícito
  - Devuelve las suscripciones con unidades consumidas y prepagadas.
  - El permiso mínimo es `LicenseAssignment.Read.All`, delegado o de aplicación.
- **Google Workspace, Enterprise License Manager API** [F51]. — Explícito
  - Devuelve las asignaciones por producto y SKU.
  - La pueden usar los administradores y los administradores delegados con el privilegio «License Management».
  - El alcance OAuth exacto: Por confirmar
- **Otras fuentes:**
  - las herramientas de gestión de SaaS no se investigaron. — Por confirmar
  - Como mínimo, una hoja que mantenga TI. — Inferido

**Formato común**

- Las tres nubes exportan en FOCUS [F46][F47][F49].
- Normalizar a FOCUS simplificaría la consolidación. — Inferido

## Tabla comparativa

| Pieza transversal | Opción ya probada en el laboratorio | Alternativa | Ventaja | Límite | Qué pide a TI | Fuente |
|---|---|---|---|---|---|---|
| **Disparo y horario semanal** | n8n en la nube, cada 15 minutos; supervisor con launchd en el Mac | Cron del servidor de agentes; disparador de Apps Script; programador del servidor propio | Las tres admiten cron y zona horaria | n8n necesita volver a publicar cada cambio. Apps Script aleatoriza la hora en una ventana. El cron del servidor de agentes guarda en `async` por defecto | Dónde corre: servidor propio o nube; zona horaria; responsable | [F7][F17][F20][I5][I6] |
| **Estado y pausa con reanudación** | LangGraph con SQLite y `sync`: 24 de 24 | LangGraph con PostgreSQL en el servidor; nodo Wait de n8n; estado en una hoja | LangGraph tiene puntos de control y escrituras pendientes. n8n guarda la espera en su base | Ninguna junta el estado y el destino en una transacción. La reanudación de n8n tras un reinicio no está documentada | Base PostgreSQL; copias de seguridad | [F1][F14][F15][I4] |
| **Canal de aprobación** | Correo de n8n: aprueba cualquiera con el enlace; 48 horas sin respuesta es rechazo | Slack con lista de aprobadores; formulario de n8n; hoja con casilla | Slack registra quién aprobó y restringe quién puede | Slack exige HTTPS público y una aplicación por instancia. El formulario no documenta el control de acceso | Aplicación de Slack; canal privado; lista de aprobadores | [F2][F3][F5][I5] |
| **No escribir dos veces** | Registro del lote y su huella en el destino; tabla de entradas vistas | `requestid` y consulta antes de reintentar en QuickBooks; `SyncToken`; `Idempotency-Key` en API propias | Las garantías vienen del destino, no de la herramienta | `DocNumber` no sirve como clave. `Idempotency-Key` es un borrador | Que el ERP acepte una clave de idempotencia o registre el lote | [F32][F35][F53][I4] |
| **Lectura de Drive y Sheets** | Credencial de una cuenta de prueba en n8n | `drive.file` y `spreadsheets.readonly`; aplicación interna | `drive.file` es no sensible y por archivo | `spreadsheets.readonly` lee todas las hojas | Proyecto de Google interno de la organización; identidad de servicio | [F25][F26][F29] |
| **Lectura de correo** | Etiqueta de prueba y remitentes permitidos. En n8n, si lo permite, una sola credencial con `gmail.readonly` más el permiso de enviar los avisos; solo el supervisor tiene un permiso propio de solo lectura | Lo mismo, con aplicación interna e identidad aparte para enviar (por confirmar) | El filtro reduce lo que se procesa | El permiso abarca todo el buzón. En n8n, leer y enviar van en la misma credencial | Buzón dedicado o autorización explícita del buzón | [F27][F28][I5][I6] |
| **QuickBooks** | Sin acceso; datos inventados | API contable con OAuth por compañía; MCP oficial en beta | El MCP tiene alcances de solo lectura | La API contable no tiene solo lectura. El MCP admite cinco compañías, no tiene ambiente de prueba y está en beta | Seis autorizaciones de un administrador; una compañía de prueba | [F30][F31][F33][F34] |
| **ERP y cargos de Plaid** | MCP ficticio; nodo MCP Client apagado | MCP del ERP con OAuth 2.1 y herramientas de solo lectura | No duplica la conexión con Plaid | Depende de lo que exponga el ERP (P-29) | Identidad de servicio, alcance de lectura, lista de herramientas, auditoría | [F13][F36][F37][F38][F39][I5] |
| **Navegador** | Playwright con Chrome del Mac; la persona entra; se detiene ante un captcha | Perfil de automatización aparte; navegador en la nube (documento interno); copiar y pegar sin automatizar | La persona conserva el control del acceso | No hay 24/7. Las sesiones son credenciales. Hay sitios que prohíben automatizar | Equipo de Finanzas con navegador; autorización para guardar sesiones | [F40][F41][F42][F43][I7][I8] |
| **Gastos de TI** | Nada construido | Exportaciones de AWS, Google Cloud y Azure; API de administración de proveedores de modelos; Microsoft Graph o License Manager; Amazon Business | Todas tienen roles de lectura | Cada fuente pide un rol distinto. Los reportes de proveedores de modelos tendrían brechas (por confirmar en el repositorio [F54]) | Roles de lectura de facturación y una clave de administración de uso | [F44]–[F52][F54] |
| **Registro y auditoría** | SQLite de trabajos y eventos; historial de n8n | Registro en el destino y en PostgreSQL | La evidencia no depende de la herramienta | n8n Cloud poda el historial a los 7 o 30 días, según el plan | Dónde vive el registro y cuánto tiempo se guarda | [F9][I5][I6] |

## Riesgos y límites

1. **Aprobación por enlace sin sesión.** Con el correo de n8n, cualquiera con el enlace aprueba [I5]. — Explícito
2. **El historial de n8n Cloud se borra solo.** La evidencia del lote no puede vivir solo ahí [F9]. — Inferido
3. **El estado y el destino no forman una transacción.** Sin un registro en el destino hay riesgo de duplicar [I4]. — Explícito
4. **Los cron del servidor de agentes guardan en `async`.** Llevar el laboratorio al servidor sin fijar `sync` cambia lo que se probó [F17][I4]. — Inferido
5. **QuickBooks no tiene solo lectura en la API contable.** El MCP está en beta, sin ambiente de prueba y con tope de compañías [F31][F33]. — Explícito
6. **`gmail.readonly` abarca todo el buzón** [F27]. — Inferido. Una aplicación externa con alcances restringidos que accede a esos datos desde un servidor, o los guarda o transmite en servidores, necesita una evaluación de seguridad que se renueva al menos cada 12 meses. Una aplicación interna de la organización no necesita verificación [F29]. — Explícito
7. **Apps Script corre con la cuenta de quien creó el disparador.** Eso crea dependencia de una persona [F20][I2]. — Explícito e Inferido
8. **Las sesiones de navegador guardadas equivalen a credenciales.** Chrome ya no permite automatizar el perfil principal [F40][F41][F42]. — Explícito
9. **Salida de datos a servicios externos.** n8n Cloud no permite apagar la telemetría, y cualquier modelo de lenguaje externo implica sacar datos. **[P-03]** [F8]. — Explícito e Inferido
10. **Dos herramientas guardando el mismo estado.** Si n8n, LangGraph y una hoja guardan a la vez el estado del lote, aumenta el mantenimiento (RG-12) y aparecen dos verdades. Conviene que una sola pieza sea dueña del estado del lote [I1]. — Inferido
11. **Límite de las tablas de datos de n8n:** 200 MiB por defecto para toda la instancia. Sirven para un almacenamiento ligero o moderado [F12]. — Explícito
12. **Los cambios de las páginas rompen los recorridos grabados.** Así lo prevé la arquitectura mínima [I1]. — Explícito

## Por confirmar

- **n8n:**
  - si una ejecución en espera sobrevive a un reinicio, en instancia propia y en la nube;
  - cómo se protege el enlace del «send and wait» por correo y el formulario;
  - la página oficial de «Retry On Fail»;
  - qué pasa con varios ítems en un «send and wait»;
  - si la credencial de Gmail admite solo `gmail.readonly`;
  - la región exacta de la instancia en la nube, que confirma el soporte de n8n.
- **LangGraph:**
  - si `langgraph dev` ejecuta los cron;
  - las condiciones de licencia del servidor independiente y de la biblioteca para uso interno.
- **QuickBooks:**
  - si el rol de quien autoriza limita lo que hace la API;
  - si las transacciones bancarias «por revisar» son accesibles por API;
  - cuál de las vías que documenta la guía del MCP aplica a las seis compañías (rol de contador con identificadores de firma, compañía matriz de Intuit Enterprise Suite o cambiar la lista después), o si hace falta un segundo espacio de trabajo [F33];
  - qué herramientas MCP sirven para categorizar.
- **MCP del ERP (P-29):**
  - transporte y autorización;
  - herramientas de solo lectura;
  - identidad de servicio;
  - registro de uso.
- **Google:**
  - si la persona puede abrir o compartir el libro existente con el selector de archivos, que es lo que exige `drive.file` [F25]; si no, qué alcance más amplio hace falta;
  - las opciones de acceso de la aplicación web de Apps Script;
  - cómo proteger rangos de la hoja de aprobación;
  - si la autorización P-03 cubre Apps Script dentro del Workspace que ya se usa.
- **Gastos de TI:**
  - si cada solicitud a Cost Explorer tiene un cargo;
  - qué herramienta de gestión de SaaS usa TI, si usa alguna;
  - el alcance exacto de License Manager;
  - la API de reportes de pedidos de Amazon Business;
  - las API de administración de uso y costo de los proveedores de modelos de lenguaje [F54]: la fuente nombra al proveedor y se guarda aparte, fuera del repositorio.

## Fuentes

**Externas.** Todas se consultaron el 2026-12-23.

1. **[F1]** n8n Docs, *Wait*. https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/
2. **[F2]** n8n Docs, *Slack: approvals*. https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.slack/approvals
3. **[F3]** n8n Docs, *Gmail message operations*. https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.gmail/message-operations/
4. **[F4]** n8n Docs, *Human-in-the-loop for AI tool calls*. https://docs.n8n.io/build/integrate-ai/ai-examples/human-in-the-loop-for-tools
5. **[F5]** n8n Docs, *n8n Form*. https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.form/
6. **[F6]** n8n Docs, *Error handling*. https://docs.n8n.io/flow-logic/error-handling/
7. **[F7]** n8n Docs, *Schedule Trigger*. https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/
8. **[F8]** n8n Docs, *Privacy*. https://docs.n8n.io/privacy-and-security/privacy/
9. **[F9]** n8n Docs, *Manage your data (n8n Cloud)*. https://docs.n8n.io/deploy/use-n8n-cloud/configure-cloud/manage-your-data
10. **[F10]** n8n, *Sub-processors*. https://n8n.io/legal/sub-processors
11. **[F11]** n8n Docs, *Execution data (self-hosted)*. https://docs.n8n.io/hosting/scaling/execution-data/
12. **[F12]** n8n Docs, *Data tables*. https://docs.n8n.io/data/data-tables/
13. **[F13]** n8n Docs, *MCP Client Tool*. https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.toolmcp/
14. **[F14]** LangChain Docs, *LangGraph: Interrupts*. https://docs.langchain.com/oss/python/langgraph/interrupts
15. **[F15]** LangChain Docs, *LangGraph: Checkpointers*. https://docs.langchain.com/oss/python/langgraph/checkpointers
16. **[F16]** LangChain Docs, *Cron jobs*. https://docs.langchain.com/langsmith/cron-jobs
17. **[F17]** LangChain Docs, *Agent Server API: Create Cron / Create Thread Cron*. https://docs.langchain.com/langsmith/agent-server-api/crons/create-cron
18. **[F18]** LangChain Docs, *Deployment overview: choose a hosting environment*. https://docs.langchain.com/langsmith/deploy-overview
19. **[F19]** LangChain Docs, *Deploy a standalone server*. https://docs.langchain.com/langsmith/deploy-standalone-server
20. **[F20]** Google for Developers, *Apps Script: Installable triggers*. https://developers.google.com/apps-script/guides/triggers/installable
21. **[F21]** Google for Developers, *Apps Script: Quotas*. https://developers.google.com/apps-script/guides/services/quotas
22. **[F22]** Google for Developers, *Apps Script: LockService*. https://developers.google.com/apps-script/reference/lock/lock-service
23. **[F23]** Google for Developers, *Apps Script: Web apps*. https://developers.google.com/apps-script/guides/web
24. **[F24]** Google Workspace Updates, *Data regions support for Google Apps Script now generally available* (septiembre de 2026). https://workspaceupdates.googleblog.com/2026/09/data-regions-support-for-google-apps-script-now-generally-available.html
25. **[F25]** Google for Developers, *Drive API: Choose scopes*. https://developers.google.com/workspace/drive/api/guides/api-specific-auth
26. **[F26]** Google for Developers, *Sheets API: Scopes*. https://developers.google.com/workspace/sheets/api/scopes
27. **[F27]** Google for Developers, *Gmail API: Choose scopes*. https://developers.google.com/workspace/gmail/api/auth/scopes
28. **[F28]** Google for Developers, *Gmail API: Searching for messages*. https://developers.google.com/workspace/gmail/api/guides/filtering
29. **[F29]** Google for Developers, *Restricted scope verification*. https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification
30. **[F30]** Intuit Developer, *Set up OAuth 2.0 (QuickBooks Online)*. https://developer.intuit.com/app/developer/qbo/docs/develop/authentication-and-authorization/oauth-2.0
31. **[F31]** Intuit Developer, *Learn about scopes*. https://developer.intuit.com/app/developer/qbo/docs/learn/scopes
32. **[F32]** Intuit Developer, *Basic ID and field definitions* (Request ID y DocNumber). https://developer.intuit.com/app/developer/qbo/docs/learn/learn-basic-field-definitions
33. **[F33]** Intuit Developer, *Create an AI app for QuickBooks MCP integration*. https://developer.intuit.com/app/developer/qbo/docs/get-started/develop-your-mcp-app/mcp-onboarding-guide
34. **[F34]** QuickBooks Help, *Connect an app*. https://quickbooks.intuit.com/learn-support/en-uk/help-article/mobile-apps/connect-app/L1L5cXGvI_GB_en_GB
35. **[F35]** Intuit Developer Community (foro de la comunidad, 2017), *Stale object error 5010*. https://help.developer.intuit.com/s/question/0D50f00004n4DmOCAU/stale-object-error-5010-why-how-to-refresh
36. **[F36]** Plaid Docs, *Transactions*. https://plaid.com/docs/api/products/transactions/
37. **[F37]** Model Context Protocol, *Specification 2026-07-28: Authorization*. https://modelcontextprotocol.io/specification/latest/basic/authorization
38. **[F38]** Model Context Protocol, *Security Best Practices*. https://modelcontextprotocol.io/specification/latest/basic/security_best_practices
39. **[F39]** Model Context Protocol, *Specification: Tools*. https://modelcontextprotocol.io/specification/latest/server/tools
40. **[F40]** Playwright, *Authentication*. https://playwright.dev/docs/auth
41. **[F41]** Playwright, *BrowserType* (`launchPersistentContext`, `connectOverCDP`). https://playwright.dev/docs/api/class-browsertype
42. **[F42]** Chrome for Developers, *Changes to remote debugging switches to improve security*. https://developer.chrome.com/blog/remote-debugging-port
43. **[F43]** Google for Developers, *reCAPTCHA FAQ*. https://developers.google.com/recaptcha/docs/faq
44. **[F44]** AWS Docs, *Using the AWS Cost Explorer API*. https://docs.aws.amazon.com/cost-management/latest/userguide/ce-api.html
45. **[F45]** AWS Docs, *AWS Cost Management policy examples*. https://docs.aws.amazon.com/cost-management/latest/userguide/billing-example-policies.html
46. **[F46]** AWS Docs, *What is AWS Data Exports?* https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html
47. **[F47]** Google Cloud Docs, *Export Cloud Billing data to BigQuery*. https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery
48. **[F48]** Google Cloud Docs, *Set up Cloud Billing data export to BigQuery*. https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery-setup
49. **[F49]** Microsoft Learn, *Create and manage Cost Management exports*. https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-improved-exports
50. **[F50]** Microsoft Learn, *List subscribedSkus (Microsoft Graph v1.0)*. https://learn.microsoft.com/en-us/graph/api/subscribedsku-list
51. **[F51]** Google for Developers, *Enterprise License Manager API*. https://developers.google.com/workspace/admin/licensing/v1/how-tos/using
52. **[F52]** Amazon Business API Docs, *Reconciliation API overview*. https://docs.business.amazon.com/docs/reconciliation-api-overview
53. **[F53]** IETF Datatracker, *The Idempotency-Key HTTP Header Field* (borrador activo). https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/
54. **[F54]** Documentación oficial de las API de administración de uso y costo de dos proveedores de modelos de lenguaje. Por confirmar en el repositorio: la fuente nombra al proveedor y se guarda aparte, fuera del repositorio.

**Internas.** Leídas en modo de solo lectura desde el repositorio.

- **[I1]** `docs/archivo/04-propuesta-agentica/arquitectura-minima.md` (rama `dev`)
- **[I2]** `docs/04-automatizacion/criterios-de-viabilidad.md` (rama `dev`)
- **[I3]** `docs/00-bitacora.md`, entrada «2026-12-15: Pruebas de viabilidad con datos ficticios» (rama `dev`)
- **[I4]** `laboratorio/viabilidad/pausa-y-reanudacion/README.md` (rama del agente)
- **[I5]** `laboratorio/finanzas/servicio/README.md` (rama del agente)
- **[I6]** `laboratorio/finanzas/cerebro/README.md` (rama del agente)
- **[I7]** `laboratorio/finanzas/puntos/README.md` (rama del agente)
- **[I8]** `docs/archivo/06-propuesta-final/README.md` y `docs/archivo/06-propuesta-final/agentcore.md` (rama del agente)
