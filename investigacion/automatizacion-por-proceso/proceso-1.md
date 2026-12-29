---
tipo: investigacion
estado: borrador — insumo, no decisión
fecha: 2026-12-23
proceso: 1
vigencia: vigente
---

# Cómo se podría automatizar el proceso 1: recibos pendientes por titular

Verificado el 2026-12-23 por una segunda revisión independiente: 39 afirmaciones revisadas, 35 confirmadas, 4 corregidas y 0 sin respaldo; el detalle está en verificacion.md.

> Alcance: investigación técnica con fuentes públicas oficiales para responder a la pregunta del Gerente «How many receipts pending by cardholder as of today». No propone la solución final: presenta opciones por paso, sus límites y una recomendación preliminar.
>
> Etiquetas: **Explícito** (lo dice la fuente), **Inferido** (deducción de esta investigación) y **Por confirmar** (sin fuente o sin dato). Los números entre corchetes remiten a la lista de fuentes del final; todas se consultaron el 2026-12-23.
>
> Ningún dato del proceso, de la empresa ni de personas se usó en las búsquedas. El documento no contiene cifras financieras.

## En cinco líneas

1. Las herramientas comerciales documentadas emparejan recibo y cargo por importe, fecha y comercio, con ventanas de uno a tres días; de las tolerancias, solo se publica la de cambio de moneda de Expensify. Las que precisan la fecha comparan la del recibo o de la compra, no la de subida [1][2][3][6][10] (Explícito; la generalización es Inferida).
2. Los dolores del ERP (fecha de subida, ventana corta, comercio que no coincide, importes distintos aceptados, id interno en lugar del PO) tienen técnicas conocidas: extraer fecha y total del recibo, puntuar candidatos en una ventana más amplia y normalizar el comercio con los campos de Plaid, coincidencia difusa y una lista de alias [13][15][17][18] (Inferido).
3. El reporte por titular puede calcularse desde la fuente si el ERP expone, por cargo, titular, tarjeta, fechas, importe, comercio y estado del recibo; el alcance del MCP de lectura sigue por confirmar (Por confirmar).
4. Recolectar recibos por reenvío o por la API del buzón es viable, pero usa permisos restringidos y es un frente posterior del proyecto; los portales con segundo factor necesitan a una persona en el bucle [28][30][32] (Explícito e Inferido).
5. Recomendación preliminar: **automatizar una parte**: calcular el estado, proponer un candidato con evidencia para cada naranja y armar el reporte. La confirmación de los casos dudosos y el envío al Gerente quedan con el Project Manager (Inferido).

## Paso por paso

| Paso | Hoy | Opciones técnicas | Límites | Qué pide y a quién | Recomendación preliminar | Fuente |
|---|---|---|---|---|---|---|
| **1. Exportar los gastos del ERP** | El Project Manager exporta en CSV los gastos de la compañía y los deja en la carpeta de trabajo. | (a) MCP de lectura del ERP consultado por el asistente del Project Manager. (b) API o exportación programada que prepare TI. (c) Automatización del navegador (Playwright) que descarga el CSV con la sesión del Project Manager. (d) Seguir con la exportación manual y el lector que ya existe en el laboratorio. | La especificación de MCP recomienda (SHOULD) que siempre haya una persona en el bucle con capacidad de negar las invocaciones, y exige (MUST) que el cliente trate las anotaciones de una herramienta (por ejemplo, «solo lectura») como no confiables si el servidor no lo es [35] (Explícito). El archivo de sesión del navegador contiene cookies con las que se puede suplantar al usuario y no debe versionarse [32] (Explícito). El alcance del MCP no se conoce (Por confirmar). | **TI:** listar las herramientas y los campos del MCP, sus filtros (fecha, titular, estado del recibo) y si existe una exportación programable. **Project Manager:** confirmar qué columnas usa hoy. **Gerente:** nada. | **Automatizar** por MCP o API si TI confirma los campos; mientras tanto, mantener la exportación manual con el lector existente. | [32][35]; alcance del MCP: Por confirmar |
| **2. Conciliar contra el libro de gastos** | El asistente cruza la exportación con el libro de gastos (Excel/Drive). Si un PO del ERP choca con el del libro, pregunta y el Project Manager decide. | (a) Script determinista con las reglas en una tabla de decisión; el cruce por importe exacto y fecha del documento ya existe en el laboratorio. (b) Skill del asistente que corre el script, explica cada conflicto y pide la decisión. (c) Lectura directa del libro desde su ubicación (formato y acceso por confirmar). | Como el ERP pone un id interno donde va el PO, ninguna regla puede decidir cuál es el correcto: la decisión es humana (Inferido). Plaid crea una transacción nueva cuando un cargo pasa de pendiente a publicado y la enlaza con `pending_transaction_id` [14] (Explícito); si se usa el id del cargo como clave sin ese enlace, se duplican cargos (Inferido). | **TI:** separar el PO del id interno en el ERP. **Project Manager:** fijar la regla para cada tipo de conflicto de PO (cuál prevalece y cuándo se pregunta). **Gerente:** nada. | **Automatizar una parte:** el cruce y la detección de conflictos; la decisión sobre el PO queda en el Project Manager. | [14]; regla de PO: Por confirmar |
| **3. Marcar estados y armar el reporte del día y la lista para TI** | Colores en el libro: rosado = sin recibo; verde = con recibo; naranja = revisar con TI. | (a) Script que guarda el estado como dato, en una columna, y aplica el color solo como vista. (b) Skill del asistente que arma el reporte del día y la lista para TI a partir de ese estado. (c) Recuento por titular y mes que ya existe en el laboratorio. | Un color no se puede consultar ni auditar: si alguien lo cambia a mano, no queda constancia de quién lo cambió ni cuándo (Inferido). | **Project Manager:** validar la tabla de decisión de los tres estados. **TI:** confirmar el formato de la lista que recibe. **Gerente:** nada. | **Automatizar.** | Inferido (sin fuente externa) |
| **4. Revisar cada naranja** | El Project Manager busca a mano el recibo y el cargo en el ERP. | (a) Emparejamiento por puntaje: importe con tolerancia definida, fecha del recibo extraída con una ventana más amplia y comercio normalizado (`merchant_name`, `counterparties` y `website` de Plaid, coincidencia difusa y lista de alias) [13][15][17]. (b) Extracción del recibo: texto del PDF, OCR local u OCR en la nube [18][21][23][25][26]. (c) MCP del ERP para traer el recibo y el cargo de cada naranja. (d) Automatización del navegador sobre las pantallas del ERP. (e) No automatizar la decisión. | Dos cargos del mismo comercio, por el mismo importe y en días contiguos, pueden emparejarse con el cargo equivocado [3] (Explícito). El cargo pendiente de un restaurante puede no incluir la propina [14] (Explícito). La extracción comete errores, y enviar recibos a un servicio en la nube requiere la autorización de la pregunta abierta P-03 [20][22][24] (Explícito sobre los servicios; Inferido sobre el proyecto). | **Project Manager:** fijar las tolerancias aceptables (días, diferencia de importe, propinas, moneda) y, al principio, confirmar cada propuesta. **TI:** dar acceso de lectura al recibo y al cargo por su id. **Gerente:** nada. | **Automatizar una parte:** el sistema propone un candidato con su evidencia y su puntaje, y el Project Manager confirma. Medir los aciertos antes de permitir cierres automáticos. | [3][13][14][15][17][18][21][23] |
| **5. Devolver a verde y avisar a TI** | Si están el recibo y el cargo, el Project Manager lo devuelve a verde y avisa a TI; se repite por cada naranja. | (a) Script que cambia el estado y registra quién confirmó y cuándo. (b) Skill que redacta un aviso a TI que agrupa todos los casos, en lugar de uno por caso. (c) Corregir el registro en el ERP: no es posible con un MCP de solo lectura (Por confirmar). | Con un MCP de lectura, la corrección del ERP sigue en manos de TI (Inferido). Enviar correos con la API de Gmail requiere el permiso `gmail.send`, clasificado como sensible [28] (Explícito). | **TI:** definir el canal y el formato del aviso; a mediano plazo, corregir las reglas del ERP (fecha del recibo, ventana, comercio, importe, PO). **Project Manager:** aprobar el aviso antes de enviarlo. **Gerente:** nada. | **Automatizar una parte:** el cambio de estado y el borrador del aviso; el envío lo decide el Project Manager. | [28] |
| **6. Actualizar el reporte del día** | Si algo cambió, el asistente actualiza el reporte del día. | Script que recalcula todo el reporte desde los datos cada vez que cambia un estado, de modo que repetirlo da el mismo resultado; la skill del asistente lo dispara. | Si el reporte se edita a mano, el recálculo borra esos cambios (Inferido). | **Project Manager:** no editar el reporte a mano; los cambios se hacen en el estado. **TI y Gerente:** nada. | **Automatizar.** | Inferido |
| **7. Enviar el reporte al Gerente** | Se envía al Gerente el reporte por titular, con detalle por mes. | (a) Generar el reporte con el recuento por titular y mes que ya existe. (b) Envío automático por correo. (c) Envío manual tras la revisión del Project Manager. | Hoy el reporte sale del libro y no del ERP: son dos fuentes que pueden divergir (Inferido). El envío automático requiere un permiso sensible [28] (Explícito) y saca la revisión humana de un documento que va a la gerencia (Inferido). | **Gerente:** definir qué cuenta como «pendiente a hoy» (fecha de corte, mes según la fecha de la transacción, casos exentos) y el formato. **Project Manager:** revisar antes de enviar. **TI:** nada en esta fase. | **Automatizar la generación**; el envío sigue manual por ahora. | [28]; definición: Por confirmar |
| **Transversal: recolección de recibos** | Los recibos llegan por correo o se descargan de portales de proveedores, con login y a veces un código por correo. En el laboratorio existe la descarga de facturas de un proveedor. | (a) Filtro de Gmail que reenvía los recibos a un buzón dedicado [31]. (b) Lectura del buzón con la API de Gmail, con permiso de solo lectura y consultas `q` [28][29]. (c) API de facturas del proveedor, donde exista; por ejemplo, `GetInvoicePDF` [33]. (d) Envío de facturas por correo configurado en el portal del proveedor; por ejemplo, las preferencias de facturación [34]. (e) Automatización del navegador con sesión guardada, en la que una persona ingresa el código [32]. | `gmail.readonly` y `gmail.metadata` son permisos restringidos [28]. Las apps internas no requieren verificación, pero el administrador puede bloquear cualquier app [30]. Solo se admite una dirección de reenvío por usuario, y el administrador puede limitarla a direcciones internas [31] (Explícito). Leer buzones es un frente posterior del proyecto. Guardar la semilla del segundo factor equivale a guardar una credencial (Inferido). | **Project Manager:** listar los proveedores, cómo llega cada recibo y qué segundo factor usa cada portal. **TI o administración de Workspace:** buzón dedicado y política de reenvío. **Gerente:** autorizar el alcance. | **Automatizar una parte:** primero la API o el envío por correo donde existan; el navegador, solo con una persona en el bucle para el código; la lectura del buzón, cuando ese frente esté autorizado. | [28][29][30][31][32][33][34] |

## Respuestas a las preguntas (a) a (e)

### (a) Cómo emparejan recibo y cargo las herramientas comerciales

Solo se incluye lo que cada proveedor publica.

| Herramienta | Campos | Ventana de días | Importe, propina y moneda | Si no empareja | Etiqueta | Fuente |
|---|---|---|---|---|---|---|
| Expensify | Importe, fecha y moneda; además, debe existir una sola coincidencia posible. | Las fechas deben coincidir. Espera hasta siete días a que se importe el cargo. Una sección de la página cuenta ese plazo desde el escaneo y otra desde la fecha del gasto. | Importe exacto o dentro de una tolerancia permitida (la página no publica su valor). Si la moneda difiere, la diferencia de cambio puede ser de hasta cinco por ciento. Editar el gasto antes de que llegue el cargo impide la fusión automática. | Fusión manual. | Explícito; valor de la tolerancia y punto de partida del plazo: Por confirmar | [1] |
| Ramp | El importe debe coincidir y, además, la fecha **o** el comercio. Para elegir el cargo usa importe, comercio, fecha de la transacción y datos de la tarjeta. | Un recibo fechado hasta un día calendario antes o después de la transacción cuenta como coincidencia de fecha. | Las páginas consultadas no documentan tolerancia de importe, propinas ni moneda. Advierten que dos cargos del mismo comercio, por el mismo importe y en días contiguos, pueden emparejarse mal. | Marca «Not auto-verified»; el recibo se adjunta a mano o se corrige. | Explícito | [2][3] |
| Brex | Comercio, importe y fecha de compra: basta con que coincidan dos de los tres. | Empareja en minutos y solo toma recibos de correo con menos de dos meses de antigüedad. | La validación es de «mejor esfuerzo»; no documenta propinas ni moneda. | Quedan en «unmatched receipts», donde se emparejan a mano o se pide reembolso. Ofrece además una API para subir un recibo y emparejarlo [8]. | Explícito | [6][7][8] |
| SAP Concur | Nombre del comercio, fecha, importe y moneda. | La fuente consultada no la publica. | Si alguno de los cuatro campos difiere, no empareja. Tampoco empareja si el recibo o el cargo ya están en un informe. | Emparejar a mano o pedir al comercio un recibo corregido. | Explícito (artículo del administrador de la comunidad, 2021); ventana: Por confirmar | [9] |
| Zoho Expense | Fecha e importe exacto, al emparejar un cargo de tarjeta corporativa con un gasto existente. | Tres días antes o después. | Importe exacto. No aplica a tarjetas personales. | Crea un gasto con los datos del cargo. | Explícito para cargo contra gasto; regla del recibo escaneado: Por confirmar | [10] |
| Navan | Datos del comercio, momento de la transacción e itinerario del viaje. | No publicada. | No publicada. | No publicada. | Explícito (blog del proveedor); detalle: Por confirmar | [11] |
| QuickBooks Online | Extrae los datos del recibo, muestra cuántas transacciones existentes coinciden y la persona elige la coincidencia. | No publicada. | No publicada. | El recibo queda para revisión. | Explícito; campos: Por confirmar | [12] |

Lectura para el proceso 1 (Inferido, salvo donde se cita):

- El importe es el ancla en todas las herramientas. Ramp y Zoho lo exigen exacto; Expensify lo acepta exacto o dentro de una tolerancia, y Brex acepta un importe distinto solo si coinciden comercio y fecha. Que el ERP acepte importes distintos sin una regla explícita se aparta de esta práctica.
- Ramp habla de la fecha del recibo y Brex de la fecha de compra [2][3][6] (Explícito). Usar la fecha de subida explica parte de los falsos faltantes.
- Las ventanas documentadas van de uno a tres días [3][10], y Expensify además espera siete días a que llegue el cargo [1] (Explícito). Una ventana de dos días es razonable si se compara la fecha correcta. El problema principal parece ser la fecha usada, no el ancho de la ventana.
- Propinas: el cargo pendiente puede no incluirla y el publicado sí [14]. Los extractores devuelven la propina por separado (`GRATUITY`, `tip_amount`, `Tip`) [18][21][23] (Explícito). Así se puede comparar el cargo con el total o con el total sin propina.
- Moneda: entre las páginas consultadas, solo Expensify documenta una tolerancia de cambio [1].
- Todas dejan un camino manual para lo que no empareja, lo que encaja con mantener al Project Manager en la decisión.
- Ramp empareja las fotos del teléfono en el propio dispositivo y solo sube el recibo cuando la persona lo confirma [5] (Explícito). Es un patrón de privacidad aplicable al proyecto: emparejar en local y compartir solo lo confirmado.

### (b) Normalización del nombre del comercio

- **Plaid Transactions** (Explícito [13]):
  - `merchant_name` es el nombre del comercio enriquecido por Plaid a partir de `name`.
  - `original_description` es el texto original de la entidad financiera; solo se devuelve si se pide con `include_original_description`.
  - `merchant_entity_id` es un id estable del comercio.
  - `counterparties` trae `name`, `type` (merchant, marketplace, payment_app, payment_terminal, financial_institution, income_source), `website`, `logo_url`, `entity_id` y `confidence_level`.
  - Valores de `confidence_level`: VERY_HIGH (más de 98 % de confianza), HIGH (más de 90 %), MEDIUM, LOW (no reconoce la contraparte y devuelve un nombre limpiado de la descripción) y UNKNOWN.
  - También hay `website` y `logo_url` a nivel de transacción.
- **Plaid Enrich** (Explícito [15]):
  - Sirve para transacciones que no vienen de Plaid.
  - Pide `description`, `amount`, `direction`, `iso_currency_code` e `id` y, a nivel de solicitud, el `account_type` obligatorio [15]; recomienda `location`, `mcc` y `date_posted`.
  - Acepta hasta 100 transacciones por solicitud y solo opera en Estados Unidos y Canadá.
  - Devuelve comercio, logo, sitio web, id de entidad, contrapartes, categoría y ubicación.
  - Si el ERP ya lee los cargos con Plaid Transactions, Enrich no haría falta (Inferido). Contrato y condiciones: Por confirmar.
- **Señales cruzadas** (Inferido):
  - El `website` de Plaid puede compararse con el `VENDOR_URL` que extrae Textract [18] o con el dominio del remitente del correo.
  - Si la contraparte es de tipo `marketplace` o `payment_app`, la descripción bancaria muestra a un intermediario y el recibo, al vendedor final. Entonces conviene comparar con las dos contrapartes.
- **Coincidencia difusa:** RapidFuzz es una biblioteca de Python con licencia MIT para comparar cadenas y encontrar la más parecida en una lista. Ofrece medidas como `ratio`, `partial_ratio`, `token_sort_ratio` y `WRatio`, y un preprocesamiento (`default_process`) que, por ejemplo, ignora mayúsculas [17] (Explícito). Los umbrales deben calibrarse con datos sintéticos (Por confirmar).
- **Lista de alias** (Inferido): una tabla que mantiene el Project Manager y relaciona descripción bancaria, nombre en el recibo y `entity_id`. Crece con cada confirmación del paso 4. Ramp pide reenviar el correo original y recibe los formatos que no reconoce para mejorar la detección [3] (Explícito), lo que sugiere que también mantiene reglas por remitente (Inferido).

### (c) Extracción de fecha, total y comercio del recibo

| Opción | Qué devuelve | Precisión documentada | Privacidad | Fuente |
|---|---|---|---|---|
| PDF con texto (pypdf) | El texto de cada página. En un escaneo el texto puede salir vacío. Para PDF nacidos digitales, la documentación desaconseja pasarlos por OCR. | Sin métricas. | Local (Inferido). | [25] Explícito |
| OCR local (Tesseract) | Texto. La calidad depende de la resolución (al menos 300 dpi), la binarización y la inclinación. | Sin métricas por campo. | No sale del equipo (Inferido: la página no lo dice). | [26] Explícito |
| Amazon Textract AnalyzeExpense | Campos normalizados: `VENDOR_NAME`, `INVOICE_RECEIPT_DATE`, `TOTAL`, `GRATUITY`, `PO_NUMBER` y `VENDOR_URL`, entre otros. Detecta el comercio aunque solo aparezca en el logo. | No publica una tasa de aciertos; da un puntaje de confianza por campo. | Los servicios de IA de AWS pueden guardar y usar el contenido para mejorar el servicio, incluso en otra región, salvo que se excluya con una política de AWS Organizations [20]. La página de protección de datos remite a las preguntas frecuentes de privacidad [19]. | [18][19][20] Explícito |
| Azure Document Intelligence (`prebuilt-receipt`) | `MerchantName`, `TransactionDate`, `Total`, `Tip`, `Subtotal` y `TotalTax`; son nombres de la versión 2.1, y el esquema vigente se publica aparte. Acepta PDF e imágenes. | La página no publica una tasa. | Procesa en la región del recurso. Guarda la entrada y el resultado 24 horas, no los usa para otro fin y se pueden borrar antes [22]. | [21][22] Explícito |
| Google Document AI (Expense parser) | `receipt_date`, `supplier_name`, `total_amount`, `tip_amount`, `currency`, `credit_card_last_four_digits` y líneas de detalle. Entre los idiomas está el español. | Sin métricas. | No usa datos de clientes para entrenar sus modelos. En línea procesa en memoria; por lotes borra el documento al terminar, con un respaldo de un día [24]. | [23][24] Explícito; la página marca versiones descontinuadas en EE. UU. y la UE, así que la disponibilidad está Por confirmar |
| Modelo de lenguaje con visión usado por un asistente de IA | No se investigó aquí. | Por confirmar. | Mismo límite de envío a terceros (P-03). | Por confirmar |

- **Referencia pública de precisión:** la competencia ICDAR 2019 SROIE creó un conjunto de 1000 recibos escaneados, con tareas de localización de texto, OCR y extracción de información clave [27] (Explícito). Sirve para comparar métodos, pero no garantiza la precisión con recibos propios (Inferido).
- **Para el proceso 1** (Inferido):
  - Bastan fecha, total y comercio; cuando aparezcan, también la propina y los últimos dígitos de la tarjeta. Esos dígitos sirven para enlazar el recibo con el titular [23].
  - Orden sugerido: texto del PDF, luego OCR local y, solo con autorización P-03, un servicio en la nube, probado antes con datos sintéticos.

### (d) Recolección de recibos

- **Reenvío a un buzón** (Explícito):
  - Brex recibe recibos reenviados desde una dirección vinculada a la cuenta. Su complemento de Google Workspace marca los correos con palabras como «payment», «receipt» o «invoice» y los reenvía cada hora [6].
  - Ramp pide reenviar el correo original y no una cadena de reenvíos, porque los reenvíos múltiples pierden datos [3].
  - QuickBooks exige enviar desde el correo con el que se inicia sesión [12].
  - En Gmail, un filtro puede reenviar solo ciertos mensajes. La dirección de destino debe verificarse, cada usuario admite una sola dirección de reenvío y el administrador puede permitir el reenvío a cualquier dirección o solo a direcciones internas [31].
- **Lectura por API de Gmail** (Explícito):
  - `gmail.readonly` («ver mensajes y configuración») y `gmail.metadata` (etiquetas y encabezados, sin el cuerpo) son permisos restringidos.
  - Un permiso restringido exige verificación de la app, y una evaluación de seguridad si los datos se guardan o se transmiten desde servidores [28].
  - Una app interna de Workspace no requiere verificación, pero el administrador puede bloquear cualquier app [30].
  - El parámetro `q` admite la mayor parte de la sintaxis de búsqueda de Gmail. Las fechas se interpretan a medianoche en la zona horaria del Pacífico, y la API no expande alias [29].
  - Patrón comercial: Ramp lee solo correos con forma de recibo, con acceso de solo lectura, y al conectarse revisa unos siete días hacia atrás [4].
- **Límite del proyecto:** la lectura de buzones es un frente posterior, y que un correo esté asociado a un login no autoriza a leer su bandeja.
- **Portales de proveedores** (Explícito):
  - Algunos ofrecen una API de facturas. Por ejemplo, `GetInvoicePDF` devuelve una URL prefirmada con vencimiento y requiere el permiso `invoicing:GetInvoicePDF` [33].
  - Otros permiten recibir la factura en PDF por correo en los contactos de facturación [34].
  - Esto no garantiza que los proveedores del proceso ofrezcan lo mismo: hay que revisarlo proveedor por proveedor (Por confirmar).
- **Segundo factor:**
  - Playwright reutiliza una sesión autenticada (`storageState`). Ese archivo contiene cookies con las que se puede suplantar al usuario, no se versiona y se borra cuando vence; la documentación no trata el segundo factor [32] (Explícito).
  - Leer automáticamente un código que llega por correo exige leer el buzón, que es un frente posterior (Inferido).
  - Guardar la semilla de un segundo factor es guardar una credencial, cosa que las reglas del proyecto no permiten (Inferido).
  - Opción realista: el navegador se detiene y el Project Manager ingresa el código (Inferido).

### (e) Reporte de recibos pendientes por titular calculado desde el ERP

Toda esta sección es **Inferida** de las prácticas anteriores, salvo donde se cita.

| Dato mínimo | Para qué | Origen supuesto | Etiqueta |
|---|---|---|---|
| Id estable del cargo y su enlace pendiente → publicado | No duplicar cargos | `transaction_id` y `pending_transaction_id` de Plaid [14] | Explícito sobre Plaid; el uso es Inferido |
| Titular (id y nombre) | Agrupar el reporte | Relación tarjeta → titular en el ERP; `account_owner` es el campo previsto para subcuentas (varias tarjetas en una cuenta) [13] | Por confirmar: el `mask` de Plaid puede repetirse entre cuentas y `account_owner` no suele venir poblado [13][16] |
| Tarjeta (últimos dígitos) | Enlazar cargo, recibo y titular | ERP o `mask` de Plaid [16]; el recibo puede traer los últimos cuatro dígitos [23] | Inferido |
| Fecha de autorización y fecha de publicación del cargo | Mes del reporte y ventana de emparejamiento | `authorized_date` y `date` de Plaid [13] | Explícito sobre Plaid |
| Importe y moneda | Emparejar | ERP | Inferido |
| Comercio: descripción original, nombre normalizado e id de entidad | Emparejar | `original_description`, `merchant_name` y `merchant_entity_id` de Plaid [13] | Explícito sobre Plaid; si el ERP los guarda: Por confirmar |
| Estado del recibo: sin recibo, con recibo, en revisión o exento | Contar pendientes | ERP y reglas | Inferido |
| Recibo: id, fecha extraída, total, propina, fecha de subida y origen (correo, portal o subida manual) | Emparejar y auditar | ERP y extracción | Inferido |
| PO separado del id interno | Conciliar con el libro | ERP (cambio que se pediría a TI) | Inferido |
| Método de emparejamiento, puntaje, quién confirmó y cuándo | Trazabilidad | Dato nuevo | Inferido |
| Fecha de corte | Responder «as of today» | Parámetro del reporte | Inferido |

- **Regla de cálculo propuesta para validar** (Inferido): un cargo está pendiente si está publicado (no pendiente en el banco), no tiene recibo emparejado y confirmado, no está exento y su fecha de transacción es anterior o igual a la fecha de corte. El reporte agrupa por titular y detalla por mes de la fecha de transacción.
- **Condición para dejar el libro como fuente** (Inferido): que TI corrija las reglas del ERP (fecha del recibo, ventana, comercio, importe y PO). A partir de ahí, el reporte puede leer el ERP y el libro pasa a ser un control.

## Riesgos y límites

- **Falsos emparejamientos:** cargos del mismo comercio e importe en días contiguos [3] (Explícito). Un cierre automático sin confirmación podría ocultar un recibo faltante (Inferido).
- **Cambios del cargo entre pendiente y publicado:** cambian el id y el importe, por ejemplo por la propina [14] (Explícito). Una clave mal elegida duplica o pierde cargos (Inferido).
- **Identificación del titular:** el `mask` puede repetirse entre las cuentas de un mismo Item [16] (Explícito). Cuando una cuenta tiene varias tarjetas, Plaid trata cada tarjeta como subcuenta y `account_owner` puede traer el nombre del titular o el `mask` de esa subcuenta, pero el campo no suele venir poblado y su formato varía según la institución [13] (Explícito). El reporte por titular depende de cómo el ERP relacione tarjeta y titular (Por confirmar).
- **Privacidad:** enviar recibos a OCR en la nube manda datos de la empresa a terceros. AWS puede usar el contenido para mejorar sus servicios salvo exclusión [20], y Azure lo retiene 24 horas [22] (Explícito). Cualquier envío necesita la autorización P-03 (Inferido).
- **Permisos de correo:** `gmail.readonly`, `gmail.modify` y `gmail.settings.basic` son restringidos y `gmail.send` es sensible [28]; el administrador de Workspace puede bloquear cualquier app [30] (Explícito).
- **Sesiones y credenciales:** los archivos de sesión permiten suplantar al usuario [32] (Explícito). No deben quedar en notas, en el repositorio ni en los prompts (regla del proyecto).
- **MCP:** las anotaciones de una herramienta no son confiables si el servidor no lo es, y se recomienda una persona en el bucle [35] (Explícito). Un MCP de lectura no permite corregir el ERP (Inferido).
- **Dos fuentes de verdad:** mientras el reporte salga del libro, cualquier corrección hecha en el ERP o en el libro puede no reflejarse en el otro (Inferido).
- **Lógica duplicada:** compensar en el libro las reglas defectuosas del ERP mantiene el problema en su origen y duplica la lógica (Inferido).
- **Zonas horarias:** las búsquedas por fecha en la API de Gmail usan la hora del Pacífico [29] (Explícito). Hay que alinear la fecha de corte del reporte (Inferido).
- **Estado en colores:** el color no es un dato auditable (Inferido).

## Por confirmar

1. Alcance del MCP de lectura del ERP: herramientas, campos (titular, tarjeta, fecha de transacción, fecha del recibo, fecha de subida, comercio original y normalizado, PO, estado del recibo), filtros y límites. **A quién:** TI.
2. Si el ERP guarda los campos de Plaid (`merchant_name`, `counterparties`, `merchant_entity_id`, `website`, `authorized_date`, `pending_transaction_id`). **A quién:** TI.
3. Cómo relaciona el ERP cada tarjeta con su titular. **A quién:** TI.
4. Si el ERP extrae la fecha del recibo o solo guarda la de subida, y si TI puede cambiar la ventana, la regla de importe y el campo del PO. **A quién:** TI.
5. Si existe una API o una exportación programable del ERP. **A quién:** TI.
6. Ubicación, formato y responsable del libro de gastos, y si seguirá siendo fuente o pasará a ser control. **A quién:** Project Manager.
7. Definición de «pendiente a hoy»: fecha de corte, mes según la fecha de transacción y casos exentos. **A quién:** Gerente.
8. Tolerancias aceptables (días, diferencia de importe, propinas, moneda). **A quién:** Project Manager, con validación de Finanzas.
9. Autorización para enviar recibos a un servicio en la nube (P-03).
10. Qué buzón recibe los recibos y cuándo se autoriza el frente de lectura de buzones.
11. Lista de proveedores con portal: si cada uno tiene API o envío de facturas por correo, y qué segundo factor usa.
12. Reglas oficiales que faltan: ventana de SAP Concur, reglas del recibo escaneado en Zoho Expense, detalle de Navan, campos de QuickBooks y valor de la tolerancia de Expensify, además del punto de partida de su plazo de siete días.
13. Versión vigente y disponibilidad regional del Expense parser de Google Document AI.
14. Condiciones comerciales y disponibilidad de Plaid Enrich, si llegara a hacer falta.
15. Si el ERP admite escritura para cambiar el estado de un recibo, o si solo TI puede hacerlo.

## Fuentes

Todas consultadas el 2026-12-23.

1. Expensify Help, «Why Expenses Duplicate». https://help.expensify.com/articles/new-expensify/reports-and-expenses/Why-Expenses-Duplicate — consultado el 2026-12-23.
2. Ramp Support, «Receipt verification». https://support.ramp.com/receipt-verification — consultado el 2026-12-23.
3. Ramp Support, «Troubleshooting transaction receipt matching». https://support.ramp.com/troubleshooting-transaction-receipt-matching — consultado el 2026-12-23.
4. Ramp Support, «Employee mailbox integration overview». https://support.ramp.com/employee-mailbox-integration — consultado el 2026-12-23.
5. Ramp Support, «Auto-Match Receipts from Your Camera Roll». https://support.ramp.com/auto-match-receipts-from-your-camera-roll — consultado el 2026-12-23.
6. Brex Support, «Receipts for expenses». https://brex.com/support/receipts-for-expenses — consultado el 2026-12-23.
7. Brex, «Automated receipt validation» (anuncio del 2024-02-29). https://www.brex.com/product-announcements/automated-receipt-validation — consultado el 2026-12-23.
8. Brex Developer, «Expenses API: receipt match». https://developer.brex.com/openapi/expenses_api/receipt-match — consultado el 2026-12-23.
9. SAP Concur Community (administrador de la comunidad), «Why Didn't My Receipts and Credit Card Transactions Automatically Match?» (2021-11-10). https://community.concur.com/t5/Support-and-FAQs/Why-Didn-t-My-Receipts-and-Credit-Card-Transactions/ba-p/23904 — consultado el 2026-12-23.
10. Zoho Expense, «Auto-match/create corporate card transactions». https://www.zoho.com/uk/expense/kb/admin/corporate-cards/auto-create-corporate-card-transactions/ — consultado el 2026-12-23.
11. Navan, «7 Expense Automation Tools» (blog). https://navan.com/blog/expense-automation-tools-match-receipts-transactions — consultado el 2026-12-23.
12. QuickBooks Online Help, «Upload your receipts to QuickBooks Online». https://quickbooks.intuit.com/learn-support/en-us/help-article/import-transactions/upload-receipts-bills-quickbooks-online/L862MmZHn_US_en_US — consultado el 2026-12-23.
13. Plaid Docs, «Transactions API». https://plaid.com/docs/api/products/transactions/ — consultado el 2026-12-23.
14. Plaid Docs, «Transactions data» (transacciones pendientes y publicadas). https://plaid.com/docs/transactions/transactions-data/ — consultado el 2026-12-23.
15. Plaid Docs, «Introduction to Enrich». https://plaid.com/docs/enrich/ — consultado el 2026-12-23.
16. Plaid Docs, «Accounts API». https://plaid.com/docs/api/accounts/ — consultado el 2026-12-23.
17. RapidFuzz, repositorio oficial. https://github.com/rapidfuzz/RapidFuzz — consultado el 2026-12-23.
18. Amazon Textract Developer Guide, «Analyzing invoices and receipts». https://docs.aws.amazon.com/textract/latest/dg/invoices-receipts.html — consultado el 2026-12-23.
19. Amazon Textract Developer Guide, «Data protection in Amazon Textract». https://docs.aws.amazon.com/textract/latest/dg/data-protection.html — consultado el 2026-12-23.
20. AWS Organizations User Guide, «AI services opt-out policies». https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html — consultado el 2026-12-23.
21. Microsoft Learn, «Receipt data extraction — Document Intelligence». https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept-receipt — consultado el 2026-12-23.
22. Microsoft Learn, «Data, privacy, and security for Document Intelligence». https://learn.microsoft.com/en-us/legal/cognitive-services/document-intelligence/data-privacy-security — consultado el 2026-12-23.
23. Google Cloud, «Document AI: Expense Parser». https://docs.cloud.google.com/document-ai/docs/expense-parser — consultado el 2026-12-23.
24. Google Cloud, «Document AI security and compliance». https://docs.cloud.google.com/document-ai/docs/security — consultado el 2026-12-23.
25. pypdf Documentation, «Extract Text from a PDF». https://pypdf.readthedocs.io/en/stable/user/extract-text.html — consultado el 2026-12-23.
26. Tesseract Documentation, «Improving the quality of the output». https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html — consultado el 2026-12-23.
27. «ICDAR2019 Competition on Scanned Receipt OCR and Information Extraction», arXiv 2103.10213. https://arxiv.org/abs/2103.10213 — consultado el 2026-12-23.
28. Google for Developers, «Choose Gmail API scopes». https://developers.google.com/workspace/gmail/api/auth/scopes — consultado el 2026-12-23.
29. Google for Developers, «Searching for messages» (Gmail API). https://developers.google.com/workspace/gmail/api/guides/filtering — consultado el 2026-12-23.
30. Google for Developers, «OAuth production readiness: overview». https://developers.google.com/identity/protocols/oauth2/production-readiness/overview — consultado el 2026-12-23.
31. Google Workspace Admin Help, «Let users automatically forward their own Gmail emails». https://knowledge.workspace.google.com/admin/gmail/let-users-automatically-forward-their-own-gmail-emails — consultado el 2026-12-23.
32. Playwright Docs, «Authentication». https://playwright.dev/docs/auth — consultado el 2026-12-23.
33. AWS Billing and Cost Management API Reference, «GetInvoicePDF». https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_invoicing_GetInvoicePDF.html — consultado el 2026-12-23.
34. AWS Billing User Guide, «Customizing your Billing preferences». https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-pref.html — consultado el 2026-12-23.
35. Model Context Protocol, «Specification 2025-06-18: Tools». https://modelcontextprotocol.io/specification/2025-06-18/server/tools — consultado el 2026-12-23.
