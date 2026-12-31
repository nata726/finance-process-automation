---
name: recibos-y-po-contra-el-erp
description: Revisar los gastos del módulo de gastos (el ERP) - cuáles tienen o esperan recibo, cuáles no tienen PO o categoría, y de qué cuenta del proveedor es cada cargo sin recibo. Úsala para saber cuántos recibos faltan por titular, para el informe de gastos sin recibo, para el reporte de gastos de un mes o de una tarjeta, para preguntas sobre el PO de un gasto y para emparejar un cargo con su factura.
---

# Recibos faltantes y PO contra el ERP

Es la guía del **primer reporte del Gerente**: cuántos recibos faltan por titular, a hoy. Bajar las facturas que faltan (`recibos-de-proveedores`) es su apoyo.

**Estado:** parcial
**Herramientas:** `ver_reportes`, `preparar_reporte`, `ver_corrida`, `decidir_reporte`, `ver_recibos_pendientes`, `ver_reporte_gastos`, `ver_cruce_facturas`, `confirmar_cruce_facturas`, `rechazar_pareja_factura`, `ver_comprobantes`

El módulo de gastos reúne los cargos del banco y lo que registra cada persona. Todavía no es la fuente que manda: hoy manda el libro del Project Manager, y que el módulo lo reemplace es el objetivo. Cada gasto necesita tres cosas: recibo, categoría y PO. Con el PO se adjudica el gasto a un proyecto, y así se sabe cuánto costó ejecutarlo. Tú cuentas qué falta y emparejas cargos con facturas; no asignas nada.

## Cuándo usarla

- Preguntan cómo van los gastos de un periodo, de una tarjeta o de un mes.
- Preguntan cuántos recibos faltan por titular, a hoy: es la primera pregunta del correo del Gerente.
- Piden el informe de gastos sin recibo.
- Preguntan de qué cuenta del proveedor es un cargo, o qué factura le corresponde.
- Preguntan cuántos gastos no tienen PO o categoría.

No la uses para bajar facturas (`recibos-de-proveedores`) ni para categorizar movimientos del banco (`categorizacion-bancaria`).

## Pasos

**Si piden el reporte:**

1. `preparar_reporte("recibos")`. Recorre seis pasos: exportación, controles, cruce con las facturas bajadas, recuento, Excel y revisión.
2. **`por_revisar`:** da los recuentos, la fecha de la exportación y la ruta del Excel. La persona lo abre y decide.
3. **`detenido`:** di qué control no pasó. Si es `falta_declarar`, di qué hay que escribir en `fuente.json`, junto a la exportación: el formato de la fecha o el signo de los cargos. No lo adivines. Vale el corte anterior, si lo hay. Los controles son una propuesta que el Project Manager no ha validado.
4. **`sin_cambios`:** los datos son los del reporte ya revisado.
5. **La decisión:** `decidir_reporte`, solo si la persona lo pide después de verlo, con la `huella` de esa corrida. Pide permiso. Para rechazar, pregunta el motivo.

**Si preguntan algo puntual:**

1. **Los pendientes por titular:** `ver_recibos_pendientes()`. No lleva fechas: cuenta todo lo que trae la exportación, y esa es la fecha del «a hoy».
2. **El reporte de un periodo:** `ver_reporte_gastos(desde, hasta)`, con las fechas como año-mes-día. Devuelve recuentos por tarjeta y por mes.
3. **Di siempre de qué archivo y de qué fecha** es la exportación que se leyó.
4. **De qué cuenta es cada cargo:** `ver_cruce_facturas(proveedor)`.
5. **Si piden el detalle o los nombres,** usa `exportar=True`: deja el archivo en la carpeta del equipo. Da la ruta. El de pendientes trae tres hojas: el resumen por titular, los recibos ya bajados que se pueden subir y el detalle.
6. **Confirmar los emparejados:** `confirmar_cruce_facturas(huella, proveedor)`, solo cuando la persona lo pide después de ver el cruce, con la `huella` de esa vista. Se confirma solo lo que se mostró. Si algo cambió, dilo y vuelve a mostrar el cruce. Pide permiso.
7. **Rechazar una pareja:** `rechazar_pareja_factura(cargo, huella, motivo, proveedor)`. Pregunta el motivo. Esa pareja no se vuelve a proponer. Pide permiso.

## Reglas

**Qué necesita cada gasto**

| Dato | Para qué | Quién lo pone hoy | Fuente |
|---|---|---|---|
| Recibo | Respaldar el gasto | La persona lo sube, o el Project Manager lo busca en la cuenta del proveedor | [N1], [N3] — Explícito |
| Categoría | Agrupar y, más adelante, sincronizar con la contabilidad | La automatización del Project Manager, con su revisión | [N5], [N12] — Explícito |
| PO | Adjudicar el gasto a un proyecto. Hay PO internos que no son de un proyecto de venta | El Project Manager. El PO sale de la base de ventas y finanzas | [N10], [N13] — Explícito |

**Cómo se cuenta el estado del recibo**

| Lo que dice el módulo | En el reporte | Fuente |
|---|---|---|
| Espera recibo | `sin_recibo`: un cargo del banco al que le falta el recibo | [N9] — Explícito |
| Espera cargo | `espera_cargo`: un recibo registrado cuyo cargo aún no llega | [N9] — Explícito |
| Emparejado | `con_recibo` | Inferido; el significado exacto, Por confirmar (P-05, P-47) |
| Descartado | No entra en los recuentos | Inferido; Por confirmar |
| Importe distinto, o por revisar | `por_revisar`: no suma al total | Propuesto (PM-1.3) |
| Confirmado sin recibo | `confirmados_sin_recibo`: no suma al total | Propuesto (PM-1.3) |
| Diferencia aceptada | `con_recibo` | Propuesto (PM-1.3) |
| Uno que no está en esta tabla | `otros_estados`: desconocido. Avisa; no suma | Propuesto |

**Cómo se cuentan los pendientes por titular**

| Situación | Cómo se cuenta | Etiqueta |
|---|---|---|
| Un cargo que espera recibo | Un pendiente de su titular, en el mes del cargo | Explícito [R2] |
| Una persona con dos tarjetas | Una sola vez, con sus dos tarjetas | Explícito [R2] |
| Un recibo que espera su cargo | Aparte: no suma a los pendientes. Puede ser un falso pendiente | Explícito el estado [R2]; contarlo aparte, Propuesto |
| Un cargo sin titular en el archivo | Aparte, como «sin titular», separado por tarjeta. No se le adjudica a nadie | Propuesto; la guía solo dice que la partida sin tarjeta va a la cuenta principal [LLC L244]. Por confirmar |
| Un gasto descartado o que ya tiene recibo | No cuenta | Inferido; Por confirmar |
| Un pendiente cuyo recibo ya se bajó de la cuenta del proveedor | Sigue siendo pendiente hasta que se suba al módulo. Se dice que ya se puede subir | Propuesto |
| Reembolsos, pagos de la tarjeta e intereses | Se muestran en `aparte`, con su motivo. **Siguen dentro del total** hasta que el Project Manager confirme que salen (P-64). La guía los ignora [LLC L244] | Propuesto |
| Un cargo que tenía recibo y vuelve a faltar | `por_revisar`, como `reabierto`: revisar con Tecnología. No suma al total | Propuesto |
| Un pendiente con una pareja confirmada | Sigue siendo pendiente hasta que el recibo se suba al módulo | Propuesto |
| La fuente no dice si es cargo o abono | Aviso `sin_cargo_o_abono`: puede haber reembolsos contados como pendientes. Dilo | Propuesto (P-74) |

El recuento dice lo que dice el módulo. No pasa por el libro del Project Manager, que es donde hoy se descartan los falsos pendientes.

**De qué cuenta es el cargo**

| Situación | Resultado | Qué haces | Etiqueta |
|---|---|---|---|
| Una sola factura con el mismo valor y moneda, y el cargo cae el día de la factura o dentro del margen de días | `emparejado` | Decir la cuenta y el número de factura | Propuesto; parte de la regla del asistente actual [LLC L224–L258]. El margen, Por confirmar |
| Varias facturas posibles, o varios cargos iguales para una factura | `ambiguo` | Listar las candidatas. No elegir | Propuesto |
| Ninguna factura corresponde | `sin_factura` | Decir la cuenta sugerida si la hay; si no, que falta bajar otra cuenta o que el recibo llega por otra vía | Propuesto |
| Al cargo le falta el valor, la fecha o la moneda | `por_revisar` | Avisar | Propuesto |
| Es un reembolso, un pago de tarjeta o un interés | `aparte` | Decir que no se empareja con una factura | Propuesto (P-64) |
| La evidencia de una pareja confirmada cambió | `por_revisar` | Decir que cambió y pedir que la revisen otra vez | Propuesto |
| Una factura del periodo que ningún cargo pide | `sin_cargo` | Informar | Propuesto |
| La factura se leyó con OCR o no cuadra | No entra al cruce | Decir que espera revisión | Propuesto |

**De dónde salen los datos.** Cada respuesta trae su `origen`. Con `sin_fuente` no hay exportación: se dice y no se da ningún número. Con `practica`, los datos son inventados o de ensayo: se dice antes que cualquier número. Solo se confirma un cruce hecho con cargos reales.

**El falso pendiente.** El estado «sin recibo» del módulo no es del todo fiable: hay gastos que el módulo marca sin recibo y que el libro del Project Manager ya tiene con su factura [N9] — Explícito. Cómo se reconoce cada caso no está escrito: Por confirmar (P-T10-03, P-T10-04). Por eso, cuando des una lista de pendientes, di que puede traer falsos pendientes.

## Lo que nunca haces

- No asignas ni propones el PO de un gasto: solo dices cuántos no lo tienen.
- No das importes, nombres de personas ni nombres de comercios. El detalle va en el archivo exportado.
- No eliges entre dos facturas posibles.
- No escribes en el módulo de gastos ni subes recibos.
- No confirmas un cruce por tu cuenta.
- No das por bueno un reporte por tu cuenta, ni lo apruebas en el mismo pedido en que se prepara.
- Si una corrida se detuvo, no das el recuento de ese archivo por otra herramienta como si fuera bueno.

## Qué responder

- Para los pendientes por titular: cuántos cargos, de cuántos titulares, el reparto por mes y cuántos ya tienen su recibo bajado. Cada titular va por su número de fila; los nombres están en el Excel.
- Con esos números, siempre: de qué archivo y de qué fecha son, y que es lo que dice el módulo.
- Los recuentos por tarjeta y por mes, con la tarjeta por sus últimos cuatro dígitos.
- Qué se empareja ya, qué es ambiguo y qué no tiene factura.
- Si no hay exportación, que alguien debe exportar el CSV del módulo y dejarlo en la carpeta de gastos.

## Lo que falta para que esté completa

- La regla del falso pendiente (la tiene el Project Manager).
- Comparar el recuento con el reporte real del Project Manager del mismo día. El comparador ya existe (`make comparar`) y lo corre una persona; solo se ha usado con datos inventados.
- Leer el ERP en lugar de la exportación a mano. La conversión de sus páginas ya existe, sin conectar (P-73, P-74).
- Cómo se elige el PO de un gasto, y la lectura de la base de ventas y finanzas.
- La validación de la regla del cruce y de su margen de días.

## Fuentes

- La tarea del ERP en la guía del Project Manager [LLC L224–L263].
- Sesión del 2026-12-18 [N1], [N3], [N5], [N9], [N10], [N12], [N13].
- Sesión del 2026-12-21, el reporte de recibos pendientes por titular [R2].
- Expediente del informe sin recibo (tablas A a F de su modelo).
- Código: `procesos/gastos_csv.py`, `procesos/reporte_gastos.py`, `procesos/cruce_facturas.py`, `servicio/gastos.py`, `servicio/cruce.py`, `servicio/decisiones.py`, `servicio/corridas.py`, `procesos/comparar_reporte.py` y `procesos/lectura_erp.py`.
