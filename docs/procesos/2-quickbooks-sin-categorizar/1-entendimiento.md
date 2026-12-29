---
tipo: entendimiento
estado: borrador
fecha: 2026-12-21
tarea: T17
vigencia: vigente
---

# T17 — Categorías al día en QuickBooks: entendimiento

**Estado:** borrador · **Creado:** 2026-12-21 · **Número de tarea:** provisional; lo confirma el Gerente ([P-39](../../01-contexto/preguntas-abiertas.md)) · **Contrastado con las transcripciones:** 2026-12-22 · **Paso a paso del 21 incorporado:** 2026-12-23

Expediente de la fase 1 de la [metodología](../../00-metodologia.md). Desde el 2026-12-23, el proceso de hoy sale de la [sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md): la grabación y el documento de capturas comentadas del proceso 2. La [sesión del 2026-12-18](../../02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md), que era la fuente principal, queda como antecedente de lo que el Project Manager pidió. Los cuatro modelos del proceso de hoy están en [2-modelo.md](2-modelo.md). Nada de esto está validado por el Project Manager.

## Para validar

1. **Qué pide el Gerente.** Cada lunes, cuántas transacciones sin categorizar hay en QuickBooks por compañía, a la fecha. Es la pregunta «How many uncategorized QB transactions by company as of today» de su correo [V 02:23], [V 23:43], [H 22]. — Explícito
2. **Cómo se hace hoy.** El Project Manager entra a mano a las seis compañías y cuenta lo pendiente de cada cuenta en Bank transactions. Lo anota en un Excel nuevo, con la categoría que debería llevar cada pendiente, y guarda el libro en Descargas ([sección 1](#1-proceso)) [V 08:40], [V 23:46]. — Explícito
3. **Quién categoriza en QuickBooks.** El contador externo. El Project Manager no publica nada [V 07:21], [V 11:06]. — Explícito
4. **Qué quiere el Project Manager.** Que un agente tome las categorías ya aprobadas en el módulo de gastos o en el Excel y las aplique en QuickBooks [V 02:23], [V 05:35]. — Explícito
5. **Lo que proponía este expediente.** Llevar a QuickBooks, cada semana, la categoría que cada gasto ya tiene en el módulo de gastos. El Gerente quiere las categorías al día en QuickBooks los lunes a primera hora. — Explícito (Natalia, 2026-12-21). Ese día Natalia decidió que la automatización proponga un lote, que una persona lo apruebe y que solo se escriba lo aprobado ([sección 3](#3-propuesta-anterior-el-lote-semanal-sin-aprobar)).
6. **Por qué se propuso.** Hoy se le paga cada mes a una empresa externa para que categorice en QuickBooks [01:07:11]. Lo hace sin el recibo, por el nombre del comercio [01:09:33]. — Explícito. Por eso puede clasificar mal: el Project Manager lo explicó con un ejemplo, no mostró un error real [01:07:19–01:08:02]. — Inferido
7. **Alcance.** Los puntos 1 y 5 no piden lo mismo: un recuento de pendientes por compañía frente a dejar las categorías al día con un lote. Está en la [sección 2](#2-lo-que-cambió-con-el-paso-a-paso-del-21). **Decidido (Natalia, 2026-12-29):** primero el reporte, solo de lectura; el lote queda para después. Qué se cuenta lo define el Gerente (G-2.1).
8. **Dónde duele más.** Con un aviso de conexión el recuento no vale, y el 21 cinco de las seis compañías tenían uno [H 2], [H 12], [H 15], [H 19], [H 21]. — Explícito (pantalla)
9. **El Project Manager confirma:** el [paso a paso](#11-paso-a-paso-de-hoy) y las [preguntas](#5-preguntas).

## Cómo leer este documento

- **Fuentes:**
  - `[V mm:ss]` o `[V h:mm:ss]`: minuto del video de la sesión del 2026-12-21. Para pasar a la hora del reloj se suman unas 15 h 37 min: [V 36:00] es más o menos las 16:13. `[V ≈14:00]` marca un minuto aproximado: entre [V 12:56] y [V 19:38] hay un solo turno largo que no se puede afinar.
  - `[15:40]` y las demás horas entre 15:39 y 17:14: hora del reloj de esa misma sesión. Se conservan en lo que ya estaba escrito; lo nuevo usa `[V …]`.
  - `[H n]`: hoja n del documento de capturas comentadas del proceso 2, de 23 hojas, que preparó Natalia con capturas de la pantalla que el Project Manager compartió el 21 y entregó el 2026-12-22. La captura 14.2 se cita `[H 14]`. «Mensaje del 2026-12-22» es el mensaje con el que llegó, que trae las capturas de acceso.
  - `[N#]` y `[hh:mm:ss]`: tramo o minuto de la sesión del 2026-12-18.
  - `[36PP Lnn]` y `[LLC Lnn]`: línea de la guía de propiedades y del blueprint de la principal que compartió el Project Manager. No se versionan.
  - P-xx remite a las [preguntas abiertas](../../01-contexto/preguntas-abiertas.md). Los pedidos con código (PM-2.x, TI-2.x y G-2.1) están en [Qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22).
- **Etiquetas:** **Explícito** (se dijo o está escrito), **Explícito (pantalla)** (se ve en una captura), **Inferido** (se deduce; se indica de qué) y **Por confirmar**.
- **Datos:** cargos en lugar de personas; los comercios van como comercio A a F; no hay importes, números de tarjeta ni de cuenta bancaria, ni el banco. Las cuentas se nombran por su tipo.

## Corrección del 2026-12-21

La [sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md) [R1] cambia el alcance de esta tarea:

- Lo que se entrega hoy cada lunes es un **reporte** de los movimientos del banco pendientes de categorizar, por compañía y por mes. Mide lo que les falta a los contadores externos [15:40]; el canal está por confirmar (P-55). Aplicar las categorías es el objetivo. — Explícito
- Son seis compañías; algunas no tienen módulo de gastos y sus categorías están en el Excel [15:51], [15:56], [15:59]. — Explícito
- La categoría del módulo puede estar mal: el Project Manager corrigió una antes de usarla [15:50–15:51]. Al lote solo deberían entrar las ya revisadas. — Explícito el caso; la regla, Propuesta
- Si el proveedor no existe en QuickBooks, hay que crearlo [15:44]. — Explícito
- Esos pendientes **no se pueden leer ni aceptar por la API** de QuickBooks. El proveedor tiene un conector oficial que sí los categoriza, pero solo dentro del asistente del Project Manager y con su confirmación (P-51). — Explícito (documentación del proveedor)
- La propuesta anterior (sección 3) cambia la categoría de gastos ya registrados. Sirve para corregir lo mal clasificado; no produce el reporte de los lunes. Qué camino se toma es la pregunta P-51.

## 1. Proceso

El reporte de los lunes, tal como lo hizo el Project Manager en pantalla el 2026-12-21. Sigue el lienzo de carriles del proceso actual, en su versión 6. Es una sola demostración, comentada en voz alta: puede no ser un lunes normal (supuesto AS-1 del [modelo](2-modelo.md)). La línea base no está medida: la demostración duró entre 16 y 18 minutos, con explicaciones, y no sirve como medida. — Inferido

### 1.1 Paso a paso de hoy

Los pasos 2 a 7 se repiten por cada compañía, y del 4 al 7, por cada cuenta. La categoría sale de una fuente distinta según la compañía: 6a, 6b o 6c.

| N.º | Quién (cargo) | Qué hace | Con qué | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Inicio | Gerente | Pide el reporte en su correo de preguntas; se entrega cada lunes | Correo | [V 02:23], [V 23:43], [H 22] | Explícito; el canal, Por confirmar (P-55) |
| 1 | Project Manager | Entra con su cuenta de usuario, que ve las seis compañías, en la vista de contador | QuickBooks Online | [V 03:46]; mensaje del 2026-12-22; [H 10], [H 13] | Explícito; la vista de contador, Inferido del menú |
| 2 | Project Manager | Elige la compañía en «Elige tu empresa»; desde la segunda, entra por el engranaje y «Switch company». No sigue el orden alfabético | QuickBooks Online | [V 12:56], [V ≈15:00]; [H 10], [H 11], [H 13], [H 14], [H 16], [H 18], [H 20] | Explícito |
| 3 | Project Manager | Abre Accounting, Bank transactions, y lee los avisos de conexión de arriba: error 324 o 105, con la fecha de la última descarga | QuickBooks Online | [H 2], [H 12], [H 15], [H 17], [H 19], [H 21] | Explícito (pantalla) |
| 3a | Project Manager | Si hay aviso, escribe una nota: las cuentas de esa compañía están desconectadas desde la última sincronización, para que el Gerente las reconecte. Lo hizo en tres de los cinco avisos | Excel del reporte, columna B, en amarillo | [V ≈16:00], [V 20:02]; [H 15], [H 19], [H 21], [H 22] | Explícito la nota; que no siempre se haga, Explícito (pantalla) |
| 4 | Project Manager | Abre la lista de cuentas y entra a cada una en la pestaña Pending. La lista ya dice cuántas transacciones tiene cada cuenta | QuickBooks Online | [V 08:40]; [H 6], [H 7], [H 8] | Explícito |
| 4a | Project Manager | Si la cuenta no tiene pendientes, anota «clear». No siempre: en la principal, las cuentas en cero no se anotaron | Excel del reporte, columna C | [H 8], [H 19], [H 21], [H 22] | Explícito (pantalla) |
| 5 | Project Manager | Si tiene, anota la cuenta por su tipo y sus últimos dígitos, el mes y cuántas hay | Excel del reporte: libro nuevo, una hoja, desde la fila 4 | [V 08:40]; [H 2], [H 8] | Explícito |
| 6a | Project Manager | Si la compañía es de propiedades, busca la fila en el Excel 36PP por cuenta, fecha e importe, y lee su categoría | Excel 36PP, pestaña de transacciones bancarias, columna Category | [V ≈14:00], [V ≈18:00]; [H 12], [H 17] | Explícito en Palduro; en 36Land el Excel no se abrió |
| 6b | Project Manager | Si es la principal, busca el gasto en el módulo por una palabra del comercio y revisa su categoría; si es genérica, la corrige ahí. Si la tarjeta no está en el módulo, lo deja anotado | Módulo de gastos, Finance / Inbox, organización Inflight LLC | [V 05:35], [V 08:39], [V 11:06], [V 12:56]; [H 3], [H 6], [H 8], [H 9], [H 10] | Explícito |
| 6c | Project Manager | Si es Grupo Somos, pone la categoría de memoria; su Excel no se abrió | Memoria del Project Manager | [V 20:02], [V 21:58]; [H 21] | Explícito |
| — | Contador externo | Categoriza y publica la pendiente en QuickBooks: proveedor, cuenta contable y Post. El 21 se mostró y no se hizo | QuickBooks Online, panel Match / Categorize | [V 05:35], [V 07:21]; [H 3], [H 4], [H 5] | Explícito |
| 7 | Project Manager | Anota la categoría junto a la cuenta, en una nota que empieza con «>>» | Excel del reporte, columna D | [H 10], [H 12], [H 22] | Explícito (pantalla) |
| 8 | Project Manager | Al terminar las compañías, guarda el libro en Descargas y cierra la sesión | Excel del reporte; QuickBooks Online | [V 23:46]; [H 22] | Explícito |
| Fin | Gerente | Recibe el reporte: un estado por compañía | Canal por confirmar | [V 22:45], [V 23:43] | Explícito que lo recibe; el canal, Por confirmar |

### 1.2 Diagrama por carriles

```mermaid
flowchart TB
    subgraph gerente ["Gerente"]
        inicio(["Pide el reporte, cada lunes"])
        fin(["Recibe el reporte"])
    end
    subgraph projectManager ["Project Manager"]
        avisoDecision{"¿Aviso de conexión 324 o 105?"}
        pendientesDecision{"¿Hay pendientes?"}
        propiedadesDecision{"¿Es de propiedades?"}
        moduloDecision{"¿Tiene módulo de gastos?"}
        deMemoria["6c Poner la categoría de memoria"]
        cuentasDecision{"¿Quedan cuentas?"}
        companiasDecision{"¿Quedan compañías?"}
    end
    subgraph quickbooks ["QuickBooks Online"]
        entrar["1 Entrar con la cuenta única"]
        elegir["2 Elegir la compañía"]
        leerBanco["3 Leer Bank transactions y avisos"]
        abrirCuenta["4 Abrir la cuenta en Pending"]
        publicar["Categorizar y publicar: contador externo"]
    end
    subgraph modulo ["Módulo de gastos"]
        buscarGasto["6b Buscar el gasto y revisar la categoría"]
    end
    subgraph excelReporte ["Excel del reporte"]
        notaAviso["3a Nota «desconectada desde»"]
        anotarClear["4a Anotar «clear», no siempre"]
        anotarCuenta["5 Anotar cuenta, mes y cuántas"]
        anotarCategoria["7 Anotar la categoría"]
        guardar["8 Guardar en Descargas y cerrar sesión"]
    end
    subgraph excel36 ["Excel 36PP"]
        buscarFila["6a Buscar la fila y su categoría"]
    end
    inicio --> entrar
    entrar --> elegir
    elegir --> leerBanco
    leerBanco --> avisoDecision
    avisoDecision -->|"Sí"| notaAviso
    avisoDecision -->|"No"| abrirCuenta
    notaAviso --> abrirCuenta
    abrirCuenta --> pendientesDecision
    pendientesDecision -->|"No"| anotarClear
    pendientesDecision -->|"Sí"| anotarCuenta
    anotarClear --> cuentasDecision
    anotarCuenta --> propiedadesDecision
    propiedadesDecision -->|"Sí"| buscarFila
    propiedadesDecision -->|"No"| moduloDecision
    moduloDecision -->|"Sí, la principal"| buscarGasto
    moduloDecision -->|"No, Grupo Somos"| deMemoria
    buscarFila --> anotarCategoria
    buscarGasto --> anotarCategoria
    deMemoria --> anotarCategoria
    buscarGasto -.->|"Se mostró, no se hizo"| publicar
    anotarCategoria --> cuentasDecision
    cuentasDecision -->|"Sí, vuelve al 4"| abrirCuenta
    cuentasDecision -->|"No"| companiasDecision
    companiasDecision -->|"Sí, vuelve al 2"| elegir
    companiasDecision -->|"No"| guardar
    guardar --> fin
```

### 1.3 Decisiones y ciclos

Las reglas, en tablas de decisión con su identificador, están en la [sección 3 del modelo](2-modelo.md).

| Decisión o ciclo | Condición | Qué pasa hoy | Fuente | Etiqueta |
|---|---|---|---|---|
| ¿Aviso de conexión 324 o 105? | Sí | Nota para que el Gerente reconecte. En el recuento se anotó «clear» (IFS), el número que se veía (Grupo Somos) o nada (Raskin) | [V ≈16:00], [V 20:02]; [H 15], [H 19], [H 21], [H 22] | Explícito la nota; el recuento, Explícito (pantalla) |
| | Sí, sin anotarlo | En la principal y en 36Land el aviso 324 no se comentó ni se anotó | [H 2], [H 10], [H 12] | Explícito (pantalla) |
| | No | Se sigue con las cuentas. Solo Palduro estaba así | [H 17] | Explícito (pantalla) |
| ¿Hay pendientes en la cuenta? | No | «clear», no siempre: sí en IFS y en Grupo Somos; en la principal, las cuentas en cero no aparecen | [H 8], [H 19], [H 21], [H 22] | Explícito (pantalla) |
| | Sí | Fila con la cuenta, el mes y cuántas | [V 08:40]; [H 8] | Explícito |
| ¿Es de propiedades? | Sí | Excel 36PP. En Palduro se abrió; en 36Land no, y la categoría anotada coincide con la que sugería QuickBooks | [V ≈14:00], [V ≈18:00]; [H 12], [H 17] | Explícito |
| ¿Tiene módulo de gastos? | Sí, la principal | Módulo: buscar por el comercio, revisar y, si la categoría es genérica, corregirla ahí | [V 05:35], [V 12:56]; [H 3], [H 9], [H 10] | Explícito |
| | No, Grupo Somos | De memoria; su Excel no se abrió | [V 20:02], [V 21:58] | Explícito |
| Regla dicha de la fuente | Sin módulo, del Excel; con módulo, del módulo | Se dijo hablando de Grupo Somos | [V 22:45] | Explícito para Grupo Somos; para las seis, Inferido de lo dicho sobre 36Land y Palduro |
| La tarjeta de la pendiente no está en el módulo | — | Nota: la tarjeta ya no se usa y la transacción es de otra | [V 08:39], [V 11:06]; [H 8], [H 9] | Explícito |
| QuickBooks sugiere una categoría distinta de la fuente | — | Se anota la de la fuente | [H 17] | Explícito (pantalla) |
| ¿Quedan cuentas? | Sí / No | Vuelve al paso 4 / pasa a la compañía siguiente | [H 8] | Explícito (pantalla) |
| ¿Quedan compañías? | Sí / No | Vuelve al paso 2 con el engranaje y «Switch company» / paso 8 | [V 12:56]; [H 10], [H 11] | Explícito |
| El proveedor no existe (mostrado) | — | Se dijo que hay que crearlo, sin decir quién; en pantalla se eligió uno parecido y no se publicó | [V 05:35]; [H 4], [H 5] | Explícito; la regla, Por confirmar |
| QuickBooks ofrece una coincidencia en Match (mostrado) | — | En el ejemplo no había; qué se hace si la hay no se dijo | [H 4] | Por confirmar |

### 1.4 Las seis compañías el 21

| Compañía en QuickBooks | Fuente de la categoría | Cuentas en Bank transactions | Aviso | Cómo quedó en el reporte | Fuente |
|---|---|---|---|---|---|
| Inflight Solutions LLC | Módulo de gastos, organización Inflight LLC | Una corriente y al menos nueve tarjetas | 324 en una tarjeta | Dos tarjetas con una pendiente cada una: una lleva su categoría y la otra, la nota de la tarjeta en desuso; el aviso no se anotó | [H 2], [H 6], [H 8], [H 9], [H 10] |
| 36Land Consulting LLC | Excel 36PP | Una conectada, la de efectivo; el inicio muestra otras sin conexión | 324 | Una pendiente con su categoría; el aviso no se anotó | [H 12] |
| IFS International Properties Inc | Excel 36PP | Tres: efectivo y dos tarjetas | 324 en las tres | «clear» en dos filas y la nota de desconexión | [H 15], [H 19], [H 22] |
| Palduro Group LLC | Excel 36PP | Una, la de efectivo | Ninguno | Una pendiente con su categoría | [H 16], [H 17], [H 22] |
| Raskin WW LLC | Excel 36PP, según la guía [36PP L16, L70] | Una, la de efectivo | 105 | Solo la nota de desconexión | [H 18], [H 19] |
| Grupo Somos LLC | Su Excel, que no se abrió; el 21, la memoria | Dos: corriente y tarjeta | 105 en las dos | Dos pendientes en la corriente, aunque la pantalla las muestra en la tarjeta; la nota se copió de Raskin | [H 20], [H 21], [H 22] |

### 1.5 Dónde duele

| | Dolor | Fuente | Etiqueta |
|---|---|---|---|
| D1 | Un aviso de conexión vuelve falso el recuento: la cuenta puede marcar cero o un número incompleto. Ese día cinco de las seis compañías tenían aviso, y dos de esos avisos no llegaron al reporte | [V ≈16:00], [V 20:02]; [H 2], [H 12], [H 15], [H 19], [H 21] | Explícito (pantalla) |
| D2 | La categoría que se corrige en el módulo no se vio llegar a QuickBooks: al cambiar de compañía, la pendiente seguía sin categoría | [H 10] | Explícito (pantalla); que nunca llegue, Por confirmar |
| D3 | La tarjeta que tiene la pendiente en QuickBooks no aparece en el módulo, y hay que dejarlo explicado a mano | [V 08:39]; [H 3], [H 6], [H 9] | Explícito |
| D4 | Al categorizar en QuickBooks, el proveedor y la cuenta contable se buscan por unas letras y se elige uno parecido | [H 4], [H 5] | Explícito (pantalla) |
| D5 | La categoría de Grupo Somos sale de la memoria del Project Manager, no de una fuente escrita | [V 20:02] | Explícito |
| D6 | El Excel queda sin título, sin fecha de corte y sin total, con notas que cambian de un bloque a otro, y se guarda en Descargas | [V 23:46]; [H 8], [H 22] | Explícito (pantalla) |
| D7 | Todo es manual: seis compañías, cuenta por cuenta, cada lunes | [V 02:23], [V 08:40], [V 23:46] | Explícito |

### 1.6 Ficha SIPOC

| Proveedores | Entradas | Proceso | Salidas | Clientes |
|---|---|---|---|---|
| QuickBooks Online, el módulo de gastos, el Excel 36PP y la memoria del Project Manager | Las pendientes de cada cuenta, los avisos de conexión y la categoría de referencia de cada pendiente | Pasos 1 a 8 de la [sección 1.1](#11-paso-a-paso-de-hoy), todos los lunes, a cargo del Project Manager | Un Excel con un bloque por compañía: cuenta, mes, cuántas, la categoría y las notas de conexión | El Gerente |

### 1.7 Antecedente: lo que se dijo el 18

**Hoy** — Explícito:
- En QuickBooks se crean presupuestos y facturas y se categorizan los movimientos del banco [01:06:20].
- De categorizar se encarga una empresa externa, a la que se le paga cada mes [01:07:11]. Ya puso reglas que clasifican algunos comercios [01:09:23]. Cada cuánto categoriza no se dijo. — Por confirmar
- El módulo de gastos tiene la información de primera mano, el recibo, y las mismas cuentas contables que QuickBooks: mismo nombre y misma numeración [01:08:02], [01:10:04–01:10:23].
- Ya existe una conexión con QuickBooks, hecha por el equipo técnico, para presupuestos y facturas [01:05:29], [01:13:23].

**Lo que quiere el Project Manager** — Explícito:
- Que lo ya categorizado se aplique en QuickBooks cada semana, después de cargar las categorías de esa semana [01:08:17], [01:10:40].
- Que hoy se parta del Excel y, cuando el módulo sea fiable, del módulo [01:10:59]. El 21 repitió que puede ser cualquiera de los dos, con las categorías ya aprobadas [15:40].
- Que el módulo tenga algún punto desde donde sincronizar [01:08:49].
- Lo presenta como un ahorro posible, al no necesitar a la empresa externa [01:08:29]. No es un ahorro conseguido.

## 2. Lo que cambió con el paso a paso del 21

Lo que el paso a paso del 21 corrige, matiza o contradice de lo que ya estaba escrito. Lo anterior no se borra: sigue en su sección, y aquí queda la diferencia.

| # | Lo que decía el expediente | Lo que muestra el paso a paso del 21 | Fuente | Qué queda |
|---|---|---|---|---|
| 1 | El objetivo es tener las categorías al día en QuickBooks: llevar la categoría del módulo con un lote que aprueba una persona ([Para validar](#para-validar), punto 5; [sección 3](#3-propuesta-anterior-el-lote-semanal-sin-aprobar)) | El Gerente pregunta cuántas transacciones sin categorizar hay por compañía, a la fecha. Hoy se le entrega ese recuento, con la categoría de referencia anotada, y nada se escribe en QuickBooks: categorizar es del contador externo. El Project Manager, aparte, quiere que un agente aplique las categorías aprobadas | [V 02:23], [V 05:35], [V 07:21], [V 22:45]; [H 22] | **Alcance decidido (Natalia, 2026-12-29):** el recuento, solo de lectura. El lote queda para después. El Gerente define qué se cuenta (G-2.1); la vía técnica sigue abierta (P-51) |
| 2 | No lo trataba | «Sin categorizar» puede ser lo que está en Pending, que es lo que se cuenta hoy, o lo ya asentado en cuentas sin categorizar, que es lo único que entrega la API | Documentación del proveedor, leída el 2026-12-22 | Lo decide el Gerente (G-2.1). Afecta a la discrepancia 1 |
| 3 | Las categorías están en el «libro de cada compañía» (datos del lote) | Un solo Excel, el 36PP, reúne las cuatro de propiedades; su columna Acc PIC dice a qué compañía se imputa cada movimiento. Grupo Somos tiene el suyo, y la principal usa el módulo | [V 22:05]; [H 17]; [36PP L16, L70] | El modelo actual usa tres fuentes. Los datos del lote quedan como estaban |
| 4 | El plan de cuentas de QuickBooks coincide con el del módulo (datos del lote, Explícito) | Se dijo el 18 solo para la principal. El 21 el módulo marcaba una subcuenta de comidas y en QuickBooks el cursor quedó sobre otra. Las categorías del Excel 36PP son texto, sin código | [01:10:23]; [H 3], [H 5], [H 17] | Por confirmar en cada compañía |
| 5 | El cruce pide el mismo valor y la misma tarjeta, con la fecha dentro de un margen (reglas del lote) | En el ejemplo, la tarjeta de QuickBooks no es la que muestra el módulo, y en otro caso la fecha cambia en un día | [H 2], [H 3], [H 7], [H 9] | La tarjeta no sirve como condición; queda como señal. — Inferido |
| 6 | Si el proveedor no existe en QuickBooks, hay que crearlo (Corrección del 21, Explícito) | Se dijo sin decir quién: las dos transcripciones dicen «la gente». En pantalla se eligió un proveedor parecido y no se publicó | [V 05:35]; [H 4], [H 5] | La regla, por confirmar con el Project Manager y el contador externo |
| 7 | La categoría del módulo solo sirve ya revisada (Corrección del 21) | Se confirma: el Project Manager corrigió una genérica. Además, la corrección no se vio llegar a QuickBooks | [V 12:56]; [H 9], [H 10] | Confirmado; se añade el dolor D2 |
| 8 | Cada cuánto categoriza la empresa externa no se dijo | Sigue sin decirse. El 21 había pocas pendientes porque el contador externo lleva casi todo al día | [V 11:06] | Dato para la discrepancia 1 |
| 9 | Son seis compañías (Corrección del 21) | QuickBooks muestra seis, pero el Project Manager habló de siete compañías y el módulo tiene además Inflight SAS | [V 1:33:16]; [H 21] | Por confirmar (P-52) |
| 10 | Grupo Somos tiene sus categorías en el Excel (Corrección del 21) | El 21 se pusieron de memoria: su Excel no se abrió | [V 20:02], [V 21:58] | Que tiene Excel, confirmado; dónde está, por confirmar (PM-2.2) |
| 11 | No lo trataba | La respuesta de Natalia del 23 da por hecho que el equipo de TI ya sincroniza el registro de gastos con QuickBooks. El 21, una categoría corregida en el módulo no se vio llegar | [Bitácora, 2026-12-23](../../00-bitacora.md); [H 10] | Por confirmar con Tecnología: si esa sincronización existe, qué lleva y cada cuánto |

**Frente a la [nota de la sesión del 21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md)**, en la que se apoya la corrección de arriba:

- La nota dice que dos compañías tenían el banco desconectado. Las capturas muestran aviso en cinco: 324 en la principal, 36Land e IFS; 105 en Raskin y Grupo Somos [H 2], [H 12], [H 15], [H 19], [H 21]. — Explícito (pantalla)
- La nota dice que una cuenta desconectada se anota con la última fecha de sincronización. No siempre: dos avisos no se anotaron, y en Grupo Somos la nota se copió de Raskin, con su fecha [H 10], [H 12], [H 21]. — Explícito (pantalla)
- La nota dice que las propiedades tienen solo cuenta corriente, salvo IFS. El documento de capturas dice cuenta corriente y tarjeta, y en 36Land asoma una cuenta más que parece una tarjeta sin conexión [V ≈13:00], [H 11], [H 12]. — Por confirmar

## 3. Propuesta anterior: el lote semanal (sin aprobar)

Es lo que este expediente proponía antes del paso a paso del 21: un modelo futuro, no el proceso de hoy. **Queda para después (Natalia, 2026-12-29)** y se conserva sin cambios. Todo es Propuesto.

### 3.1 Recorrido propuesto

**Diferencia con lo propuesto abajo:** el diagrama, los datos y las reglas parten solo del módulo. Falta el camino desde el Excel, que es el que el Project Manager pidió para hoy.

**Propuesto:**

```mermaid
flowchart LR
    agenda["Lunes temprano"] --> preparar["Preparar el lote"]
    preparar --> leerModulo["Leer gastos del módulo (falta P-05)"]
    preparar --> leerQb["Leer gastos de QuickBooks (falta P-49)"]
    leerModulo --> comparar["Emparejar y comparar cuentas"]
    leerQb --> comparar
    comparar --> lote["Lote esperando aprobación"]
    lote --> decision{"Aprueba el Project Manager"}
    decision -->|"Sí"| escribir["Escribir solo los cambios"]
    decision -->|"No"| nada["No se escribe nada"]
    escribir --> registro["Registro de cada cambio"]
```

### 3.2 Datos

| Dato | De dónde sale | Etiqueta |
|---|---|---|
| Gasto del módulo: fecha, comercio, tarjeta, valor, categoría y cuenta contable | Módulo de gastos, por su MCP | Explícito que existe [01:10:04]; el acceso, Por confirmar (P-05, P-20) |
| Gasto de QuickBooks: fecha, valor, cuenta contable y versión del registro | QuickBooks, por su API | Inferido de su documentación; el acceso, Por confirmar (P-49) |
| Categorías en el Excel | Libro de cada compañía | Explícito que es el origen de hoy [01:10:59] y el de las compañías sin módulo [15:59]; el acceso, Por confirmar |
| Plan de cuentas | QuickBooks | Explícito que coincide con el del módulo [01:10:23] |
| Movimientos del banco que QuickBooks tiene pendientes | QuickBooks | La API no los entrega ni permite aceptarlos — Explícito (documentación del proveedor, 2026-12-21; [P-51](../../01-contexto/preguntas-abiertas.md)) |

### 3.3 Reglas

**Política:** lo que no es claro no se toca. Todo es Propuesto y está por validar.

| Situación | Resultado |
|---|---|
| El gasto del módulo tiene un solo registro en QuickBooks con el mismo valor y tarjeta, y fecha dentro del margen, y la cuenta es distinta | Cambiar: entra al lote |
| Igual, y la cuenta ya coincide | No se hace nada |
| El gasto no tiene cuenta en el módulo | No se propone; primero se categoriza en el módulo |
| La cuenta del módulo no existe en QuickBooks | No se toca; lo revisa una persona |
| No hay registro en QuickBooks | No se toca |
| Hay más de un registro posible, o más de un gasto para un registro | No se elige; lo revisa una persona |
| El registro cambió en QuickBooks después de preparar el lote | No se fuerza; entra en el lote siguiente |

### 3.4 Control

- El lote se prepara solo; la decisión es de una persona. Sin aprobación no se escribe nada. — Decisión de Natalia, 2026-12-21
- Cada cambio guarda la cuenta anterior, la nueva, quién aprobó y cuándo, para poder deshacerlo.
- Antes de escribir en la contabilidad real: empresa de prueba de QuickBooks, varias semanas comparando sin escribir, validación del Project Manager y autorización del Gerente.
- La empresa externa y esta tarea no deben escribir a la vez sobre los mismos registros. — Por confirmar cómo se coordina

## 4. Lo que se necesita de cada rol

Los pedidos del modelo del proceso 2, con su código, están en [Qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22). Son propuestas y las ajusta cada responsable. — Por confirmar

| Código | De quién | Qué necesitamos | Paso o dolor |
|---|---|---|---|
| PM-2.1 | Project Manager | Validar este modelo | Todo el [modelo](2-modelo.md) |
| PM-2.2 | Project Manager | Excel 36PP y de Grupo Somos en una unidad compartida, con responsable | Pasos 6a y 6c; D5 |
| PM-2.3 | Project Manager | Las tarjetas que ya no se usan y su reemplazo | Paso 6b; D3 |
| PM-2.4 | Project Manager | Formato fijo del Excel: título, fecha de corte y total | Pasos 5, 7 y 8; D6 |
| TI-2.1 | Equipo de TI | API de QuickBooks: aplicación con OAuth, seis autorizaciones, solo lectura | Pasos 1 a 4. Según el proveedor, la API no entrega lo que está en Pending ni los avisos (P-49, P-51) |
| TI-2.2 | Equipo de TI | MCP del ERP con los cargos de Plaid: dirección, usuario de solo lectura y compañías cubiertas | Paso 6b; D2 y D3 (P-05, P-20) |
| G-2.1 | Gerente | Qué cuenta como «sin categorizar», hora, formato y quién aprueba | Inicio y fin; discrepancias 1 y 2 |

## 5. Preguntas

| Para | Pregunta |
|---|---|
| Project Manager | ¿Qué semana se corta y qué día se cargan las categorías en el módulo? |
| Project Manager | ¿La categoría del módulo siempre manda sobre la que puso la empresa externa? |
| Project Manager | ¿Cada cuánto categoriza la empresa externa? |
| Project Manager | ¿Qué se hace con un periodo ya cerrado en QuickBooks? |
| Project Manager | ¿Por dónde prefiere aprobar el lote: correo, chat o el módulo? |
| Tecnología | ¿La conexión actual con QuickBooks se reutiliza o se crea otra? ¿Hay empresa de prueba? (P-49) |
| Gerente y Tecnología | Los pendientes del banco no se pueden leer por la API: ¿qué camino se toma para el reporte de los lunes? (P-51) |
| Project Manager y Tecnología | ¿Cada compañía tiene su propia conexión? ¿Cuáles siguen en el Excel? (P-52) |
| Gerente | ¿Autoriza escribir en la contabilidad real después de las semanas de comparación? ¿La empresa externa sigue mientras tanto? |
| Gerente | ¿Qué cuenta como «sin categorizar», qué periodo cubre el reporte, a qué hora del lunes lo quiere y con qué formato? (G-2.1) |
| Gerente | ¿Quién tiene la clave de cada banco y si varias compañías comparten una? |
| Project Manager | ¿Cuándo anota un aviso de conexión y cuándo no? En la principal y en 36Land no lo anotó |
| Project Manager | ¿Las cuentas en cero se anotan siempre como «clear»? En la principal no aparecen |
| Project Manager | En IFS, ¿eran tres cuentas o dos? El aviso nombra tres y el Excel tiene dos filas |
| Project Manager | En Grupo Somos, ¿las dos pendientes eran de la tarjeta o de la corriente? La voz y el Excel dicen la corriente; la pantalla, la tarjeta |
| Project Manager | ¿La principal tiene más cuentas que las de la lista visible? |
| Project Manager | ¿Dónde está el Excel de Grupo Somos? ¿Qué categorías cuentan como genéricas? ¿Qué cuenta como «aprobada» en el Excel 36PP? |
| Project Manager | Para la principal, ¿manda el módulo, como el 21, o el Excel, como pidió el 18 [01:10:59]? |
| Contador externo | ¿Cuál es la equivalencia entre las categorías del Excel 36PP, que son texto, y las cuentas de QuickBooks? ¿Hay reglas que ya categorizan solas? ¿Qué son las «Policy reviews»? ¿Por qué un cargo queda bajo una tarjeta que ya no se usa? |
| Tecnología | ¿Los gastos del módulo se sincronizan hoy con QuickBooks? ¿Qué datos lleva y cada cuánto? (discrepancia 11) |
| Tecnología | ¿Por qué falta en el módulo la tarjeta vieja? ¿El módulo pone una tarjeta por defecto cuando el cargo no trae ninguna? ¿Cuándo pasan al módulo las de propiedades y Grupo Somos? |

## 6. Estado de la construcción

La lógica del lote, no la del reporte, está construida y probada con un módulo y un QuickBooks inventados (laboratorio de Finanzas). No hay ningún acceso real. Construir antes de validar el modelo fue una decisión de Natalia, para tener algo que mostrar al pedir los accesos; el modelo sigue sin validar.

## 7. Registro de validación

| Fecha | Quién | Qué se validó | Casos recorridos | Observaciones |
|---|---|---|---|---|
| — | Project Manager | Pendiente: el paso a paso, las decisiones y las seis compañías | — | — |

## 8. Trazabilidad de las fichas

Las 38 fichas del paso a paso del documento de capturas, en su orden, y dónde quedó cada una en este expediente o en el [modelo](2-modelo.md). Los pasos son los de la [sección 1.1](#11-paso-a-paso-de-hoy).

| Ficha | Hoja | Paso o sección donde quedó |
|---|---|---|
| 0 | Mensaje del 2026-12-22 | Paso 1; pedido TI-2.1; P-51 |
| 1 | 2 | Paso 3 (aviso de la principal, sin anotar); D1; Para validar, punto 4 |
| 2 | 2 | Todo el recorrido: secciones 1.1 a 1.3 |
| 2.2 | 2 | Paso 5 (primera pendiente); D3 |
| 3 | 3 | Paso 6b |
| 3.1 | 3 | Paso 6b; discrepancia 4 |
| 3.2 | 3 | Paso del contador externo (mostrado) |
| 3.3 | 4 | Paso del contador externo; decisión de Match |
| 3.4 | 4 | Paso del contador externo; D4; discrepancia 6 |
| 3.5 | 4 | Paso del contador externo; Para validar, punto 3 |
| 3.6 | 5 | Paso del contador externo; D4; discrepancia 4 |
| 3.7 | 5 | Paso del contador externo; no se publicó |
| 3.8 | 6 | Paso 4; pregunta sobre las cuentas de la principal |
| 3.9 | 6 | Paso 6b; D3 |
| 4 | 6 | Paso 4; D7 |
| 4.1 | 7 | Paso 4; decisión ¿Hay pendientes? |
| 4.2 | 7 | Decisión ¿Hay pendientes?; discrepancia 5 |
| 4.2 (segundo) | 8 | Paso 5; D6 |
| 4.3 | 8 | Pasos 4 y 4a; decisión ¿Quedan cuentas? |
| 4.4 | 8 y 9 | Paso 6b (nota de la tarjeta en desuso); D3; pedido PM-2.3 |
| 4.5 | 9 y 10 | Paso 6b (categoría genérica corregida); D2; discrepancia 7 |
| 4.6 | 11 | Paso 2; decisión ¿Quedan compañías? |
| 4.7 | 11 y 12 | Paso 3 (aviso de 36Land, sin anotar); decisión ¿Es de propiedades?; nota sobre la sesión del 21 |
| 4.8 | 12 | Pasos 6a y 7 (36Land) |
| 4.9 | 13 | Paso 2 |
| 5 | 14 | Paso 2 (IFS) |
| 5.1 | 14 y 15 | Paso 3a; D1; pregunta sobre las cuentas de IFS |
| 6 | 16 | Paso 2 (Palduro, sin aviso) |
| 6.1 | 17 | Decisión ¿Es de propiedades?; paso 6a; discrepancia 3 |
| 6.2 | 17 | Paso 6a; decisión de la sugerencia de QuickBooks |
| 7 | 18 | Paso 2 (Raskin) |
| 7.1 | 19 | Paso 3a (error 105); D1 |
| 7.2 | 19 | Paso 3a (causa y quién reconecta); pregunta sobre la clave de cada banco |
| 7.3 | 20 | Paso 2 (Grupo Somos) |
| 7.4 | 21 | Paso 6c; D1 y D5; pregunta sobre la cuenta de Grupo Somos |
| 7.5 | 21 | Decisión ¿Tiene módulo de gastos?; discrepancia 9 |
| 7.6 | 22 | Decisión ¿Tiene módulo de gastos? (regla de la fuente); discrepancia 10 |
| Cierre | 22 | Inicio, paso 8 y fin; D6 y D7; Para validar, punto 1 |
