---
tipo: investigacion
estado: borrador — insumo, no decisión
fecha: 2026-12-23
proceso: 3
vigencia: vigente
---
# Cómo se podría automatizar el proceso 3: inventario de activos

Verificado el 2026-12-23 por una segunda revisión independiente: 50 afirmaciones revisadas, 47 confirmadas, 3 corregidas y 0 sin respaldo; el detalle está en verificacion.md.

Convenciones de esta nota:

- Las referencias entre corchetes, como [5], remiten a la lista de **Fuentes** del final. Todas se consultaron el 2026-12-23, salvo [49], que solo se vio en el extracto del buscador.
- Cada afirmación lleva una etiqueta: **Explícito** (lo dice la fuente oficial), **Inferido** (deducción a partir de las fuentes) o **Por confirmar** (no hay fuente o falta probarlo).
- No se propone la solución final. Por cada paso hay opciones, límites y una recomendación preliminar: automatizar, automatizar una parte o no automatizar.
- La nota no contiene datos del proceso real: ni cifras, ni nombres, ni montos.

## En cinco líneas

1. Amazon Business ya entrega, sin abrir el navegador, el dato que hoy se busca a mano: su reporte y su API de conciliación unen cada cargo de tarjeta con su número de orden, su línea de pedido y su factura, y la factura en PDF se descarga en lote o por API [5][6][8][13]. **Explícito.**
2. Automatizar el navegador en la cuenta de Amazon choca con los términos de Amazon Business, que prohíben «robots» y herramientas de extracción de datos, y además con el segundo factor. Por eso no se recomienda [17][18]. **Explícito** (términos) e **Inferido** (recomendación).
3. Partir un pedido entre dos oficinas se puede resolver con los datos de envío: dirección y país por envío, y línea y cantidad por cada línea enviada. También sirve un campo obligatorio de compañía u oficina al pagar [2][4][15]. **Explícito** (campos) e **Inferido** (uso).
4. La API de reportes tiene un campo de números de serie, pero la documentación no dice cuándo se llena. El serial debe capturarse al recibir el equipo o tomarse de la herramienta que administra los dispositivos (MDM) [2][3][23][27][30]. **Explícito** (campos) y **Por confirmar** (si Amazon llena el serial).
5. Una sola hoja de Google Sheets con clave única por unidad, listas desplegables, rangos protegidos e historial de versiones reemplaza las copias de Excel con fecha. El reporte en PDF sale de una tabla dinámica o de un script [35][36][37][39][42][43]. **Explícito** (funciones) e **Inferido** (diseño). Recomendación preliminar del proceso: **automatizar una parte**.

## Paso por paso

| Paso | Hoy | Opciones técnicas | Límites | Qué pide y a quién | Recomendación preliminar | Fuente |
|---|---|---|---|---|---|---|
| 1. Refrescar «Asset Purchases» | El asistente de IA filtra las compras de equipo del libro de gastos (Excel en Drive), que sale de la categorización de cargos. | a) Mantener la skill del asistente que lee el libro y filtra por categoría. b) Si el libro pasa a Google Sheets, leerlo con la API de Sheets. c) Para los cargos de Amazon, usar como entrada el reporte o la API de conciliación, que ya trae orden, línea, cantidad y ASIN por cargo. | Depende de la calidad de la categorización de origen. Excel de escritorio no permite coedición fuera de OneDrive o SharePoint. La API de Sheets tiene cuotas por minuto. | **Project Manager:** fijar por escrito qué categorías cuentan como activo. **TI:** acceso de servicio a la hoja. **Gerente:** aprobar el paso del libro a Sheets. | **Automatizar** (ya está en parte), con la regla de categorías explícita. | [6][7][38][39][46] |
| 2. Ubicar el pedido de cada cargo de Amazon y bajar la factura | El Project Manager entra a la cuenta, busca el pedido (la fecha del cargo no coincide con la del pedido), descarga la factura y la nombra con el número de orden. | a) **Business Analytics** (web): el reporte de conciliación une cargo y número de orden, y «Get order documents» descarga facturas en lote; se exporta en CSV y la plantilla queda guardada. b) **Reconciliation API**: `getTransactions` (fecha de la transacción, últimos cuatro dígitos, orden, línea, envío, número de factura) más **Document API** para el PDF. c) Integración con QuickBooks Online, si se usa, que importa compras con detalle por ítem. d) Automatizar el navegador. e) Leer los correos de confirmación. | a) Sigue siendo una tarea manual, aunque mensual y en lote; no se encontró una opción oficial para programar el reporte. b) Requiere registrar un perfil de desarrollador, obtener los roles que asigna Amazon y el consentimiento de un administrador de todas las entidades legales; el token es por región; la Reconciliation API está en NA solo para Estados Unidos. c) La fuente no dice si adjunta la factura; la conecta el administrador principal; importa una vez al día. d) Prohibido por los términos; además, segundo factor. e) La lectura de buzones es un frente posterior del proyecto. | **Gerente o administrador de la cuenta Business:** elegir entre reporte y API, solicitar los roles y autorizar la app. **TI:** perfil de desarrollador, app privada y guarda del token fuera del repositorio. **Project Manager:** validar el cruce por últimos cuatro dígitos y fecha. | **Automatizar una parte.** Primero, reporte de conciliación y descarga en lote (un paso guiado al mes). Después, la API si se aprueba. Sin navegador. | [5][6][7][8][9][11][12][13][17][18][20] |
| 3. Pegar el número de orden en «Amazon Purchases» y partir el pedido entre dos oficinas | Se pega a mano. Si el pedido va a dos países, se parte en dos. | a) **Reporting API**: `getShipmentReports` trae la dirección de envío con el país en ISO 3166-1, y `getShipmentLineItemReports` trae la línea y la cantidad por envío; así se parte por destino. b) Reporte «Shipments» de Business Analytics en CSV. c) Campo de **Business Order Information** obligatorio al pagar (compañía u oficina) que aparece en reportes, facturas y API. d) «Ship to multiple addresses» al comprar. | En el ejemplo oficial, la línea de envío no trae la dirección, que va en el envío; hay que unirlas por el identificador del envío. Business Order Information no está habilitado hoy para clientes que compran por punchout [15], y se captura por compra, no por unidad. «Ship to multiple addresses» se limita a un producto, a grupos con direcciones compartidas y a un máximo de 50 artículos. | **Administrador de la cuenta Business:** activar los campos de compañía y oficina como obligatorios. **Project Manager:** fijar la regla cuando la dirección no define la compañía. | **Automatizar**, si hay API o CSV de envíos. Si no, automatizar una parte con el campo obligatorio. | [2][4][13][15][16] |
| 4. Registrar una fila por unidad | El asistente escribe una fila por unidad con dueño, uso, orden, costo y garantía. | a) Script o skill que expande la cantidad de cada línea en N filas con una clave única: orden, línea de pedido y número de unidad. b) Escritura con `values.append` e `INSERT_ROWS` en Sheets. c) Para equipos de una marca con API propia, consultar la cobertura de garantía por serial (por ejemplo, la API de Apple Business). | Amazon no sabe quién usa el equipo: dueño y uso salen de la empresa, salvo que se capturen como campo al pagar. No se encontró en la documentación cómo aparece un plan de protección en los datos de la orden. | **Project Manager:** definir «dueño» (compañía) y «uso» (persona o área). **TI:** acceso de escritura a la hoja. | **Automatizar**, con la clave única para no duplicar. | [6][15][28][39] |
| 5. Corregir a mano subcategoría, estado y ubicación, y repetir hasta que no falte ninguna compra | El Project Manager corrige y vuelve a revisar. | a) Tabla de reglas: categoría de producto o código UNSPSC → subcategoría interna. b) Ubicación desde el país y la dirección del envío, o desde el campo de oficina. c) Estado inicial fijo hasta la recepción. d) Listas desplegables (validación de datos) para los tres campos. e) Control automático de «compras sin registrar»: claves del paso 3 que no están en el inventario. | El código UNSPSC no coincide por fuerza con las subcategorías internas. Sin una regla escrita, la corrección seguirá siendo manual. | **Project Manager:** escribir el catálogo de subcategorías, estados y ubicaciones, y su correspondencia. **Gerente:** aprobar el catálogo. | **Automatizar una parte:** propuesta automática y revisión humana de lo dudoso. | [2][40] |
| 6. Pedir los seriales cuando una compra mezcla unidades con y sin garantía extendida o seguro | Se piden a mano. Sin serial no se sabe qué unidad está cubierta. | a) Probar si `productDetails.serialNumbers` de la Reporting API viene lleno. b) Leer el serial desde el MDM: Intune, Autopilot (que además trae el identificador de orden de compra), Jamf o la API de dispositivos de Google. c) API de Apple Business: serial, número de orden, fecha de la orden y cobertura AppleCare. d) Servicios de TI de Amazon Business: etiqueta de activo e inscripción en el MDM antes del envío. e) Captura al recibir: escaneo del código de barras con una app (por ejemplo, AppSheet) o formulario. | El MDM solo ve equipos inscritos; monitores y periféricos quedan fuera. El escaneo en AppSheet requiere planes de pago y un móvil. El reclamo de un plan de protección comprado en Amazon pide el número de orden y la fecha; la fuente no menciona el serial. | **TI:** decir qué MDM existe y si los equipos se inscriben. **Oficina receptora:** escanear o anotar el serial al recibir. **Gerente:** política de que ningún equipo se entrega sin etiqueta y serial. | **Automatizar una parte:** captura al recibir y cruce con el MDM. No depender del serial de Amazon. | [2][3][19][22][23][25][26][27][28][30][31] |
| 7. Armar el reporte en PDF y enviarlo al Gerente | El asistente arma el PDF y se envía. | a) Tabla dinámica en la hoja (se refresca al cambiar los datos) y exportación a PDF con la API de Drive. b) Tablero en Looker Studio conectado a la hoja. c) Script del asistente que genera el PDF por compañía, categoría y país. | La exportación por API tiene un límite de 10 MB. Looker Studio conecta una sola pestaña por fuente de datos; la página de [47] ya nombra el producto «Data Studio». | **Gerente:** fijar cortes y frecuencia. **Project Manager:** revisar antes del envío. | **Automatizar** la generación. El envío, con revisión humana. | [42][43][44][47] |

**La otra oficina, que hoy no registra sus compras.** Opciones:

- Formulario de Google Forms que escribe en la misma hoja [41]. **Explícito.**
- App con escaneo de código de barras [31]. **Explícito.**
- Si compra con la misma cuenta de Amazon Business, la API de reportes trae los pedidos de todas sus entidades legales [1]. **Explícito.** Si compra en otro marketplace o región, hacen falta otro token y otra autorización [11]. **Explícito.**

Recomendación preliminar: **automatizar una parte**, con un formulario y revisión del Project Manager. **Inferido.**

## Respuestas a las preguntas

### a) Qué ofrece Amazon Business para obtener pedidos y facturas automáticamente

**Opciones oficiales**

- **Business Analytics (web, sin programar).**
  - Ofrece reportes de conciliación, pedidos (por línea), devoluciones, reembolsos, envíos y ahorros, entre otros. Se descargan en CSV, se ajustan sus columnas y se guardan como plantilla [13]. **Explícito.**
  - Sirve para «check unfamiliar or unknown charges on your credit card statement to an order ID» [13]. **Explícito.**
  - «Get order documents» descarga facturas o resúmenes de las órdenes seleccionadas, en lote [13]. **Explícito.**
  - La página comercial habla de descargar hasta 2.000 documentos de compra [14]. **Explícito.**
  - Los administradores raíz y los usuarios de finanzas ven todo; los de grupo, solo su grupo y subgrupos [13]. **Explícito.**
  - No se encontró una opción oficial para programar el envío periódico del reporte. Solo aparecen los correos mensuales automáticos de gasto [14]. **Por confirmar.**
- **Reporting API (versión 2025-06-09).**
  - Cinco operaciones: `getOrderReports`, `getOrderLineItemReports`, `getOrderReportsByPurchaseOrderNumber`, `getShipmentReports` y `getShipmentLineItemReports` [1]. **Explícito.**
  - Trae los pedidos de todas las entidades legales de la cuenta, en una ventana de búsqueda de un año (366 días entre fechas) [1][3]. **Explícito.**
  - Devuelve un máximo de 100 resultados por página, con `nextPageToken` [3][4]. **Explícito.**
  - Regiones: Norteamérica (Estados Unidos, Canadá y México), Europa (Reino Unido, Alemania, Francia, Italia, España e India) y Japón [1]. **Explícito.**
  - Requiere el rol «Amazon Business Analytics» [1][9]. **Explícito.**
- **Reconciliation API.**
  - `getTransactions` devuelve transacciones paginadas con `transactionDate`, `paymentInstrumentType`, `paymentInstrumentLast4Digits` y `invoiceNumber`. Por línea trae `orderId`, `orderLineItemId`, `shipmentId`, `asin`, `productTitle`, `itemQuantity`, `businessOrderInfo` y `purchaseOrderNumber` [6][7]. **Explícito.**
  - `getInvoiceDetailsByOrderLineItems` devuelve el identificador de la factura por línea de pedido [5]. **Explícito.**
  - Requiere el rol «Business Purchase Reconciliation». En Norteamérica solo está disponible en Estados Unidos [5]. **Explícito.**
- **Document API.**
  - Descarga facturas y notas de crédito en PDF con tres operaciones: `createReport` (pide el reporte), `getReport` (se consulta hasta que termina y devuelve el identificador del documento) y `getReportDocument` (devuelve la URL y la compresión para descargarlo). La documentación advierte que los pasos varían por región [8]. **Explícito.**
  - Necesita los identificadores que devuelve la Reconciliation API: factura, orden, envío y línea [8]. **Explícito.**
  - Usa el mismo rol que la Reconciliation API. En Norteamérica cubre Estados Unidos y Canadá [8]. **Explícito.**
- **Integraciones.**
  - **QuickBooks Online.** La app «Amazon Business Purchases» importa compras y devoluciones con descripción del producto y cantidad, y las enlaza con la cuenta bancaria o la tarjeta. Revisa la cuenta una vez al día. La conecta un administrador que entra como administrador principal de Amazon Business. La fecha de inicio de la importación no se puede cambiar [20]. **Explícito.** La fuente no dice si adjunta la factura ni si trae el número de orden. **Por confirmar.**
  - **SAP Concur Expense.** Las compras aparecen solas en los gastos del empleado. La integración se anuncia para el gasto de Amazon Business en Estados Unidos y es gratuita en el App Center de Concur (anuncio de 2021) [21]. **Explícito.**
  - **Punchout.** Amazon Business declara integración con más de 300 sistemas de compras, gastos, identidad y abastecimiento, entre ellos Coupa y Oracle [49]. **Por confirmar:** es una cifra comercial y la página no se leyó directamente.

**Requisitos de la API** [10][11][12][9]

- Cuenta de Amazon Business. **Explícito.**
- Perfil de desarrollador aprobado por Amazon Business. **Explícito.**
- Roles: se piden en el formulario y los asigna Amazon tras revisar; no se eligen solos. **Explícito.**
- App cliente con credenciales de Login with Amazon (LWA). **Explícito.**
- Consentimiento de un administrador de **todas** las entidades legales de la cuenta. **Explícito.**
- Tokens: el de acceso dura una hora; el de actualización no expira mientras no se revoque; el código OAuth dura cinco minutos. **Explícito.**
- Un token por región de marketplace. **Explícito.**
- Para uso interno existe la «private app», autoautorizada [12]. **Explícito.**
- La documentación no publica límites de velocidad; para subirlos hay que pedirlo al contacto de Amazon Business [12]. **Explícito.**
- Existe un sandbox estático para algunas APIs [12]. **Explícito.**

**Campos útiles para este proceso** [2][6]

- Número de orden y fecha de la orden. **Explícito.**
- ASIN, título, cantidad y precio unitario (el campo, no el valor). **Explícito.**
- Categoría de producto y código UNSPSC. **Explícito.**
- Dirección de envío con país, en el reporte de envíos. **Explícito.**
- Estado de recepción por línea: `receivingInfo`. **Explícito.**
- Número de orden de compra (PO). **Explícito.**
- Grupo comprador. **Explícito.**
- `businessOrderInfo`. **Explícito.**
- `productDetails.serialNumbers`. **Explícito.**
- La Reporting API no trae la factura; esta sale de la Reconciliation API y la Document API [2][5][8]. **Explícito.**

### b) ¿Amazon Business entrega números de serie?

**Lo que dice la documentación**

- El modelo de la Reporting API incluye `productDetails.serialNumbers`, descrito como «List of serial numbers associated with the product» [2]. **Explícito.**
- La guía de líneas de pedido dice que la operación sirve para «review purchase serial numbers», pero en sus dos ejemplos el campo vale `null` [3]. **Explícito.**
- En cambio, los ejemplos del modelo de la Reporting API muestran el campo lleno: dos seriales en una línea con cantidad cinco. Son ejemplos ilustrativos y no prueban que Amazon lo llene en compras reales [2]. **Explícito** (ejemplo) e **Inferido** (alcance).
- No hay una nota sobre cuándo se llena [2]. **Explícito.**
- Conclusión: no se puede contar con el serial de Amazon sin probarlo con datos reales y preguntarlo al ejecutivo de cuenta. **Por confirmar.**

**Alternativas para capturar el serial**

- **Antes del envío.**
  - Los servicios de TI de Amazon Business ofrecen etiqueta de activo, garantías extendidas del fabricante e inscripción del equipo en el MDM (Apple Business, Microsoft Autopilot o Chrome Enterprise) antes de la entrega [19]. **Explícito.**
  - Tras verificar la organización, las compras elegibles de Apple se inscriben solas en Apple Business al despacharse [19]. **Explícito.**
  - Se contratan con el ejecutivo de cuenta [19]. **Explícito.**
- **Desde el MDM, de forma automática.**
  - **Microsoft Intune.** `managedDevice` expone `serialNumber`, `manufacturer`, `model`, `userPrincipalName` y `enrolledDateTime`. El inventario se refresca cada siete días desde la inscripción [23][24]. **Explícito.**
  - **Windows Autopilot.** Expone `serialNumber` y `purchaseOrderIdentifier` [25]. **Explícito.**
  - **Jamf Pro.** El serial está en `hardware.serialNumber` del inventario de computadoras [26]. **Explícito.**
  - **Google (Cloud Identity).** La API de dispositivos expone `serialNumber`, `assetTag`, `model`, `manufacturer` y el tipo de dispositivo (Android, iOS, Windows, macOS, Linux, ChromeOS) [30]. **Explícito.**
  - **ChromeOS.** Los dispositivos admiten `annotatedAssetId` y `annotatedLocation`, y se buscan por serial [29]. **Explícito.**
  - **API de Apple Business.** Lista los dispositivos con `serialNumber`, `orderNumber`, `orderDateTime` y `purchaseSourceType` (APPLE, RESELLER o MANUALLY_ADDED), y consulta la cobertura AppleCare de cada uno: estado, inicio, fin y tipo [27][28]. **Explícito.**
- **Al recibir el equipo.**
  - Una app de AppSheet puede escanear códigos de barras con la cámara del móvil (Code 128, QR, Data Matrix y otros). Requiere los planes Core o Enterprise y no funciona en el navegador [31]. **Explícito.**
  - Un formulario de Google Forms escribe en la hoja, pero no escanea [41]. **Inferido.**
- **Garantía y seguro.**
  - El reclamo de un plan de protección comprado en Amazon pide el número de orden y la fecha de compra [22]. **Explícito.**
  - La fuente no menciona el serial. El serial sirve, sobre todo, para que la empresa sepa qué unidad física está cubierta. **Inferido.** Los requisitos de cada aseguradora: **Por confirmar.**

### c) Buenas prácticas del registro de activos

- **Inventario detallado y vigente.**
  - CIS Controls 1.1 pide un inventario «accurate, detailed, and up-to-date» de todos los activos [32]. **Explícito.**
  - Debe registrar, entre otros datos, el dueño del activo, el área, el nombre del equipo, la dirección de hardware y si está aprobado [32]. **Explícito.**
  - Debe revisarse al menos dos veces al año [32]. **Explícito.**
  - De ahí se deduce una fila por unidad física con identificador propio. **Inferido.**
- **Campos mínimos que se proponen**, como síntesis de las fuentes [32][33][48] (**Inferido**):
  - etiqueta de activo única;
  - serial;
  - descripción, marca y modelo;
  - compañía dueña;
  - responsable o usuario;
  - ubicación (oficina y país);
  - estado (en stock, asignado, en reparación, dado de baja);
  - fecha de compra;
  - número de orden y línea;
  - proveedor;
  - garantía o seguro (tipo y fin);
  - enlace a la factura.
- **Referencia de una herramienta dedicada.** Una herramienta de código abierto de gestión de activos pide como obligatorios la etiqueta, el estado y el modelo. Como opcionales admite serial, número de orden, fecha de compra, costo (el campo), meses de garantía, ubicación y proveedor [48]. **Explícito.**
- **Para seguros.**
  - FEMA recomienda un inventario detallado con descripción, año, marca y modelo, fotos o video, y guardarlo donde se pueda consultar tras un desastre [33]. **Explícito.**
  - También recomienda revisar la póliza cada año según las compras nuevas [33]. **Explícito.**
  - El serial y la factura refuerzan la prueba de propiedad. **Inferido.** Lo que exige cada aseguradora: **Por confirmar.**
- **Umbral de capitalización (solo el concepto).**
  - En Estados Unidos, la regla *de minimis* del IRS permite llevar a gasto ciertas compras de bienes tangibles por debajo de un umbral [34]. **Explícito.**
  - Exige aplicar un procedimiento contable consistente que exista desde el inicio del año fiscal, y se elige año por año [34]. **Explícito.**
  - Para el inventario, conviene registrar todos los equipos, también los que no se capitalizan, y marcar en una columna si se capitalizan. **Inferido.**
  - El umbral y la regla del otro país los fija el área contable. **Por confirmar.**

### d) Una sola copia del inventario en Google Sheets

**Funciones de la hoja**

- **Historial de versiones.**
  - Permite ver quién cambió qué, restaurar versiones anteriores y nombrar hasta 15 versiones [37]. **Explícito.**
  - Permite ver el historial de cada celda; algunos cambios, como filas borradas o fórmulas, pueden no aparecer [37]. **Explícito.**
  - Solo quien edita puede ver el historial [37]. **Explícito.**
- **Rangos protegidos.**
  - Restringen la edición a ciertas personas o muestran una advertencia antes de editar [35][36]. **Explícito.**
  - Google aclara que no son una medida de seguridad [36]. **Explícito.**
- **Validación de datos.** Admite reglas estrictas por rango [40]. **Explícito.** Su uso para listas de subcategoría, estado y ubicación: **Inferido.**
- **API de Sheets.**
  - `values.append` con `INSERT_ROWS` agrega filas sin sobrescribir [39]. **Explícito.**
  - Cuotas: 300 lecturas y 300 escrituras por minuto por proyecto, y 60 por usuario; un tiempo máximo de 180 segundos por solicitud [38]. **Explícito.**

**Frente a las copias de Excel con fecha**

- La coedición de Excel exige OneDrive o SharePoint [46]. **Explícito.**
- Drive para escritorio crea una copia aparte cuando los cambios locales no son compatibles con los de la nube [45]. **Explícito.**
- Ambas cosas explican el riesgo de perder datos con varias copias. **Inferido.**

**Cómo sincronizar con el libro de gastos sin duplicar** (**Inferido**, sin fuente específica)

- **Clave natural por unidad.** Número de orden, más identificador de línea de pedido (que crea Amazon [6]), más número de unidad.
- **Escritura idempotente.** Antes de agregar, se busca la clave; si existe, se actualizan solo los campos que vienen de Amazon y se conservan los que corrigió el Project Manager.
- **Separación de columnas.** Las columnas automáticas y las manuales se separan, y las automáticas se protegen.
- **Control de completitud.** Lista de claves de compras que no tienen fila en el inventario, que reemplaza el «repetir hasta que no quede ninguna».
- **Migración futura.** El mismo modelo con claves estables facilita pasar más adelante al módulo de inventario del ERP interno.

### e) Partir un pedido entre dos ubicaciones o compañías

**Por envío y línea de pedido**

- `getShipmentReports` trae `shippingAddress` con `countryCode` (ISO 3166-1 alfa-2) por envío [2]. **Explícito.**
- `getShipmentLineItemReports` trae `orderLineItemId`, `quantity`, `shipmentId` y `orderId` [4]. **Explícito.**
- Al unir las dos salidas por `shipmentId`, cada unidad queda con su país de destino. **Inferido.**

**Al comprar**

- Business Order Information permite definir campos como «location» o centro de costo, obligatorios o con lista de opciones (hasta 500 por campo) [15]. **Explícito.**
- Esos campos aparecen en las facturas PDF, en los reportes de Business Analytics y en la Reconciliation API [6][15]. **Explícito.**
- No se aplica a compras por punchout [15]. **Explícito.**
- Como se captura por compra, un pedido con dos destinos necesita igual el dato del envío. **Inferido.**
- «Ship to multiple addresses» envía un mismo producto a todas las direcciones de un grupo y multiplica la cantidad: un artículo, grupos con direcciones compartidas y un máximo de 50 artículos [16]. **Explícito.**
- Una práctica más simple sería pedir una orden por oficina o compañía. **Inferido.**

**Compañías distintas**

- La API trae los pedidos de todas las entidades legales de la cuenta [1]. **Explícito.**
- El esquema no tiene un campo explícito de entidad legal [2]. **Explícito.** Hay que derivarla del grupo comprador, del campo de compañía o de la dirección. **Inferido.**

### f) Generación del reporte de activos

- **Tabla dinámica en Sheets.** Filas por compañía y país, columnas por categoría; se refresca cuando cambian los datos de origen [42]. **Explícito.**
- **PDF.**
  - La API de Drive exporta una hoja de Google a PDF, con un límite de 10 MB por exportación [43][44]. **Explícito.**
  - El CSV exporta solo la primera pestaña [44]. **Explícito.**
- **Tablero de BI.** Looker Studio se conecta a una pestaña y revisa filas nuevas y valores cambiados en cada consulta [47]. **Explícito.** La página de [47] ya nombra el producto «Data Studio». **Explícito.**
- **Script del asistente.** Puede generar el mismo PDF con cortes fijos y dejarlo para revisión antes del envío. **Inferido.**

## Riesgos y límites

- **Términos de uso.**
  - Los términos de Amazon Business dicen: «You may not use data mining, robots, or similar data gathering and extraction tools in connection with Amazon Business» (sección de licencia y software; última actualización del 28 de octubre de 2026) [17]. **Explícito.**
  - Automatizar el navegador sobre la cuenta queda descartado salvo autorización expresa de Amazon. **Inferido.**
- **Segundo factor.** El inicio de sesión de Amazon usa códigos de un solo uso en dispositivos no confiables [18]. **Explícito.** Esto también impide una sesión automática estable. **Inferido.**
- **Acceso a la API.**
  - Depende de que Amazon apruebe el perfil y asigne los roles, y de que un administrador de todas las entidades legales autorice [10][11][12]. **Explícito.**
  - El token de actualización es una credencial de larga vida: no va en notas, prompts ni Git. **Inferido**, según las reglas del proyecto.
- **Cobertura regional.** La Reconciliation API en Norteamérica solo cubre Estados Unidos, y la Document API, Estados Unidos y Canadá [5][8]. **Explícito.** Si la otra oficina compra en otro marketplace, su cobertura cambia. **Por confirmar.**
- **Serial.** No hay garantía de que Amazon lo entregue [2][3]. **Explícito.** El MDM solo ve equipos inscritos. **Inferido.**
- **Datos personales.** Los roles protegen el acceso a la información de identificación personal y a otros datos sensibles [9][12]. **Explícito.** El inventario con usuarios asignados también contiene datos personales y requiere permisos por rango. **Inferido.**
- **Protección de rangos.** No es una medida de seguridad [36]. **Explícito.**
- **Cuotas.** La API de Sheets tiene límites por minuto [38]. **Explícito.** Las escrituras deben ir en lote. **Inferido.**
- **Envío de datos a servicios externos.** Cualquier integración nueva (API, BI, app de escaneo) mueve datos de la empresa a un servicio externo y requiere la autorización correspondiente. **Inferido.**

## Por confirmar

1. Si la cuenta de Amazon Business es una sola para todas las compañías y oficinas, o si la otra oficina compra en otro marketplace o fuera de Amazon.
2. Quién es el administrador de todas las entidades legales de la cuenta, condición para autorizar una app.
3. Si se prefiere el reporte web mensual (sin desarrollo) o la API (con registro y roles).
4. Si `productDetails.serialNumbers` llega lleno en compras de equipo: probarlo con una llamada real o preguntarlo al ejecutivo de cuenta.
5. Si existe un MDM (Intune, Jamf, Google u otro) y si los equipos se inscriben al recibirse.
6. Si la empresa compra equipos con planes de protección o garantía extendida, y qué pide cada aseguradora para un reclamo.
7. Si se usa QuickBooks Online con la app de Amazon Business, y si esa app trae el número de orden o la factura.
8. Si existe una opción oficial para programar el envío del reporte de Business Analytics.
9. El catálogo interno de subcategorías, estados y ubicaciones, y su correspondencia con la categoría o el código UNSPSC de Amazon.
10. La política contable de capitalización de cada país; solo el concepto, sin cifras en la documentación.
11. Cómo aparece un plan de protección en los datos de la orden: como línea aparte o asociado a la línea del equipo.
12. Los límites de velocidad de las APIs de Amazon Business, que no se publican.

## Fuentes

1. Amazon Business — Reporting API overview. https://docs.business.amazon.com/docs/reporting-api-overview — consultado el 2026-12-23.
2. Amazon Business — Reporting API v2025-06-09 model. https://docs.business.amazon.com/docs/reporting-api-v2025-06-09-model — consultado el 2026-12-23.
3. Amazon Business — Retrieving order line items. https://docs.business.amazon.com/docs/retrieving-order-line-items — consultado el 2026-12-23.
4. Amazon Business — Retrieving shipment line item reports. https://docs.business.amazon.com/docs/retrieving-shipment-line-item-reports — consultado el 2026-12-23.
5. Amazon Business — Reconciliation API overview. https://docs.business.amazon.com/docs/reconciliation-api-overview — consultado el 2026-12-23.
6. Amazon Business — Reconciliation API v1 model. https://docs.business.amazon.com/docs/reconciliation-api-v1-model — consultado el 2026-12-23.
7. Amazon Business — Retrieving business transactions. https://docs.business.amazon.com/docs/retrieving-business-transactions — consultado el 2026-12-23.
8. Amazon Business — Document API overview. https://docs.business.amazon.com/docs/document-api — consultado el 2026-12-23.
9. Amazon Business — Amazon Business API roles. https://docs.business.amazon.com/docs/amazon-business-roles — consultado el 2026-12-23.
10. Amazon Business — Onboarding overview y pasos de registro de desarrollador y creación de la app cliente. https://docs.business.amazon.com/docs/onboarding-overview — consultado el 2026-12-23.
11. Amazon Business — Onboarding Step 3: Authorize your Amazon Business API apps. https://docs.business.amazon.com/docs/generate-refresh-token — consultado el 2026-12-23.
12. Amazon Business — Frequently asked questions (API). https://docs.business.amazon.com/page/faqs — consultado el 2026-12-23.
13. Amazon — Business Analytics (ayuda). https://www.amazon.com/gp/help/customer/display.html?nodeId=201997670 — consultado el 2026-12-23.
14. Amazon Business — Amazon Business Analytics (página del producto). https://business.amazon.ca/en/solutions/spend-insights/business-analytics — consultado el 2026-12-23.
15. Amazon Business — Business Order Information. https://business.amazon.com/en/solutions/spend-insights/business-order-information — consultado el 2026-12-23.
16. Amazon Business — Ship To Multiple Addresses Update (notas de versión). https://business.amazon.com/en/release-notes/ship-to-multiple-addresses-update — consultado el 2026-12-23.
17. Amazon — Terms and Conditions for Registered Business Accounts. https://www.amazon.com/gp/help/customer/display.html?nodeId=202119380 — consultado el 2026-12-23.
18. Amazon — Fix Amazon Two-Step Verification Issues. https://www.amazon.com/gp/help/customer/display.html?nodeId=201962400 — consultado el 2026-12-23.
19. Amazon Business — IT Services. https://business.amazon.com/en/solutions/it-services — consultado el 2026-12-23.
20. Intuit QuickBooks — Connect your Amazon Business account to QuickBooks Online. https://quickbooks.intuit.com/learn-support/en-us/help-article/banking/connect-amazon-business-account-quickbooks-online/L1ULPHMnT_US_en_US — consultado el 2026-12-23.
21. SAP Concur — Amazon Business integration with Concur Expense. https://www.concur.com/blog/article/amazon-business-integration-concur-expense-saves-time-and-reduces-errors — consultado el 2026-12-23.
22. Asurion — How our claims work (planes comprados en Amazon). https://www.asurion.com/claims/amazon/ — consultado el 2026-12-23.
23. Microsoft Learn — managedDevice resource type (Microsoft Graph v1.0). https://learn.microsoft.com/en-us/graph/api/resources/intune-devices-manageddevice?view=graph-rest-1.0 — consultado el 2026-12-23.
24. Microsoft Learn — View device details (Microsoft Intune). https://learn.microsoft.com/en-us/intune/device-management/inventory-and-status/device-details — consultado el 2026-12-23.
25. Microsoft Learn — windowsAutopilotDeviceIdentity resource type. https://learn.microsoft.com/en-us/graph/api/resources/intune-enrollment-windowsautopilotdeviceidentity?view=graph-rest-1.0 — consultado el 2026-12-23.
26. Jamf — Deprecation of Classic API Computer Inventory Endpoints. https://developer.jamf.com/jamf-pro/docs/deprecation-of-classic-api-computer-inventory-endpoints — consultado el 2026-12-23.
27. Apple Developer — Apple Business API: Get Organization Devices. https://developer.apple.com/documentation/applebusinessapi/get-org-devices — consultado el 2026-12-23.
28. Apple Developer — Apple Business API: Get AppleCare coverage Information for a Device. https://developer.apple.com/documentation/applebusinessapi/get-all-applecare-coverage-for-an-orgdevice — consultado el 2026-12-23.
29. Google for Developers — Directory API: ChromeOS devices. https://developers.google.com/workspace/admin/directory/v1/guides/manage-chrome-devices — consultado el 2026-12-23.
30. Google Cloud — Cloud Identity API: devices. https://docs.cloud.google.com/identity/docs/reference/rest/v1/devices — consultado el 2026-12-23.
31. Google — AppSheet: Use a barcode scanner. https://support.google.com/appsheet/answer/10106618 — consultado el 2026-12-23.
32. Center for Internet Security — CIS Controls Assessment Specification, Control 1. https://cas.docs.cisecurity.org/en/latest/source/Controls1/ — consultado el 2026-12-23.
33. FEMA — Document and Insure Your Property (FEMA P-1097). https://www.ready.gov/sites/default/files/2020-03/ready_document-and-insure-your-property.pdf — consultado el 2026-12-23.
34. IRS — Tangible Property Final Regulations. https://www.irs.gov/businesses/small-businesses-self-employed/tangible-property-final-regulations — consultado el 2026-12-23.
35. Google for Developers — Sheets API: Named and protected ranges. https://developers.google.com/workspace/sheets/api/samples/ranges — consultado el 2026-12-23.
36. Google — Protect, hide, and edit sheets (Ayuda de Editores de Documentos). https://support.google.com/docs/answer/1218656 — consultado el 2026-12-23.
37. Google — Find what's changed in a file (historial de versiones). https://support.google.com/docs/answer/190843 — consultado el 2026-12-23.
38. Google for Developers — Sheets API usage limits. https://developers.google.com/workspace/sheets/api/limits — consultado el 2026-12-23.
39. Google for Developers — Sheets API: Read & write cell values. https://developers.google.com/workspace/sheets/api/guides/values — consultado el 2026-12-23.
40. Google for Developers — Sheets API: Data operations (validación de datos). https://developers.google.com/workspace/sheets/api/samples/data — consultado el 2026-12-23.
41. Google — Choose where to save form responses (Google Forms). https://support.google.com/docs/answer/2917686 — consultado el 2026-12-23.
42. Google — Create and use pivot tables (Google Sheets). https://support.google.com/docs/answer/1272900 — consultado el 2026-12-23.
43. Google for Developers — Drive API: files.export. https://developers.google.com/workspace/drive/api/reference/rest/v3/files/export — consultado el 2026-12-23.
44. Google for Developers — Export MIME types for Google Workspace documents. https://developers.google.com/workspace/drive/api/guides/ref-export-formats — consultado el 2026-12-23.
45. Google — Fix problems in Drive for desktop. https://support.google.com/drive/answer/2565956 — consultado el 2026-12-23.
46. Microsoft Support — Collaborate on Excel workbooks at the same time with co-authoring. https://support.microsoft.com/en-us/office/collaborate-on-excel-workbooks-at-the-same-time-with-co-authoring-7152aa8b-b791-414c-a3bb-3024e46fb104 — consultado el 2026-12-23.
47. Google Cloud — Looker Studio: Connect to Google Sheets. https://docs.cloud.google.com/looker/docs/studio/connect-to-google-sheets — consultado el 2026-12-23.
48. Snipe-IT — API reference: Create an asset. https://snipe-it.readme.io/reference/hardware-create — consultado el 2026-12-23.
49. Amazon Business — Systems integration. https://business.amazon.com/en/solutions/systems-integration — vista solo en el extracto del buscador el 2026-12-23; la página no se leyó directamente.
