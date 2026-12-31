---
tipo: sesion
estado: borrador
fecha: 2026-12-21
vigencia: vigente
---

# Sesión con el Project Manager: los reportes de la lista del Gerente — 2026-12-21

**Estado:** borrador. Contrastado con la transcripción el 2026-12-21. Falta que el Project Manager lo valide.

| Campo | Valor |
|-------|-------|
| Fecha y hora | lunes 2026-12-21, de 3:37 a 5:14 p. m., aproximadamente — Inferido de las dos transcripciones |
| Participantes | El Project Manager de Finanzas y Natalia — Explícito |
| Modalidad | Acompañamiento: él prepara cada reporte en pantalla y explica [15:39] |
| Relación con otras sesiones | Continúa la del [2026-12-18](2026-12-18-sesion-erp-quickbooks.md) |
| Fuentes | Transcripción del asistente de la reunión, entregada por Natalia el 2026-12-21. Se contrastó con la transcripción de Notta de la misma sesión y con un resumen escrito |

## Cómo leer este documento

- **Las marcas [hh:mm] son la hora del reloj** (15:39 es 3:39 p. m.), no el minuto de la grabación. Varias frases comparten la misma marca. **[Notta mm:ss]** es el minuto de la otra transcripción.
- **[R1] a [R7]** son las secciones de este documento. Se conservan porque otros documentos las citan.
- **Explícito:** lo dijo el Project Manager. **Explícito (pantalla):** sale de la descripción automática de lo que compartía, que puede tener errores. **Inferido** y **Por confirmar**, como siempre.
- No hay cifras ni nombres de personas. Las herramientas de asistente se nombran como «su asistente» y «otra herramienta de asistente».
- Qué hace falta para cada reporte está en [Qué necesitamos de cada reporte](../requisitos-por-reporte.md).

## Lo esencial

1. **Todo sale de categorizar cada transacción.** De ahí nacen el estado de resultados, el tablero y el análisis de caja; por eso el módulo de gastos es primordial para él [17:02–17:03]. — Explícito
2. **La mayor parte ya está automatizada, pero solo la tiene él.** Su objetivo es que esa automatización se pueda compartir; no sabe cómo [17:07]. — Explícito
3. **La meta es la semana siguiente:** que esos entregables no se hagan del todo a mano. Un paso pequeño vale; puso de ejemplo bajar los recibos de Adobe para reducir los faltantes [17:09]. — Explícito
4. **Natalia quedó en entregar el martes 22, hacia el mediodía,** la lista de lo que necesita, qué toca con Tecnología y qué se puede hacer o no, con su porqué [17:08–17:10]. — Explícito

```mermaid
flowchart LR
    banco["Movimientos del banco"] --> categorizar["Categorizar cada transacción"]
    modulo["Módulo de gastos"] --> categorizar
    categorizar --> libro["Archivo de categorización"]
    libro --> recibos["R2 Recibos pendientes"]
    libro --> activos["R3 Inventario"]
    libro --> puntos["R4 Puntos"]
    libro --> suscripciones["R5 Gastos de TI"]
    libro --> caja["R6 Caja semanal"]
    categorizar -.->|"Se quiere aplicar"| quickbooks["R1 Pendientes en QuickBooks"]
```

## De dónde sale la lista

Es un correo del Gerente con cinco preguntas: recibos pendientes por titular, transacciones sin categorizar en QuickBooks, inventario, puntos y gastos de TI [15:39–15:40], [16:08]. — Explícito (pantalla). El análisis de caja lo pidió aparte [16:59]. — Explícito
  - **Corrección (2026-12-23).** A las 16:59 el Project Manager recuerda un pedido anterior: el Gerente lo hizo en la reunión de arranque del 9, «cada semana, el martes», «hasta marzo». Los procesos 5 y 6 ya tienen expediente: [T18](../../procesos/5-gastos-de-ti/1-entendimiento.md) y [T2](../../procesos/6-caja-semanal/1-entendimiento.md). — Explícito

**De dónde salen los datos del módulo.** Los movimientos de las cuentas llegan al módulo por Plaid [Notta 00:26–00:51]. — Explícito; Notta escribe «Play»

## [R1] Transacciones sin categorizar en QuickBooks, por compañía

**Para qué sirve.** Muestra cuánto les falta por categorizar a los contadores externos a la fecha [15:40]. Categorizar en QuickBooks es trabajo de ellos, no del Project Manager [15:44]. — Explícito

**Paso a paso de hoy** — Explícito:

1. Entra a QuickBooks. Una sola cuenta suya da acceso a todas las compañías [15:41], [16:01].
2. Por cada compañía, abre los movimientos del banco pendientes, cuenta por cuenta [15:43], [15:47].
3. Anota en un Excel nuevo la compañía, la cuenta, el mes y cuántas hay [15:48].
4. Busca cada una en el módulo de gastos o en el Excel de esa compañía y anota la categoría que debería llevar [15:50–15:52], [15:56].
5. Si una cuenta está desconectada, lo anota con la última fecha de sincronización [15:54].
6. Guarda un archivo con todas las compañías [16:00–16:01].

**Compañías:** Inflight, 36Land, IFS, Palduro, Raskin y Grupo Somos. Las de propiedades tienen una sola cuenta corriente, salvo IFS, que también tiene tarjeta [15:51]. — Explícito

**De dónde sale la categoría.** Del módulo si la compañía ya lo tiene; si no, del Excel. Cuando haya módulo, se cambia la fuente [15:59–16:00]. Las propiedades y Grupo Somos siguen en Excel; el módulo de Grupo Somos está por desplegarse [15:56], [15:59]. — Explícito

**Lo que quiere:** que un agente entre a cada cuenta, elija la transacción, ponga el proveedor y la cuenta contable y la registre [15:43–15:45]. Si el proveedor no existe, hay que crearlo [15:44]. — Explícito

**Casos que aparecieron:**

- Un cargo figuraba en una tarjeta que ya no se usa y correspondía a otra; lo dejó anotado [15:46–15:49]. — Explícito
- El módulo tenía mal la categoría de un gasto y la corrigió antes de anotarla [15:50–15:51]. **La categoría del módulo no siempre es la buena:** solo sirve la ya revisada. — Explícito el caso; la regla, Inferido
- Dos compañías tenían el banco desconectado, así que no se sabe qué les falta [15:54], [15:57]. Es una falla de QuickBooks que no han podido resolver; reconecta el Gerente, que tiene la cuenta principal del banco [15:57]. — Explícito
  - **Discrepancia (2026-12-23).** Las capturas muestran un aviso de conexión en cinco de las seis compañías, no en dos. Lo recoge la [bitácora](../../00-bitacora.md), entrada del 2026-12-22 «Modelo de los cuatro primeros procesos y entrega al Project Manager». Daniel lo confirma. — Explícito (pantalla)
- Otra cuenta daba un error repetido al traer sus movimientos [15:43], [15:47]. — Explícito (pantalla)

**Frecuencia:** todos los lunes [16:01]. — Explícito. Una transcripción dice «Slack todos los lunes» y la otra solo «Todos los lunes» [Notta 23:43]: lo más probable es que «Slack» sea un error de reconocimiento. — Inferido. El canal queda **Por confirmar**.

**Conexión.** En el portal de desarrolladores de QuickBooks ya hay una aplicación en producción, hecha por el equipo técnico para facturas y presupuestos [15:43]. El Project Manager también tiene QuickBooks conectado a su asistente [15:42]. No sabe si hace falta otra aplicación [15:43]. — Explícito

- Dijo que el Líder técnico puede guiar en ese portal [15:42]. — Explícito
- En la página de inicio del portal había un aviso de un MCP de QuickBooks en fase beta [15:42]. — Explícito (pantalla). Qué permite está en el hallazgo técnico, al final de este documento.
- El tablero de herramientas internas de Tecnología ya tiene accesos a la facturación en QuickBooks, la sincronización de la base de finanzas y los gastos, entre otros [16:12]. — Explícito (pantalla)

## [R2] Recibos pendientes por titular de tarjeta

**Antes del reporte.** Ese día ya había subido los movimientos del banco; su asistente detectó los nuevos, preguntó por los dudosos y actualizó el archivo de categorización [16:05]. — Explícito

**Paso a paso de hoy** — Explícito:

1. Exporta todos los gastos del módulo en CSV [16:01–16:02].
2. Lo deja en una carpeta de Google Drive, que usa desde su escritorio [16:02–16:03], [16:11].
3. Le pide a su asistente que corra la tarea. El asistente compara el CSV con el archivo de categorización y pregunta si un PO no coincide [16:03–16:05].
4. Revisa las filas marcadas y corrige el color si sabe que el recibo sí está [16:12–16:15].
5. El asistente genera el reporte: resumen por titular y detalle de cada transacción, por mes [16:19–16:21]. Una persona puede tener dos tarjetas [16:21].

**Los colores** [16:07], [16:12–16:13], [16:19] — Explícito:

| Color | Qué significa |
|---|---|
| Rosado | No tiene recibo en el módulo |
| Verde | Antes era rosado y ya tiene recibo |
| Naranja | Lo nuevo, o lo que hay que revisar con Tecnología [Notta 34:09] |
| Amarillo | Lo revisa él, porque algo le llamó la atención |
| Blanco | Transacción nueva que ya tiene PO en el módulo; no hay que revisarla |
| Morado | Dijo que son los que no tienen recibo, igual que el rosado; quizá sea el mismo color. — Inferido. En pantalla también marcaba un PO corregido [16:06]. **Por confirmar** |

**Fallas del cruce que hace el módulo:**

- Un recibo subido ese día seguía como faltante. El módulo tomó la fecha de carga y no la del recibo, y el nombre del recibo no se parecía al del banco [16:14–16:19]. — Explícito
- El módulo solo propone un cruce si el gasto está a dos días o menos y supera un puntaje de parecido [16:16]. — Explícito (pantalla)
- Varias filas de la exportación traen un identificador interno donde va el PO, y hay cargos unidos a recibos de otro importe [16:08]. — Explícito (pantalla)
- Hay gastos marcados como cruzados sin ningún recibo adjunto [16:09]. — Explícito (pantalla)

**Qué peso le dio.** Cuando el módulo marca como faltante un recibo que ya subió, él avisa a Tecnología y vuelve a poner la fila en verde [16:14–16:15]. A eso no le dedicaría mucho, porque es algo pasajero; pidió que Natalia lo vea con el Líder técnico [16:15]. — Explícito. Corregir ese cruce no es la prioridad; bajar el recibo sí lo es [17:09]. — Inferido

**Estados del módulo.** «Esperando cargo» es un recibo que ya entró y todavía no tiene su cargo del banco [16:14]. — Explícito

**Lo que quiere:** bajar este reporte desde el módulo; ya lo pidió a Tecnología [16:21]. Mientras tanto no deja su Excel [16:19]. — Explícito

## [R3] Inventario de activos fijos

**Paso a paso de hoy** — Explícito:

1. Una skill suya saca del archivo de categorización todas las compras de activos, de la cuenta corriente y de las tarjetas [16:23].
2. Comprueba que cada compra esté en el archivo de inventario [16:24].
3. Una compra de varias unidades se convierte en una fila por unidad [16:28].
4. Completa a mano la subcategoría, el estado y la ubicación. Lo llama trabajo totalmente manual [16:27–16:28].
5. Con otra herramienta de asistente genera el reporte en PDF [16:37].

**Compras de Amazon** — Explícito:

```mermaid
flowchart LR
    cargo["Ve un cargo de Amazon"] --> entrar["Entra a Amazon a mano"]
    entrar --> buscar["Busca el pedido por fecha y valor"]
    buscar --> factura["Descarga la factura"]
    factura --> carpeta["La guarda con el número de pedido"]
    carpeta --> detalle["El asistente lista cada artículo"]
    detalle --> separar["Separa por oficina si hace falta"]
    separar --> inventario["Copia al inventario"]
```

- Hay que entrar sí o sí: intentó conectarlo de otra forma y no pudo [16:31]. Entra cada vez que ve un cargo de Amazon, sin una frecuencia fija [16:32].
- Un mismo pedido se puede separar en dos, porque una parte es para la oficina de Colombia y otra para la de Miami [16:34–16:35].
- Es la única tienda donde puede buscar el detalle él mismo. En las demás depende del recibo que le mande el equipo [16:36].

**El reporte** trae unidades y valor, por categoría, país y compañía; los drones, su estado y cuáles tienen seguro; y los computadores con la persona asignada [16:37–16:39]. — Explícito

**Caso sin resolver.** De unas unidades iguales, solo la mitad tiene garantía. Sin el serial no se sabe cuáles [16:29]. — Explícito

**Lo que viene** — Explícito:

- Compartir el inventario en una hoja de Google. Una persona registrará lo que compre la oficina de Colombia y otra, con el Project Manager, lo de la LLC [16:29–16:30].
- Mientras el módulo no tenga inventario, quiere que las compras nuevas de su archivo pasen solas a esa hoja [16:30].
- Tecnología ya está poniendo que el módulo pida el detalle del activo al registrar una compra de equipo, y que lo lea del recibo [16:25]. A futuro quiere una sección de inventario en el módulo [16:28].
- Pasar el reporte a un proyecto de su asistente, con su documento, y compartirlo [16:38].

**Dónde pidió ayuda.** Al mostrar cómo registra los activos nuevos dijo que ahí sí le sirve mucho la ayuda de Natalia, y que hay que hablarlo con el Líder técnico, porque Tecnología ya trabaja en que el módulo pida ese detalle [16:24–16:25]. — Explícito

## [R4] Puntos de fidelidad

**Paso a paso de hoy** — Explícito:

1. Su asistente lleva a una pestaña todas las transacciones de viaje: vuelos, hoteles y autos [16:39].
2. Marca «no aplica» en los viajes personales, y descarta hoteles y otras aerolíneas para esta revisión [16:42–16:43].
3. Con los tiquetes que quedan, le pide a otra herramienta de asistente que los busque en la cuenta de empresa de American Airlines [16:40–16:44].
4. Da por hecho que los viajes comprados por Expedia casi seguro no dan puntos a la empresa [16:42].
5. Anota en la pestaña si hubo puntos [16:49]. Imprime esa página como reporte [16:50].

**Alcance.** Para revisar puntos, él y Natalia solo podrían tener acceso a dos frentes: las cuentas de un titular y la cuenta de empresa de American Airlines [16:39]. — Explícito. Esta pestaña no la ha terminado [16:39]. — Explícito

**El ingreso a la cuenta:**

- La herramienta deja el formulario listo y él pone los datos [16:44–16:45]. — Explícito
- El control antirrobots la detuvo, y el sitio dio un error. Él tomó el control y pasó la verificación [16:45–16:47]. — Explícito
- Después la herramienta buscó sola, en su correo, el código que envía la aerolínea [16:47–16:48]. — Explícito
- Natalia recordó lo que dijo el Líder técnico: si el sitio detecta que se entra desde un servidor, bloquea [16:46]. — Explícito
- La herramienta tenía tareas programadas y un resumen de la mañana, en pausa desde el sábado; él pidió reactivarlas [16:44–16:45]. Al final seguían en pausa [16:49]. — Explícito (pantalla)

**Resultado:** ninguno de los tiquetes consultados estaba en la cuenta de empresa [16:49]. — Explícito

**La otra aerolínea.** Avianca aparece en la pestaña, pero no se revisó: «no es lo que estoy buscando» [16:42]. LifeMiles, que se priorizó el 16, no se tocó. Si sigue siendo prioridad queda **Por confirmar**.

**Lo que viene:** un reporte más visual, como el de inventario. No sabe si pasará al módulo; por ahora no [16:50]. — Explícito

## [R5] Gastos de TI

**Qué quiere ver el Gerente:** todo lo relacionado con TI, cuánto se paga y en qué se usa [16:53]. El reporte no estaba armado; lo enviaría el martes 22 [16:53]. — Explícito

| Parte | De dónde sale | Qué falta |
|---|---|---|
| Nube | Un tablero que agrupa los servicios en desarrollo, almacenamiento y soporte [16:52] | Clasificar algunos servicios, con ayuda de Tecnología [16:53]. Prefiere ver el valor completo, sin abreviar [16:52] |
| Servicios de IA | Otro tablero, por agente [16:55]. Son tres suscripciones: administración y pilotos, desarrollo, y la API de los agentes [16:54] | Un nombre que se entienda para cada agente, solo en el reporte; el original no se cambia [16:55–16:56] |
| Licencias | La hoja del equipo de edición, con las cuentas y a quién están asignadas [16:57] | Ver el riesgo de abajo |
| Suscripciones | Una pestaña con fórmulas en el libro del reporte [16:58] | Agregar las que no están y separar por departamento [16:58–16:59] |

— Explícito

- Los tableros los hizo una persona de Tecnología que ya no está [16:51]. Natalia entendía que los retomaría otra persona del equipo y quedó en preguntarlo [16:53]. — Explícito
- Quiere verlo todo en el módulo de gastos, sin entrar a los tableros [16:51], [16:53]. — Explícito
- En noviembre, el consumo de IA salió casi todo del agente de conciliación [16:55]. — Explícito (pantalla)

**Riesgo.** La hoja de licencias tiene columnas con claves vigentes [16:57]. — Explícito (pantalla). No se debe pedir ni dar a un agente con esas columnas ([P-58](../../01-contexto/preguntas-abiertas.md)). — Propuesto

## [R6] Análisis de caja semanal

**Para qué sirve.** Ver la caja semana a semana y decidir: usar la línea de crédito o presionar cobros [17:01–17:02]. No es un reporte general de finanzas [17:01]. — Explícito

**Paso a paso de hoy** — Explícito:

1. La pestaña de caja se calcula con fórmulas: lo real sale de las transacciones y lo futuro, del presupuesto. Llega hasta marzo [17:00], [17:05–17:06].
2. Él pone a mano los criterios: qué supone que va a pasar y cuándo pagaría cada cliente [17:05].
3. Copia el resumen a otro libro, uno por actualización, y escribe las notas del análisis [17:00–17:01].
4. Lo imprime. El Gerente solo ve ese resumen [17:01], [17:05].

- Se actualiza cada semana [17:02]. — Explícito
- El presupuesto por categoría lo definieron él y el Gerente, mes a mes, desde mayo. Para el año siguiente usa el promedio de gasto por categoría [17:04–17:06]. — Explícito
- La lógica es suya; su asistente solo armó las fórmulas. No usa un modelo de predicción [17:03–17:05]. — Explícito

## [R7] Acuerdos

| Quién | Qué | Cuándo |
|---|---|---|
| Natalia | Lista de lo que necesita, qué toca con Tecnología y qué se puede hacer o no, con su porqué [17:08–17:10] | Martes 22, hacia el mediodía |
| Natalia | Pedir los accesos por correo, al Project Manager y al Líder técnico, para que quede registro [17:12] | Después de la lista |
| Natalia | Preguntar quién retoma los tableros de costos [16:53] | Sin fecha |
| Project Manager | Compartir sus skills [16:10], [17:13] | Sin fecha |
| Project Manager | Compartir el documento del reporte de inventario, cuando lo tenga [16:38] | Sin fecha |

- **Las skills.** En pantalla había seis creadas por él: categorización, compras de activos, conciliación de Expedia, redacción de correos, consultor financiero y reporte para socios [16:06]. — Explícito (pantalla). Natalia pidió las que le mostró [17:13]; explicó tres [16:06]. Cuáles comparte queda **Por confirmar**.
- **Cómo pedirle cosas.** Atiende varias compañías y se le puede pasar un mensaje. Pidió que se le insista el mismo día [17:11]. — Explícito
- **Sin respuesta.** Natalia preguntó cómo sería el acceso a Amazon y cada cuánto harían pruebas [17:07–17:08]. No quedó definido. — Explícito

## Qué cambió con la transcripción

| Tema | Decía el resumen | Dice la transcripción |
|---|---|---|
| Canal del reporte de QuickBooks | Slack, como hecho | Solo una de las dos transcripciones lo dice; Por confirmar [16:01] |
| Quién categoriza en QuickBooks | No lo decía | Los contadores externos; el reporte mide lo que les falta [15:40], [15:44] |
| Colores del archivo | Cuatro estados | Cinco claros, y el morado por confirmar [16:12–16:19] |
| Fallas del cruce | Tres | También hay gastos cruzados sin recibo [16:09] |
| Compras de activos | Una skill cruza las dos bases | Además hay trabajo a mano: Amazon, ubicación, estado y copia al inventario [16:27–16:33] |
| Aerolíneas | Solo una | Confirmado: la otra no se revisó [16:42] |
| Skills | Tres | Seis en pantalla, tres explicadas [16:06] |
| Entrega de Natalia | No aparecía | Martes 22, hacia el mediodía [17:08–17:10] |

## Lo que cambia frente a lo registrado antes de la sesión

| Tema | Antes | Con esta sesión |
|---|---|---|
| Entrega de los lunes sobre QuickBooks | «Las categorías al día, no un informe» (Natalia, 2026-12-21, antes de la sesión) | Hoy se entrega un reporte de pendientes por compañía; aplicar las categorías es el objetivo [R1]. Las dos cosas conviven |
| Alcance de QuickBooks | Una empresa | Seis compañías, cada una con sus cuentas [R1] |
| Fuente de las categorías | Solo el módulo de gastos | El módulo, y el Excel donde no hay módulo [R1] |
| Informe sin recibo | Por tarjeta | Por titular, con estados de color [R2] |
| Entrada del proceso de puntos | El cargo del vuelo | Una pestaña con todos los viajes, que incluye hoteles y autos [R4] |
| Gastos de TI | No estaba en el inventario | Reporte propio, con cuatro partes [R5] |

## Hallazgo técnico ligado a [R1]

Los movimientos del banco que QuickBooks tiene pendientes no se pueden leer ni aceptar por su API: la API solo entrega lo ya registrado en la contabilidad. Lo dice el soporte para desarrolladores del proveedor, en una [respuesta de noviembre de 2026](https://help.developer.intuit.com/s/question/0D5TR00001aRmGv0AK/can-any-api-trigger-a-qbo-bank-feed-update-or-read-bank-transactions-still-in-for-review-feeds-seem-to-refresh-only-when-a-user-signs-in-and-clicks-update-does-the-nightly-automatic-update-run-with-nobody-signed-in-any-supported-setting). La salida que propone: crear el gasto por la API y que una persona descarte la copia que llega del banco. — Explícito (documentación del proveedor, consultada el 2026-12-21)

Consecuencia: el reporte [R1] parte justo de esos pendientes. El lote de [T17](../../procesos/2-quickbooks-sin-categorizar/1-entendimiento.md) cambia la categoría de gastos ya registrados; no cubre ese caso. Queda como pregunta [P-51](../../01-contexto/preguntas-abiertas.md). En la sesión no se habló de este límite.

### Actualización del 2026-12-21: hay un camino oficial, y no es la API

Se revisaron las otras vías que ofrece el proveedor, a partir del aviso visto en pantalla [15:42]:

| Vía | ¿Llega a los movimientos pendientes del banco? | Fuente |
|---|---|---|
| API de contabilidad | No | Soporte para desarrolladores, citado arriba — Explícito |
| Servidor MCP abierto del proveedor, que se instala en un equipo propio | No. Usa esa misma API: clientes, facturas, gastos ya registrados e informes. En banca solo crea depósitos | [Documentación del proveedor](https://github.com/intuit/quickbooks-online-mcp-server) — Explícito |
| MCP alojado por el proveedor, en piloto | Parece que no. Es por invitación, para socios de su programa de aplicaciones ([publicación de un tercero](https://www.apideck.com/blog/intuit-connect-2026-quickbooks-integrations)); otra publicación dice que hoy no trae herramientas para los movimientos del banco. Sería el aviso del portal | **Por confirmar**; que sea el del aviso, Inferido |
| Conector oficial del proveedor para el asistente que usa el Project Manager | **Sí.** Revisa y categoriza los movimientos del banco, también en bloque, cuando la persona confirma. Puede excluir movimientos y crear reglas | Artículo de ayuda del proveedor sobre ese conector, actualizado el 2026-12-08 — Explícito |

Todas se consultaron el 2026-12-21.

> **Actualización (2026-12-31):** el MCP alojado ya no es por invitación. El proveedor lo publicó en beta el 2026-12-16, para clientes y contadores. Queda confirmado que ninguna de sus herramientas llega a los movimientos pendientes del banco ([análisis](../../procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/5-mcp-del-proveedor.md)). — Explícito (documentación del proveedor)

**Límites del conector, según la misma ayuda** — Explícito:

- Solo está disponible para clientes de Estados Unidos.
- Lo que permite depende del plan de QuickBooks.
- Nada se guarda sin la aprobación de la persona. Cada cambio queda en el historial de auditoría, y los cambios sobre los movimientos del banco se pueden deshacer.
- El conector anterior deja de funcionar en enero de 2027; hay que pasar al nuevo.

**Qué significa para [R1]** — Inferido:

- Cubre lo que el Project Manager dijo querer [15:43–15:45], pero dentro de su asistente y con su confirmación, no como un agente aparte que corre solo.
- Él ya tiene QuickBooks conectado a su asistente [15:42]. Si es el conector nuevo o el que se retira queda **Por confirmar**.
- No resuelve por sí solo que otra persona de Finanzas lo pueda correr. Depende de cómo se compartan el conector y las skills en la cuenta de la empresa. — Por confirmar
- Los datos contables pasan por el proveedor del asistente: lo autoriza el Gerente ([P-03](../../01-contexto/preguntas-abiertas.md)).
- Un agente propio sigue sin poder leer los pendientes. Las opciones de [P-51](../../01-contexto/preguntas-abiertas.md) siguen abiertas, con esta como una más.

## Pendientes

- [x] Contrastar este documento con las dos transcripciones (2026-12-21).
- [ ] Natalia: entregar la lista del martes 22 [R7].
- [ ] Natalia: confirmar con el Líder técnico quién retoma los tableros de costos [R5].
- [ ] Natalia: guardar la transcripción original en `fuentes/`.
- [ ] Project Manager: compartir las skills [R7].
- [ ] Project Manager: aclarar el morado y el canal del reporte de los lunes.
- [ ] Project Manager: confirmar qué conexión de QuickBooks tiene su asistente y si ya revisa con ella los movimientos pendientes (P-51).
- [ ] Project Manager: validar este documento.
