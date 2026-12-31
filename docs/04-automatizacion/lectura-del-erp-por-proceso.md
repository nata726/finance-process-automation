---
tipo: analisis
fecha: "2026-12-30"
estado: borrador
vigencia: vigente
---

# Paso a paso de los cuatro primeros procesos y qué se puede leer del ERP

**Estado:** borrador · **Validación:** pendiente del Project Manager y del equipo de TI

Recorre el diagrama de cada proceso caja por caja y dice, en cada una, si el dato se puede leer del ERP. Sale de los diagramas del modelo actual, del expediente de cada proceso y de la descripción de las lecturas que ofrece el ERP. No se consultó ningún dato.

- **«Se puede leer» es una hipótesis:** la descripción de la lectura incluye el dato. Una lectura de prueba posterior mostró que varios campos llegan vacíos en desarrollo: [qué llena la lectura del ERP](plataforma-de-datos/1-modelo-de-datos.md#qué-llena-la-lectura-del-erp). — Por confirmar en operación
- La fuente de cada paso, con su minuto y su etiqueta, está en el expediente del proceso.
- Las condiciones de la conexión están en la [revisión de viabilidad](viabilidad/2026-12-30-lectura-de-gastos-del-erp.md).

**Cómo leerlo.** ▢ es un paso, ¿? una decisión y ○ un inicio, un fin o una vuelta. El número antes del punto es el proceso; el de después, la posición de la caja en el diagrama. «En parte» quiere decir que el ERP tiene un lado del dato y el otro vive en un archivo o en otro sistema. «El 21» es la sesión del 21 de diciembre de 2026, donde el Project Manager mostró los cuatro reportes.

## Resumen

| Proceso | Cajas | Se puede leer | Con un ajuste | En parte | No está ahí | Lo hace una persona |
|---|---|---|---|---|---|---|
| [Recibos pendientes por titular](../procesos/1-recibos-pendientes/README.md) | 22 | 0 | 2 | 3 | 7 | 10 |
| [Transacciones sin categorizar en QuickBooks](../procesos/2-quickbooks-sin-categorizar/README.md) | 24 | 1 | 1 | 0 | 11 | 11 |
| [Inventario de equipos](../procesos/3-inventario/README.md) | 18 | 0 | 2 | 1 | 7 | 8 |
| [Puntos de fidelidad](../procesos/4-puntos-de-fidelidad/README.md) | 14 | 0 | 3 | 0 | 4 | 7 |

## Lo que muestran los cuatro juntos

1. **El ERP ayuda sobre todo en recibos,** donde tiene el dato central: qué gasto tiene recibo y de quién es. En la tabla sale «en parte» porque hoy ese dato se compara con el libro de Excel.
2. **En los otros tres da una parte:** la categoría de los gastos de la compañía principal, las compras de equipo con tarjeta y los cargos de viaje.
3. **Hay datos que viven en otro sitio:** las pendientes en QuickBooks, las facturas en Amazon Business y los puntos en la aerolínea.
4. **La misma lista de gastos sirve a los cuatro.** Ajustarla una vez ayuda a todos.
5. **Los libros de Excel guardan la memoria del proceso** en colores, marcas y notas. Eso no está en el ERP.

## Ajustes que se piden a la lista de gastos

| Ajuste | Procesos |
|---|---|
| Filtrar por fechas | 1, 2, 3 y 4 |
| Estado del cargo en el banco | 1, 2, 3 y 4 |
| Permiso de solo lectura que no dependa de la sesión de una persona | 1, 2, 3 y 4 |
| Buscar por comercio | 1, 2, 3 y 4 |
| Fecha y archivo del recibo, y notas del gasto | 1, 3 y 4 |
| Descripción original del banco, si el ERP la guarda | 2 y 4 |
| Categoría con su código contable | 2 y 3 |
| Lista completa del inventario, con sus datos de compra (después) | 3 |

## Lo que debe confirmar el Project Manager

- [ ] **Recibos:** qué hace con un importe en naranja que no logra resolver, y si actualiza el reporte después de revisar.
- [ ] **QuickBooks:** cuándo va al reporte un aviso de conexión, y de dónde sale la categoría de Grupo Somos.
- [ ] **Inventario:** cómo sigue una compra que no es de Amazon, y qué significa cada marca de registro.
- [ ] **Puntos:** qué significa «Exp», qué tiquetes se descartan y si el ingreso es uno solo para todos.

## 1. Recibos pendientes por titular

Se saca del módulo de gastos la lista de todo lo gastado, un asistente la compara con el libro y pinta colores, el Project Manager revisa lo dudoso y envía al Gerente lo que sigue sin recibo.

| Caja | Quién o dónde | Qué pasa | Sigue en | ¿Se lee del ERP? |
|---|---|---|---|---|
| 1.01 ○ | Gerente | El Gerente pide en un correo cuántos recibos faltan por titular de tarjeta. | 1.02 | No está ahí |
| 1.02 ▢ | Asistente del Project Manager | Horas antes, en otra tarea, el asistente llevó al libro los cargos del banco y les puso categoría. Si eso no se hizo, faltan cargos por comparar. | 1.03 | No está ahí |
| 1.03 ▢ | Módulo de gastos (ERP) | El Project Manager entra al módulo de gastos, elige Inflight LLC, deja todo sin filtrar y baja el archivo completo. | 1.04 | Con un ajuste |
| 1.04 ▢ | Libro de gastos en Drive | Pasa el archivo de Descargas a la carpeta de Drive y cierra los Excel. Si quedan abiertos, el asistente no puede guardar. | 1.05 | Lo hace una persona |
| 1.05 ▢ | Asistente del Project Manager | Pide la comparación. El asistente lee el archivo y busca cada gasto en el libro: mismo importe, misma tarjeta y hasta 3 días de diferencia. | 1.07 | En parte |
| 1.07 ¿? | Asistente del Project Manager | ¿La orden de compra (PO) del libro es distinta de la del ERP? Si es distinta, el asistente se detiene y pregunta. Si no, sigue. Si el libro no tenía ninguna, la copia sin preguntar. | Sí: 1.06; No: 1.08 | En parte |
| 1.06 ▢ | Project Manager | El Project Manager escoge: reemplazar, dejar la que estaba, dejarla con una nota u otra cosa. El 21 reemplazó. | 1.08 | Lo hace una persona |
| 1.08 ▢ | Asistente del Project Manager | El asistente pinta cada importe y arma el reporte. Rosado: sin recibo. Verde: con recibo. Naranja: ya estaba verde y el ERP volvió a darlo por faltante. También escribe la lista para Tecnología. | 1.09 | En parte |
| 1.09 ▢ | Libro de gastos en Drive | Quedan el libro pintado, el reporte con fecha y una nota de lo que cambió. **Al reporte solo entra lo rosado.** | 1.10; 1.11 | No está ahí |
| 1.11 ▢ | Tecnología | Tecnología debería recibir la lista de casos raros. No se vio quién la envía ni por dónde. | No sigue | Lo hace una persona |
| 1.10 ▢ | Project Manager | El Project Manager lee la nota y abre el libro para ver qué cambió. | 1.12 | Lo hace una persona |
| 1.12 ¿? | Project Manager | ¿Queda un importe en naranja sin revisar? Si queda, lo revisa en el ERP. Si no, pasa a mirar si algo cambió. | Sí: 1.13; No: 1.19 | No está ahí |
| 1.13 ▢ | Módulo de gastos (ERP) | Busca en el módulo las dos mitades del gasto: el recibo que espera un cargo y el cargo que espera un recibo. | 1.14 | Con un ajuste |
| 1.14 ¿? | Módulo de gastos (ERP) | ¿Son el mismo gasto? Compara importe, tarjeta y fecha. Si lo son, el recibo sí estaba y el ERP no supo unirlo. | Sí: 1.15; No: 1.17 | Lo hace una persona |
| 1.15 ▢ | Libro de gastos en Drive | Si es el mismo, vuelve a pintar el importe de verde, a mano. El ERP no se entera: mañana puede volver a salir naranja. | 1.16 | No está ahí |
| 1.16 ▢ | Tecnología | Le avisa a Tecnología que el ERP dio por faltante un recibo que sí está. | 1.18 | Lo hace una persona |
| 1.17 ▢ | Libro de gastos en Drive | Si no es el mismo, se queda en naranja y **no entra al reporte**. Esta rama no se vio: hay que preguntarla. | 1.18 | No está ahí |
| 1.18 ○ | Libro de gastos en Drive | Vuelve a la pregunta 1.12 hasta que no quede ningún naranja. | Vuelve, como dice el texto | Lo hace una persona |
| 1.19 ¿? | Project Manager | ¿Cambió algo en la revisión? Si cambió, pide actualizar el reporte. Si no, envía el que ya existe. | Sí: 1.20; No: 1.21 | Lo hace una persona |
| 1.20 ▢ | Asistente del Project Manager | El asistente actualiza el reporte del día y conserva las notas escritas a mano. El 21 se vio el pedido escrito, no el resultado. | 1.21 | No está ahí |
| 1.21 ▢ | Project Manager | El Project Manager revisa el reporte por titular y por mes, y lo envía. | 1.22 | Lo hace una persona |
| 1.22 ○ | Gerente | El Gerente recibe los recibos que faltan, por titular. | Fin | Lo hace una persona |

**Lo que el diagrama y lo observado no comparten:**

- El diagrama arma el reporte **antes** de revisar los naranjas, y así ocurrió. El PDF da por hecho que después se actualiza; eso no se vio.
- El bucle de los naranjas se dedujo de **un solo caso**. Falta que el Project Manager lo confirme.
- El asistente acepta 3 días de diferencia y el ERP solo 2. Por eso no coinciden.
- El PDF no trae la pregunta sobre la orden de compra con sus cuatro salidas, ni la rama en que el naranja se queda sin resolver.

## 2. Transacciones sin categorizar en QuickBooks

El Project Manager entra a QuickBooks, recorre compañía por compañía y cuenta por cuenta, anota cuántas transacciones faltan por categorizar y busca en otra fuente qué categoría les toca.

| Caja | Quién o dónde | Qué pasa | Sigue en | ¿Se lee del ERP? |
|---|---|---|---|---|
| 2.01 ○ | Gerente | El Gerente pide el reporte. Se hace cada lunes. | 2.02 | No está ahí |
| 2.02 ▢ | QuickBooks Online | Entra a QuickBooks con una sola cuenta que ve todas las compañías. | 2.03 | No está ahí |
| 2.03 ▢ | QuickBooks Online | Elige una compañía. Son seis y no hay un orden escrito. | 2.04 | No está ahí |
| 2.04 ▢ | QuickBooks Online | Abre las transacciones del banco y mira si arriba hay avisos de conexión. | 2.05 | No está ahí |
| 2.05 ¿? | Project Manager | ¿Hay aviso 324 o 105? Significa que el banco dejó de enviar datos, así que un cero puede ser falso. El 21 lo tenían cinco de las seis. | Sí: 2.06; No: 2.07 | Lo hace una persona |
| 2.06 ▢ | Excel del reporte | Si hay aviso, escribe «desconectada desde» con la última fecha, para que el Gerente la reconecte. Igual sigue con las cuentas. | 2.07 | Lo hace una persona |
| 2.07 ▢ | QuickBooks Online | Abre la lista de cuentas de la compañía y entra a una, en la pestaña de pendientes. | 2.08 | No está ahí |
| 2.08 ¿? | Project Manager | ¿Hay pendientes? Las cuenta por mes, a mano. | No: 2.09; Sí: 2.11 | No está ahí |
| 2.09 ▢ | Excel del reporte | Si no hay, a veces escribe «clear» y a veces no escribe nada. | 2.10 | Lo hace una persona |
| 2.10 ○ | Excel 36PP | En esa cuenta no hay categoría que buscar: salta a la pregunta 2.19. | Vuelve, como dice el texto | Lo hace una persona |
| 2.11 ▢ | Excel del reporte | Si hay, anota en el Excel la compañía, la cuenta, el mes y cuántas. | 2.12 | No está ahí |
| 2.12 ¿? | Project Manager | ¿Es una compañía de propiedades? De eso depende dónde se busca la categoría. | Sí: 2.13; No: 2.14 | Lo hace una persona |
| 2.13 ▢ | Excel 36PP | Si es de propiedades, busca la fila en el Excel 36PP por cuenta, fecha e importe, y toma esa categoría. | 2.18 | No está ahí |
| 2.14 ¿? | Project Manager | Si no es de propiedades: ¿tiene sus gastos en el módulo? Inflight sí. Grupo Somos aparece, pero vacía. | Sí: 2.15; No: 2.17 | Sí se puede leer |
| 2.15 ▢ | Módulo de gastos | Para Inflight, busca el gasto en el módulo por el nombre del comercio, comprueba que sea el mismo y lee la categoría. Si es muy general, la corrige ahí. | 2.18 | Con un ajuste |
| 2.17 ▢ | Project Manager | Para Grupo Somos pone la categoría de memoria. Dijo que sale de su Excel, pero no lo abrió. | 2.18 | No está ahí |
| 2.16 ▢ | QuickBooks Online | Categorizar y publicar dentro de QuickBooks: lo mostró, pero no lo hizo. Es trabajo del contador externo y **no es parte del reporte**. | No sigue | Lo hace una persona |
| 2.18 ▢ | Excel del reporte | Escribe la categoría al lado de la cuenta, en el Excel. | 2.19 | No está ahí |
| 2.19 ¿? | Project Manager | ¿Quedan cuentas en esta compañía? | Sí: 2.20; No: 2.21 | Lo hace una persona |
| 2.20 ○ | QuickBooks Online | Si quedan, vuelve a 2.07 con la cuenta siguiente. | Vuelve, como dice el texto | Lo hace una persona |
| 2.21 ¿? | Project Manager | Si no quedan cuentas: ¿quedan compañías? | Sí: 2.22; No: 2.23 | Lo hace una persona |
| 2.22 ○ | QuickBooks Online | Si quedan, vuelve a 2.03 con la compañía siguiente. | Vuelve, como dice el texto | Lo hace una persona |
| 2.23 ▢ | Excel del reporte | Cuando termina las seis, guarda el Excel en Descargas y cierra la sesión. Queda sin fecha y sin total. | 2.24 | No está ahí |
| 2.24 ○ | Gerente | El Gerente recibe el reporte y reconecta los bancos con aviso. Las dos cosas se dijeron, no se vieron. | Fin | Lo hace una persona |

**Lo que el diagrama y lo observado no comparten:**

- En el diagrama la categoría se busca una vez por cuenta. En realidad se busca **por cada transacción pendiente**.
- El aviso de conexión no se trató siempre igual: de cinco avisos, tres llegaron al reporte.
- El PDF dice que si no hay nada se anota «clear». El diagrama es más exacto: «no siempre».
- En la compañía 36Land no se abrió el Excel: la categoría anotada coincide con la que sugería QuickBooks.
- El PDF no muestra la nota de tarjeta vieja: si la tarjeta no está en el módulo, se anota eso en lugar de la categoría. El diagrama solo lo recoge como dolor.

## 3. Inventario de equipos

Se juntan las compras de equipo del libro de gastos, se busca en Amazon qué se compró en cada cargo, se registra una fila por equipo en el inventario y de ahí sale un PDF.

| Caja | Quién o dónde | Qué pasa | Sigue en | ¿Se lee del ERP? |
|---|---|---|---|---|
| 3.01 ○ | Gerente | El Gerente pide el reporte de inventario. | 3.02 | No está ahí |
| 3.02 ▢ | Asistente del Project Manager | En otra tarea, los cargos del banco ya quedaron en el libro con su cuenta contable. Eso dice cuáles son compra de equipo. | 3.03 | No está ahí |
| 3.03 ▢ | Asistente del Project Manager | El Project Manager pide actualizar la pestaña de compras de equipo. El asistente compara con el banco y propone las filas nuevas. | 3.04 | Con un ajuste |
| 3.04 ▢ | Libro de gastos | El Project Manager confirma y la pestaña queda con una fila por compra. Es una foto: se atrasa hasta que se vuelve a pedir. | 3.05 | Lo hace una persona |
| 3.05 ¿? | Project Manager | ¿Queda un cargo de Amazon sin número de orden? Si queda, se busca en Amazon. Si no, se pasa a registrar. | Sí: 3.06; No: 3.09 | En parte |
| 3.06 ▢ | Amazon Business | Entra a Amazon Business, encuentra el pedido por total y fecha, y baja la factura para saber qué se compró. | 3.07 | No está ahí |
| 3.07 ▢ | Libro de gastos | Pega el número de orden, que une todas las hojas. Se listan los artículos y se separa lo de Miami y lo de Colombia. | 3.08 | No está ahí |
| 3.08 ○ | Libro de gastos | Vuelve a la pregunta 3.05 con el siguiente cargo de Amazon. | Vuelve, como dice el texto | Lo hace una persona |
| 3.09 ▢ | Asistente del Project Manager | Abre la copia vigente del inventario, lleva los artículos y otro asistente escribe **una fila por unidad**. | 3.10 | No está ahí |
| 3.10 ▢ | Inventario en Drive | Quedan las filas en el inventario, sin número de serie. Si la cantidad no cuadra, el asistente pregunta y decide el Project Manager. | 3.11 | Lo hace una persona |
| 3.11 ▢ | Project Manager | Corrige a mano tres cosas que el asistente no sabe: subcategoría, estado y ubicación. | 3.12 | Lo hace una persona |
| 3.12 ¿? | Project Manager | ¿Queda una compra sin registrar? Se comparan las compras con las filas del inventario. | Sí: 3.13; No: 3.15 | No está ahí |
| 3.13 ○ | Asistente del Project Manager | Si queda, vuelve a 3.09. Si no, mira la garantía. | Vuelve, como dice el texto | Lo hace una persona |
| 3.15 ¿? | Project Manager | ¿Una misma compra tiene unidades iguales, unas con garantía y otras sin ella? Lo comprueba en los recibos. | Sí: 3.14; No: 3.16 | Con un ajuste |
| 3.14 ▢ | Tecnología | Si las mezcla, hay que pedir el número de serie de cada equipo a quien lo tiene. Quedó dicho como pendiente. | 3.16 | Lo hace una persona |
| 3.16 ▢ | Asistente del Project Manager | El asistente arma el PDF: resumen general, por compañía, drones y computadores. No hay instrucciones escritas. | 3.17 | No está ahí |
| 3.17 ▢ | Project Manager | El Project Manager abre el PDF y lo envía. | 3.18 | Lo hace una persona |
| 3.18 ○ | Gerente | El Gerente recibe el reporte. No están fijados el medio ni la frecuencia. | Fin | Lo hace una persona |

**Lo que el diagrama y lo observado no comparten:**

- **Falta un camino en el diagrama: las compras que no son de Amazon.** Su detalle sale del recibo que subió quien compró, y es justo donde el ERP más ayuda.
- El diagrama tampoco muestra las marcas de «ya está en el inventario» que se ponen en el libro.
- El diagrama y el PDF bajan la factura y luego pegan el número de orden. En la grabación se pega primero.
- El PDF que se mostró el 21 era anterior a la carga de ese día: no incluía lo recién registrado (Inferido).

## 4. Puntos de fidelidad

El asistente junta los cargos de viaje en una pestaña. El Project Manager escoge los tiquetes de la aerolínea, un segundo asistente los busca en la cuenta de empresa y el resultado se escribe a mano.

| Caja | Quién o dónde | Qué pasa | Sigue en | ¿Se lee del ERP? |
|---|---|---|---|---|
| 4.01 ○ | Gerente | El Gerente pregunta en un correo por el reporte de puntos. | 4.02 | No está ahí |
| 4.02 ▢ | Asistente de escritorio | Otra tarea, la categorización, ya dejó los cargos de tarjeta en el libro de gastos. Sin eso no se puede empezar. | 4.03 | Con un ajuste |
| 4.03 ▢ | Asistente de escritorio | El Project Manager le pide a su asistente que copie a una pestaña los vuelos, hoteles y carros del periodo, y que marque cuáles son de empresa y cuáles personales. | 4.04 | Con un ajuste |
| 4.04 ▢ | Libro de gastos | Queda la pestaña armada: un resumen por proveedor y una fila por cargo. Las columnas de inscripción y número de socio están vacías. | 4.05 | Con un ajuste |
| 4.05 ▢ | Project Manager | El Project Manager repasa fila por fila. Lo personal lo marca y no lo busca. Descarta lo comprado por Expedia, otras aerolíneas y hoteles. Salta lo que ya tenía «Exp». | 4.06 | Lo hace una persona |
| 4.06 ¿? | Project Manager | Quedan los tiquetes de la aerolínea que son de empresa y no tienen resultado. Mientras quede uno, se busca. Cuando no queda ninguno, se pasa a imprimir. | Sí: 4.07; No: 4.13 | Lo hace una persona |
| 4.07 ▢ | Asistente del navegador | El asistente del navegador busca el tiquete en el correo y en los reportes de gastos, para saber de quién es y a qué viaje corresponde. | 4.08 | No está ahí |
| 4.08 ▢ | Aerolínea y correo | El asistente abre el sitio de la aerolínea. Si la sesión está cerrada, deja listo el formulario de ingreso. | 4.09 | No está ahí |
| 4.09 ▢ | Project Manager | El Project Manager pone usuario y clave, toma el control y resuelve el captcha. Si el sitio da error, recarga y repite. El 21 necesitó dos intentos. | 4.10 | Lo hace una persona |
| 4.10 ▢ | Asistente del navegador | Llega un código al correo, se entra a la cuenta de empresa y el asistente busca cada tiquete. Responde uno por uno si aparece o no. | 4.11 | No está ahí |
| 4.11 ▢ | Libro de gastos | El Project Manager lee la respuesta, filtra la pestaña y escribe «No» a mano en cada fila. No queda la cuenta ni la fecha de la consulta. | 4.12 | Lo hace una persona |
| 4.12 ○ | Libro de gastos | Se vuelve a la pregunta 4.06 hasta que no quede ningún tiquete del periodo sin identificar. | Vuelve, como dice el texto | Lo hace una persona |
| 4.13 ▢ | Project Manager | La idea es imprimir la pestaña y ese es el reporte. El 21 todavía no estaba terminada. | 4.14 | Lo hace una persona |
| 4.14 ○ | Gerente | El Gerente recibe el reporte. Hasta el 21 no se había enviado ninguna vez. | Fin | Lo hace una persona |

**Lo que el diagrama y lo observado no comparten:**

- El diagrama pone el ingreso a la aerolínea dentro de la vuelta, una vez por tiquete. El 21 se entró **una sola vez** para los cuatro tiquetes, que se pasaron juntos.
- El diagrama no nombra el descarte de lo comprado por Expedia ni el salto de las filas con «Exp». Sí ocurrieron.
- El paso 6 del diagrama dice que el asistente lee el código del correo. El Project Manager lo contó así, pero no se vio quién lo leyó ese día.
- El PDF junta en un solo paso abrir el sitio y buscar en el correo. El diagrama los separa: por eso tiene 8 pasos y el PDF 7.
