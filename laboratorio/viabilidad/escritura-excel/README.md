---
tipo: laboratorio
estado: sin ejecutar sobre el libro de la prueba
fecha: 2026-12-15
vigencia: respaldo
---

# Prueba: escritura en el Excel

**Estado:** sin ejecutar sobre el libro de la prueba · **Fecha:** 2026-12-15

## Qué comprueba

Si un libro hecho en Excel, con fórmulas, formato condicional, validaciones, comentarios y filas ocultas, sobrevive a cada método de escritura. La operación es la misma en todos: insertar filas nuevas debajo del encabezado de una hoja, desplazando las que ya están.

**Criterio:** solo cambian las partes esperadas del archivo, y los recuentos son iguales antes y después.

**Métodos que se comparan:**

| Método | Qué hace |
|---|---|
| Biblioteca, sin cambiar nada | Abre el libro con `openpyxl` y lo vuelve a guardar |
| Biblioteca, con filas nuevas | Abre el libro, inserta las filas y lo guarda completo |
| Edición localizada, con filas nuevas | Cambia solo las partes del archivo que dependen de las filas de esa hoja y copia el resto tal cual |

## Por qué el libro tiene que hacerse en Excel

Un libro generado con una biblioteca solo trae lo que esa biblioteca sabe escribir, así que al abrirlo y guardarlo con ella no pierde nada: daría un resultado favorable falso.

La prueba de aceptación mira dos cosas antes de dar un resultado por bueno:

- que las propiedades del libro nombren a Excel como el programa que lo escribió. Es un indicio y no una garantía, porque esas propiedades se pueden escribir a mano;
- que la hoja en la que se insertan las filas traiga lo que pide la prueba, y que ninguna comprobación quede sin nada que mirar.

## Estado y resultado

- **Prueba sobre el libro ficticio:** sin ejecutar. Falta el libro, y por eso se saltan las nueve pruebas de aceptación.
- **Herramientas:** escritas, con 130 comprobaciones propias que pasan. Esas comprobaciones usan un paquete mínimo escrito a mano: prueban que las herramientas hacen lo que dicen, y no son evidencia de la prueba.
- **Sin verificar:** que Excel abra el resultado sin aviso de reparación y recalcule. Esa parte se hace a mano (paso 4). Ningún resultado de esta carpeta se ha abierto en Excel.
- **Por confirmar con el libro:** cómo guarda Excel la barra de datos y la lista de validación que vive en otra hoja. Las herramientas siguen la forma que se conoce del formato; el libro dirá si es esa.

### Lo que cambió con la revisión

Una revisión independiente de la primera versión, del 2026-12-15, encontró tres fallos que se corrigieron antes de usar las herramientas:

- **El comparador daba por bueno un libro dañado.** Miraba qué partes cambiaban, pero no qué cambiaba dentro de ellas. Ahora deshace la inserción en cada parte editada y la compara con la original (comprobación 3).
- **Una comprobación sin nada que mirar contaba como pasada.** Ahora dice «No aplica».
- **La edición localizada escribía en casos que no sabía manejar.** Tenía una lista de lo que rechazaba. Ahora tiene una lista de lo que admite y se niega ante todo lo demás.

### Corrida preliminar

Para tener un primer dato sobre un archivo escrito por Excel se usó el libro de muestra público [Financial Sample](https://go.microsoft.com/fwlink/?LinkID=521962) de Microsoft: una hoja con una tabla de 700 filas, sin fórmulas, formato condicional, validaciones, comentarios, filas ocultas ni filtro. **No trae nada de lo que pide la prueba,** así que no la reemplaza. El libro no está en el repositorio.

| Método | Partes iguales | Cambiadas | Perdidas o renombradas | Qué pasó |
|---|---|---|---|---|
| Biblioteca, sin cambiar nada | 1 de 26 | 11 | 14 | Desaparecen las ocho partes de XML personalizado, con sus cuatro archivos de relaciones, y los ajustes de impresora. La tabla de textos desaparece porque la biblioteca pasa los textos a la hoja. Los formatos de celda pasan de 10 a 13. En 126 celdas el número guardado cambia más allá de la decimoquinta cifra significativa |
| Biblioteca, con filas nuevas | 1 de 26 | 11 | 14 | Lo mismo |
| Edición localizada | — | — | — | Se negó a escribir: la hoja tiene una tabla y la sonda no sabe desplazarla |

En este libro, cuatro de las once comprobaciones no aplican a ningún método, porque no hay filas ocultas, comentarios, reglas ni fórmulas en otras hojas que mirar. Al método que no inserta filas tampoco le aplican las dos que miran las filas nuevas y el recálculo.

Sobre una variante de desarrollo del mismo libro, sin la tabla, la edición localizada dejó iguales 23 de 25 partes y cambió las 2 esperadas. Pasó siete comprobaciones y las otras cuatro no aplican. Esa variante se modificó a mano, así que tampoco es evidencia: solo dice que la sonda puede leer y escribir el XML de una hoja sencilla guardada por Excel.

## Paso 1. Crear el libro ficticio en Excel

Lo crea una persona, a mano, en Excel. Todos los datos son inventados. Toma unos quince minutos.

**Hoja «Movimientos»,** como rango normal. No se usa «Dar formato como tabla» en esta hoja.

1. En la fila 1, los encabezados: Fecha, Descripción, Importe, Categoría, Cuenta y Nota.
2. En las filas 2 a 21, veinte movimientos inventados. Solo valores, sin fórmulas.
3. Activar el filtro en los encabezados, sin filtrar ni ordenar nada.
4. Formato condicional sobre `A2:F21` con la fórmula `=$D2=""` y un relleno de color.
5. Formato condicional de barra de datos sobre `C2:C21`.
6. Validación de datos de tipo lista en `D2:D21`, con origen `=Catálogo!$A$2:$A$6`.
7. Una nota en una celda de datos y un comentario en otra.
8. Ocultar dos filas de datos, con «Ocultar fila».

**Hoja «Catálogo»:** en `A1`, «Categoría»; en `A2:A6`, cinco categorías inventadas. Esta hoja sí puede tener formato de tabla.

**Hoja «Resumen»:**

1. Una suma de toda la columna: `=SUMA(Movimientos!C:C)`.
2. Una suma por categoría: `=SUMAR.SI(Movimientos!D:D;A4;Movimientos!C:C)`, con la categoría en `A4`.
3. Una fórmula de matriz dinámica: `=FILTRAR(Movimientos!B:B;Movimientos!C:C>0)`.
4. Un gráfico hecho con datos de esta misma hoja, y un cuadro de texto.

En Excel en inglés las funciones son `SUM`, `SUMIF` y `FILTER`, y el separador es la coma.

**Condición:** las fórmulas y el gráfico de las otras hojas leen «Movimientos» por columnas completas, como `C:C`, y nunca por filas concretas, como `C2:C21`. Si algo apunta a filas concretas, la edición localizada se niega a escribir.

**En «Movimientos» no se pone:** tablas, imágenes, botones, celdas combinadas debajo del encabezado, saltos de página, protección ni un orden guardado. Con cualquiera de ellos la edición localizada se niega a escribir. Ese rechazo también es un resultado, pero no deja medir lo demás.

Guardar como libro de Excel, con el nombre `libro-ficticio.xlsx`, en `laboratorio/viabilidad/escritura-excel/insumos/`. Esa carpeta no se versiona.

**El libro lleva datos de quien lo crea:** el nombre de la persona como autora del archivo y de los comentarios, y la ruta de la carpeta en la que se guardó. Los libros resultantes los heredan. Por eso ni el libro ni las salidas se versionan ni se comparten; del resultado solo sale el informe, que no los copia.

## Paso 2. Ejecutar la prueba de aceptación

```bash
cd laboratorio/viabilidad
uv run pytest escritura-excel -v
```

Si el libro está en otra carpeta o la hoja tiene otro nombre:

```bash
LIBRO_FICTICIO=/ruta/al/libro.xlsx HOJA_FICTICIA=Movimientos uv run pytest escritura-excel -v
```

## Paso 3. Generar el informe

```bash
uv run python escritura-excel/comparar.py escritura-excel/insumos/libro-ficticio.xlsx --hoja Movimientos
```

Deja los tres libros resultantes en `escritura-excel/salidas/` y escribe el informe en pantalla.

El informe trae recuentos, nombres de partes, de hojas y de nombres definidos, posiciones dentro de cada parte y los avisos de la biblioteca. No copia el valor de ninguna celda.

## Paso 4. Abrir el resultado en Excel

Abrir `salidas/edicion-localizada.xlsx` y revisar:

1. que abre sin aviso de reparación;
2. que las tres filas nuevas están debajo del encabezado y tienen el formato de las demás;
3. que la suma del resumen las incluye;
4. que las filas ocultas siguen siendo las mismas filas de datos;
5. que la nota y el comentario siguen en su celda;
6. que la lista de categorías y el formato condicional funcionan en las filas nuevas.

Abrir también `salidas/biblioteca-con-filas.xlsx` y anotar qué cambió a la vista.

## Las once comprobaciones

1. No se pierde ninguna parte.
2. Solo cambian las partes esperadas: la hoja, el libro y los comentarios de esa hoja.
3. En las partes editadas solo cambia lo que explica la inserción.
4. Los recuentos son iguales antes y después.
5. Las filas nuevas son las aprobadas.
6. Las filas existentes conservan su contenido y su orden.
7. Las filas ocultas siguen siendo las mismas filas de datos.
8. Los comentarios siguen en su celda.
9. El autofiltro, el formato condicional y las validaciones cubren las filas nuevas.
10. Las fórmulas de las otras hojas no cambian.
11. El recálculo al abrir queda activo.

**Cómo se leen:**

- Cada una da «Pasa», «No pasa» o «No aplica». «No aplica» significa que el libro no trae lo que esa comprobación mira, y no cuenta a favor.
- La comprobación 3 quita las filas nuevas del resultado, devuelve cada fila, cada rango, cada comentario y cada ancla a su lugar, y compara lo que queda con el original, elemento por elemento. Su código es distinto del que escribe.
- Los recuentos se hacen sobre el XML de cada parte, sin pasar por la biblioteca que se compara.
- Dos números cuentan como el mismo valor si coinciden a quince cifras significativas, que es la precisión numérica que documenta Excel. Lo que cambia más allá se informa aparte, como observación.
- **La biblioteca no puede cumplir el criterio parte por parte,** porque guarda el libro completo y cambia casi todas las partes. En su caso, el daño se lee en los recuentos, en las partes que desaparecen sin equivalente y en las comprobaciones de contenido.

## Qué hace y qué no hace la edición localizada de esta sonda

**Hace:**

- inserta las filas debajo del encabezado y renumera las existentes;
- copia el formato de la primera fila de datos visible;
- escribe textos y números; los textos van dentro de la hoja, sin tocar la tabla de textos del libro;
- amplía la dimensión, el autofiltro, el formato condicional y las validaciones, también los que van como extensiones;
- mueve las notas, sus anclas y los comentarios con su celda;
- activa el recálculo al abrir.

**Solo escribe si conoce todo lo que hay en la hoja.** Admite los datos, las columnas, las propiedades de la hoja, la vista, el filtro, el formato condicional, las validaciones, la configuración de página con sus márgenes, encabezado y pie, y las notas. Ante cualquier otro elemento se niega y no crea ningún archivo. También se niega si:

- la hoja tiene alguna fórmula, una tabla, un dibujo, o celdas combinadas o hipervínculos debajo del encabezado;
- una regla o una validación no empieza en la primera fila de datos, o su fórmula apunta a una fila fija;
- otra hoja, un nombre definido, un gráfico o cualquier otra parte del libro apunta a filas concretas de la hoja, o hay una referencia que abarca varias hojas;
- hay un objeto anclado que no es una nota, o las notas no coinciden con sus comentarios;
- la hoja no tiene filas de datos, o no caben más filas;
- el valor que se le pide escribir no es un texto ni un número;
- el archivo de destino es el propio libro original.

**Lo que no ajusta,** y hay que saberlo:

- **La selección y los paneles inmovilizados** quedan donde estaban. El encabezado sigue inmovilizado; el cursor queda en otra fila de datos.
- **Un filtro que esté aplicado no se vuelve a aplicar:** las filas nuevas quedan a la vista aunque no cumplan el filtro.
- **Las fórmulas que llegan a una fila por su posición o por un texto,** como las que usan `INDIRECTO`, `DESREF` o `INDICE` con un número. Excel tampoco las ajusta cuando se insertan filas.

**No hace:** no colorea las filas nuevas, no quita la cadena de cálculo y no escribe fórmulas, fechas ni valores lógicos. Tampoco es el método que se usa hoy en el proceso: es una sonda que sigue la misma idea, para medir si la idea se sostiene.

## Archivos

| Archivo | Qué es |
|---|---|
| `inventario.py` | Huella de cada parte, recuentos y lectura de una hoja |
| `escritores.py` | Los métodos de escritura |
| `deshacer.py` | Deshace la inserción en las partes editadas, para la comprobación 3 |
| `comparar.py` | Las once comprobaciones y el informe |
| `paquete_minimo.py` | Paquete mínimo escrito a mano, para probar las herramientas |
| `test_*.py` | 130 comprobaciones de las herramientas y 9 de aceptación |
