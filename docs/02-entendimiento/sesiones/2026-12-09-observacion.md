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
- Daniel trabaja con un asistente de IA organizado en **proyectos**, uno por tarea. Cada proyecto tiene un «blueprint» general y un archivo MD por tarea, para que el asistente no tenga que releer toda la conversación [S 08:06–09:49]. — Explícito
- Algunos de esos proyectos ya ejecutan pasos solos: leen archivos, abren el Excel o abren el navegador con las sesiones que Daniel deja iniciadas [S 11:35], [S 27:15–28:44]. — Explícito
- Las tareas que mostró son las que «llevaban mucho trabajo manual» [S 25:34]. — Explícito

## Tareas observadas

### Tarea: informe de transacciones sin recibo (candidata nueva, T10)

- **Qué la dispara:** una tarea del correo de Miki [S 01:44]; se usa para el seguimiento de los recibos en la transición al módulo nuevo [S 02:40]. — Explícito
- **Pasos:**
  1. Un Excel conectado al ERP mediante un proyecto del asistente actualiza el listado de transacciones que todavía no tienen recibo en el ERP [S 03:29–03:50]. — Explícito
  2. Las que siguen sin recibo se resaltan en morado [S 04:19]. — Explícito
  3. Se filtra y se arma un listado individual con fecha, comercio o descripción, importe y PO [S 04:38–04:53]. — Explícito
- **Resultado:** un informe por tarjeta con los cargos pendientes de recibo, que se envía a Miki [S 02:58]. — Explícito
- **Frecuencia:** casi diaria durante la transición [S 02:25]. — Explícito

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
  1. Daniel descarga los extractos del banco en CSV (mencionó unos diez archivos) y los deja en una carpeta identificada [S 09:49], [S 10:48]. — Explícito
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
- **Lo que más le pesa:** le costó mucho enseñarle al asistente esa lógica, con mucho ir y venir [S 11:09]. — Explícito
- **«Con un clic»:**
  - Que la categorización se haga completa en el ERP, con la revisión dentro del mismo ERP [S 14:29–14:48]. — Explícito
  - Poder **exportar** del ERP las transacciones ya categorizadas al Excel financiero; mientras no se pueda, sigue haciéndolo así [S 10:24], [S 14:48], [S 15:37]. — Explícito

### Tarea: desglose de los cargos de nómina (parte de T4)

- En el extracto bancario los cargos del proveedor de nómina no dicen a quién se paga ni el concepto [S 21:02]. — Explícito
- Daniel los categoriza por historial: sabe a quién corresponde cada cargo y separa una parte como ingreso neto y otra como impuestos [S 23:37–24:17]. — Explícito
- Durante la sesión se gestionó crear credenciales para que Fabián accediera a la plataforma del proveedor y se pudiera crear una API. No se confirmó el resultado [S 21:28–23:37]. — Explícito

### Tarea: alerta de facturas en el informe de ventas (candidata nueva, T12)

- El informe de ventas ya está automatizado [S 17:27–18:01]. — Explícito
- Idea de Daniel: un aviso cuando cambie el estado de una factura o haya que enviar una [S 18:01–18:28]. — Explícito

### Tarea: revisión de vuelos y puntos de fidelidad (T6)

- **Qué la dispara:** se habló en la reunión del día [S 25:58]; frecuencia por confirmar.
- **Pasos con Expedia (ya está en un proyecto del asistente):**
  1. El asistente abre Expedia en el navegador de Daniel, con la sesión ya iniciada por él [S 27:15–28:27]. — Explícito
  2. Entra en «trips» y revisa el historial de reservas, línea por línea [S 28:44–29:33]. — Explícito
  3. En cada reserva lee el recibo: aerolínea, número de ticket, número de itinerario, viajero y recorrido [S 29:57–30:32]. — Explícito
  4. Con eso, Daniel sabe a qué cargo corresponde el vuelo y que se compró por Expedia [S 28:59], [S 30:32]. — Explícito
  5. En la sesión, el proceso encontró tres reservas nuevas desde la última revisión, con persona, importe y fecha [S 36:39–37:07]. — Explícito
- **Pasos con las aerolíneas (manuales):**
  1. Daniel entra en la cuenta de la aerolínea que corresponde y busca el vuelo para ver si generó puntos [S 37:45–39:26]. — Explícito
  2. Solo Expedia está en un proyecto del asistente; American Airlines, Iberia y las demás siguen siendo manuales [S 53:58–54:17]. — Explícito
- **Regla para elegir la cuenta de puntos:** si el vuelo se pagó con la tarjeta de Alejandro, lo más probable es que sea su cuenta personal; si se pagó con la de otro miembro del equipo, debería ser la cuenta de la empresa [S 41:18–41:46]. — Explícito
- **Prioridad:** confirmar que el vuelo generó puntos en la cuenta correcta; registrar la cantidad no es prioritario [S 44:35]. — Explícito
- **Accesos:**
  - Daniel es administrador de la cuenta empresarial de American Airlines; algunas personas usan sus cuentas personales [S 38:16]. — Explícito
  - En algunas cuentas el código de acceso llega al correo de cada persona [S 31:01–31:26]. — Explícito
  - Daniel lleva un registro de los usuarios de los programas de puntos y tiene contraseñas guardadas en el navegador [S 42:11–42:52], [S 43:23]. — Explícito
- **Excepciones:** un cargo que parecía de un vuelo resultó no venir de Expedia; Daniel lo descartó a criterio [S 37:23]. — Explícito

### Tarea: vuelos cancelados y reembolsos (candidata nueva, T9)

- **Qué es:** si un vuelo pagado se cancela, debe haber un reembolso [S 45:28]. — Explícito
- **Dónde se ve:**
  - En Expedia, el mismo itinerario muestra los vuelos cancelados [S 45:01], [S 45:45–46:10]. — Explícito
  - Alejandro avisa a veces por correo («fly canceled», «refund») con el ticket [S 46:10–46:29]. — Explícito
  - Llegan notificaciones de cancelación de Expedia [S 46:56]. — Explícito
- **Control:** el importe cancelado debe coincidir con el abono registrado [S 47:31]. — Explícito
- **«Con un clic»:** que un agente revise los correos de Alejandro y las notificaciones de Expedia y concilie el cargo con el reembolso [S 47:16]. — Explícito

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
| RC-9 | Vuelo pagado con la tarjeta de Alejandro → su cuenta personal de puntos; con otra tarjeta del equipo → cuenta de la empresa | [S 41:18] | Explícito (Daniel lo plantea como criterio inicial) |
| RC-10 | En puntos, se confirma que se generaron; la cantidad es opcional | [S 44:35] | Explícito |
| RC-11 | Vuelo pagado y cancelado → debe existir un abono igual al importe cancelado | [S 45:28], [S 47:31] | Explícito |

### Inventario de datos (fuente → transformación → destino)

| Fuente | Transformación | Destino | Etiqueta |
|--------|----------------|---------|----------|
| CSV de los bancos (cuenta corriente y tarjetas) | Filtrar por fecha, categorizar por historial, marcar color | Excel financiero, pestañas de cuenta corriente y de tarjetas | Explícito [S 09:49–13:27] |
| Excel financiero (dos pestañas) | Fórmulas | Pérdidas y ganancias, panel, previsión de caja, informe | Explícito [S 15:06–15:28] |
| ERP (transacciones con y sin recibo) | Cruce con el listado del Excel | Informe de transacciones sin recibo | Explícito [S 03:50–04:38] |
| Transacciones con PO | Filtro por PO y suma por viaje | Reembolso de viaje por proyecto | Explícito [S 06:58] |
| Expedia (trips, recibos) | Lectura línea por línea | Cargo ↔ vuelo, viajero, recorrido | Explícito [S 28:44–30:32] |
| Cuentas de las aerolíneas | Búsqueda del vuelo | Confirmación de puntos | Explícito [S 37:45–39:26] |
| Correos de Alejandro y notificaciones de Expedia | Cruce con cargos y abonos | Conciliación de reembolsos | Explícito [S 46:10–47:31] |

### Controles que aplica Daniel

- Revisa cada transacción nueva que categorizó el asistente (naranja) [S 13:43], [S 16:17]. — Explícito
- Marca en amarillo lo dudoso para volver a ello [S 13:06]. — Explícito
- Contrasta cada cargo de vuelo con el recibo del itinerario [S 29:33–30:32]. — Explícito
- Compara el importe cancelado con el abono [S 47:31]. — Explícito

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

- Que funcione **aunque él no esté**: que otra persona (Miki, Alejandro o Natalia) pueda usarla sin acceso a su asistente personal [S 33:55], [S 52:38–52:54]. — Explícito
- Que sea **portable**, como una habilidad que funcione igual en el asistente de otra persona [S 33:15–33:38]. — Explícito
- Que alimente el **Excel** mientras exista y, más adelante, el **ERP** [S 51:26]. — Explícito
- Que **no** sea una plataforma totalmente diferente, por el tiempo de diseño [S 49:47–50:10]. — Explícito
- Que, si es posible, se pueda usar desde el teléfono [S 35:42–36:00]. — Explícito
- Le gustó el MCP de Fabián e imagina un apartado para puntos y premios dentro de esa «biblioteca» de la empresa [S 55:45–55:58]. — Explícito

## Hipótesis (no comprometen el diseño)

Se anotan para la fase 3. Ninguna está decidida.

- Automatizar el acceso a las páginas con un navegador controlado por código y un flujo programado; queda por estudiar el inicio de sesión y qué pasa si el equipo está apagado (propuesta de Natalia) [S 34:05–34:33], [S 36:04–36:23]. — Inferido
- Separar la ejecución de las tareas del asistente de IA, que solo observaría y revisaría el resultado (propuesta de Natalia) [S 54:56–55:35]. — Inferido
- Recibir los resultados por un canal de mensajería (propuesta de Natalia) [S 35:20]. — Inferido
- Mantener el Excel o pasar a una base de datos relacionada, según decida el equipo [S 34:49]. — Inferido

## Acuerdos de la sesión

| # | Acuerdo | Fuente | Etiqueta |
|---|---------|--------|----------|
| AS-1 | Daniel envía a Natalia los archivos MD y los «blueprints» de sus tareas, como material de partida. Natalia estudia el proceso y la arquitectura con los accesos que se puedan facilitar | [S 50:29–51:07], [S 51:48–52:13] | Explícito |
| AS-2 | Daniel avisa a Natalia cuando el correo diario de prioridades de Miki traiga tareas con trabajo manual automatizable. Siguen en contacto al día siguiente, sin hora fija | [S 56:58–57:41] | Explícito |

## Pendientes que salen de la sesión

- [ ] Daniel envía los archivos MD y los «blueprints» de sus proyectos, incluido el de Expedia, que trae código (AS-1). Al llegar, se congelan con hash ([metodología](../../00-metodologia.md)).
- [ ] Daniel avisa cuando el correo diario de Miki traiga tareas manuales automatizables (AS-2).
- [ ] Centralizar el inventario de cuentas y accesos, **sin** compartir contraseñas ([RG-06](../../03-restricciones-y-riesgos/riesgos-iniciales.md)) [S 53:12–53:33].
- [ ] Consentimiento por escrito de Daniel: en la transcripción no se oye el consentimiento al inicio de la grabación ([guía](../guia-observacion-daniel.md)). — Por confirmar
