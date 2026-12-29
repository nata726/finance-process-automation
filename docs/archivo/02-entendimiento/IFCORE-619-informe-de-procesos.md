---
tipo: informe
estado: borrador para validar
fecha: 2026-12-14
tarea: IFCORE-619
vigencia: historico
---

# Procesos de Finanzas: entendimiento y propuesta de automatización

> **Vigencia (2026-12-23).** Queda como registro del 14 de diciembre. Pone T4 primero y los recibos (T10) en la tercera ola; hoy manda el [orden del correo del Gerente](../../00-inicio.md), y T4 está en pausa. Lo que se necesita de cada proceso está en [requisitos por reporte](../../02-entendimiento/requisitos-por-reporte.md).

**Inflight LLC · Para Fabián y la dirección · Borrador para validar · 14 de diciembre de 2026**

Este informe reúne en un solo lugar lo que hoy se sabe de los procesos de Finanzas:
- cuántos son;
- cómo se encadenan;
- qué aporta el material que envió Daniel;
- cómo quedaron los tres procesos del ticket [IFCORE-619](https://inflightllc-team.atlassian.net/browse/IFCORE-619), listos para validar;
- qué herramientas se proponen y en qué orden se incorporarían;
- qué decisiones están pendientes y quién las toma.

El detalle vive en los documentos que se enlazan; aquí va lo necesario para entender y decidir.

## 1. Resumen ejecutivo

**Qué se pidió.** El 2026-12-11, Fabián planteó que era indispensable tener claridad de los procesos y una ingeniería detallada de ellos antes de automatizar ([bitácora](../../00-bitacora.md), 2026-12-11). — Explícito (Natalia)

**Qué se hizo:**
- Se levantó el **mapa de los procesos de Finanzas**. Hay **11 procesos con material**: 9 descritos por Daniel en sus archivos y 2 observados en la sesión del 2026-12-09. Otras **6 tareas** del inventario todavía no tienen material ([mapa de procesos](../../02-entendimiento/mapa-de-procesos.md)).
- Los **tres procesos del ticket** quedaron descritos tal como se hacen hoy, con sus reglas, sus controles y las preguntas que faltan. Están **listos para que Daniel los valide**:
  - la categorización de los movimientos del banco (T4);
  - la revisión de millas y puntos (T6);
  - los vuelos cancelados y sus reembolsos (T9).
- Se propuso con qué herramientas se haría un primer ensayo y en qué orden entrarían los procesos. **Es una propuesta:** se decide cuando cada proceso esté validado.

**Qué se concluye:**
- **Casi todo gira alrededor de dos archivos de Excel, y la categorización del banco es la puerta de entrada.** Si ahí hay un error, lo heredan los recibos, el flujo de caja, las millas y los reembolsos. Por eso T4 es el primer proceso que se valida y el primero que se ensayaría. — Inferido de [LLC L111] y de la [cadena de procesos](../../02-entendimiento/mapa-de-procesos.md)
- **El material de Daniel es valioso, pero no es la última palabra.** Las reglas vigentes de T4 están en un archivo de reglas y en un motor de su asistente que todavía no llegaron [LLC L60–L68]. — Explícito
- **Automatizar no es todo o nada.** En T6 y T9, lo prudente hoy es que el sistema asista a Daniel y no que actúe solo, porque dependen de accesos todavía no autorizados ([herramientas por proceso](../04-propuesta-agentica/herramientas-por-proceso.md)). — Inferido

**Decisiones clave pendientes:**

| Decisión | Quién | Por qué importa |
|---|---|---|
| Confirmar que los tres procesos están bien descritos y responder las preguntas | Daniel | Sin su validación no se pasa a diseñar |
| Qué datos de la empresa pueden ir a herramientas externas y cuánta autonomía puede tener el sistema | Miki | Define qué soluciones son viables (P-03, P-13) |
| Acceso de solo lectura al módulo de gastos y qué puede exportar | Fabián | Es la entrada candidata del primer ensayo (P-05, P-29) |
| Qué ruta se ensaya primero para la categorización | Fabián y Miki | Hay cuatro, y elegir bien evita un tercer categorizador (P-40) |

**Próximo paso:** enviar a Daniel el material de validación por mensajes, con dos casos grabados por tarea, e integrar sus respuestas antes del viernes 2026-12-18.

## 2. Alcance y método

**Alcance.** El ticket cubre T4, T6 y T9 de Inflight LLC. Las demás tareas aparecen en el panorama, pero no se trabajaron a fondo. — Explícito ([levantamiento](../../02-entendimiento/IFCORE-619-levantamiento.md))

**Método.** Cada tarea avanza por fases, y ninguna pasa a la siguiente sin cumplir su condición de salida: entender, modelar, validar, diseñar y construir ([metodología](../../00-metodologia.md)). Hoy las tres tareas están en la fase 1, entendimiento. Sus modelos se redactaron antes de cerrarla, para que Daniel valide entendimiento y modelo en la misma ronda; esa desviación está registrada en la bitácora.

**Qué significa «listo para validar».** Cada proceso tiene:
- su recorrido actual, paso a paso y en diagrama;
- sus cuatro modelos como propuesta: proceso, datos, reglas y control;
- las preguntas para Daniel, en tandas cortas;
- qué se automatizaría y con qué.

Validar lo hace Daniel, por mensajes. Hasta entonces todo es borrador.

**Cómo leer las afirmaciones:**
- **Tres naturalezas, siempre separadas:** lo que Daniel hace hoy, lo que le pediría a un agente y lo que propone la investigación.
- **Etiquetas:** **Explícito** (lo dice la fuente), **Inferido** (se deduce de ella) y **Por confirmar** (falta la fuente o la respuesta).
- **Citas:** `[LLC Lnn]`, `[DV Lnn]`, `[36PP Lnn]` y `[Sales Lnn]` remiten a una línea de los archivos de Daniel; `[S mm:ss]` y `[R mm:ss]`, a la sesión de observación y a la reunión de arranque del 2026-12-09.

**Confidencialidad.** Este informe no contiene cifras, cuentas, correos ni nombres de personas fuera de Natalia, Daniel, Miki y Fabián. Los ejemplos son ficticios. Los archivos de Daniel no se copian: se citan por línea.

## 3. El material de Daniel: qué es, qué nos sirve y para qué

### 3.1 Qué son

Daniel envió el 2026-12-11 **cuatro documentos de memoria de su asistente de IA**: uno por espacio de trabajo o por entidad, no uno por tarea. — Explícito ([bitácora](../../00-bitacora.md), 2026-12-11, punto 1)

Cada documento le explica al asistente:
- el contexto;
- los archivos con los que trabaja;
- cómo ejecutar cada tarea;
- qué reglas aplica;
- qué errores ya se cometieron y cómo se corrigieron;
- qué decisiones quedan pendientes.

**Cómo se protegieron:**
- se guardó una copia intacta, que no se versiona, con su huella digital para detectar cualquier cambio;
- se leen con los números enmascarados;
- su texto no se copia a la documentación.

Contienen datos sensibles: números de cuenta y de tarjeta, importes y nombres. — Explícito

### 3.2 Qué contiene cada archivo y para qué nos sirve

| Archivo | Entidad | Qué describe | Para qué nos sirve | Dónde se usó |
|---|---|---|---|---|
| **LLC** | Inflight Solutions LLC | El espacio de trabajo de Finanzas de la empresa, con cinco tareas y un contexto común | Es la fuente principal: describe T4 y otros cuatro procesos, y cómo se encadenan | [Expediente de T4](../../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md), [mapa de procesos](../../02-entendimiento/mapa-de-procesos.md), [herramientas](../04-propuesta-agentica/herramientas-por-proceso.md) |
| **DV** | Droneview, en Dubái | La guía de categorización de una sola cuenta en otra moneda | Comprobar que el motor de T4 se puede reutilizar con otra entidad y otras reglas | PR-06 del [mapa](../../02-entendimiento/mapa-de-procesos.md) |
| **36PP** | Grupo inmobiliario con cuatro subsidiarias | La categorización bancaria y la carga del libro mayor, con un libro consolidado | Muestra una variante más compleja y los controles que Daniel considera innegociables | PR-07 y PR-08 del [mapa](../../02-entendimiento/mapa-de-procesos.md) |
| **Sales** | Inflight LLC | El resumen semanal de ventas que compara cada reporte con el anterior | Ejemplo de un proceso ya automatizado; sería la base de las alertas de facturas (T12) | PR-09 del [mapa](../../02-entendimiento/mapa-de-procesos.md) |

**El archivo LLC, por bloques.** Es el más útil y el más extenso. Tiene un contexto común y una sección por tarea:

| Bloque | Qué contiene | Para qué nos sirve | Cita |
|---|---|---|---|
| Contexto común | La empresa, sus geografías y entidades relacionadas, y quién tiene cada tarjeta | Saber a qué entidad pertenece cada movimiento y cómo se identifica a cada titular | [LLC L13–L56] |
| Categorización bancaria | La tarea ya convertida en una habilidad del asistente, el estado actual de las reglas, los archivos, el método para editar el Excel sin dañarlo, los errores corregidos y las decisiones pendientes | Base del entendimiento y del modelo de **T4**: el paso a paso, las reglas, los controles y las preguntas a Daniel | [LLC L58–L223] |
| Recibos y PO con el ERP, y comparación con el LLM de TI como subtarea | Cómo se cruzan los cargos de tarjeta con los recibos y las órdenes de compra del ERP, y cómo se compara la categorización con la de otro modelo | Procesos **PR-02** (recibos, T10; viajes por proyecto, T11) y **PR-03** (comparación, T13) | [LLC L224–L312] |
| Espacio reservado para el P&L | Vacío | Confirma que el P&L todavía no está documentado | [LLC L316–L319] |
| Seguros | El registro de coberturas de las pólizas y sus alertas | Proceso **PR-05** (T14) | [LLC L321–L405] |
| Flujo de caja semanal | Cómo se construyó la pestaña de flujo de caja, sus fuentes y sus versiones | Proceso **PR-04** (T2): de dónde salen los datos y por qué depende de T4 | [LLC L407–L636] |

### 3.3 Por qué es útil

1. **Convierte el conocimiento de Daniel en reglas escritas y verificables.** Por ejemplo, el orden en que se categoriza: primero el historial del libro, después las palabras clave y al final la categoría del banco [LLC L137]. Con eso se arman tablas de decisión con un ejemplo por regla. — Explícito
2. **Registra errores reales y cómo se corrigieron.** Se perdió un lote por un problema de sincronización entre copias [LLC L182], y guardar el Excel de forma normal daña sus fórmulas y metadatos [LLC L163], [LLC L176]. Esos errores se convierten en controles del diseño. — Explícito
3. **Muestra cómo se encadenan los procesos y qué no se puede romper.** Las pestañas que llena T4 alimentan el flujo de caja y el P&L [LLC L111], y las fórmulas buscan textos exactos. — Explícito
4. **Permite medir si un sistema reproduce el trabajo.** Con las reglas escritas y casos ficticios, se puede comprobar fila por fila si un ensayo hace lo mismo que el proceso actual. — Inferido
5. **Señala las decisiones abiertas.** Cada tarea trae su lista de pendientes para Daniel, que se convirtieron en preguntas de validación [LLC L184–L207]. — Explícito
6. **Prueba que el motor es reutilizable.** El archivo LLC dice que un mismo motor sirve a todas las entidades, cada una con su archivo de reglas [LLC L65], y Droneview lo confirma como «versión simple» del flujo de Inflight [DV L10]. — Explícito

### 3.4 Límites y lo que falta

| Límite | Qué implica | Qué se hizo |
|---|---|---|
| Las reglas vigentes de T4 están en un archivo de reglas y en un motor que no llegaron; si el documento y ese archivo no coinciden, manda el archivo [LLC L60–L68] | Las reglas del modelo de T4 son un borrador a confirmar | Cada regla que depende de ese archivo está marcada; se le pidió a Daniel |
| Describen lo que hace el asistente, no siempre lo que hace Daniel | Hay pasos manuales que no aparecen, como la copia al archivo principal [LLC L309] | Se contrastaron con la sesión de observación y se dejaron como preguntas |
| Mezclan el estado actual con el historial de construcción; el bloque de estado actual manda [LLC L72] | Una regla antigua puede parecer vigente | Se marcó qué reglas salen de texto antiguo |
| No traen nada de millas (T6) ni de vuelos cancelados (T9) | Esos dos procesos se conocen solo por la observación | Se piden el material o dos casos grabados por tarea |
| Contienen datos sensibles | No se pueden compartir ni copiar | Se citan por línea y se leen enmascarados |

**Lo que falta pedirle a Daniel:**
- la carpeta del motor de categorización con el archivo de reglas;
- la guía de la tarea de categorización de Inflight;
- la radiografía del libro;
- la lista de proveedores de suscripciones;
- el material de T6 y T9, o dos casos grabados de cada uno.

## 4. Panorama de los procesos

### 4.1 Cuántos son

| Grupo | Cantidad | Cuáles |
|---|---|---|
| Descritos por Daniel en sus archivos | 9 | PR-01 a PR-09 |
| Observados en la sesión, sin material escrito | 2 | T6 y T9 |
| **Con material** | **11** | |
| Tareas del inventario sin material todavía | 6 | T1, T3, T5, T7, T8 y T12 |
| Del ticket de esta semana | 3 | T4, T6 y T9 |

El [inventario](../../02-entendimiento/inventario-de-tareas.md) tiene 16 tareas: de T1 a T12, más las candidatas T13 a T16, que salieron de los archivos de Daniel. — Explícito

### 4.2 Cada proceso con material

| Proceso | Qué entra → qué sale | Quién lo hace | Estado |
|---|---|---|---|
| **Categorización del banco** (PR-01 · T4) | Movimientos de la tarjeta y de la cuenta corriente → filas categorizadas en el archivo de trabajo; después, copia manual al archivo principal | El asistente ejecuta; Daniel revisa y decide | Listo para validar |
| **Millas y puntos** (T6) | Reservas de Expedia y cuentas de las aerolíneas → vuelo «chequeado», que hoy no se anota | Daniel, con su asistente en Expedia | Listo para validar |
| **Vuelos cancelados** (T9) | Aviso del socio o de Expedia → abono emparejado o caso pendiente | Daniel | Listo para validar |
| Recibos y órdenes de compra (PR-02 · T10 y T11) | Cargos de tarjeta y partidas del ERP → recibos que faltan, por titular, y gastos de viaje por proyecto | El asistente; Daniel asigna a mano | Descrito y observado |
| Comparación con el LLM de TI (PR-03 · T13) | Hoja del LLM y archivo de trabajo → diferencias para TI | El asistente; decide Daniel | Descrito |
| Flujo de caja semanal (PR-04 · T2) | Banco, tarjetas, cobros y nómina → plan de caja semanal | Daniel, con la pestaña que construyó el asistente | Descrita la construcción; la rutina, sin observar |
| Registro de seguros (PR-05 · T14) | Pólizas → registro de coberturas y alertas | El asistente; decide Daniel | Descrito |
| Categorización de Droneview (PR-06) | Movimientos de su única cuenta → transacciones y resumen | Daniel confirma | Descrito |
| Categorización de 36PP (PR-07) | Movimientos de varias cuentas → libro consolidado por entidad | El asistente; Daniel aprueba | Descrito |
| Libro mayor de 36PP (PR-08 · T15) | Exportación del mayor → resultados por entidad | El asistente; Daniel reclasifica | Descrito |
| Resumen semanal de ventas (PR-09 · T16) | Reporte semanal → comparación y alertas | El asistente; Daniel aclara | Ya automatizado |

Fuente: la [tabla general del mapa de procesos](../../02-entendimiento/mapa-de-procesos.md). — Explícito. Que T9 sea un control ocasional y no una rutina es Inferido; lo confirma Daniel.

### 4.3 Cómo se unen

Casi todo gira alrededor de dos archivos de Excel:
- La categorización agrega cada movimiento al **archivo de trabajo**, donde también escriben los recibos y la comparación con TI.
- Daniel copia los datos a mano al **archivo principal**, del que sale el flujo de caja [LLC L309], [LLC L448–L452].
- Millas y vuelos cancelados usan los movimientos ya categorizados.

— Explícito la cadena de Excel; que T6 y T9 lean del archivo de trabajo es Inferido.

Van aparte, con su propio archivo o entidad: ventas, seguros, Droneview y 36PP. El tablero de la investigación presenta estos mismos 11 procesos en 12 fichas, agrupados de otra manera; la correspondencia está en el [mapa de procesos](../../02-entendimiento/mapa-de-procesos.md).

```mermaid
flowchart TB
    banco["Movimientos del banco"] --> t4["Categorización T4"]
    t4 --> trabajo["Archivo de trabajo"]
    recibos["Recibos y PO"] --> trabajo
    comparacion["Comparación con TI"] --> trabajo
    trabajo --> copia["Copia manual de Daniel"]
    copia --> maestro["Archivo principal"]
    maestro --> caja["Flujo de caja para Miki"]
    trabajo -.-> t6["Millas T6"]
    trabajo -.-> t9["Vuelos cancelados T9"]
```

## 5. Los tres procesos del ticket

### 5.1 Categorización de los movimientos del banco (T4)

**Qué es.** Daniel exporta los movimientos de la tarjeta y de la cuenta corriente. Su asistente incorpora solo lo nuevo al archivo de trabajo y le pone cuenta, subcuenta, proveedor, marcas internas y unidad de negocio [LLC L62], [LLC L109]. — Explícito

**Disparador:** Daniel deja archivos nuevos y pide la ejecución; no hay calendario fijo [LLC L118].

**Salida:** las filas nuevas marcadas para revisión y los archivos marcados como procesados [LLC L82], [LLC L117].

```mermaid
flowchart LR
    exportar["Daniel exporta y pide la ejecución"] --> categorizar["Selecciona lo nuevo y categoriza"]
    categorizar --> escribir["Escribe en el archivo de trabajo"]
    escribir --> revisar["Daniel revisa y copia al principal"]
```

**Reglas clave:**
- **Qué se importa:** solo lo posterior a la última fecha del archivo, que no esté ya registrado, del día cerrado y con importe contabilizado [LLC L80].
- **Toda línea real del banco se importa,** aunque después haya que dividirla a mano [LLC L78].
- **Cómo se categoriza:** primero el historial del libro, después las palabras clave del comercio y, al final, la categoría del banco [LLC L137].
- **Reglas fijas:** el bloque de estado actual agrega reglas fijas por proveedor y una corrección forzada para American Airlines [LLC L101].
- Si nada aplica, el movimiento queda para revisión manual.

— Explícito. Qué gana si una regla fija choca con el historial está por confirmar.

**Lo que no se puede romper:**
- las columnas y los textos exactos que leen las fórmulas del flujo de caja;
- las marcas que Daniel ya puso;
- la integridad del archivo, que no se puede guardar de forma normal [LLC L163].

**Preguntas de mayor impacto para Daniel:**
1. Cómo y cuándo copia al archivo principal, y si es el libro maestro v9.
2. El archivo de reglas, el motor y los anexos; y cuál manda si no coinciden con la guía.
3. Qué rango exporta y qué pasa a fin de mes.
4. Qué gana si chocan la regla fija y el historial.
5. Si tiene el archivo abierto mientras corre la tarea.

**Propuesta de automatización:**
- **Automatizar:** leer, seleccionar y categorizar con código.
- **Asistir:** un modelo de lenguaje solo explica los casos dudosos.
- **Aprobar antes de escribir:** Daniel aprueba el lote, y la escritura va sobre una copia.
- **Siguen manuales:** la copia al archivo principal y las decisiones reservadas a Daniel.

**Cambio frente a hoy:** hoy el asistente escribe primero y Daniel revisa después. La propuesta pone la aprobación antes de escribir.

Detalle: [entendimiento](../../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) y [modelo](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), con 15 casos ficticios de validación.

### 5.2 Revisión de millas y puntos (T6)

**Qué es.** Comprobar, vuelo por vuelo, que cada vuelo pagado generó puntos en el programa que corresponde. Para eso se entra en Expedia y en la cuenta de cada aerolínea [S 25:58], [S 44:35]. Lo prioritario es confirmar que hubo puntos; la cantidad es útil, pero no prioritaria [S 44:35]. — Explícito

**Disparador:** en la sesión fue una tarea del correo del día [S 24:58–25:34]. — Inferido. La frecuencia está por confirmar.

**Salida:** el vuelo queda «chequeado», pero no se anota en ningún sitio, porque el registro no se ha implementado [S 39:26]. — Explícito

```mermaid
flowchart LR
    cargo["Elegir cargo de vuelo"] --> expedia["Revisar reserva en Expedia"]
    expedia --> cuenta["Buscar el vuelo en la cuenta de puntos"]
    cuenta --> resultado["Chequeado o sin puntos"]
```

**Reglas, por validar:**
- Si el vuelo es del socio en American Airlines, Daniel va primero a su cuenta personal [S 30:32]. — Observado
- Si lo pagó otro miembro del equipo, buscaría en la cuenta de la empresa. Es el criterio que Daniel le daría a un agente [S 41:18]. — Explícito como criterio
- Algunas cuentas piden un código que llega al correo de una persona [S 31:01–31:46].

**Lo que no se vio:**
- un vuelo con puntos en la cuenta de la empresa [S 31:35];
- qué se hace cuando un vuelo no tiene puntos.

**Preguntas de mayor impacto:**
1. Un caso positivo en la cuenta de la empresa.
2. Qué lo dispara, con qué frecuencia y cuántos vuelos revisa.
3. Qué hace cuando un vuelo no tiene puntos y cuánto espera.
4. Dónde debería quedar registrado el resultado.
5. Si elige la cuenta por el viajero o por la tarjeta.

**Para Miki:** qué espera de esta revisión y si entran las cuentas personales y los hoteles.

**Propuesta de automatización:**
- **Asistir:** listar los vuelos, proponer la cuenta y comparar.
- **Todavía no:** Expedia y las cuentas de las aerolíneas, hasta que haya una vía permitida. Las condiciones de uso de Expedia prohíben el acceso con robots (P-31).
- **Manual:** las cuentas personales.

Detalle: [entendimiento](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md) y [modelo](../../procesos/4-puntos-de-fidelidad/2-modelo.md).

### 5.3 Vuelos cancelados y reembolsos (T9)

**Qué es.** Cuando quien compró cancela un vuelo ya pagado, Daniel comprueba que vuelva el dinero: busca el abono y lo empareja con la cancelación [S 45:28–46:10]. — Explícito

**Disparador:** un evento, no un calendario. Puede ser un aviso que el socio envía a Finanzas solo algunas veces, la notificación de Expedia o el itinerario [S 45:01], [S 46:10–46:56]. — Explícito

**Lectura:** parece un control ocasional, por evento, más que una rutina. — Inferido; es lo primero que confirma Daniel.

```mermaid
flowchart LR
    aviso["Aviso o itinerario"] --> identificar["Identificar vuelo e importe"]
    identificar --> buscar["Buscar el abono en el Excel"]
    buscar --> resultado["Emparejado o pendiente"]
```

**Reglas propuestas, por validar:**
- **Conciliado:** un abono por el mismo importe del vuelo cancelado. Es lo que Daniel le pediría a un agente [S 47:31].
- **Revisión de Daniel:**
  - un abono que ya se usó para otro caso;
  - un crédito para otro viaje en lugar de dinero;
  - un abono por un importe distinto.
- **Si no llega:** queda pendiente dentro del plazo. Pasado el plazo se reclama, y quién reclama está por confirmar.

**Corrección importante:** los avisos los envía el socio a Finanzas [S 46:10], [S 47:16]. No hace falta leer el buzón del socio, pero sí autorizar la lectura del buzón que los recibe, porque también trae reservas de otros viajeros [S 46:29].

**Preguntas de mayor impacto:**
1. Si es una rutina o un control ocasional.
2. Qué anota en el Excel y dónde.
3. Con qué dato une el aviso con el abono.
4. Dónde queda que un reembolso ya llegó.
5. Cuánto espera y quién reclama.

**Propuesta de automatización:**
- **Automatizar:** buscar el abono.
- **Asistir:** el código compara importes y Daniel confirma.
- **Todavía no:** detectar la cancelación leyendo el correo, hasta que se autorice el buzón.

Detalle: [entendimiento](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) y [modelo](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md).

## 6. Herramientas propuestas

**Es una propuesta por validar.** Las herramientas se deciden en la fase 3, cuando el modelo de cada tarea esté validado ([metodología](../../00-metodologia.md)). Salen de la [arquitectura mínima](../04-propuesta-agentica/arquitectura-minima.md) y de la [revisión de viabilidad](../04-propuesta-agentica/viabilidad/2026-12-11-diseno-agente-finanzas.md), que dio un veredicto de «viable con condiciones». La [revisión del 2026-12-14](../04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md) agrega el veredicto por proceso y compara cuatro rutas para la categorización: reforzar la habilidad que Daniel ya usa, usar el módulo de gastos con exportación, construir el asistente nuevo o no automatizar más. Se recomienda ensayar la primera. La tabla de abajo describe la ruta del asistente nuevo.

**Principios:**
- El código calcula y una persona aprueba toda escritura.
- Solo lectura en el origen.
- Las credenciales quedan fuera del modelo.
- El archivo principal lo toca solo Daniel.
- Nada de la empresa sale a servicios externos sin resolver P-03.

**El primer ensayo es de la categorización (T4), con datos ficticios:**

| Pieza | Para qué | Estado |
|---|---|---|
| Orquestador (LangGraph) | Conducir el lote, esperar la aprobación y retomar | Propuesta |
| Tres herramientas de código: normalizar, categorizar y registrar | Calcular y escribir solo lo aprobado | Propuesta |
| Registro del estado (SQLite) | Guardar el lote, las aprobaciones y lo que ya se escribió | Propuesta |
| Un modelo de lenguaje, solo de lectura | Explicar los casos dudosos, sin decidir ni calcular | Propuesta; el proveedor depende de P-03 |
| Aprobación de Daniel | Que nada se escriba sin su sí | Propuesta; el canal, un chat en el teléfono, por decidir |
| Copia del Excel | Destino del ensayo | Propuesta |
| Módulo de gastos y MCP del ERP, en solo lectura | Entrada real del primer piloto; el archivo exportado, como alternativa | Condicionada a P-05 y P-29 |
| Navegador supervisado (Playwright), lector de correo y escritura en el ERP | Traer extractos, leer avisos y registrar en el ERP | Etapas posteriores |

**Qué no se automatiza:**
- la copia al archivo principal;
- las decisiones reservadas a Daniel;
- convertir una corrección en regla sin su validación;
- las cuentas personales de puntos;
- reclamar a terceros.

Detalle: [herramientas por proceso](../04-propuesta-agentica/herramientas-por-proceso.md).

## 7. Cómo se incorporarían

No se arma un sistema por proceso. Es **un solo asistente, con una habilidad por proceso**, que reutiliza lo que deja la categorización: los movimientos, las reglas, la aprobación de Daniel y la escritura en una copia del Excel ([propuesta agéntica](../04-propuesta-agentica/propuesta-agentica.md), sección 7). El orden es una propuesta y lo confirma Miki. Nada se automatiza antes de validar su proceso.

| Ola | Procesos | Por qué en ese orden |
|---|---|---|
| Primera | Categorización (T4) | Es la base de todo lo demás |
| Segunda | Millas (T6) y vuelos cancelados (T9) | Usan los cargos de vuelo y los abonos que deja T4 |
| Tercera | Recibos (T10) y facturas (T7) | Usan los cargos sin recibo y piden documentos |
| Después | Informes (T1 a T3), PO por proyecto (T11) y alertas (T12) | Dependen de que lo anterior funcione |
| Variantes | Droneview y 36PP | Mismo motor, con sus propias reglas [LLC L65] |
| Por decidir | Revisión de gastos (T5), comparación con TI (T13) y seguros (T14) | Falta definir si conviene incorporarlos |

## 8. Riesgos y controles transversales

| Riesgo | Por qué importa | Control propuesto |
|---|---|---|
| La copia manual al archivo principal | Es el punto más frágil de la cadena: no tiene procedimiento escrito, y los datos de tarjeta llegan con retraso al plan de caja [LLC L309], [LLC L423] | Documentarla con Daniel y comprobar el cuadre después de cada copia |
| Escribir en el Excel | Guardarlo de forma normal daña fórmulas y metadatos; ya se perdió un lote y hubo que reparar un archivo [LLC L163], [LLC L182], [LLC L526] | Escribir solo sobre una copia, releer la estructura en cada ejecución, comprobar que el archivo no esté abierto y conservar un respaldo [36PP L103–L104] |
| Textos exactos que leen las fórmulas | Una categoría nueva o mal escrita saca la fila del total sin aviso [36PP L67–L68], [36PP L107] | Validar cada texto contra la lista cerrada antes de escribir |
| Datos que salen a servicios externos | Los movimientos son confidenciales, incluso dentro de la empresa | Resolver P-03 con Miki antes de usar datos reales |
| Acceso a las cuentas | Hay cuentas que piden códigos al correo de otra persona, y cuentas personales | No pedir credenciales; cada titular autoriza; solo lectura |

Fuentes: [mapa de procesos](../../02-entendimiento/mapa-de-procesos.md), sección 4, y [riesgos iniciales](../../03-restricciones-y-riesgos/riesgos-iniciales.md). — Explícito los hechos; los controles son una propuesta.

## 9. Decisiones pendientes y responsables

| Quién | Qué decide | Referencia |
|---|---|---|
| **Daniel** | Si los tres procesos están bien descritos; las preguntas de cada expediente; el archivo de reglas, el motor y los anexos; los casos grabados de T6 y T9 | Expedientes de [T4](../../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md), [T6](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md) y [T9](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) |
| **Miki** | Qué datos pueden ir a herramientas externas; cuánta autonomía tiene el sistema; los umbrales; qué espera de la revisión de millas; el orden de las olas | P-03, P-13, P-19 ([preguntas abiertas](../../01-contexto/preguntas-abiertas.md)) |
| **Fabián** | Acceso de solo lectura al módulo de gastos y al MCP; qué puede exportar y escribir un agente; dónde correría el sistema; una vía permitida para Expedia | P-05, P-29, P-31, E-14 |
| **Natalia** | Compartir el tablero de FigJam con Fabián; enviar los mensajes de validación | [Bitácora](../../00-bitacora.md) |

## 10. Próximos pasos hasta el viernes 2026-12-18

1. **Validación con Daniel, por mensajes.** El material va en tandas cortas, con dos casos grabados por tarea por canal privado. Sus respuestas se registran en el registro de validación de cada expediente.
2. **Decisiones de Miki y accesos de Fabián:** se piden en paralelo.
3. **Integración de las respuestas.** Lo que no llegue queda como pendiente aceptado por escrito, y así se puede cerrar la fase 1 de las tres tareas.
4. **Cierre del ticket:** qué se entendió, qué se modeló, qué quedó abierto y quién lo responde.

Hasta que los procesos estén validados no se construye nada. Solo después se diseña y se ensaya, empezando por la categorización con datos ficticios. Antes solo se hacen pruebas de viabilidad con datos ficticios: comprueban un riesgo técnico, como la escritura en el Excel, y no construyen el producto.

## Anexo A. Fuentes

| Fuente | Qué es | Cómo se cita |
|---|---|---|
| Sesión de observación de Daniel, 2026-12-09 | Transcripción de la sesión en que Daniel mostró su trabajo | `[S mm:ss]` · [nota de la sesión](../../02-entendimiento/sesiones/2026-12-09-observacion.md) |
| Reunión de arranque, 2026-12-09 | Transcripción de la reunión con Finanzas y el equipo técnico | `[R mm:ss]` · [nota de la reunión](../../01-contexto/2026-12-09-reunion-arranque.md) |
| Archivos de Daniel, 2026-12-11 | Los cuatro documentos de memoria de su asistente; no se versionan | `[LLC Lnn]`, `[DV Lnn]`, `[36PP Lnn]`, `[Sales Lnn]` |
| Reunión con Fabián, 2026-12-11 | No está grabada; consta lo que informó Natalia | [Bitácora](../../00-bitacora.md) |

## Anexo B. Glosario breve

- **Archivo de trabajo:** la copia del Excel financiero donde el asistente incorpora los movimientos.
- **Archivo principal:** el Excel del que salen el P&L y el flujo de caja; probablemente el libro maestro v9.
- **PO:** orden de compra; aquí, la referencia que asigna cada gasto a un proyecto o un uso interno.
- **Habilidad (skill):** un paquete de instrucciones y código que el asistente usa para una tarea.
- **MCP:** la conexión que el ERP ya ofrece para que un agente consulte sus datos.
- **Ola:** un grupo de procesos que entra junto, después de validar el anterior.

## Anexo C. Dónde está el detalle

- **Mapa de procesos:** [mapa-de-procesos.md](../../02-entendimiento/mapa-de-procesos.md).
- **Expedientes:**
  - T4: [entendimiento](../../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) y [modelo](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md);
  - T6: [entendimiento](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md) y [modelo](../../procesos/4-puntos-de-fidelidad/2-modelo.md);
  - T9: [entendimiento](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) y [modelo](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md).
- **Herramientas:** [herramientas por proceso](../04-propuesta-agentica/herramientas-por-proceso.md) y [propuesta agéntica](../04-propuesta-agentica/propuesta-agentica.md).
- **Tablero de FigJam del proyecto:** [portada](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=10-455).
  - 7: cadena de procesos;
  - 8: T4;
  - 9: T6;
  - 10: T9;
  - 11: herramientas;
  - 12: panorama;
  - 13: incorporación por olas.
