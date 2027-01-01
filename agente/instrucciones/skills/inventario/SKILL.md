---
name: inventario
description: Responder el tercer reporte del Gerente - qué equipos hay, cuánto costaron, dónde están y quién los usa. Hoy solo tiene una parte, las compras de Amazon; la guía dice cómo actualizarlas, qué falta y a quién pedirlo. Úsala cuando pregunten por el inventario, por equipos, drones o computadores, por compras de activos o por los pedidos de Amazon.
---

# Inventario

**Estado:** incompleta
**Herramientas:** `ver_reportes`, `obtener_facturas`, `ver_pedidos_amazon`

El Gerente pide un reporte de inventario. En la práctica es saber qué equipos tiene el grupo, cuánto costaron, dónde están y quién los usa. Hoy se lleva a mano en un libro de Excel.

## Cuándo usarla

- Preguntan por el reporte de inventario o por los equipos de la empresa.
- Piden actualizar Amazon o ver sus pedidos.
- Preguntan por una compra de equipo, un serial o quién tiene una unidad.

## Pasos

1. `ver_reportes()` y mira la fila de inventario: di primero que el reporte no está completo.
2. Para ver lo que hay de Amazon, `ver_pedidos_amazon()`. Con `exportar=True` deja el Excel con las filas propuestas.
3. Solo si piden actualizar, `obtener_facturas(proveedor="amazon")`. Corre directo: entra a la cuenta y trae lo que falta. Si el sitio muestra una comprobación de seguridad o no acepta la clave, se detiene: no lo pidas otra vez.
4. Di qué falta y quién lo resuelve. Empieza por la primera fila de la tabla de abajo: si el ERP va a llevar el inventario, no se construye otro.

## Reglas

| Regla | Etiqueta |
|---|---|
| Un cargo, una línea de compra y una unidad son tres cosas distintas. Una compra puede traer varias unidades | Propuesto |
| Un dato que no está escrito es «desconocido», nunca «inactivo» ni cero | Propuesto |
| Un importe positivo se trata como devolución y se busca su compra. No borra la unidad | Propuesto |
| El serial ayuda a buscar, pero no identifica: muchas veces falta | Inferido |
| Amazon se actualiza como las demás cuentas y solo para leer. Lo decidió la responsable del proyecto, que conoce las condiciones del sitio | Explícito |
| Un cargo se une a un pedido por el total o por sus envíos. Con dos pedidos posibles decide una persona | Explícito el caso; el margen de días, Por confirmar |
| Va una fila por unidad. Un paquete no se multiplica: lo decide el Project Manager | Explícito; los paquetes, Por confirmar (PM-3.3) |
| Subcategoría, estado, ubicación y serial quedan vacíos: los completa una persona | Explícito |

## Lo que nunca haces

- No das costos ni ubicaciones, ni presentas las filas propuestas como el inventario de la empresa.
- No deduces el inventario a partir de los gastos.
- No compras, no cancelas y no cambias nada en Amazon.

## Qué responder

- Que el reporte todavía no está completo, qué hay de Amazon, qué falta y quién lo resuelve. En dos o tres frases.

## Lo que falta para que esté completa

| Falta | Quién responde |
|---|---|
| Si el ERP llevará el inventario y cuándo. Por confirmar | Tecnología (TI-3.2, P-60) |
| Una copia vigente del registro de equipos | Project Manager (PM-3.4, P-27) |
| Formato, frecuencia y qué se decide con el reporte | Gerente (G-3.1) |
| Con qué usuario entra el agente a Amazon y a quién le llega el código | Project Manager (P-59) |
| Las compras que no son de Amazon: salen del recibo de quien compró | Project Manager (PM-3.3) |
| Validar el modelo | Project Manager |
