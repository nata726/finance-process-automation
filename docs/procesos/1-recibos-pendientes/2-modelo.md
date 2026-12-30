---
tipo: modelo
estado: borrador
fecha: 2026-12-21
tarea: T10
vigencia: vigente
---

# T10 — Informe de transacciones sin recibo: modelo

**Estado:** borrador · **Creado:** 2026-12-21 · **Contrastado con las transcripciones:** 2026-12-22 · **Actualizado con el paso a paso:** 2026-12-23 · **Contrastado con las fichas y el modelo local:** 2026-12-29

Propuesta de los cuatro modelos del **proceso actual** para la fase 2 de la [metodología](../../00-metodologia.md). No es un diseño ni propone una solución. Se apoya en el [entendimiento](1-entendimiento.md), que Daniel todavía no ha validado: hasta entonces todo es provisional. Las fuentes y las etiquetas se leen igual que allí, incluidas `[V mm:ss]` y `[H n]`.

Lo que el paso a paso del 21 cambió en este modelo va marcado como **Cambio (2026-12-23)**, con su fuente.

## 1. Modelo de proceso

El paso a paso, con quién hace cada paso, sus fuentes y las reglas de decisión, está en la [sección 2 del entendimiento](1-entendimiento.md#2-el-proceso-de-hoy). Aquí va el nivel analítico, con los mismos carriles. Agrega lo que hace falta para diseñar:
- la tarea previa;
- el estado que entrega el módulo;
- el ciclo por cada naranja;
- dónde quedan los archivos.

```mermaid
flowchart TB
    subgraph gerente ["Gerente"]
        pideReporte(["Pedir el reporte en el correo"])
        recibeReporte(["Recibir el reporte por titular"])
    end
    subgraph projectManager ["Project Manager"]
        subeBanco["Subir los CSV del banco"]
        respondeDudas["Responder las dudas de categorización"]
        exportaCsv["Exportar el CSV y dejarlo en ERP CSV"]
        cierraLibros["Cerrar los Excel y pedir la corrida"]
        eligePo["Elegir qué hacer con el PO"]
        quedaNaranja{"¿Queda un naranja sin revisar?"}
        revisaCaso[["Revisar el caso en el módulo, pasos 6 a 8"]]
        cambioAlgo{"¿Cambió algo en la revisión?"}
        enviaReporte["Enviar el reporte (falta P-55)"]
    end
    subgraph asistente ["Asistente del Project Manager"]
        categoriza["Categorizar y pintar las filas nuevas"]
        cruzaCsv["Cruzar el CSV con la pestaña CC"]
        poDistinto{"¿Hay un PO distinto?"}
        escribeColores["Pintar importe y PO y listar For IT"]
        guardaReporte["Guardar el reporte con fecha"]
        actualizaReporte["Actualizar el reporte conservando las notas"]
    end
    subgraph erp ["Módulo de gastos (ERP)"]
        emparejaModulo["Emparejar recibo y cargo por su cuenta"]
    end
    subgraph libro ["Libro de categorización en Drive"]
        pestanaCc[("Pestaña CC con colores por columna")]
        carpetaReportes[("Carpeta Missing Receipts")]
    end
    subgraph equipoTi ["Equipo de TI"]
        listaForIt["Recibir la lista For IT"]
        avisoCaso["Recibir el aviso del caso"]
    end
    pideReporte --> subeBanco
    subeBanco -->|"Horas antes, otra tarea"| categoriza
    categoriza -->|"Pregunta lo dudoso"| respondeDudas
    respondeDudas --> exportaCsv
    exportaCsv --> cierraLibros
    cierraLibros --> cruzaCsv
    emparejaModulo -.->|"Estado de cada gasto"| cruzaCsv
    cruzaCsv --> poDistinto
    poDistinto -->|"Sí"| eligePo
    poDistinto -->|"No"| escribeColores
    eligePo --> escribeColores
    escribeColores -->|"Escribe"| pestanaCc
    escribeColores --> guardaReporte
    escribeColores -.->|"Quién la envía, por confirmar"| listaForIt
    guardaReporte -->|"Escribe"| carpetaReportes
    guardaReporte --> quedaNaranja
    quedaNaranja -->|"Sí, por cada naranja"| revisaCaso
    revisaCaso -->|"Siguiente"| quedaNaranja
    revisaCaso -.->|"Mensaje del Project Manager"| avisoCaso
    quedaNaranja -->|"No"| cambioAlgo
    cambioAlgo -->|"Sí"| actualizaReporte
    cambioAlgo -->|"No"| enviaReporte
    actualizaReporte --> enviaReporte
    enviaReporte --> recibeReporte
```

**Etapas.** Son las cuatro franjas del modelo de carriles. Los pasos tienen la numeración del entendimiento.

| Etapa | Pasos | Quién hoy | Hojas | Video | Fichas |
|---|---|---|---|---|---|
| A · Pedido, categorización previa y exportación | Inicio, Antes, 1 y 2 | El Gerente pide. La categorización la hace el asistente; exportar y dejar el CSV, Daniel | [H 1–7] | [V 23:46]–[V 28:56] | 1, 1.1, 1.2, 1.3, 1.4, 1.5 (segundo), 1.6, 1.7 |
| B · Conciliación, colores y reporte del día | 3, 3a, 3b, 4, 4a y 4b | El asistente, en la tarea de conciliación; Daniel decide los PO distintos | [H 3], [H 4], [H 8], [H 9], [H 14] | [V 25:06]–[V 34:09] | 1.5, 6.1 (sin nota), 1.8, 1.9, 2, 2.6 |
| C · Revisión de los naranjas con el módulo y el equipo de TI | 5, 5a, 6, 6a, 7, 8 y 7n | Daniel; el equipo de TI recibe el aviso | [H 9–13] | [V 34:09]–[V 41:15] | 1.9, 2, 2.2, 2.3, 2.4 |
| D · Actualización y entrega | 9a, 9, 10 y Fin | Daniel decide y envía; el asistente actualiza; el Gerente recibe | [H 14], [H 15] | [V 41:15]–[V 44:21] | 2.5, 2.6 |

**Cambio (2026-12-23).** Antes esta sección tenía seis etapas en línea: Obtener, Asociar, Identificar, Revisar, Registrar e Informar. «Informar» estaba al final, después de «Revisar».

| Etapa anterior | Dónde queda ahora | Qué cambió |
|---|---|---|
| Obtener | Pasos 1 y 2 | Nada |
| Asociar | Paso 3 | Nada |
| Identificar y Registrar | Pasos 3a a 4a | Nada |
| Revisar | Pasos 5 a 8 | Nada |
| Informar | Armar el reporte, paso 4; entregarlo, paso 10 | Se arma en la misma corrida, antes de la revisión [H 8], [H 14], [V 41:15]. — Explícito |

Además faltaba la categorización previa, que es otra tarea [H 4–6]. — Explícito

**Detalle de la categorización previa (etapa A).** Es la skill `bank-transaction-categorization`, con un motor (`engine/engine.py`, `engine/build_rows.py`) y reglas por compañía (`rules/inflight.json`) en la carpeta `Categorization Engine/` del proyecto [LLC L65]. Categoriza primero por historial (la categoría más usada para la misma descripción), luego por mapa de palabras clave del comercio y, al final, por la categoría del CSV; lo que no tiene base se marca [LLC L137]. El 21 trajo filas nuevas y el asistente hizo tres preguntas antes de escribir [H 5.1]. — Explícito. La conciliación, en cambio, no es una skill: su lógica vive en las instrucciones o la memoria de la tarea [H 7], y el Project Manager no está seguro de dónde [V 28:56]. — Explícito; dónde vive, Por confirmar (pedido PM-1.2)

**Esperas y excepciones**
- Si el libro está abierto, no se guarda y se pide cerrarlo [LLC L256]. — Explícito. Por eso Daniel cierra los Excel antes de pedir la corrida [V 25:06]. — Inferido
- Los cargos que el banco tiene como pendientes pueden no estar todavía en el libro: se listan aparte [LLC L246]. — Explícito. En las capturas del 21 no se ve esa parte de la nota [H 8].
- Si se lee el módulo con la sesión de Daniel y venció, se le pide que entre de nuevo [LLC L244]. — Explícito. En las sesiones del 18 y del 21 usó el CSV.
- **Cambio (2026-12-23).** Se agregan cuatro esperas o excepciones que el 21 se vieron o se dijeron:
  - La categorización corre horas antes, en otra tarea [H 5]. — Explícito
  - La corrida se detiene con la pregunta del PO hasta que Daniel responde [H 4]. — Explícito
  - El cargo del banco llega al módulo uno o dos días después de la compra, y el agente del módulo lo une cuando llega [H 11]. — Explícito (pantalla)
  - Si en `ERP CSV` quedan dos CSV sin procesar: Por confirmar.
- La siguiente corrida puede volver a pasar a naranja una celda que Daniel devolvió a verde (regla R-13 del entendimiento). — Inferido

## 2. Modelo de datos

Solo nombres de campos. Ningún valor.

**Partida del módulo de gastos** [LLC L244] — Explícito para la lectura con la sesión abierta. Las columnas del CSV que se usa hoy, Por confirmar

| Clase | Campos |
|---|---|
| Recibo subido | PO, nota y el cargo vinculado (fecha, importe y tarjeta enmascarada) |
| Cargo del banco | fecha del cargo, importe, tarjeta enmascarada y titular |

Estado de conciliación de cada partida: falta el recibo, coincide, diferencia de importe o falta el cargo del banco [LLC L244]. — Explícito. El significado oficial de cada estado: Por confirmar (P-47).

**Cambio (2026-12-23).** El 21 la fuente fue una exportación CSV del módulo nuevo, de la organización Inflight LLC, pestaña «All», sin filtros [H 2], [H 14]. — Explícito
- En pantalla, la bandeja muestra EXPENSE, DATE, ACCOUNT, PO / CATEGORY, AMOUNT, BANK y STATUS [H 2]. — Explícito. Que el CSV traiga las mismas columnas: Por confirmar.
- En varias filas, la columna PO de la exportación trae un identificador interno en lugar del número [H 9]. — Explícito (dolor D5)
- Los estados de pantalla y su posible equivalencia con los del blueprint están en la tabla F.

**Fila del libro, pestaña de tarjetas** [LLC L246–L253] — Explícito

| Campo | Uso en T10 |
|---|---|
| Fecha de la transacción y fecha contable | Emparejar |
| Importe (columna H) | Emparejar. Su color dice el estado frente al módulo (tabla G) |
| Tarjeta (columna B) y código del titular (columna A) | Emparejar y agrupar por titular [LLC L21–L30] |
| PO (columna S) | Se copia del módulo si está vacío. Su color dice si se copió o se reemplazó (tabla G) |
| Notes (columna O) | La opción C de la pregunta del PO escribe aquí el PO del módulo, en amarillo [H 4] |
| Marcas propias de Daniel | No se tocan |

**Cambio (2026-12-23).** Se agregan las letras de columna, la tarjeta, el código del titular y Notes [LLC L126], [H 4], [H 12]. — Explícito el blueprint; que esas columnas alimenten el reporte, Inferido. Antes la tabla decía que el color del importe solo indica si falta el recibo. Hoy indica cuatro cosas: falta, ya llegó, nueva con recibo o revisar con el equipo de TI.

**Informe** [LLC L256] — Explícito

Agrupado por tarjetahabiente: fecha, comercio, importe y PO, con un resumen arriba y el detalle por mes [16:21].

**Cambio (2026-12-23).** El informe del 21 trae lo siguiente [H 14]:
- **Resumen:** Cardholder, Cards, #Receipts, Total, Nov y Dec.
- **Bloque por titular:** Date, Merchant, Amount, PO#, Card y Notes.
- **Fila de fuente:** la exportación CSV del módulo; solo los cargos en rosado de la pestaña CC; el PO sale del libro.
- **Notes:** las notas que Daniel escribe a mano, que el asistente copia de un reporte al siguiente [H 9].
- **Nombre y carpeta:** el nombre lleva la fecha de la corrida y el archivo se guarda en `Excel Files › Missing Receipts`. El blueprint pedía sufijos v1, v2 [LLC L36] y la carpeta `Excel Files` [LLC L256].

Todo lo anterior es Explícito.

**Clave de cruce:** importe exacto, tarjeta cuando el módulo la muestra y fecha con tres días de margen; uno a uno, la fecha más cercana primero [LLC L246]. — Explícito

**Cambio (2026-12-23): hay dos emparejamientos distintos.**
- **El del asistente** cruza el libro con el CSV, con la clave de arriba.
- **El del módulo** une el recibo con el cargo, y lo hace el agente del módulo. Solo propone pareja dentro de dos días y por encima de un puntaje mínimo de parecido [H 11]. En el caso del 21 tomó la fecha en que se subió el recibo, no la del documento, y el nombre del comercio no coincidía con el del banco [V 39:53]–[V 41:15]. — Explícito
- Esa diferencia explicaría que el libro dijera verde y el módulo, faltante. — Inferido (dolor D1)

**Huecos**
- Una partida sin tarjeta corresponde a la cuenta principal [LLC L244]. — Explícito
- Se ignoran los reembolsos y los pagos de la tarjeta [LLC L244]. — Explícito
- Qué dato dice que un pendiente es falso: hay dos señales conocidas (tabla D); si hay más, Por confirmar (P-T10-03).
- **Cambio (2026-12-23).** Se agregan dos huecos:
  - Cómo distinguir siempre el naranja de una fila nueva del naranja en la celda del importe: Por confirmar.
  - Qué casos están con el equipo de TI: hoy lo dicen solo las notas a mano del reporte, «No in IT» e «IT reviewing» [H 9], [H 14]. — Explícito

## 3. Modelo de reglas

### Tabla A — Qué se hace con una fila ya marcada

| Marca en el libro | Estado en el módulo | Resultado | Fuente |
|---|---|---|---|
| Sin recibo | Sigue sin recibo | Queda igual | [LLC L238] |
| Sin recibo | Ya tiene recibo | Pasa a «recibo recibido» y se copia el PO si falta | [LLC L238], [LLC L250] |
| Recibo recibido | Vuelve a faltar | La celda del importe pasa a naranja, «revisar con Tecnología» (el equipo de TI). La pone el asistente | [16:07], [16:13], [H 8], [H 9] |
| Recibo recibido | El cargo ya no está en el módulo | Vuelve a «sin recibo» o se informa | [LLC L239] |
| Marca propia de Daniel | Sin recibo | No se toca. En el blueprint se listaba [LLC L254]; el reporte del 21 ya no las incluye, porque cuenta solo lo rosado [H 14] | [LLC L240], [LLC L254], [H 14] |
| Verde que Daniel puso a mano | Sigue sin emparejar | Puede volver a naranja en la siguiente corrida | [LLC L239], [H 12], [V 43:00] — Inferido |

**Regla que cambió:** el blueprint, con reglas del 2026-12-07, dice que una fila verde que vuelve a faltar pasa a rosado [LLC L239]. El 21 el asistente la pasó a naranja y Daniel lo explicó así. — Explícito que son distintas; cuál queda escrita, Por confirmar

**Cambio (2026-12-23).**
- **Fila 3:** se precisa que el naranja está en la celda del importe y que lo pone el asistente [H 8].
- **Fila 5:** el reporte del 21 ya no lista las marcas propias de Daniel, porque cuenta solo lo rosado [H 14]. El blueprint las listaba [LLC L254], y el reporte del 07-dic incluía los naranjas y los amarillos [LLC L296]. — Explícito el cambio; si es la regla que quiere Daniel, Por confirmar
- **Fila 6:** se agrega.

### Tabla B — Qué se hace con una fila nueva

| Estado en el módulo | Resultado | Fuente |
|---|---|---|
| Falta el recibo | Se marca «sin recibo» | [LLC L241], [LLC L252] |
| Tiene recibo | Se copia el PO en la columna S, en rosado; el importe queda sin marca («blanco») y no hace falta revisarlo | [LLC L241], [LLC L251], [V 34:09] |
| No está en el libro todavía | Se lista como «aún no está en la descarga del banco» | [LLC L246] |

**Cambio (2026-12-23):** se agrega que el PO copiado queda en rosado y que Daniel no revisa el «blanco» [V 34:09], [H 8]. — Explícito

### Tabla C — PO distinto entre el libro y el módulo

| Situación | Resultado | Fuente |
|---|---|---|
| PO vacío en el libro | Se copia el del módulo sin preguntar | [LLC L253] |
| PO distinto | Se lista y decide Daniel; solo cambia lo que él aprueba | [LLC L253] |

**Cambio (2026-12-23).** El 21 la pregunta trajo cuatro salidas, y Daniel eligió A [H 4], [V 25:57]. — Explícito

| Salida | Resultado |
|---|---|
| A | Reemplazar por el PO del módulo; la celda S queda en morado claro |
| B | Dejar «Internal» |
| C | Dejar «Internal» y anotar el PO del módulo en Notes, en amarillo |
| D | Otra cosa |

Para las tarjetas de dos titulares, con «Internal» en el libro y un PO en el módulo, el blueprint dice reportar sin cambiar [LLC L258]. El caso del 21 era de ese tipo y se reemplazó. Cuál de las dos reglas vale: Por confirmar.

### Tabla D — ¿El pendiente es real?

| Condición | Resultado | Etiqueta |
|---|---|---|
| El módulo dice «sin recibo» y el libro ya tiene la factura | Falso pendiente: no va al informe | Explícito [01:00:09–01:00:36]; cómo se ve «ya tiene la factura» en el libro, Por confirmar |
| Daniel ya subió el recibo y el módulo lo tiene como «esperando cargo», sin unirlo al cargo del banco | Falso pendiente: la celda del importe vuelve a verde y se avisa a Tecnología | Explícito el caso [16:14–16:19]; que sea la regla, Inferido |
| El recibo se subió antes de migrar el módulo y no pasó | Causa posible; falta saber cuáles son | Explícito que no pasaron [12:27]; el efecto, Inferido (P-56) |
| Compra y reembolso en el mismo itinerario | Hay que mirar el viaje antes de reclamar | Explícito [22:15–22:28], [28:19]; la regla, Por confirmar |
| El módulo da por emparejada una partida que no tiene recibo | Falso emparejado, el caso al revés: va en la lista «For IT» | Explícito (pantalla) [V 32:00] ([16:09]) |
| Un cargo está unido a un recibo de otro importe | Va en la lista «For IT». El blueprint trata esos registros como poco confiables [LLC L303] | Explícito (pantalla) [V 31:00] ([16:08]) |
| No aparecen el recibo ni el cargo | La celda queda en naranja y no entra al reporte | Por confirmar (dolor D8) |
| Otros casos | Por confirmar | P-T10-04 |

**Cambio (2026-12-23).**
- **Fila 2:** el caso se ve paso a paso en el módulo. Hay un recibo «Waiting for the charge» y un cargo publicado y «Waiting for the receipt», con el mismo importe y la misma tarjeta [H 10–13], [V 36:00–38:00]. Lo que vuelve a verde es la celda del importe. Además, la fecha del cargo difiere entre el CSV del banco (20 de diciembre) y el ERP (19 de diciembre) [H 5.1], [H 12]; la diferencia es Explícita (capturas). Si influyó en que el módulo no los uniera, Por confirmar con Tecnología: la causa pudo ser el nombre distinto del comercio — Inferido
- **Filas 5 a 7:** se agregan.

**Solapes y huecos:** la tabla D está incompleta a propósito. Es la regla que falta escribir, y solo Daniel puede completarla. Las filas 5 y 6 no las decide él: las resuelve el equipo de TI.

### Tabla E — ¿De qué cuenta del proveedor es el cargo?

El módulo de gastos muestra el comercio, la fecha, la tarjeta y el valor del cargo, pero no la cuenta del proveedor. Hoy el Project Manager abre la facturación de una cuenta tras otra y compara fecha, valor y tarjeta [08:15–08:51], [11:59–13:08]. — Explícito que compara y cambia de cuenta; que no haya otra forma de ubicarla, Inferido [10:56]

| Condición | Resultado | Etiqueta |
|---|---|---|
| Una sola factura del proveedor con el mismo valor y moneda, y el cargo cae el día de la factura o dentro del margen de días | Emparejado: el cargo queda con su cuenta y su factura | Propuesto; se apoya en cómo el asistente actual empareja el módulo con el libro [LLC L246]. El margen, Por confirmar |
| Varias facturas posibles, o varios cargos iguales para una factura | Ambiguo: se listan las candidatas y decide una persona | Propuesto |
| Varias facturas posibles, y solo una es de una cuenta que ya cobró antes en esa tarjeta | Emparejado con esa cuenta | Propuesto; Por confirmar si es aceptable |
| Ninguna factura corresponde | Sin factura: falta bajar otra cuenta o el recibo llega por otra vía. Si se conoce la cuenta que suele cobrar ese día en esa tarjeta, se sugiere | Propuesto |
| Una factura del periodo que ningún cargo pide | Se informa | Propuesto |
| La factura se leyó con OCR o sus sumas no cuadran | No entra al cruce hasta que la revise una persona | Propuesto |

**Solapes y huecos:** la fecha de facturación distingue las cuentas solo si cobran en días distintos; dos cuentas con el mismo valor y el mismo día quedan ambiguas hasta conocer su tarjeta. El Project Manager ya compara la tarjeta [11:59] y está anotando la de cada cuenta junto a su valor [11:14–11:43]: falta decidir si entra en la tabla como condición. Falta validar la tabla con el Project Manager y probarla con cargos reales, que esperan la lectura del módulo de gastos.

### Tabla F — Qué trae cada gasto del módulo y qué le falta

El módulo de gastos reúne los cargos del banco y lo que registra cada persona [01:05], [50:43]. — Explícito

**Todavía no es la fuente que manda.** El blueprint pone al libro como fuente de verdad [LLC L226], y Daniel no se fía aún del módulo [28:19], [59:59]. Que el módulo reemplace al libro es el objetivo [19:14–19:37]. — Explícito. Lo que dijo sobre conectar la automatización al módulo se refería a las categorías de QuickBooks, no a este informe [01:08:36]. — Explícito

| Lo que necesita un gasto | Para qué | Quién lo pone hoy | Fuente |
|---|---|---|---|
| Recibo | Respaldar el gasto; sin él aparece en el informe sin recibo | La persona lo sube, o el Project Manager lo busca en la cuenta del proveedor | [15:20], [14:14] — Explícito |
| Categoría | Agrupar los gastos y, más adelante, sincronizarlos con la contabilidad | La automatización del Project Manager, con su revisión | [20:22], [01:10:40], [S 13:43] — Explícito |
| PO | Adjudicar el gasto a un proyecto y saber cuánto costó ejecutarlo. Hay PO internos [LLC L258]; que no sean de un proyecto de venta, Inferido [54:28] | El Project Manager; para viajes, con su automatización. El PO sale de la base de ventas y finanzas | [20:22–20:37], [53:42–54:15], [01:11:50] — Explícito |

| Estado en el módulo | Nombre en pantalla | Estado del blueprint | Cómo se cuenta en el reporte | Etiqueta |
|---|---|---|---|---|
| Espera recibo | «Waiting for the receipt» | `missing_receipt` | Sin recibo: es un cargo del banco | Explícito [51:02], [H 2], [H 12]; la equivalencia con el blueprint, Inferido |
| Espera cargo | «Waiting for the charge» | `missing_bank` | Recibo registrado que todavía no tiene unido su cargo; el cargo puede estar ya en el módulo | Explícito [16:14], [H 10], [H 11]; la equivalencia, Inferido |
| Emparejado | «Matched» | `match` | Con recibo | Inferido: por la pestaña del módulo; el significado exacto, Por confirmar (P-05, P-47). El 21 aparecieron partidas «matched» sin recibo (tabla D) |
| Descartado | «Dismissed» | No figura | No entra en los recuentos | Inferido; Por confirmar |

En la columna del banco, el módulo muestra además «Pending», «Posted» y «No charge» [H 2], [H 10], [H 12]. — Explícito

La ficha de cada gasto en el módulo muestra además el paso del agente y la regla de emparejamiento. En el caso del 21: «No expense within 2 days of 2026-12-21 scored 0.87 or more», «No bank charge yet», «Sent via Agent» y «Agent step: Enriched» [H 11]. El agente del módulo usa un puntaje mínimo de 0.87 y un margen de dos días para proponer pareja, y la fecha que toma es la de subida del recibo, no la del documento. — Explícito. La ficha también tiene un botón «Fix a match» y un desplegable MATCH STATUS [H 12]; no se usaron. — Explícito; si permiten enlazar a mano, Por confirmar

**Cambio (2026-12-23):** se agregan los nombres que se ven en pantalla, la columna del banco y la posible equivalencia con los estados del blueprint [LLC L244]. La equivalencia la confirma el equipo de TI.

**Cambio (2026-12-29):** se agregan los datos del agente del módulo (paso, puntaje mínimo de 0.87, margen de dos días) que se leen en la ficha del gasto [H 11], y el botón «Fix a match» [H 12].

**Solapes y huecos:** el reporte solo cuenta qué falta; no asigna ni propone el PO, porque la regla para elegirlo no está escrita y la base de ventas no está conectada. El estado «sin recibo» del módulo no es del todo fiable (tabla D). Los nombres de las columnas de la exportación se confirman con el primer archivo real.

### Tabla G — Qué significa cada color, según la columna

**Cambio (2026-12-23):** tabla nueva. Sale del paso a paso del 21 y del blueprint. Un mismo color dice cosas distintas según dónde esté: en toda la fila, en la celda del importe (H) o en la del PO (S).

| Color | Dónde | Qué significa | Lo pone | Qué hace Daniel | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Naranja | Toda la fila | Fila nueva que trajo la categorización | Asistente, tarea de categorización | La revisa y le quita el naranja | [LLC L82], [H 5], [H 13], [V 34:09] | Explícito |
| Naranja | Celda del importe (H) | Revisar con el equipo de TI: estaba en verde y el módulo la volvió a dar sin recibo | Asistente, tarea de conciliación. Según el blueprint, también Daniel [LLC L240] | La busca en el módulo; si el recibo está, la devuelve a verde y avisa al equipo de TI | [H 8], [H 9], [H 12], [V 36:00] | Explícito |
| Naranja | Celda del PO (S) | PO que Daniel escribió y que no venía de la comparación con el otro modelo | Daniel | — | [LLC L285] | Por confirmar: no se vio el 21 |
| Amarillo | Fila o celda | Alarma o anomalía que revisa Daniel | Daniel, o la categorización cuando él lo confirma | La revisa él; no va al equipo de TI | [LLC L84–L87], [H 5], [V 34:09] | Explícito |
| Amarillo | Notes | PO del módulo anotado sin reemplazar (opción C) | Asistente | Decide | [H 4] | Explícito; si se sigue usando, Por confirmar |
| Sin relleno | Celda del importe (H) | Fila nueva que ya tiene recibo y PO en el módulo | Asistente, conciliación | Nada | [LLC L251], [V 34:09], [H 13] | Explícito |
| Rosado | Celda del importe (H) | El módulo dice que falta el recibo. Es lo único que entra al reporte | Asistente, conciliación | Lo reporta | [LLC L249], [H 14], [V 28:56], [V 41:15] | Explícito |
| Verde | Celda del importe (H) | Antes rosado; ahora con recibo y PO en el módulo | Asistente, conciliación; también Daniel a mano, al cerrar un naranja | Nada | [LLC L250], [H 8], [H 13], [V 38:00] | Explícito |
| Rosado | Celda del PO (S) | PO copiado del módulo a una celda vacía | Asistente, conciliación | Lo verifica | [LLC L251], [LLC L253], [H 8] | Explícito |
| Morado claro | Celda del PO (S) | PO reemplazado por el del módulo, con su aprobación | Asistente, conciliación | Aprueba antes | [LLC L253], [H 4], [H 8] | Explícito |
| Celeste | Filas de vuelos | Sin explicar. En el blueprint marca un proveedor nuevo de suscripciones [LLC L133]. El cargo del comercio B (fila 13) se pidió como amarillo en la categorización [H 5.1], pero aparece celeste en el libro [H 12.2], [H 13]. O el amarillo se cambió después, o el celeste es una marca de vuelos que pisa al amarillo | No se sabe | No se sabe | [H 5.1], [H 12.2], [H 13] | Por confirmar |

**Política:** para el reporte manda la celda del importe (H); el color de la fila no cuenta. Un color que no está en la tabla va a revisión de Daniel.

**Solapes y huecos:**
- Daniel llama «moraditos» a los que no tienen recibo [V 41:15]. El rosado de H se ve lila y se confunde con el morado claro del PO reemplazado. — Inferido; Por confirmar (P-54)
- El blueprint también conserva un «magenta» sin decir qué significa. — Por confirmar
- Otras compañías usan otros significados: en 36PP, el amarillo quiere decir «revisado» [36PP L84]. — Explícito

## 4. Modelo de control

| Punto | Quién decide hoy | Qué nunca se hace solo |
|---|---|---|
| Ventana de meses que se revisa | Daniel | Ampliarla [LLC L234] |
| Falso pendiente | Daniel | Descartarlo sin su revisión [01:01:07–01:01:33] |
| Cambio de un PO ya escrito | Daniel, con las cuatro salidas de la tabla C | Cambiarlo sin su aprobación [LLC L253] |
| Marcas propias de Daniel | Daniel | Tocarlas [LLC L254] |
| A quién se le reclama un recibo | Daniel | Reclamar sin certeza [28:19] |
| Qué colores entran al reporte | Hoy lo aplica el asistente: solo el rosado [H 14] | Contar o excluir los naranjas sin que Daniel lo decida (D8). Por confirmar |
| Devolver un naranja a verde | Daniel, a mano [H 12], [H 13] | — |
| Avisar al equipo de TI | Daniel, por el caso naranja. La lista «For IT» la escribe el asistente; quién la envía, Por confirmar [H 9], [V 38:00] | — |
| Rehacer el reporte después de la revisión | Por confirmar [H 14] | — |
| Entrega al Gerente | Daniel | — |

**Cambio (2026-12-23):** se agregan las cuatro filas desde «Qué colores entran al reporte» hasta «Rehacer el reporte». En la del PO se nombran las salidas.

**Evidencia que queda hoy:** el libro actualizado y una nota corta con lo que cambió, lo nuevo sin recibo, los PO agregados y las diferencias [LLC L256]. — Explícito

**Cambio (2026-12-23).** La nota del 21 trae además la lista «For IT» [H 9]. El reporte queda con la fecha de la corrida [H 14]. Que un caso «está con TI» solo lo dicen las notas que Daniel escribe a mano en el reporte; el libro no lo registra [H 9], [H 14], [LLC L205]. — Explícito

**Riesgos que ya se ven**
- El acceso al módulo depende de Daniel: descarga el CSV o deja su sesión abierta. — Explícito [16:01–16:03], [LLC L244]
- El libro se edita siempre en el mismo archivo [57:30]. — Explícito. El informe ya no se sobrescribe: desde el 18, cuando Natalia sugirió conservar versiones [57:30–58:09], cada uno se guarda con su fecha [16:03], [16:20]. — Explícito (pantalla)
- El banco entra dos veces: al módulo por la conexión bancaria y al libro por el CSV. — Explícito ([sesión del 18](../../02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md))
- **Cambio (2026-12-23).** Se agregan tres riesgos:
  - El verde puesto a mano no corrige el módulo ni deja rastro; la próxima corrida puede volver a marcarlo (D3). — Inferido
  - El día del 21 quedaron dos archivos del reporte: uno con fecha, del asistente, y otro sin fecha, editado a mano. Por el nombre no se sabe cuál se envía (D6) [H 14]. — Explícito
  - La lógica de la conciliación no está escrita en una skill ni en el blueprint vigente (D7) [H 7], [LLC L9]. — Explícito

## 5. Supuestos

| # | Supuesto | Cómo se confirma |
|---|---|---|
| 1 | El blueprint describe lo que el asistente hace hoy, con al menos seis diferencias conocidas: la descarga en CSV, el naranja de la tabla A, el reporte en cada corrida, las columnas del reporte, las carpetas `ERP CSV` y `Missing Receipts`, y el renombre del CSV del módulo como procesado | Daniel recorre casos reales (P-T10-07) y pasa la versión vigente |
| 2 | Las columnas del informe actual sirven para la exportación | P-T10-01 |
| 3 | La mayoría de los falsos pendientes se explican con una sola regla | P-T10-03 y P-T10-04 |
| 4 | La lógica de la conciliación vive en las instrucciones o la memoria de su tarea, porque no es una skill | Pedido PM-1.2 |
| 5 | Los estados de pantalla equivalen a los del blueprint (tabla F) | El equipo de TI da el catálogo de estados (P-47) |

**Cambio (2026-12-23).** El supuesto 1 ya no se sostiene como estaba. Las dos diferencias originales (CSV y naranja) se suman a al menos cuatro más:
- el reporte se arma en cada corrida;
- el reporte trae más columnas;
- se usan las carpetas `ERP CSV` y `Missing Receipts`;
- el CSV del módulo se renombra como procesado.

Fuente: [H 3], [H 8], [H 14]. Además se agregan los supuestos 4 y 5.

## 6. Dónde duele

Los ocho dolores del modelo de carriles, en palabras propias. **Cambio (2026-12-23):** sección nueva.

| # | Dolor | Paso | Fuente | Etiqueta |
|---|---|---|---|---|
| D1 | El módulo da por faltante un recibo que sí está. Su agente tomó la fecha de subida y no la del documento, el nombre del comercio no coincidía con el del banco, y solo propone pareja dentro de dos días y con un puntaje mínimo. El asistente acepta tres días | 6 a 8 | [H 11], [V 39:53]–[V 41:15], [LLC L246] | Explícito; que la diferencia de márgenes lo explique, Inferido |
| D2 | Cada importe en naranja se revisa a mano en el módulo, uno por uno: abrir la ficha, ver el recibo y buscar el cargo por importe | 6 | [H 10–13], [V 36:00–38:00] | Explícito |
| D3 | El verde puesto a mano no corrige el módulo ni deja rastro. La próxima corrida puede volver a marcarlo | 7 | [H 12], [H 13], [V 43:00], [LLC L205], [LLC L239] | Explícito que el módulo no se corrigió; que vuelva a naranja, Inferido |
| D4 | Los avisos al equipo de TI son manuales y no dejan un registro visible: el mensaje de Daniel no muestra el canal, y no se ve quién envía la lista «For IT» | 4b y 8 | [H 9], [V 38:00] | Explícito; el canal, Por confirmar |
| D5 | La exportación del módulo trae un identificador interno en la columna PO, no el número | 1 y 4b | [H 9] | Explícito (pantalla) |
| D6 | El reporte sale del libro y se arma en la corrida, antes de revisar los naranjas. Ese día quedaron dos archivos del reporte | 4 y 9a | [H 8], [H 14], [V 41:15] | Explícito |
| D7 | La conciliación no es una skill: su lógica vive en una tarea del asistente, y el blueprint del 11 de diciembre está desfasado | 3 y 4 | [H 7], [V 28:56], [LLC L9] | Explícito que no es una skill; dónde vive, Por confirmar |
| D8 | Un importe en naranja que no se resuelve no entra al reporte que recibe el Gerente, porque el reporte cuenta solo lo rosado | 7n | [H 14] | Por confirmar: no se vio ese caso |

## 7. Ficha SIPOC

**Cambio (2026-12-23):** sección nueva.

| Proveedores | Entradas | Proceso | Salidas | Clientes |
|---|---|---|---|---|
| El módulo de gastos (ERP); el banco, por los CSV que descarga Daniel; la tarea de categorización del asistente; el libro de categorización en Drive | La exportación CSV de los gastos de Inflight LLC; la pestaña CC con los cargos del banco ya categorizados; las notas a mano del reporte anterior | Pasos 1 a 10 del entendimiento, con un ciclo por cada importe en naranja | El reporte de recibos faltantes por titular, con resumen y detalle por mes; el libro con los colores al día; la nota de la corrida con la lista «For IT»; el aviso de Daniel al equipo de TI | El Gerente recibe el reporte; el equipo de TI, la lista y los avisos; Daniel usa el libro |

- **Frecuencia:** por confirmar. El 21 se corrió dos veces el mismo día [H 3], [H 6].
- **Responsable hoy:** Daniel.

Fuente de la ficha: el modelo de carriles y las fichas 1 a 2.6. — Explícito lo que se vio; la frecuencia, Por confirmar

## 8. Integraciones del proceso actual

Seis puntos donde un sistema entrega datos a otro. Cada ficha describe lo que se sabe hoy, no un diseño. Lo que falta va como «Por confirmar» con responsable.

### I-1 · Banco → módulo de gastos

| Campo | Valor |
|---|---|
| Origen | Banco (conexión bancaria) |
| Destino | Módulo de gastos (ERP) |
| Dueño | El módulo; la conexión la administra Tecnología |
| Disparador y frecuencia | Automático: el módulo importa los cargos cuando el banco los reporta. Los cargos llegan uno o dos días después de la compra [H 11]. — Explícito (pantalla) |
| Medio | Conexión bancaria directa del módulo. No es un archivo |
| Campos y clave | Fecha del cargo, importe, tarjeta enmascarada y titular. El cargo llega como «Posted» o «Pending» [H 2], [H 12] |
| Estados | «Waiting for the receipt» una vez publicado [H 12]; «Pending» mientras el banco no lo confirma |
| Repetido | El módulo no duplica cargos ya importados. — Inferido |
| Tarde o incompleto | Un cargo «Pending» puede no estar todavía en el libro [LLC L246]. Si el banco tarda, el módulo no lo tiene. — Explícito |
| Falla | Por confirmar con Tecnología |
| Permisos | La conexión funciona sin intervención del Project Manager. — Inferido |
| Comprobación | El estado «Posted» en la columna BANK del módulo [H 2]. — Explícito |
| Fuente | [LLC L244], [H 2], [H 11], [H 12] |
| Qué falta | Cómo se configura la conexión; si tiene reintentos; si se puede consultar su estado. — Por confirmar (Tecnología) |

### I-2 · Banco → libro de categorización (CSV)

| Campo | Valor |
|---|---|
| Origen | Banco (descarga manual de CSV) |
| Destino | Libro de categorización, pestañas CC y ChK |
| Dueño | Project Manager |
| Disparador y frecuencia | Manual: el Project Manager descarga los CSV del banco y pide la categorización. El 21 se corrió una vez; la frecuencia del blueprint es semanal o diaria [LLC L118]. — Explícito |
| Medio | Archivos CSV que el Project Manager deja en `CSV Files/CC transactions/` y `CSV Files/ChK Transactions/` [LLC L115] |
| Campos y clave | Los CSV del banco son acumulados: traen desde cerca del inicio del mes [LLC L109]. Deduplicación por fecha de posteo y firma (fecha, importe, descripción) [LLC L80]. Se excluyen las filas del día [LLC L80] |
| Estados | La fila nueva queda con toda la franja en naranja [LLC L82]. Los CSV usados se renombran «Processed - …» [LLC L117] |
| Repetido | El asistente deduplica por firma y no importa lo que ya está en el libro [LLC L80]. — Explícito |
| Tarde o incompleto | Si la descarga no incluye un día, ese día no entra al libro hasta la siguiente descarga. — Inferido |
| Falla | Si el libro está abierto (bloqueo `~$`), no se guarda y se pide cerrarlo [LLC L256]. — Explícito |
| Permisos | El Project Manager descarga del banco y sube a la carpeta del Drive. — Explícito |
| Comprobación | El saldo de la cuenta corriente cuadra con el banco [H 5.1]. — Explícito |
| Fuente | [LLC L78–L80], [LLC L105], [LLC L115–L118], [H 5.1] |
| Qué falta | Desde qué fecha trae cada CSV; si Tecnología puede proveer los movimientos de la conexión bancaria del módulo en lugar de la descarga manual. — Por confirmar (Tecnología, Project Manager) |

### I-3 · Módulo de gastos → libro de categorización (exportación CSV)

| Campo | Valor |
|---|---|
| Origen | Módulo de gastos (ERP), exportación CSV |
| Destino | Libro de categorización, pestaña CC |
| Dueño | Project Manager (exporta) y asistente (cruza) |
| Disparador y frecuencia | Manual: el Project Manager exporta el CSV, lo deja en `ERP CSV/` y pide la corrida. El 21 se hizo dos veces [H 3], [H 6]. — Explícito |
| Medio | Archivo `expenses-YYYY-MM-DD.csv` en `Categorization Comparison/ERP CSV/` [H 3.2] |
| Campos y clave | El cruce usa importe exacto, tarjeta y fecha con ±3 días, uno a uno, fecha más cercana primero [LLC L246]. Las columnas de pantalla: EXPENSE, DATE, ACCOUNT, PO / CATEGORY, AMOUNT, BANK, STATUS [H 2]. Que el CSV traiga las mismas: Por confirmar |
| Estados | Después de procesarlo, se renombra «Processed - …» [H 3.2]. — Explícito (pantalla); el blueprint no lo menciona para este CSV |
| Repetido | Si hay dos CSV sin procesar en la carpeta: Por confirmar |
| Tarde o incompleto | La exportación trae todo lo de Inflight LLC sin filtrar [H 1], [H 2]. Si se exporta antes de que un cargo aparezca, no estará. — Inferido |
| Falla | El módulo avisa que la exportación es grande y sugiere filtrar [H 2.2]. Si el CSV no llega a la carpeta, la corrida no tiene qué cruzar. — Explícito |
| Permisos | Hoy lo exporta el Project Manager con su cuenta de administrador [H 1.1]. Para automatizar se necesita una cuenta de servicio de solo lectura o la API. — Por confirmar (Tecnología, P-47) |
| Comprobación | El asistente informa cuántos gastos están emparejados, sin recibo o descartados [H 6.1]. — Explícito |
| Fuente | [LLC L244], [LLC L246], [H 1–3], [H 6.1] |
| Qué falta | Las columnas del CSV; si la exportación se puede programar o pedir por API; si se puede filtrar por fecha y estado. — Por confirmar (Tecnología) |

### I-4 · Recibo → módulo de gastos

| Campo | Valor |
|---|---|
| Origen | La persona que sube el recibo, o el Project Manager que lo busca en la cuenta del proveedor |
| Destino | Módulo de gastos (ERP) |
| Dueño | El módulo; el agente del módulo empareja |
| Disparador y frecuencia | Cuando la persona sube el recibo o cuando el agente del módulo lo procesa. — Inferido |
| Medio | Subida al módulo (interfaz web). — Explícito [15:20], [14:14] |
| Campos y clave | El agente del módulo une recibo y cargo por puntaje mínimo (0.87) y fecha dentro de dos días [H 11]. Toma la fecha en que se subió el recibo, no la del documento, y el nombre del comercio puede no coincidir con el del banco [V 39:53–41:15]. — Explícito |
| Estados | «Waiting for the charge» (recibo sin cargo); «Matched» (emparejado); «Waiting for the receipt» (cargo sin recibo). La ficha del recibo muestra «Sent via Agent» y «Agent step: Enriched» [H 11]. — Explícito |
| Repetido | Por confirmar: no se vio qué pasa si se sube el mismo recibo dos veces |
| Tarde o incompleto | Si el recibo llega con una fecha distinta a la del cargo, el agente puede no emparejarlo (dolor D1). — Explícito el margen de dos días [H 11]; que la fecha fuera la causa el 21, Por confirmar (Tecnología) |
| Falla | El agente no emparejó el caso del 21 y el módulo lo dejó como «Waiting for the charge» a pesar de que el cargo ya estaba publicado [H 11], [H 12]. — Explícito |
| Permisos | La persona sube; el Project Manager busca en las cuentas de proveedores. — Explícito |
| Comprobación | El estado del gasto en el módulo cambia a «Matched». — Inferido. El módulo tiene un botón «Fix a match» para enlazar a mano [H 12]. — Explícito; si se usa, Por confirmar |
| Fuente | [H 10–12], [V 36:00–41:15], [LLC L244] |
| Qué falta | Cómo distingue el agente un recibo de otro para el mismo comercio; si «Fix a match» lo usan los de Tecnología o el Project Manager. — Por confirmar (Tecnología) |

### I-5 · Libro → reporte → Gerente

| Campo | Valor |
|---|---|
| Origen | Libro de categorización, pestaña CC (solo los cargos en rosado) |
| Destino | El Gerente, como reporte de Excel |
| Dueño | Project Manager |
| Disparador y frecuencia | El asistente lo arma en cada corrida, sin que se lo pidan [H 8], [V 41:15]. El blueprint dice «on request» [LLC L256]. — Explícito la discrepancia. La frecuencia de entrega al Gerente: Por confirmar (P-T10-05) |
| Medio | Archivo Excel en `Excel Files/Missing Receipts/`, con la fecha de la corrida en el nombre [H 14.1]. El Project Manager lo envía al Gerente; el medio no se ve, pero al final se ve el hilo del correo del Gerente [V 43:00]. — Explícito; el medio, Por confirmar (P-55) |
| Campos y clave | Resumen: Cardholder, Cards, #Receipts, Total, Nov, Dec. Bloque por titular: Date, Merchant, Amount, PO#, Card, Notes [H 14]. Fila de fuente: la exportación CSV del módulo; solo los cargos en rosado de la pestaña CC; el PO sale del libro [H 14]. — Explícito |
| Estados | El reporte se genera antes de la revisión de los naranjas. Si algo cambia en la revisión (paso 9a), se actualiza conservando las notas [H 14]. — Por confirmar (D6) |
| Repetido | El día del 21 quedaron dos archivos del reporte: uno con fecha, del asistente, y otro sin fecha, editado a mano [H 14]. Cuál se envía: Por confirmar (D6) |
| Tarde o incompleto | Si la categorización no corrió antes, el libro no tiene los cargos nuevos y el reporte estará incompleto. — Inferido |
| Falla | Si el libro está abierto, no se guarda [LLC L256]. — Explícito |
| Permisos | El asistente escribe en el Drive del Project Manager. Para compartirlo se necesita una unidad compartida (pedido PM-1.4). — Explícito |
| Comprobación | El Project Manager lee el reporte antes de enviarlo [V 41:15–43:00]. — Explícito |
| Fuente | [H 8], [H 14], [V 41:15–43:00], [LLC L256] |
| Qué falta | Si el reporte se rehace después de la revisión de los naranjas (D6); si los naranjas deben contar (D8); el medio de entrega (P-55). — Por confirmar (Project Manager, Gerente) |

### I-6 · Avisos de casos → equipo de TI

| Campo | Valor |
|---|---|
| Origen | La corrida del asistente (lista «For IT») y el Project Manager (mensaje por caso naranja) |
| Destino | Equipo de TI |
| Dueño | El Project Manager para el mensaje; el asistente para la lista |
| Disparador y frecuencia | Dos avisos, ninguno continúa el flujo: (a) la lista «For IT» en cada corrida; (b) el mensaje del Project Manager cuando devuelve un naranja a verde [H 9], [V 38:00]. — Explícito |
| Medio | (a) La lista sale en el chat de la tarea; quién la envía a Tecnología y por qué canal, Por confirmar. (b) Mensaje del Project Manager; el canal no se ve [V 38:00]. — Por confirmar (P-55) |
| Campos y clave | (a) La lista trae: filas con un ID interno en la columna PO, cargos enlazados a recibos de otro importe y partidas «matched» sin recibo [H 9], [V 31:00–32:00]. (b) El mensaje dice qué transacción subió y que el módulo la da como faltante [V 38:00–39:00]. — Explícito |
| Estados | No hay un registro visible de «está con TI». Solo las notas a mano del reporte: «Under Review», «No in IT», «IT reviewing» [H 9], [H 14]. — Explícito |
| Repetido | Si la siguiente corrida detecta los mismos problemas, la lista los vuelve a incluir. — Inferido |
| Tarde o incompleto | Si la lista no se envía, el equipo de TI no sabe qué corregir. — Inferido |
| Falla | No hay mecanismo de confirmación de recepción. — Inferido |
| Permisos | El Project Manager tiene acceso directo al equipo de TI. — Inferido |
| Comprobación | No hay comprobación formal; el equipo de TI atiende lo que recibe. — Por confirmar |
| Fuente | [H 9], [V 31:00–32:00], [V 38:00–39:00] |
| Qué falta | Quién envía la lista «For IT» y por qué canal (paso 4b); si la corrección del módulo cierra el caso; si hay un ticket o registro. — Por confirmar (Project Manager, Tecnología) |

## 9. Trazabilidad: paso → regla → requisito → prueba

Cada fila conecta un paso del [entendimiento](1-entendimiento.md#2-el-proceso-de-hoy), con su misma numeración, con la regla que lo gobierna y el requisito del [diseño en borrador](3-requisitos-y-diseno.md#2-requisitos) que lo cubre. La prueba de cada requisito está en la tabla de ese documento. Una raya es un hueco: se completa en la validación o en el diseño, no aquí.

| Paso | Qué pasa | Regla o integración | Requisito |
|---|---|---|---|
| Antes | El asistente trae al libro los cargos del banco y los categoriza | I-2 | — (otra tarea) |
| 1 | El Project Manager exporta en CSV los gastos del módulo | I-3 | R6, R7 |
| 2 | Deja el CSV en `ERP CSV` y cierra los Excel | I-3 | — |
| 3 | El asistente cruza el CSV con el libro | Clave de cruce (sección 2) | — |
| 3a | Se detiene si el PO no coincide | Tabla C | — |
| 3b | El Project Manager elige qué hacer con el PO | Tabla C | — (decide una persona) |
| 4 | El asistente marca el libro y arma el reporte | Tablas A y B, I-5 | R1 a R5, R9 |
| 4a | Resultado: colores del libro y contenido del reporte | Tabla G | — |
| 4b | El equipo de TI recibe la lista «For IT» | Tabla D, filas 5 y 6; I-6 | — |
| 5 | El Project Manager abre el libro y busca lo que cambió | Tabla G | — |
| 5a | Mira si queda un importe en naranja | Tabla G | — |
| 6 | Busca el recibo y el cargo en el módulo | Tabla F, I-1, I-4 | — |
| 6a | Decide si son el mismo gasto | Tabla D, fila 2 | — (decide una persona) |
| 7 | Devuelve el importe a verde | Tabla G; Tabla A, fila 6 | — |
| 8 | Avisa al equipo de TI | I-6 | — |
| 7n | Si no aparecen los dos, el importe queda en naranja | Tabla D, fila 7 (D8) | — |
| 9a | Decide si algo cambió | Por confirmar (D6) | — |
| 9 | El asistente actualiza el reporte y conserva las notas | I-5; por confirmar (D6) | — |
| 10 | El Project Manager lee el reporte y lo envía | I-5 | R10, sin prueba todavía |

**Huecos.**
- **El recuento del diseño no recorre los mismos pasos.** R1 a R5 cuentan sobre la exportación del módulo; el reporte de hoy sale del libro, después del cruce. Por eso los pasos 2 a 3b no tienen requisito y las diferencias hay que explicarlas (R10).
- **R8** (pendientes con recibo ya bajado) se apoya en la tabla E y no corresponde a un paso del proceso de hoy.
- **R10** necesita la exportación real y el reporte del Project Manager del mismo día.
- **La revisión de los naranjas** (pasos 5 a 9) no tiene requisitos. Su regla, la tabla D, está incompleta hasta que la valide el Project Manager.

## 10. Qué falta para validar este modelo

- [ ] Daniel valida el [entendimiento](1-entendimiento.md) con tres a cinco casos reales, uno excepcional.
- [ ] Daniel completa la tabla D.
- [ ] Daniel confirma la tabla G, sobre todo el naranja de la celda del importe, el celeste y los «moraditos» (pedido PM-1.3).
- [ ] Daniel dice si los naranjas cuentan en el reporte (D8) y si el reporte se rehace después de la revisión (D6).
- [ ] Daniel comparte las instrucciones de la tarea de conciliación y la skill de categorización (pedido PM-1.2).
- [ ] El equipo técnico da el significado de cada estado del módulo (P-47).
- [ ] Se arma el conjunto de referencia, fuera del repositorio.

## 11. Línea base y criterios de aceptación

### Línea base: cómo está hoy

Se mide antes de automatizar y con las mismas definiciones se compara después. Los tiempos de la sesión de validación no sirven, porque el Project Manager explica mientras trabaja ([metodología](../../00-metodologia.md#línea-base)).

| Medida | Cómo se obtiene | Valor de hoy |
|---|---|---|
| Tiempo de trabajo por reporte, separado del de espera | Registro breve del Project Manager en ejecuciones normales | Por confirmar |
| Frecuencia del reporte | Fechas de los reportes guardados | Por confirmar |
| Importes en naranja revisados a mano, por corrida | Recuento en cada corrida | Por confirmar |
| Falsos pendientes: el módulo dice que falta y el recibo está | Resultado de esa revisión | Por confirmar |
| Correcciones después de enviar el reporte | Historial de reportes y correos | Por confirmar |

Se anotan la mediana, el rango, el número de ejecuciones y la procedencia. Los valores se guardan fuera del repositorio.

### Aceptación del recuento

| Medida | Cómo se calcula | Umbral |
|---|---|---|
| Coincidencia por titular | Titulares cuyo recuento coincide / titulares del reporte del Project Manager, con la misma exportación y el mismo día | Por confirmar (P-19) |
| Diferencias explicadas | Diferencias con causa identificada / total de diferencias | Todas — Propuesto |
| Reserva | Ningún nombre, importe ni tarjeta fuera del archivo de trabajo (R9) | Sin excepciones — Propuesto |

**Quién fija los umbrales.** El Gerente ([P-19](../../01-contexto/preguntas-abiertas.md)). Quedan en la bitácora **antes** de medir.

**Conjunto de referencia.** Exportaciones reales con el reporte que el Project Manager hizo el mismo día, separadas en un periodo de desarrollo y uno reservado. Se guardan fuera del repositorio. — Por confirmar (P-03, autorización del Gerente)

**Qué se decide con esto.** Si el recuento es fiel al del Project Manager. Pasar a operación exige además la validación en paralelo de la fase 5.
