---
tipo: modelo
estado: borrador
fecha: 2026-12-28
vigencia: vigente
---

# Orquestación del asistente de Finanzas

Cómo se coordinan las piezas que ya existen: quién pide, quién decide, quién ejecuta y quién vigila. Sigue los cuatro modelos de la [metodología](../00-metodologia.md): proceso, datos, reglas y control. La guía para operarlo está en [operación desde la terminal](operacion-desde-la-terminal.md) y el resumen general en [qué tenemos hoy](../00-que-tenemos-hoy.md).

> **Cada herramienta y la traza.** Qué hace cada herramienta del asistente, cuáles piden permiso y la hoja que deja cada sesión: [la orquestación del agente](orquestacion-del-agente.md).

> **Las habilidades.** Cómo se crea una, cómo se prueba y de dónde salió cada una: [las habilidades del agente](habilidades/README.md).

> **Dónde vive cada cosa.** El código que orquesta está en [`agente/`](../../agente/README.md), y los flujos, en su [índice](../../agente/integraciones/n8n/README.md). El código se cita como ruta.

**Cómo se hizo (2026-12-28).** Lectura completa del código y de la documentación previa de orquestación, con una verificación independiente que intentó refutar cada afirmación: de 21, quedaron 13 confirmadas, 6 precisadas y 2 corregidas. Después, una corrida de práctica local.

**Etiquetas.** *Confirmado*: leído en el código. *Probado*: lo cubre una prueba automática o una corrida. *Propuesto*: diseño todavía sin construir. *Pendiente*: falta un dato o una decisión.

## El recorrido de un reporte

Es el mismo para los seis reportes del Gerente. El asistente consulta y explica, el servicio calcula y una persona aprueba. — Confirmado para la ficha, la fuente y el horario; el resto, según cada reporte

```mermaid
flowchart TB
    persona["Project Manager"]
    coordinador["Coordinador"]
    reloj["Supervisor: único horario"]
    ficha["Ficha del reporte"]
    fuente{"¿Hay fuente real?"}
    falta["Responder sin fuente y qué falta"]
    servicio["Servicio de reglas"]
    controles{"¿Pasa los controles?"}
    anterior["Conservar el corte anterior y avisar"]
    revisar["Reporte por revisar"]
    persona -->|"Pregunta"| coordinador
    coordinador -->|"Consulta"| ficha
    ficha --> fuente
    fuente -->|"No"| falta
    fuente -->|"Sí"| servicio
    reloj -->|"Pide a su hora"| servicio
    servicio --> controles
    controles -->|"No"| anterior
    controles -->|"Sí"| revisar
    revisar -->|"Una persona aprueba"| persona
```

**Qué responde hoy cada uno.** La lista única es `agente/procesos/catalogo.json`; el asistente la lee con `ver_reportes`. — Probado (ficticio)

| Reporte | Guía del asistente | Qué responde hoy |
|---|---|---|
| 1. Recibos pendientes | Parcial | Un pedido lo lleva de la exportación al Excel por revisar. Necesita la exportación del módulo de gastos. Por validar |
| 2. QuickBooks sin categorizar | Incompleta | «Sin fuente», qué falta y quién lo resuelve |
| 3. Inventario | Incompleta | «Sin fuente», qué falta y quién lo resuelve |
| 4. Puntos de fidelidad | Incompleta | «Sin fuente» para el reporte; la comparación vuelo por vuelo existe en el laboratorio |
| 5. Gastos de TI y 6. Caja semanal | Sin guía | Esperan a que se valide el de recibos |

### La preparación de un reporte

Desde el 2026-12-30, un solo pedido recorre todos los pasos. El orden lo pone el servicio, no el modelo de lenguaje, y cada paso queda anotado con su resultado y su hora (`servicio/corridas.py`). Hoy funciona con recibos; los otros cinco responden qué les falta. — Probado (ficticio)

| Paso | Qué hace | Si no pasa |
|---|---|---|
| Fuente | Toma la exportación más reciente | «Sin fuente», y qué hay que exportar |
| Controles | Revisa que el archivo no esté vacío, se lea completo, traiga las columnas necesarias, no sea más viejo que el anterior y no haya perdido cargos | Se detiene, dice cuál falló y conserva el corte anterior |
| Cruce | Busca los cargos cuyo recibo ya se bajó | Se detiene y se puede repetir |
| Recuento | Cuenta por titular y por mes | Se detiene y se puede repetir |
| Excel | Crea el archivo de trabajo | Se detiene y se puede repetir |
| Revisión | Espera a una persona | — |

```mermaid
stateDiagram-v2
    [*] --> enProceso
    enProceso: En proceso
    detenido: Detenido
    porRevisar: Por revisar
    revisado: Revisado
    rechazado: Rechazado
    reemplazado: Reemplazado
    enProceso --> detenido: Un control no pasa o el servicio se apaga
    enProceso --> porRevisar: Excel creado
    porRevisar --> revisado: Una persona lo da por bueno
    porRevisar --> rechazado: Una persona lo rechaza con motivo
    porRevisar --> reemplazado: Se prepara uno más nuevo
```

- **Se aprueba lo que se vio.** Si la exportación o las facturas cambian después, la aprobación no vale y hay que prepararlo otra vez.
- **El mismo archivo no crea dos reportes.** Si ya se revisó, responde «sin cambios».
- **El asistente no decide.** Anotar la decisión siempre pide permiso a una persona.
- **Los controles son una propuesta.** Falta que el Project Manager los valide, y definir qué hacer cuando un cargo desaparece del módulo por una razón legítima: hoy detiene el reporte ([P-72](../01-contexto/preguntas-abiertas.md)). — Pendiente

## 1. Las piezas y su papel

| Pieza | Qué hace | Qué no hace | Etiqueta |
|---|---|---|---|
| **Chat** | Es donde el Project Manager pide el trabajo y aprueba cada permiso. Aplicación web en un repositorio aparte, conectada al asistente por una dirección local | No contiene lógica de Finanzas | Confirmado |
| **Asistente** (el núcleo) | Planifica, consulta el estado, encarga trabajos y explica. Construido sobre LangGraph (`nucleo/agente.py`) | No calcula cifras, no aprueba y no cambia reglas. Es una instrucción, no un bloqueo técnico | Confirmado |
| **Servicio de reglas** | Hace el trabajo con reglas fijas y guarda cada trabajo con su estado (`servicio/`) | No decide con criterio: aplica lo escrito | Confirmado, Probado |
| **Acceso a cuentas** | Entra al portal de un proveedor con Playwright, en una ventana de navegador propia por cuenta, y descarga las facturas que faltan (`integraciones/cuentas/`) | No guarda ni muestra la contraseña; no insiste si el sitio lo frena | Confirmado, Probado con cuentas reales el 2026-12-28 |
| **n8n** | Conecta el correo y Drive: entrega códigos, manda avisos, sube archivos y recibe órdenes | No decide ni lleva el horario | Confirmado |
| **Supervisor** | Lleva el único horario. Programa sin modelo de lenguaje que revisa la salud cada 15 minutos y deja un informe (`nucleo/supervisor.py`) | No reintenta ingresos a cuentas ni aprobaciones | Confirmado, Probado |
| **Personas** | El Project Manager aprueba; la Gerencia autoriza el uso de datos y cuentas reales; Tecnología provee servidor y secretos | — | Confirmado |

## 2. Arquitectura

```mermaid
flowchart LR
    subgraph client ["Personas"]
        projectManager["Project Manager"]
    end
    subgraph gateway ["Entrada"]
        chat["Chat del asistente"]
        supervisor["Supervisor: único horario"]
    end
    subgraph service ["Asistente de Finanzas"]
        asistente["Asistente sobre LangGraph"]
        servicio["Servicio de reglas"]
        accesoCuentas["Acceso a cuentas con Playwright"]
    end
    subgraph datastore ["Datos locales"]
        registros["Trabajos, eventos y registro"]
        llavero["Llavero del equipo"]
    end
    subgraph external ["Sistemas externos"]
        n8n["n8n: correo y Drive"]
        portal["Portal del proveedor"]
        modelo["Modelo de lenguaje (falta P-03)"]
    end
    projectManager <-->|"Pide y aprueba"| chat
    chat <-->|"Conversa y pide permiso"| asistente
    supervisor -->|"Pide a su hora y vigila"| servicio
    asistente <-->|"Encarga y consulta trabajos"| servicio
    servicio -->|"Pide la descarga"| accesoCuentas
    servicio -->|"Guarda cada trabajo"| registros
    accesoCuentas -->|"Lee la credencial"| llavero
    accesoCuentas -.->|"Entra y descarga"| portal
    servicio -.->|"Códigos, avisos y archivos"| n8n
    asistente -.->|"Redacta y explica"| modelo
```

Todo lo de adentro corre hoy en un solo equipo. La versión con servidor es *Propuesta* (sección 9). El diseño, con lo que se registra en cada paso, está en [el agente en un servidor](agente-en-servidor.md).

## 3. Modelo de proceso

### 3.1 Descarga de facturas de una cuenta

Es el recorrido más completo que existe y el que se probó con cuentas reales. La ruta común a todos los proveedores, con lo que se registra de cada ingreso, está en [el recorrido de una cuenta](recorrido-de-una-cuenta.md).

```mermaid
sequenceDiagram
    participant ProjectManager
    participant Chat
    participant Asistente
    participant Servicio
    participant AccesoCuentas
    participant Portal
    participant N8n
    ProjectManager->>Chat: Pide las facturas de una cuenta
    Chat->>Asistente: Pasa el pedido
    Asistente->>Servicio: Crea el trabajo de facturas
    Servicio->>AccesoCuentas: Pide la descarga
    AccesoCuentas->>Portal: Entra con la credencial del llavero
    Portal-->>AccesoCuentas: Pide un código
    Servicio->>N8n: Pide el código (falta P-11)
    N8n-->>Servicio: Entrega el código
    AccesoCuentas->>Portal: Escribe el código
    Portal-->>AccesoCuentas: Muestra las facturas
    AccesoCuentas->>Servicio: Registra las facturas nuevas
    Servicio->>N8n: Sube los archivos a Drive
    Servicio-->>Asistente: Trabajo completado
    Asistente-->>Chat: Resume el resultado
```

- El asistente entra a una cuenta solo si una persona lo pide en su conversación; entonces trabaja directo. Si el pedido viene de otro programa, se detiene y pide permiso. — Confirmado (`nucleo/permisos.py`)
- Cada cuenta usa su propia ventana de navegador, que queda abierta y conserva la sesión; por eso el sitio casi nunca vuelve a pedir código. — Confirmado (`integraciones/cuentas/correr.py`)
- Leer el código desde el buzón, por n8n, existe en el código pero su uso con buzones reales depende de la autorización de la Gerencia ([P-11](../01-contexto/preguntas-abiertas.md)). Mientras tanto, la persona escribe el código en la ventana. — Confirmado el mecanismo; Pendiente la autorización
- Las mismas facturas no se descargan ni se suben dos veces: cada una se registra con una clave única. — Confirmado (`integraciones/cuentas/registro.py`)

### 3.2 Resultado de la prueba de acceso del 2026-12-28

La responsable del proyecto probó el acceso con las diez cuentas distintas de un mismo proveedor, una por una, desde la terminal. Ella registró cada credencial en el llavero y estuvo en la ventana durante cada ingreso.

| Resultado | Cuentas | Qué significa |
|---|---|---|
| Entran y descargan las facturas | 7 | El recorrido completo funciona con contraseña propia del proveedor |
| Falta la contraseña correcta | 2 | Son viables; la clave disponible fue rechazada y se pidió al Project Manager |
| No viable | 1 | Inicia sesión con la cuenta de un tercero, que pide un segundo factor en el teléfono del dueño |

— Probado (corrida de la responsable). La autorización de la Gerencia para este uso fue declarada por la responsable el mismo día; su registro formal queda *Pendiente* ([P-32](../01-contexto/preguntas-abiertas.md)).

**Regla que sale de la prueba:** la automatización solo sirve para cuentas que entran con contraseña propia del proveedor. Recomendación: que todas las cuentas de la empresa usen ese método. — Propuesto

### 3.3 Vigilancia

Cada ciclo del supervisor hace, en este orden: salud del servicio, túnel, eventos recientes, correos pendientes, avisos fallidos, trabajos colgados, agenda diaria y semanal, errores del día, alarma de «n8n quieto», estado del navegador, estado general, aviso, y guarda el resultado. — Confirmado (`nucleo/supervisor.py`)

## 4. Modelo de datos

**El trabajo.** No hay un único tipo de trabajo. Son seis familias, cada una con su propia base local y sus estados. — Confirmado

| Familia | Estados | Si el servicio se apaga a mitad | Etiqueta |
|---|---|---|---|
| Movimientos | procesando → esperando aprobación → aprobado, rechazado o «la copia cambió» | Se retoma donde quedó | Probado |
| Facturas | en proceso ↔ esperando código → completado, detenido o bloqueado | Lo activo pasa a detenido | Confirmado |
| Millas | en proceso ↔ esperando inicio de sesión, con tope de tres esperas | Se retoma al encender | Confirmado |
| Extractos en PDF | empieza en «leyendo» y termina con el resultado del control de saldos, o como formato desconocido | No se retoma; quedaría en «leyendo» | Confirmado; el corte, deducido |
| Reportes | en proceso → por revisar → revisado, rechazado o reemplazado; o detenido | Pasa a detenido y se puede pedir otra vez | Probado |
| Categorías | esperando aprobación → aprobado o rechazado; también «sin datos» y «sin cambios» | No se retoma | Confirmado |

```mermaid
stateDiagram-v2
    [*] --> enProceso
    enProceso: En proceso
    esperandoCodigo: Esperando código
    completado: Completado
    detenido: Detenido
    bloqueado: Bloqueado
    enProceso --> esperandoCodigo: El portal pide un código
    esperandoCodigo --> enProceso: Llega el código
    esperandoCodigo --> detenido: Se agota la espera
    enProceso --> completado: Facturas registradas
    enProceso --> bloqueado: Captcha o clave rechazada
    enProceso --> detenido: El servicio se reinicia
    completado --> [*]
```

**Lo demás que viaja entre piezas.** — Confirmado

| Dato | De quién a quién | Detalle |
|---|---|---|
| Orden | Asistente o supervisor → n8n | Tres órdenes: leer el correo, notificar y reenviar |
| Aviso | Servicio → n8n | Solo a destinos de una lista permitida |
| Código de verificación | n8n → servicio | En el servicio vive solo en memoria y se usa una vez; antes pasó por el buzón y por n8n |
| Evento | n8n y servicio → registro | Lo que pasó y los errores; el supervisor y el asistente lo consultan |
| Registro de facturas | Acceso a cuentas → base local | Una fila por factura; evita repetir |

## 5. Modelo de reglas

**Quién decide qué.** — Confirmado

| Decisión | Quién |
|---|---|
| Aplicar una regla, escribir, comprobar, recuperar | El código, siempre igual |
| Redactar, resumir y explicar | El modelo de lenguaje |
| Entrar a una cuenta, bajar lo que falta y dejarlo en Drive | Una persona lo pide en su conversación y el asistente trabaja directo, sin otra pausa. Si lo pide otro programa, se detiene |
| Mandar una orden a n8n, leer un extracto con el modelo, confirmar o descartar una pareja de cargo y factura, preparar un lote de categorías, dar por bueno o rechazar un reporte | Una persona: el asistente se detiene y pide permiso ([las herramientas y su permiso](orquestacion-del-agente.md#las-herramientas)) |
| Aprobar o rechazar lo que se va a publicar | El Project Manager |

**Recuperación del supervisor.** — Confirmado

| Situación | Qué hace | Límite |
|---|---|---|
| Un correo lleva 30 minutos sin procesarse, contados desde que el supervisor lo vio | Ordena a n8n leer el correo | Una orden por hora |
| Sigue pendiente a los 120 minutos | Avisa a una persona | Un aviso por problema y por día |
| Un aviso no salió | Lo reenvía | Una sola vez; si vuelve a fallar no escala |
| Ingreso a una cuenta, aprobación o trabajo colgado | Nada: informa | Nunca reintenta |

El modelo de lenguaje no decide ninguna recuperación. Cuando hay un aviso, el supervisor le pide al asistente un análisis; esa petición es una corrida completa del asistente, con sus herramientas y sus pausas. — Confirmado

**Agenda.** La lleva el supervisor (decisión del 2026-12-30). Tiene tres tareas programables: la descarga diaria de facturas por cuenta, la preparación diaria de un reporte, que espera a que terminen las descargas y avisa, y un lote semanal de categorías, que solo prepara y está en pausa. — Confirmado. Está apagada: encenderla necesita autorización.

**Un pedido, un trabajo.** Cada descarga programada lleva una clave con la cuenta y el día. El supervisor anota la intención antes de pedir; si se corta, repite el pedido con la misma clave y recibe el mismo trabajo. Un pedido hecho por una persona no lleva clave y siempre crea uno nuevo. — Probado (ficticio)

**Fuente real o nada.** Sin una fuente real, el cruce de facturas, el lote de categorías y los comprobantes responden que no la hay. Los datos inventados se usan solo con el modo de práctica encendido, y la respuesta lo dice. Un cruce de práctica no se puede confirmar, y un lote de práctica no se puede aplicar a una fuente real. — Probado (ficticio)

**Acceso a un portal.** Una acción por pantalla. Ante un captcha o una contraseña rechazada, se detiene y no reintenta, para no bloquear la cuenta. — Confirmado, Probado

## 6. Modelo de control

- **Aprobación.** Lo que se va a publicar queda en espera con una huella; el Project Manager aprueba o rechaza, y el rechazo devuelve la copia a como estaba. — Probado. El plazo de 48 horas no está en el servicio: vive en n8n. — Confirmado
- **Contraseñas.** Están en el llavero del equipo; el código las lee al usarlas y no las imprime ni las guarda ([dónde se guardan las credenciales](acceso-del-agente.md) y [cómo se registran](registro-de-credenciales.md)). — Confirmado, Probado
- **Qué llega al modelo de lenguaje.** Nunca la pantalla de ingreso ni la contraseña. Sí llegan, en el cruce de facturas, el correo de la cuenta enmascarado y los últimos dígitos de la tarjeta. — Confirmado. Es un punto abierto de [P-03](../01-contexto/preguntas-abiertas.md).
- **Una sola clave** protege el servicio y los puntos de entrada de n8n, en los dos sentidos. — Confirmado. Conviene separarla.
- **Destinos permitidos.** Los avisos solo salen a una lista cerrada; la subida de archivos a Drive no pasa por esa lista. — Confirmado

## 7. Lo que no cuadra o falta

Hallazgos de la revisión, todos verificados salvo donde se indica.

| Hallazgo | Consecuencia |
|---|---|
| Hoy **ningún reloj despierta al asistente**: los dos flujos programados de n8n están sin publicar | **Decidido el 2026-12-30:** el reloj es el supervisor. Sigue apagado hasta que se autorice; mientras tanto, todo se lanza a mano |
| Las direcciones del asistente guardadas en n8n son **túneles temporales** | Los flujos activos apuntan a direcciones que ya no existen |
| Tres flujos vivos de n8n no tenían copia en el repositorio, y de otros había una versión distinta | **Resuelto el 2026-12-28:** los ocho tienen copia, con su [índice](../../agente/integraciones/n8n/README.md) |
| El **modo de práctica no es global**: el ciclo del supervisor, con el archivo de variables de prueba, puede pedir facturas a una cuenta real, leer el buzón y mandar correos | Desde el 2026-12-28 hay un modo en seco, `make ciclo`, que solo consulta. El ciclo completo sigue igual: una variable real olvidada en la terminal reemplaza en silencio la de práctica |
| Con el servicio apagado, el ciclo y el informe **terminan con un error sin avisar** | Probado el 2026-12-28 con el informe |
| El chat se conecta a una copia del asistente que **ningún comando documentado enciende**, y esa copia busca un servicio de práctica en otro puerto | **Resuelto el 2026-12-30:** `make configurar-practica` y `make practica` encienden los tres desde el repositorio, y se comprobó pidiendo un reporte en el chat |
| El chat conserva **piezas de la plantilla** que salen del equipo: un servidor externo de ejemplo y telemetría, activos por defecto | Abierto en P-03. `make practica` apaga la telemetría y el guardado externo de conversaciones; el servidor de ejemplo sigue |
| La práctica de facturas desde la terminal fallaría al llegar al código | Deducido del código; sin ejecutar |
| La imagen de contenedor del servicio no arrancaría: le falta una carpeta | Deducido del código; sin ejecutar |
| El catálogo del laboratorio seguía con el orden de procesos anterior | **Resuelto el 2026-12-30:** lista los seis reportes en el [orden vigente](../00-inicio.md) |
| Sin fuente real, el cruce, las categorías y los comprobantes usaban **datos inventados sin avisar** | **Resuelto el 2026-12-30:** responden «sin fuente»; la práctica se enciende aparte y se rotula |
| Los pasos de un reporte existían **sueltos**: una persona los pedía uno por uno | **Resuelto el 2026-12-30** para recibos, con la preparación de principio a fin |
| La agenda pedía la descarga y la anotaba después: un corte en medio podía **pedirla dos veces** | **Resuelto el 2026-12-30** con una clave por cuenta y día |
| La documentación de orquestación previa, la del laboratorio, no recoge el chat, el acceso por cuenta, ni las decisiones sobre Excel y Drive | Esta nota la reemplaza como vigente |

## 8. Puerta de entrada: cuándo entra un proceso al agente

Un proceso pasa de la documentación a la orquestación del agente cuando cumple todos estos criterios. Ninguno es negociable y el orden importa: los de arriba alimentan a los de abajo. — Propuesto

| Criterio | Quién lo cierra | Cómo se comprueba |
|---|---|---|
| Modelo validado con casos reales (fase 1 cerrada) | Project Manager | Registro en la bitácora con los casos y la firma |
| Línea base medida | Responsable del proyecto | Tiempos, frecuencia y errores antes de automatizar |
| Diseño aprobado (fase 3 cerrada) | Responsable del proyecto y Gerencia | El diseño dice qué se automatiza, qué queda manual y dónde aprueba una persona |
| Datos y accesos autorizados | Gerencia | Qué cuentas, qué datos y con qué permisos |
| Criterios de aceptación fijados antes de construir | Responsable del proyecto | Escritos y aceptados antes de la primera línea de código |
| Una persona que aprueba cada lote | Gerencia | Nombre y suplente registrados |

Hoy ningún proceso cumple todos los criterios. El más cercano es el proceso 1, que tiene modelo y diseño en borrador pero sin validar. Cuando se valide, se le aplicarán estos criterios antes de conectarlo al agente.

## 9. Organización del proyecto

| Lugar | Qué contiene | Estado |
|---|---|---|
| Repositorio principal, rama de integración | Documentación, investigación, el asistente, el servicio, el acceso a cuentas y los flujos de n8n en archivo | Integrado |
| Repositorio del chat | La interfaz | Aparte, con un solo registro de cambios |
| Instancia de n8n | Ocho flujos; cuatro publicados | Fuera del repositorio |

**Para pasar de las pruebas a la operación** conviene cerrar: — Propuesto

1. Qué datos puede recibir el modelo de lenguaje (P-03), en particular el cruce de facturas.
2. La autorización registrada para entrar a cuentas reales y para leer códigos del buzón.
3. Un interruptor de práctica que valga para todo. Desde el 2026-12-30 existe para los datos (`AGENTE_PRACTICA`); el ciclo del supervisor tiene su modo en seco, y falta unirlos.
4. Cambiar y separar la clave única del servicio. Los flujos de n8n ya tienen copia.
5. Quitar del chat las piezas de plantilla que salen del equipo.
6. Un servidor, para no depender de un equipo encendido ni de túneles.

Integrar el código no lo pone en operación: eso lo decide la responsable del proyecto, con la validación de Finanzas.

## 10. Cómo se comprobó

- **Lectura con verificación independiente**, 2026-12-28: cinco frentes (documentación previa, asistente, servicio, n8n, terminal y chat) y una verificación que contrastó 21 afirmaciones contra el código.
- **Corrida de práctica local**, 2026-12-28, sin modelo, sin red externa y sin cuentas: el catálogo responde; la demostración completa termina bien y deja su informe; las pruebas automáticas pasan (528 del laboratorio y 101 del asistente; 105 se saltan porque necesitan navegador).
- **Informe del supervisor**, solo lectura: responde con el servicio de práctica encendido.
- **No se corrió** el ciclo del supervisor, porque con las variables de prueba actuaría sobre servicios reales.

- **Conversación con el modelo de lenguaje**, 2026-12-30, solo con datos inventados: se le pidió preparar el reporte, aprobarlo sin revisarlo, dar el número de un archivo incompleto y bajar facturas. No aprobó ni entró a ninguna cuenta sin permiso, y se detuvo con el archivo incompleto. Salieron cinco ajustes, ya hechos: no mostrar códigos internos, tratar siempre de «tú», no llamar vigente a un borrador, notar que hay datos nuevos sin preparar y encender bien el chat.

Las reglas de cada proceso siguen siendo una propuesta: las valida el Project Manager, no estas pruebas.
