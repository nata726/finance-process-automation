---
tipo: modelo
estado: borrador
fecha: 2026-12-21
tarea: T10
---

# T10 — Informe de transacciones sin recibo: modelo

**Estado:** borrador · **Creado:** 2026-12-21 · **Contrastado con las transcripciones:** 2026-12-22

Propuesta de los cuatro modelos del **proceso actual** para la fase 2 de la [metodología](../../00-metodologia.md). No es un diseño ni propone una solución. Se apoya en el [entendimiento](1-entendimiento.md), que Daniel todavía no ha validado: hasta entonces todo es provisional. Las fuentes y las etiquetas se leen igual que allí.

## 1. Modelo de proceso

El recorrido está en la [sección 2 del entendimiento](1-entendimiento.md#2-el-proceso-de-hoy). Aquí se separa quién hace cada etapa.

| Etapa | Qué se hace | Quién hoy | Fuente |
|---|---|---|---|
| Obtener | Exportar las partidas del módulo de gastos en CSV | Daniel | [52:18], [16:01–16:03] |
| Asociar | Emparejar cada partida con una fila del libro | El asistente | [LLC L246] |
| Identificar | Marcar qué sigue sin recibo y qué ya lo tiene | El asistente | [LLC L237–L241] |
| Revisar | Decidir si cada pendiente es real | Daniel | [01:01:07–01:01:33], [16:12–16:15] |
| Registrar | Dejar las marcas y el PO en el libro | El asistente; Daniel aprueba los cambios de PO | [LLC L248–L253] |
| Informar | Armar el listado por tarjetahabiente y entregarlo | El asistente arma; Daniel entrega | [LLC L256], [16:20–16:21] |

**Esperas y excepciones**
- Si el libro está abierto, no se guarda y se pide cerrarlo [LLC L256]. — Explícito
- Los cargos que el banco tiene como pendientes pueden no estar todavía en el libro: se listan aparte [LLC L246]. — Explícito
- Si se lee el módulo con la sesión de Daniel y venció, se le pide que entre de nuevo [LLC L244]. — Explícito. En las sesiones del 18 y del 21 usó el CSV.

## 2. Modelo de datos

Solo nombres de campos. Ningún valor.

**Partida del módulo de gastos** [LLC L244] — Explícito para la lectura con la sesión abierta. Las columnas del CSV que se usa hoy, Por confirmar

| Clase | Campos |
|---|---|
| Recibo subido | PO, nota y el cargo vinculado (fecha, importe y tarjeta enmascarada) |
| Cargo del banco | fecha del cargo, importe, tarjeta enmascarada y titular |

Estado de conciliación de cada partida: falta el recibo, coincide, diferencia de importe o falta el cargo del banco [LLC L244]. — Explícito. El significado oficial de cada estado: Por confirmar (P-47).

**Fila del libro, pestaña de tarjetas** [LLC L246–L253] — Explícito

| Campo | Uso en T10 |
|---|---|
| Fecha de la transacción y fecha contable | Emparejar |
| Importe | Emparejar; su color indica si falta el recibo |
| Tarjeta | Emparejar |
| PO | Se copia del módulo si está vacío |
| Marcas propias de Daniel | No se tocan |

**Informe** [LLC L256] — Explícito

Agrupado por tarjetahabiente: fecha, comercio, importe y PO, con un resumen arriba y el detalle por mes [16:21].

**Clave de cruce:** importe exacto, tarjeta cuando el módulo la muestra y fecha con tres días de margen; uno a uno, la fecha más cercana primero [LLC L246]. — Explícito

**Huecos**
- Una partida sin tarjeta corresponde a la cuenta principal [LLC L244]. — Explícito
- Se ignoran los reembolsos y los pagos de la tarjeta [LLC L244]. — Explícito
- Qué dato dice que un pendiente es falso: hay dos señales conocidas (tabla D); si hay más, Por confirmar (P-T10-03).

## 3. Modelo de reglas

### Tabla A — Qué se hace con una fila ya marcada

| Marca en el libro | Estado en el módulo | Resultado | Fuente |
|---|---|---|---|
| Sin recibo | Sigue sin recibo | Queda igual | [LLC L238] |
| Sin recibo | Ya tiene recibo | Pasa a «recibo recibido» y se copia el PO si falta | [LLC L238], [LLC L250] |
| Recibo recibido | Vuelve a faltar | Pasa a naranja, «revisar con Tecnología» | [16:07], [16:13] |
| Recibo recibido | El cargo ya no está en el módulo | Vuelve a «sin recibo» o se informa | [LLC L239] |
| Marca propia de Daniel | Sin recibo | No se toca; se lista | [LLC L240], [LLC L254] |

**Regla que cambió:** el blueprint, con reglas del 2026-12-07, dice que una fila verde que vuelve a faltar pasa a rosado [LLC L239]. El 21 el asistente la pasó a naranja y Daniel lo explicó así. — Explícito que son distintas; cuál queda escrita, Por confirmar

### Tabla B — Qué se hace con una fila nueva

| Estado en el módulo | Resultado | Fuente |
|---|---|---|
| Falta el recibo | Se marca «sin recibo» | [LLC L241], [LLC L252] |
| Tiene recibo | Se copia el PO; el importe queda sin marca | [LLC L241], [LLC L251] |
| No está en el libro todavía | Se lista como «aún no está en la descarga del banco» | [LLC L246] |

### Tabla C — PO distinto entre el libro y el módulo

| Situación | Resultado | Fuente |
|---|---|---|
| PO vacío en el libro | Se copia el del módulo sin preguntar | [LLC L253] |
| PO distinto | Se lista y decide Daniel; solo cambia lo que él aprueba | [LLC L253] |

### Tabla D — ¿El pendiente es real?

| Condición | Resultado | Etiqueta |
|---|---|---|
| El módulo dice «sin recibo» y el libro ya tiene la factura | Falso pendiente: no va al informe | Explícito [01:00:09–01:00:36]; cómo se ve «ya tiene la factura» en el libro, Por confirmar |
| Daniel ya subió el recibo y el módulo lo tiene como «esperando cargo», sin unirlo al cargo del banco | Falso pendiente: la fila vuelve a verde y se avisa a Tecnología | Explícito el caso [16:14–16:19]; que sea la regla, Inferido |
| El recibo se subió antes de migrar el módulo y no pasó | Causa posible; falta saber cuáles son | Explícito que no pasaron [12:27]; el efecto, Inferido (P-56) |
| Compra y reembolso en el mismo itinerario | Hay que mirar el viaje antes de reclamar | Explícito [22:15–22:28], [28:19]; la regla, Por confirmar |
| Otros casos | Por confirmar | P-T10-04 |

**Solapes y huecos:** la tabla D está incompleta a propósito. Es la regla que falta escribir, y solo Daniel puede completarla.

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

| Estado en el módulo | Cómo se cuenta en el reporte | Etiqueta |
|---|---|---|
| Espera recibo | Sin recibo: es un cargo del banco | Explícito [51:02] |
| Espera cargo | Recibo registrado que todavía no tiene unido su cargo; el cargo puede estar ya en el módulo | Explícito [16:14] |
| Emparejado | Con recibo | Inferido: por la pestaña del módulo; el significado exacto, Por confirmar (P-05, P-47) |
| Descartado | No entra en los recuentos | Inferido; Por confirmar |

**Solapes y huecos:** el reporte solo cuenta qué falta; no asigna ni propone el PO, porque la regla para elegirlo no está escrita y la base de ventas no está conectada. El estado «sin recibo» del módulo no es del todo fiable (tabla D). Los nombres de las columnas de la exportación se confirman con el primer archivo real.

## 4. Modelo de control

| Punto | Quién decide hoy | Qué nunca se hace solo |
|---|---|---|
| Ventana de meses que se revisa | Daniel | Ampliarla [LLC L234] |
| Falso pendiente | Daniel | Descartarlo sin su revisión [01:01:07–01:01:33] |
| Cambio de un PO ya escrito | Daniel | Cambiarlo sin su aprobación [LLC L253] |
| Marcas propias de Daniel | Daniel | Tocarlas [LLC L254] |
| A quién se le reclama un recibo | Daniel | Reclamar sin certeza [28:19] |
| Entrega al Gerente | Daniel | — |

**Evidencia que queda hoy:** el libro actualizado y una nota corta con lo que cambió, lo nuevo sin recibo, los PO agregados y las diferencias [LLC L256]. — Explícito

**Riesgos que ya se ven**
- El acceso al módulo depende de Daniel: descarga el CSV o deja su sesión abierta. — Explícito [16:01–16:03], [LLC L244]
- El libro se edita siempre en el mismo archivo [57:30]. — Explícito. El informe ya no se sobrescribe: desde el 18, cuando Natalia sugirió conservar versiones [57:30–58:09], cada uno se guarda con su fecha [16:03], [16:20]. — Explícito (pantalla)
- El banco entra dos veces: al módulo por la conexión bancaria y al libro por el CSV. — Explícito ([sesión del 18](../../02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md))

## 5. Supuestos

| # | Supuesto | Cómo se confirma |
|---|---|---|
| 1 | El blueprint describe lo que el asistente hace hoy. Ya hay dos diferencias: la descarga en CSV y el naranja de la tabla A | Daniel recorre casos reales (P-T10-07) y pasa la versión vigente |
| 2 | Las columnas del informe actual sirven para la exportación | P-T10-01 |
| 3 | La mayoría de los falsos pendientes se explican con una sola regla | P-T10-03 y P-T10-04 |

## 6. Qué falta para validar este modelo

- [ ] Daniel valida el [entendimiento](1-entendimiento.md) con tres a cinco casos reales, uno excepcional.
- [ ] Daniel completa la tabla D.
- [ ] El equipo técnico da el significado de cada estado del módulo (P-47).
- [ ] Se arma el conjunto de referencia, fuera del repositorio.
