---
tipo: guia
estado: borrador
fecha: 2026-12-29
tarea: T10
vigencia: vigente
---

# Recibos pendientes: sesión para hacerlo a mano

**Para:** Natalia, que conduce, y Daniel, que lo hace. **Duración prevista:** 45 minutos.

**Qué buscamos:** saber cómo saldría el reporte **sin el libro, sin los colores y sin el asistente**. El paso a paso de hoy ya está en el [entendimiento](1-entendimiento.md#2-el-proceso-de-hoy) y no se repite. Durante la sesión no se proponen soluciones.

## Antes

- Daniel elige un reporte ya entregado y lo abre en su pantalla.
- Natalia lleva papel, o un lienzo en blanco, para dibujar.
- Si se graba, Daniel lo acepta antes. No se anotan importes, tarjetas ni nombres de titulares.

## 1. Del reporte hacia atrás (15 min)

Empezar por el reporte y preguntar por cada columna hasta llegar a un origen que nadie más genera: el banco, la persona que compró o el módulo.

1. ¿Qué hace el Gerente cuando lo recibe? ¿Qué decide?
2. ¿De dónde sale esta columna? ¿Y ese archivo, quién lo generó y con qué?
3. ¿Qué columna podría faltar sin que nadie la eche de menos?
4. ¿Alguna depende de la hoja de proyectos? ¿Cuál es esa hoja y qué más depende de ella?

| Columna del reporte | Archivo o sistema de donde sale | Quién lo genera | Origen |
|---|---|---|---|
| | | | |

## 2. Validar con casos reales (20 min) ★ Imprescindible

Tomar de tres a cinco casos del reporte que Daniel tenga a la vista, uno que haya sido excepcional (un naranja, un celeste, un caso para el equipo de TI). Daniel los resuelve paso a paso.

1. Si empezaras de cero, ¿qué abrirías primero? ¿Y después?
2. ¿Cómo sabes que este recibo es de este cargo? ¿Qué miras: importe, fecha, comercio, tarjeta?
3. ¿Cuánta diferencia aceptas en la fecha o en el importe? ¿Por qué?
4. ¿Cuándo dices «falta» y cuándo «no estoy seguro»? ¿El Gerente debe ver los dudosos?
5. ¿Cómo compruebas que el total está bien antes de enviarlo?

**Para cada caso, anotar** (sin importes ni nombres):
- Qué regla de la tabla D se aplicó y si el resultado que predice el modelo coincide.
- Qué color de la tabla G quedó y si es el esperado.
- Si la fecha del banco y la del módulo coinciden.

## 3. Completar la tabla D ★ Imprescindible

Repasar las filas de la tabla D con Daniel: cada una es un caso posible de «¿el pendiente es real?». Solo él sabe qué hace con cada uno.

1. ¿Falta algún caso? (El modelo tiene ocho, más «Otros».)
2. Las filas 5 y 6 (falso emparejado y recibo de otro importe) se las pasan al equipo de TI: ¿es así?
3. La fila 7 (ni recibo ni cargo): ¿cómo lo resuelve?

## 4. Confirmar la tabla G y los colores ★ Imprescindible

Repasar los colores de la tabla G. Tres preguntas concretas:

1. El naranja de la celda del importe: ¿es siempre «revisar con Tecnología», o tiene otros significados? (pedido PM-1.3)
2. El celeste: ¿es un amarillo que fue sobrescrito por la categorización? (hipótesis de la tabla G)
3. Los «moraditos»: ¿qué significan y cuándo aparecen? (pedido PM-1.3)

## 5. Dos preguntas de reglas ★ Imprescindible

1. Los naranjas, ¿cuentan como pendientes en el reporte o se quedan aparte? (D8)
2. El reporte, ¿se rehace después de la revisión de los naranjas, o se envía antes? (D6)

## 6. Lo que se espera y no se ha dicho (5 min) — puede ir después por mensaje

1. Si mañana llegara solo, ¿qué más te gustaría que hiciera?
2. ¿Qué te haría desconfiar de él?
3. Si estás de vacaciones, ¿qué tendría que saber quien lo haga?

## 7. Cierre (5 min)

Natalia dibuja el flujo con cajas y flechas, Daniel lo corrige y dice si así es. Se anota la fecha y qué quedó sin resolver.

**La sesión sirvió si:**
- Hay un dibujo corregido por Daniel.
- Cada columna tiene su origen.
- La regla para decir «falta» está escrita con sus palabras.
- La tabla D tiene al menos una fila nueva o una confirmación por cada fila existente.
- Los tres colores de la tabla G (naranja, celeste, moraditos) tienen explicación.
- D6 y D8 están resueltas.

**Lo que puede ir después por mensaje** (marcado arriba): el bloque 6 completo, y cualquier pregunta del [entendimiento](1-entendimiento.md#7-preguntas-abiertas-de-esta-tarea) que quede sin resolver en la sesión.

## El dibujo de partida

Es una suposición para corregir con Daniel, no un resultado. — Inferido

```mermaid
flowchart LR
    cargos["Lista de cargos del banco"] --> cruce{"¿Este cargo tiene recibo?"}
    recibos["Recibos que entrega cada titular"] --> cruce
    cruce -->|"Sí"| listo["Se descarta"]
    cruce -->|"No"| falta["Se anota como faltante"]
    cruce -->|"No es seguro"| duda["Se pregunta al titular"]
    falta --> cuenta["Contar por titular"]
    cuenta --> reporte["Reporte para el Gerente"]
```

## Después

- Comparar el dibujo con el [modelo actual](2-modelo.md). Lo que solo existe por el libro, los colores o el asistente se marca como candidato a desaparecer.
- Pasar las respuestas al entendimiento y registrar la sesión en la [bitácora](../../00-bitacora.md).
