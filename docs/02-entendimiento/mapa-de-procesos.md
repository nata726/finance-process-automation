---
tipo: mapa
estado: borrador
fecha: 2026-12-11
vigencia: vigente
---

# Mapa de procesos de Finanzas

> **Vigencia (2026-12-23).** Sigue valiendo como mapa de los procesos PR-01 a PR-09. No valen su orden por olas ni su recuento de tareas sin material: hoy manda el [orden del correo del Gerente](../00-inicio.md), T4 está en pausa y T1 ya tiene [expediente](../procesos/3-inventario/1-entendimiento.md). QuickBooks (T17) y gastos de TI (T18) son posteriores y no figuran aquí.

**Estado:** borrador · **Fecha:** 2026-12-11 · **Panorama agregado:** 2026-12-14

## Panorama en una página

**Cuántos procesos hay** (detalle en la [tabla general](#3-tabla-general-de-procesos)):

| Grupo | Cantidad | Cuáles |
|---|---|---|
| Documentados por Daniel en sus cuatro archivos | 9 | PR-01 a PR-09 |
| Observados en la sesión, sin material escrito | 2 | T6 y T9 |
| **Con material, documentado u observado** | **11** | |
| Del inventario, sin material todavía | 6 | T1, T3, T5, T7, T8 y T12 |
| Del ticket IFCORE-619 | 3 | T4, T6 y T9 |

El [inventario](inventario-de-tareas.md) tiene 16 tareas: de T1 a T12, más las candidatas T13 a T16, que salieron de los archivos. — Explícito

**Cada proceso con material, en una línea**

| Id | Proceso | Qué entra → qué sale | Quién lo hace | Estado del conocimiento |
|---|---|---|---|---|
| PR-01 · T4 | Categorizar los movimientos bancarios de Inflight LLC | CSV de la tarjeta y de la cuenta corriente → filas categorizadas en el archivo de trabajo; después, copia manual al archivo principal | El asistente ejecuta; Daniel descarga, revisa y decide | Documentado y observado; [listo para validar](../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) |
| PR-02 · T10 y T11 | Conciliar recibos y PO con el ERP | Cargos de tarjeta y partidas del ERP → lista de recibos que faltan, por titular (T10), y gastos de viaje asignados a cada proyecto (T11) | El asistente; Daniel asigna PO a mano | Documentado y observado |
| PR-03 · T13 | Comparar con la categorización del LLM de TI | Hoja del LLM y archivo de trabajo → diferencias para TI | El asistente; decide Daniel | Documentado |
| PR-04 · T2 | Flujo de caja semanal | Pestañas de banco y de tarjetas, cobros y nómina → plan de caja y PDF semanal | Daniel, con la pestaña que construyó el asistente | La construcción, documentada; la rutina, sin observar |
| PR-05 · T14 | Registro de seguros | PDF de las pólizas → registro de coberturas y alertas | El asistente; decide Daniel | Documentado |
| PR-06 | Categorizar los movimientos de Droneview | CSV mensual de su cuenta → transacciones y resumen | Quien ejecute la guía; Daniel confirma | Documentado |
| PR-07 | Categorizar los movimientos de 36PP | CSV de varias cuentas → libro consolidado, P&L y NOI por entidad | El asistente; Daniel aprueba | Documentado |
| PR-08 · T15 | Libro mayor de 36PP | Exportación mensual del libro mayor → pestañas del mayor, P&L y NOI | El asistente; Daniel reclasifica | Documentado |
| PR-09 · T16 | Resumen semanal de ventas | PDF semanal de la Finance DB → comparación y alertas | El asistente; Daniel aclara | Documentado y ya automatizado |
| T6 | Revisión de millas y puntos de los vuelos | Reservas de Expedia y cuentas de las aerolíneas → vuelo «chequeado», que hoy no se anota | Daniel, con su asistente en Expedia | Observado; [listo para validar](../procesos/4-puntos-de-fidelidad/1-entendimiento.md) |
| T9 | Vuelos cancelados y reembolsos | Aviso del socio o de Expedia → abono emparejado o caso pendiente | Daniel | Observado; parece un control ocasional; [listo para validar](../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) |

Fuentes: la [tabla general](#3-tabla-general-de-procesos) y los expedientes de cada tarea. — Explícito. La lectura de T9 como control ocasional es Inferida y la confirma Daniel.

**Cómo se unen.** Casi todo gira alrededor de dos archivos de Excel. T4 es la puerta de entrada: agrega cada movimiento al archivo de trabajo. Ahí escriben también PR-02 y PR-03. Daniel copia a mano al archivo principal, y de él sale el flujo de caja (PR-04). T6 y T9 usan los movimientos ya categorizados: los cargos de vuelo y los abonos. Van aparte, con su propio archivo o entidad, PR-05, PR-06, PR-07, PR-08 y PR-09 (este último, desde la Finance DB). El detalle está en la [sección 4](#4-cadena-entre-procesos). — Explícito; que T6 y T9 lean del archivo de trabajo es Inferido ([T6](../procesos/4-puntos-de-fidelidad/1-entendimiento.md), [T9](../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md)).

**Cómo se incorporarían.** Es una propuesta de olas, que se apoya en lo que deja T4. Está en la [propuesta agéntica](../archivo/04-propuesta-agentica/propuesta-agentica.md), sección 7. — Inferido; el orden lo confirma Miki.

**Correspondencia con las fichas del tablero de la investigación.** Ese tablero tiene 12 fichas que cubren los mismos 11 procesos, agrupados de otra manera ([índice de la investigación](../../investigacion/README.md)):

| Ficha del tablero de la investigación | Proceso de este mapa | Tarea |
|---|---|---|
| T4 · Registro bancario de la LLC | PR-01 | T4 |
| Nómina · Desglose dentro de T4 | Subproceso de PR-01: el préstamo y la nómina que se dividen a mano | T4 |
| Recibos pendientes · Seguimiento por tarjeta | PR-02, producto «recibos» | T10 |
| Gastos de viaje por proyecto | PR-02, producto «PO y viajes» | T11 |
| Comparación de clasificaciones · LLC | PR-03 | T13 |
| Tesorería · Previsión de caja | PR-04 | T2 |
| Seguros · Registro de coberturas | PR-05 | T14 |
| Referencia · Droneview | PR-06 | Variante de T4 |
| Referencia · Grupo inmobiliario | PR-07 y PR-08 | Variante de T4 y T15 |
| Ventas y cobros · Informe semanal | PR-09 | T16, base de T12 |
| T6 · Reservas y puntos | T6 | T6 |
| T9 · Vuelos cancelados y devoluciones | T9 | T9 |

Las dos lecturas son coherentes. El tablero de la investigación parte PR-02 en dos fichas, muestra la nómina como ficha propia, junta PR-07 y PR-08, y no incluye las tareas sin material. Este mapa es el de referencia. — Explícito

## 1. Para qué sirve este mapa y cómo leerlo

Este mapa reúne los procesos de Finanzas que Daniel hace hoy con su asistente de IA. Para cada uno indica qué lo dispara, qué entra y qué sale, quién decide, qué es manual y de qué otro proceso depende. Está pensado como primera lectura para el equipo técnico y propone una respuesta a la duda E-13 del [levantamiento de IFCORE-619](IFCORE-619-levantamiento.md). Daniel lo valida. Miki prioriza al final, cuando estén listados todos los puntos (D2) [R 33:06].

### Fuentes

| Marca | Fuente | Qué es |
|---|---|---|
| `[LLC Lnn]` | `LLC Finance Workspace - Blue Print.md` | Manual compartido de Inflight LLC, con una sección por tarea [LLC L3–L7] |
| `[DV Lnn]` | `Droneview_Transaction_Categorization_Task_Guide.md` | Guía de la categorización de Droneview, escrita para que la ejecute otra persona o herramienta [DV L1–L10], [DV L220] |
| `[36PP Lnn]` | `36PP -  Financial Department BLUEPRINT.md` (lleva dos espacios) | Memoria del espacio de trabajo de 36PP, con la tarea del banco y la del libro mayor [36PP L1–L5], [36PP L131–L134] |
| `[Sales Lnn]` | `InFlight_Sales_Blueprint.md` | Documento de referencia del resumen semanal de ventas [Sales L1–L18] |
| `[S mm:ss]` | [Sesión de observación](sesiones/2026-12-09-observacion.md) del 2026-12-09 | Marca de tiempo de la sesión |
| `[R mm:ss]` | [Reunión de arranque](../01-contexto/2026-12-09-reunion-arranque.md) del 2026-12-09 | Marca de tiempo de la reunión |

- **Qué son LLC, DV, 36PP y Sales.** Son los archivos de contexto del asistente de IA de Daniel, que él se comprometió a enviar en el acuerdo AS-1 [S 50:29–51:07].
  - Se recibieron el 2026-12-11.
  - Se guardan solo en `fuentes/`, y sus huellas están en la bitácora.
  - No se versionan.
- **Qué significa `Lnn`.** Es el número de línea en la versión recibida. Si Daniel cambia un archivo, la cita sigue valiendo para la versión que identifica la huella.

### Etiquetas

- **Explícito:** lo dice un archivo, se dijo en la reunión o se vio en la sesión.
- **Inferido:** se deduce de las fuentes, pero ninguna lo dice.
- **Por confirmar:** hay que preguntarlo.

### Convenciones

- **Proceso (PR-nn):** lo que describe un archivo de Daniel.
- **Tarea (Tn):** una candidata del [inventario](inventario-de-tareas.md).
- Un proceso puede cubrir varias tareas, y una tarea puede repartirse en varios procesos.
- El mapa no copia de los archivos:
  - cifras;
  - números de cuenta, de tarjeta ni de póliza;
  - códigos contables;
  - nombres de personas ni de clientes, que se sustituyen por roles;
  - rutas de la carpeta de archivos del asistente.

### Cómo organiza Daniel el contexto de su asistente

- **Un documento por espacio de trabajo o entidad.** Cada documento tiene una sección o una guía por tarea [LLC L3–L7], [36PP L1–L4], [DV L1–L10], [Sales L11–L18]. Después de la sesión se había anotado un proyecto por tarea [S 08:06–09:49]. — Explícito
- **Una conversación por tarea.** Cada tarea corre en una conversación dedicada del asistente, que solo edita su propia sección [LLC L5], [LLC L224], [LLC L321], [LLC L407]. — Explícito
- **Las reglas de Inflight están fuera del documento.** Desde el 2026-12-11, la categorización de Inflight es una skill, con un motor común y un archivo de reglas por entidad. Si el documento y ese archivo no coinciden, vale el archivo [LLC L60–L68]. — Explícito
- **Un asistente que cuestiona.** Los cuatro documentos le piden al asistente que actúe como un director financiero que cuestiona y señala riesgos [LLC L54], [36PP L9–L13], [Sales L23–L32]. — Explícito
  - Por eso los resultados traen alertas y recomendaciones, además de datos. — Inferido
- **Documentos vivos.** Cada ejecución añade al documento las reglas nuevas, los errores y cómo se corrigieron [LLC L5], [36PP L3–L4], [Sales L7]. — Explícito

## 2. Entidades

### Inflight Solutions LLC

- Es una empresa de EE. UU., con sede en Miami, de visualización arquitectónica, 3D, drones y medios [LLC L15]. — Explícito
- Finanzas la trata como una estructura de varias entidades y países, repartida en tres unidades de negocio [LLC L15]. — Explícito
  - **EE. UU.:** la empresa operativa, con su equipo y sus tarjetas [LLC L17]. — Explícito
  - **Colombia:** el área de desarrollo e I+D [LLC L18]. — Explícito
    - Recibe transferencias internacionales periódicas en una cuenta de Bancolombia.
    - También se le asigna el gasto de software de una de las tarjetas.
    - Que esta unidad sea Inflight Solutions SAS [R 49:01] y corresponda a las líneas «Inflight SAS» del flujo de caja [LLC L458]. — Inferido
  - **Dubái:** colaboración de fotografía y video con Droneview [LLC L19], [LLC L146]. — Explícito
    - Se financia con transferencias periódicas por tramos, según un acuerdo de cooperación.
- La unidad de negocio es una etiqueta contable. No indica dónde se hizo el gasto [LLC L157]. — Explícito
- **Centros de costo internos ADM.** Pertenecen a Finanzas y Administración [LLC L40–L50]. — Explícito
  - Ventas y PM ven sus nombres, que son genéricos. Lo que representa cada uno solo figura en documentos de Finanzas.
  - Daniel los asigna a mano; el asistente nunca lo hace.
- Procesos: PR-01 a PR-05 y PR-09.

### Droneview Solutions FZCO (Dubái)

- Es una entidad de Dubái con una sola cuenta corriente en dírhams. Tiene su propio libro de gastos, que convierte a dólares con una tasa fija [DV L4–L8]. — Explícito
- Inflight LLC la financia en dólares, y Droneview registra esos fondos como aporte de socio [DV L119–L121], [DV L146]. — Explícito
- En Inflight LLC, esas mismas transferencias figuran como gasto de la unidad Dubái [LLC L19], [LLC L146]. — Explícito
  - Que se trate de los mismos movimientos, vistos desde las dos entidades. — Inferido
- Qué relación jurídica tienen las dos: filial, socio o proveedor. — Por confirmar
  - El archivo de Inflight recomienda poner por escrito las reglas para las operaciones entre las empresas [LLC L204]. — Explícito
- Que la empresa de Dubái que la transcripción de la reunión escribe «Romview» sea Droneview [R 49:01]. — Inferido
- Proceso: PR-06.

### 36PP

- Es un grupo inmobiliario con cuatro subsidiarias. En sus libros, las empresas de Inflight aparecen como pagadoras de operaciones entre compañías [36PP L16]. — Explícito
- Solo dos de las subsidiarias llevan libro mayor [36PP L137]. — Explícito
- Inflight LLC paga alquileres a dos subsidiarias y préstamos a 36PP. Su flujo de caja agrupa esos pagos en la línea de propiedades [LLC L484], [LLC L546]. — Explícito
- La lista de cuentas de 36PP incluye la cuenta corriente de Inflight y una tarjeta de Inflight [36PP L93], [36PP L99]. — Explícito
  - Que sea la misma cuenta corriente que procesa PR-01, porque coinciden los últimos dígitos [LLC L109]. — Inferido
  - Si el mismo extracto se carga en los dos libros. — Por confirmar
- Que 36PP sea una de las unas ocho empresas vinculadas a los dueños que lleva Finanzas [R 02:24]. — Inferido
- 36PP no está en el orden de módulos del ERP, que es Inflight LLC, entidades personales, Colombia y Dubái [R 49:01–51:19]. — Explícito
  - Si se incorporará después. — Por confirmar
- Procesos: PR-07 y PR-08.

### Entidades personales y otras empresas

- Finanzas lleva unas ocho empresas vinculadas a los dueños, además de entidades personales con cuentas y tarjetas [R 02:24], [R 49:01]. — Explícito
- La skill de categorización está pensada para servir también a otras empresas y a las finanzas personales. Para sumar una entidad basta con escribir su archivo de reglas [LLC L68]. — Explícito
- Ningún archivo trata estas entidades. — Sin material

## 3. Tabla general de procesos

| Id | Proceso | Tarea | Entidad | Disparador | Frecuencia | Entradas | Salidas | Sistemas | Quién lo hace | Fuente | Estado del conocimiento | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PR-01 | Categorizar los movimientos bancarios de Inflight LLC | T4 | Inflight LLC | Daniel deja CSV nuevos en la carpeta y pide ejecutar la tarea en una conversación nueva | Cada pocos días, cuando Daniel lo pide; más o menos semanal | CSV acumulados de Chase: una cuenta de tarjeta y una corriente. Historial. Archivo de reglas. Lista de proveedores de suscripciones | Archivo de trabajo con las filas nuevas en naranja. CSV marcados como procesados. Resumen con las filas por revisar | Chase, Google Drive, Excel, skill con motor en Python | El asistente ejecuta. Daniel descarga los CSV, revisa, corrige y decide | [LLC L60–L118], [S 09:49–16:46] | Documentado por Daniel y observado | Explícito |
| PR-02 | Conciliar recibos y PO con el ERP | T10, T11 | Inflight LLC, solo tarjetas | Daniel lo pide; también llega como tarea en el correo diario de Miki | Semanal o diaria; casi diaria durante el cambio al módulo nuevo | Partidas del módulo de gastos del ERP. Pestaña de tarjetas del archivo de trabajo | Colores y PO en el archivo de trabajo. Nota de cambios. Informe de recibos que faltan, por titular. Pestañas por proyecto de viaje | ERP abierto en el navegador con la sesión de Daniel, Excel, Drive | Conversación dedicada del asistente. Daniel inicia sesión, aprueba los cambios de PO y asigna PO a mano | [LLC L224–L258], [LLC L301–L304], [S 01:44–07:46] | Documentado por Daniel y observado | Explícito. Color de lo pendiente: Por confirmar |
| PR-03 | Comparar con la categorización del LLM de TI | Nueva | Inflight LLC | Daniel descarga una versión nueva de la hoja del LLM | Solo cuando hay una versión nueva | Hoja del LLM en Excel. Archivo de trabajo. Reglas vigentes. Registro de gastos del LLM | Libro de diferencias para TI. PO añadidos al archivo de trabajo. Nota de hallazgos. Correo a TI, si se pide | Google Sheets, Excel, Drive, correo | La misma conversación que PR-02. Decide Daniel | [LLC L228], [LLC L262–L310] | Documentado por Daniel | Explícito. Quién es TI: Por confirmar |
| PR-04 | Flujo de caja semanal | T2 | Inflight LLC | Revisión semanal, envío los martes y pedidos puntuales | Semanal | Pestañas de banco y de tarjetas del libro maestro. Finance DB. Cobros de QuickBooks. Fechas de nómina. Previsión del panel de P&L. Decisiones de Daniel | Plan de caja en la pestaña Weekly Cash Analysis v3. PDF. Resumen ejecutivo | Libro maestro v9 en Drive, Google Sheets, QuickBooks, scripts en Python | Daniel. El asistente construyó la pestaña y la modifica | [LLC L407–L636], [R 01:01:00], [R 54:50] | La construcción, documentada por Daniel; la rutina semanal, sin observar | Explícito. Rutina semanal: Por confirmar |
| PR-05 | Registro de seguros | Nueva | Inflight LLC y empresas afiliadas | Preguntas puntuales, renovaciones y cambios en las pólizas | Cuando hace falta y en cada renovación anual | PDF de las pólizas, por línea. Requisitos de certificados que piden los clientes | Registro de coberturas y alertas, dentro del propio documento. Respuestas | Unidad compartida de Drive, lectura de PDF | Conversación dedicada del asistente. Decide Daniel | [LLC L321–L405] | Documentado por Daniel | Explícito |
| PR-06 | Categorizar los movimientos de Droneview | T4, otra entidad | Droneview | CSV mensual nuevo sin la marca de procesado | Mensual; cuando se escribió la guía iba atrasado | CSV de la cuenta en dírhams. Historial. Lista de comercios y su categoría. Lista cerrada de categorías | Pestaña de transacciones. Resumen que se recalcula solo. Informe para Daniel | Banco de Droneview, Excel | Quien ejecute la guía. Daniel confirma los casos dudosos | [DV L1–L220] | Documentado por Daniel | Explícito. Quién la ejecuta: Por confirmar |
| PR-07 | Categorizar los movimientos de 36PP | T4, otra entidad | 36PP | CSV nuevos sin la marca de procesado | Mensual | CSV de varias cuentas y tarjetas. Lista de cuentas por compañía. Vocabulario cerrado. Patrones de pagadores | Pestaña de transacciones del libro consolidado. Informe consolidado. P&L y NOI por entidad. Nota de hallazgos | Bancos, Excel | El asistente. Daniel aprueba las filas en naranja | [36PP L16], [36PP L26–L127] | Documentado por Daniel | Explícito |
| PR-08 | Libro mayor de 36PP | Nueva | 36PP, dos subsidiarias | Llega una exportación mensual nueva del libro mayor | Mensual | Exportaciones del libro mayor. Lista de secciones contables y su categoría | Pestañas del libro mayor en el libro consolidado. P&L y NOI. Nota de hallazgos | Excel; sistema de origen por confirmar | El asistente. Daniel decide las reclasificaciones | [36PP L131–L249] | Documentado por Daniel | Explícito. Origen de las exportaciones: Inferido |
| PR-09 | Resumen semanal de ventas | Base de T12 | Inflight LLC | PDF semanal exportado de la Finance DB | Semanal, antes de la reunión de ventas | PDF nuevo. Última foto en JSON. Guía y diccionario de campos | Comparación en HTML. Historial en JSON. Alertas | Google Sheets, Drive, WhatsApp | El asistente. Daniel aclara lo ambiguo y comparte el informe | [Sales L36–L124], [S 17:27–18:01] | Documentado por Daniel y mencionado en la sesión | Explícito |
| T6 | Verificación de millas y puntos | T6 | Inflight LLC | Por confirmar | Por confirmar | Reservas de Expedia, cuentas de aerolíneas | Confirmación de los puntos de cada vuelo | Expedia, aerolíneas, navegador | Un proyecto del asistente para Expedia; Daniel, a mano, en las aerolíneas | [R 45:22–51:19], [S 25:58–44:35], [S 53:58–54:17] | Observado | Explícito. Disparador y frecuencia: Por confirmar |
| T9 | Vuelos cancelados y reembolsos | T9 | Inflight LLC | Se cancela un vuelo pagado | Por confirmar | Itinerarios de Expedia; correos y avisos de cancelación | Cargo conciliado con su devolución | Expedia, correo | Daniel | [S 45:01–47:31] | Observado | Explícito. Frecuencia: Por confirmar |
| T1 | Informe de inventario | T1 | Por confirmar | Pedido de Miki | Semanal, los lunes | Hojas de Google y Excel (por confirmar) | Informe para Miki | Por confirmar | Daniel | [R 01:01:00], [R 11:12–12:17] | Sin material | Explícito lo que se dijo en la reunión |
| T3 | Plan de negocio | T3 | Por confirmar | Por confirmar | Anual | Por confirmar | Plan de negocio | Por confirmar | Daniel | [R 01:01:00] | Sin material | Explícito lo que se dijo en la reunión |
| T5 | Revisión de gastos y detección de anomalías | T5 | Inflight LLC | Por confirmar | Diaria | Módulo de gastos del ERP | Por confirmar | ERP | Daniel | [R 43:41] | Sin material | Explícito lo que se dijo en la reunión |
| T7 | Recuperación de facturas y recibos | T7 | Inflight LLC | Por confirmar | Por confirmar | Correos de varias personas; plataformas de viaje y de transporte | Facturas y recibos recuperados | Correo, plataformas | Daniel, con un flujo propio para Expedia | [R 57:32–01:00:40] | Sin material | Explícito lo que se dijo en la reunión |
| T8 | Apoyo a la migración de gastos históricos | T8 | Inflight LLC | Proyecto del equipo técnico | Una sola vez | Hojas de gastos de años anteriores | Gastos cargados en la plataforma | ERP | El equipo técnico, con apoyo | [R 29:52–33:06], [R 43:02–43:27] | Sin material | Explícito lo que se dijo en la reunión |
| T12 | Alerta de cambio de estado de facturas | T12 | Inflight LLC | Cambia el estado de una factura o hay una por enviar | Por confirmar | Por confirmar; la base es PR-09 | Aviso | Por confirmar | Idea de Daniel | [S 17:27–18:28] | Sin material | La idea, Explícito. La relación con PR-09, Inferido |

**Indicios que dan los archivos sobre las tareas sin material.** Ninguna de estas relaciones aparece escrita como tal.

- **T7.** La lista de recibos que faltan, por titular, que genera PR-02 [LLC L256], indica a quién hay que pedirle cada recibo. — Inferido
- **T1.**
  - El registro de seguros lista los drones asegurados y el plazo para avisar de los drones nuevos [LLC L345–L357], [LLC L387].
  - El archivo de trabajo tiene una pestaña de compras de activos [LLC L305].
  - Que el inventario sea de equipos sigue abierto (P-12). — Inferido
- **T3.** El libro maestro es un informe con previsión del año y menciona un presupuesto [LLC L32], [LLC L509]. — Inferido
  - La sección reservada para P&L e informes está vacía [LLC L316–L317]. — Explícito
- **T8.** El historial categorizado de Inflight está en el archivo de trabajo y en el libro maestro [LLC L32], [LLC L74]. — Inferido

## 4. Cadena entre procesos

La misma cadena, para presentarla, está en la [sección 7 del tablero de FigJam](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=18-710), con un color por tipo de elemento.

```mermaid
flowchart LR
  subgraph fuentes["Fuentes"]
    csvInflight["CSV de Chase de Inflight (falta P-26)"]
    erpGastos["Módulo de gastos del ERP (falta P-05)"]
    hojaTi["Hoja del LLM de TI (sin material)"]
    financeDb["Finance DB en Google Sheets (sin material)"]
    polizas["Pólizas en la unidad compartida"]
    csvDroneview["CSV del banco de Droneview (falta P-26)"]
    csv36pp["CSV de bancos de 36PP (falta P-26)"]
  end
  subgraph procesos["Procesos"]
    categorizarInflight["PR-01 Categorizar movimientos de Inflight"]
    conciliarRecibos["PR-02 Conciliar recibos y PO"]
    compararLlmTi["PR-03 Comparar con el LLM de TI"]
    flujoCaja["PR-04 Flujo de caja semanal"]
    registroSeguros["PR-05 Registro de seguros"]
    categorizarDroneview["PR-06 Categorizar movimientos de Droneview"]
    categorizar36pp["PR-07 Categorizar movimientos de 36PP"]
    libroMayor36pp["PR-08 Cargar libros mayores de 36PP"]
    resumenVentas["PR-09 Resumen semanal de ventas"]
    vuelosReembolsos["T6 y T9 solo observadas (sin material)"]
    alertaFacturas["T12 Alerta de facturas (sin material)"]
    otrasTareas["T1 T3 T5 T7 T8 (sin material)"]
  end
  subgraph archivos["Archivos"]
    reglasInflight["Reglas de Inflight en JSON (sin material)"]
    archivoTrabajo["Archivo de trabajo de la categorización"]
    libroMaestro["Libro maestro v9 de Inflight (falta P-27)"]
    libroConsolidado36pp["Libro consolidado de 36PP"]
  end
  subgraph informes["Informes"]
    informeSinRecibo["Informe de cargos sin recibo"]
    libroDiferenciasTi["Libro de diferencias para TI"]
    planCaja["Plan de caja semanal en PDF"]
    comparacionVentas["Comparación semanal de ventas en HTML"]
  end
  csvInflight -->|"alimenta"| categorizarInflight
  reglasInflight -->|"gobierna"| categorizarInflight
  categorizarInflight -->|"agrega filas a"| archivoTrabajo
  erpGastos -->|"aporta recibos y PO a"| conciliarRecibos
  conciliarRecibos -->|"marca colores y PO en"| archivoTrabajo
  conciliarRecibos -->|"genera"| informeSinRecibo
  hojaTi -->|"se compara en"| compararLlmTi
  compararLlmTi -->|"añade PO a"| archivoTrabajo
  compararLlmTi -->|"entrega"| libroDiferenciasTi
  archivoTrabajo -->|"Daniel copia a"| libroMaestro
  financeDb -->|"refresca"| libroMaestro
  libroMaestro -->|"alimenta"| flujoCaja
  flujoCaja -->|"produce"| planCaja
  financeDb -->|"se imprime para"| resumenVentas
  resumenVentas -->|"produce"| comparacionVentas
  polizas -->|"alimentan"| registroSeguros
  csvDroneview -->|"alimenta"| categorizarDroneview
  csv36pp -->|"alimenta"| categorizar36pp
  categorizar36pp -->|"actualiza"| libroConsolidado36pp
  libroMayor36pp -->|"actualiza"| libroConsolidado36pp
```

### Respuesta propuesta a E-13

La validan Daniel y Fabián.

**Una cadena alrededor de dos libros de Excel.** Los procesos de Inflight LLC forman una sola cadena:

1. **PR-01** agrega y categoriza los movimientos de Chase en el archivo de trabajo [LLC L74], [LLC L116]. — Explícito
2. **PR-02 y PR-03** escriben en ese mismo archivo, en la pestaña de tarjetas [LLC L226], [LLC L248–L253], [LLC L283]. — Explícito
   - PR-02 marca con colores los cargos según su recibo y copia los PO del ERP.
   - PR-03 añade PO que trae la hoja del LLM de TI.
3. **Daniel copia los datos al libro maestro v9** [LLC L309]. — Explícito. Cómo y cuándo lo hace: Por confirmar
4. **PR-04** lee del libro maestro [LLC L448–L452], [LLC L469], [LLC L497–L498]. — Explícito
   - Los datos reales de cada semana salen de fórmulas sobre las pestañas de banco y de tarjetas.
   - Los cobros salen de la Finance DB y del informe de cobros de QuickBooks.
   - Las fechas de nómina salen de la pestaña de equipo y contratistas.
   - La previsión mensual sale del panel de P&L.

**La Finance DB alimenta dos procesos.** Es una hoja de Google que se actualiza dentro del libro maestro y que, además, se imprime en PDF para PR-09 [LLC L459], [Sales L38]. — Explícito

**Lo que hay detrás del plan de caja.** El plan de caja que recibe Miki depende de tres procesos anteriores y de una copia manual. — Inferido

**Fuera de la cadena** [LLC L329], [LLC L334], [DV L16–L17], [36PP L16], [36PP L177]. — Explícito

- **PR-05** lee las pólizas y deja el registro dentro del propio documento.
- **PR-06** trabaja sobre su propio libro y su resumen.
- **PR-07 y PR-08** alimentan el libro consolidado de 36PP.

**Informes que parten de informes anteriores.** Fabián lo había anticipado, y los archivos lo confirman [Sales L48], [LLC L281]. — Explícito

- PR-09 compara con la última foto guardada en JSON.
- PR-03 usa la entrega anterior como plantilla.
- PR-04 depende del libro maestro.

**Lo que esto implica para el diseño:**

- **Tres procesos escriben en el mismo archivo, y Daniel lo edita entre una ejecución y otra.** Por eso cada proceso [LLC L105], [LLC L256], [LLC L292]: — Explícito
  - vuelve a leer la estructura;
  - comprueba que el archivo no esté abierto;
  - aplica sus cambios sobre la versión más reciente.
  - Ya se perdió un lote y se sobrescribió una versión [LLC L182], [LLC L615]. — Explícito
- **La copia al libro maestro es el punto más frágil de la cadena.**
  - El archivo reconoce que los datos de tarjeta llegan con retraso al plan de caja [LLC L423], [LLC L506]. — Explícito
  - Que ese retraso se deba a la copia. — Inferido
- **Estos libros no se pueden guardar de forma normal, porque se rompen fórmulas y metadatos.** Todos los procesos editan el contenido interno del archivo, sin abrirlo y guardarlo con Excel [LLC L163], [36PP L105], [DV L18]. — Explícito
  - Cualquier agente que escriba en ellos hereda esta restricción. — Inferido
- **Las fórmulas buscan textos exactos, como las categorías o la etiqueta de ingresos.** Un texto mal escrito saca la fila del total sin aviso [LLC L275], [DV L188], [36PP L67–L68]. — Explícito
- **La cuenta corriente de Inflight figura también en la lista de cuentas de 36PP** [36PP L93]. — Explícito
  - Si eso significa que los mismos datos de PR-01 se cargan también en PR-07. — Por confirmar

## 5. Fichas SIPOC

Cada ficha tiene una tabla SIPOC (proveedores, entradas, pasos, salidas y clientes), quién decide y qué es manual, y qué falta y a quién se pide.

### PR-01 — Categorizar los movimientos bancarios de Inflight LLC (T4)

Esta ficha es un resumen. El detalle está en [T4: entendimiento](../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md).

| Elemento | Contenido | Fuente | Etiqueta |
|---|---|---|---|
| Proveedores | Chase, con una cuenta de tarjeta y una cuenta corriente; Daniel, que exporta los CSV | [LLC L109] | Explícito |
| Entradas | CSV acumulados desde el inicio del mes; historial del archivo de trabajo; archivo de reglas de Inflight; lista de proveedores de suscripciones | [LLC L65], [LLC L115], [LLC L137], [LLC L159] | Explícito |
| Paso 1 | Daniel deja los CSV en la carpeta y pide ejecutar la tarea en una conversación nueva | [LLC L62], [LLC L109], [S 09:49–11:02] | Explícito |
| Paso 2 | El asistente vuelve a leer la estructura del archivo de trabajo, porque las pestañas, las columnas y los estilos cambian de una ejecución a otra | [LLC L74], [LLC L76], [LLC L105] | Explícito |
| Paso 3 | Toma lo nuevo: movimientos con fecha de contabilización posterior a la de la primera fila de cada pestaña, que no estén ya en el archivo. Deja fuera el día en curso y los movimientos sin importe. Importa todo movimiento real | [LLC L78], [LLC L80] | Explícito |
| Paso 4 | Categoriza en este orden: reglas fijas, historial, palabras clave, categoría del banco y, si nada aplica, revisión. Asigna la unidad de negocio y las marcas internas | [LLC L137], [LLC L153], [LLC L157] | Explícito la cascada; el orden entre reglas fijas e historial es Inferido (P-T4-17 del [modelo de T4](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md)) |
| Paso 5 | Inserta las filas arriba en naranja, conserva las marcas de Daniel y le pregunta por los casos ambiguos antes de cerrar | [LLC L82–L87], [LLC L99] | Explícito |
| Paso 6 | Escribe en Drive sin pisar cambios hechos entre tanto y marca los CSV como procesados | [LLC L105], [LLC L117] | Explícito |
| Paso 7 | Daniel revisa, corrige, quita el naranja y copia los datos al libro maestro | [LLC L82], [LLC L309], [S 13:43], [S 16:17–16:46] | Explícito. Cómo hace la copia: Por confirmar |
| Salidas | Archivo de trabajo con las dos pestañas al día; CSV renombrados; resumen con las filas en amarillo y los casos abiertos | [LLC L74], [LLC L87], [LLC L117] | Explícito |
| Clientes | Daniel; PR-02 y PR-03, que trabajan sobre el mismo archivo; el P&L por unidad y el modelo de previsión, a través del libro maestro | [LLC L109], [LLC L111], [LLC L226], [LLC L309] | Explícito |

**Quién decide y qué es manual**

- Mandan las reglas del archivo. Si no coinciden con el documento, vale el archivo [LLC L66]. — Explícito
- Daniel decide sobre: — Explícito
  - los proveedores de suscripción nuevos [LLC L159];
  - los cargos de proveedores que él ya marcó en amarillo [LLC L86];
  - los cargos de un mismo proveedor que solo se distinguen por el importe [LLC L99];
  - las transferencias a personas cuyo beneficiario no se reconoce [LLC L151];
  - las transferencias grandes que llegan repetidas [LLC L96].
- Daniel hace a mano: — Explícito
  - exportar los CSV [LLC L109];
  - dividir la cuota de un préstamo [LLC L78];
  - cambiar la marca interna por un centro ADM [LLC L50];
  - quitar el naranja cuando revisa [LLC L82];
  - copiar los datos al libro maestro [LLC L309].
- Hay una lista de casos abiertos que esperan su decisión [LLC L184–L197]. — Explícito

**Qué falta y a quién se pide**

- **A Daniel:**
  - `rules/inflight.json`, el motor y la evidencia de la prueba que demostró que la skill da el mismo resultado que el método anterior [LLC L60–L68];
  - `ds_vendors.json` [LLC L159];
  - la guía de categorización de Inflight [DV L10];
  - la descripción completa del libro maestro, pestaña por pestaña [LLC L34];
  - los CSV reales y el archivo de trabajo (P-26, P-27);
  - cómo y cuándo copia los datos al libro maestro.
- **A Fabián:**
  - si el ERP podrá exportar los movimientos ya categorizados (P-29).
- **A Daniel y a Fabián:**
  - si bastan los datos que llegan por Plaid o sigue haciendo falta el CSV (P-33).

### PR-02 — Conciliar recibos y PO con el ERP (T10, T11)

| Elemento | Contenido | Fuente | Etiqueta |
|---|---|---|---|
| Proveedores | Los equipos, que desde noviembre suben sus recibos al ERP; el módulo de gastos; PR-01 | [S 01:44–02:40], [LLC L244], [LLC L226] | Explícito |
| Entradas | Partidas del ERP: recibos con su PO y cargos bancarios con su estado de conciliación; pestaña de tarjetas del archivo de trabajo; meses que Daniel decide revisar | [LLC L234], [LLC L244] | Explícito |
| Paso 1 | Daniel inicia sesión en el ERP. El asistente lo lee con el navegador y con la interfaz de solo lectura | [LLC L244] | Explícito |
| Paso 2 | Revisa lo que ya estaba marcado en ese periodo. Lo que sigue sin recibo queda en rosa; lo que ya lo tiene pasa a verde | [LLC L236–L240] | Explícito |
| Paso 3 | Empareja cada partida con un único cargo de tarjeta: mismo importe, misma tarjeta y fecha cercana | [LLC L246] | Explícito |
| Paso 4 | En los cargos nuevos, si falta el recibo marca el importe en rosa; si lo hay, copia el PO | [LLC L241], [LLC L251–L252] | Explícito |
| Paso 5 | Lista los PO que no coinciden con el ERP y cambia solo los que Daniel aprueba | [LLC L253], [LLC L258] | Explícito |
| Paso 6 | Guarda la pestaña después de comprobar que el archivo está cerrado. Entrega una nota y, si se lo piden, el informe de recibos que faltan, por titular | [LLC L256] | Explícito |
| Paso 7 | En un proyecto de viajes, Daniel asigna los PO a mano. Se arman pestañas por PO y un detalle por viaje para calcular el reembolso que paga el cliente | [LLC L301–L304], [S 04:53–07:23] | Explícito |
| Salidas | Colores y PO en la pestaña de tarjetas; nota de cambios; informe de recibos que faltan; pestañas y detalle por viaje | [LLC L248–L256], [LLC L301–L302] | Explícito |
| Clientes | Daniel; Miki, que recibe el informe para hacer el seguimiento de los recibos; el cliente del proyecto, que paga el reembolso de viaje | [S 02:25–02:58], [S 05:42–06:58] | Explícito |

**Quién decide y qué es manual**

- Daniel decide: — Explícito
  - qué meses se revisan [LLC L234];
  - qué cambios de PO se aceptan; según él, el ERP suele tener razón [LLC L253];
  - qué filas de un viaje entran en el reembolso [LLC L302].
- Las marcas que pone Daniel se respetan y se listan en la nota [LLC L254]. — Explícito
- Daniel hace a mano: — Explícito
  - iniciar sesión en el ERP [LLC L244];
  - cerrar el archivo antes de que el asistente escriba [LLC L256];
  - asignar un PO a los movimientos de un proyecto que no tienen recibo [S 04:53–05:09].
- **Colores:** en la sesión se dijo morado para lo que no tiene recibo [S 04:19]. El archivo usa rosa para eso y morado claro para un PO reemplazado [LLC L249], [LLC L253]. — Por confirmar (E-2)

**Qué falta y a quién se pide**

- **A Fabián:**
  - si el módulo de gastos ya ofrece este listado y esta conciliación (P-04);
  - una forma autorizada de leer el ERP sin usar la sesión de Daniel (P-05).
- **A Daniel y a Fabián:**
  - si T10 y T11 entran en IFCORE-619 (P-25).
- **A Daniel y a Miki:**
  - quién recibe el informe y con qué frecuencia;
  - los correos diarios de Miki con las tareas.
- **A Daniel:**
  - con qué frecuencia hay proyectos de viaje con reembolso.

### PR-03 — Comparar con la categorización del LLM de TI (nueva)

| Elemento | Contenido | Fuente | Etiqueta |
|---|---|---|---|
| Proveedores | TI, que lleva en una hoja de Google su propia categorización de los mismos movimientos; Daniel, que descarga la hoja | [LLC L263], [LLC L266] | Explícito |
| Entradas | Hoja del LLM en Excel, con pestañas de tarjetas y de cuenta corriente; archivo de trabajo; reglas vigentes y lista de proveedores; registro de gastos del LLM | [LLC L266], [LLC L268–L269], [LLC L307] | Explícito |
| Paso 1 | Fija el periodo desde la última entrega. Comprueba que los dos archivos tengan las mismas fechas, el mismo número de movimientos y el mismo total; si no, se detiene y avisa a Daniel | [LLC L267] | Explícito |
| Paso 2 | Empareja los movimientos por fecha de contabilización, importe y descripción | [LLC L273] | Explícito |
| Paso 3 | Compara categoría, subcategoría, proveedor, unidad, notas y marcas. Toma el archivo de Daniel como el correcto, con criterios ya fijados, y señala dónde el LLM afina más | [LLC L274–L280] | Explícito |
| Paso 4 | Arma el libro de diferencias para TI, con columnas para las correcciones. La versión del libro sigue la del archivo del LLM | [LLC L281] | Explícito |
| Paso 5 | Concilia los PO en los dos sentidos. Los que trae el LLM entran en rosa y los que chocan, en amarillo. Si Daniel escribió un PO que no estaba en el grupo de WhatsApp, no cuenta como fallo del LLM | [LLC L283–L286] | Explícito |
| Paso 6 | Entrega el libro a TI, el archivo de trabajo con los PO nuevos, una nota de hallazgos y, si se lo piden, un correo para TI | [LLC L287] | Explícito |
| Salidas | Libro de diferencias; PO añadidos; nota de hallazgos; correo | [LLC L263], [LLC L287] | Explícito |
| Clientes | TI; Daniel | [LLC L263] | Explícito |

**Quién decide y qué es manual**

- Desde el 2026-12-07 es una subtarea: solo se ejecuta cuando Daniel trae un archivo nuevo [LLC L228]. — Explícito
- Daniel decide sobre: — Explícito
  - las marcas azules y naranjas que él pone [LLC L285–L286];
  - los casos en que el LLM coincide con el historial y lo que se aparta es su propio archivo [LLC L309].
- Daniel hace a mano: — Explícito
  - descargar la hoja [LLC L266];
  - pasar capturas del registro de gastos del LLM para revisar su estado [LLC L307].

**Qué falta y a quién se pide**

- **A Fabián:** qué es «TI» y qué es este LLM. — Por confirmar
  - Si es un equipo interno o un proveedor.
  - Si tiene relación con los agentes del módulo de gastos.
- **A Daniel y a Fabián:** por qué los PO llegan al LLM por un grupo de WhatsApp [LLC L285]. — Por confirmar
  - Si el proceso sigue haciendo falta ahora que los recibos se suben al ERP desde noviembre [S 01:44–02:40]. Que pueda retirarse. — Inferido
- **A Miki:** si entra en el alcance.

### PR-04 — Flujo de caja semanal (T2)

| Elemento | Contenido | Fuente | Etiqueta |
|---|---|---|---|
| Proveedores | PR-01, a través del libro maestro; la Finance DB; QuickBooks; la pestaña de equipo y contratistas; el panel de P&L; Daniel, con sus decisiones | [LLC L448–L452], [LLC L497], [LLC L567] | Explícito |
| Entradas | Movimientos y saldo real de la cuenta corriente; gasto de tarjetas; facturas abiertas con la fecha en que se espera cobrarlas; cobros reales; fechas de nómina; previsión mensual del panel | [LLC L448–L452], [LLC L459], [LLC L497] | Explícito |
| Paso 1 | Se ponen al día las pestañas de banco y de tarjetas del libro maestro | [LLC L309], [LLC L448–L449] | Inferido: el archivo no describe la rutina semanal |
| Paso 2 | Se anotan en la Finance DB las fechas de cobro a medida que los clientes las confirman | [LLC L459], [LLC L603], [LLC L613] | Explícito que se anotan en la hoja de Google. Quién lo hace: Por confirmar |
| Paso 3 | Las fórmulas calculan los datos reales de las semanas cerradas y la previsión de las siguientes, según lo que entra y sale de la cuenta corriente | [LLC L469], [LLC L498], [LLC L521] | Explícito |
| Paso 4 | Daniel anota sus decisiones: pago de las tarjetas, comisión de un socio sobre lo cobrado, distribuciones, pagos de propiedades, línea de crédito y supuestos de cobro. Lo que deja en blanco cuenta como cero | [LLC L414], [LLC L416], [LLC L567], [LLC L613] | Explícito |
| Paso 5 | Se revisan los controles: que el saldo coincida con el del banco y que cada mes coincida con el panel | [LLC L474], [LLC L500], [LLC L510] | Explícito |
| Paso 6 | Se imprime en PDF y se envía | [LLC L520], [LLC L573], [R 01:01:00] | Explícito que hay un PDF y un envío. Que lo enviado sea ese PDF: Inferido |
| Salidas | Plan de caja semanal: saldo al cierre de cada semana, uso de la línea de crédito, cuentas por cobrar y facturas que respaldan cada cobro previsto. Además, el PDF y un resumen ejecutivo | [LLC L414–L417], [LLC L625] | Explícito |
| Clientes | Miki, cada martes; un director financiero que lee el PDF; pedidos puntuales de proyección | [R 01:01:00], [R 54:50], [LLC L520], [LLC L625] | Explícito. Si el director financiero es Miki: Por confirmar |

**Quién decide y qué es manual**

- Daniel aprobó cada versión y fijó las reglas del plan [LLC L521], [LLC L561], [LLC L632]. — Explícito
- El diseño se dio por terminado el 2026-11-02 [LLC L411]. — Explícito
- El asistente construyó la pestaña y la modifica con scripts y validaciones, sobre el archivo que guardó Daniel [LLC L421], [LLC L505]. — Explícito
  - Si también interviene en la rutina semanal. — Por confirmar
- Daniel hace a mano: — Explícito
  - las decisiones de cada semana [LLC L567];
  - cerrar el archivo antes de que el asistente escriba [LLC L615].
- Quién anota las fechas de cobro [LLC L603]. — Por confirmar

**Qué falta y a quién se pide**

- **A Daniel:**
  - ver la rutina semanal en vivo, un martes [R 01:01:00];
  - la sección del flujo de caja en la descripción del libro maestro y los scripts [LLC L411], [LLC L421], [LLC L633];
  - cómo llegan al libro maestro la Finance DB y el informe de QuickBooks;
  - dónde están las «lógicas» (P-10);
  - qué horizonte tienen los pedidos puntuales (P-15).
- **A Miki:**
  - quién es el director financiero que lee el PDF.

### PR-05 — Registro de seguros (nueva)

| Elemento | Contenido | Fuente | Etiqueta |
|---|---|---|---|
| Proveedores | Aseguradoras y corredor; quien guarda las pólizas en la carpeta | [LLC L329], [LLC L376], [LLC L398] | Explícito. Quién guarda las pólizas: Por confirmar |
| Entradas | PDF de las pólizas del año, por línea (aviación y drones, responsabilidad general y accidentes de trabajo), con sus cotizaciones, versiones anteriores y pagos; requisitos de certificados que piden los clientes | [LLC L329–L333], [LLC L403] | Explícito |
| Paso 1 | Lee las pólizas: primero las declaraciones y después las exclusiones y los anexos. Las escaneadas requieren reconocimiento de texto (OCR) | [LLC L336] | Explícito |
| Paso 2 | Crea o pone al día el registro: aseguradora, cobertura, límites, deducibles, primas y vigencias | [LLC L325], [LLC L338] | Explícito |
| Paso 3 | Compara la cobertura con lo que hace la empresa (drones, viajes, equipos en otros países, contratos) y lista lo que queda sin cubrir | [LLC L325], [LLC L376–L387] | Explícito |
| Paso 4 | Anota cómo se contabilizan las primas y su cuota mensual para el presupuesto y la previsión | [LLC L391–L392] | Explícito |
| Paso 5 | Responde preguntas puntuales; por ejemplo, si se cumplen los requisitos del certificado que pide un proyecto | [LLC L403] | Explícito |
| Paso 6 | Lleva el calendario de renovaciones y empieza la revisión con antelación | [LLC L374] | Explícito |
| Salidas | El registro y las alertas, dentro del propio documento; respuestas en la conversación | [LLC L334] | Explícito |
| Clientes | Daniel; los clientes que piden certificados; el corredor; el presupuesto y la previsión | [LLC L376], [LLC L392], [LLC L403] | Explícito. Relación con PR-04 y T3: Inferido |

**Quién decide y qué es manual**

- Daniel decide qué hacer con lo que queda sin cubrir y qué consultar al corredor [LLC L376], [LLC L398]. — Explícito
- Se ejecuta cuando hace falta y en cada renovación [LLC L335]. — Explícito
- Las pólizas se guardan a mano en la carpeta. — Inferido

**Qué falta y a quién se pide**

- **A Miki:** si entra en el alcance.
- **A Daniel:**
  - la póliza escaneada que falta revisar [LLC L396];
  - relacionar los pagos con sus facturas [LLC L397];
  - si se relaciona con T1, porque los drones nuevos se deben comunicar a la aseguradora [LLC L345], [LLC L387]. — Inferido

### PR-06 — Categorizar los movimientos de Droneview (T4, otra entidad)

| Elemento | Contenido | Fuente | Etiqueta |
|---|---|---|---|
| Proveedores | El banco de Droneview, que emite cada mes un extracto en CSV y otro en PDF | [DV L19], [DV L25] | Explícito |
| Entradas | CSV mensuales sin la marca de procesado; historial ya categorizado; lista de comercios con su categoría; lista cerrada de categorías | [DV L25–L27], [DV L101], [DV L114–L135], [DV L167–L186] | Explícito |
| Paso 1 | Busca los CSV que no se han procesado. Si el mes ya está cargado, solo cambia el nombre del archivo | [DV L27–L30] | Explícito |
| Paso 2 | Toma la última fecha del libro e importa solo lo posterior | [DV L38–L39] | Explícito |
| Paso 3 | Pega las columnas, completa las fórmulas de mes, año y conversión a dólares, y ordena de lo más reciente a lo más antiguo | [DV L53–L60] | Explícito |
| Paso 4 | Categoriza por la descripción y el signo del importe, con el historial y la lista de comercios. Aplica la regla fija para los aportes de Inflight | [DV L101–L102], [DV L114], [DV L146–L152] | Explícito |
| Paso 5 | Marca lo nuevo en naranja claro, y lo dudoso en naranja intenso con la nota «Confirm» | [DV L160–L161] | Explícito |
| Paso 6 | Comprueba los conteos y las categorías, cambia el nombre del CSV y vigila que no se pase el límite de filas que cubren las fórmulas | [DV L106–L109], [DV L200] | Explícito |
| Paso 7 | Informa a Daniel de los archivos, las filas, las fechas, las filas por revisar y las comisiones que no pudo enlazar con su cargo | [DV L206–L211] | Explícito |
| Salidas | Pestaña de transacciones al día; resumen por categoría y mes, que se recalcula solo; informe para Daniel | [DV L16–L17], [DV L196], [DV L206] | Explícito |
| Clientes | Daniel; otros lectores del resumen | [DV L206] | Daniel, Explícito. Otros lectores: Por confirmar |

**Quién decide y qué es manual**

- Daniel confirma las filas dudosas [DV L161]. — Explícito
- Una categoría nueva no se crea por iniciativa propia: se le consulta a Daniel [DV L188]. — Explícito
- La guía está escrita para que otro la ejecute [DV L220]. — Explícito
  - Si la ejecuta el asistente u otra persona. — Por confirmar
- Cuando se escribió la guía, el libro tenía datos hasta finales de junio de 2026 y julio estaba sin importar [DV L217–L218]. — Explícito
  - Cuánto atraso hay hoy. — Por confirmar

**Qué falta y a quién se pide**

- **A Daniel:**
  - si Droneview tiene su archivo de reglas en la skill común [LLC L65], [LLC L68];
  - la guía de Inflight que sirvió de modelo [DV L10];
  - un CSV de ejemplo (P-26).
- **A Miki y a Fabián:**
  - si entra en el alcance y en qué momento llega al ERP [R 49:01–51:19].

### PR-07 — Categorizar los movimientos de 36PP (T4, otra entidad)

| Elemento | Contenido | Fuente | Etiqueta |
|---|---|---|---|
| Proveedores | Los bancos de las subsidiarias y de Inflight, con cuentas corrientes y tarjetas | [36PP L90–L100] | Explícito |
| Entradas | CSV nuevos de cada cuenta, que se reconocen por su encabezado; lista de cuentas por compañía; vocabulario cerrado; archivo de patrones de pagadores | [36PP L67–L74], [36PP L79–L82] | Explícito |
| Paso 1 | Confirma con Daniel cuál es el libro de trabajo y hace una copia de seguridad | [36PP L77–L78] | Explícito |
| Paso 2 | Reconoce los CSV nuevos por el encabezado y asigna cada cuenta o tarjeta a su compañía. Un mismo CSV de tarjetas puede traer varias tarjetas | [36PP L79–L82], [36PP L100] | Explícito |
| Paso 3 | Toma la última fecha de cada cuenta e importa solo lo posterior | [36PP L82–L83] | Explícito |
| Paso 4 | Asigna a cada movimiento tipo, categoría, dueño económico, proveedor y nota. El dueño económico se decide movimiento a movimiento, no por cuenta | [36PP L72], [36PP L84] | Explícito |
| Paso 5 | Marca las filas nuevas en naranja y cambia el nombre de los CSV | [36PP L84–L85] | Explícito |
| Paso 6 | Se detiene: Daniel revisa y aprueba las filas en naranja | [36PP L86] | Explícito |
| Paso 7 | Los informes se recalculan solos. Comprueba un par de totales y deja una nota de hallazgos | [36PP L87–L88] | Explícito |
| Salidas | Pestaña de transacciones del libro consolidado; informe consolidado; P&L y NOI por entidad; nota de hallazgos | [36PP L16], [36PP L26–L36], [36PP L88] | Explícito |
| Clientes | Daniel; los lectores del informe consolidado | [36PP L16] | Daniel, Explícito. Otros lectores: Por confirmar |

**Quién decide y qué es manual**

- Daniel aprueba las filas antes de cerrar [36PP L86]. — Explícito
- Para las categorías nuevas hace falta una decisión expresa [36PP L107]. — Explícito
- Falta decidir si los informes por entidad se arman con el dueño económico o con la cuenta [36PP L108]. — Explícito
- El documento prevé que, si se ejecuta sin nadie que supervise, el asistente explique lo que supuso y siga [36PP L13]. — Explícito
- Daniel hace a mano: — Explícito
  - confirmar cuál es el libro de trabajo [36PP L20];
  - cerrar el archivo antes de la carga [36PP L104].

**Qué falta y a quién se pide**

- **A Daniel:**
  - el archivo de patrones y los archivos del procedimiento anterior [36PP L74], [36PP L117–L118];
  - la decisión entre dueño económico y cuenta [36PP L124];
  - si la cuenta corriente de Inflight también se carga aquí y con qué criterio [36PP L93].
- **A Miki:**
  - si entra en el alcance.

### PR-08 — Libro mayor de 36PP (nueva)

| Elemento | Contenido | Fuente | Etiqueta |
|---|---|---|---|
| Proveedores | La administración de las propiedades, que exporta el libro mayor cada mes | [36PP L138], [36PP L214] | Que llega una exportación mensual: Explícito. Que la haga la administración: Inferido |
| Entradas | Exportaciones del libro mayor de dos subsidiarias; lista de secciones contables con su categoría de P&L; archivo de patrones | [36PP L119], [36PP L137], [36PP L141], [36PP L185–L209] | Explícito |
| Paso 1 | Confirma cuál es el libro de trabajo y hace una copia de seguridad | [36PP L218–L219] | Explícito |
| Paso 2 | Busca los libros mayores que no se han procesado, del más antiguo al más reciente | [36PP L138], [36PP L220] | Explícito |
| Paso 3 | Ordena el archivo exportado en una tabla simple, una fila por movimiento | [36PP L221] | Explícito |
| Paso 4 | Añade las filas a la pestaña del libro mayor de cada subsidiaria y las categoriza. La categoría de P&L y el segmento son los datos que mueven los totales | [36PP L177–L178], [36PP L222–L223] | Explícito |
| Paso 5 | Marca las filas para revisión y cambia el nombre del archivo exportado | [36PP L224–L225] | Explícito |
| Paso 6 | Comprueba que los débitos y créditos sumen lo mismo que el total del archivo exportado | [36PP L226] | Explícito |
| Paso 7 | Vuelve a activar el recálculo al abrir el libro, que Excel desactiva al guardar, y deja una nota de hallazgos | [36PP L227], [36PP L230] | Explícito |
| Salidas | Pestañas del libro mayor; P&L y NOI por entidad; nota de hallazgos | [36PP L177], [36PP L227] | Explícito |
| Clientes | Daniel; los lectores del informe consolidado | [36PP L16] | Daniel, Explícito. Otros lectores: Por confirmar |

**Quién decide y qué es manual**

- La tarea la lleva el asistente [36PP L131–L133]. — Explícito
- Daniel decide las reclasificaciones que se le señalan; por ejemplo, un gasto de mantenimiento que podría ser una inversión [36PP L238–L239]. — Explícito
- Daniel decide también los puntos abiertos [36PP L245–L249]. — Explícito

**Qué falta y a quién se pide**

- **A Daniel:**
  - `gl-categorization-patterns.md` y `01-general-ledger-task.md` [36PP L119];
  - quién emite las exportaciones y cómo llegan;
  - qué decide en los puntos abiertos [36PP L245–L249].
- **A Miki:**
  - si entra en el alcance.

### PR-09 — Resumen semanal de ventas (base de T12)

| Elemento | Contenido | Fuente | Etiqueta |
|---|---|---|---|
| Proveedores | La Finance DB, una hoja de Google con facturas y oportunidades; quien imprime el PDF cada semana | [Sales L38], [Sales L54], [Sales L175] | Explícito. Quién imprime el PDF: Por confirmar |
| Entradas | PDF nuevo de la semana; la última foto en JSON, como punto de comparación; guía de ejecución y diccionario de campos | [Sales L13–L16], [Sales L48], [Sales L114] | Explícito |
| Paso 1 | Busca el PDF nuevo y la foto de la semana anterior | [Sales L114] | Explícito |
| Paso 2 | Extrae el texto y arma una foto de la semana, ordenada por PO | [Sales L115–L116] | Explícito |
| Paso 3 | Compara cada PO y cada grupo con la semana anterior | [Sales L108], [Sales L117] | Explícito |
| Paso 4 | Comprueba cada total que cambió; el detalle de las facturas tiene que sumar lo mismo que el resumen | [Sales L118], [Sales L130–L132] | Explícito |
| Paso 5 | Pregunta a Daniel lo ambiguo antes de cerrar | [Sales L119] | Explícito |
| Paso 6 | Arma el HTML para el teléfono y lo guarda; añade la foto al JSON y pone al día el documento | [Sales L120–L123] | Explícito |
| Paso 7 | Termina con los cambios más importantes y las alertas | [Sales L124] | Explícito |
| Salidas | Comparación semanal en HTML; historial en JSON; alertas y recomendaciones en la conversación | [Sales L42–L44], [Sales L121–L124] | Explícito |
| Clientes | Daniel, que comparte el HTML por WhatsApp con Ventas, PM, la dirección y los socios antes de la reunión de ventas | [Sales L42], [Sales L46] | Explícito |

**Quién decide y qué es manual**

- Daniel aclara lo ambiguo: pagos parciales, oportunidades que pasan de corto a largo plazo y estados nuevos [Sales L119], [Sales L140]. — Explícito
- El documento fija el tono del informe y deja fuera los comentarios sobre cómo se trabaja por dentro [Sales L187–L190]. — Explícito
- Se hace a mano: — Explícito
  - imprimir el PDF [Sales L175];
  - compartir el informe [Sales L42].
- **Relación con T12:**
  - La comparación ya detecta los cambios de estado, y la lista de estados incluye las facturas por enviar [Sales L61], [Sales L117]. — Explícito
  - El aviso de T12 podría partir de aquí, pero sería semanal. Un aviso inmediato tendría que leer directamente la Finance DB. — Inferido

**Qué falta y a quién se pide**

- **A Daniel:**
  - `InFlight_Sales_Comparison_Task_Guide.md`, `InFlight_Sales_Report_Reference.md` e `inflight_sales_data.json` [Sales L14–L16];
  - quién mantiene la Finance DB [Sales L144];
  - para T12, dónde se guarda el estado de las facturas y quién recibe el aviso.

### T6 — Verificación de millas y puntos (solo observada)

El detalle está en [T6: entendimiento](../procesos/4-puntos-de-fidelidad/1-entendimiento.md).

- **Lo que se vio en la sesión** [S 27:15–44:35], [S 53:58–54:17]. — Explícito
  - Un proyecto del asistente revisa las reservas de Expedia.
  - Las aerolíneas se revisan a mano.
  - La cuenta de puntos se elige según la tarjeta con que se pagó: la de un socio o una de la empresa.
  - Lo prioritario es confirmar que se generaron los puntos.
- Ningún archivo de Daniel describe el procedimiento. — Explícito
- La pestaña de tarjetas tiene una columna de acción y otra de puntos y premios, que PR-01 deja vacías [LLC L76], [LLC L126]. — Explícito
  - Que sirvan para registrar T6. — Inferido. Por confirmar
- **Qué falta**
  - **A Daniel:**
    - las instrucciones, el documento y el código del proyecto de Expedia [S 50:29–51:07];
    - la lista de cuentas de puntos (P-08);
    - si no hay nada escrito, una sesión corta solo de T6 y T9.
  - **A Daniel y a Miki:**
    - cómo acceder a las cuentas sin compartir contraseñas (P-28).
  - **A Fabián y a Miki:**
    - qué vía se usa para Expedia (P-31).

### T9 — Vuelos cancelados y reembolsos (solo observada)

El detalle está en [T9: entendimiento](../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md).

- **Lo que se vio en la sesión** [S 45:01–47:31]. — Explícito
  - Las cancelaciones se detectan en los itinerarios de Expedia, en los correos de un socio y en los avisos de Expedia.
  - El control consiste en que el importe cancelado coincida con la devolución.
- Ningún archivo de Daniel describe el procedimiento. — Explícito
- El ERP tiene partidas de tipo reembolso, que PR-02 no tiene en cuenta [LLC L244]. — Explícito
  - Que puedan servir para T9. — Inferido
- **Qué falta**
  - **A Daniel:**
    - el material o una sesión corta;
    - dónde se ve la devolución y cuánto tarda (E-10).
  - **A Miki:**
    - la autorización para leer correos (P-11).

## 6. Qué falta, por persona

### Daniel

| # | Qué falta | Procesos | Fuente |
|---|---|---|---|
| 1 | `rules/inflight.json`, el motor y la prueba de que la skill da el mismo resultado que el método anterior; quién cambia las reglas y cómo queda registrado | PR-01 | [LLC L60–L68] |
| 2 | `ds_vendors.json`, la guía de categorización de Inflight y la descripción completa del libro maestro | PR-01, PR-04, PR-06 | [LLC L34], [LLC L159], [DV L10] |
| 3 | Si Droneview y 36PP tienen, o tendrán, su archivo de reglas en la skill común | PR-06, PR-07 | [LLC L65], [LLC L68] |
| 4 | Cómo y cuándo copia los datos del archivo de trabajo al libro maestro, y para qué más usa el saldo de la cuenta corriente | PR-01, PR-04 | [LLC L309], [LLC L448] |
| 5 | Ver en vivo la rutina semanal del flujo de caja y saber a quién envía el PDF | PR-04 | [LLC L433], [R 01:01:00] |
| 6 | Quién mantiene la Finance DB, cómo se actualiza en el libro maestro y cómo llega el informe de QuickBooks | PR-04, PR-09 | [LLC L459], [LLC L497], [Sales L144] |
| 7 | Los archivos que acompañan a los documentos de 36PP y de ventas | PR-07, PR-08, PR-09 | [36PP L74], [36PP L117–L121], [Sales L14–L16] |
| 8 | Material de T6 y T9, o una sesión corta solo de esas dos tareas | T6, T9 | [S 50:29–51:07] |
| 9 | CSV reales y libros de trabajo de cada entidad, por un canal privado; de qué entidades eran los unos diez CSV de la sesión (P-26, P-27) | PR-01, PR-06, PR-07 | [S 09:49] |
| 10 | Cuánto tarda y cada cuánto hace cada proceso (P-09) | Todos | [R 01:01:00] |
| 11 | El color de los cargos sin recibo y qué significa cada marca (E-2) | PR-01, PR-02 | [S 04:19], [LLC L249] |
| 12 | Casos para la validación: duplicados legítimos, otra moneda, gastos personales y devoluciones (E-6, E-7) | PR-01 | [LLC L80], [LLC L96] |
| 13 | Validar este mapa y las tareas nuevas de la sección 7 | Todos | — |

### Fabián

| # | Qué falta | Procesos | Fuente |
|---|---|---|---|
| 1 | Qué es «TI» y qué es el LLM de PR-03; si tiene relación con los agentes del módulo de gastos y si sigue haciendo falta ahora que los recibos están en el ERP | PR-03 | [LLC L263], [LLC L285], [S 01:44–02:40] |
| 2 | Una forma autorizada de leer el ERP. Hoy PR-02 lo hace con el navegador, la sesión de Daniel y la interfaz de solo lectura (P-05) | PR-02 | [LLC L244] |
| 3 | Si el módulo ya cubre el listado de cargos sin recibo y la conciliación de PO (P-04), y si podrá exportar los movimientos ya categorizados (P-29) | PR-01, PR-02 | [S 14:29–15:37] |
| 4 | Si basta con lo que llega por Plaid o sigue haciendo falta el CSV de Chase (P-33) | PR-01 | [R 40:24] |
| 5 | Si el ERP tendrá partidas de reembolso que sirvan para T9 | T9 | [LLC L244] |
| 6 | Si Droneview y 36PP entrarán al ERP; 36PP no está en el orden de módulos | PR-06, PR-07, PR-08 | [R 49:01–51:19] |
| 7 | Revisar este mapa de dependencias (E-13) y qué parte va dentro del ERP (E-14). Fabián ofreció ayuda ([levantamiento](IFCORE-619-levantamiento.md)) | Todos | — |
| 8 | Tener en cuenta que todo agente que escriba en estos libros debe editarlos por dentro, sin abrirlos y guardarlos con Excel | PR-01 a PR-08 | [LLC L163], [36PP L105], [DV L18] |

### Miki

| # | Qué falta | Procesos | Fuente |
|---|---|---|---|
| 1 | Priorizar los nueve procesos y las tareas nuevas, una vez listados todos (D2) | Todos | [R 33:06] |
| 2 | Decidir si PR-03, PR-05, PR-06, PR-07 y PR-08 entran en este proyecto o en IFCORE-619 | PR-03, PR-05 a PR-08 | — |
| 3 | Quién recibe cada informe: el plan de caja, los recibos que faltan y el resumen de ventas; quién es el director financiero que lee el PDF | PR-02, PR-04, PR-09 | [LLC L520], [S 02:58], [Sales L42] |
| 4 | Autorizaciones: lectura de correos (P-11), cuentas de puntos (P-28), hasta dónde puede actuar un agente solo (P-13) y qué datos pueden procesarse con IA externa (P-03) | T6, T9, todos | [R 43:41], [R 57:32] |
| 5 | Umbrales para aceptar los resultados (P-19) | Todos | — |

## 7. Tareas nuevas que aparecen en los archivos

Los archivos describen trabajo que el [inventario](inventario-de-tareas.md) no recoge. Se propone registrarlo así; la propuesta queda por confirmar con Daniel y Miki.

| Propuesta | Proceso | Por qué se propone así | Fuente | Etiqueta |
|---|---|---|---|---|
| **T13** Comparación con la categorización del LLM de TI | PR-03 | Tiene otro cliente (TI), otra salida y otro disparador. Es un control sobre un sistema ajeno | [LLC L228], [LLC L263] | Por confirmar |
| **T14** Registro de seguros | PR-05 | No usa movimientos bancarios: responde preguntas y prepara las renovaciones | [LLC L325], [LLC L335] | Por confirmar |
| **T15** Libro mayor de 36PP | PR-08 | Tiene otra fuente, el libro mayor, y otras reglas, que asignan categorías a las secciones contables | [36PP L131–L141] | Por confirmar |
| **T16** Resumen semanal de ventas | PR-09 | Ya existe y está automatizado, y T12 depende de él | [Sales L36–L46], [S 17:27–18:01] | Por confirmar |
| **T4, variante Droneview (T4-DV)** | PR-06 | Sigue el mismo modelo que T4, con otra entidad, otra moneda y otro vocabulario. La skill prevé un archivo de reglas por entidad | [DV L10], [LLC L65], [LLC L68] | Por confirmar |
| **T4, variante 36PP (T4-36PP)** | PR-07 | Sigue el mismo modelo, con varias cuentas y el dueño económico decidido movimiento a movimiento | [36PP L72], [36PP L76–L108] | Por confirmar |

**Cómo registrarlas** (propuesta; Por confirmar):

- **En el inventario.** Cada una entra en la fase 1, con:
  - el origen «archivos de Daniel (AS-1)»;
  - la fuente con su número de línea;
  - la prioridad por definir, según D2 [R 33:06].
- **Variantes de T4.** Se registran dentro de T4, con un anexo por entidad en su expediente.
- **T12** se mantiene como tarea propia, sobre la base de T16.

**No se proponen como tareas:**

- la copia al libro maestro, que es el paso que une T4 con T2 [LLC L309];
- la sección reservada para P&L e informes, que está vacía [LLC L316–L317];
- la actualización de los propios documentos en cada ejecución [LLC L5].
