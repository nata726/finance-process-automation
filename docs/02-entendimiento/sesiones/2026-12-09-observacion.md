---
tipo: sesion
estado: borrador
fecha: 2026-12-09
vigencia: vigente
---

# Sesión de observación con Daniel — 2026-12-09

**Estado:** borrador. Daniel lo valida en la reunión de validación ([guía](../guia-observacion-daniel.md)).

| Campo | Valor |
|-------|-------|
| Fecha y hora | miércoles 2026-12-09, 15:24–16:34 (71 min; la conversación útil dura unos 58) |
| Participantes | Daniel (Finanzas) y Natalia |
| Modalidad | Daniel comparte pantalla y explica sus tareas; Natalia pregunta |
| Fuente | Transcripción automática de Notta. Copia local en `fuentes/2026-12-09-observacion-daniel-transcripcion-notta.pdf`, que nunca se versiona. Nombre del original: `Fase de entendimiento para la automatización PM .pdf` |
| Citas | **[S mm:ss]** = marca de tiempo de esta sesión; **[R mm:ss]** = [reunión de arranque](../../01-contexto/2026-12-09-reunion-arranque.md) |

## Cómo leer este documento

- Cada afirmación lleva su cita y una etiqueta: **Explícito** (se dijo o se vio), **Inferido** (se deduce de lo dicho) o **Por confirmar**.
- No hay cifras. La transcripción contiene importes y un código de verificación dictado durante una llamada: no se copian aquí.
- Las horas de la sesión **no son línea base**: Daniel explicaba mientras trabajaba ([guía](../guia-observacion-daniel.md)).
- Las ideas de solución van aparte, como hipótesis, al final.
- El resumen automático de Notta no se usa como fuente; manda la transcripción.

## Contexto que dio Daniel

- Miki le envía cada día, hacia las 8:30, un correo con las tareas del día. Daniel empieza a ordenarlas como un sistema de tickets [S 01:00–01:24], [S 56:58]. — Explícito
- Desde noviembre, Finanzas exige que los equipos presenten los recibos de gastos mediante la herramienta del ERP, para que queden registrados [S 01:44–02:40]. — Explícito
- Daniel trabaja con un asistente de IA organizado en varios **proyectos**, y un mismo proyecto reúne varias tareas: el de la categorización es «el que más tiene». Cada proyecto tiene un «blueprint» general y un archivo MD por tarea, para que el asistente no tenga que releer toda la conversación [S 08:06–09:31]. — Explícito
- Al repasar el correo de tareas, Daniel dijo que el inventario ya lo está trabajando Fabián [S 24:58]. — Explícito
- Algunos de esos proyectos ya ejecutan pasos solos: leen archivos, abren el Excel o abren el navegador con las sesiones que Daniel deja iniciadas [S 11:35], [S 27:15–28:44]. — Explícito
- Las tareas que mostró son las que «llevaban mucho trabajo manual» [S 25:34]. — Explícito

## Tareas observadas

### Tarea: informe de transacciones sin recibo (candidata nueva, T10)

- **Qué la dispara:** una tarea del correo de Miki [S 01:44]; se usa para el seguimiento de los recibos en la transición al módulo nuevo [S 02:40]. — Explícito
- **Pasos:**
  1. Un Excel conectado al ERP mediante un proyecto del asistente actualiza el listado de transacciones que todavía no tienen recibo en el ERP [S 03:29–03:50]. — Explícito
  2. Las que siguen sin recibo se resaltan en morado [S 04:19]. — Explícito
  3. Se filtra y se arma un listado individual con fecha, comercio o descripción, importe y PO [S 04:38–04:53]. — Explícito
- **Resultado:** un listado, por tarjetahabiente, de las transacciones que todavía no tienen recibo en el ERP [S 02:58]. — Explícito. A quién lo envía no se dice; probablemente a Miki, que lo pide en su correo [S 02:40]. — Inferido
- **Frecuencia:** por confirmar. Lo casi diario es la revisión de los recibos y la presión a los equipos durante la transición [S 02:25]. — Explícito. Que el informe salga con esa frecuencia: Inferido
- **Antecedente:** el módulo anterior, por WhatsApp, ya no se usa [S 02:58], [R 31:34]. — Explícito

### Tarea: asignación de PO y reembolso de viajes por proyecto (candidata nueva, T11)

- **Qué la dispara:** una tarea del correo; ahora mismo, un proyecto de viajes con un cliente (Las Vegas) [S 05:42]. — Explícito
- **Pasos:**
  1. Daniel asigna a mano un PO a transacciones que todavía no tienen recibo pero pertenecen al proyecto [S 04:53–05:09]. — Explícito
  2. Filtra las transacciones por PO para resumir los gastos de cada viaje: tiquetes, alquiler de carro, hoteles, alimentación [S 06:01], [S 06:58]. — Explícito
  3. Calcula el total del reembolso de viaje («travel reimbursement») que se cobra al cliente [S 05:42], [S 06:58]. — Explícito
- **Condición:** solo funciona si las transacciones están categorizadas al detalle [S 07:23]. — Explícito
- **Lo que más le pesa:** la primera vez fue «un completo desorden» y costó asignar las transacciones al proyecto [S 06:23–06:39]. — Explícito
- **Nota:** son dos tareas «muy manuales», hechas en Excel [S 07:46]. — Explícito

### Tarea: categorización de transacciones bancarias en el Excel financiero (T4)

- **Qué la dispara:** por confirmar (la frecuencia no se dijo).
- **Pasos:**
  1. Daniel descarga los extractos del banco en CSV y los deja en una carpeta identificada [S 09:49], [S 10:48]. — Explícito. No dio un número de archivos: «10 B» en la transcripción es «CSV» mal reconocido ([glosario](../../01-contexto/glosario.md))
  2. Pone a correr el proyecto del asistente [S 11:02]. — Explícito
  3. El asistente revisa la carpeta y toma el CSV que no tiene la marca de procesado, es decir, el nuevo [S 11:35]. — Explícito
  4. Abre el Excel de transacciones y mira la última fecha de contabilización («posting date») en sus dos pestañas: cuenta corriente y tarjetas de crédito [S 11:55–12:13]. — Explícito
  5. Agrega del CSV las transacciones posteriores a esa fecha [S 12:13]. — Explícito
  6. Las categoriza buscando la descripción en el historial: si un comercio siempre fue una categoría y subcategoría, repite esa [S 12:34–12:49]. — Explícito
  7. Marca en naranja las transacciones nuevas que categorizó [S 13:27]. — Explícito
  8. Daniel revisa las nuevas y corrige las erróneas [S 13:43], [S 16:17–16:46]. — Explícito
- **Fuentes de datos:** CSV de los bancos; el historial del propio Excel. — Explícito
- **Resultado:** las dos pestañas del Excel actualizadas y categorizadas. De ellas dependen, por fórmulas, las pérdidas y ganancias, el panel, la previsión de caja y el informe [S 15:06–15:28]. — Explícito
- **Decisiones a criterio de Daniel:** marca en amarillo lo que quiere revisar; en Finanzas el amarillo significa alerta [S 13:06]. — Explícito
- **Errores vistos:** el asistente confunde comida con gasolina, y tiquete de vuelo con servicios de vuelo [S 16:17–16:46]. — Explícito
- **Cómo los detecta:** por el importe. Un cargo pequeño de aerolínea no es un tiquete sino un cargo por servicio [S 16:30], [S 26:50] (RC-16). — Explícito en los casos vistos; como regla general, Inferido
- **Lo que más le pesa:** le costó mucho enseñarle al asistente esa lógica, con mucho ir y venir [S 11:09]. — Explícito
- **«Con un clic»:**
  - Que la categorización se haga completa en el ERP, con la revisión dentro del mismo ERP [S 14:29–14:48]. — Explícito
  - El agente del módulo nuevo ya va categorizando las transacciones; lo que falta es poder **exportarlas** del ERP, ya categorizadas, al Excel financiero. Mientras no se pueda, sigue haciéndolo así, y pidió ayuda expresa para conseguirlo [S 10:08–10:24], [S 14:48], [S 15:37]. — Explícito

### Tarea: desglose de los cargos de nómina (parte de T4)

- En el extracto bancario los cargos del proveedor de nómina no dicen a quién se paga ni el concepto [S 21:02]. — Explícito
- Daniel los categoriza por historial: sabe a quién corresponde cada cargo y separa una parte como ingreso neto y otra como impuestos [S 23:37–24:17]. — Explícito
- Durante la sesión se gestionó crear credenciales para que Fabián accediera a la plataforma del proveedor y se pudiera crear una API. No se confirmó el resultado [S 21:28–23:37]. — Explícito

### Tarea: alerta de facturas en el informe de ventas (candidata nueva, T12)

- El informe de ventas ya está automatizado [S 17:27–18:01]. — Explícito
- Idea de Daniel: un aviso cuando cambie el estado de una factura o haya que enviar una [S 18:01–18:28]. — Explícito

### Tarea: revisión de vuelos y puntos de fidelidad (T6)

- **Qué la dispara:** era la tarea del correo de ese día, que Daniel guardó para la sesión; el tema se había tocado en la reunión [S 25:34–25:58]. — Explícito. Frecuencia por confirmar
- **Pasos con Expedia (ya está en un proyecto del asistente):**
  1. El asistente abre Expedia en el navegador de Daniel, con la sesión ya iniciada por él [S 27:15–28:27]. — Explícito
  2. Entra en «trips» y revisa el historial de reservas, línea por línea [S 28:44–29:33]. — Explícito
  3. En cada reserva lee el recibo: aerolínea, número de ticket, número de itinerario, viajero y recorrido [S 29:57–30:32]. — Explícito
  4. Con eso, Daniel sabe a qué cargo corresponde el vuelo y que se compró por Expedia [S 28:59], [S 30:32]. — Explícito
  5. En la sesión, el proceso encontró tres reservas nuevas desde la última revisión, con persona, importe y fecha [S 36:39–37:07]. — Explícito
- **Datos:** Daniel lleva en un Excel la identificación de los vuelos de Expedia y de American Airlines [S 26:22]. — Por confirmar: la frase está fragmentada
- **Pasos con las aerolíneas (manuales):**
  1. Daniel entra en la cuenta de la aerolínea que corresponde y busca el vuelo para ver si generó puntos [S 37:45–39:26]. — Explícito. En la sesión entró a la cuenta **personal** del socio y ahí encontró los puntos del vuelo [S 38:32–39:26]: la práctica actual ya incluye cuentas personales. — Explícito
  2. Solo Expedia está en un proyecto del asistente; American Airlines, Iberia y las demás siguen siendo manuales [S 53:58–54:17]. — Explícito
- **Regla para elegir la cuenta de puntos:** si el vuelo se pagó con la tarjeta del socio, lo más probable es que sea su cuenta personal; si se pagó con la de otro miembro del equipo, debería ser la cuenta de la empresa [S 41:18–41:46]. — Explícito
- **Cuenta de la empresa:** la empresa solo tiene cuenta corporativa de puntos con American Airlines; para un vuelo de otra aerolínea, Daniel entró al programa personal [S 41:46–42:11]. — Explícito
- **Prioridad:** confirmar que el vuelo generó puntos en la cuenta correcta; registrar la cantidad no es prioritario [S 44:35]. — Explícito
- **Más adelante:** Daniel pensaba registrar la cantidad de puntos de cada viaje en una línea nueva, quizá dentro del ERP; hoy no está implementado y solo se podría hacer a mano [S 39:26–40:25]. — Explícito
- **Accesos:**
  - Daniel es administrador de la cuenta empresarial de American Airlines; algunas personas usan sus cuentas personales [S 38:16]. — Explícito
  - En algunas cuentas el código de acceso llega al correo de cada persona [S 31:01–31:26]. — Explícito
  - Daniel está armando un Excel con los usuarios de todos los programas de puntos. Lo imagina como la «base de datos» para que el agente entre donde haga falta, y quiere darle la ruta exacta de navegación para que no gaste tokens explorando [S 40:58], [S 42:34], [S 54:17]. — Explícito. El archivo todavía no está completo
  - Algunas contraseñas están guardadas en el navegador [S 42:11]; en una de las cuentas no estaba y tendría que pedirle las credenciales a alguien [S 43:23]. — Explícito
  - Daniel inicia la sesión él mismo y deja la página abierta para el asistente: tiende a no darle credenciales [S 28:27]. — Explícito. Choca con la idea del archivo de usuarios ([RG-06](../../03-restricciones-y-riesgos/riesgos-iniciales.md), [P-28](../../01-contexto/preguntas-abiertas.md))
- **Excepciones:** un cargo que parecía de un vuelo resultó no venir de Expedia; Daniel lo descartó a criterio [S 37:23]. — Explícito

### Tarea: vuelos cancelados y reembolsos (candidata nueva, T9)

- **Qué es:** si quien compró un vuelo lo cancela, muy seguramente hay un reembolso [S 45:28]. No se trata de vuelos que cancela la aerolínea: por eso Daniel descartó consultar el estado del vuelo [S 45:17–45:28]. — Explícito
- **Dónde se ve:**
  - En Expedia, el mismo itinerario muestra los vuelos cancelados [S 45:01], [S 45:45–46:10]. — Explícito
  - El socio avisa a veces a Finanzas por correo («fly canceled», «refund»), con el ticket [S 46:10–46:29]. — Explícito
  - Llegan notificaciones de cancelación de Expedia [S 46:56]. — Explícito
- **Paso manual:** Daniel anota en el Excel que el vuelo se canceló y debe reembolsarse; después quita el filtro y localiza el abono [S 45:45]. — Explícito
- **Control:** en el caso que mostró, el abono coincidía con el importe cancelado [S 47:31]. — Explícito. Que sea la regla general: Inferido
- **«Con un clic»:** que un agente revise los correos que el socio envía a Finanzas y las notificaciones de Expedia, y concilie el cargo con el reembolso [S 47:16]. No se habló de leer el buzón del socio. — Explícito

## Las cuatro listas

### Reglas candidatas (para el modelo de reglas de la fase 2)

| # | Regla | Fuente | Etiqueta |
|---|-------|--------|----------|
| RC-1 | Solo se procesa el CSV que no tiene la marca de procesado | [S 11:35] | Explícito |
| RC-2 | Se agregan solo las transacciones con fecha de contabilización posterior a la última de cada pestaña | [S 12:13] | Explícito |
| RC-3 | Si la descripción ya existe en el historial, se repiten su categoría y subcategoría | [S 12:34–12:49] | Explícito |
| RC-4 | Lo nuevo que categoriza el flujo va en naranja; lo que Daniel quiere revisar, en amarillo | [S 13:06–13:27] | Explícito |
| RC-5 | Un cargo nuevo de un comercio que Daniel marcó en amarillo no se reclasifica solo: se pregunta si queda amarillo o naranja | [S 12:49–13:27] | Explícito (redacción exacta por confirmar en su archivo MD) |
| RC-6 | Los gastos sin recibo en el ERP se resaltan en morado | [S 04:19] | Explícito |
| RC-7 | Los cargos de nómina se desglosan por historial en ingreso neto e impuestos | [S 23:37–24:17] | Explícito |
| RC-8 | El reembolso de un viaje se calcula filtrando por el PO del proyecto | [S 06:58] | Explícito |
| RC-9 | Vuelo pagado con la tarjeta del socio → su cuenta personal de puntos; con otra tarjeta del equipo → cuenta de la empresa | [S 41:18] | Explícito (Daniel lo plantea como criterio inicial) |
| RC-10 | En puntos, se confirma que se generaron; la cantidad no es prioritaria por ahora | [S 44:35], [S 39:26–40:25] | Explícito |
| RC-11 | Vuelo cancelado por quien lo compró → muy probablemente hay un abono; en el caso visto, igual al importe cancelado | [S 45:17–45:28], [S 47:31] | Explícito el caso; como regla general, Inferido |
| RC-16 | Un cargo pequeño de aerolínea no es un tiquete sino un cargo por servicio: se juzga por el importe | [S 16:30], [S 26:50] | Explícito en los casos; como regla general, Inferido |
| RC-17 | Un gasto sin PO que no es de equipo ni de vehículo se pregunta si es personal. Lo personal no está prohibido, pero se identifica para descontarlo del salario | [R 08:42–09:55] | Explícito (lo planteó Miki para el agente del ERP) |
| RC-18 | Un contrato con un proveedor se registra como contrato, no como suscripción | [R 42:50] | Explícito (Miki) |
| RC-19 | En la conciliación debería prevalecer el nombre comercial del recibo sobre el nombre legal que trae el banco | [R 19:53], [R 20:32] | Explícito como opinión de Daniel; como regla, Por confirmar |
| RC-20 | Un recibo sin importe visible o sin datos de la cuenta se rechaza | [R 29:30] | Explícito |
| RC-21 | La fuente de verdad de los puntos es el proveedor; un acumulado interno solo sirve de referencia | [R 47:50] | Explícito (Fabián) |

### Inventario de datos (fuente → transformación → destino)

| Fuente | Transformación | Destino | Etiqueta |
|--------|----------------|---------|----------|
| CSV de los bancos (cuenta corriente y tarjetas) | Filtrar por fecha, categorizar por historial, marcar color | Excel financiero, pestañas de cuenta corriente y de tarjetas | Explícito [S 09:49–13:27] |
| Excel financiero (dos pestañas) | Fórmulas | Pérdidas y ganancias, panel, previsión de caja, informe | Explícito [S 15:06–15:28] |
| ERP (transacciones con y sin recibo) | Cruce con el listado del Excel | Informe de transacciones sin recibo | Explícito [S 03:50–04:38] |
| Transacciones con PO | Filtro por PO y suma por viaje | Reembolso de viaje por proyecto | Explícito [S 06:58] |
| Expedia (trips, recibos) | Lectura línea por línea | Cargo ↔ vuelo, viajero, recorrido | Explícito [S 28:44–30:32] |
| Cuentas de las aerolíneas | Búsqueda del vuelo | Confirmación de puntos | Explícito [S 37:45–39:26] |
| Correos que el socio envía a Finanzas y notificaciones de Expedia | Cruce con cargos y abonos | Conciliación de reembolsos | Explícito [S 46:10–47:31] |
| Excel financiero (anotación de la cancelación) | Quitar el filtro y buscar el abono | Abono localizado | Explícito [S 45:45] |

### Controles que aplica Daniel

- Revisa cada transacción nueva que categorizó el asistente (naranja) [S 13:43], [S 16:17]. — Explícito
- Marca en amarillo lo dudoso para volver a ello [S 13:06]. — Explícito
- Contrasta cada cargo de vuelo con el recibo del itinerario [S 29:33–30:32]. — Explícito
- Anota en el Excel el vuelo cancelado y busca su abono [S 45:45]; en el caso visto, comparó el importe cancelado con el abono [S 47:31]. — Explícito

### Excepciones

| Excepción | Frecuencia | Fuente |
|-----------|------------|--------|
| Descripción ambigua que el asistente categoriza mal (comida/gasolina, tiquete/servicios de vuelo) | Se vio en la sesión; frecuencia por confirmar | [S 16:17–16:46] |
| Cargo del proveedor de nómina sin detalle en el extracto | Recurrente (Inferido) | [S 21:02] |
| Transacciones de un proyecto sin recibo ni PO | Frecuente durante la transición (Inferido) | [S 04:53–05:09] |
| Vuelo comprado en Expedia por cuenta personal | Por confirmar | [S 30:32–31:01] |
| Cuenta de aerolínea que pide un código enviado al correo de otra persona | Por confirmar | [S 31:01–31:26] |
| Vuelo cancelado que debe reembolsarse | Por confirmar | [S 45:01–46:56] |

## Lo que Daniel quiere de la solución

- Que funcione **aunque él no esté**: que otra persona (Miki, el socio o Natalia) pueda usarla sin acceso a su asistente personal [S 33:55], [S 52:38–52:54]. — Explícito
- Que el agente reciba la ruta exacta de navegación de cada página, para no gastar tokens explorando [S 54:17]. — Explícito
- Que sea **portable**, como una habilidad que funcione igual en el asistente de otra persona [S 33:15–33:38]. — Explícito
- Que alimente el **Excel** mientras exista y, más adelante, el **ERP** [S 51:26]. — Explícito
- Que **no** sea una plataforma totalmente diferente, por el tiempo de diseño [S 49:47–50:10]. — Explícito
- Que, si es posible, se pueda usar desde el teléfono [S 35:42–36:00]. — Explícito
- Le gustó el MCP de Fabián e imagina un apartado para puntos y premios dentro de esa «biblioteca» de la empresa [S 55:45–55:58]. — Explícito

## Hipótesis (no comprometen el diseño)

Se anotan para la fase 3. Ninguna está decidida.

- Automatizar el acceso a las páginas con un navegador controlado por código y un flujo programado; queda por estudiar el inicio de sesión y qué pasa si el equipo está apagado [S 34:05–34:33], [S 36:04–36:23]. — Explícito (propuesta de Natalia)
- Separar la ejecución de las tareas del asistente de IA, que solo observaría y revisaría el resultado [S 54:56–55:35]. — Explícito (propuesta de Natalia)
- Recibir los resultados por un canal de mensajería [S 35:20]. — Explícito (propuesta de Natalia)
- Mantener el Excel o pasar a una base de datos relacionada, según cómo quiera seguir Finanzas [S 34:49]. — Explícito (propuesta de Natalia)
- La solución sería provisional, mientras funciona la plataforma oficial [S 49:13–49:31]. — Explícito (planteamiento de Natalia; no consta la respuesta de Daniel)

## Acuerdos de la sesión

| # | Acuerdo | Fuente | Etiqueta |
|---|---------|--------|----------|
| AS-1 | Daniel envía a Natalia los archivos MD y los «blueprints» de sus tareas, como material de partida. Natalia estudia el proceso y la arquitectura con los accesos que se puedan facilitar | [S 50:29–51:07], [S 51:48–52:13] | Explícito |
| AS-2 | Daniel avisa a Natalia cuando el correo diario de prioridades de Miki traiga tareas con trabajo manual automatizable. Siguen en contacto al día siguiente, sin hora fija | [S 56:58–57:41] | Explícito |
| AS-3 | Natalia investiga cómo resolver el inicio de sesión en las páginas, y se compromete a que el proceso no gaste tokens como hoy | [S 34:19–34:33], [S 54:56–55:19] | Explícito |

## Pendientes que salen de la sesión

- [ ] Daniel envía los archivos MD y los «blueprints» de sus proyectos, incluido el de Expedia, que trae código (AS-1). Al llegar, se congelan con hash ([metodología](../../00-metodologia.md)).
- [ ] Daniel avisa cuando el correo diario de Miki traiga tareas manuales automatizables (AS-2).
- [ ] Centralizar el inventario de cuentas y accesos, **sin** compartir contraseñas ([RG-06](../../03-restricciones-y-riesgos/riesgos-iniciales.md)) [S 53:12–53:33].
- [ ] Consentimiento por escrito de Daniel: en la transcripción no se oye el consentimiento al inicio de la grabación ([guía](../guia-observacion-daniel.md)). — Por confirmar
