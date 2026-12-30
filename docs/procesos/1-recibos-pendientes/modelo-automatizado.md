---
tipo: diseno
estado: propuesto
fecha: 2026-12-29
tarea: T10
vigencia: vigente
---

# Recibos pendientes: modelo automatizado

**Estado:** propuesto · **Fecha:** 2026-12-29 · **Validación:** pendiente del Project Manager

Cómo saldría este reporte con la [plataforma de datos](../../04-automatizacion/plataforma-de-datos/README.md). Parte del [modelo de hoy](2-modelo.md) y de los [requisitos y diseño](3-requisitos-y-diseno.md). Las tablas están en la [lista única](../../04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md#lista-de-tablas).

## 1. Qué pregunta responde

«How many receipts pending by cardholder as of today»: cuántos recibos faltan por titular, a hoy. **Explícito.** Frecuencia, medio, columnas y meses: **Por confirmar** (G-1.1). Qué compañías incluye: **Por confirmar** (P-65).

## 2. De dónde sale

| Fuente | Canal hoy | Canal propuesto | Estado |
|---|---|---|---|
| Módulo de gastos: fuente del estado del recibo | El Project Manager exporta un CSV [H 1, H 2] | Exportación autorizada; después, lectura directa | Por confirmar (TI-1.1, P-05) |
| Libro de categorización: hoy es la fuente de verdad [LLC L226] | Excel en Drive | Copia de solo lectura | Por confirmar (PM-1.4) |
| CSV del banco | Descarga a mano; una tarea previa lo lleva al libro [LLC L80] | Contrastar cobertura, sin crear otro gasto | Inferido |
| Facturas de proveedores | Cada quien las envía o se descargan | Adobe ya se descarga por cuenta; faltan los demás | Explícito |
| Reporte anterior, con notas a mano [H 14] | Excel | Pasar cada nota a un caso con responsable | Inferido |

## 3. Qué se guarda como original

- **Del módulo:** la fila completa, el estado del recibo y el estado del banco **en campos distintos**, el archivo, su huella y la hora de exportación.
- **Del libro:** la fila, el PO, las notas y el color con su ubicación.
- **Del recibo:** el archivo, el número, el total, la moneda y todas las fechas que muestre, cada una con su tipo. En el caso del 21, la única fecha visible era la del evento y no la de compra [H 11]. **Explícito.**

## 4. Cómo se normaliza y con qué identificador

| Dato | Regla |
|---|---|
| Recibo del módulo | Una fila en `finance.receipts`, aunque todavía no tenga cargo ni archivo |
| Cargo | Uno solo en `finance.transactions`, aunque aparezca en el módulo, el banco y el libro. Los tres quedan enlazados en `finance.transaction_sources` |
| Identificador | El del módulo, si es estable (TI-1.1). Si no, una huella con compañía y moneda que solo propone candidatos |
| Titular | Dos tarjetas de una persona suman en un solo titular |
| PO | Se distinguen vacío, «Internal», PO de proyecto e identificador interno |
| Estado | Ver la tabla |

| Estado del módulo | Cómo queda |
|---|---|
| `Waiting for the receipt` | Falta |
| `Waiting for the charge` | Espera cargo. Es un recibo, no un cargo pendiente |
| `Matched` | Emparejado según el módulo |
| `Dismissed` | Descartado |
| Otro | Desconocido, con aviso |

Los textos son **Explícitos** en pantalla. Su significado oficial está **Por confirmar** (P-47). Los colores se traducen con la [tabla común](../../04-automatizacion/plataforma-de-datos/3-excel-y-power-query.md#los-colores).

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
| `Matched` sin recibo, o con un recibo de otro importe | Caso para Tecnología (TI-1.4). El código de hoy lo da por bueno: hay que cambiarlo |
| El PO parece un identificador interno | No lo copia. Caso para Tecnología (TI-1.1) |
| Reembolso o pago de tarjeta | Lo separa si hay un dato claro; si no, a revisión (P-64) |
| Cargo aún pendiente en el banco | Lo lista aparte. No es un error del titular |
| Dos cargos iguales | Conserva los dos |
| Falta la fuente real | «Sin fuente». Nunca datos ficticios |

## 8. Con qué se prueba

Todos con datos ficticios.

| # | Entrada | Resultado esperado | ¿Existe la prueba? |
|---|---|---|---|
| 1 | Una persona, dos tarjetas, un pendiente en cada una | Un titular, dos pendientes | Sí |
| 2 | Un cargo que falta y un recibo que espera cargo | Un pendiente; el otro, aparte | Sí |
| 3 | Un cargo sin titular | Fila «sin titular»; no se adjudica a nadie | Sí |
| 4 | Dos compras idénticas sin identificador | Se conservan las dos, con aviso | Sí |
| 5 | El mismo archivo dos veces, y luego un estado cambiado | Sin duplicados y una versión nueva | Sí, desde el 2026-12-30 |
| 6 | Recibo cargado dos días después, con el comercio escrito distinto | Pareja propuesta; el cargo sigue pendiente hasta que alguien confirme | Falta |
| 7 | El mismo cargo con 3 y con 4 días de diferencia | A 3 se vincula; a 4, no | Falta |
| 8 | Una decisión y una carga posterior sin cambios | La decisión se conserva | Falta |
| 9 | `Matched` sin adjunto | Caso para Tecnología | Falta |
| 10 | Importe rosado, naranja y sin relleno; PO rosado | Un pendiente, uno por revisar y uno resuelto; el PO no cuenta | Falta |
| 11 | Exportación incompleta | No reemplaza el último corte válido | Sí, desde el 2026-12-30 |
| 12 | Un cargo resuelto vuelve a venir sin recibo | Se reabre y queda «revisar con Tecnología» | Falta |
| 13 | Un reembolso y una factura del mismo valor | No se emparejan; el reembolso va aparte | Falta. **Hoy se emparejan** |
| 14 | Un cargo sin moneda, con importe y fecha compatibles | Por revisar | Falta. **Hoy se empareja** |
| 15 | Un comercio cuyo nombre contiene el del proveedor, pero es otro | No se empareja | Falta. **Hoy se empareja** |
| 16 | La fecha `03/04/2026`, sin formato declarado | No se interpreta; se pide el formato de la fuente | Falta. **Hoy se lee como 4 de marzo** |
| 17 | La propuesta cambia entre la revisión y la confirmación | Se confirma solo lo que la persona vio; lo nuevo vuelve a revisión | Falta. **Hoy se recalcula y se confirma todo** |

### Prueba mínima

Es la [primera etapa](../../04-automatizacion/plataforma-de-datos/README.md#etapas) de la plataforma. Comprueba lo principal con lo que ya existe: si el recuento coincide con el del Project Manager. **Propuesto.**

| Punto | Cómo se hace |
|---|---|
| **Qué entra** | Una exportación real del módulo y el reporte del Project Manager, del mismo día y de la misma compañía. Los dos fuera del repositorio |
| **Qué se usa** | El [lector](../../../laboratorio/finanzas/procesos/gastos_csv.py) y el [recuento por titular](../../../laboratorio/finanzas/procesos/reporte_gastos.py). Sin base de datos, Power Query ni n8n |
| **Antes de contar** | Revisar las columnas que el lector no reconoce, las filas ilegibles y los estados desconocidos. Exportar una sola compañía y comprobar que haya una sola moneda y que el formato de fecha no sea ambiguo; si no se cumple, primero se corrige el lector. Contar los `Matched` sin adjunto, si la exportación lo dice |
| **Qué se compara** | Pendientes por titular. Donde no coincida, cargo por cargo |
| **Qué se registra** | Si coincidió y la causa de cada diferencia, sin nombres, importes ni recuentos |
| **Qué no hace** | No envía nada, no escribe en ningún origen y no reemplaza el reporte del Project Manager |

**Lo normal es que no coincida a la primera:** el módulo todavía marca como pendientes recibos que el libro ya tiene. Cada diferencia se explica con una de estas causas:

| Diferencia | Causa probable | Quién la resuelve |
|---|---|---|
| Pendiente en el módulo, pero no en el reporte | El libro ya tiene el recibo, o el Project Manager lo cerró | Project Manager confirma; Tecnología corrige el módulo |
| Pendiente en el reporte, pero no en el módulo | Otro periodo, otra hora de corte o un cargo que no se exportó | Project Manager |
| Distinto titular | Tarjeta sin titular o nombre escrito distinto | Project Manager |
| Distinta cantidad del mismo cargo | Fila repetida, o dos compras iguales | Project Manager |
| Naranja contado en un lado y no en el otro | Falta la regla (PM-1.3) | Project Manager |
| Ninguna de las anteriores | **Sin explicar:** la prueba no pasa | Responsable del proyecto |

**Hoy no se puede hacer:** falta reabrir la decisión del 21 de diciembre sobre la exportación real.

## 9. Qué existe, qué falta y quién responde

**Existe**, probado con datos ficticios: el lector de la exportación, el recuento por titular, el cruce de facturas y el Excel de pendientes. El detalle está en la [plataforma](../../04-automatizacion/plataforma-de-datos/README.md#qué-está-construido).

| Falta | Quién responde |
|---|---|
| Reabrir la decisión del 21 de diciembre sobre la exportación real | Responsable del proyecto |
| Una exportación real con su diccionario: identificador, titular, moneda, PO y adjunto | Tecnología (TI-1.1) y Project Manager |
| Cuándo saldrá el reporte propio del ERP. Si llega pronto, esto se queda en el laboratorio | Tecnología (TI-1.2) |
| Cómo une el módulo un recibo con su cargo | Tecnología (TI-1.3) |
| Cómo entra al módulo un recibo descargado | Tecnología (P-62) |
| Si el naranja cuenta y qué significan el celeste de los vuelos y el magenta | Project Manager (PM-1.3) |
| Validar el modelo con tres a cinco casos | Project Manager (PM-1.1) |
| Frecuencia, meses y medio | Gerente (G-1.1, P-55) |
| Qué compañías incluye | Gerente (P-65) |
| Umbral de aceptación | Gerente (P-19) |
