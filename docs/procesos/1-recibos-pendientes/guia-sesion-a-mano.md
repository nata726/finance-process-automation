---
tipo: guia
estado: borrador
fecha: 2026-12-29
tarea: T10
vigencia: vigente
---

# Recibos pendientes: sesión de validación

**Para:** Natalia, que conduce, y Daniel, que resuelve los casos. **Duración prevista:** 45 minutos.

**Qué buscamos,** en este orden:
1. Comprobar con casos reales que el [modelo de hoy](2-modelo.md) es correcto.
2. Saber qué haría falta si no existieran el libro, los colores ni el asistente.

El paso a paso ya está en el [entendimiento](1-entendimiento.md#2-el-proceso-de-hoy) y no se repite. No se proponen soluciones.

| Bloque | Minutos |
|---|---|
| 1. Del reporte hacia atrás | 8 |
| 2. Casos reales | 20 |
| 3. Cuándo falta de verdad (tabla D) | 6 |
| 4. Colores y dos reglas | 6 |
| 5. Cierre | 5 |

Si falta tiempo, se recorta el bloque 1. Los bloques 2 a 5 son imprescindibles.

## Antes

- Daniel tiene a la vista un reporte ya entregado, la lista de cargos del banco y de tres a cinco casos: uno con recibo, uno sin recibo y uno excepcional.
- Natalia lleva papel, o un lienzo en blanco, para dibujar.
- Si se graba, Daniel lo acepta antes. No se anotan importes, tarjetas ni nombres de titulares.

## 1. Del reporte hacia atrás (8 min)

1. ¿Qué hace el Gerente cuando lo recibe? ¿Qué decide?
2. ¿De dónde sale cada columna? Se sigue hasta el banco, la persona que compró o el módulo.
3. ¿Qué columna podría faltar sin que nadie la eche de menos?

| Columna del reporte | Archivo o sistema de donde sale | Quién lo genera |
|---|---|---|
| | | |

## 2. Casos reales (20 min)

Daniel resuelve cada caso en voz alta, con la lista de cargos y los recibos.

1. ¿Qué abres primero? ¿Y después?
2. ¿Cómo sabes que este recibo es de este cargo? ¿Qué miras?
3. ¿Cuánta diferencia aceptas en la fecha o en el importe? ¿Por qué?
4. ¿Cuándo dices «falta» y cuándo «no estoy seguro»?

| Caso | Tipo | Qué decidió y por qué | Fila de la tabla D | ¿El modelo decía lo mismo? |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

## 3. Cuándo falta de verdad: tabla D (6 min)

Se repasan solo las filas que no salieron en los casos.

1. ¿Qué haces cuando no aparecen ni el recibo ni el cargo?
2. ¿Qué casos le pasas al equipo de TI y cómo se los pasas?
3. ¿Qué otro caso te ha pasado que no esté aquí?

## 4. Colores y dos reglas (6 min)

1. En la celda del importe, ¿qué significa el naranja? ¿Siempre lo mismo?
2. ¿Qué significa el celeste? ¿Y los que llamas «moraditos»? (PM-1.3)
3. Los naranjas, ¿cuentan como pendientes en el reporte? (D8)
4. El reporte, ¿lo envías antes o después de revisar los naranjas? (D6)

## 5. Cierre (5 min)

Natalia dibuja el flujo, Daniel lo corrige y dice si así es. Se anota la fecha y qué quedó sin resolver.

**La sesión sirvió si:**
- De tres a cinco casos quedaron resueltos y comparados con el modelo, uno de ellos excepcional.
- La regla para decir «falta» está escrita con las palabras de Daniel.
- La tabla D quedó confirmada o corregida.
- El naranja, el celeste y los «moraditos» tienen explicación.
- D6 y D8 están resueltas.
- Hay un dibujo corregido por Daniel.

## Después, por mensaje

1. ¿Cómo compruebas que el total está bien antes de enviarlo?
2. Si estás de vacaciones, ¿qué tendría que saber quien lo haga?
3. ¿Qué te haría desconfiar de un reporte que llegara solo?
4. En las próximas corridas, ¿puedes anotar cuánto tardas y cuántos naranjas revisas? Es la [línea base](2-modelo.md#11-línea-base-y-criterios-de-aceptación).
5. Lo que quede sin resolver de las [preguntas abiertas](1-entendimiento.md#7-preguntas-abiertas-de-esta-tarea).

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
