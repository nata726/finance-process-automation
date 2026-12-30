---
tipo: laboratorio
estado: borrador
fecha: 2026-12-15
vigencia: respaldo
---

# Pruebas de viabilidad

**Estado:** borrador · **Fecha:** 2026-12-15 · **Ticket:** IFCORE-619

Dos pruebas con datos ficticios para el criterio 8, «prueba mínima», de los [criterios de viabilidad](../../docs/04-automatizacion/criterios-de-viabilidad.md). Comprueban dos riesgos técnicos que señala el [dictamen de viabilidad de la propuesta por proceso](../../docs/archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md). No construyen ningún producto: nada de esta carpeta está pensado para operar.

## Resultado

| Prueba | Qué comprueba | Estado | Resultado |
|---|---|---|---|
| [Pausa y reanudación](pausa-y-reanudacion/README.md) | Pausar un lote para que una persona lo apruebe, cortar el proceso y retomarlo sin perder ni duplicar filas | Ejecutada | Pasa, con los límites que indica su nota: 24 de 24 comprobaciones, en dos corridas iguales |
| [Escritura en el Excel](escritura-excel/README.md) | Si un libro hecho en Excel sobrevive a cada método de escritura | Sin ejecutar sobre el libro de la prueba | Sin resultado todavía. Falta el libro ficticio, que tiene que crearse a mano en Excel. Las herramientas están escritas y pasan sus 130 comprobaciones propias, que no son evidencia de la prueba. Hay una corrida preliminar sobre un libro de muestra público que no trae lo que pide la prueba |

**Revisión independiente.** El 2026-12-15 una revisión independiente de la primera versión encontró tres fallos graves: el comparador de la escritura daba por bueno un libro dañado, la edición localizada escribía en casos que no sabía manejar, y en la pausa un rechazo podía terminar en una escritura si antes había fallado un paso. Los tres se corrigieron, cada uno con una comprobación que primero fallaba. Los resultados de esta página son posteriores a esas correcciones; el detalle está en la nota de cada prueba.

## Límites comunes

- **Datos:** todo es ficticio. No hay datos, cuentas ni archivos de la empresa.
- **Servicios externos:** no se usa ningún modelo de lenguaje ni se envían trazas. Las pruebas desactivan el envío de trazas de las bibliotecas.
- **Aprobación:** es simulada. La prueba comprueba la mecánica, no que una persona revise de verdad.
- **Alcance:** un resultado favorable aquí dice que el riesgo técnico se puede controlar con datos ficticios. No valida el modelo de ninguna tarea ni decide ningún diseño.
- **Excel:** ningún archivo resultante se ha abierto en Excel. Esa comprobación es manual y está pendiente.

## Cómo ejecutarlas

Requiere `uv` y Python 3.12 o posterior.

```bash
cd laboratorio/viabilidad
uv sync
uv run pytest
```

Sin el libro ficticio, las nueve pruebas de aceptación de la escritura se saltan y el resumen lo dice: 154 comprobaciones pasan y 9 se saltan.

## Versiones

Las de `laboratorio/facturas/uv.lock` para la orquestación: `langgraph` 1.3.1, `langgraph-checkpoint` 4.3.2, `langgraph-checkpoint-sqlite` 3.1.3 y `langchain-core` 1.9.3. Para el Excel: `openpyxl` 3.1.5 y `lxml` 6.2.1. Las corridas del 2026-12-15 usaron Python 3.13.9 y `pytest` 9.2.0.
