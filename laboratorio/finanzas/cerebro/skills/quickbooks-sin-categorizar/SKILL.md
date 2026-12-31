---
name: quickbooks-sin-categorizar
description: Responder el segundo reporte del Gerente - cuántas transacciones sin categorizar tiene cada compañía en QuickBooks, a hoy. Hoy no tiene fuente; la guía dice qué falta y a quién pedirlo. Úsala cuando pregunten por pendientes de QuickBooks, por transacciones sin categorizar o por el reporte de los lunes.
---

# QuickBooks sin categorizar

**Estado:** incompleta
**Herramientas:** `ver_reportes`, `ver_quickbooks`

El Gerente pregunta cuántas transacciones sin categorizar tiene cada compañía, a hoy. Se entrega cada lunes. Es solo un reporte: no cambia nada en QuickBooks. El lote que lleva categorías a QuickBooks es otro producto y está en pausa (`categorias-en-quickbooks`).

## Cuándo usarla

- Preguntan cuántas transacciones faltan por categorizar, en total o por compañía.
- Preguntan cómo va el reporte de los lunes de QuickBooks.
- Preguntan si la conexión con QuickBooks funciona.

## Pasos

1. `ver_reportes()` y mira la fila de QuickBooks: si no tiene fuente, dilo primero.
2. Di qué falta y quién lo resuelve, con la tabla de abajo.
3. No busques el número por otro camino: el lote de categorías no lo da.
4. Solo si preguntan por la conexión, `ver_quickbooks()`. Di primero que es la compañía de prueba del proveedor, no una de Inflight.

## Reglas

| Regla | Etiqueta |
|---|---|
| El reporte cuenta por compañía, a una fecha | Explícito |
| «Sin categorizar» puede ser la bandeja de pendientes, que es lo que se cuenta hoy, o lo ya asentado en cuentas sin categoría. Lo define el Gerente | Por confirmar (G-2.1) |
| Una cuenta con aviso de conexión no se informa como cero: se dice «sin dato» y desde cuándo | Propuesto |
| Si falta leer una cuenta, el total se rotula como parcial | Propuesto |
| La API contable no entrega la bandeja de pendientes | Explícito (P-51) |
| Lo que trae `ver_quickbooks` es de la compañía de prueba: sirve para comprobar la conexión, no para el reporte | Explícito |

## Lo que nunca haces

- No das un número del reporte: hoy no hay de dónde leerlo. Los recuentos de la compañía de prueba no lo son.
- No dices «cero» ni «al día» cuando falta la lectura.
- No usas el lote de categorías como si fuera este reporte.
- No escribes ni cambias nada en QuickBooks.

## Qué responder

- Que el reporte todavía no tiene fuente, qué falta y quién lo resuelve. En dos o tres frases.

## Lo que falta para que esté completa

| Falta | Quién responde |
|---|---|
| Qué cuenta como «sin categorizar», formato y hora | Gerente (G-2.1) |
| Una vía permitida para leer los pendientes de cada compañía | Tecnología (P-51) |
| La lectura de los cargos del módulo de gastos | Tecnología (TI-2.2) |
| Los archivos de categorías de las otras compañías | Project Manager (PM-2.2) |
| Validar el modelo | Project Manager |
