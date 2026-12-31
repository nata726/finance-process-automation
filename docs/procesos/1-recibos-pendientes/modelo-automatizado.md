---
tipo: diseno
estado: propuesto
fecha: 2026-12-29
tarea: T10
vigencia: vigente
---

# Recibos pendientes: modelo automatizado

**Estado:** propuesto · **Fecha:** 2026-12-29, ajustado el 2026-12-30 con la lectura del ERP y el 2026-12-31 con lo construido · **Validación:** pendiente del Project Manager

Cómo saldría este reporte con la [plataforma de datos](../../04-automatizacion/plataforma-de-datos/README.md). Parte del [modelo de hoy](2-modelo.md) y de los [requisitos y diseño](3-requisitos-y-diseno.md). Las tablas están en la [lista única](../../04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md#lista-de-tablas).

## 1. Qué pregunta responde

«How many receipts pending by cardholder as of today»: cuántos recibos faltan por titular, a hoy. **Explícito.** Frecuencia, medio, columnas y meses: **Por confirmar** (G-1.1). Qué compañías incluye: **Por confirmar** (P-65).

## 2. De dónde sale

| Fuente | Canal hoy | Canal propuesto | Estado |
|---|---|---|---|
| Módulo de gastos: fuente del estado del recibo | El Project Manager exporta un CSV [H 1, H 2] | **Lectura directa del ERP.** Mientras falte el permiso, la exportación | La lectura ya responde en desarrollo; falta un acceso de servicio (P-74), las compañías (P-65) y la autorización para datos reales (P-03) |
| Libro de categorización: hoy es la fuente de verdad [LLC L226] | Excel en Drive | Copia de solo lectura | Por confirmar (PM-1.4) |
| CSV del banco | Descarga a mano; una tarea previa lo lleva al libro [LLC L80] | Contrastar cobertura, sin crear otro gasto | Inferido |
| Facturas de proveedores | Cada quien las envía o se descargan | Adobe ya se descarga por cuenta; faltan los demás | Explícito |
| Reporte anterior, con notas a mano [H 14] | Excel | Pasar cada nota a un caso con responsable | Inferido |

### Cómo se lee el ERP

La lista llega por páginas, de una organización a la vez y sin filtro de fechas. Por eso se comprueba antes de contar. — Propuesto

```mermaid
flowchart TB
    lista["Leer todas las páginas"]
    completa{"¿Coincide el total anunciado?"}
    anterior["Conservar el último corte válido"]
    unico["Dejar cada gasto una vez"]
    periodo["Tomar los meses del reporte"]
    estado["Clasificar por estado"]
    titular["Agrupar por titular"]
    revisar["Reporte por revisar"]
    lista --> completa
    completa -->|"No"| anterior
    completa -->|"Sí"| unico
    unico --> periodo
    periodo --> estado
    estado --> titular
    titular --> revisar
```

- **Cuenta el programa,** con reglas escritas. El modelo de lenguaje no lee filas ni suma.
- **Qué trae cada campo y qué tan lleno llegó** está en la [tabla común](../../04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md#qué-llena-la-lectura-del-erp).
- **Lo que la lectura no trae:** el estado del banco, si es cargo o abono, la fecha y el archivo del recibo, y las notas. Hasta que lleguen, el sistema no puede apartar los cargos que el banco aún no confirma ni proponer parejas por fecha (P-74).
- **El ERP puede equivocarse al emparejar.** Leerlo directo ahorra la exportación, no la revisión: un recibo que el ERP no unió sigue saliendo como faltante.

## 3. Qué se guarda como original

- **Del módulo:** la fila completa, el estado del recibo, el motivo que da el ERP y la hora de la lectura. El estado del banco irá en un campo aparte cuando la lectura lo traiga. Si viene de una exportación, también el archivo y su huella.
- **Del libro:** la fila, el PO, las notas y el color con su ubicación.
- **Del recibo:** el archivo, el número, el total, la moneda y todas las fechas que muestre, cada una con su tipo. En el caso del 21, la única fecha visible era la del evento y no la de compra [H 11]. **Explícito.**

## 4. Cómo se normaliza y con qué identificador

| Dato | Regla |
|---|---|
| Recibo del módulo | Una fila en `finance.receipts`, aunque todavía no tenga cargo ni archivo |
| Cargo | Uno solo en `finance.transactions`, aunque aparezca en el módulo, el banco y el libro. Los tres quedan enlazados en `finance.transaction_sources` |
| Identificador | El que da la lectura del ERP para cada gasto. Con una exportación sin identificador, una huella con compañía y moneda que solo propone candidatos |
| Titular | La persona que el ERP asignó a la tarjeta. Dos tarjetas de una persona suman en un solo titular. **Si la tarjeta no tiene persona, va a «sin titular», separada por tarjeta:** el nombre de la tarjeta no prueba quién la usa |
| PO | Se distinguen vacío, «Internal», PO de proyecto e identificador interno. La lectura trae el código del PO; en la muestra casi siempre llegó vacío, así que por ahora manda el del libro |
| Comercio | Se conserva el texto que llega. Es la descripción del banco, no un nombre limpio |
| Categoría | Es la que propone el ERP. No reemplaza la del libro |
| Estado | Ver la tabla |

| Estado en el ERP | Qué hay | Cómo queda en el reporte |
|---|---|---|
| Espera el recibo (`Waiting for the receipt`) | Cargo sin recibo | **Pendiente** |
| Espera el cargo (`Waiting for the charge`) | Recibo sin cargo | Aparte. No es un cargo pendiente |
| Emparejado (`Matched`) | Cargo y recibo | No cuenta |
| Importe distinto | Cargo y recibo que no cuadran | Por revisar |
| Diferencia aceptada | Finanzas aceptó la diferencia | No cuenta |
| Confirmado sin recibo | Finanzas confirmó que no habrá recibo | No cuenta. Se muestra aparte |
| Por revisar | El ERP no pudo decidir | Por revisar |
| Descartado (`Dismissed`) | No es un gasto | No cuenta |
| Uno que no esté en esta tabla | — | Desconocido, con aviso |

Los ocho estados son **Explícitos** (código del ERP); cuatro de ellos también se vieron en pantalla. La última columna es **Inferida**: la valida el Project Manager (PM-1.3), y el significado oficial lo confirma Tecnología (P-47). Más detalle en la [revisión de viabilidad](../../04-automatizacion/viabilidad/2026-12-30-lectura-de-gastos-del-erp.md).

**Cargos que nunca tendrán recibo.** Por los recuentos de la muestra de desarrollo, el ERP marca «espera el recibo» también en pagos de tarjeta e intereses. Contarlos infla el número. El sistema los aparta en una lista propia, con su motivo, y el Project Manager confirma cuáles salen (P-64). — Inferido de los recuentos; Propuesto el trato. Los colores se traducen con la [tabla común](../../04-automatizacion/plataforma-de-datos/3-excel-y-power-query.md#los-colores).

## 5. Qué decide el sistema y qué decide una persona

```mermaid
flowchart TB
    cargo["Cargo publicado sin recibo"]
    candidato{"¿Hay un recibo compatible?"}
    unico{"¿Es el único candidato?"}
    falta["Contar como pendiente"]
    propone["Sigue pendiente, con pareja propuesta"]
    ambiguo["Sigue pendiente, por revisar"]
    persona["Project Manager decide"]
    guarda["Guardar la decisión"]
    cargo --> candidato
    candidato -->|"No"| falta
    candidato -->|"Sí"| unico
    unico -->|"Sí"| propone
    unico -->|"No"| ambiguo
    propone --> persona
    ambiguo --> persona
    persona --> guarda
```

**El sistema:**

- cuenta por **estado**, no por color;
- propone una pareja solo si coinciden importe y moneda, la fecha está en el margen y el candidato es único;
- **mantiene el cargo como pendiente** hasta que una persona confirme la pareja, e informa aparte cuántos ya tienen un recibo posible;
- muestra qué coincidió y qué no: tarjeta, titular, comercio y fecha;
- si un cargo resuelto vuelve a faltar, lo pasa a «revisar con Tecnología» y no lo cuenta sin más. La guía escrita dice rosado [LLC L239] y el 21 se marcó naranja [H 8]: **Por confirmar** (PM-1.3).

**Hay tres márgenes de fecha, y no son el mismo:**

| Cruce | Margen | Quién lo usa |
|---|---|---|
| El mismo cargo en el módulo y en el libro | 3 días, con importe exacto; la tarjeta cuenta si el módulo la muestra. Uno a uno, primero la fecha más cercana [LLC L246] | Asistente del Project Manager |
| Un recibo con su cargo, dentro del módulo | 2 días y un puntaje mínimo [H 11] | Módulo de gastos |
| Una factura descargada con su cargo | De un día antes a tres después | Código del laboratorio, sin validar |

**El Project Manager:** decide si un pendiente es falso, elige entre varios candidatos, resuelve un PO distinto, fija los meses y aprueba el reporte. **Tecnología** corrige el emparejamiento del módulo.

## 6. Qué reporte alimenta

`reporting.vw_missing_receipts` → hoja `01_Missing_Receipts`.

- **Resumen por titular:** recibos pendientes, total por moneda, una columna por mes y fila de total.
- **Detalle:** fecha, comercio, importe, PO, tarjeta enmascarada, estado, motivo y nota.
- **Encabezado:** fecha de corte, meses, compañías y cobertura.

Se muestran por separado: **pendientes** (el total), cuántos de ellos tienen un recibo posible o están por revisar, y los recibos que esperan su cargo, que **nunca** se suman al total. Si los naranjas entran en el total está Por confirmar (PM-1.3). Los cargos sin titular van en una fila aparte.

## 7. Qué pasa si algo falla

| Caso | Qué hace el sistema |
|---|---|
| La exportación falta, está incompleta o es de otra compañía | No publica como «a hoy». Muestra el último corte válido y su fecha |
| `Matched` sin recibo, o con un recibo de otro importe | Caso para Tecnología (TI-1.4). El código lo da por bueno mientras la lectura no diga si hay archivo |
| El PO parece un identificador interno | No lo copia. Caso para Tecnología (TI-1.1) |
| Reembolso, pago de tarjeta o interés | Lo separa si hay un dato claro; si no, a revisión (P-64) |
| La lectura se corta o el total no coincide | No publica. Conserva el último corte válido y lo intenta en la próxima corrida |
| Aparece un estado nuevo | Lo muestra como desconocido. No lo suma ni lo descarta |
| Vence el acceso al ERP | Avisa que hay que renovarlo. No reutiliza el corte anterior como si fuera de hoy |
| Cargo aún pendiente en el banco | Lo lista aparte. No es un error del titular. La lectura todavía no trae ese dato (P-74) |
| Dos cargos iguales | Conserva los dos |
| Falta la fuente real | «Sin fuente». Nunca datos ficticios |

## 8. Con qué se prueba

Todos con datos ficticios. Desde el 2026-12-31, **20 de los 22 casos tienen su prueba**, en [`pruebas/`](../../../laboratorio/finanzas/pruebas/test_recibos_modelo.py). Los otros dos esperan algo de fuera. Que pasen no valida el modelo: eso lo hace el Project Manager.

| # | Entrada | Resultado esperado | ¿Existe la prueba? |
|---|---|---|---|
| 1 | Una persona, dos tarjetas, un pendiente en cada una | Un titular, dos pendientes | Sí |
| 2 | Un cargo que falta y un recibo que espera cargo | Un pendiente; el otro, aparte | Sí |
| 3 | Un cargo sin titular | Fila «sin titular»; no se adjudica a nadie | Sí |
| 4 | Dos compras idénticas sin identificador | Se conservan las dos, con aviso | Sí |
| 5 | El mismo archivo dos veces, y luego un estado cambiado | Sin duplicados y una versión nueva | Sí, desde el 2026-12-30 |
| 6 | Recibo cargado dos días después, con el comercio escrito distinto | Pareja propuesta; el cargo sigue pendiente hasta que alguien confirme | Sí |
| 7 | El mismo cargo con 3 y con 4 días de diferencia | A 3 se vincula; a 4, no | Sí |
| 8 | Una decisión y una carga posterior sin cambios | La decisión se conserva | Sí |
| 9 | `Matched` sin adjunto | Caso para Tecnología | Falta: la lectura no dice si hay archivo adjunto |
| 10 | Importe rosado, naranja y sin relleno; PO rosado | Un pendiente, uno por revisar y uno resuelto; el PO no cuenta | Falta: espera qué significa cada color (PM-1.3) |
| 11 | Exportación incompleta | No reemplaza el último corte válido | Sí, desde el 2026-12-30 |
| 12 | Un cargo resuelto vuelve a venir sin recibo | Se reabre y queda «revisar con Tecnología» | Sí |
| 13 | Un reembolso y una factura del mismo valor | No se emparejan; el reembolso va aparte | Sí |
| 14 | Un cargo sin moneda, con importe y fecha compatibles | Por revisar | Sí |
| 15 | Un comercio cuyo nombre contiene el del proveedor, pero es otro | No se empareja | Sí |
| 16 | La fecha `03/04/2026`, sin formato declarado | No se interpreta; se pide el formato de la fuente | Sí |
| 17 | La propuesta cambia entre la revisión y la confirmación | Se confirma solo lo que la persona vio; lo nuevo vuelve a revisión | Sí |
| 18 | Un gasto que sale en dos páginas de la lectura | Una sola vez | Sí |
| 19 | El ERP anuncia un total y llegan menos gastos | No publica; sigue el corte anterior | Sí |
| 20 | Los ocho estados y uno inventado | Cada uno en su lugar; el inventado, desconocido | Sí |
| 21 | Dos tarjetas sin persona asignada | «Sin titular», separadas por tarjeta | Sí |
| 22 | Un pago de tarjeta y un interés marcados sin recibo | Aparte, con su motivo; fuera del total cuando el Project Manager lo confirme | Sí. Siguen dentro del total hasta que se confirme (P-64) |

### Qué se decidió al construirlo

Todo es **Propuesto** y se puede cambiar cuando el Project Manager lo revise.

| Punto | Cómo quedó |
|---|---|
| Lo que el archivo no dice | Se declara al lado, en `fuente.json`: compañía, formato de fecha y signo de los cargos. Si hace falta y no está, el corte se detiene y lo pide |
| Pagos de tarjeta, intereses y reembolsos | Se muestran aparte, pero **siguen dentro del total** hasta que se confirme la regla (P-64) |
| Importe distinto, por revisar y cargos que vuelven a faltar | Fuera del total, en su propia hoja del Excel |
| Pareja confirmada | El cargo sigue pendiente hasta que el recibo se suba al módulo |
| Decisiones | Se confirma o se rechaza solo lo que se mostró. Queda quién, cuándo y el motivo. Si la evidencia cambia, vuelve a revisión |
| Lectura del ERP | Convierte sus páginas en un corte igual a una exportación. **No está conectada** |
| Cargo o abono en la lectura del ERP | Sin ese dato no se pueden apartar los reembolsos (P-74). El reporte lo avisa |

**Límite conocido:** sin identificador del ERP, la huella incluye la compañía. Si se declara después del primer corte, todas las huellas cambian y el control de cargos perdidos detiene la corrida. Hay que declararla desde el principio.

### Prueba mínima

Es la [primera etapa](../../04-automatizacion/plataforma-de-datos/README.md#etapas) de la plataforma. Comprueba lo principal con lo que ya existe: si el recuento coincide con el del Project Manager. **Propuesto.**

| Punto | Cómo se hace |
|---|---|
| **Qué entra** | Un corte del módulo, por la lectura del ERP o por exportación, y el reporte del Project Manager, del mismo día y de la misma compañía. Los dos fuera del repositorio |
| **Qué se usa** | El [lector](../../../laboratorio/finanzas/procesos/gastos_csv.py) y el [recuento por titular](../../../laboratorio/finanzas/procesos/reporte_gastos.py). Sin base de datos, Power Query ni n8n |
| **Antes de contar** | Revisar las columnas que el lector no reconoce, las filas ilegibles y los estados desconocidos. Exportar una sola compañía y comprobar que haya una sola moneda. Si el formato de fecha es ambiguo, el lector se detiene y lo pide. Contar los `Matched` sin adjunto, si la exportación lo dice |
| **Con qué se compara** | El [comparador](../../../laboratorio/finanzas/procesos/comparar_reporte.py), con la orden `make comparar`. En pantalla da recuentos; el detalle va en un Excel local. Construido el 2026-12-31 y probado con datos ficticios |
| **Formato del reporte** | Las columnas Titular y Pendientes, o una fila por cargo con Titular, Fecha e Importe. Es una propuesta hasta ver el reporte real |
| **Qué se compara** | Pendientes por titular. Donde no coincida, cargo por cargo |
| **Qué se registra** | Si coincidió y la causa de cada diferencia, sin nombres, importes ni recuentos |
| **Qué no hace** | No envía nada, no escribe en ningún origen y no reemplaza el reporte del Project Manager |

**Lo normal es que no coincida a la primera:** el módulo todavía marca como pendientes recibos que el libro ya tiene. Cada diferencia se explica con una de estas causas:

| Diferencia | Causa probable | Quién la resuelve |
|---|---|---|
| Pendiente en el módulo, pero no en el reporte | El libro ya tiene el recibo, o el Project Manager lo cerró | Project Manager confirma; Tecnología corrige el módulo |
| Pendiente en el reporte, pero no en el módulo | Otro periodo, otra hora de corte o un cargo que no se exportó | Project Manager |
| Distinto titular | Tarjeta sin persona asignada en el ERP, o nombre escrito distinto | Project Manager; Tecnología asigna la tarjeta |
| Pagos de tarjeta, intereses o reembolsos contados en un lado | Falta la regla (P-64) | Project Manager |
| Distinta cantidad del mismo cargo | Fila repetida, o dos compras iguales | Project Manager |
| Naranja contado en un lado y no en el otro | Falta la regla (PM-1.3) | Project Manager |
| Ninguna de las anteriores | **Sin explicar:** la prueba no pasa | Responsable del proyecto |

**Qué falta para hacerla:** la autorización del Gerente para trabajar con gastos reales (P-03) y uno de estos dos caminos: la lectura del ERP en producción (P-73), con el ingreso de una persona, o reabrir la decisión del 21 de diciembre sobre la exportación.

**Si el titular llega vacío,** la primera comparación se hace por tarjeta, sin adjudicar personas. — Propuesto

## 9. Qué existe, qué falta y quién responde

**Existe**, probado con datos ficticios: el lector de la exportación, el recuento por titular, el cruce de facturas con decisiones guardadas, el Excel de pendientes, el comparador con el reporte del Project Manager y la conversión de la lectura del ERP, sin conectar. El detalle está en la [plataforma](../../04-automatizacion/plataforma-de-datos/README.md#qué-está-construido).

| Falta | Quién responde |
|---|---|
| Autorizar que el programa trabaje con gastos reales | Gerente (P-03) |
| Que la lista de gastos pase a producción. Hoy solo está en desarrollo, casi toda con tarjetas de prueba | Tecnología (P-73) |
| Que cada tarjeta tenga su persona asignada en el ERP, y quién la asigna | Tecnología (P-73) |
| Un permiso nuevo, solo de lectura, que pueda usar el agente. No frena la primera comparación; sí que el reporte corra solo | Tecnología (P-74) |
| Estado del banco, fecha del recibo, cargo o abono y filtro por fechas en la lectura | Tecnología (P-74) |
| Si la lectura no llega: reabrir la decisión sobre la exportación real y su diccionario | Responsable del proyecto y Tecnología (TI-1.1) |
| Cuándo saldrá el reporte propio del ERP. Si llega pronto, esto se queda en el laboratorio | Tecnología (TI-1.2) |
| Cómo une el módulo un recibo con su cargo | Tecnología (TI-1.3) |
| Cómo entra al módulo un recibo descargado | Tecnología (P-62) |
| Si el naranja cuenta y qué significan el celeste de los vuelos y el magenta | Project Manager (PM-1.3) |
| Cómo queda cada uno de los ocho estados, y qué cargos no llevan recibo | Project Manager (PM-1.3, P-64) |
| Validar el modelo con tres a cinco casos | Project Manager (PM-1.1) |
| Frecuencia, meses y medio | Gerente (G-1.1, P-55) |
| Qué compañías incluye | Gerente (P-65) |
| Umbral de aceptación | Gerente (P-19) |
