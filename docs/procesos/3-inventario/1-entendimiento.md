---
tipo: entendimiento
estado: borrador
fecha: 2026-12-23
tarea: T1
vigencia: vigente
---

# T1 — Informe de inventario: entendimiento

**Estado:** borrador · **Creado:** 2026-12-23 · **Base:** la [sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md) y las hojas 1 a 16 de su documento de capturas

Expediente de la fase 1 de la [metodología](../../00-metodologia.md) para la tarea T1 del [inventario de tareas](../../02-entendimiento/inventario-de-tareas.md), dentro del ticket [IFCORE-619](../../02-entendimiento/IFCORE-619-levantamiento.md). Es el reporte 3 de la lista del Gerente, «Inventory report» ([qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#3-inventario-de-activos-fijos)), y el tramo [R3] de la nota de la sesión. Lo valida el Project Manager. Los cuatro modelos del proceso actual están en [2-modelo.md](2-modelo.md).

## Para validar

1. **Qué es.** Un reporte en PDF de los activos fijos de las tres compañías: unidades y valor por categoría, por compañía y por país; los drones con su estado y su cobertura; los computadores y a quién están asignados [V 1:00:45], [H 13]–[H 16]. — Explícito
2. **Quién lo pide y quién lo hace.** Lo pide el Gerente con una línea en su correo de preguntas [V 45:08] (pantalla). Lo arma el Project Manager con dos herramientas de asistente [V 45:08], [V 58:57]. — Explícito. La frecuencia: la reunión de arranque dice «los lunes» [R 01:01:00]; el 21 no se dijo. — Por confirmar (G-3.1)
3. **Cómo se hace hoy.** Siete pasos: refrescar la pestaña de compras de equipo; por cada cargo de Amazon, entrar a la cuenta y bajar la factura; detallar el pedido en otra pestaña; registrar una fila por unidad en el inventario; corregir a mano subcategoría, estado y ubicación; armar el PDF; enviarlo al Gerente ([sección 2](#2-el-proceso-de-hoy)). — Explícito
4. **Dónde está el trabajo manual.** Entrar a Amazon cargo por cargo, corregir cada fila nueva y comprobar que ninguna compra quede sin registrar [V 45:08], [V 48:25], [V 53:51]. — Explícito
5. **Lo que no está escrito.** Ni la skill que arma la pestaña de compras, ni la automatización que detalla los pedidos de Amazon, ni las instrucciones con que se registran las unidades y se arma el reporte están en los archivos MD entregados [V 58:57]. Lo único escrito es la nota al pie de la pestaña de compras [H 10]. — Explícito
6. **Lo que falta para tener reglas.** La llave que une una compra con sus filas del inventario (todo apunta al número de orden), qué significan las tres marcas de «ya está en el inventario», qué se hace con los paquetes y con las compras desde cuentas personales, y el serial de cada unidad ([sección 6](#6-qué-está-resuelto-y-qué-no)). — Por confirmar
7. **El Project Manager confirma:** las preguntas de la [sección 9](#9-preguntas-para-el-project-manager).

## Cómo leer este documento

- **Fuentes:**
  - `[V mm:ss]` y `[V h:mm:ss]`: minuto de la grabación de la [sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md). Sumando unas 15 h 37 min se obtiene la hora del reloj que usa la nota de la sesión: [V 45:08] ≈ 16:22. Varias frases comparten la marca de inicio de su tramo. Lo que solo consta en la transcripción con hora del reloj se convierte y lleva «≈»: [V ≈1:04:00] ≈ 16:41;
  - «(pantalla)»: la descripción automática de lo que se compartía. Puede tener errores; cuando choca con una captura, vale la captura;
  - `[H n]`: hoja n del documento de capturas comentadas que preparó Natalia con la pantalla que el Project Manager compartió el 21. Este proceso ocupa las hojas 1 a 16; una «captura 14.2» se cita [H 14]. El documento no se versiona;
  - `[R mm:ss]`: [reunión de arranque del 2026-12-09](../../01-contexto/2026-12-09-reunion-arranque.md);
  - `[LLC Lnn]`, `[DV Lnn]` y `[Sales Lnn]`: línea de los archivos MD del Project Manager (siglas en el [mapa de procesos](../../02-entendimiento/mapa-de-procesos.md)). No se versionan;
  - F01 a F46: fichas de la lectura guiada del documento de capturas, en la carpeta local del proceso. No se versionan; la [sección 10](#10-trazabilidad) dice dónde quedó cada una;
  - P-xx: [preguntas abiertas](../../01-contexto/preguntas-abiertas.md). PM-3.n, TI-3.n y G-3.1: [pedidos del modelo de cada proceso](../../02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22).
- **Nombres:**
  - «el asistente del Project Manager» es la herramienta donde corren sus skills; «la otra herramienta de asistente» es la que usa para registrar las unidades y armar el reporte. Así las distingue la nota de la sesión;
  - «el libro de categorización» es el archivo de trabajo de transacciones, la copia de trabajo del libro maestro [LLC L74], [LLC L116];
  - los comercios distintos de Amazon se llaman comercio A, comercio B…;
  - «Tecnología» es el equipo de TI.
- **Etiquetas:** **Explícito** (se dijo, se vio o está escrito), **Inferido** (se deduce; se dice de qué) y **Por confirmar**.
- **Datos:** sin montos, monedas, números de tarjeta, de orden, de PO ni de serie, sin recuentos de activos y sin nombres de personas. Sí se nombran archivos, pestañas, columnas, compañías y cuentas contables.

## 1. Propósito y alcance

- **Para qué sirve.** El Gerente ve qué activos tiene el grupo, cuánto costaron, dónde están y quién los usa [H 13], [H 14]. El Project Manager lo resume así: cuántos drones hay, cuántos activos e inactivos, cuántas baterías [V 58:57]. — Explícito. Qué decide el Gerente con él: Por confirmar (G-3.1)
- **Qué cuenta como activo.** Las compras de las cuentas 5130 (con la subcuenta 5132), 5210, 5220, 5230, 5240 y 5260, más la subcuenta 6223, pagadas con tarjeta o desde la cuenta corriente [H 10], [LLC L305]. — Explícito
- **Compañías.** Inflight Solutions LLC, Inflight Solutions SAS y Droneview Solutions FZCO [H 3], [H 13]. — Explícito
- **Base de valor.** Costo de adquisición en dólares, sin depreciar [H 13]. — Explícito
- **Lo que no entra.** No se vio ningún inventario de insumos: el reporte solo trae equipos ([H 13]; P-12). — Inferido
- **Frecuencia.** «Los lunes», según la reunión de arranque [R 01:01:00]. El 21 no se dijo, y la parte de Amazon se hace cada vez que aparece un cargo [V 54:52]. — Por confirmar
- **Relación con otras tareas:**
  - **T4.** La categorización deja cada cargo de equipo con su cuenta, su marca de recibo y su código de pedido en las pestañas del banco [LLC L74], [LLC L126]. Esas columnas no tienen regla escrita (D-T4-22 en el [expediente de T4](../tareas-de-apoyo/T4-categorizacion/1-entendimiento.md)). — Explícito
  - **T14, registro de seguros.** El reporte muestra qué drones tienen cobertura de daños, y el registro de seguros también la trae [H 15], [LLC L321], [LLC L342–L357]. — Explícito; no coinciden ([sección 8](#8-diferencias-con-lo-que-ya-decía-el-repositorio))
  - **T6, puntos.** La misma columna del código de pedido guarda los números de tiquete de los vuelos [H 1]. — Explícito

## 2. El proceso de hoy

Los pasos son los del lienzo del modelo del proceso (versión 1, 2026-12-22), en el mismo orden y con la misma numeración. «Antes» es trabajo de T4. Las letras A, B y C son las preguntas del lienzo. Las fichas que respaldan cada paso están en la [sección 10](#10-trazabilidad).

| N.º | Quién (cargo) | Qué hace | Con qué (archivo, pestaña o sistema) | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Inicio | Gerente | Pide el reporte con una sola línea, «Inventory report?», en su correo de preguntas | Correo | [V 44:22]; [V 45:08] (pantalla) | Explícito |
| Antes | Asistente del Project Manager, con la skill de categorización; revisa el Project Manager | Deja en las pestañas del banco cada cargo de equipo con su cuenta, su marca de recibo y su código de pedido | Libro de categorización: `CC - Bank T` y `ChK - Bank Transactions` | [LLC L74], [LLC L126]; [V ≈28:00] | Explícito |
| 1 | Asistente del Project Manager, a pedido suyo | Refresca la foto de compras de equipo con lo nuevo de las dos pestañas del banco. Empareja por fecha, descripción e importe, no por número de fila. Propone el cambio y espera la confirmación antes de escribir | Libro: `Asset Purchases`; skill `asset-purchases-sync` | [H 10] (nota al pie); [V ≈29:00] | Explícito. Que sea la skill que en el video llama «expense, assets, update» [V 45:08]: Inferido |
| 1.1 | — (dato) | `Asset Purchases` queda con una fila por compra: origen, titular, tarjeta, fechas, cuenta, comercio, unidad de negocio, descripción, marcas de registro, código de pedido y PO | Libro: `Asset Purchases` | [H 2], [H 6], [H 10] | Explícito |
| A | Project Manager | Pregunta si queda algún cargo de Amazon sin número de orden. Filtra el comercio Amazon en `Asset Purchases` y en `CC - Bank T`. Si queda, sigue en el 2; si no, en el 4 | Libro: `Asset Purchases`, `CC - Bank T` | [V 53:01]; [H 6], [H 10]–[H 12] | Explícito el filtro; la condición «sin orden», Inferido del lienzo |
| 2 | Project Manager | Entra a Amazon Business con su usuario. En los pedidos ubica el del cargo por fecha aproximada y total. Baja la factura y la guarda con el número de orden como nombre; si ya está en la carpeta, no la baja otra vez | Amazon Business; carpeta `Receipts` › `Amazon Receipts` del Drive | [V 53:45]–[V 54:52]; [H 7], [H 8] | Explícito |
| 3 | Project Manager y su automatización | Pega el número de orden en el código de pedido. Su automatización lista en `Amazon Purchases` cada artículo del pedido, con cantidad y precio, y da un identificador único por pedido con su descripción detallada. Si el pedido es para las dos oficinas, el Project Manager lo parte en dos filas. Después pide devolver la descripción corta a `Asset Purchases` y a la pestaña del banco. Vuelve a la pregunta A | Libro: `Amazon Purchases`, `Asset Purchases`, `CC - Bank T` | [V 53:51], [V 54:52], [V 56:53]; [H 8]–[H 11] | Explícito. Si el número lo pega él o una automatización: Por confirmar [V 53:51] |
| 4 | Otra herramienta de asistente, a pedido del Project Manager | Escribe en el inventario una fila por unidad: dueño, quién lo usa, base de custodia, clasificación propuesta, comercio, fecha, número de orden, costo y garantía. Para Amazon, el Project Manager copia los artículos desde `Amazon Purchases` | Inventario: pestaña `Register` | [V 45:08], [V 48:25], [V 55:38]; [H 4], [H 5], [H 12] | Explícito. Si además interviene una skill: Por confirmar |
| 4.1 | — (dato) | `Register` queda con una fila por unidad, un identificador correlativo y el serial vacío | Inventario: `Register` | [H 3]–[H 5], [H 12] | Explícito |
| 5 | Project Manager | Corrige a mano la subcategoría, el estado y la ubicación de las filas nuevas. La categoría general no cambia. Dice que la herramienta debió preguntarle la ubicación | Inventario: `Register` | [V 48:25]; [H 4], [H 5] | Explícito |
| B | Project Manager | Pregunta si queda alguna compra de `Asset Purchases` sin sus filas en `Register`. Si queda, vuelve al 4 | Libro e inventario | [V 45:08]; [H 2], [H 9], [H 10] | Explícito el objetivo. Cómo marca y con qué llave: Inferido |
| C | Project Manager | Pregunta si alguna compra mezcla unidades con garantía y sin ella | Inventario; correo con los recibos | [V 48:25]; [H 12] | Explícito |
| C.1 | Project Manager, con el equipo y con Tecnología | Pide el serial de cada unidad para saber cuál tiene garantía | Conversación | [V 45:08], [V 48:25] | Explícito que hace falta. Cómo se pide: Por confirmar |
| 6 | Otra herramienta de asistente, a pedido del Project Manager | Arma el «Fixed Asset Inventory Report» desde `Register`: consolidado, por compañía (con quién usa los activos de cada una), drones con su cobertura, y computadores con su asignación | `Register` → PDF | [V 58:57], [V 1:00:45]; [H 13]–[H 16] | Explícito |
| 7 | Project Manager | Envía el reporte al Gerente | Medio Por confirmar | [V 58:57] | Explícito que lo envía; el medio, Por confirmar |
| Fin | Gerente | Recibe el reporte | — | [V 58:57] | Explícito |

**Las dos herramientas de asistente.** El lienzo las reúne en un solo carril. La skill de compras corre en el asistente del Project Manager [V ≈29:00]. Las unidades y el reporte los hace con la otra herramienta [V 45:08], [V 58:57]. — Explícito

```mermaid
flowchart TB
    subgraph gerente ["Gerente"]
        inicio(["Pide el reporte de inventario"])
        fin(["Recibe el reporte"])
    end
    subgraph pm ["Project Manager"]
        hayAmazon{"A ¿Queda un cargo de Amazon sin orden?"}
        corregir["5 Corregir subcategoría, estado y ubicación"]
        haySinRegistrar{"B ¿Queda una compra sin registrar?"}
        mezclaGarantia{"C ¿Mezcla unidades con y sin garantía?"}
        enviar["7 Enviar el reporte al Gerente"]
    end
    subgraph asistentes ["Asistentes del Project Manager"]
        categorizar["Antes: categorizar los cargos de equipo"]
        refrescar["1 Refrescar Asset Purchases"]
        registrar["4 Registrar una fila por unidad"]
        armar["6 Armar el reporte en PDF"]
    end
    subgraph libro ["Libro de categorización"]
        assetPurchases[("Asset Purchases: una fila por compra")]
        amazonPurchases["3 Pegar la orden y llenar Amazon Purchases"]
    end
    subgraph amazon ["Amazon Business"]
        bajarFactura["2 Ubicar el pedido y bajar la factura (falta P-59)"]
    end
    subgraph inventario ["Inventario en Drive"]
        register[("Register: una fila por unidad, sin serial")]
    end
    subgraph equipoTi ["Equipo de TI"]
        pedirSerial["Pedir el serial de cada unidad (falta P-60)"]
    end
    inicio --> categorizar
    categorizar -->|"Deja los cargos"| refrescar
    refrescar -->|"Escribe con confirmación"| assetPurchases
    assetPurchases --> hayAmazon
    hayAmazon -->|"Sí"| bajarFactura
    bajarFactura -->|"Da el número de orden"| amazonPurchases
    amazonPurchases -->|"Vuelve a la pregunta"| hayAmazon
    hayAmazon -->|"No"| registrar
    registrar -->|"Escribe las filas"| register
    register --> corregir
    corregir --> haySinRegistrar
    haySinRegistrar -->|"Sí, vuelve al 4"| registrar
    haySinRegistrar -->|"No"| mezclaGarantia
    mezclaGarantia -->|"Sí"| pedirSerial
    pedirSerial --> armar
    mezclaGarantia -->|"No"| armar
    armar --> enviar
    enviar --> fin
```

**Decisiones y ciclos**

| # | Punto | Condición | Qué pasa | Fuente | Etiqueta |
|---|---|---|---|---|---|
| 1 | Refrescar `Asset Purchases` | Hay cargos de equipo nuevos en las pestañas del banco | El Project Manager pide actualizar la pestaña; la skill propone el cambio y escribe solo con su confirmación. Mientras no se pide, la foto se queda atrás y la columna que ubica la fila en la pestaña del banco se desfasa, porque las filas nuevas entran arriba | [V ≈29:00]; [H 10], [H 12]; [LLC L133] | Explícito. Si se pide en cada ciclo: Por confirmar |
| 2 | Amazon, cargo por cargo (pregunta A) | Queda un cargo de Amazon sin número de orden | Se hacen los pasos 2 y 3 para ese cargo y se vuelve a la pregunta. La factura se guarda con el número de orden como nombre y no se baja dos veces | [V 53:51], [V 54:52]; [H 7] | Explícito |
| 3 | Unir el cargo con su pedido | La fecha del cargo no es la del pedido, o el pedido se cobró en varias partes | Se une por fecha aproximada y total. El pedido cobrado en partes aparece una sola vez entre los identificadores únicos | [V 53:51]; [H 6]–[H 8] | Explícito lo que se ve; la regla, Inferido |
| 4 | `Amazon Purchases` | El pedido ya tiene número de orden | La automatización lista los artículos por cantidad; el Project Manager filtra por el número de orden para verlos y copiarlos al inventario | [V 54:52], [V 55:38]; [H 9] | Explícito. Qué automatización es: Por confirmar |
| 5 | Partir un pedido entre dos oficinas | Una parte es para la oficina de Miami y otra para la de Colombia | Dos filas con el mismo número de orden: la parte de Miami en 5220 con unidad de negocio «USA»; la de Colombia en 5130 / 5132 con «Colombia - SAS» | [V 56:53]; [H 10], [H 12] | Explícito. Si parte un cargo o reparte cargos distintos: Por confirmar |
| 6 | Fuera de Amazon, o cuenta personal | El comercio no es Amazon, o la compra se hizo desde la cuenta personal de un empleado | El detalle depende del recibo de quien compró. En las de cuenta personal, el código de pedido queda en «N/A» y la nota dice que no hay factura | [V 58:57]; [H 10], [H 12] | Explícito. Qué se hace después: Por confirmar |
| 7 | Una fila por unidad | La compra trae varias unidades | Una fila por unidad, cada una con el número de orden de su pedido | [V 48:25]; [H 5] | Explícito. Paquetes (cables, regletas): Por confirmar |
| 8 | Cantidad distinta en el recibo | El recibo trae otra cantidad que la descripción del cargo | La otra herramienta preguntó cuántas unidades dejar | [V ≈1:04:00] | Explícito el caso; la regla, Por confirmar |
| 9 | Correcciones a mano | Subcategoría que no corresponde, estado «Not stated» o ubicación «Not recorded» | El Project Manager elige la subcategoría por el uso, pone el estado que sabe y la ubicación. Si la herramienta no sabe la ubicación, debe preguntar | [V 48:25]; [H 4], [H 5] | Explícito |
| 10 | Completitud (pregunta B) | Queda una compra sin sus filas | Vuelve al paso 4 | [V 45:08] | Explícito el objetivo. Qué marca manda: Por confirmar |
| 11 | Seriales y garantía (pregunta C) | Unidades iguales de una misma compra, unas con garantía y otras sin ella | Hace falta el serial de cada unidad; se habla con el equipo y con Tecnología. Hoy la garantía queda en las filas del pedido que la pagó y el serial, vacío | [V 48:25]; [H 12] | Explícito |
| 12 | Reporte en PDF | `Register` actualizado | La otra herramienta arma el PDF y el Project Manager lo envía. El que se mostró era anterior a la carga de ese día | [V 58:57]; [H 13]; [V ≈1:04:00] | Explícito; que fuera anterior, Inferido de las fechas |

## 3. Dónde duele

| Dolor | Qué pasa | Paso | Fuente | Etiqueta |
|---|---|---|---|---|
| D1 · Amazon a mano | Cada cargo de Amazon pide entrar a la cuenta, buscar el pedido y bajar la factura. El Project Manager intentó conectarlo de otra forma y no pudo. La fecha del cargo no coincide con la del pedido, y un pedido se puede cobrar en varios cargos | 2, 3 | [V 53:51], [V 54:52]; [H 6]–[H 8] | Explícito. Que no exista una vía para empresas: Por confirmar (P-59, TI-3.3) |
| D2 · Sin factura | Fuera de Amazon, y en las compras desde cuentas personales, el detalle depende del recibo que mande quien compró | A, 4 | [V 58:57]; [H 10], [H 12] | Explícito |
| D3 · Correcciones a mano | Subcategoría, estado y ubicación se corrigen fila por fila. La herramienta no pregunta lo que no sabe; el Project Manager lo llama trabajo totalmente manual | 5 | [V 48:25]; [H 4], [H 5] | Explícito |
| D4 · Sin serial | Sin el serial no se sabe qué unidad física tiene la garantía | C, C.1 | [V 48:25]; [H 5], [H 12] | Explícito |
| D5 · Reporte sin instrucciones | El reporte no tiene instrucciones escritas, y el que se mostró no incluía la carga de ese día | 6 | [V 58:57]; [H 13]; [V ≈1:04:00] | Explícito; lo de la carga, Inferido de las fechas |
| D6 · Foto que se desactualiza | `Asset Purchases` es una copia estática. Las tres marcas de «ya está en el inventario» no están definidas, la otra herramienta no puede escribirlas en el libro y la columna que ubica la fila en la pestaña del banco ya estaba desfasada | 1, B | [H 10], [H 12]; [V ≈1:04:00] | Explícito |
| D7 · Copias con fecha | El inventario vive en copias de Excel con la fecha en el nombre; abrió dos y eligió «el de hoy». Repite el riesgo de perder datos al sincronizar que el propio blueprint documenta | 4.1 | [V 45:08]; [H 1]; [LLC L182], [LLC L203] | Explícito |

**Otros puntos que salen de las capturas**, sin número en el lienzo:

- **La unidad de inventario de los paquetes.** La cantidad de `Amazon Purchases` cuenta paquetes, no unidades, y no está dicho cómo entran al inventario [H 9]. — Por confirmar (PM-3.3)
- **Colores con varios sentidos.** En el libro, el naranja marca la fila nueva, una marca propia en el importe o un PO puesto a mano, y también lo que se revisa con Tecnología [LLC L82], [LLC L254], [LLC L285]; [V ≈30:00]. — Explícito; cuál aplica a cada fila, Por confirmar
- **Reglas que el reporte aplica sin que nadie las explicara.** El comodato entre compañías, unidades «to confirm», y una columna «Company» que en el inventario se ve como «Owner» [H 14]; [H 3]. — Explícito lo que dice el reporte; su origen, Por confirmar
- **Equipos de Colombia sin estado.** Casi todos los portátiles de Colombia figuran «Not stated» [H 16], aunque el estado lo debería actualizar quien usa el equipo [V 48:25]. — Explícito
- **Mismo nombre, dato distinto.** `PO#` es el PO interno en el libro y el número de orden en `Amazon Purchases` [H 6], [H 9]. «Country» es unidad de negocio en el libro [LLC L157] y ubicación física en el reporte [H 13]. — Explícito

## 4. Ficha SIPOC

| Proveedores | Entradas | Proceso | Salidas | Clientes |
|---|---|---|---|---|
| El banco, con los extractos de tarjeta y cuenta corriente que entran por T4; Amazon Business; quienes compran, con sus recibos; el asistente del Project Manager y la otra herramienta | Los cargos de equipo de las cuentas de activo; las facturas de Amazon; los recibos de otros comercios | Pasos 1 a 7, con un ciclo por cada cargo de Amazon y otro hasta que no quede compra sin registrar | `Register` actualizado, una fila por unidad; las facturas en `Amazon Receipts`; `Asset Purchases` y `Amazon Purchases` al día; el reporte en PDF | El Gerente |

- **Disparadores:** la pregunta del Gerente [V 45:08] (pantalla) y cada cargo nuevo de Amazon [V 54:52]. — Explícito
- **Frecuencia:** Por confirmar ([sección 8](#8-diferencias-con-lo-que-ya-decía-el-repositorio)).
- **Responsable hoy:** el Project Manager. — Explícito

## 5. Línea base

Nada está medido. Los tiempos de la sesión del 21 no son línea base, porque el Project Manager explicaba mientras trabajaba ([metodología](../../00-metodologia.md#línea-base)). Las métricas se miden en el entorno restringido ([P-03](../../01-contexto/preguntas-abiertas.md)) y aquí solo se anotan agregados.

| Métrica | Qué se mide | De dónde saldría | Estado |
|---|---|---|---|
| Tiempo por cargo de Amazon | Desde que ve el cargo hasta que la factura queda guardada y el número de orden pegado; la espera por la entrada a la cuenta, aparte | Observación silenciosa y autorregistro | Sin medir |
| Cargos de Amazon por ciclo | Cuántos cargos nuevos hay entre un reporte y el siguiente | Historial de `CC - Bank T` | Sin medir |
| Tiempo de registro y corrección | Por compra: registrar las unidades y corregir subcategoría, estado y ubicación | Autorregistro | Sin medir |
| Retrabajo de las filas propuestas | Proporción de filas nuevas en que el Project Manager cambia subcategoría, estado o ubicación | Comparar la propuesta con la fila final, entre copias del inventario | Sin medir |
| Compras sin registrar al enviar | Compras de `Asset Purchases` sin filas en `Register` el día del envío | Marcas del libro y `Register` | Sin medir; depende de PM-3.3 |
| Compras sin detalle | Compras sin factura ni recibo | `Asset Purchases` | Sin medir |
| Calidad del inventario | Filas sin costo, sin estado, sin ubicación o sin serial | `Register` | Sin medir |
| Frescura del reporte | Días entre la última carga del inventario y la fecha del reporte | Fechas del PDF y de las copias | Sin medir |
| Tiempo de armado | Del pedido del Gerente al envío, con la revisión del Project Manager | Autorregistro | Sin medir |

## 6. Qué está resuelto y qué no

| Parte | Estado hoy | Fuente | Etiqueta |
|---|---|---|---|
| Llevar las compras de equipo a `Asset Purchases` | Lo hace la skill, a pedido y con confirmación | [H 10]; [V ≈29:00] | Explícito |
| Entrar a Amazon y bajar la factura | A mano, cargo por cargo | [V 53:51] | Explícito |
| Pegar el número de orden | Él o una automatización; no lo tiene claro | [V 53:51] | Por confirmar |
| Detallar el pedido de Amazon | Lo hace su automatización | [V 54:52], [V 56:53] | Explícito; cuál, Por confirmar |
| Partir un pedido entre oficinas | Lo decide el Project Manager | [V 56:53] | Explícito |
| Registrar una fila por unidad | Lo hace la otra herramienta | [V 45:08], [V 48:25] | Explícito |
| Corregir subcategoría, estado y ubicación | A mano | [V 48:25] | Explícito |
| Marcar que la compra ya está en el inventario | Sin regla escrita; la otra herramienta no puede escribir en el libro | [H 10]; [V ≈1:04:00] | Explícito |
| Serial de cada unidad | No se registra | [H 5], [H 12] | Explícito |
| Armar el reporte | Lo hace la otra herramienta, sin instrucciones escritas | [V 58:57] | Explícito |
| Enviar el reporte | Lo hace el Project Manager | [V 58:57] | Explícito; el medio, Por confirmar |

**Lo que el Project Manager quiere a futuro**, dicho por él:

- Pasar el inventario a una hoja de Google compartida, donde la persona de la oficina de Colombia registre lo que compre esa oficina y el responsable de la LLC, con él, lo de la LLC [V 48:25]. — Explícito
- Mientras el ERP no tenga inventario, que las compras nuevas del libro pasen solas a esa hoja [V 53:01]. — Explícito
- Que el módulo de gastos exija especificar el activo en cada compra de equipo y lo tome del recibo; Tecnología ya lo está poniendo [V 45:08]. Después, una sección de inventario en el ERP que separe cada compra en unidades [V 48:25]. — Explícito (P-60)
- Pasar el reporte a un proyecto de su asistente, con su documento, y compartirlo [V 58:57], [V 1:00:45]. — Explícito

**Lectura.** Buena parte del registro ya pasa por las herramientas del Project Manager. Lo que queda a mano es entrar a Amazon, decidir subcategoría, estado y ubicación, y comprobar que no falte ninguna compra. «Automatizar una parte» o «no automatizar» son resultados posibles; se decide en la fase 3. — Inferido

## 7. Lo que se necesita de cada rol

Los códigos son los de los [pedidos del modelo de cada proceso](../../02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22).

| Código | De quién | Qué se necesita | Para qué | Relacionada |
|---|---|---|---|---|
| PM-3.1 | Project Manager | Validar este modelo, recorriendo compras reales | Cerrar la fase 1 | [sección 9](#9-preguntas-para-el-project-manager) |
| PM-3.2 | Project Manager | Compartir la skill `asset-purchases-sync`, la automatización que llena `Amazon Purchases` y las instrucciones de la otra herramienta para registrar y para armar el reporte | Auditar lo que ya funciona en lugar de rehacerlo. Ya se acordó compartir las skills [V 33:05] y el documento del reporte cuando exista [V 58:57] | — |
| PM-3.3 | Project Manager | Definir las marcas de «ya está en el inventario», la regla para los paquetes y qué hacer con las compras desde cuentas personales | Escribir las reglas de completitud | — |
| PM-3.4 | Project Manager | Una copia vigente del inventario y el número de orden como llave del cruce | Evitar pérdidas al sincronizar y tener una llave única | — |
| PM-3.5 | Project Manager | Que la oficina de Colombia registre sus compras, con el estado y la ubicación de sus equipos | Completar el inventario | — |
| TI-3.1 | Tecnología | El estado de la regla del módulo de gastos que pedirá el activo, su serial y su garantía, y si esos campos se podrán leer | Saber si el detalle llegará desde el ERP | [P-60](../../01-contexto/preguntas-abiertas.md) |
| TI-3.2 | Tecnología | Si el ERP tendrá un módulo de inventario, y cuándo | No mantener dos fuentes | [P-60](../../01-contexto/preguntas-abiertas.md), [P-12](../../01-contexto/preguntas-abiertas.md) |
| TI-3.3 | Tecnología | Si Amazon Business permite exportar pedidos y facturas, sin usar la cuenta real | Es la parte más manual | [P-59](../../01-contexto/preguntas-abiertas.md) |
| G-3.1 | Gerente | Si el formato del reporte le sirve y cada cuánto lo quiere | Fijar la frecuencia y el alcance | — |

## 8. Diferencias con lo que ya decía el repositorio

No se borra lo anterior: queda aquí, con su fuente, hasta que el Project Manager o el responsable de cada punto lo resuelva.

| Tema | Lo que decía el repositorio | Lo que muestra la sesión del 21 | Fuente | Cómo queda |
|---|---|---|---|---|
| Frecuencia | «Semanal (lunes)», en el resumen del [inventario de tareas](../../02-entendimiento/inventario-de-tareas.md), por el encargo de la reunión [R 01:01:00] | No se dijo. El reporte que se mostró tiene fecha de un viernes, y Amazon se trabaja cada vez que aparece un cargo | [V 54:52]; [H 13] | Las dos se conservan. Por confirmar con el Gerente (G-3.1) |
| Dónde están los datos | En hojas de Google y Excel; por confirmar que aplique a T1 ([inventario de tareas](../../02-entendimiento/inventario-de-tareas.md), [mapa de procesos](../../02-entendimiento/mapa-de-procesos.md)) | Un Excel en el Drive, en copias con fecha. La hoja de Google es el plan | [V 44:22], [V 48:25], [V ≈34:00]; [H 1] | Corregido: hoy es Excel en Drive |
| Qué inventario es | Equipos, drones o insumos (inventario de tareas; P-12) | Activos fijos de tres compañías: drones con baterías y controles, computadores, monitores, cámaras, red, mobiliario y periféricos | [H 13], [H 14] | Respondido en parte. Los insumos no aparecen (Inferido). P-12 sigue abierta sobre el tema que mencionó el Líder técnico |
| Material disponible | «Sin material» ([mapa de procesos](../../02-entendimiento/mapa-de-procesos.md)) | La sesión del 21 y su documento de capturas | — | Ya hay material |
| Inventario en el ERP | La conexión del inventario al ERP está pendiente, con prioridad media [R 11:12–12:17]. El Líder técnico dijo el 2026-12-14 que el ERP ya tiene un flujo de inventario y que el inventario llegaría por el MCP ([bitácora](../../00-bitacora.md)) | Para el Project Manager, la base «debe estar en el ERP», pero hoy es un Excel; pide una sección de inventario en el módulo | [V 44:22], [V 48:25] | Discrepancia. Por confirmar con Tecnología (TI-3.2, P-60) |
| Quién cruza las compras con el inventario | «Una skill cruza las dos» ([requisitos, sección 3](../../02-entendimiento/requisitos-por-reporte.md#3-inventario-de-activos-fijos)) | La skill arma `Asset Purchases`; las unidades las escribe la otra herramienta y el cruce lo comprueba el Project Manager | [V 45:08], [V 48:25]; [H 10] | Corregido. La nota de la sesión ya lo dice así [R3] |
| Forma de la base y de la pestaña | «No se ha visto ninguna» (requisitos, sección 3) | Se vieron en pantalla, con sus pestañas y columnas | [H 1]–[H 12] | Corregido en parte: falta una copia |
| Quién cerró el inventario | El Project Manager y una persona del equipo ya lo habían cerrado [R 11:54] | La base la crearon hace poco el Project Manager y la persona de la oficina de Colombia | [V 44:22]; [H 1] | Coincide. Qué es «cerrar» sigue sin definir; lo más cercano es tener todas las compras registradas [V 45:08] (Inferido) |
| Frecuencia de Amazon | «Cada vez que ve un cargo, sin frecuencia fija» (nota de la sesión, [R3]) | Todas las facturas de la carpeta tienen la misma fecha de modificación | [V 54:52]; [H 7] | Puede haber descargas en lote. Inferido; Por confirmar |
| Seguro de los drones | El registro de seguros lista los drones con cobertura de casco ([mapa de procesos](../../02-entendimiento/mapa-de-procesos.md), [LLC L345–L357]) | El reporte dice que esa cobertura sale de una cotización y que no consta que la póliza esté emitida; el blueprint habla de un binder vigente | [H 15]; [LLC L342–L346] | Discrepancia entre fuentes. Por confirmar con el Project Manager |

**Diferencias dentro de las fuentes del 21.** Las corrigió la verificación de la lectura guiada:

| Tema | Una fuente dice | Lo que se sostiene | Fuente |
|---|---|---|---|
| Qué se corrige a mano | La nota de la hoja 4 dice que cambia «la categoría» | Cambia `(New) - Subcat`; `Category` queda igual | [H 4] |
| Qué filas son nuevas | La nota de la hoja 4 pone todo el rango como compra del comercio A | Las últimas filas son gafas del comercio B, de otra compra | [H 4], [H 5] |
| Hasta dónde llega la ubicación | La descripción del reloj la deja en una parte de las filas | Todas las filas nuevas quedan con «USA Office», gafas incluidas | [H 5] |
| Dónde vive el inventario | La barra del Excel dice que el archivo está guardado en el equipo | Está en el Drive: la carpeta es un acceso de escritorio de su Google Drive | [H 4]; [V ≈34:00] |
| «App» o «API» | En el video se pregunta por una «app» [V 53:47]; en el reloj, por una «API» | No se sabe cuál intentó. Por confirmar (P-59) | [V 53:47] |
| ¿Está automatizado el número de orden? | Video: «yo creo que eso es automatizado»; reloj: «yo tengo eso automatizado» | En las dos dice que no está seguro. Por confirmar | [V 53:51] |
| Qué oficina | El video oye «LRC» | Es la oficina de la LLC, como dice el reloj | [V 48:25] |
| Estado del módulo de gastos | La nota de la hoja 6 dice que Tecnología «ya tiene» el módulo | Tecnología «ya está poniendo» la regla: está en construcción | [V 45:08] |
| Quién separa las unidades | La nota de la hoja 5 dice que lo hace la skill | En la misma frase nombra la skill y la otra herramienta. Lo que se ve lo hizo la herramienta; si interviene una skill, Por confirmar | [V 48:25] |
| Filtro entre hojas | La nota de la hoja 11 habla de un filtro conectado entre las hojas | No hay fórmulas: las une el número de orden repetido en cada una, y cada hoja se filtra a mano | [LLC L76]; [H 10] |
| Fecha del cargo de Amazon | La nota de la hoja 7 dice «fecha exacta» | El pedido es anterior al cargo; se une por fecha aproximada y total | [H 6], [H 7] |
| «Triple filtro» | La nota de la hoja 9 lo ubica en `Asset Purchases` | En pantalla estaba `Amazon Purchases`, y los tres filtros no se enumeraron | [V 55:38] |
| Pestaña de cuenta corriente | La nota de la hoja 10 dice que lo más importante es actualizar `ChK - Bank Transactions` | Las compras de Amazon vistas son todas de tarjeta, y esa pestaña no tiene columna para el número de orden | [H 10]; [LLC L126–L127] |
| Leer las facturas | La nota de la hoja 8 propone OCR | La factura vista es un PDF con texto; los MD del Project Manager usan extracción de texto y dejan el OCR para escaneados. Es una propuesta: se ve en la fase 3 | [H 8]; [LLC L336], [Sales L115] |
| Equipo compartido | El reloj dice «no está compartido» | La captura dice «Shared – Miami office», como el video | [V 1:00:45]; [H 16] |
| Indicadores del reporte | La descripción automática del reloj | Leyó mal los indicadores; vale la captura | [H 13], [H 15] |

## 9. Preguntas para el Project Manager

| Pregunta | Para qué | Relacionada |
|---|---|---|
| ¿Cada cuánto quiere el Gerente este reporte, y por qué medio se lo envías? ¿Sigue siendo los lunes? | Cerrar la frecuencia y la entrega | G-3.1 |
| ¿Qué significan `Asset Registry`, `On Asset Registry` (Yes, Partially, N/A) e `In inventory`? ¿Cuál manda? | Escribir la regla de completitud | PM-3.3 |
| ¿Es el número de orden la llave entre una compra y sus filas del inventario? ¿Y en las compras que no lo tienen? | Fijar la llave del cruce | PM-3.4 |
| ¿Quién escribe las filas de `Register`: la otra herramienta en un chat, una skill o las dos? ¿Con qué instrucciones? | Saber qué auditar | PM-3.2 |
| ¿Pegas tú el número de orden, o lo pone tu automatización? ¿Qué automatización llena `Amazon Purchases`, con qué entrada y cuándo corre? | Separar lo manual de lo automático | PM-3.2 |
| Cuando un pedido va a Miami y a Colombia, ¿partes un cargo o son cargos distintos? ¿Qué decide qué va a cada oficina? | Escribir la regla de partición | — |
| ¿Los cables, las regletas y otros paquetes entran como una fila por paquete, una por unidad o no entran? | Definir la unidad de inventario | PM-3.3 |
| ¿Qué haces con las compras de Amazon hechas desde una cuenta personal? | Cerrar el caso sin factura | PM-3.3 |
| ¿Cuál es la copia vigente del inventario, y cómo se versiona? | Una sola fuente | PM-3.4 |
| ¿Qué significa el amarillo de `Register`? ¿Qué hay en `Guide`, `Dropdowns` y `Summary`? ¿Vale `Subcat` o `(New) - Subcat`? | Tener las listas y las reglas del registro | — |
| ¿La regla del comodato y la columna «Company» del reporte las fijó Finanzas o las dedujo el asistente? ¿Quién confirma las unidades «to confirm»? | Saber qué reglas del reporte son de negocio | PM-3.3 |
| La cobertura de casco de los drones, ¿está emitida o es una cotización? El reporte y el registro de seguros no coinciden | Resolver la discrepancia | T14 |
| ¿Qué intentaste cuando dices que no pudiste entrar de otra forma a Amazon? ¿Has usado sus informes de pedidos? | Ver si hay una vía sin tu sesión | [P-59](../../01-contexto/preguntas-abiertas.md) |
| ¿Qué es exactamente lo que Tecnología está poniendo en el módulo de gastos? ¿Guardará el serial? | Saber si el detalle llegará del ERP | [P-60](../../01-contexto/preguntas-abiertas.md), [P-12](../../01-contexto/preguntas-abiertas.md) |
| ¿Cuáles son los tres filtros del «triple filtro»? | Entender cómo revisas | — |
| ¿Me recorres de tres a cinco compras reales, una de ellas rara (un pedido partido entre oficinas, una compra desde cuenta personal o un recibo con otra cantidad)? | Condición de validación de la fase 1 | PM-3.1 |

## 10. Trazabilidad

Cada ficha de la lectura guiada (F01 a F46) y dónde quedó. «Paso» remite a la tabla de la [sección 2](#2-el-proceso-de-hoy).

| Ficha | Tema | Paso o sección donde quedó |
|---|---|---|
| F01 | La base de inventario en el Drive, con dos copias | Paso 1.1 en el lienzo; aquí, paso 4.1, D7 y sección 8 (dónde están los datos) |
| F02 | El libro de categorización y sus columnas | Antes |
| F03 | La pestaña `Asset Purchases` y sus cuentas | Paso 1 |
| F04 | Comprobar que todas las compras estén en el inventario | Pasos 1.1 y B |
| F05 | La estructura de `Register` y sus pestañas | Paso 1.1; columnas en el [modelo de datos](2-modelo.md#2-modelo-de-datos) |
| F06 | Qué compañía compró cada activo | Paso 1.1; tabla F del [modelo de reglas](2-modelo.md#3-modelo-de-reglas) |
| F07 | Las filas nuevas del comercio A | Paso 4; sección 8 (qué filas son nuevas) |
| F08 | Quién compró, quién usa y la clasificación | Paso 4 |
| F09 | Corregir subcategoría, estado y ubicación | Paso 5; sección 8 (qué se corrige a mano) |
| F10 | Que el ERP separe cada compra en unidades | Sección 6 (a futuro); TI-3.2 |
| F11 | Que el módulo de gastos exija especificar el activo | Paso C.1; TI-3.1 |
| F12 | Registrar las unidades con la otra herramienta | Paso 4 |
| F13 | Corregir a mano, segunda lectura | Paso 5; D3 |
| F14 | Un módulo de inventario en el ERP | Sección 6 (a futuro); TI-3.2 |
| F15 | Dos compras iguales del comercio A | Paso 4 |
| F16 | Una fila por unidad | Paso 4; decisión 7 |
| F17 | Garantía de una parte de las unidades y serial | Pasos C y C.1; D4 |
| F18 | Compartir el inventario con las oficinas | Paso 4.1; D7; PM-3.5; sección 8 (dónde vive el inventario) |
| F19 | Conectar `Asset Purchases` con la hoja de Google | Paso 4.1; sección 6 (a futuro) |
| F20 | El módulo de gastos que construye Tecnología | Paso C.1; TI-3.1; sección 8 (estado del módulo) |
| F21 | Paso a `Amazon Purchases` | Pregunta A |
| F22 | Filas amarillas, pestañas y archivo local | Paso 4.1; sección 9 (el amarillo) |
| F23 | De `Asset Purchases` a las compras de Amazon | Paso 1 |
| F24 | Entrar a Amazon y ubicar el pedido | Paso 2; D1 |
| F25 | Número de orden y factura con ese nombre | Pasos 2 y 3; sección 8 (¿está automatizado?) |
| F26 | Leer en la factura qué se compró | Paso 2 |
| F27 | Propuesta de OCR para las facturas | Paso 2; sección 8 (leer las facturas) |
| F28 | Ver los artículos del pedido en `Amazon Purchases` | Pregunta A; paso 3 |
| F29 | Artículos listados por cantidad | Paso 3; otros puntos de la sección 3 (paquetes) |
| F30 | Copiar los artículos al inventario | Paso 4; D6 |
| F31 | El «triple filtro» | Pregunta A; sección 9 |
| F32 | Filtrar por Amazon y la nota al pie | Pregunta A; paso 1 |
| F33 | Partir un pedido entre dos oficinas | Paso 3; decisión 5 |
| F34 | Descripción resumida y detallada | Paso 3 |
| F35 | Llevar la descripción a la pestaña del banco | Paso 3; sección 8 (pestaña de cuenta corriente) |
| F36 | La columna de descripción en `CC - Bank T` | Paso 3 |
| F37 | Filtrar `CC - Bank T` por Amazon | Pregunta A; sección 8 (filtro entre hojas) |
| F38 | Amazon, el único comercio con detalle propio | Pregunta A; D2 |
| F39 | Abrir el inventario actualizado | Paso 4 |
| F40 | Armar el reporte y enviarlo | Pasos 6 y 7; D5 |
| F41 | Lo que pide el Gerente y la página 1 | Inicio y Fin |
| F42 | El documento del reporte, cuando exista | Paso 6; PM-3.2 |
| F43 | El inventario por compañía | Paso 6 |
| F44 | Quién usa los activos y el comodato | Paso 6; otros puntos de la sección 3 |
| F45 | Drones y cobertura | Paso 6; sección 8 (seguro de los drones) |
| F46 | Computadores y su asignación | Paso 6; otros puntos de la sección 3 (Colombia) |

## 11. Registro de validación

| Fecha | Quién | Qué se validó | Observaciones |
|---|---|---|---|
| — | — | Pendiente; lo valida el Project Manager | — |
