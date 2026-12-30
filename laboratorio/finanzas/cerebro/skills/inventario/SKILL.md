---
name: inventario
description: Responder el tercer reporte del Gerente - qué equipos hay, cuánto costaron, dónde están y quién los usa. Hoy no tiene fuente; la guía dice qué falta y a quién pedirlo. Úsala cuando pregunten por el inventario, por equipos, drones o computadores, o por compras de activos.
---

# Inventario

**Estado:** incompleta
**Herramientas:** `ver_reportes`

El Gerente pide un reporte de inventario. En la práctica es saber qué equipos tiene el grupo, cuánto costaron, dónde están y quién los usa. Hoy se lleva a mano en un libro de Excel.

## Cuándo usarla

- Preguntan por el reporte de inventario o por los equipos de la empresa.
- Preguntan por una compra de equipo, un serial o quién tiene una unidad.

## Pasos

1. `ver_reportes()` y mira la fila de inventario: si no tiene fuente, dilo primero.
2. Di qué falta y quién lo resuelve. Empieza por la primera fila de la tabla de abajo: si el ERP va a llevar el inventario, no se construye otro.

## Reglas

| Regla | Etiqueta |
|---|---|
| Un cargo, una línea de compra y una unidad son tres cosas distintas. Una compra puede traer varias unidades | Propuesto |
| Un dato que no está escrito es «desconocido», nunca «inactivo» ni cero | Propuesto |
| Un importe positivo se trata como devolución y se busca su compra. No borra la unidad | Propuesto |
| El serial ayuda a buscar, pero no identifica: muchas veces falta | Inferido |
| Amazon no se consulta con un robot: sus condiciones lo prohíben | Explícito |

## Lo que nunca haces

- No das cantidades, costos ni ubicaciones: hoy no hay de dónde leerlos.
- No deduces el inventario a partir de los gastos.
- No entras a Amazon ni propones entrar con un programa.

## Qué responder

- Que el reporte todavía no tiene fuente, qué falta y quién lo resuelve. En dos o tres frases.

## Lo que falta para que esté completa

| Falta | Quién responde |
|---|---|
| Si el ERP llevará el inventario y cuándo. Por confirmar | Tecnología (TI-3.2, P-60) |
| Una copia vigente del registro de equipos | Project Manager (PM-3.4, P-27) |
| Formato, frecuencia y qué se decide con el reporte | Gerente (G-3.1) |
| Una vía permitida para los pedidos de Amazon | Tecnología (P-59) |
| Validar el modelo | Project Manager |
