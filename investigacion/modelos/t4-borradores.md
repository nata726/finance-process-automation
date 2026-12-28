---
fecha: 2026-12-10
tipo: indice
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Borradores de T4

## Propósito y estado

**Explícito — fuente:** el [pedido](../pedidos/2026-12-10-modelo-T4-categorizacion.md) solicita los cuatro modelos del proceso actual de categorización de transacciones bancarias en el Excel.

**Inferido — hipótesis de organización:** este índice de borradores conecta el pedido, sus borradores y las referencias sin duplicar la documentación. Fuente: [protocolo de investigación](../README.md).

Los modelos contienen ahora la representación documental disponible. **Por confirmar:** reglas exactas de los MD, columnas y fórmulas completas y aceptación funcional. Son borradores para revisión, no modelos aprobados.

## Vista de trabajo

[Abrir la vista de Bases de T4](../tablero.base).

El tablero reúne pedidos pendientes, modelos agrupados por tarea e investigación por tema. Las plantillas se excluyen. Abrir una fila permite consultar sus enlaces y fuentes. El estado editorial no equivale a validación funcional.

## Modelos del proceso actual

| Modelo | Borrador |
| --- | --- |
| Proceso | [Secuencia, roles y excepciones](../modelos/t4-proceso.md) |
| Datos | [Fuentes, campos y transformaciones](../modelos/t4-datos.md) |
| Reglas | [Decisiones y cálculos](../modelos/t4-reglas.md) |
| Control | [Autonomía, verificaciones y recuperación](../modelos/t4-control.md) |

## Fuentes de trabajo

- [Pedido del modelo](../pedidos/2026-12-10-modelo-T4-categorizacion.md).
- [Metodología](../../docs/00-metodologia.md).
- [Levantamiento vigente](../../docs/02-entendimiento/IFCORE-619-levantamiento.md).
- [Nota de observación](../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md).
- [Inventario de tareas](../../docs/02-entendimiento/inventario-de-tareas.md).
- [Preguntas abiertas oficiales](../../docs/01-contexto/preguntas-abiertas.md).

Se enlazan notas documentales; no se consultan ni copian originales de fuentes/.

## Preparación para revisión

- [x] Identificar el respaldo documental disponible de cada elemento.
- [x] Etiquetar las afirmaciones: Explícito, Inferido o Por confirmar.
- [x] Completar los cuatro borradores con lo documentado y declarar sus huecos.
- [ ] Usar solo ejemplos ficticios, sin cifras ni información confidencial.
- [ ] Proponer cambios documentales en el registro existente.

Las decisiones, preguntas oficiales y bitácora permanecen en docs/. Las propuestas de cambio se registran en [pendientes para documentación](../pendientes-para-documentacion.md). No se anotan aprobaciones de negocio en la vista de Bases por deducción.

## Referencias de organización

**Explícito:** Bases permite filtros globales y por vista; Templates permite insertar contenido predefinido. Fuentes oficiales consultadas el 2026-12-10:

- [Sintaxis de Bases](https://obsidian.md/help/bases/syntax).
- [Plantillas](https://obsidian.md/help/plugins/templates).

El término expediente queda reservado a la documentación formal de docs/tareas/. Este índice no duplica decisiones, preguntas ni bitácora.
