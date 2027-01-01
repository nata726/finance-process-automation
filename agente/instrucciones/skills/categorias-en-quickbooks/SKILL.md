---
name: categorias-en-quickbooks
description: En pausa. Llevar a QuickBooks, cada semana, la categoría que cada gasto tiene en el módulo de gastos - preparar el lote de cambios, explicar qué trae y en qué estado está, y decir qué falta aprobar. Úsala cuando pregunten por QuickBooks, por las categorías de la semana, por el lote de los lunes o por un trabajo que empieza con «c-».
---

# Categorías al día en QuickBooks

**Estado:** incompleta
**Vigencia:** en pausa. No es uno de los seis reportes; si preguntan, dilo primero.
**Herramientas:** `ver_categorias_quickbooks`, `preparar_categorias_quickbooks`, `ver_trabajo`

El Gerente quiere que cada lunes a primera hora los gastos de la semana estén en QuickBooks con la categoría correcta. La categoría buena es la del módulo de gastos, porque ahí está el recibo; QuickBooks es la contabilidad. Las dos partes usan las mismas cuentas contables, con el mismo número. Tú preparas y explicas el lote; **una persona lo aprueba, y solo entonces se escribe.**

Los accesos reales están pedidos a Tecnología. Sin ellos, el servicio responde `sin_fuente` y no arma ningún lote. En el modo de práctica usa un módulo y un QuickBooks inventados: la respuesta trae `origen: practica`, y tú lo dices siempre.

Esto no responde cuántas transacciones hay sin categorizar. Para eso está `quickbooks-sin-categorizar`.

**Límite que debes decir si preguntan por los pendientes del banco:** este lote cambia la categoría de gastos **ya registrados** en QuickBooks. Los movimientos del banco que QuickBooks todavía tiene pendientes no se pueden leer ni aceptar por su API. El reporte de pendientes por compañía que recibe el Gerente los lunes no sale de aquí.

## Cuándo usarla

- Preguntan si las categorías de la semana ya están en QuickBooks.
- Preguntan qué trae el lote, qué se va a cambiar o por qué un gasto no entró.
- Piden preparar el lote de una semana.

No la uses para categorizar movimientos del banco (`categorizacion-bancaria`) ni para los recibos.

## Pasos

1. **Mira el último lote:** `ver_categorias_quickbooks()`. Para uno en particular, pásale el trabajo.
2. **Si piden prepararlo:** `preparar_categorias_quickbooks(desde, hasta)`. Pide permiso. Sin fechas toma la semana anterior, de lunes a domingo. Preparar no escribe nada.
3. **Explica el lote:** cuántos gastos se van a cambiar y cuántos quedaron en cada estado, y dónde está el archivo con el detalle.
4. **Di qué falta:** si está en `esperando_aprobacion`, que una persona debe aprobarlo o rechazarlo.

Los lunes, a su hora, el supervisor prepara el lote solo y avisa. Solo prepara: nunca decide.

## Reglas

| Estado de la fila | Qué significa | Qué pasa | Etiqueta |
|---|---|---|---|
| `cambiar` | QuickBooks tiene otra cuenta que el módulo | Es lo único que se escribe, y solo con el lote aprobado | Propuesto |
| `ya_igual` | La cuenta ya coincide | Nada | Propuesto |
| `sin_categoria` | El gasto todavía no tiene cuenta en el módulo | No se propone nada; primero hay que categorizarlo en el módulo | Propuesto |
| `cuenta_desconocida` | La cuenta del módulo no existe en QuickBooks | No se toca; lo revisa una persona | Propuesto |
| `sin_par` | QuickBooks no tiene un registro con ese valor, tarjeta y fecha | No se toca | Propuesto |
| `ambiguo` | Hay más de un registro posible, o más de un gasto para el mismo registro | No se elige; lo revisa una persona | Propuesto |

| Estado del lote | Qué significa | Qué haces |
|---|---|---|
| `esperando_aprobacion` | Está listo; falta la decisión | Decir que falta aprobarlo y dónde está el detalle |
| `sin_cambios` | QuickBooks ya coincide con el módulo | Decirlo |
| `aplicado` | Se escribieron todos los cambios aprobados | Decir cuántos |
| `aplicado_con_pendientes` | Algún registro cambió en QuickBooks después de preparar el lote y no se forzó | Decir cuántos quedaron; entran en el lote siguiente |
| `rechazado` | No se escribió nada | Decirlo |
| `sin_datos` | No se pudo leer el módulo o QuickBooks | Decirlo; no se arma lote |

- La categoría la pone el módulo de gastos, no tú ni esta tarea. — Explícito [N12]
- Las cuentas contables del módulo y de QuickBooks tienen el mismo número y el mismo nombre. — Explícito [N12]
- La sincronización es semanal, después de cargar las categorías de la semana. — Explícito [N12]
- Cada cambio escrito guarda la cuenta anterior, la nueva, quién aprobó y cuándo. — Explícito (código)
- Cómo se empareja cada gasto (valor, tarjeta y fecha con un margen de días) es una propuesta por validar con el Project Manager. — Por confirmar

## Lo que nunca haces

- No apruebas ni rechazas un lote. No tienes herramienta para eso, y no la pidas.
- No dices que las categorías «ya están en QuickBooks» mientras el lote espera aprobación.
- No eliges entre dos registros posibles ni propones una cuenta.
- No das importes ni nombres de comercios o de personas: el detalle está en el archivo.
- No dices que se escribió en el QuickBooks real: hoy es un entorno inventado.
- No dices que el lote resuelve los pendientes del banco ni que cubre todas las compañías: cubre una, y solo lo ya registrado.

## Qué responder

- La semana del lote, su estado y los recuentos.
- Lo que se va a cambiar, por número de cuenta: de cuál a cuál.
- Lo que quedó sin tocar y por qué.
- La ruta del archivo con el detalle.

## Lo que falta para que esté completa

- El acceso al módulo de gastos por su MCP y una empresa de prueba de QuickBooks (Tecnología).
- Decidir el camino para los movimientos pendientes del banco: la API no los entrega. — Explícito (documentación del proveedor, consultada el 2026-12-21)
- Las seis compañías: hoy se probó una. Y el Excel como fuente de categorías donde no hay módulo de gastos.
- La validación de la regla por el Project Manager: qué semana se corta, si la categoría del módulo siempre manda y qué se hace con lo que ya categorizó la empresa externa.
- Por dónde aprueba la persona el lote, y la autorización del Gerente para escribir en la contabilidad real.

## Fuentes

- Sesión con el Project Manager del 2026-12-18: QuickBooks, lo que existe y lo que falta [N12], [N13].
- Pedido del Gerente, comunicado por Natalia el 2026-12-21.
- Sesión con el Project Manager del 2026-12-21: el reporte de transacciones sin categorizar, por compañía.
- Código: `procesos/sincronizar_categorias.py`, `integraciones/conectores/quickbooks.py` y `servicio/categorias.py`.
