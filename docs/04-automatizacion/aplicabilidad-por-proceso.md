---
tipo: propuesta
estado: borrador
fecha: 2026-12-23
tarea: IFCORE-619
vigencia: vigente
---

# Aplicabilidad por proceso

**Estado:** borrador · **Fecha:** 2026-12-15 · **Actualizado:** 2026-12-23 · **Para:** Fabián y la dirección; lo revisa Natalia

> **Qué es y qué no es.**
> - Califica qué tan difícil es automatizar cada proceso y dice qué parte se puede hacer primero. Cubre los seis reportes que recibe el Gerente y los demás procesos del [mapa de procesos](../02-entendimiento/mapa-de-procesos.md).
> - **No propone el orden.** Lo decidió Natalia el 2026-12-22: es el del correo del Gerente, un proceso a la vez ([bitácora](../00-bitacora.md)). Este documento dice qué dificultad espera en cada puesto y de quién depende. — Explícito la decisión
> - Responde a dos pedidos. Fabián pidió separar lo que depende de Tecnología de lo que se puede empezar con Daniel ([reunión del 16](../02-entendimiento/sesiones/2026-12-16-avance-del-agente.md) [37:58–40:20]). Natalia pidió el análisis proceso por proceso, con el estado del arte de cada uno ([bitácora](../00-bitacora.md), 2026-12-15). — Explícito
> - No es un diseño: no elige herramientas, que se deciden en la fase 3 ([metodología](../00-metodologia.md), «Fases por tarea»). Daniel no ha validado el modelo de ningún proceso. — Explícito
> - Las bandas de dificultad son el aporte de este documento, y son **Inferidas**.

## En dos minutos

- **El orden vigente:** recibos pendientes por titular, transacciones sin categorizar en QuickBooks, inventario, puntos de fidelidad y gastos de TI. El análisis de caja va al final. — Explícito (BIT, 2026-12-22)
- **Cinco de los seis tienen una primera parte de dificultad media.** Se puede preparar con archivos que ya existen, menos en QuickBooks, que espera una conexión. — Inferido
- **Gastos de TI sale en banda alta, y no por la técnica.** El 21 el reporte no estaba armado, y no hay formato ni reglas escritas (S21, R5). Definirlo con el Gerente es lo que más baja su dificultad. — Inferido
- **El proceso completo es de banda alta en los seis.** Cada uno termina en una página con usuario y clave, en una escritura contable, en el criterio de Daniel o en algo sin definir. — Inferido
- **Los demás procesos esperan.** T4 deja de ser el primero: su lectura de extractos quedó en pausa, como respaldo (BIT, 2026-12-21). Sigue siendo la base, porque los reportes salen de los movimientos ya categorizados [21 17:02–17:03]. — Explícito
- **El valor no entra en la banda:** no hay línea base de ningún proceso (P-09). — Explícito
- **La autonomía empieza en modo sombra** en cada proceso y sube por tipo de caso, con evidencia. Los umbrales los fija Miki. — Explícito (MET, «Autonomía»; decisión de Natalia del 2026-12-15, BIT)

## Cómo leer este documento

| Clave | Documento |
|---|---|
| MET | [Metodología](../00-metodologia.md) |
| BIT | [Bitácora](../00-bitacora.md) |
| INF | [Informe de procesos](../archivo/02-entendimiento/IFCORE-619-informe-de-procesos.md) |
| MAPA | [Mapa de procesos](../02-entendimiento/mapa-de-procesos.md). «Ficha de PR-xx» remite a su ficha SIPOC, en la sección 5 |
| INV | [Inventario de tareas](../02-entendimiento/inventario-de-tareas.md) |
| MFA | [Mapa de flujos y accesos](../02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md), con una nota por cuenta en `02-entendimiento/cuentas/` |
| HPP | [Herramientas por proceso](../archivo/04-propuesta-agentica/herramientas-por-proceso.md) |
| VP | [Dictamen de viabilidad por proceso](../archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md), del 2026-12-14 |
| CV | [Criterios de viabilidad](criterios-de-viabilidad.md) |
| REQ | [Qué necesitamos de cada reporte](../02-entendimiento/requisitos-por-reporte.md) |
| S21 | [Sesión del 2026-12-21](../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md). R1 a R6 son sus secciones |
| T10-M | [Modelo](../procesos/1-recibos-pendientes/2-modelo.md) de T10 |
| T17-E | [Entendimiento y modelo](../procesos/2-quickbooks-sin-categorizar/1-entendimiento.md) de T17 |
| LAB | [Resultados y límites](../archivo/05-prueba-de-concepto/4-resultados-y-limites.md) y [procesos](../archivo/05-prueba-de-concepto/2-procesos.md) de la prueba de concepto |
| PAG | [Propuesta agéntica](../archivo/04-propuesta-agentica/propuesta-agentica.md) |
| RyC, RI | [Restricciones y criterios](../03-restricciones-y-riesgos/restricciones-y-criterios.md) y [riesgos iniciales](../03-restricciones-y-riesgos/riesgos-iniciales.md) |
| T4-E, T4-M | [Entendimiento](../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) y [modelo](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) de T4 |
| T6-E, T6-M | [Entendimiento](../procesos/4-puntos-de-fidelidad/1-entendimiento.md) y [modelo](../procesos/4-puntos-de-fidelidad/2-modelo.md) de T6 |
| T9-E, T9-M | [Entendimiento](../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) y [modelo](../procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md) de T9 |
| P-xx, E-xx | [Preguntas abiertas](../01-contexto/preguntas-abiertas.md) y dudas del [levantamiento](../02-entendimiento/IFCORE-619-levantamiento.md). P-T6-xx, P-T9-xx y U-T9-xx son preguntas de cada expediente |
| `[S mm:ss]`, `[R mm:ss]` | [Sesión de observación](../02-entendimiento/sesiones/2026-12-09-observacion.md) y [reunión de arranque](../01-contexto/2026-12-09-reunion-arranque.md), del 2026-12-09 |
| `[16 mm:ss]`, `[21 hh:mm]` | [Reunión del 2026-12-16](../02-entendimiento/sesiones/2026-12-16-avance-del-agente.md), por minuto de grabación, y sesión del 2026-12-21, por hora del reloj |

- **Etiquetas:** **Explícito** (lo dice la fuente), **Inferido** (se deduce de ella) y **Por confirmar** (depende de una pregunta abierta).
- **Datos:** sin cifras, cuentas, correos ni credenciales. Las personas distintas de Natalia, Daniel, Miki y Fabián se nombran por su rol.
- **Las bandas y los escalones de partida y de destino** son siempre Inferidos, aunque no se repita la etiqueta.

## 1. Método de aplicabilidad

### 1.1 Qué se califica

Cada proceso se califica dos veces, con la misma tabla — Inferido (propuesta de este documento):

- **Alcance propuesto:** lo que se podría automatizar primero, con las fuentes que ya existen y sin accesos nuevos a portales ni a buzones. Es la línea «Qué se automatiza» de cada ficha.
- **Destino:** el proceso completo, con su escalón de autonomía de destino.

La diferencia importa por dos razones — Inferido:

- «Automatizar una parte» y «no automatizar» son resultados válidos (MET, «Fases por tarea», fase 3).
- En los recibos, los puntos y los vuelos cancelados, la parte local es más sencilla que el proceso completo.

La vía puede ser distinta en cada proceso. Fabián planteó que lo más fácil puede ser una habilidad, adaptar el MCP o una aplicación sencilla en el escritorio, según el tiempo y el beneficio de cada caso [R 01:04:14]. — Explícito (RyC, R3)

### 1.2 Las dimensiones

Seis dimensiones puntúan como baja, media o alta. La séptima, el valor, se anota pero no puntúa.

| # | Dimensión | Baja | Media | Alta | De dónde sale el criterio |
|---|---|---|---|---|---|
| 1 | **Fuente del dato** | Local: archivos que Daniel ya tiene (CSV, Excel, PDF). O un tema que el MCP ya expone | MCP o API pendiente: el dato está en el ERP o en otro sistema con una vía oficial, pero todavía no se expone o no hay acceso de lectura | Portal de un tercero o buzón sin una vía permitida: condiciones de uso o autorización del titular | HPP, «Vía de cada proceso según Fabián»; MFA, sección 5, «Orden de preferencia»; P-05 |
| 2 | **Reglas documentadas y deterministas** | Escritas y deterministas: una tabla, una lista cerrada o un emparejamiento exacto | Escritas, pero las vigentes no llegaron, o hay decisiones de criterio sin regla | Sin escribir, o dependen de interpretar texto libre | MET, «Tablas de decisión»; CV, criterio 4 |
| 3 | **Madurez del modelo** | Expediente con los cuatro modelos y casos de validación, listo para validar | Material escrito de Daniel sin expediente, o un expediente que sale de un solo tramo de observación | Sin material, o la rutina no se ha observado | MET, «Fases por tarea»: las fases van de la 1 a la 6, y ningún modelo está validado |
| 4 | **Riesgo de escritura** | No escribe en los libros: informa, propone o escribe un archivo propio | Escribe en un libro con fórmulas que usa solo ese proceso. Hereda la restricción de K-01: no guardarlo de forma normal | Escribe en un libro que comparten varios procesos (K-09), en el libro maestro, en el ERP o en la contabilidad | T4-M, sección 4.3; MAPA, sección 4; VP, «La escritura en el Excel» |
| 5 | **Dependencia de TI o de terceros**, aparte del acceso al dato | Ninguna nueva | De lo que cubra o decida otro equipo o sistema: P-04, P-29, P-36, u otros sistemas de origen | De un tercero o de cada titular, más allá de la fuente | CV, criterios 1 y 2; RyC, R8 |
| 6 | **Juicio humano** | Pocos casos dudosos, que la regla por defecto manda a revisión | Decisiones reservadas a Daniel en cada lote, separables de lo rutinario | El criterio de Daniel interviene en casi cada caso | MET, «Autonomía»; T4-M, sección 4.2 |
| 7 | **Valor** | — | — | — | No puntúa: no hay línea base (P-09). Se anota la frecuencia declarada como indicio, y el valor lo pondera Miki con los criterios de priorización (RyC) |

**Lo que no distingue un proceso de otro.** Hay preguntas que afectan a todos los procesos (VP, «Las decisiones que más desbloquean»), así que no suben la banda: se listan como bloqueos comunes en la sección 2. — Inferido

- P-03: qué datos pueden ir a herramientas externas.
- P-13 y P-19: los umbrales.
- P-41: quién aprueba si Daniel no está.
- E-14: dónde corre y quién lo opera.
- P-09: la línea base.

### 1.3 Tabla de decisión de la banda

- **Entradas:** la fuente, con sus cuatro valores (local, MCP disponible, MCP o API pendiente, portal o buzón), y el nivel de las otras cinco dimensiones que puntúan.
- **Política de resolución: prioridad,** con el orden alta > media > baja. Gana la banda más alta entre las reglas que se cumplen. Así, una dimensión muy difícil no se compensa con varias fáciles. — Inferido
- **Regla por defecto:** si falta el dato de una dimensión, el proceso queda «SIN CLASIFICAR» y se revisa con Natalia. Así el hueco se ve (MET, «Tablas de decisión»).

| Regla | Fuente | Dimensiones en alta, sin contar la fuente | Dimensiones en media | Banda | Ejemplo resuelto |
|---|---|---|---|---|---|
| R-AP-01 | Portal o buzón sin vía permitida | Cualquiera | Cualquiera | **Alta** | Destino de T9: detectar la cancelación en el buzón o en Expedia |
| R-AP-02 | Cualquiera | Dos o más | Cualquiera | **Alta** | PR-05: reglas sobre texto libre y juicio alto |
| R-AP-03 | Cualquiera | Una | Cualquiera | **Media** | T4: solo la escritura es alta |
| R-AP-04 | MCP o API pendiente | Ninguna | Cualquiera | **Media** | Alcance propuesto de T17: necesita leer QuickBooks y el módulo |
| R-AP-05 | Local o MCP disponible | Ninguna | Tres o más | **Media** | Alcance propuesto de T9: reglas, madurez y juicio en media |
| R-AP-06 | Local o MCP disponible | Ninguna | Dos o menos | **Baja** | PR-06: solo la madurez y la escritura en media |
| R-AP-99 | Falta el dato de una dimensión | — | — | **SIN CLASIFICAR** → revisión | Ningún proceso, hoy |

**Solapes y huecos.** — Inferido

- R-AP-01 y R-AP-02 pueden cumplirse a la vez, y dan la misma banda.
- R-AP-04, R-AP-05 y R-AP-06 no se solapan, porque piden fuentes o recuentos distintos.
- No hay huecos: toda combinación con los datos completos cae en una regla.

### 1.4 Los escalones de autonomía

Cada automatización se divide en cuatro etapas: obtener la información, analizarla, decidir y ejecutar. Cada etapa tiene su propio escalón (MET, «Autonomía»). — Explícito

| Escalón | Qué hace el agente | Qué hace la persona | Fuente |
|---|---|---|---|
| Manual | Nada | Todo | Es el escalón de hoy en T9, por ejemplo (T9-M, sección 4.1) — Explícito |
| 1. Modo sombra | Prepara el resultado, sin efecto | Sigue con el proceso manual, que es el oficial | MET, «Autonomía» y fase 5 de «Fases por tarea» — Explícito |
| 2. Sugerencia | Propone, con la evidencia de dónde sale cada propuesta | Decide y ejecuta. Se registra si acepta la propuesta tal cual, si la edita o si la rechaza | MET, «Autonomía» — Explícito |
| 3. Aprobación previa | Ejecuta solo lo que la persona aprueba | Aprueba antes | MET, «Autonomía» — Explícito |
| 4. Ejecución con revisión | Ejecuta | Revisa después. El destino es revisar solo las excepciones | MET, «Autonomía»; decisión de Natalia del 2026-12-15 (BIT) — Explícito |

**Reglas que valen para todos los procesos** — Explícito (MET, «Autonomía»):

- **Sube por tipo de caso, no en bloque.** Sube solo cuando se cumplen, durante varios ciclos seguidos, los umbrales fijados antes.
- **Baja un escalón automáticamente** ante cualquier cambio de modelo, prompt, herramienta o fuente de datos, o ante un incidente.
- **Siempre con aprobación:** pagos, envíos externos y crear programas de fidelidad.
- **Los umbrales los fija Miki** (P-13, P-19).
- **Contra la aprobación por inercia:**
  - errores sembrados en lo que revisa Daniel;
  - la evidencia junto a cada propuesta;
  - un límite de aprobaciones.

**Partida y destino.** Así se usan en las fichas — Inferido:

- **El escalón de partida** rige desde la fase 5, la validación en paralelo. Antes solo hay ensayos con datos ficticios (MET, «Fases por tarea»; VP, «Qué se puede hacer ya y dónde está la línea»).
- **El escalón de destino** es el más alto que permitirían las reglas de arriba, por tipo de caso. Llegar a él depende de los umbrales de Miki.
- **Para que funcione aunque Daniel no esté** hace falta un aprobador suplente (P-41). Daniel pidió que funcione en otros equipos y aunque él no esté [S 33:15–34:33]. — Explícito el pedido (BIT, 2026-12-15)

### 1.5 Qué relación tiene la banda con el orden

- **El orden no sale de la banda.** Es el del correo del Gerente, por decisión de Natalia del 2026-12-22 (BIT). — Explícito
- **La banda dice qué esperar en cada puesto:** qué parte se puede preparar ya, qué necesita una respuesta y de quién. — Inferido
- **Se pasa al siguiente** cuando el proceso queda en manos de Daniel para revisarlo, o cuando espera a otra persona. La espera se anota con quién y desde cuándo (BIT, 2026-12-22). — Explícito
- **Los procesos que no están en la lista** no tienen puesto. Su alcance lo decide Miki (P-39). — Explícito la pregunta

## 2. La banda de cada proceso

### 2.1 Los seis reportes, en el orden vigente

Los niveles son los del alcance propuesto. La última columna da la banda del proceso completo.

| Puesto | Proceso | Fuente | Reglas | Madurez | Escritura | Dependencia | Juicio | Banda del alcance propuesto | Banda del destino |
|---|---|---|---|---|---|---|---|---|---|
| 1 | T10 y T7 · Recibos pendientes por titular | Local | Media | Media | Baja | Media | Media | **Media** (R-AP-05) | Alta (R-AP-01) |
| 2 | T17 · Sin categorizar en QuickBooks | API y MCP pendientes | Media | Media | Baja | Media | Media | **Media** (R-AP-04) | Alta (R-AP-02) |
| 3 | T1 · Inventario de activos | Local | Media | Media | Baja | Media | Media | **Media** (R-AP-05) | Alta (R-AP-01) |
| 4 | T6 · Puntos de fidelidad | Local | Media | Media | Baja | Media | Media | **Media** (R-AP-05) | Alta (R-AP-01) |
| 5 | T18 · Gastos de TI | Local | Alta | Alta | Baja | Media | Media | **Alta** (R-AP-02), hasta que se defina el reporte | Alta (R-AP-02), por lo mismo |
| 6 | T2 · Análisis de caja semanal | Local | Media | Media | Baja | Media | Alta | **Media** (R-AP-03) | Alta (R-AP-02) |

### 2.2 Los demás procesos, sin puesto

| Proceso | Fuente | Reglas | Madurez | Escritura | Dependencia | Juicio | Banda del alcance propuesto | Banda del destino |
|---|---|---|---|---|---|---|---|---|
| T4 · PR-01 · Categorización de Inflight LLC | Local | Media | Baja | Alta | Baja | Media | **Media** (R-AP-03) | Media por el módulo; alta por la página del banco |
| T9 · Vuelos cancelados | Local | Media | Media | Baja | Baja | Media | **Media** (R-AP-05) | Alta (R-AP-01) |
| PR-06 · Droneview | Local | Baja | Media | Media | Baja | Baja | **Baja** (R-AP-06) | Baja |
| T15 · PR-08 · Libro mayor de 36PP | Local | Media | Media | Alta | Baja | Media | **Media** (R-AP-03) | Media |
| T14 · PR-05 · Seguros | Local | Alta | Media | Baja | Baja | Alta | **Alta** (R-AP-02) | Alta |
| PR-07 · Categorización de 36PP | Local | Media | Media | Alta | Baja | Alta | **Alta** (R-AP-02) | Alta |
| T16 · PR-09 · Resumen de ventas | Local | Baja | Media | Baja | Baja | Media | **Baja** (R-AP-06). Ya automatizado | Baja |
| T13 · PR-03 · Comparación con TI | Local | Baja | Media | Alta | Media | Media | **Media** (R-AP-03), si sigue | Se decide antes (P-36) |

- **Cada nivel** sale de la ficha del proceso, en la sección 3. — Inferido
- **Sin calificar:** T3, T5, T8 y T12 (INV). No están en la lista del Gerente ni tienen ficha propia en MAPA. T11, la asignación de PO, se explica en la ficha 1. — Explícito que figuran en INV
- **Bloqueos comunes a todos:** P-03, P-13, P-19, P-41, E-14 y P-09. — Explícito cada pregunta (VP, «Las decisiones que más desbloquean»)
- **El alcance** (P-39 y P-25) afecta a lo que no es T4, T6 ni T9, que son lo que cubre el ticket (INV, «Ticket en Jira»). Cuatro de los cinco reportes del correo quedan fuera de esa lectura: conviene que Miki y Fabián la actualicen. — Inferido

## 3. Fichas por proceso

Primero los seis reportes, en el orden vigente. Después, los demás.

### 1. T10 y T7 — Recibos pendientes por titular

- **Qué pide el Gerente:** cuántos recibos faltan por titular, a la fecha [21 15:39–15:40]. — Explícito
- **Estado del arte:**
  - **Cómo se hace hoy.** Daniel exporta los gastos del módulo en CSV. Su asistente los compara con el archivo de categorización, marca cada fila con un color y arma el reporte por titular y por mes. Daniel revisa las filas marcadas [21 16:01–16:21]. — Explícito
  - **El pendiente no siempre es real.** El módulo marca como faltantes recibos que Daniel ya subió [21 16:14–16:19]. — Explícito
  - **Lo construido.** Un recuento por titular y por mes, desde el archivo exportado, en el laboratorio y con datos inventados. No pasa por el libro de Daniel, así que no descarta los pendientes falsos. — Explícito (BIT, 2026-12-22)
  - **Su modelo.** Tiene los cuatro modelos en borrador; falta completar la regla que dice qué pendiente es falso (T10-M, tabla D). — Explícito
- **Vía según Fabián:** el módulo, por el MCP, pendiente (P-05). Bajar recibos con usuario y clave corre en un equipo local [16 27:15]. — Explícito
- **Cuentas y vía de acceso:**
  - **[Módulo de gastos](../02-entendimiento/cuentas/erp-modulo-de-gastos.md):** hoy, el archivo que exporta una persona; el objetivo es la lectura propia (P-05, P-20). — Explícito
  - **Cuentas de proveedores y buzones:** sin acceso. Los autoriza el Gerente (P-11). — Explícito (REQ)
- **Dificultad:**
  - **Alcance propuesto: media** (R-AP-05). Falta una regla para reconocer reembolsos y pagos de la tarjeta, y el significado oficial de los estados (P-47). Tecnología podría entregar el mismo reporte desde el módulo [21 16:21].
  - **Destino: alta** (R-AP-01). Bajar los recibos exige entrar a cuentas de proveedores o leer buzones.
- **Qué se automatiza:** contar por titular y por mes, y decir qué pendientes ya tienen su recibo bajado. — Explícito que está construido en el laboratorio (BIT, 2026-12-22)
- **Qué no se automatiza:** — Explícito (T10-M, sección 4)
  - decidir si un pendiente es falso;
  - cambiar un PO ya escrito;
  - reclamar un recibo y entregar el reporte al Gerente.
- **Qué queda aparte.** Asignar el PO a un gasto y calcular el reembolso de un viaje (T11) sigue siendo decisión de Daniel (MAPA, ficha de PR-02). La regla para elegir el PO no está escrita (T10-M, tabla F). — Explícito
- **Autonomía de partida:** modo sombra: el recuento se compara con el reporte de Daniel del mismo día.
- **Autonomía de destino:** el recuento, en revisión por excepción; los pendientes falsos y los PO, con Daniel.
- **Puede no hacer falta.** Si el módulo entrega pronto el reporte, el recuento no pasa del laboratorio. — Explícito (BIT, 2026-12-22)
- **Bloqueos:** P-05, P-11, P-47, P-54 y P-62; la fecha del reporte del módulo. — Explícito
- **Siguiente paso:** que Daniel comparta la exportación y valide las reglas, y que Miki autorice usar datos reales (P-03). — Explícito (BIT, 2026-12-22)

### 2. T17 — Transacciones sin categorizar en QuickBooks

- **Qué pide el Gerente:** cuántas transacciones faltan por categorizar en cada compañía, a la fecha. Mide lo que les falta a los contadores externos [21 15:40]. — Explícito
- **Estado del arte:**
  - **Cómo se hace hoy.** Daniel entra a QuickBooks y revisa seis compañías, cuenta por cuenta. Anota cuántas hay por mes y busca la categoría que debería llevar cada una, en el módulo o en el Excel [21 15:41–16:01]. — Explícito
  - **El límite.** La API de QuickBooks no deja leer ni aceptar los pendientes del banco. El conector oficial del proveedor sí llega, pero solo dentro del asistente de Daniel y con su confirmación (S21, «Hallazgo técnico»). — Explícito
  - **Lo construido.** Un lote semanal con aprobación, con datos inventados. Corrige gastos ya registrados: **no produce el reporte de los lunes** (T17-E). — Explícito
- **Vía según Fabián:** no consta en las fuentes. Lo que tiene API se puede desplegar [16 27:15]. — Explícito la regla general; Inferido que aplique aquí
- **Cuentas y vía de acceso:**
  - **QuickBooks:** sin nota de cuenta. Ya existe una aplicación para facturas y presupuestos; sus permisos están por confirmar (P-49), igual que la conexión de cada compañía (P-52). — Explícito
  - **Módulo de gastos y Excel de cada compañía:** de ahí salen las categorías [21 15:59–16:00]. — Explícito
- **Dificultad:**
  - **Alcance propuesto: media** (R-AP-04). Deducir los pendientes, comparando los movimientos del banco con lo ya registrado, es una de las opciones de P-51. Necesita dos lecturas que hoy no hay.
  - **Destino: alta** (R-AP-02). Escribir en la contabilidad es la escritura de mayor riesgo, y depende del proveedor y de los contadores externos.
- **Qué se automatiza:** preparar el recuento por compañía, cuenta y mes, con la categoría sugerida cuando ya esté revisada. — Inferido
- **Qué no se automatiza:**
  - escribir en la contabilidad sin aprobación — Explícito (T17-E, sección 4);
  - reconectar un banco: lo hace el Gerente [21 15:57] — Explícito;
  - dar por buena la categoría del módulo sin revisar [21 15:50–15:51] — Inferido.
- **Autonomía de partida:** modo sombra, comparado con el Excel de los lunes.
- **Autonomía de destino:** el recuento, en revisión por excepción; cada lote que se escriba, con aprobación previa.
- **Bloqueos:** P-51, P-49, P-52, P-05 y P-55. — Explícito
- **Siguiente paso:** que Miki y Fabián elijan el camino (P-51). Sin eso no se sabe qué construir. — Inferido

### 3. T1 — Inventario de activos fijos

- **Qué pide el Gerente:** el inventario (S21, «De dónde sale la lista»). — Explícito. El reporte de Daniel trae unidades y valor por categoría, país y compañía, los seguros y los equipos asignados [21 16:37–16:39]. — Explícito
- **Estado del arte:**
  - **Cómo se hace hoy.** Una skill de Daniel saca las compras de activos del archivo de categorización y comprueba que estén en el inventario. Una compra de varias unidades se convierte en una fila por unidad [21 16:23–16:28]. — Explícito
  - **Lo manual.** Completar subcategoría, estado y ubicación, y entrar a Amazon por el detalle de cada pedido [21 16:27–16:36]. — Explícito
  - **Lo que viene.** Tecnología trabaja en que el módulo pida el detalle del activo en cada compra [21 16:25]. — Explícito
  - **Lo construido:** nada. Tiene [expediente](../procesos/3-inventario/1-entendimiento.md) y modelo en borrador desde el 2026-12-23. — Explícito
- **Vía según Fabián:** hoy el ERP tiene un flujo de inventario (P-04). Si el reporte se leerá de ahí, y cuándo: Por confirmar (P-60).
- **Cuentas y vía de acceso:** la base de inventario y la pestaña de compras, por archivos; Amazon, hoy con la sesión de Daniel y sin otra vía definida (P-59). — Explícito
- **Dificultad:**
  - **Alcance propuesto: media** (R-AP-05). Las reglas están en una skill que no ha llegado, el módulo puede reemplazar la fuente y varios campos piden el criterio de una persona.
  - **Destino: alta** (R-AP-01), por Amazon.
- **Qué se automatiza:** listar las compras que no están en el inventario, proponer una fila por unidad y armar el resumen. — Inferido
- **Qué no se automatiza:** — Inferido
  - el estado, la ubicación y qué unidad tiene garantía, que no se sabe sin el serial [21 16:29];
  - entrar a Amazon con la sesión de Daniel.
- **Autonomía de partida:** modo sombra.
- **Autonomía de destino:** la lista de faltantes, en revisión por excepción; las filas nuevas, con aprobación previa.
- **Bloqueos:** P-59, P-60 y P-12; la base, la skill y un reporte de modelo (REQ, sección 3). — Explícito
- **Siguiente paso:** validar su expediente con Daniel y pedir a Fabián la fecha del módulo (P-60), que decide si vale la pena construir algo mientras tanto. — Inferido

### 4. T6 — Puntos de fidelidad

- **Qué pide el Gerente:** el estado de los puntos. Si es solo si cada viaje acumuló o también el saldo: Por confirmar (BIT, 2026-12-22).
- **Estado del arte:**
  - **Cómo se hace hoy, según lo visto el 21.** El asistente de Daniel lleva los viajes a una pestaña, marca los personales como «no aplica» y otra herramienta busca los tiquetes en la cuenta de empresa de American Airlines. Daniel tuvo que pasar él mismo el control antirrobots [21 16:39–16:49]. — Explícito
  - **Lo construido.** Un comprobador en el que la persona entra y el programa compara, y un agente que lee otro programa con una cuenta de práctica, probado después con una cuenta personal (PR 24, sin integrar y por decidir). — Explícito (REQ, sección 4)
  - **Lo observado el 9.** Un proyecto del asistente de Daniel abre Expedia con la sesión de Daniel y revisa las reservas línea por línea [S 27:15–30:32]. Las cuentas de las aerolíneas se revisan a mano [S 53:58–54:17]. — Explícito (INV, T6)
  - **El resultado.** Lo prioritario es confirmar que hubo puntos [S 44:35]. El vuelo queda «chequeado», y el día 9 no se anotaba en ningún sitio [S 39:26]. El 21, Daniel ya lo anota en la pestaña de viajes [21 16:49]. — Explícito (INF, sección 5.2)
  - **Lo que propuso Miki** [R 45:22] — Explícito (INV, T6):
    - verificar que se cargaron las millas;
    - si el programa no existe, crearlo con aprobación;
    - avisar si faltan, pasada una semana.
  - **El alcance.** Se empieza solo con el programa de Inflight LLC [R 51:19]. — Explícito (INV, T6)
  - **La propuesta de Fabián.** Consultarlo desde un asistente por el MCP de la plataforma [R 46:37]. — Explícito (INV, T6)
  - **Su modelo.** Ningún archivo de Daniel describe T6: el modelo sale de una sola observación (P-35). — Explícito (HPP, T6)
- **Vía según Fabián:** las millas, por el MCP, que todavía no las expone. — Explícito (HPP)
- **Cuentas y vía de acceso:**
  - **[Expedia](../02-entendimiento/cuentas/expedia.md).** Hoy, por archivos; objetivo, usuario propio. En la reunión se acordó que el asistente abriera Expedia con el navegador y que una persona presente le indicara qué hacer [R 01:00:07–01:00:29]. Sus condiciones de uso lo impiden (P-31). — Explícito (BIT, 2026-12-15)
  - **[American Airlines, cuenta empresarial](../02-entendimiento/cuentas/american-airlines-empresarial.md).** Hoy, por archivos; objetivo, usuario propio. — Explícito (BIT, 2026-12-15)
    - Daniel es administrador [S 38:16].
    - La página siempre pide un código, que llega al correo de una persona [S 31:01–31:26].
    - Según Daniel, el programa incluye Iberia [R 48:08].
    - Exige permiso escrito para usar herramientas de IA (LAB, «Millas y puntos»).
  - **Tercera ola:** [Iberia](../02-entendimiento/cuentas/iberia.md) y [Avianca](../02-entendimiento/cuentas/avianca.md). **Fuera por ahora:** las [cuentas personales](../02-entendimiento/cuentas/aerolineas-cuentas-personales.md) [R 51:19]. — Explícito (MFA, sección 3)
  - **[Tarjetas de crédito](../02-entendimiento/cuentas/tarjetas-de-credito-inflight-llc.md):** la tarjeta con que se pagó indica la cuenta de puntos [S 41:18]. — Explícito
  - **Vía del agente en el alcance propuesto:** ninguna cuenta. Usa la pestaña de viajes y la evidencia que aporte la persona que entra (P-42). — Inferido
  - **Vía de destino:** las millas por el MCP, o un rol de consulta en el programa de la empresa que no pida un código en cada ingreso. Nunca la sesión de Daniel ni códigos reenviados. — Inferido (HPP, «Principios»; MFA, sección 5)
- **Dificultad:**
  - **Alcance propuesto: media** (R-AP-05). Las reglas están sin validar, el modelo sale de poca observación, y hace falta un equipo que no sea el de Daniel (P-61).
  - **Destino: alta** (R-AP-01), por Expedia y la cuenta de la aerolínea.
  - Si el resultado se anota en las columnas de acción y de puntos de la pestaña de tarjetas, que T4 deja vacías (MAPA, ficha de T6), la escritura pasa a alta y la banda sigue en media (R-AP-03).
- **Qué se automatiza:**
  - registrar el resultado de cada vuelo y darle seguimiento, con la evidencia que aporte Daniel — Explícito (VP, «Veredicto por proceso»);
  - listar los cargos de vuelo y proponer la cuenta de puntos — Inferido (HPP, tabla de T6);
  - comparar vuelo y actividad, cuando haya una fuente permitida — Inferido (HPP, tabla de T6).
- **Qué no se automatiza:** — Explícito (HPP, «Qué no se automatiza»)
  - las cuentas personales;
  - Expedia, mientras siga abierta P-31;
  - usar la sesión de otra persona o códigos reenviados;
  - crear un programa o reclamar puntos sin aprobación;
  - decidir sobre un cargo sin reserva.
- **Autonomía de partida:** modo sombra, como pidió el dictamen para T6 — Explícito (VP, «Qué cambia en la propuesta»). Después, sugerencia: el agente propone la cuenta y Daniel decide.
- **Autonomía de destino:**
  - el registro y la comparación, en revisión por excepción;
  - crear programas y reclamar, siempre con aprobación (MET, «Autonomía»; RyC, R4).
- **Bloqueos:** — Explícito cada pregunta
  - el alcance y el entregable que espera Miki (P-T6-M01 a P-T6-M03);
  - un caso de la cuenta de la empresa (P-T6-01);
  - P-08, P-28, P-30, P-31, P-32, P-35 y P-42;
  - en qué equipo corre lo que entra con usuario y clave (P-61);
  - que el MCP exponga las millas (P-05).
- **Siguiente paso:** — Inferido
  - que Daniel comparta la pestaña de viajes y diga qué programas entran;
  - que Miki acepte que entra una persona, o gestione el permiso de la aerolínea;
  - corregir su expediente: la entrada ya no es el cargo del vuelo (S21, «Lo que cambia»).

### 5. T18 — Gastos de TI

- **Qué pide el Gerente:** todo lo relacionado con TI, cuánto se paga y en qué se usa [21 16:53]. — Explícito
- **Estado del arte:**
  - **El reporte no estaba armado el 21** [21 16:53]. — Explícito
  - **Las cuatro partes** (S21, R5) — Explícito:
    - la nube y los servicios de IA, en dos tableros que hoy no tienen responsable (P-53);
    - las licencias, en una hoja que trae claves vigentes (P-58);
    - las suscripciones, en una pestaña con fórmulas.
  - **Lo construido:** nada como proceso. — Explícito (REQ, sección 5)
- **Vía según Fabián:** no consta en las fuentes. Daniel quiere verlo en el módulo de gastos [21 16:51–16:53]. — Explícito
- **Cuentas y vía de acceso:** las licencias y las suscripciones, por archivos y **sin las columnas de claves** (P-58); los tableros, con una lectura por definir (P-53). — Explícito cada pregunta
- **Dificultad: alta** (R-AP-02), en el alcance propuesto y en el destino. No es una dificultad técnica:
  - las reglas no están escritas: falta la lista de departamentos y cómo clasificar algunos servicios;
  - no hay una rutina que observar, porque el reporte no existía.

  Con el formato y las reglas escritas, el alcance propuesto bajaría a **media** (R-AP-05) o a **baja** (R-AP-06). El destino bajaría a **media** (R-AP-04), si los tableros se leen por una vía permitida.
- **Qué se automatiza:** cuando esté definido, reunir las cuatro partes y agruparlas por concepto y departamento. — Inferido
- **Qué no se automatiza:** — Inferido
  - leer o guardar claves;
  - decidir a qué departamento va un gasto sin regla;
  - cambiar los nombres en el tablero de origen: el nombre claro va solo en el reporte [21 16:55–16:56].
- **Autonomía de partida:** ninguna hasta tener un modelo; después, modo sombra.
- **Autonomía de destino:** el recuento, en revisión por excepción; las clasificaciones nuevas, con aprobación previa.
- **Bloqueos:** P-53, P-58 y P-55; el formato y la frecuencia (REQ, sección 5). — Explícito
- **Siguiente paso:** pedir a Daniel el reporte que iba a enviar el 22 [21 16:53] y acordar con Miki el formato. — Inferido

### 6. T2 — Análisis de caja semanal

- **Qué pide el Gerente:** la caja semana a semana, para decidir sobre la línea de crédito y los cobros [21 17:01–17:02]. Lo pidió aparte del correo [21 16:59]. — Explícito
- **Estado del arte:**
  - **Cómo se hace hoy.** La pestaña se calcula con fórmulas: lo real sale de las transacciones y lo futuro, del presupuesto. Daniel pone a mano los criterios, copia el resumen a otro libro, escribe las notas y lo imprime [21 17:00–17:06]. — Explícito
  - **La lógica es de Daniel;** su asistente solo armó las fórmulas [21 17:03–17:05]. — Explícito
  - **Qué cambió.** La rutina, que MAPA daba por no observada, se mostró el 21. No se ha visto una semana completa. — Explícito que se mostró; Inferido lo demás
  - **Lo construido:** nada. — Explícito (REQ, sección 6)
- **Vía según Fabián:** no la nombró. Son libros de Excel, así que es local. — Inferido
- **Cuentas y vía de acceso:** el [Excel financiero](../02-entendimiento/cuentas/excel-financiero.md) (P-27) y el libro del reporte, por archivos. — Explícito
- **Dificultad:**
  - **Alcance propuesto: media** (R-AP-03). Copiar el resumen y comprobar los controles es sencillo; lo alto es el juicio, porque los supuestos y las notas son de Daniel.
  - **Destino: alta** (R-AP-02). Al juicio se suma escribir en el libro maestro, y depende de que la categorización esté al día.
- **Qué se automatiza:** preparar el resumen en el libro del reporte y comprobar los controles, para que Daniel escriba sus notas. — Inferido
- **Qué no se automatiza:**
  - los supuestos de cobro y las notas del análisis [21 17:03–17:05] — Explícito que son suyos;
  - escribir en el libro maestro y enviar el reporte sin su visto bueno — Inferido (HPP, «Principios», punto 4).
- **Autonomía de partida:** modo sombra.
- **Autonomía de destino:** la copia y los controles, en revisión por excepción; el análisis, con Daniel.
- **Bloqueos:** P-10, P-15, P-27 y P-38; el libro de modelo y qué parte quiere automatizar Daniel (REQ, sección 6). — Explícito
- **Siguiente paso:** que Daniel diga si quiere automatizar solo la copia y la impresión, o también las notas. — Explícito el pedido (REQ, sección 6)

### A. PR-01 · T4 — Categorización de los movimientos bancarios de Inflight LLC

- **En pausa.** Desde el 2026-12-21, la lectura de extractos hacia la copia del libro queda como respaldo, porque mejora un camino que Finanzas quiere reemplazar por el módulo. No se borra (BIT). — Explícito
- **Estado del arte:**
  - **Ya está automatizado en parte.** Corre como una skill del asistente de Daniel, con un motor común y un archivo de reglas por entidad. Ese archivo manda sobre lo que Daniel escribió en su documento. — Explícito (INV, T4, «Lo que dicen los archivos de Daniel»)
  - **Cómo corre hoy** — Explícito (INF, sección 5.1; T4-E, «Para validar»):
    - Daniel exporta de Chase dos CSV acumulados del mes, uno de la tarjeta y otro de la cuenta corriente, y pide la ejecución.
    - El asistente importa solo lo nuevo y lo categoriza con una cascada: historial del libro, palabras clave y categoría del banco.
    - Escribe en el archivo de trabajo y marca en naranja lo nuevo.
    - Daniel revisa después y copia a mano al archivo principal.
  - **Cómo escribe.** Edita solo las partes necesarias del libro, porque guardarlo completo ya lo dañó (K-01). No hay aprobación antes de escribir. — Explícito (VP, «La escritura en el Excel»; T4-M, sección 4.1)
  - **El módulo de gastos.** Su agente ya categoriza; a Daniel le falta poder exportar esas transacciones al Excel [S 10:08–10:24], [S 14:29–15:37]. — Explícito (VP, «Las cuatro rutas para T4»)
  - **Lo que prefiere Daniel.** Seguir con su asistente antes que abrir otra plataforma [S 49:47–50:10]. — Explícito (BIT, 2026-12-15)
  - **Su modelo.** Tiene los cuatro modelos y quince casos ficticios de validación, en la fase 1. — Explícito (INF, sección 5.1)
  - **Lo construido.** Un ciclo que categoriza y escribe en una copia, con datos y reglas inventados. La prueba de pausa y reanudación pasa; la de escritura en un libro hecho en Excel sigue sin ejecutar. — Explícito (LAB; VP, «Prueba mínima»)
- **Vía según Fabián:** local, con los CSV y el Excel de Daniel, sin desplegar. — Explícito (HPP)
- **Ruta.** El 2026-12-15, Natalia unió las rutas A y C: el destino es el agente persistente, y su motor de reglas parte de lo que ya usa Daniel. La elección formal sigue siendo de Fabián y de Miki (P-40). — Explícito (Natalia; BIT, 2026-12-15)
- **Cuentas y vía de acceso:**
  - **[Cuenta corriente](../02-entendimiento/cuentas/cuenta-corriente-inflight-llc.md) y [tarjetas de crédito](../02-entendimiento/cuentas/tarjetas-de-credito-inflight-llc.md) de Inflight LLC.** Hoy, por archivos (nivel A); el objetivo es la integración (nivel C). Ya llegan al módulo de gastos por Plaid [R 40:24]. — Explícito
  - **[Excel financiero](../02-entendimiento/cuentas/excel-financiero.md).** Por archivos. El acceso objetivo se define cuando se confirme dónde vive y quién es su dueño (P-27). — Explícito
  - **[Módulo de gastos](../02-entendimiento/cuentas/erp-modulo-de-gastos.md).** Los cargos de la tarjeta ya entran, pero el MCP todavía no los expone (Slack con Fabián, 2026-12-14). — Explícito
  - **Segunda ola:** el [proveedor de nómina](../02-entendimiento/cuentas/proveedor-de-nomina.md) y las [tarjetas subordinadas](../02-entendimiento/cuentas/tarjetas-subordinadas.md). **Fuera por ahora:** las [cuentas de Colombia](../02-entendimiento/cuentas/cuentas-de-colombia-bancolombia.md). — Explícito (MFA, sección 3)
  - **Vía del agente en el alcance propuesto:** los archivos que deja Daniel; no entra a ningún banco. — Explícito (HPP, «Qué no se automatiza»)
  - **Vía de destino.** Natalia indicó que el extracto llegue del correo o de la página del banco con inicio de sesión, y no de la exportación manual (2026-12-15). Tiene las condiciones de P-30, P-32, P-33 y P-11. La otra vía es el módulo de gastos, si basta lo que llega por Plaid (P-33). — Explícito la indicación; Por confirmar la vía
- **Dificultad:**
  - **Alcance propuesto: media** (R-AP-03).
    - Lo alto es la escritura: el archivo de trabajo lo escriben también PR-02 y PR-03 (K-09), y no se puede guardar de forma normal (K-01).
    - Las reglas quedan en media porque las vigentes no han llegado (P-34).
    - El juicio, también en media, por las decisiones reservadas a Daniel (T4-M, sección 4.2).
  - **Destino:** media si el extracto llega por el módulo, y alta (R-AP-01) si hay que entrar a la página del banco.
  - **Si se entregan filas listas para pegar** en lugar de escribir el libro (VP, «La escritura en el Excel»), la escritura baja y el alcance propuesto queda en banda baja (R-AP-06).
- **Qué se automatiza:** — Inferido (HPP, tabla de T4; INF, sección 5.1)
  - leer los CSV, seleccionar lo nuevo y categorizar con código y con las reglas de Daniel;
  - el modelo de lenguaje solo explica los casos dudosos;
  - proponer el lote con su evidencia y escribir solo lo aprobado.
- **Qué no se automatiza:** — Explícito (HPP, «Qué no se automatiza»)
  - la copia al libro maestro (P-38);
  - las decisiones reservadas a Daniel: dividir el préstamo, el PO ADM, los proveedores nuevos y los asuntos abiertos;
  - convertir una corrección en regla sin su validación;
  - escribir en el ERP (P-29);
  - entrar al banco con el navegador, que es un frente posterior.
- **Autonomía de partida:** modo sombra. El agente prepara el lote sin escribir, y Daniel sigue con su proceso. Siguen la sugerencia (filas listas para pegar) y la aprobación previa del lote, que ya es un cambio frente a hoy (INF, sección 5.1, «Cambio frente a hoy»).
- **Autonomía de destino:**
  - ejecución con revisión solo por excepción, en los tipos de caso que cumplan los umbrales; por ejemplo, las filas que tienen base en el historial;
  - los casos dudosos y las decisiones reservadas siguen con Daniel;
  - el libro maestro sigue siendo manual.
- **Bloqueos:** — Explícito cada pregunta
  - la validación de Daniel con 3 a 5 casos (T4-E, «Para validar»);
  - P-34, P-27, P-26, P-38 y P-40;
  - los comunes de la sección 2.
- **Siguiente paso:** ninguno mientras siga en pausa. Si se retoma, hacen falta las reglas vigentes de Daniel (P-34) y una copia del Excel (P-27). — Inferido

### B. T9 — Vuelos cancelados y reembolsos

- **Estado del arte:**
  - **Qué hace Daniel.** Cuando se cancela un vuelo pagado, busca el abono y lo empareja con la cancelación [S 45:28–46:10]. — Explícito (T9-E, «Para validar»)
  - **Qué lo dispara.** Un evento: el aviso que a veces envía el socio a Finanzas, la notificación de Expedia o el itinerario [S 45:01], [S 46:10–46:56]. — Explícito (T9-E, «Para validar»)
  - **Todo es manual.** En T9 no se vio al asistente de Daniel [S 45:01–47:48]. — Explícito (T9-M, sección 4.1)
  - **Parece un control ocasional** y no una rutina. — Inferido (T9-M, sección 0); lo confirma Daniel (P-T9-01)
  - **Lo que Daniel le pediría a un agente:** que revise esos correos [S 47:16] y que dé por conciliado un abono por el mismo importe [S 47:31]. — Explícito
  - **Su modelo.** Ningún archivo de Daniel describe T9: los cuatro modelos salen de un tramo corto de la observación. — Explícito (MAPA, ficha de T9; HPP, T9)
  - **Lo construido.** Propone la pareja de cargo y abono, con datos ficticios. — Explícito (LAB, «Vuelos cancelados»)
- **Vía según Fabián:** local. El abono se busca en la pestaña de la tarjeta, que T4 carga desde los CSV. — Inferido (HPP)
- **Cuentas y vía de acceso:**
  - **[Correo con avisos de cancelación](../02-entendimiento/cuentas/correo-de-cancelaciones.md).** Hoy, ningún acceso; el objetivo es la lectura del correo (nivel B). Ese buzón trae también reservas de otros viajeros [S 46:29] (P-11, P-30). — Explícito
  - **[Expedia](../02-entendimiento/cuentas/expedia.md).** Hoy, por archivos; el objetivo es un usuario propio (nivel D). Sus condiciones de uso prohíben el acceso con robots (P-31). — Explícito
  - **[Tarjetas de crédito](../02-entendimiento/cuentas/tarjetas-de-credito-inflight-llc.md):** los movimientos que deja T4. — Explícito
  - **Vía del agente en el alcance propuesto:** solo los movimientos que deja T4; el caso lo abre Daniel. — Inferido
  - **Vía de destino:** leer el buzón que recibe los avisos, en solo lectura y separado de toda escritura, cuando se autorice. — Inferido (HPP, tabla de T9)
- **Dificultad:**
  - **Alcance propuesto: media** (R-AP-05). Las reglas están propuestas sin validar, el modelo sale de una observación corta y las diferencias piden el juicio de Daniel.
  - **Destino: alta** (R-AP-01). Detectar la cancelación necesita el buzón o Expedia.
  - Si la constancia del caso se anota en el Excel (E-11), la escritura pasa a alta y la banda sigue en media (R-AP-03).
- **Qué se automatiza:** buscar los abonos candidatos y comparar importes con código; llevar la lista de casos pendientes, con un recordatorio. — Explícito (VP, «Veredicto por proceso»; HPP, tabla de T9)
- **Qué no se automatiza:** — Explícito (HPP, «Qué no se automatiza»)
  - detectar la cancelación leyendo el correo o Expedia, hasta que se autorice;
  - reclamar a Expedia o a la aerolínea;
  - decidir qué hacer con una diferencia: un reembolso parcial, un crédito o una comisión.
- **Autonomía de partida:** modo sombra. Después, sugerencia: el agente propone el emparejamiento y Daniel lo confirma.
- **Autonomía de destino:**
  - el emparejamiento exacto, con el mismo importe y un abono sin usar, en revisión por excepción;
  - las diferencias y los créditos, con Daniel;
  - los reclamos, siempre con aprobación, porque son envíos externos (MET, «Autonomía»).
- **Bloqueos:** — Explícito cada pregunta
  - si es una rutina o un control ocasional (P-T9-01);
  - la clave de cruce (P-T9-03);
  - el plazo y la tolerancia (U-T9-01 y U-T9-02), que aprueba Miki;
  - P-35, E-10 y E-11;
  - para el destino, P-11, P-30 y P-31.
- **Siguiente paso:** ninguno por ahora: no está en la lista del Gerente. Si se retoma, que Daniel responda la primera tanda (P-T9-01 a P-T9-04) y grabe dos casos, uno de ellos excepcional (T9-M, sección 6). — Inferido

### C. PR-06 — Categorización de los movimientos de Droneview

- **Estado del arte:**
  - **Hay una guía escrita para que la ejecute otra persona o herramienta.** — Explícito (MAPA, ficha de PR-06)
    - Busca el CSV mensual sin la marca de procesado e importa lo posterior a la última fecha.
    - Categoriza por la descripción y el signo, con el historial y una lista de comercios.
    - Marca con colores distintos lo nuevo y lo dudoso.
    - Comprueba los conteos y le informa a Daniel.
  - Quién la ejecuta hoy y cuánto atraso hay: Por confirmar (MAPA, ficha de PR-06).
  - Usa el mismo motor que T4, como una versión simple del flujo de Inflight. — Explícito (INF, sección 3.3, punto 6)
- **Vía según Fabián:** no la nombró. Es un CSV del banco, así que es local. Si Droneview entrará al ERP: Por confirmar (MAPA, sección 6, Fabián, punto 6). — Inferido
- **Cuentas y vía de acceso:**
  - El banco de Droneview no tiene nota de cuenta ni está en la segmentación (MFA, sección 3). — Explícito
  - El acceso sería por archivos, nivel A. — Inferido
- **Dificultad: baja** (R-AP-06), en el alcance propuesto y en el destino.
  - Tiene una sola cuenta y una lista cerrada de categorías, y escribe un libro que solo usa este proceso.
  - Quedan en media la madurez, porque no hay expediente, y la escritura en un libro con fórmulas.
- **Qué se automatiza:** importar, categorizar con la lista de comercios, proponer y escribir en su libro lo aprobado. — Inferido
- **Qué no se automatiza:** crear una categoría nueva, que se le consulta a Daniel, y las filas dudosas. — Explícito (MAPA, ficha de PR-06)
- **Autonomía de partida:** modo sombra.
- **Autonomía de destino:** ejecución con revisión por excepción. Las categorías nuevas, siempre con Daniel.
- **Bloqueos:** — Explícito cada pregunta
  - si entra al alcance (P-39);
  - R6 deja Dubái al final del orden de entidades (RyC);
  - un CSV de ejemplo (P-26);
  - si su archivo de reglas está en la skill común (MAPA, sección 6, Daniel, punto 3).
- **Siguiente paso:** que Miki decida el alcance. Si entra, abrir su expediente, con la guía como primer borrador del modelo de reglas (MET, «La skill que Daniel ya usa»). — Inferido

### D. PR-08 · T15 — Libro mayor de 36PP

- **Estado del arte:**
  - **Lo hace el asistente** — Explícito (MAPA, ficha de PR-08):
    - confirma el libro de trabajo y hace una copia de seguridad;
    - busca las exportaciones mensuales sin procesar y las ordena;
    - añade las filas y las categoriza por sección contable;
    - comprueba que débitos y créditos sumen el total exportado;
    - reactiva el recálculo y deja una nota.
  - Daniel decide las reclasificaciones. — Explícito (MAPA, ficha de PR-08)
  - Quién emite las exportaciones: Inferido (MAPA, ficha de PR-08).
- **Vía según Fabián:** no la nombró. Es una exportación mensual, así que es local. 36PP no está en el orden de módulos del ERP (MAPA, sección 6, Fabián, punto 6). — Inferido
- **Cuentas y vía de acceso:** sin nota de cuenta. El acceso sería por archivos, nivel A. — Inferido
- **Dificultad: media** (R-AP-03), en el alcance propuesto y en el destino.
  - Lo alto es la escritura: el libro consolidado lo escribe también PR-07 (MAPA, sección 4).
  - La suma de débitos y créditos es un control determinista que ya existe.
- **Qué se automatiza:** cargar y categorizar por sección contable, comprobar la suma y proponer las reclasificaciones. — Inferido
- **Qué no se automatiza:** decidir las reclasificaciones y los puntos abiertos. — Explícito (MAPA, ficha de PR-08)
- **Autonomía de partida:** modo sombra.
- **Autonomía de destino:** la carga en revisión por excepción cuando la suma cuadra; las reclasificaciones, como sugerencia.
- **Bloqueos:** — Explícito
  - el alcance (P-39);
  - los archivos de patrones (MAPA, sección 6, Daniel, punto 7);
  - quién emite las exportaciones y cómo llegan.
- **Siguiente paso:** la decisión de alcance; si entra, su expediente. — Inferido

### E. PR-05 · T14 — Registro de seguros

- **Estado del arte:**
  - **Lo hace una conversación del asistente** — Explícito (MAPA, ficha de PR-05):
    - lee las pólizas, con reconocimiento de texto en las escaneadas;
    - pone al día el registro de coberturas;
    - compara la cobertura con lo que hace la empresa;
    - anota las primas para el presupuesto;
    - responde preguntas puntuales y lleva el calendario de renovaciones.
  - El registro y las alertas quedan en el propio documento, y decide Daniel. — Explícito (MAPA, ficha de PR-05)
- **Vía según Fabián:** no la nombró. Son PDF en una unidad compartida, así que es local. — Inferido
- **Cuentas y vía de acceso:** sin nota de cuenta. El acceso sería por archivos, nivel A. — Inferido
- **Dificultad: alta** (R-AP-02).
  - Las reglas dependen de interpretar texto libre: los límites y las vigencias saldrían de leer la póliza, no de un cálculo (CV, criterio 4).
  - El juicio es alto: qué hacer con lo que queda sin cubrir lo decide Daniel (MAPA, ficha de PR-05).
- **Qué se automatiza:** los avisos de renovación y vigencia; extraer los datos de cada póliza para que Daniel los confirme. — Inferido
- **Qué no se automatiza:**
  - decidir sobre las coberturas — Explícito (MAPA, ficha de PR-05);
  - consultar al corredor y responder a un cliente sobre un certificado — Inferido.
- **Autonomía de partida:** modo sombra.
- **Autonomía de destino:** los avisos, en revisión por excepción; la extracción, como sugerencia, con cada dato comparado contra la póliza.
- **Bloqueos:** — Explícito cada pregunta
  - el alcance (P-39);
  - qué datos de las pólizas pueden ir a una herramienta externa (P-03);
  - el valor, con una renovación al año (P-09);
  - la relación con el inventario de drones (P-12).
- **Siguiente paso:** la decisión de alcance. — Inferido

### F. PR-07 — Categorización de los movimientos de 36PP

- **Estado del arte:**
  - **Lo hace el asistente** — Explícito (MAPA, ficha de PR-07):
    - confirma el libro y hace una copia de seguridad;
    - reconoce los CSV por su encabezado y asigna cada cuenta a su compañía;
    - importa lo posterior a la última fecha;
    - asigna tipo, categoría, dueño económico, proveedor y nota. El dueño económico se decide movimiento a movimiento;
    - marca en naranja y se detiene hasta que Daniel aprueba.
  - Ya tiene una copia de seguridad antes de importar y una parada explícita para la aprobación. — Explícito (VP, «Las cuatro rutas para T4»)
- **Vía según Fabián:** no la nombró. Son CSV de los bancos, así que es local. — Inferido
- **Cuentas y vía de acceso:**
  - La cuenta corriente de Inflight LLC figura también en la lista de cuentas de 36PP (P-37). — Explícito
  - Los bancos de las subsidiarias no tienen nota de cuenta. — Explícito
- **Dificultad: alta** (R-AP-02).
  - Escribe el libro consolidado, que comparte con PR-08.
  - El dueño económico pide criterio en casi cada movimiento.
  - Falta decidir si los informes se arman por dueño económico o por cuenta. — Explícito (MAPA, ficha de PR-07)
- **Qué se automatiza:** importar, asignar la compañía por el encabezado y categorizar con el vocabulario cerrado; proponer el dueño económico. — Inferido
- **Qué no se automatiza:** el dueño económico de los casos sin regla y las categorías nuevas, que requieren una decisión expresa. — Explícito (MAPA, ficha de PR-07)
- **Autonomía de partida:** modo sombra.
- **Autonomía de destino:** la aprobación previa del lote, que ya existe hoy; la revisión por excepción, solo en los tipos de movimiento que tengan regla.
- **Bloqueos:** — Explícito
  - P-39, P-37 y P-26;
  - el archivo de patrones de pagadores (MAPA, sección 6, Daniel, punto 7);
  - la decisión entre dueño económico y cuenta (MAPA, ficha de PR-07).
- **Siguiente paso:** la decisión de alcance y la respuesta a P-37. — Inferido

### G. PR-09 · T16 — Resumen semanal de ventas (ya automatizado)

- **Estado del arte:**
  - El asistente de Daniel busca cada semana el PDF de la Finance DB y lo compara, PO por PO, con la foto anterior guardada. Comprueba los totales que cambian, pregunta a Daniel lo ambiguo y entrega una comparación con alertas. — Explícito (MAPA, ficha de PR-09)
  - Quedan a mano imprimir el PDF y compartir el informe. — Explícito (MAPA, ficha de PR-09)
  - Es la base que se propone para la alerta de facturas (T12). — Inferido (MAPA, ficha de PR-09)
- **Vía según Fabián:** no la nombró. La fuente es un PDF que se imprime de una hoja de Google, así que es local. — Inferido
- **Cuentas y vía de acceso:**
  - Ninguna nota de cuenta lo cubre, y la Finance DB no está en la segmentación de MFA, sección 3. — Explícito
  - El acceso es por archivos, nivel A. — Inferido
- **Dificultad:** baja (R-AP-06). La fuente es local, las reglas están escritas y son deterministas, y escribe sus propios archivos. Ya funciona.
- **Qué se automatiza:** nada nuevo, «sin cambios propuestos». — Explícito (VP, «Veredicto por proceso»)
- **Qué no se automatiza:** imprimir el PDF y compartir el informe, que siguen con Daniel. — Explícito (MAPA, ficha de PR-09)
- **Autonomía de partida:** la de hoy. El asistente ejecuta la comparación, y Daniel aclara lo ambiguo antes de cerrar. Es ejecución con revisión, con aprobación previa en lo ambiguo. — Inferido de MAPA, ficha de PR-09
- **Autonomía de destino:** la misma. Si algún día pasa al agente persistente, vuelve a empezar en modo sombra, porque cambia la herramienta (MET, «Autonomía»).
- **Bloqueos:** ninguno para seguir como está. Para moverlo al agente: P-03, y que deje de depender del asistente y de la cuenta de Daniel (CV, criterio 6). — Inferido
- **Siguiente paso:**
  - usarlo como patrón: comparar con la foto anterior y preguntar lo ambiguo antes de cerrar — Inferido;
  - pedir a Daniel los archivos que acompañan su documento — Explícito (MAPA, sección 6, Daniel, punto 7).

### H. PR-03 · T13 — Comparación con la categorización del LLM de TI

- **Estado del arte:**
  - **Cuándo corre.** Desde el 2026-12-07 es una subtarea de la conversación de PR-02, y se ejecuta solo cuando Daniel trae una versión nueva de la hoja del LLM. — Explícito (MAPA, ficha de PR-03)
  - **Qué hace el asistente** — Explícito (MAPA, ficha de PR-03):
    - comprueba que los dos archivos cubran lo mismo y empareja los movimientos;
    - compara las categorías, tomando como correcto el archivo de Daniel;
    - arma el libro de diferencias para TI y concilia los PO.
- **Vía según Fabián:** no la nombró. Es una hoja descargada, así que es local. — Inferido
- **Cuentas y vía de acceso:** sin nota de cuenta. — Explícito
- **Dificultad, si sigue: media** (R-AP-03). Añade PO al archivo de trabajo compartido (K-09) y depende de saber qué es TI (P-36).
- **Qué se automatiza:** nada, hasta resolver P-36 — Explícito (VP, «Veredicto por proceso»: candidato a no automatizar). Podría retirarse, ahora que los recibos se suben al ERP — Inferido (MAPA, ficha de PR-03).
- **Qué no se automatiza:** el correo a TI, que es un envío externo. — Inferido (MET, «Autonomía»)
- **Autonomía de partida y de destino:** la de hoy, sin cambios.
- **Bloqueos:** P-36 y P-04. — Explícito
- **Siguiente paso:** que Fabián responda P-36. Si la comparación sigue haciendo falta, se revisa junto con los recibos, porque comparte la conversación de PR-02. — Inferido

## 4. El orden vigente y de quién depende cada puesto

| Puesto | Proceso | Se puede empezar con Daniel | Depende de Tecnología | Depende del Gerente |
|---|---|---|---|---|
| 1 | Recibos pendientes | Comparar el recuento con su reporte; completar la regla del pendiente falso | Lectura del módulo (P-05), estados (P-47) y fecha de su propio reporte | Datos reales (P-03) y buzones (P-11) |
| 2 | QuickBooks | El Excel de los lunes, como modelo; las reglas | Conexión y empresa de prueba (P-49, P-52) | El camino (P-51) y la escritura contable |
| 3 | Inventario | La base, la skill y un reporte de modelo | Fecha del inventario en el módulo (P-60) | Frecuencia, y cómo entrar a Amazon (P-59) |
| 4 | Puntos | La pestaña de viajes; qué programas entran | Un equipo que no sea el de Daniel (P-61) | Que entre una persona, o el permiso de la aerolínea |
| 5 | Gastos de TI | La hoja de licencias sin claves (P-58) y las suscripciones | Responsable y lectura de los tableros (P-53) | Formato y frecuencia |
| 6 | Caja semanal | El libro de modelo; qué parte automatizar | Nada directo | Qué decide con el reporte |

— Explícito lo que se pide a cada uno (REQ y P-xx); Explícito el orden (BIT, 2026-12-22)

```mermaid
flowchart LR
    subgraph correo ["Correo del Gerente"]
        recibos["1 Recibos pendientes (falta P-47)"]
        quickbooks["2 QuickBooks sin categorizar (falta P-51)"]
        inventario["3 Inventario (falta P-60)"]
        puntos["4 Puntos de fidelidad (falta P-61)"]
        gastosTi["5 Gastos de TI (falta P-53)"]
    end
    subgraph aparte ["Pedido aparte"]
        caja["6 Caja semanal (falta P-38)"]
    end
    subgraph base ["Base de los reportes"]
        t4["T4 Categorización (falta P-34)"]
    end
    recibos -->|"Sigue"| quickbooks
    quickbooks -->|"Sigue"| inventario
    inventario -->|"Sigue"| puntos
    puntos -->|"Sigue"| gastosTi
    gastosTi -->|"Sigue"| caja
    t4 -.->|"Aporta los movimientos"| recibos
```

El diagrama responde una sola pregunta: en qué orden se trabajan los procesos. Cada nodo marca un bloqueo principal. T4 no es un puesto: el enlace punteado indica que los movimientos categorizados alimentan los reportes; se dibuja solo hacia el primero. — Inferido

**Qué cambiaría la dificultad** — Inferido:

| Si… | Entonces |
|---|---|
| Fabián da una fecha cercana para el reporte de recibos del módulo | El recuento del puesto 1 no pasa del laboratorio |
| Se elige el conector del proveedor para QuickBooks (P-51) | El puesto 2 se resuelve dentro del asistente de Daniel y con su confirmación, no con un agente aparte |
| El módulo tendrá pronto el inventario (P-60) | El puesto 3 puede quedar en «no automatizar aquí», para no tener dos fuentes |
| La aerolínea da un permiso escrito | El destino del puesto 4 deja de ser alto por esa cuenta |
| Miki define el formato de gastos de TI | El puesto 5 baja a banda media o baja |
| La línea base muestra poco tiempo en un proceso (P-09) | Ese proceso puede quedarse en «no automatizar», sea cual sea su banda |

## 5. Diferencias con documentos anteriores

- **La primera versión de este documento** (2026-12-15, sin publicar) proponía T4, T9 y T6 dentro del ticket. Queda reemplazada por la decisión del 2026-12-22 (BIT). — Explícito
- **T4.** Era el primer puesto. La lectura de extractos quedó en pausa, como respaldo, desde el 2026-12-21 (BIT). — Explícito
- **T10.** Antes se calificaba como PR-02, que escribe en el libro. Aquí se califica solo el reporte por titular, que no escribe en él. — Inferido
- **T2.** Sale de «sin observar», porque la rutina se mostró el 21 (S21, R6). Su alcance propuesto baja de alta a media. — Inferido
- **Las olas** (PAG, sección 7; INF, sección 7) ponían T4 primero y dejaban los recibos y los informes para después. El orden vigente es otro. — Explícito el orden; Inferido el contraste
- **El dictamen del 2026-12-14** (VP) no cambia: dice qué es viable hoy, y la banda dice qué tan difícil sería. No cubre T17, T1 ni T18. — Inferido

## 6. Validación

Pendiente. Natalia lo revisa antes de enviarlo.

| Quién | Qué revisa |
|---|---|
| Fabián | El método, las vías y lo que depende de Tecnología |
| Miki | El alcance (P-39), los umbrales (P-13, P-19) y lo que depende de su decisión |
| Daniel | El estado del arte de cada proceso |
