---
name: recibos-y-po-contra-el-erp
description: Revisar los gastos del módulo de gastos (el ERP) - cuáles tienen o esperan recibo, cuáles no tienen PO o categoría, y de qué cuenta del proveedor es cada cargo sin recibo. Úsala para el informe de gastos sin recibo, para el reporte de gastos de un mes o de una tarjeta, para preguntas sobre el PO de un gasto y para emparejar un cargo con su factura.
---

# Recibos faltantes y PO contra el ERP

**Estado:** parcial
**Herramientas:** `ver_reporte_gastos`, `ver_cruce_facturas`, `confirmar_cruce_facturas`, `ver_comprobantes`

El módulo de gastos es la fuente oficial: reúne los cargos del banco y lo que registra cada persona. Cada gasto necesita tres cosas: recibo, categoría y PO. Con el PO se adjudica el gasto a un proyecto, y así se sabe cuánto costó ejecutarlo. Tú cuentas qué falta y emparejas cargos con facturas; no asignas nada.

## Cuándo usarla

- Preguntan cómo van los gastos de un periodo, de una tarjeta o de un mes.
- Piden el informe de gastos sin recibo.
- Preguntan de qué cuenta del proveedor es un cargo, o qué factura le corresponde.
- Preguntan cuántos gastos no tienen PO o categoría.

No la uses para bajar facturas (`recibos-de-proveedores`) ni para categorizar movimientos del banco (`categorizacion-bancaria`).

## Pasos

1. **El reporte:** `ver_reporte_gastos(desde, hasta)`, con las fechas como año-mes-día. Devuelve recuentos por tarjeta y por mes.
2. **Di siempre de qué archivo y de qué fecha** es la exportación que se leyó.
3. **De qué cuenta es cada cargo:** `ver_cruce_facturas(proveedor)`.
4. **Si piden el detalle,** usa `exportar=True`: deja un CSV y un Excel en la carpeta del equipo. Da la ruta.
5. **Confirmar los emparejados:** `confirmar_cruce_facturas(proveedor)`, solo cuando la persona lo pide después de ver el cruce. Pide permiso.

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

**De qué cuenta es el cargo**

| Situación | Resultado | Qué haces | Etiqueta |
|---|---|---|---|
| Una sola factura con el mismo valor y moneda, y el cargo cae el día de la factura o dentro del margen de días | `emparejado` | Decir la cuenta y el número de factura | Propuesto; parte de la regla del asistente actual [LLC L224–L258]. El margen, Por confirmar |
| Varias facturas posibles, o varios cargos iguales para una factura | `ambiguo` | Listar las candidatas. No elegir | Propuesto |
| Ninguna factura corresponde | `sin_factura` | Decir la cuenta sugerida si la hay; si no, que falta bajar otra cuenta o que el recibo llega por otra vía | Propuesto |
| Al cargo le falta el valor o la fecha | `por_revisar` | Avisar | Propuesto |
| Una factura del periodo que ningún cargo pide | `sin_cargo` | Informar | Propuesto |
| La factura se leyó con OCR o no cuadra | No entra al cruce | Decir que espera revisión | Propuesto |

**El falso pendiente.** El estado «sin recibo» del módulo no es del todo fiable: hay gastos que el módulo marca sin recibo y que el libro del Project Manager ya tiene con su factura [N9] — Explícito. Cómo se reconoce cada caso no está escrito: Por confirmar (P-T10-03, P-T10-04). Por eso, cuando des una lista de pendientes, di que puede traer falsos pendientes.

## Lo que nunca haces

- No asignas ni propones el PO de un gasto: solo dices cuántos no lo tienen.
- No das importes, nombres de personas ni nombres de comercios. El detalle va en el archivo exportado.
- No eliges entre dos facturas posibles.
- No escribes en el módulo de gastos ni subes recibos.
- No confirmas un cruce por tu cuenta.

## Qué responder

- Los recuentos por tarjeta y por mes, con la tarjeta por sus últimos cuatro dígitos.
- Qué se empareja ya, qué es ambiguo y qué no tiene factura.
- Si no hay exportación, que alguien debe exportar el CSV del módulo y dejarlo en la carpeta de gastos.

## Lo que falta para que esté completa

- La regla del falso pendiente (la tiene el Project Manager).
- Leer el módulo por API en lugar de la exportación a mano (Tecnología).
- Cómo se elige el PO de un gasto, y la lectura de la base de ventas y finanzas.
- La validación de la regla del cruce y de su margen de días.

## Fuentes

- La tarea del ERP en la guía del Project Manager [LLC L224–L263].
- Sesión del 2026-12-18 [N1], [N3], [N5], [N9], [N10], [N12], [N13].
- Expediente del informe sin recibo (tablas A a F de su modelo).
- Código: `procesos/gastos_csv.py`, `procesos/reporte_gastos.py`, `procesos/cruce_facturas.py`, `servicio/gastos.py` y `servicio/cruce.py`.
