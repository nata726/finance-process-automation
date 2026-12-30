---
tipo: modelo
estado: borrador
fecha: 2026-12-23
tarea: T1
vigencia: vigente
---

# T1 — Informe de inventario: modelo

**Estado:** borrador, sin validar · **Creado:** 2026-12-23

Propuesta de los cuatro modelos del **proceso actual** para la fase 2 de la [metodología](../../00-metodologia.md). No es un diseño ni propone una solución. Se apoya en el [entendimiento](1-entendimiento.md), que el Project Manager todavía no ha validado: hasta entonces todo es provisional. Las fuentes, los nombres y las etiquetas se leen igual que allí. Los identificadores R-T1, S-T1 y C-T1 son de este documento.

## 1. Modelo de proceso

El recorrido y su diagrama están en la [sección 2 del entendimiento](1-entendimiento.md#2-el-proceso-de-hoy). Aquí se separa quién hace cada etapa.

| Etapa | Qué se hace | Quién hoy | Con qué | Fuente |
|---|---|---|---|---|
| Obtener las compras | Refrescar la foto de compras de equipo desde las dos pestañas del banco | El asistente del Project Manager, con la skill `asset-purchases-sync`, a pedido; confirma el Project Manager | Libro: `Asset Purchases` | [H 10]; [V ≈29:00] |
| Obtener el detalle | En Amazon, entrar, ubicar el pedido y bajar la factura. En otros comercios, esperar el recibo de quien compró | El Project Manager, a mano; quienes compran | Amazon Business; aplicación de gastos; correo | [V 53:51], [V 58:57] |
| Desglosar | Listar los artículos del pedido y partirlo por oficina si hace falta | Su automatización lista; el Project Manager decide la partición | Libro: `Amazon Purchases` | [V 54:52], [V 56:53] |
| Registrar | Una fila por unidad | La otra herramienta de asistente; para Amazon, el Project Manager copia los artículos | Inventario: `Register` | [V 45:08], [V 48:25], [V 55:38] |
| Corregir | Subcategoría, estado y ubicación | El Project Manager | `Register` | [V 48:25] |
| Controlar | Que cada compra tenga sus filas; marcarla | El Project Manager | `Asset Purchases`, `Amazon Purchases` | [V 45:08]; [H 10] |
| Informar | Armar el PDF | La otra herramienta de asistente | `Register` → PDF | [V 58:57] |
| Entregar | Enviar el PDF al Gerente | El Project Manager | Por confirmar | [V 58:57] |

**Disparadores:** la pregunta del Gerente [V 45:08] (pantalla) y cada cargo nuevo de Amazon [V 54:52]. — Explícito

**Esperas y excepciones**

- La entrada a Amazon es con el usuario del Project Manager; otra forma no le funcionó [V 53:51]. — Explícito
- Fuera de Amazon, la compra espera el recibo de quien compró [V 58:57]. — Explícito
- La otra herramienta no puede escribir en el libro de gastos; solo informa qué filas pasarían a «Yes» [V ≈1:04:00]. — Explícito
- Si una compra mezcla unidades con garantía y sin ella, el serial queda pendiente del equipo [V 48:25]. — Explícito
- Hay dos copias del inventario en la carpeta; se elige «la de hoy» [V 45:08]; [H 1]. — Explícito

## 2. Modelo de datos

Solo nombres de archivos, pestañas y columnas. Ningún valor.

### 2.1 Fuentes

| Fuente | Qué es | Dónde vive | Quién la escribe | Formato | Sensibilidad | Fuente |
|---|---|---|---|---|---|---|
| Libro de categorización | Copia de trabajo del libro maestro, con las pestañas del banco y las de compras | `1.4.11 Financial and Expenses Reports`, dentro de la carpeta de trabajo del asistente, en el Drive sincronizado | Las skills del asistente y el Project Manager | Excel; las pestañas del banco no tienen fórmulas | Alta: cargos, titulares y tarjetas | [LLC L38], [LLC L74], [LLC L76], [LLC L116]; [V ≈34:00] |
| `Inflight_Inventory_Working_File_<fecha>.xlsx` | El inventario de activos de las tres compañías | La misma carpeta, en copias con fecha | La otra herramienta y el Project Manager; a futuro, la oficina de Colombia y el responsable de la LLC | Excel; destino: una hoja de Google | Alta: costos, seriales y personas asignadas | [H 1], [H 3]; [V 45:08], [V 48:25] |
| Facturas de Amazon | Un PDF por pedido, nombrado con el número de orden, separado por envíos | `Receipts` › `Amazon Receipts`; la carpeta padre exacta, Por confirmar | El Project Manager | PDF con texto | Media | [H 7], [H 8] |
| Recibos de otros comercios | El recibo que sube quien compró a la aplicación de gastos o envía por correo | Aplicación de gastos; correo | Quien compra | PDF | Media | [V 45:08], [V 58:57] |
| `Inflight_Fixed_Asset_Inventory_Report_<fecha>.pdf` | El reporte | Se vio en Descargas del Project Manager | La otra herramienta | PDF de cuatro secciones | Alta | [H 13]; [V 58:57] |

**Cuándo cambia cada fuente y cómo se obtiene**

- **Libro de categorización:** cuando el Project Manager sube los extractos y corre la categorización (T4) [V ≈28:00]; `Asset Purchases`, solo cuando pide refrescarla [V ≈29:00]. — Explícito; la cadencia, Por confirmar
- **Facturas de Amazon:** una por cargo, entrando a la cuenta [V 54:52]. Todas las de la carpeta tienen la misma fecha de modificación [H 7]. — Explícito; si se bajan en lote, Por confirmar
- **Recibos de otros comercios:** cuando quien compra los sube o los manda [V 58:57]. — Explícito
- **Inventario:** cuando se registran compras nuevas; cada carga deja una copia con fecha [V 45:08]; [H 1]. — Explícito que hay copias; que se haga una por carga, Por confirmar
- **Reporte:** cuando lo pide el Gerente; la frecuencia, Por confirmar (G-3.1).
- **Validaciones que ya existen:** las de la [sección 4](#4-modelo-de-control) (C-T1-01 a C-T1-06).

### 2.2 Libro de categorización

**Pestañas vistas el 21:** `P&L`, `Transactions Summary`, `ChK - Bank Transactions`, `CC - Bank T`, `Asset Purchases`, `Amazon Purchases` y `Loyalty Programs` [H 1], [H 6]. Al 2026-12-11 no existían `Amazon Purchases` ni `Loyalty Programs` [LLC L74]. — Explícito

**`CC - Bank T`, columnas que alimentan el inventario** [LLC L126]; [H 1], [H 11] — Explícito

| Columna | Uso en T1 |
|---|---|
| `New category` (J) y `Sub-Cat` (K) | Deciden si el cargo es una compra de equipo |
| `Vendor` (L) | Filtrar Amazon |
| `Country` (M) | Unidad de negocio, no geografía [LLC L157] |
| `Description3` (N) | Descripción corta; se actualiza desde `Amazon Purchases` |
| `Receipt` (P) | Marca de recibo |
| `Asset Registry` (Q) | Marca de registro (tabla G) |
| `ID PU Code` (R) | Código de pedido; en Amazon, el número de orden |
| `PO#` (S) | PO interno o «Internal» |

`ChK - Bank Transactions` no tiene `Asset Registry` ni `ID PU Code` [LLC L126–L127]. — Explícito

**`Asset Purchases`** [H 2], [H 6], [H 10] — Explícito

| Columna | Qué guarda |
|---|---|
| `Source` | Pestaña de origen: tarjeta o cuenta corriente |
| `Bank tab row` | Fila en la pestaña del banco el día de la foto; solo ubica, no es llave |
| `PIC` y `Card` | Titular y tarjeta |
| `Transaction Date` y `Post Date` | Fechas del cargo |
| `Description` y `Amount` | Descripción e importe del banco |
| `GL (New category)` y `Sub-Cat` | Cuenta de activo |
| `Vendor` y `Country` | Comercio y unidad de negocio |
| `Description3` y `Notes` | Descripción corta y preguntas del Project Manager |
| `Asset Registry` y `On Asset Registry` | Marcas de registro (tabla G) |
| `ID PU Code` | Código de pedido |
| `PO#` | PO interno o «Internal» |

Al final hay un bloque de totales por cuenta y una nota al pie que hace de regla de la skill: de dónde sale la foto, qué cuentas toma, que los importes positivos son devoluciones, que las filas se emparejan por fecha, descripción e importe, y que `ID PU Code` es el número de orden de Amazon [H 10]. — Explícito

**`Amazon Purchases`: tres listas puestas lado a lado**, no una tabla [H 8], [H 9], [H 10] — Explícito lo que se ve; que sean listas independientes, Inferido

| Bloque | Columnas |
|---|---|
| Lo que viene de `Asset Purchases` | `Excel File Order` (número de orden), `Description for expenses file`, `On Asset Registry` |
| Identificadores únicos | `Unique`, `Detail` |
| Lista de artículos | `Item`, `PO#` (número de orden), `Qty` (cuenta paquetes), `Unit price`, `In inventory`, `Note` |

### 2.3 Inventario

**Pestañas:** `Summary`, `Register`, `Companies`, `People`, `FX Rates`, `Dropdowns` y `Guide` [H 3], [H 4], [H 12]. Solo se vio `Register`. — Explícito

**`Register`, por grupos de columnas** [H 3], [H 5], [H 12] — Explícito

| Grupo | Columnas |
|---|---|
| 1. Activo y compañías | `Asset ID` (INV- y cuatro dígitos, correlativo), `Owner (bought by)`, `Used by`, `Custody basis` |
| 2. Clasificación | `Category`, `Subcat`, `(New) - Subcat`, `Item`, `Brand`, `Serial`, `Status`, `Condition note`, `Battery cycles` |
| 3. Ubicación y asignación | `Location`, `Site detail`, `Assigned to`, `Workstation` |
| 4. Costo y compra | `Purchase date`, `Vendor`, `PO / order #`, `Cost USD`, `Cost COP`, `Cost AED`, `FX rate (COP per USD)`, `Value USD`, `Useful life (yrs)` |
| 5. Garantías | `Warranty`, `Warranty end` y cuatro columnas de cobertura extendida de fabricantes |

**Valores vistos** — Explícito

| Campo | Valores |
|---|---|
| `Owner (bought by)` | Droneview Solutions FZCO, Inflight Solutions LLC, Inflight Solutions SAS, Not recorded [H 3] |
| `Custody basis` | Own use, Used by related company [H 3]; el reporte añade Comodato, Comodato to confirm y Not recorded [H 14] |
| `Status` | Active, Not stated [H 4]; el reporte muestra también Inactive [H 15] |
| `Location` | USA Office, Dubai Office, Traveling – not confirmed, Not recorded [H 3] |
| `Country` de `Asset Purchases` | USA, USA - Office, Colombia - SAS [H 2], [H 6] |
| `Asset Registry` | Yes, No, N/A [H 2] |
| `On Asset Registry` | Yes, Partially, N/A [H 2], [H 10] |
| `In inventory` | Yes [H 9] |

### 2.4 Reporte

Cuatro secciones [H 13]–[H 16]. — Explícito

| Sección | Qué trae |
|---|---|
| 1. Consolidado del grupo | Indicadores; por categoría: unidades, activas, inactivas, sin estado, valor y porcentaje; por país y compañía dueña: «Where the assets are» |
| 2. Por compañía | Una tabla por compañía con su ubicación por país; «Who uses each company's assets» (dueño, quién usa, base); una nota de comodato |
| 3. Drones y cobertura | Un dron por fila: serial, registro FAA, dueño, país, estado, valor, casco, valor asegurado y deducible |
| 4. Computadores | A quién está asignado, equipo, serial, dueño, quién lo usa, país, estado y costo |

### 2.5 Claves y nombres

- **El número de orden** se repite en `ID PU Code` del libro, en `Excel File Order` y `PO#` de `Amazon Purchases`, en `PO / order #` de `Register` y en el nombre de la factura [H 5], [H 7]–[H 10]. — Explícito lo que se ve. Que sea la llave del cruce: Inferido (S-T1-01)
- **Mismo nombre, dato distinto:**
  - `PO#`: el PO interno en el libro y el número de orden en `Amazon Purchases` [H 6], [H 9]. — Explícito
  - «Country»: unidad de negocio en el libro [LLC L157] y ubicación física en el reporte [H 13]. — Explícito
  - `ID PU Code`: número de orden de Amazon, código de pedido de otros comercios y número de tiquete en los vuelos [H 1], [H 6]. — Explícito
- **Nombres distintos, ¿mismo dato?** `Owner (bought by)` en `Register` y «Company» en el reporte [H 3], [H 14]. `Subcat` y `(New) - Subcat` [H 3]. — Por confirmar

### 2.6 Huecos

- Las listas de `Dropdowns` y las reglas de `Guide` no se vieron. — Por confirmar
- `People` y `Assigned to` llevan nombres de personas: entran en la regla de datos de [P-03](../../01-contexto/preguntas-abiertas.md). — Inferido
- `FX Rates` y las columnas de costo en otras monedas indican compras fuera de Estados Unidos. — Inferido
- `Serial` y `Warranty end` vacíos en las filas nuevas [H 5], [H 12]. — Explícito

## 3. Modelo de reglas

Cada tabla declara su política de resolución y su regla por defecto, como pide la [metodología](../../00-metodologia.md#tablas-de-decisión). Los ejemplos son sintéticos.

### Tabla A — ¿La compra entra en `Asset Purchases`?

**Política:** prioridad, de arriba abajo. **Regla por defecto:** sin clasificar → revisión del Project Manager.

| ID | Condición | Resultado | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T1-01 | Cargo de tarjeta o de cuenta corriente con cuenta 5130, 5210, 5220, 5230, 5240 o 5260 | Entra como compra de equipo | [H 10]; [LLC L305] | Explícito |
| R-T1-02 | Cargo con subcuenta 6223 | Entra | [H 10]; [LLC L305] | Explícito |
| R-T1-03 | Importe positivo en una de esas cuentas | Entra como devolución | [H 10] | Explícito |
| R-T1-04 | Cualquier otra cuenta, por ejemplo una suscripción de Amazon en 6143 | No entra | [H 12] | Inferido |
| R-T1-00 | Cargo sin cuenta o con cuenta dudosa | Revisión del Project Manager | Metodología | Propuesto |

**Ejemplo:** un cargo de un comercio de electrónica en 5220 entra (R-T1-01); el cargo mensual de una suscripción en 6143 no entra (R-T1-04).

**Cómo se refresca:** la skill empareja las filas por fecha, descripción e importe, no por número de fila, y espera la confirmación antes de escribir [H 10]; [V ≈29:00]. — Explícito

### Tabla B — ¿De dónde sale el detalle de la compra?

**Política:** prioridad. **Regla por defecto:** sin detalle → revisión del Project Manager.

| ID | Condición | Resultado | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T1-10 | Amazon, cuenta de la empresa | La factura del pedido, que baja el Project Manager; el número de orden va a `ID PU Code` | [V 53:51]; [H 7], [H 10] | Explícito |
| R-T1-11 | Amazon, cuenta personal de un empleado | Sin factura: `ID PU Code` y `On Asset Registry` en «N/A», con una nota | [H 10], [H 12] | Explícito lo que se ve; la regla, Por confirmar (PM-3.3) |
| R-T1-12 | Otro comercio | El recibo que sube o manda quien compró | [V 45:08], [V 58:57] | Explícito |
| R-T1-13 | Otro comercio sin recibo | Por confirmar | — | Por confirmar |

**Ejemplo:** un pedido de Amazon desde la cuenta de la empresa se detalla con su factura (R-T1-10); una compra en un comercio de drones espera el recibo del comprador (R-T1-12).

### Tabla C — ¿Qué pedido de Amazon corresponde a un cargo?

**Política:** recolectar los pedidos candidatos; decide el Project Manager. **Regla por defecto:** ningún pedido coincide → revisión del Project Manager.

| ID | Condición | Resultado | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T1-20 | Un pedido con el mismo total y fecha cercana, normalmente anterior al cargo | Es ese pedido | [V 53:51]; [H 6], [H 7] | Explícito el caso; el margen de días, Por confirmar |
| R-T1-21 | El pedido se cobró en varias partes o en varios envíos | Varios cargos con el mismo número de orden; una sola fila entre los identificadores únicos. Cada cargo debe ser igual a un envío o a un grupo de envíos; si no cuadra, se avisa | [H 8]; [S-activos L82, L96], [entrega del 29](../../02-entendimiento/sesiones/2026-12-29-entrega-del-project-manager.md#skill-2-compras-de-activos) | Explícito |
| R-T1-22 | La factura ya está en `Amazon Receipts` | No se baja otra vez | [V 53:51] | Explícito |
| R-T1-23 | Ningún pedido coincide | Revisión del Project Manager | — | Propuesto |

**Ejemplo:** un cargo del día 12 con el mismo total que un pedido del día 10 se une a ese pedido (R-T1-20).

**Solapes y huecos:** dos pedidos con el mismo total en fechas cercanas quedan ambiguos; no se vio cómo los separa.

### Tabla D — ¿A qué oficina y cuenta va cada parte del pedido?

**Política:** prioridad. **Regla por defecto:** no se sabe para qué oficina → revisión del Project Manager.

| ID | Condición | Resultado | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T1-30 | Todo el pedido es para una oficina | Una sola fila | — | Inferido |
| R-T1-31 | Una parte es para la oficina de Miami | Fila con «USA» y la cuenta de su tipo de equipo; en el caso visto, 5220 | [V 56:53]; [H 10] | Explícito el caso |
| R-T1-32 | Una parte es para la oficina de Colombia | Fila con «Colombia - SAS» y 5130 / 5132 | [V 56:53]; [H 10]; [LLC L157] | Explícito |

**Ejemplo:** un pedido con monitores para Miami y teclados para Colombia da dos filas con el mismo número de orden (R-T1-31 y R-T1-32).

**Solapes y huecos:** no se sabe si el Project Manager parte un cargo o asigna cargos distintos, ni qué le dice a qué oficina va cada artículo.

### Tabla E — ¿Cuántas filas se escriben en `Register`?

**Política:** prioridad. **Regla por defecto:** caso no previsto → se pregunta al Project Manager.

| ID | Condición | Resultado | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T1-40 | La compra trae varias unidades iguales | Una fila por unidad, cada una con el número de orden de su pedido | [V 48:25]; [H 5] | Explícito |
| R-T1-41 | La compra es de paquetes (cables, regletas) | Por paquete, por unidad o no entra | [H 9] | Por confirmar (PM-3.3) |
| R-T1-42 | La cantidad de la descripción no coincide con la del recibo | Se pregunta al Project Manager | [V ≈1:04:00] | Explícito el caso |
| R-T1-43 | El serial ya está en el inventario | Se anota en la nota del artículo | [H 9] | Explícito lo que se ve; quién lo detecta, Por confirmar |

**Ejemplo:** una compra de tres sillas iguales da tres filas (R-T1-40); una caja de cinco cables queda sin resolver (R-T1-41).

### Tabla F — Qué valor toma cada campo de una fila nueva

**Política:** prioridad: lo que decide el Project Manager prevalece sobre lo que propone la herramienta. **Regla por defecto:** si la herramienta no sabe el valor, pregunta antes de escribir; hoy no lo hace [V 48:25].

| Campo | Lo que propone hoy la herramienta | Lo que decide el Project Manager | Fuente | Etiqueta |
|---|---|---|---|---|
| `Owner (bought by)` | La compañía que pagó | — | [V 45:08]; [H 3] | Explícito; cuando paga una compañía y usa otra, Por confirmar |
| `Used by` y `Custody basis` | «Own use», o «Used by related company» si la usa otra compañía | — | [H 3], [H 4] | Explícito |
| `Category` | Una categoría general | La deja si no sabe el uso | [V 48:25] | Explícito |
| `(New) - Subcat` | Una subcategoría | La cambia según el uso; la división de I+D no es una subcategoría de equipo | [V 48:25]; [H 4] | Explícito |
| `Status` | «Not stated» | «Active» si sabe que está en uso; lo debería actualizar quien lo usa; un equipo dañado pasa a inactivo | [V 48:25]; [H 4] | Explícito |
| `Location` | «Not recorded» | La ubicación que conoce | [V 48:25]; [H 5] | Explícito |
| `Warranty` | La garantía solo en las filas del pedido que la pagó | — | [H 12] | Explícito |
| `Serial` | Vacío | Hace falta cuando una compra mezcla unidades con garantía y sin ella | [V 48:25]; [H 5] | Explícito |
| `Cost USD` | El costo por unidad del recibo | — | [H 12] | Explícito; que incluya la garantía cuando se pagó, Inferido |

**Ejemplo:** una cámara nueva entra con una subcategoría de I+D, estado «Not stated» y ubicación «Not recorded»; el Project Manager le pone la subcategoría de cámaras, «Active» y la oficina donde está.

### Tabla G — ¿La compra ya está en el inventario?

**Política:** Por confirmar: no se sabe qué marca manda. **Regla por defecto:** compra sin marca → revisión del Project Manager.

**Actualización (2026-12-29).** La skill entregada define cómo se calcula `On Asset Registry` a partir de `In inventory`: Yes, No, Partially, vacío o pendiente. La tabla de valores está en la [entrega del 29](../../02-entendimiento/sesiones/2026-12-29-entrega-del-project-manager.md#skill-2-compras-de-activos). — Explícito [S-activos L112–L119]. Falta la relación con `Asset Registry` y la validación del Project Manager.

| Marca | Dónde | Valores vistos | Lectura | Etiqueta |
|---|---|---|---|---|
| `Asset Registry` | `CC - Bank T` y `Asset Purchases` | Yes, No, N/A | ¿La compra es un activo que se registra? | Inferido |
| `On Asset Registry` | `Asset Purchases` y `Amazon Purchases` | Yes, Partially, N/A; la skill añade No y vacío | ¿Sus artículos ya están en el inventario? «Partially»: solo una parte, o menos unidades de las compradas | Explícito [S-activos L112–L118]; apoyo [H 5], [H 8] |
| `In inventory` | `Amazon Purchases`, por artículo | Yes; la skill añade No, Partial y N/A | ¿El artículo ya se registró en el inventario? Lo marca el Project Manager a mano | Explícito [S-activos L93, L112–L118] |

**Solapes y huecos:** no hay regla escrita (PM-3.3). La otra herramienta no puede marcar en el libro [V ≈1:04:00], y las compras del comercio A ya tenían filas en `Register` con las marcas vacías [H 5], [H 6].

### Tabla H — Reglas que aplica el reporte

**Política:** Por confirmar: las aplicó la herramienta al redactar, y nadie las explicó en la sesión.

| Regla | Lo que dice el reporte | Fuente | Etiqueta |
|---|---|---|---|
| Pertenencia | Cada compañía tiene lo que pagó, según la columna «Company» | [H 14] | Explícito; que «Company» sea `Owner (bought by)`, Por confirmar |
| Comodato | Lo que la LLC compró para que lo use la SAS en Colombia sigue en los libros de la LLC, prestado en comodato; una parte está «to confirm» | [H 14] | Explícito; quién fijó la regla, Por confirmar |
| Valor | Costo de adquisición sin depreciar; las unidades sin costo hacen que el total quede corto | [H 13] | Explícito |
| Cobertura de drones | Casco solo para los drones de una cotización; los demás, responsabilidad civil | [H 15] | Explícito; contradice al blueprint [LLC L342–L346] |
| Ubicación | Por país; la oficina solo aparece en la nota de los computadores | [H 16] | Explícito |

## 4. Modelo de control

**Autonomía hoy, por etapa**

| Etapa | Qué pasa hoy | Quién aprueba |
|---|---|---|
| Obtener | La skill refresca las compras a pedido; las facturas de Amazon, a mano; los recibos, de terceros | El Project Manager confirma lo que escribe la skill [V ≈29:00] |
| Analizar | La automatización desglosa los pedidos; el Project Manager une cargo y pedido | El Project Manager |
| Decidir | La herramienta propone dueño y clasificación; el Project Manager decide subcategoría, estado, ubicación y partición | El Project Manager |
| Ejecutar | La herramienta escribe `Register` y el PDF; el Project Manager marca y envía | El Project Manager. Si revisa el texto del reporte antes de enviarlo: Por confirmar |

**Controles que existen hoy**

| ID | Control | Fuente | Etiqueta |
|---|---|---|---|
| C-T1-01 | La skill propone el cambio y espera confirmación | [V ≈29:00] | Explícito |
| C-T1-02 | La otra herramienta no puede escribir en el libro de gastos | [V ≈1:04:00] | Explícito |
| C-T1-03 | Las filas de la foto se emparejan por fecha, descripción e importe, no por número de fila | [H 10] | Explícito |
| C-T1-04 | No se baja dos veces la misma factura | [V 53:51] | Explícito |
| C-T1-05 | Un aviso marca seriales repetidos en el inventario | [H 9] | Explícito; quién lo pone, Por confirmar |
| C-T1-06 | El Project Manager revisa a mano cada fila nueva y que no falte ninguna compra | [V 45:08], [V 48:25] | Explícito |

**Qué no se hace solo hoy:** enviar el reporte al Gerente, decidir la subcategoría, el estado y la ubicación, y partir un pedido entre oficinas. Lo hace o lo aprueba el Project Manager [V 48:25], [V 56:53], [V 58:57]. — Explícito

**Evidencia que queda:** las facturas en `Amazon Receipts`, con el número de orden por nombre; las copias con fecha del inventario; las marcas del libro y el PDF [H 1], [H 7], [H 13]. — Explícito

**Riesgos que ya se ven**

- Copias del inventario con fecha: riesgo de perder datos al sincronizar [H 1]; [LLC L182], [LLC L203]. — Explícito
- La foto estática se queda atrás, y la columna que ubica la fila en la pestaña del banco se desfasa [H 10], [H 12]; [LLC L133]. — Explícito
- La entrada a Amazon depende de la sesión del Project Manager ([P-59](../../01-contexto/preguntas-abiertas.md)). — Explícito
- El reporte habla en primera persona de la herramienta y llega así al Gerente [H 15]. — Inferido: que no se edita antes de enviarlo
- El reporte mostrado era anterior a la carga de ese día [H 13]; [V ≈1:04:00]. — Inferido
- El reporte y el registro de seguros no dicen lo mismo sobre la cobertura de los drones [H 15]; [LLC L342–L346]. — Explícito
- El naranja del libro tiene varios sentidos [LLC L82], [LLC L254], [LLC L285]; [V ≈30:00]. — Explícito

## 5. Supuestos

| ID | Supuesto | Cómo se confirma |
|---|---|---|
| S-T1-01 | El número de orden es la llave entre una compra y sus filas del inventario | PM-3.4 |
| S-T1-02 | La skill que en el video llamó «expense, assets, update» es `asset-purchases-sync` | PM-3.2 |
| S-T1-03 | La nota al pie de `Asset Purchases` describe lo que hace hoy la skill | PM-3.2: su `SKILL.md` |
| S-T1-04 | `Asset Registry` dice si la compra es activo y `On Asset Registry` si ya está registrada | PM-3.3 |
| S-T1-05 | Las compras del comercio A y el pedido de Amazon que se vieron representan lo habitual | El Project Manager recorre compras reales (PM-3.1) |
| S-T1-06 | El formato del reporte se mantiene: «ya la lógica está» [V 1:00:45] | G-3.1 |

## 6. Qué falta para validar este modelo

- [ ] El Project Manager valida el [entendimiento](1-entendimiento.md) con tres a cinco compras reales, una de ellas excepcional (PM-3.1).
- [ ] El Project Manager comparte la skill, la automatización de `Amazon Purchases` y las instrucciones de la otra herramienta (PM-3.2). Se auditan como pide la metodología, y sus reglas reemplazan las inferidas aquí.
- [ ] El Project Manager define las marcas, los paquetes y las compras desde cuentas personales (PM-3.3): se completan las tablas B, E y G.
- [ ] Una copia de solo lectura de `Guide` y `Dropdowns`: se completan las listas de la tabla F.
- [ ] Tecnología responde TI-3.1 a TI-3.3 ([P-59](../../01-contexto/preguntas-abiertas.md), [P-60](../../01-contexto/preguntas-abiertas.md)).
- [ ] El Gerente confirma el formato y la frecuencia (G-3.1).
- [ ] Se arma el conjunto de referencia, fuera del repositorio.
