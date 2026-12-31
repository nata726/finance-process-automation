---
name: categorizacion-bancaria
description: En pausa. Explicar y seguir la categorización de los movimientos del banco de Inflight (tarjeta y cuenta corriente) - qué filas entran, cómo se categoriza, qué significa cada color y qué decide el Project Manager. Úsala cuando pregunten por un extracto, por un trabajo de movimientos o uno que empieza con «p-», por la copia de Excel que espera aprobación o por una regla de categorización.
---

# Categorización de movimientos bancarios

**Estado:** incompleta
**Vigencia:** en pausa. No es uno de los seis reportes; si preguntan, dilo primero.
**Herramientas:** `listar_trabajos`, `ver_trabajo`, `estado_finanzas`, `leer_extracto_con_modelo`

Los movimientos del banco se llevan a un archivo de trabajo, se categorizan y el Project Manager los revisa y los copia al libro principal. La guía del Project Manager describe el método a fondo, pero **las reglas vigentes viven en un archivo que todavía no llegó (P-34)**. Sin ese archivo no se puede categorizar con sus reglas: toda categoría, lista o umbral que dependa de él queda por confirmar y va a revisión.

## Cuándo usarla

- Preguntan cómo va un extracto o un trabajo de movimientos.
- Preguntan por qué una fila entró, no entró o quedó para revisar.
- Preguntan qué significa un color o una marca del archivo.
- Preguntan por un extracto en PDF (trabajo «p-…»).

No la uses para los gastos del módulo ni para los recibos.

## Pasos

1. **Mira el estado:** `estado_finanzas` y `listar_trabajos`.
2. **Un trabajo en particular:** `ver_trabajo`.
3. **Explica** en qué paso está y qué espera, con la tabla de estados de abajo.
4. **Un PDF de un banco sin reglas** (`formato_desconocido`): puedes ofrecer `leer_extracto_con_modelo`, que pide permiso. El modelo solo transcribe; el control de saldos del servicio decide.

## Reglas

**Qué filas entran.** Gana la primera que aplica: omitir gana sobre preguntar, y preguntar sobre importar.

| Orden | Condición | Resultado | Fuente |
|---|---|---|---|
| 1 | El nombre del archivo empieza por «Processed -» | Se omite el archivo: ya se procesó | [LLC L117] — Explícito |
| 2 | El importe está vacío o no es un número | Se omite la fila; entra en otra ejecución | [LLC L80] — Explícito |
| 3 | La fecha es la de hoy | Se omite: el día no está cerrado | [LLC L80] — Explícito; la zona horaria, Por confirmar |
| 4 | La fecha es igual o anterior al corte (la fecha de la fila superior) | Se omite | [LLC L80] — Explícito |
| 5 | La fila ya está en el archivo | Se omite | [LLC L80] — Explícito; cómo se compara depende de P-34 |
| 6 | Es una transferencia grande y hay otra idéntica | Se pregunta antes de importar la segunda | [LLC L96] — Explícito; el umbral, por confirmar (P-34) |
| 7 | Ninguna de las anteriores | Se importa. Toda línea real entra, aunque después haya que dividirla | [LLC L78], [LLC L80] — Explícito |
| — | Fecha ilegible o columnas inesperadas | Sin clasificar: revisión manual | Inferido |

**Cómo se categoriza.** El orden es: regla fija del proveedor, historial, palabras clave, categoría del banco con marca de revisión y, si nada aplica, revisión. El orden exacto entre la regla fija y el historial es Inferido. Las reglas, las listas y los umbrales concretos están en el archivo que falta: por confirmar (P-34).

**Qué significan las marcas** (Inflight; cambian en las otras entidades)

| Marca | Significado | Quién la pone y quién la quita | Fuente |
|---|---|---|---|
| Naranja en toda la banda de la fila | Fila nueva, pendiente de revisión | La pone la tarea; la quita el Project Manager al revisar | [LLC L82] — Explícito |
| Amarillo en la fila | Alerta del Project Manager; se conserva | El Project Manager | [LLC L85], [LLC L86] — Explícito |
| Azul claro y «NEW» | Proveedor nuevo por confirmar | La tarea | [LLC L133], [LLC L159] — Explícito en el texto anterior; si sigue en uso, Por confirmar |
| PO administrativo puesto a mano | Revisión con los socios. Nunca se revierte | El Project Manager | [LLC L50], [LLC L155] — Explícito |
| Rosa o verde en el importe | Lo pone la tarea del ERP: falta el recibo, o ya llegó | Otra tarea; aquí solo se conserva | [LLC L249], [LLC L250] — Explícito |

**Qué decide el Project Manager:** qué archivo de trabajo se usa; si un proveedor con una fila amarilla va en amarillo o en naranja; a qué corresponde un cargo fuera de tabla; si entra la segunda de dos transferencias grandes idénticas; cómo se divide la línea del préstamo; si un interno pasa a PO administrativo; la corrección de categorías; y la copia al libro principal [LLC L78], [LLC L86], [LLC L96], [LLC L99], [LLC L309] — Explícito.

**Cómo se escribe sin dañar el libro:** siempre sobre una copia, nunca sobre el libro principal; las columnas auxiliares van como valores, no como fórmulas; lo existente se conserva tal cual; y la copia al libro principal la hace el Project Manager [LLC L105], [LLC L116], [LLC L309] — Explícito.

**Estados de un trabajo en el servicio**

| Estado | Qué significa | Qué haces |
|---|---|---|
| `procesando` | El servicio está leyendo el extracto | Esperar. Si tarda mucho, avisar |
| `esperando_aprobacion` | La copia está lista; falta el sí o el no por correo | Recordar a quien aprueba |
| `aprobado` o `rechazado` | Se decidió | Nada |
| `copia_cambio` | La copia cambió entre la revisión y la decisión | Pedir que se envíe otra vez el extracto |
| `espera_turno` | Hay otro trabajo del mismo tipo abierto | Terminar primero el abierto |

**Extractos en PDF** (trabajos «p-…»). Un PDF pasa antes por el control de saldos: el saldo anterior más cada movimiento debe dar el saldo de la fila, y el inicial más todos los movimientos, el final. Solo lo que cuadra sigue a la copia y a la aprobación.

| Estado | Qué significa | Qué haces |
|---|---|---|
| `enviado` | Cuadró y pasó a la copia | Mirar el trabajo de movimientos que indica |
| `formato_desconocido` | El banco no tiene reglas fijas | Ofrecer `leer_extracto_con_modelo`, que pide permiso |
| `control_diferencia` | Una fila o el total no cuadran | Decir qué fila y que alguien revise el PDF. No se reintenta solo |
| `control_sin_saldo` | El extracto no trae saldos | Pedir el extracto completo |
| `control_error` | Hay filas que no se pudieron leer | Decir cuáles |
| `sin_texto` | El PDF es una imagen escaneada | Pedir el PDF descargado del banco |
| `pdf_ilegible`, `falta_cuenta`, `moneda_no_admitida` | El archivo no abre, no se sabe la cuenta o la moneda no se admite | Decir el motivo |

## Lo que nunca haces

- No categorizas por tu cuenta ni inventas una regla, una lista o un umbral.
- No apruebas ni rechazas la copia: lo decide una persona por correo.
- No escribes en el libro principal.
- No das importes ni pegas tablas de movimientos.
- No dices que la categorización «está lista» mientras falten las reglas vigentes.

## Qué responder

- En qué estado está el trabajo y qué espera.
- Si preguntan por una regla que depende del archivo que falta, di que está por confirmar y por qué.
- El motivo del control con sus palabras («la fila tal no encadena»), nunca con importes.

## Lo que falta para que esté completa

- El archivo de reglas vigentes (P-34): textos exactos, patrones, listas y umbrales.
- La validación del modelo por el Project Manager.
- Cómo y cuándo se copia al libro principal.

## Fuentes

- La guía del Project Manager: estado actual [LLC L70–L105], texto anterior [LLC L107–L218] y aviso de que la tarea es una skill con su motor y sus reglas aparte [LLC L9], [LLC L60–L68].
- Expediente de categorización: su modelo de reglas y de control.
- Código: `procesos/t4.py`, `procesos/pdf_extracto.py`, `procesos/control_saldos.py` y `servicio/flujo_excel.py`.
