---
tipo: verificacion
estado: borrador
fecha: 2026-12-23
vigencia: vigente
---

# Verificación de la investigación por proceso

Una segunda revisión independiente intentó refutar las afirmaciones que sostienen las recomendaciones de cada informe, abriendo la fuente citada el 2026-12-23. Las correcciones ya están aplicadas en los informes; aquí queda el detalle de cada veredicto.

| Informe | Revisadas | Confirmadas | Corregidas | Sin respaldo |
|---|---|---|---|---|
| [Proceso 1](proceso-1.md) | 39 | 35 | 4 | 0 |
| [Proceso 2](proceso-2.md) | 43 | 32 | 6 | 5 |
| [Proceso 3](proceso-3.md) | 50 | 47 | 3 | 0 |
| [Proceso 4](proceso-4.md) | 55 | 40 | 7 | 8 |
| [Transversal](transversal.md) | 86 | 73 | 12 | 1 |

Lo que quedó sin respaldo pasó a «Por confirmar» en su informe.

## Procesos 1 y 2

## Verificación adversarial de los informes de los procesos 1 y 2

> Método: para cada afirmación que sostiene una recomendación, o que dice «no hay», «solo», «prohíbe», un límite, un permiso, un alcance, un plazo o una cifra técnica, se abrió la fuente citada el 2026-12-23 y se comparó el texto. Cuando la página no cargó con una lectura simple (portal de desarrolladores de Intuit, foro de Intuit, comunidad de SAP Concur), se leyó con un navegador sin sesión. Las búsquedas usaron solo términos genéricos de productos y API.
>
> Veredictos: **CONFIRMADA** (la fuente lo dice); **CORREGIR** (la fuente dice otra cosa o algo más preciso; se indica qué); **SIN RESPALDO** (la fuente citada no lo dice o no se pudo abrir; pasa a «Por confirmar»).

### Proceso 1: recibos pendientes por titular

| # | Afirmación (resumida) | Sección | Fuente | Veredicto | Qué dice la fuente |
|---|---|---|---|---|---|
| 1 | Expensify fusiona si coinciden importe (exacto o con tolerancia no publicada), fecha y moneda (diferencia de cambio de hasta cinco por ciento), con una sola coincidencia posible; espera siete días, con punto de partida contradictorio; editar antes del cargo impide la fusión. | (a), tabla | [1] | CONFIRMADA | «The amounts match exactly (or fall within the allowed tolerance)», «Only one possible match exists», tolerancia de cambio de cinco por ciento en las preguntas frecuentes; siete días «of the receipt being SmartScanned» en un lugar y «starts from the expense date, not the receipt upload date» en otro; falla si «Expense details were edited before the card transaction posted». |
| 2 | Ramp: el importe debe coincidir y, además, la fecha o el comercio. | (a), tabla | [2] | CONFIRMADA | «The amount must match» y «The date OR the merchant must match». La ventana de un día no está en [2], sino en [3]. |
| 3 | Ramp: un recibo fechado hasta un día calendario antes o después cuenta como coincidencia; para elegir el cargo usa importe, comercio, fecha y datos de la tarjeta. | (a), tabla | [3] | CONFIRMADA | «treats a receipt date within one calendar day before or after the transaction date as a date match»; «uses details such as the amount, merchant, transaction date, and card information to choose a transaction». |
| 4 | Dos cargos del mismo comercio, mismo importe y días contiguos pueden emparejarse mal. | (a), Riesgos, paso 4 | [3] | CONFIRMADA | «Two same-vendor transactions on adjacent days for the same amount… The algorithm can pick the earlier or later one.» |
| 5 | Ramp pide reenviar el correo original porque los reenvíos múltiples pierden datos, y recibe los formatos que no reconoce para mejorar la detección. | (b), (d) | [3] | CONFIRMADA | «Forward the original email, not a forwarded chain»; «Multi-hop forwards often strip the structured data»; los correos enviados a una dirección de revisión «are reviewed so Ramp can improve detection». |
| 6 | Ramp lee solo correos con forma de recibo, con acceso de solo lectura, y revisa unos siete días hacia atrás al conectarse. | (d) | [4] | CONFIRMADA | «Ramp has read-only access»; «Cannot: Access or store non-receipt emails»; «will look back approximately 7 days upon first connection». |
| 7 | Ramp empareja las fotos en el dispositivo y sube solo lo confirmado. | (a), lectura | [5] | CONFIRMADA | «All matching happens on your device»; «Only confirmed receipts are uploaded». |
| 8 | Brex: basta con que coincidan dos de tres (comercio, importe, fecha de compra); en minutos; solo recibos de correo de menos de dos meses; validación de «mejor esfuerzo». | (a), tabla | [6] | CONFIRMADA | «at least two out of the three fields (merchant, amount, purchase date)»; «within minutes»; «Only receipts less than two months old will match automatically»; «on a best-effort basis». |
| 9 | El complemento de Google Workspace de Brex marca correos con palabras como «payment», «receipt» o «invoice» y los reenvía cada hora; el reenvío debe salir de una dirección vinculada a la cuenta. | (d) | [6] | CONFIRMADA | Palabras: «payment, receipt, invoice, Mastercard, and order»; «once hourly»; «forwarded from an email address associated with your Brex account». Precisión: la lista tiene cinco palabras. |
| 10 | Brex ofrece una API para subir un recibo y emparejarlo. | (a), tabla | [8] | CONFIRMADA | «Upload receipt and match automatically» (`POST /v1/expenses/card/receipt_match`). |
| 11 | SAP Concur: comercio, fecha, importe y moneda; no empareja si el recibo o el cargo ya están en un informe; artículo del administrador de la comunidad de 2021. | (a), tabla | [9] | CONFIRMADA | «The vendor name / date / amount / currency on the receipt does not match»; «One of the two… is already assigned to a report»; autor con rango «Community Manager», 2021-11-10. |
| 12 | Zoho Expense: tres días antes o después, importe exacto, no aplica a tarjetas personales, crea un gasto si no empareja. | (a), tabla | [10] | CONFIRMADA | «before or after three days»; «exact Amount»; «not available for personal cards»; «an expense will be automatically created». |
| 13 | QuickBooks: hay que enviar desde el correo de inicio de sesión; muestra cuántas transacciones coinciden y la persona elige. | (a), (d) | [12] | CONFIRMADA | «they must send from the email address they use to sign into QuickBooks»; muestra el número de coincidencias y «See suggested matches». Que el recibo quede para revisión se deduce de la página, no lo dice en una frase. |
| 14 | Plaid crea una transacción nueva al publicarse el cargo y la enlaza con `pending_transaction_id`. | Paso 2, (e), Riesgos | [14] | CONFIRMADA | «the posted transaction is a new transaction with a `pending_transaction_id` field»; si Plaid no puede enlazarlas, el campo queda nulo. |
| 15 | El cargo pendiente de un restaurante puede no incluir la propina. | Paso 4, Riesgos | [14] | CONFIRMADA | «the pending charge for a meal at a restaurant may not include a tip». |
| 16 | `confidence_level`: VERY_HIGH más de 98 %, HIGH más de 90 %; `original_description` solo con `include_original_description`; tipos de `counterparties`. | (b) | [13] | CONFIRMADA | Textos de VERY_HIGH («more than 98% confident») y HIGH (más de 90 %); `original_description` «will only be included if the client has set `options.include_original_description` to `true`»; los seis tipos coinciden. |
| 17 | Plaid Enrich pide `description`, `amount`, `direction`, `iso_currency_code` e `id`; hasta 100 por solicitud; solo Estados Unidos y Canadá. | (b) | [15] | CORREGIR | Todo coincide, pero falta un requisito: «At the request level, you must also specify the required `account_type`». |
| 18 | El `mask` puede repetirse entre cuentas y `account_owner` no suele venir poblado. | (e), fila «Titular» | [13][16] | CONFIRMADA | «the mask may be non-unique between an Item's accounts»; `account_owner`: «not typically populated and only relevant when dealing with sub-accounts». Falta lo más útil para el reporte por titular (ver fila 19). |
| 19 | «Plaid no garantiza distinguir varias tarjetas de una misma cuenta [16] (Explícito sobre el `mask`)». | Riesgos, «Identificación del titular» | [16][13] | CORREGIR | [16] habla de cuentas distintas de un mismo Item, no de tarjetas de una misma cuenta. El caso de varias tarjetas lo trata [13] en `account_owner`: «A sub-account most commonly exists in cases where a single account is linked to multiple cards, each with its own card number and card holder name»; el campo suele combinar el nombre del titular de la subcuenta y su `mask`, y su formato «is not standardized and will vary based on institution». |
| 20 | RapidFuzz tiene licencia MIT, medidas `ratio`, `partial_ratio`, `token_sort_ratio`, `WRatio` y `default_process`, que ignora mayúsculas. | (b) | [17] | CONFIRMADA | Licencia MIT; «Fuzzy ratios (`ratio`, `partial_ratio`, `token_sort_ratio`, `WRatio`, ...)»; `default_process` sirve para «lower-case strings and strip non-alphanumeric characters». |
| 21 | Textract AnalyzeExpense devuelve `VENDOR_NAME`, `INVOICE_RECEIPT_DATE`, `TOTAL`, `GRATUITY`, `PO_NUMBER`, `VENDOR_URL`; detecta el comercio en el logo; da confianza por campo y no publica tasa de aciertos. | (c) | [18] | CONFIRMADA | Los seis campos están en la lista estándar; «can find the vendor name on a receipt even if it's only indicated within a logo»; devuelve `Confidence` por dato; no hay tasa de aciertos. |
| 22 | Los servicios de IA de AWS pueden guardar y usar el contenido para mejorar el servicio, incluso en otra región, salvo exclusión con una política de AWS Organizations. | (c), Riesgos | [20] | CONFIRMADA | «may use and store customer content for service improvement… we might store such content in an AWS Region outside of the AWS Region where you are using the service». Textract figura en la lista de servicios cubiertos por la política. La página de protección de datos remite a «Data Privacy FAQ» [19]. |
| 23 | Azure procesa en la región del recurso, guarda entrada y resultado 24 horas, no los usa para otro fin y se pueden borrar antes. | (c), Riesgos | [22] | CONFIRMADA | «processed in the same region where the Document Intelligence resource was created»; «stores submitted input data and analyze results for 24 hours… not used for any other purpose»; borrado anticipado con «Delete Analyze Result». La URL redirige a una página nueva de Microsoft Learn con el mismo texto. |
| 24 | Los nombres `MerchantName`, `TransactionDate`, `Total`, `Tip`, `Subtotal`, `TotalTax` son de la versión 2.1, y el esquema vigente se publica aparte. | (c) | [21] | CONFIRMADA | Tabla de campos solo en la vista 2.1 («Tax… Renamed to "TotalTax" in 2022-06-30 version»); para 3.x y 4.0 remite al esquema en el repositorio de ejemplos. La versión 2.1 figura como «retiring». |
| 25 | Expense parser: `receipt_date`, `supplier_name`, `total_amount`, `tip_amount`, `currency`, `credit_card_last_four_digits`, líneas; español; hay versiones descontinuadas en EE. UU. y la UE. | (c) | [23] | CONFIRMADA | Campos y español confirmados; la versión `pretrained-expense-v1.4-2022-11-18` está «Discontinued in the United States (US) and European Union (EU) starting April 30, 2025». |
| 26 | Document AI no usa datos de clientes para entrenar; en línea procesa en memoria; por lotes borra al terminar, con respaldo de un día. | (c) | [24] | CONFIRMADA | «we never use customer data to train our Document AI models»; «processed in memory… not persisted to disk»; borrado «immediately after the processing, with a failsafe» de un día. |
| 27 | pypdf desaconseja pasar por OCR los PDF nacidos digitales; en un escaneo el texto puede salir vacío. | (c) | [25] | CONFIRMADA | «Can we just always use OCR?… I would recommend not to do that»; texto «minimal or visually empty» en páginas que solo son imagen. |
| 28 | Tesseract: al menos 300 dpi, binarización e inclinación afectan la calidad. | (c) | [26] | CONFIRMADA | «works best on images which have a DPI of at least 300 dpi»; la binarización interna puede ser deficiente; la inclinación «severely impacts the quality of the OCR». |
| 29 | SROIE: 1000 recibos escaneados y tres tareas. | (c) | [27] | CONFIRMADA | «A new dataset with 1000 whole scanned receipt images»; tareas de localización de texto, OCR y extracción de información clave. |
| 30 | `gmail.readonly`, `gmail.metadata`, `gmail.modify` y `gmail.settings.basic` son restringidos; `gmail.send` es sensible. | (d), paso 5, Riesgos | [28] | CONFIRMADA | Clasificación exacta en la tabla de alcances. Nota: `gmail.compose` también es restringido. |
| 31 | Un permiso restringido exige verificación y una evaluación de seguridad si los datos se guardan o se transmiten desde servidores. | (d) | [28] | CONFIRMADA | «require restricted scope OAuth App Verification»; «If you store restricted scope data on servers (or transmit), then you must go through a security assessment». |
| 32 | El parámetro `q` admite casi toda la sintaxis de búsqueda; las fechas se interpretan a medianoche en hora del Pacífico; la API no expande alias. | (d), Riesgos | [29] | CONFIRMADA | «interpreted as midnight on that date in the PST timezone»; el ejemplo del alias aparece en la interfaz «but not in the API response». |
| 33 | Una app interna de Workspace no requiere verificación, pero el administrador puede bloquear cualquier app. | (d), Transversal | [30] | CONFIRMADA | «Verification is not required»; «Google Workspace administrators can always Block any OAuth app». |
| 34 | Reenvío de Gmail: un filtro puede reenviar solo algunos mensajes; la dirección se verifica; una sola dirección por usuario; el administrador elige cualquier dirección o solo internas. | (d), Transversal | [31] | CONFIRMADA | «can set up only one forwarding address»; mensaje de verificación a la dirección de destino; opciones «any email address» o «internal email addresses only». |
| 35 | El archivo de sesión de Playwright contiene cookies con las que se puede suplantar al usuario, no se versiona y se borra al vencer; la página no trata el segundo factor. | Paso 1, (d), Riesgos | [32] | CONFIRMADA | «may contain sensitive cookies and headers that could be used to impersonate you»; «We strongly discourage checking them into private or public repositories»; «delete the stored state when it expires»; sin mención de segundo factor. |
| 36 | `GetInvoicePDF` devuelve una URL prefirmada con vencimiento y requiere `invoicing:GetInvoicePDF`. | (d), Transversal | [33] | CONFIRMADA | «The URLs are pre-signed and have expiration time»; «the caller needs the `invoicing:GetInvoicePDF` policy action». |
| 37 | Hay portales que envían la factura en PDF por correo a los contactos de facturación. | (d), Transversal | [34] | CONFIRMADA | «You can choose to receive a PDF copy of your monthly invoice by email», enviada al usuario raíz y a los contactos de facturación. |
| 38 | «La especificación de MCP pide que una persona pueda negar cada invocación» y que las anotaciones se traten como no confiables si el servidor no lo es. | Paso 1, Riesgos | [35] | CORREGIR | Las anotaciones: «clients **MUST** consider tool annotations to be untrusted unless they come from trusted servers» (correcto). La persona en el bucle es una recomendación, no un requisito: «there **SHOULD** always be a human in the loop with the ability to deny tool invocations». |
| 39 | «Las herramientas comerciales… emparejan… con ventanas de uno a tres días y tolerancias explícitas». | En cinco líneas, 1 | [1][2][3][10] | CORREGIR | Las ventanas de uno y tres días son correctas ([3], [10]). Tolerancias explícitas solo hay una: la de cambio de Expensify; su tolerancia de importe no tiene valor publicado, Ramp y Zoho piden coincidencia, y Brex no documenta tolerancia. |

Recuento del proceso 1: 35 confirmadas, 4 a corregir, 0 sin respaldo.

### Proceso 2: transacciones sin categorizar en QuickBooks

| # | Afirmación (resumida) | Sección | Fuente | Veredicto | Qué dice la fuente |
|---|---|---|---|---|---|
| 1 | No hay API pública ni integración de socios aprobada para leer, modificar o aceptar la cola Pending / For review: «a confirmed platform restriction, not a documentation gap». | En cinco líneas, 1; (b); paso 3 | [13] | CONFIRMADA | Cita literal: «There's no supported API or approved partner integration to read, modify, or accept transactions in the Bank Transactions → Pending/For Review queue — this is a confirmed platform restriction, not a documentation gap.» Pregunta del 2026-09-22. |
| 2 | Alternativa del soporte: crear la compra por API y excluir a mano la copia del feed. | (b), paso 5 C | [13] | CONFIRMADA | Crear una Purchase/Expense con líneas divididas y adjuntos por la API Attachable; «the bank feed will still deliver its own copy separately, which must be manually excluded in the QBO UI to avoid a duplicate». |
| 3 | La respuesta es «del soporte para desarrolladores de Intuit» y «de personal de Intuit». | En cinco líneas, 1; (b) | [13] | CORREGIR | La respuesta empieza «Thanks for reaching to Intuit Developer Support», pero sale de un perfil con nombre genérico y sin distintivo de personal visible en la página. Conviene decir «una respuesta firmada como Intuit Developer Support», sin afirmar que es personal de Intuit. |
| 4 | La lista oficial de herramientas del MCP de QuickBooks no tiene herramientas de feed bancario. | En cinco líneas, 1; (b); (c) | [10] | CONFIRMADA | Ninguna de las herramientas listadas lee el feed, la cola Pending ni el estado de conexión bancaria. |
| 5 | «Solo trae `qbo_billpay_get_bills_for_review`, que se refiere a facturas de proveedor». | (b) | [10] | CORREGIR | Hay tres herramientas «for review», todas de facturas de proveedor: `qbo_billpay_get_bills_for_review`, `qbo_billpay_update_bill_for_review` y `qbo_billpay_post_bill_for_review`. Además existe `quickbooks_transaction_import` (alcance `foundations.tools.transactions.write`), que «Imports transactions into the user's QuickBooks account»; importa, no lee la cola. |
| 6 | MCP para apps de IA (beta): workspace «Only my organization», con hasta 5 company IDs; seis compañías superan el tope. | Paso 1 B y sus límites | [11] | CORREGIR | El tope de 5 es para company IDs con el rol «Business owner». Con el rol «Accountant» se registran hasta 5 IDs de firma contable y pueden conectarse las compañías cliente vinculadas a esas firmas; la lista se puede cambiar después. Además, las credenciales solo se entregan cuando se aprueba el «App Assessment Questionnaire». Que seis compañías no quepan depende del rol: Por confirmar. |
| 7 | El MCP no tiene sandbox y se trabaja contra datos reales. | Paso 1 B | [11] | CONFIRMADA | «MCP tools aren't currently supported in the sandbox environment… develop and test directly in production». |
| 8 | La API contable tiene un solo alcance, `com.intuit.quickbooks.accounting`, sin variante de solo lectura. | Paso 1 A; (a); Riesgos | [1] | CONFIRMADA | La tabla de la API contable lista ese alcance, más `com.intuit.quickbooks.payment` (otra API) y `openid`; ninguno es de solo lectura. |
| 9 | Hay alcances `.read` en GraphQL y en el MCP (por ejemplo `foundations.tools.businessreports.read`); cambiar alcances exige reautorizar. | (a) | [1] | CONFIRMADA | Alcances `.read` en ambas tablas; «Each time you update your app's scopes, you need to restart the authorization flow». |
| 10 | Los tokens quedan atados a la compañía autorizada, identificada por el realmID. | Paso 1 A; (a) | [2] | CONFIRMADA | «These tokens are tied to your users' now authorized QuickBooks Online company (identified by the realmID)». |
| 11 | Access token de una hora; refresh token de 100 días móviles, cambia de valor cada 24 horas, máximo cinco años. | Paso 1 A; (a); Riesgos | [3] | CONFIRMADA | «valid for 3,600 seconds»; «valid for 100 days. This expiry date is rolling»; valor nuevo «every 24 hours»; «maximum validity period of five years». |
| 12 | Solo el admin principal o un Company Admin pueden conectar apps. | Paso 1 A (cita [3][25]); (a) | [25] | CORREGIR | [25] lo dice («Only the primary admin and Company Admin can connect and manage apps»), pero [3] no. [25] añade que los propietarios de una firma contable («Accountant Firm Owners») pueden conectar apps para sus clientes; esto importa para la pregunta 2 del informe. |
| 13 | Hasta 500 solicitudes por minuto por realm; lotes con tope de 40 por minuto por realm y app; 30 cargas recomendadas por lote; máximo 1000 entidades por consulta. | (a) | [4] | CONFIRMADA | Cifras textuales. La página también fija «10 requests per second, per realm ID and app» y 120 lotes por minuto por realm, que el informe no menciona. |
| 14 | Nivel Builder gratuito con tope mensual de 500 000 llamadas CorePlus (lectura); por encima se bloquean; las escrituras (Core) no se miden. | (a) | [5] | CONFIRMADA | «limited to 500,000 CorePlus API credits per month. Any CorePlus API calls made above the included monthly credit will be blocked entirely»; Core «unmetered and uncharged». Precisión: la página habla de créditos de API. |
| 15 | APIs premium: Projects, Custom Fields, Sales Order, Sales Tax, Workforce y Dimensions; ninguna de feed bancario. | (b) | [5] | CONFIRMADA | La lista detallada incluye las seis; la frase resumen omite Sales Order. FAQ actualizada el 2026-10-02. |
| 16 | «Desde el 12 de noviembre de 2026» los términos prohíben el acceso «through scraping, crawling, data mining, or other unauthorized automated means» y el uso de datos para entrenar modelos de IA. | (a); Riesgos | [12] | CORREGIR | Las dos prohibiciones son textuales. La fecha es más precisa: «updated on November 12, 2026 and apply immediately to new developers. For current developers, the updated terms become fully enforceable on December 12, 2026». |
| 17 | La entidad Account expone `Name`, `AccountType`, `AccountSubType`, `Classification`, `CurrentBalance`, `Active` y no tiene campo de estado de conexión. | Paso 2 A; (a); (c) | [6] | CONFIRMADA | Esos atributos están en la referencia; no hay ninguno de conexión bancaria. |
| 18 | Purchase: Cash, Check o CreditCard; exige `AccountRef`; `TxnDate` filtrable; existe la consulta; se actualiza con `SyncToken`. | (a); paso 5 B | [7] | CONFIRMADA | «Type can be Cash, Check, or CreditCard»; «You must specify an AccountRef for all purchases»; `TxnDate` «Date, filterable, sortable»; ejemplo `select * from Purchase where…`; `SyncToken` «Required for update». |
| 19 | TransactionList admite `transaction_type`, `source_account_type`, `group_by`, `date_macro` y `cleared`; entre las columnas está `olb_status`, sin significado documentado. | (a) | [8] | CONFIRMADA | Parámetros presentes; `olb_status` aparece solo en la lista de columnas, sin descripción. |
| 20 | GeneralLedger admite el filtro `account` por Id de cuenta. | (a); (d) | [9] | CONFIRMADA | «account… One or more comma separated account IDs as returned in the attribute, Account.Id». |
| 21 | Error 324: definición, cinco causas, varias compañías con el mismo login bancario y la corrección con All Accounts. | En cinco líneas, 3; paso 2 E; (c) | [14] | CONFIRMADA | «Error 324 happens when QuickBooks can't find your bank accounts»; cinco causas; «Every reconnection replaces the previous account selection at your bank»; «Selecting specific accounts disconnects your other companies»; Fix now, «All Accounts» o «Consent All», mapear y actualizar las demás compañías. |
| 22 | Error 105 agrupado con el 102, probable problema del banco; pasos; banner en Banking y enlace «Check connections». | (c) | [15] | CONFIRMADA | «If you are seeing bank error 102 or 105, it usually means there may be a problem on your bank's end»; Update, sitio del banco, 48 horas si la cuenta es nueva; el banner y «Check connections» aparecen en los pasos del 324. |
| 23 | QuickBooks no descarga pendientes ni movimientos de más de 90 días; puede tardar hasta 48 horas; descarga cada noche. | Paso 3; (d) | [16] | CONFIRMADA | «QuickBooks doesn't download pending transactions or transactions older than 90 days»; «up to 48 hours»; «every night after». |
| 24 | Uncategorized Expense: «Tracks spending that needs to be categorized»; Uncategorized Income: «Tracks earnings that need to be categorized»; «Ask My Accountant» no aparece. | (a) | [19] | CONFIRMADA | Textos literales; la página no menciona «Ask My Accountant». |
| 25 | Reglas bancarias: hasta 5 condiciones, una sola regla por transacción, auto-post con precaución. | Paso 4 C | [20] | CONFIRMADA | «up to 5 conditions»; «QuickBooks can only apply one rule per transaction» (video); «Remember to use this with caution». |
| 26 | Informe con envío programado por correo y Excel adjunto. | Paso 6 B | [21] | CONFIRMADA | «Email your memorized reports on a recurring schedule»; casilla «Attach the report as an Excel file». |
| 27 | La pestaña Overview tiene el acceso «Review client's uncategorized banking transactions». | (f) | [22] | CONFIRMADA | El acceso aparece en el elemento Banking de Overview. |
| 28 | La lista de clientes tiene la columna «Books review» y la revisión mensual marca las transacciones sin categoría. | (f); paso 3 E | [23] | CONFIRMADA | «Review the status of the Books review column»; «QuickBooks flags uncategorized transactions». La versión de EE. UU. solo nombra la columna «Unreconciled». |
| 29 | En la versión del Reino Unido, la revisión mensual muestra «Unaccepted» y «Unreconciled» por cuenta. | Paso 3 E; (f) | [24] | CONFIRMADA | «The Unaccepted and Unreconciled columns show the volume of outstanding transactions for each account». |
| 30 | Los términos de QuickBooks Online prohíben el acceso no autorizado y el *scraping* de contenido ajeno. | Paso 1 C; Riesgos | [26] | CONFIRMADA | «unauthorized access… including scraping, accessing, or downloading content that doesn't belong to you». |
| 31 | La página de Banking con IA da sugerencias con señales de confianza; la pestaña se llama Pending. | Paso 4 E; Por confirmar 10 | [17] | CONFIRMADA | Rellena solo «high-confidence suggestions»; señales verde, azul y naranja; pestañas Pending, Posted y Excluded. No menciona la exportación a Excel. |
| 32 | El Financial Data Platform publica material con FDX, Open Banking y OFX, y «la ruta de la página está bajo socios de instituciones financieras». | (b) | [31] | CORREGIR | Los tres estándares están. La página no dice a quién va dirigida; la palabra «financial-institution» está en la ruta del documento técnico que enlaza, no en la de la página. La conclusión sigue siendo Inferida. |
| 33 | Según un proveedor tercero, Intuit tira los datos desde su red y no acepta extractos empujados. | (b) | S5 | CONFIRMADA | «QuickBooks doesn't accept pushed bank statements; Intuit pulls them from an FDX data provider». |
| 34 | Plaid: `merchant_name` enriquecido desde `name` y nulo en cheques y transferencias; `personal_finance_category` con `primary`, `detailed` y `confidence_level`; `pending`, `pending_transaction_id`; `removed[]`. | (d); paso 4 D | [32][34] | CONFIRMADA | Textos coincidentes, incluida la cita «The merchant name, as enriched by Plaid from the name field». |
| 35 | Plaid actualiza entre una y cuatro veces al día. | (d) | [33] | CONFIRMADA | «typically between one and four times per day, depending on the institution». |
| 36 | Plaid expone `status.transactions.last_successful_update`, `item.error`, `ITEM_LOGIN_REQUIRED` y los webhooks `ERROR` y `PENDING_DISCONNECT`. | Paso 2 B; (c) | [35][36] | CONFIRMADA | «timestamp of the last successful transactions update for the Item»; `PENDING_DISCONNECT` se envía siete días antes y solo para instituciones de EE. UU. y Canadá; `ITEM_LOGIN_REQUIRED`: «Additional input from the user is required». |
| 37 | Microsoft Graph lee libros de Excel en OneDrive o SharePoint. | Paso 4 A | [37] | CONFIRMADA | «read and modify Excel workbooks stored in OneDrive, SharePoint, or other supported storage platforms». Falta un límite: «supports only Office Open XML file formatted workbooks (files with the `.xlsx` extension)». |
| 38 | `sendMail` de Microsoft Graph con el permiso `Mail.Send`. | Paso 6 A | [38] | CONFIRMADA | `Mail.Send` es el permiso de menor privilegio, delegado y de aplicación. |
| 39 | «Con permiso de aplicación requiere consentimiento de un administrador y conviene limitarlo a un buzón [38]». | Paso 6, límites | [38] | SIN RESPALDO | La página de `sendMail` no habla de consentimiento de administrador ni de limitar la app a un buzón. Puede ser cierto, pero requiere otra fuente (referencia de permisos de Graph o control de acceso de aplicaciones de Exchange Online). |
| 40 | El conector oficial en un asistente de IA «Reviews your bank feed transactions and categorizes them, including in bulk, after you confirm»; nada se guarda sin aprobación; solo EE. UU.; artículo actualizado el 2026-12-08. | En cinco líneas, 5; paso 1 D; paso 3 F; (b); (e) | [27] | SIN RESPALDO | Fuente sin URL. Una búsqueda por su identificador y por la frase citada no la encontró. No se pudo verificar. |
| 41 | El listado del conector indica que se puede cambiar de compañía en una conversación. | Paso 1 D; (e) | [30] | SIN RESPALDO | Fuente sin URL; no verificada. |
| 42 | El asistente ofrece «Allow once», «Always allow», «Decline» y «Allow for all scheduled runs»; en planes de equipo, un propietario añade el conector. | (e) | [29] | SIN RESPALDO | Fuente sin URL; no verificada. |
| 43 | El complemento de QuickBooks en otro asistente documenta facturas, estimados, pagos, clientes y nómina, sin feed bancario; solo EE. UU. | (e) | [28] | SIN RESPALDO | Fuente sin URL; no verificada. |

Recuento del proceso 2: 32 confirmadas, 6 a corregir, 5 sin respaldo.

### Revisión de nombres, montos y palabras vetadas

- Se buscaron en los dos informes las palabras vetadas, el nombre de la empresa, los nombres de las personas del proyecto, símbolos y códigos de moneda y números con formato de monto. **No hay ninguna coincidencia.**
- Las únicas cifras son técnicas: días, horas, porcentajes de confianza, límites de llamadas y un identificador de arXiv. «500 000» (proceso 2, sección (a)) es un tope de créditos de API, no un monto. Se puede dejar, o escribir «quinientos mil créditos» para que el verificador de cifras no lo marque.
- Los roles se nombran por cargo (Gerente, Project Manager, TI, contador externo). Correcto.

### Hallazgos que los informes no recogen

1. **Proceso 2: términos para desarrolladores y credenciales.** La misma página [12] resume: «Developers can't use or ask customers to share their individual login credentials, API keys, or OAuth tokens as a workaround to proper, registered access». Pesa sobre la opción C del paso 1 (navegador con la cuenta única) y debería ir en Riesgos.
2. **Proceso 2: herramienta de importación en el MCP.** `quickbooks_transaction_import` importa transacciones [10]. No resuelve la lectura del Pending, pero conviene listarla para no dar a entender que el MCP solo lee.
3. **Proceso 2: requisito previo del MCP.** Las credenciales de una app de IA solo se entregan cuando se aprueba el cuestionario de evaluación de la app [11].
4. **Proceso 2: límite por segundo.** Hay un límite de 10 solicitudes por segundo por realm y app [4]. No afecta un recorrido semanal de seis compañías, pero completa la lista de límites.
5. **Proceso 1: `account_owner` para el titular.** Cuando una cuenta tiene varias tarjetas, `account_owner` puede traer el nombre del titular de cada subcuenta o su `mask` [13]. Es la pista más directa para el reporte por titular, aunque no suele venir poblado y su formato varía según la institución.

### Correcciones que hay que aplicar

Ordenadas por importancia.

1. **Proceso 2, línea 28 (paso 1, columna «Opciones técnicas», opción B, y columna «Límites», «B:»)**
   - Texto actual: «workspace "Only my organization", con hasta 5 company IDs por workspace (Explícito [11])» y «**B:** seis compañías superan el tope de 5».
   - Texto propuesto: «workspace "Only my organization"; con el rol Business owner admite hasta 5 company IDs, y con el rol Accountant hasta 5 IDs de firma contable, cuyas compañías cliente vinculadas pueden conectarse (Explícito [11]). Las credenciales se entregan tras aprobar el cuestionario de evaluación de la app [11]» y «**B:** con el rol Business owner, seis compañías superan el tope de 5; por la vía de firma contable podrían caber (Por confirmar el rol de la cuenta). No hay sandbox y se trabaja contra datos reales [11]».
2. **Proceso 2, líneas 22, 28 (opción D y sus límites), 30 (opción F), 52 y 73 a 75 (sección (e))**
   - Las afirmaciones que se apoyan solo en [27], [28], [29] o [30] están marcadas como «Explícito», pero esas fuentes no tienen URL y no se pudieron verificar.
   - Propuesta: cambiar la etiqueta a «Por confirmar (fuente sin URL, pendiente de verificación independiente)» hasta que alguien abra los artículos y confirme las citas. En la línea 22, la salvedad «salvo que se autorice la vía del asistente de IA con el conector oficial [27][29]» debe decir que esa vía está «por confirmar».
3. **Proceso 1, línea 149 (Riesgos, «Identificación del titular»)**
   - Texto actual: «Plaid no garantiza distinguir varias tarjetas de una misma cuenta [16] (Explícito sobre el `mask`).»
   - Texto propuesto: «El `mask` puede repetirse entre las cuentas de un mismo Item [16] (Explícito). Cuando una cuenta tiene varias tarjetas, Plaid trata cada tarjeta como subcuenta y `account_owner` puede traer el nombre del titular o el `mask` de esa subcuenta, pero el campo no suele venir poblado y su formato varía según la institución [13] (Explícito). El reporte por titular depende de cómo el ERP relacione tarjeta y titular (Por confirmar).»
   - Además, en la línea 131 (tabla de (e), fila «Titular»), añadir: «`account_owner` es el campo previsto para subcuentas (varias tarjetas en una cuenta) [13]».
4. **Proceso 2, línea 49 (sección (b), «MCP público»)**
   - Texto actual: «Solo trae `qbo_billpay_get_bills_for_review`, que se refiere a facturas de proveedor, no a movimientos bancarios [10].»
   - Texto propuesto: «Las únicas herramientas "for review" son de facturas de proveedor (`qbo_billpay_get_bills_for_review`, `qbo_billpay_update_bill_for_review` y `qbo_billpay_post_bill_for_review`), no de movimientos bancarios. Existe además `quickbooks_transaction_import`, que importa transacciones, pero no lee la cola [10].»
5. **Proceso 2, línea 44 (sección (a), «Términos para desarrolladores»)**
   - Texto actual: «Desde el 12 de noviembre de 2026 prohíben…».
   - Texto propuesto: «Los términos actualizados el 12 de noviembre de 2026 (rigen de inmediato para desarrolladores nuevos y desde el 12 de diciembre de 2026 para los existentes) prohíben…».
   - Añadir en la misma viñeta, y en Riesgos (línea 93): «También prohíben usar o pedir las credenciales individuales de los clientes, claves de API o tokens como atajo a un acceso registrado [12] (Explícito)».
6. **Proceso 2, línea 33 (paso 6, columna «Límites»)**
   - Texto actual: «**A** con permiso de aplicación requiere consentimiento de un administrador y conviene limitarlo a un buzón [38].»
   - Texto propuesto: «**A** usa `Mail.Send` (delegado o de aplicación) [38]. Si es de aplicación, hay que confirmar el consentimiento de un administrador y cómo limitarlo a un buzón (Por confirmar; [38] no lo trata).»
7. **Proceso 2, línea 28 (paso 1, columna «Límites», «A:»)**
   - Texto actual: «solo el admin principal o un Company Admin pueden conectar apps [3][25]».
   - Texto propuesto: «solo el admin principal o un Company Admin pueden conectar apps; los propietarios de una firma contable pueden hacerlo para sus clientes [25]».
   - En la línea 102 (Por confirmar 2), añadir: «si la cuenta es de una firma contable, su propietario puede conectar apps para los clientes [25]».
8. **Proceso 1, línea 28 (paso 1, columna «Límites»)**
   - Texto actual: «La especificación de MCP pide que una persona pueda negar cada invocación…».
   - Texto propuesto: «La especificación de MCP recomienda (SHOULD) que siempre haya una persona en el bucle con capacidad de negar las invocaciones, y exige (MUST) que el cliente trate las anotaciones como no confiables si el servidor no lo es [35] (Explícito).»
9. **Proceso 1, línea 18 (En cinco líneas, punto 1)**
   - Texto actual: «con ventanas de uno a tres días y tolerancias explícitas».
   - Texto propuesto: «con ventanas de uno a tres días; de las tolerancias, solo se publica la de cambio de moneda de Expensify».
10. **Proceso 2, líneas 18 y 48 (atribución de [13])**
    - Texto actual: «El soporte para desarrolladores de Intuit lo llamó…» y «Es una respuesta de foro, pero de personal de Intuit.»
    - Texto propuesto: «Una respuesta en el foro oficial, firmada como Intuit Developer Support, lo llamó…» y «Es una respuesta de foro firmada como soporte de Intuit; el perfil no muestra un distintivo de personal.»
11. **Proceso 1, línea 74 (Plaid Enrich)**
    - Añadir: «y, a nivel de solicitud, el `account_type` obligatorio [15]».
12. **Proceso 2, línea 31 (paso 4, opción A) y línea 105 (Por confirmar 5)**
    - Añadir: «la API de Excel de Graph solo admite libros `.xlsx` [37]».
13. **Proceso 2, línea 50 (sección (b), Financial Data Platform)**
    - Texto actual: «La ruta de la página está bajo socios de instituciones financieras».
    - Texto propuesto: «La página no indica su público; el documento técnico que enlaza está bajo una ruta de instituciones financieras».
14. **Proceso 2, línea 43 (sección (a), límites de uso)**
    - Cambiar «500 000 llamadas CorePlus» por «500 000 créditos de API CorePlus».
    - Añadir: «además, 10 solicitudes por segundo por realm y app [4]».

## Procesos 3 y 4

## Verificación adversarial de los informes de los procesos 3 y 4

### Método

- Se abrió cada fuente citada el 2026-12-23 y se buscó el texto que respalda la afirmación. Se privilegiaron las afirmaciones que sostienen una recomendación: «no hay API», «prohíbe», «solo», requisitos, roles, regiones, campos, plazos retroactivos, cláusulas de términos de uso y NIST.
- Lectura directa: documentación de Amazon Business, Amazon, Intuit, Microsoft, Google, Apple, Jamf, CIS, FEMA, IRS, Snipe-IT, Delta (sitio principal), Southwest, Aeroméxico (Club Premier), IATA, Duffel, Navan, American Express, Amadeus, NIST y las dos fuentes secundarias.
- Sitios que negaron el acceso (American Airlines, LATAM, Avianca, el portal de empresas de Delta) o que no respondieron (United): se usaron copias de **Wayback Machine** (archivo de Internet), indicadas con su fecha. Son textos oficiales archivados; la versión vigente puede diferir.
- No se inició sesión en ningún sitio ni se resolvió ningún captcha. Las búsquedas usaron términos genéricos. Un extracto de buscador no se aceptó como respaldo: lo que solo aparece así queda **SIN RESPALDO**.
- Veredictos: **CONFIRMADA**, **CORREGIR** (se indica qué dice la fuente) o **SIN RESPALDO**.

### Proceso 3: inventario de activos

| # | Afirmación (resumida) | Sección | Fuente | Veredicto | Qué dice la fuente |
|---|---|---|---|---|---|
| 1 | `getTransactions` trae `transactionDate`, `paymentInstrumentType`, `paymentInstrumentLast4Digits`, `invoiceNumber` y, por línea, `orderId`, `orderLineItemId`, `shipmentId`, `asin`, `productTitle`, `itemQuantity`, `businessOrderInfo`, `purchaseOrderNumber` | a) Reconciliation API; paso 2 | [6][7] | CONFIRMADA | Los doce campos existen en el modelo. `orderLineItemId` y `shipmentId` «created by Amazon». |
| 2 | Reconciliation API: rol «Business Purchase Reconciliation»; en Norteamérica solo Estados Unidos | a); Riesgos | [5] | CONFIRMADA | «Gain access to the Business Purchase Reconciliation role». Regiones: NA solo US; EU: UK, DE, FR, IT, ES; FE: JP. |
| 3 | `getInvoiceDetailsByOrderLineItems` devuelve el identificador de la factura por línea | a) | [5] | CONFIRMADA | «In NA and EU, this operation returns the invoice ID». |
| 4 | Document API: «ciclo de cuatro pasos» | a) Document API | [8] | CORREGIR | La página numera **tres** pasos: `createReport`, `getReport` (se consulta hasta que termina y da el identificador del documento) y `getReportDocument` (da la URL y la compresión para descargar). Advierte que los pasos varían por región. |
| 5 | Document API necesita los identificadores de la Reconciliation API, usa el mismo rol y en Norteamérica cubre EE. UU. y Canadá | a) | [8] | CONFIRMADA | «Calling Document API requires information that is returned in the Reconciliation API response». Rol Business Purchase Reconciliation. NA: US y CA. Facturas y notas de crédito en PDF. |
| 6 | Reporting API: cinco operaciones; pedidos de todas las entidades legales; ventana de un año (366 días) | a) Reporting API | [1][3] | CONFIRMADA | Las cinco operaciones citadas. «fetches orders from all legal entities under the Amazon Business account». `orderStartDate` no más de 366 días antes de `orderEndDate`. |
| 7 | Máximo 100 resultados por página con `nextPageToken` | a) | [3][4] | CONFIRMADA | «Each Reporting API request can return a maximum of 100 results»; `nextPageToken`. |
| 8 | Regiones de la Reporting API: NA (US, CA, MX), EU (UK, DE, FR, IT, ES, IN), FE (JP) | a) | [1] | CONFIRMADA | Igual a lo citado. |
| 9 | Reporting API requiere el rol «Amazon Business Analytics» | a) | [1][9] | CONFIRMADA | «Gain access to the Amazon Business Analytics role». |
| 10 | `productDetails.serialNumbers` = «List of serial numbers associated with the product»; sin nota de cuándo se llena | b) | [2] | CONFIRMADA | Descripción literal; no hay nota de cuándo se llena. **Pero** los ejemplos del modelo traen el campo lleno (dos seriales en una línea con cantidad cinco). Ver corrección C3-4. |
| 11 | La guía dice que sirve para «review purchase serial numbers» y en sus dos ejemplos vale `null` | b) | [3] | CONFIRMADA | Una frase con «review purchase serial numbers»; dos ejemplos, ambos `"serialNumbers": null`. |
| 12 | `shippingAddress` con `countryCode` ISO 3166-1 alfa-2 por envío | e); paso 3 | [2] | CONFIRMADA | «The country code in ISO 3166-1 alpha-2 format»; el patrón exige dos letras mayúsculas. |
| 13 | `getShipmentLineItemReports` trae `orderLineItemId`, `quantity`, `shipmentId`, `orderId`; la línea no trae la dirección | e); paso 3 | [4] | CONFIRMADA | Los cuatro campos están (los identificadores, anidados en `orderMetadata` y `shipmentMetadata`); no hay campo de dirección. |
| 14 | El esquema no tiene un campo de entidad legal | e) | [2] | CONFIRMADA | Ningún campo de entidad legal en las respuestas. |
| 15 | La Reporting API no trae la factura | a) Campos | [2][5][8] | CONFIRMADA | El modelo no tiene campos ni operaciones de factura. |
| 16 | Perfil de desarrollador aprobado por Amazon Business; los roles se piden en el formulario y los asigna Amazon tras revisar | a) Requisitos | [10][9] | CONFIRMADA | «Amazon Business will evaluate the information and approve or deny your request»; «The Amazon Business team assigns roles after they review your request»; los roles se marcan en el formulario (DRAF). |
| 17 | Consentimiento de un administrador de todas las entidades legales | a) Requisitos; Riesgos | [11] | CONFIRMADA | «This user account must be the admin for all legal entities under the Amazon Business account». |
| 18 | Token de acceso: una hora; de actualización: no expira salvo revocación; código OAuth: cinco minutos | a) Requisitos | [11] | CONFIRMADA | Las tres frases, literales. |
| 19 | Un token por región de marketplace | a) Requisitos | [11][12] | CONFIRMADA | «Each regional Amazon Business marketplace has a unique token». |
| 20 | App privada autoautorizada; límites de velocidad no publicados (se piden al contacto); sandbox estático para algunas API | a) Requisitos | [12] | CONFIRMADA | «Private app… self-authorized»; «To request an increase in TPS, please reach out to your Amazon Business point of contact»; «a static sandbox environment for select APIs». |
| 21 | «Las APIs protegen datos personales con roles» | Riesgos | [10] | CORREGIR | No está en [10]. Lo dicen [9] y [12]: «Roles protect access to personally identifiable information (PII) and other sensitive data». |
| 22 | Business Analytics: reportes de conciliación, pedidos, devoluciones, reembolsos, envíos y ahorros; CSV; plantilla; «check unfamiliar or unknown charges… to an order ID»; «Get order documents» en lote; visibilidad por rol | a) Business Analytics | [13] | CONFIRMADA | Todo literal en la ayuda. Los administradores raíz y de finanzas ven todo; los de grupo, su grupo y subgrupos. |
| 23 | Hasta 2.000 documentos; correos mensuales automáticos de gasto | a) | [14] | CONFIRMADA | «Download up to 2,000 purchase documents»; «automated monthly spend emails». No se encontró programación de reportes (se mantiene Por confirmar). |
| 24 | Business Order Information: campos como ubicación o centro de costo, obligatorios o con lista (hasta 500 opciones); aparecen en facturas PDF, reportes y Reconciliation API; no aplica a punchout | e); paso 3 | [15][6] | CONFIRMADA | «add up to 500 options»; «Check the Required checkbox»; facturas PDF y reportes Orders, Shipments, Refunds y Reconciliation. Precisión: «BOI is not currently enabled for Punchout customers». |
| 25 | «Ship to multiple addresses»: un producto, grupos con direcciones compartidas, máximo 50 artículos | e); paso 3 | [16] | CONFIRMADA | «limited to a single product to groups with ‘Shared Addresses’… maximum of 50 items in a single purchase»; la cantidad se multiplica por las direcciones. |
| 26 | Términos de Amazon Business: «You may not use data mining, robots, or similar data gathering and extraction tools in connection with Amazon Business»; sección de licencia y software; actualizados el 28-10-2026 | En cinco líneas; Riesgos | [17] | CONFIRMADA | Texto literal en la sección 14 «LICENSE; SOFTWARE». «Last updated: October 28, 2026». |
| 27 | El inicio de sesión usa códigos de un solo uso en dispositivos no confiables | Riesgos | [18] | CONFIRMADA | En dispositivos nuevos o no confiables se combina la clave con un código de seguridad (texto, llamada o app autenticadora). |
| 28 | Servicios de TI: etiqueta de activo, garantías extendidas del fabricante, inscripción en MDM (Apple Business, Autopilot, Chrome Enterprise) antes de la entrega; inscripción automática de Apple tras verificar; se contratan con el ejecutivo de cuenta | b) | [19] | CONFIRMADA | Literal. Matiz: Apple Business se activa por autoservicio; lo demás, con el ejecutivo de cuenta. |
| 29 | App de QuickBooks: una vez al día; la conecta el administrador principal; fecha de inicio fija; no se sabe si trae número de orden o factura | a) Integraciones | [20] | CONFIRMADA | «checks your Amazon Business account once a day»; «as the primary administrator»; «This date can't be changed». La página no menciona número de orden ni adjunto. |
| 30 | SAP Concur: compras de Amazon Business aparecen solas; gasto de EE. UU.; gratis en el App Center | a) Integraciones | [21] | CONFIRMADA | Literal. Nota: el anuncio es de 2021. |
| 31 | «Más de 300 sistemas de compras, entre ellos Coupa y Oracle, por punchout e inicio de sesión único» | a) Integraciones | [24] | CORREGIR | Cita equivocada: [24] es la página de Intune y no dice nada de esto. El dato aparece en la página «Systems integration» de Amazon Business (solo visto en extracto de buscador; no leída). |
| 32 | El reclamo de un plan de protección pide número de orden y fecha | b); paso 6 | [22] | CONFIRMADA | «You will need your order number and purchase date to submit a claim». No menciona el serial. |
| 33 | Intune `managedDevice`: `serialNumber`, `manufacturer`, `model`, `userPrincipalName`, `enrolledDateTime`; inventario cada siete días | b) | [23][24] | CONFIRMADA | Los cinco campos existen. «Hardware and software inventory refreshes… every seven days, starting from the date of enrollment» (en [24]). |
| 34 | Autopilot expone `serialNumber` y `purchaseOrderIdentifier` | b) | [25] | CONFIRMADA | Ambos campos en el recurso. |
| 35 | Jamf Pro: `hardware.serialNumber` | b) | [26] | CONFIRMADA | «hardware.serialNumber — Hardware serial number». |
| 36 | Cloud Identity: `serialNumber`, `assetTag`, `model`, `manufacturer`, tipo; ChromeOS: `annotatedAssetId`, `annotatedLocation` | b) | [29][30] | CONFIRMADA | Campos presentes (no se revisó la lista completa de tipos de dispositivo). |
| 37 | API de Apple Business: `serialNumber`, `orderNumber`, `orderDateTime`, `purchaseSourceType` (APPLE, RESELLER, MANUALLY_ADDED) y cobertura AppleCare (estado, inicio, fin, tipo) | b); paso 6 | [27][28] | CONFIRMADA | Campos presentes; la cobertura trae `status`, `paymentType`, `description`, `startDateTime`, `endDateTime`, entre otros. |
| 38 | AppSheet: escaneo con cámara (Code 128, QR, Data Matrix…); solo planes Core o Enterprise; no funciona en el navegador | b); paso 6 | [31] | CONFIRMADA | «supported for Core and Enterprise plans only»; «Scanning is not supported: When running an app in a web browser». |
| 39 | CIS 1.1: inventario «accurate, detailed, and up-to-date»; dueño, área, nombre, dirección de hardware, si está aprobado; revisión al menos dos veces al año | c) | [32] | CONFIRMADA | Literal; «Review and update… bi-annually, or more frequently». |
| 40 | FEMA: descripción, año, marca y modelo, fotos o video; guardarlo accesible; revisar la póliza cada año | c) | [33] | CONFIRMADA | Literal en el PDF. |
| 41 | IRS *de minimis*: procedimiento contable consistente existente al inicio del año fiscal; elección anual | c) | [34] | CONFIRMADA | «in accordance with a consistent accounting procedure or policy existing at the beginning of the taxable year»; «An annual election». |
| 42 | Historial de versiones: hasta 15 versiones con nombre en hojas; historial por celda con omisiones; solo quien edita lo ve | d) | [37] | CONFIRMADA | «up to 15 names versions per spreadsheet»; omite filas borradas y cambios por fórmulas; «If you don't have permission to edit a file, you won't be able to see the version history». |
| 43 | Rangos protegidos: restringen o advierten; no son medida de seguridad | d); Riesgos | [36] | CONFIRMADA | «This shouldn’t be used as a security measure». |
| 44 | API de Sheets: 300 lecturas y 300 escrituras por minuto por proyecto, 60 por usuario; 180 segundos; `INSERT_ROWS` | d) | [38][39] | CONFIRMADA | Tabla de cuotas literal; «more than 180 seconds… timeout»; `insertDataOption=INSERT_ROWS`. |
| 45 | Exportación de Drive limitada a 10 MB; CSV solo primera pestaña | f) | [43][44] | CONFIRMADA | «exported content is limited to 10 MB»; «Comma Separated Values (first-sheet only)». |
| 46 | La tabla dinámica se refresca al cambiar los datos | f) | [42] | CONFIRMADA | «The pivot table refreshes any time you change the source data cells». |
| 47 | Looker Studio conecta una sola pestaña y revisa filas nuevas en cada consulta | f) | [47] | CONFIRMADA | «can connect to a single worksheet»; revisa valores cambiados y filas nuevas. Nota: la página ya nombra el producto «Data Studio». |
| 48 | La coedición de Excel exige OneDrive o SharePoint | d) | [46] | CONFIRMADA | OneDrive, OneDrive for Business o SharePoint Online; SharePoint local no la admite. |
| 49 | Drive para escritorio crea una copia cuando los cambios locales no son compatibles | d) | [45] | CONFIRMADA | Guarda una copia con las ediciones locales cuando «Your local changes are incompatible with changes in the cloud». |
| 50 | Snipe-IT: obligatorios etiqueta, estado y modelo; opcionales serial, orden, fecha, costo, garantía, ubicación, proveedor | c) | [48] | CONFIRMADA | `"required":["asset_tag","status_id","model_id"]`; los opcionales existen. |

**Resumen del proceso 3:** 47 confirmadas, 3 a corregir, 0 sin respaldo. Ninguna corrección cambia una recomendación.

### Proceso 4: puntos de fidelidad

| # | Afirmación (resumida) | Sección | Fuente | Veredicto | Qué dice la fuente |
|---|---|---|---|---|---|
| 1 | Programa (1): con sesión iniciada y tipo de viaje «Business», el número de empresa se añade solo (†) | a) Acreditación | [1][3] | SIN RESPALDO | [1] negó el acceso y no tiene copia archivada utilizable. La copia archivada de [3] no lo dice. Solo un extracto de buscador. |
| 2 | Las agencias ponen el número de empresa en un SSR antes de la salida (†) | a) | [4] | CONFIRMADA | Copia archivada (2026) de la guía: el número va en el campo **SSRCLID**, con observaciones en SSROTHS; «can be added to an eligible reservation at any time prior to departure». |
| 3 | La empresa acumula aunque el viajero no esté registrado; el viajero solo obtiene beneficios propios si se registra (†) | a) | [4] | CONFIRMADA | Copias archivadas de [3] y [4]: la empresa gana millas en todo viaje elegible; los viajeros que se registran ganan Loyalty Points adicionales. |
| 4 | «Los datos deben estar en la reserva antes de la salida para que el viaje sea elegible» (†) | a) | [1] | CORREGIR | No se pudo leer [1]. Lo respalda [4] (archivado), para reservas por agencia: «traveler information must be included in the reservation before departure». |
| 5 | Programa (1): «El número puede añadirse hasta antes de la salida» (†) | a) Plazos; paso nuevo; e) | [1] | CORREGIR | Lo dice [4] (archivado), **solo para reservas por agencia**. Para reservas directas no hay respaldo: un blog afirma lo contrario (no se usa como fuente). |
| 6 | Programa (2): el número se guarda en el perfil y se añade solo al elegir la pestaña de viaje de negocios (†) | a); e) | [8][9] | CONFIRMADA | Copia archivada (2023-09-28) de [8]: «add… SkyMiles for Business ID to their delta.com SkyMiles profile so it will automatically be added to tickets booked on delta.com when the Business travel tab is selected». [7], vigente, menciona ese campo del perfil. |
| 7 | Programa (2): también puede escribirse al pagar | a) | [7] | CONFIRMADA | «Points are earned when a traveler adds their company’s Corporate Rewards Program Member Number to their trip at check out». |
| 8 | El número personal va en la reserva en formato SSR u OSI | a) | [13] | CONFIRMADA | «Some GDS require frequent flyer information in SSR formats while others require OSI formats». |
| 9 | Programa (3): sigue los viajes por los números personales registrados o por un código único de la empresa (†) | a) | [15][16] | CONFIRMADA | Copia archivada (2026-08-12) de [15]: «tracked based upon the MileagePlus account numbers of its registered individual business travelers, or the unique designator (tour code)». |
| 10 | Programa (3): desde febrero de 2024, las empresas con sede en EE. UU. deben emitir por agencia (†) | a); e) | [16] | CONFIRMADA | En [15] archivado: «Effective February 1, 2024, U.S.-based PerksPlus customers can only ticket through a travel agency». |
| 11 | Programa (4): solo acumulan las reservas por los canales para empresas; el viajero da su número y el código de la empresa al reservar o antes del viaje; tarifas básicas, premios y chárter no acumulan | a) | [21] | CONFIRMADA | Canales: herramienta propia, conexión directa o GDS de agencias; número y CID o tour code «at the time of booking or prior to the commencement of travel»; excluye «reward flights, charter flights» y la tarifa Basic. |
| 12 | Latinoamérica (1): el agente emite con el código de cuenta o tour code de la empresa (†) | a) | [23][24] | CONFIRMADA | Copia archivada de [24]: para acumular hay que usar la cuenta de la empresa en el portal corporativo o, si se compra por agencia, compartir el «Tour Code» de acumulación. |
| 13 | Latinoamérica (1): la aerolínea no responde por errores de agencias o administradores (†) | a) | [23] | SIN RESPALDO | El PDF negó el acceso y no se halló copia. |
| 14 | Latinoamérica (2): el colaborador da su cuenta individual y la de empresa al reservar, por cualquier canal | a) | [25] | CONFIRMADA | Cuenta individual y número de cuenta de empresa; agencias, canales de venta, centro de llamadas y sitio web. |
| 15 | Latinoamérica (3): millas en un solo número de empresa, portal con roles (†) | a) | [26] | SIN RESPALDO | Acceso negado; sin copia archivada. |
| 16 | Programa (2): una fuente secundaria cita nueve meses desde la inscripción, tope mensual, administradores y agencia designada | a) Plazos | [14] | CONFIRMADA | La fuente secundaria lo dice. Además, el texto oficial archivado de [8] lo respalda (ver fila 17). |
| 17 | Programa (2): «Páginas regionales anteriores… hablaban de un año» (†) | a) Plazos | [8] | CORREGIR | [8] es la página de EE. UU. Su copia archivada (2023) dice **nueve meses**: «retroactive credit is allowed for a nine (9) month period for qualifying flights purchased and flown after enrollment date»; hasta veinte tiquetes al mes; administradores principales, secundarios y agencias designadas. Agrega que no da crédito retroactivo por errores de emisión de la agencia designada. «Un año» no tiene respaldo. |
| 18 | Programa individual (2): discrepancias por escrito dentro de nueve meses | a) Plazos | [12] | CONFIRMADA | «All account discrepancies must be reported in writing within nine months of date of activity». |
| 19 | Programa (4): sin reclamo retroactivo descrito; los puntos se calculan al completar el tiquete | a) Plazos | [21] | CONFIRMADA | No hay cláusula retroactiva; «calculated after completion of the entire ticket». |
| 20 | Latinoamérica (2): no hay acumulación retroactiva; vuelos anteriores a la inscripción no acumulan; aparece hasta diez días después | a) Plazos; Riesgos | [25] | CONFIRMADA | «the retroactive accrual of flights with Aeroméxico is not applicable…»; vuelos previos a la inscripción excluidos; «up to ten (10) days after the flight completion». |
| 21 | Programa (1): pestaña de reportes con viajes, millas, extractos mensuales, filtros y CSV (†) | a) Reportes; c) | [3] | SIN RESPALDO | La copia archivada de [3] solo dice que el portal permite revisar la actividad, la lista de viajeros y las millas. CSV y extractos mensuales aparecen solo en un extracto de buscador de otra guía del portal. |
| 22 | Programa (1): millas de la empresa separadas de las personales; los gestores las ven en el portal (†) | a) Reportes | [2] | SIN RESPALDO | La copia archivada de [2] es una página sin contenido (aplicación JavaScript). |
| 23 | Programa (2): reportes de extracto, tarjeta y usuarios, «detallados y exportables» | a) Reportes; c) | [7] | CONFIRMADA | «detailed, exportable data from our travel statement, credit card and user reports». |
| 24 | Programa (3): acredita cada mes y avisa por correo del extracto (†) | a) Reportes; c) | [15] | CONFIRMADA | Copia archivada: «Points will be credited on a monthly basis and United will provide the Company with an email message… statement… posted». |
| 25 | Una API de reservas advierte que los proveedores «a menudo no validan» el programa y un dato inválido deja el viaje sin acumular | a) API | [30] | CONFIRMADA | «Suppliers often fail to validate that the correct loyalty programmes were entered… meaning nothing is earned on the scheme». |
| 26 | Los productos de reconocimiento corporativo son del lado de la aerolínea (†) | a) API | [48] | CONFIRMADA | Lectura directa: producto para aerolíneas, «Identify, segment, and offer priority services to corporate travelers». |
| 27 | Aerolínea (A): prohíbe «crawler, indexer, robot, spider, scraper» sin permiso escrito y eludir `robots.txt` | b) | [10] | CONFIRMADA | Literal, cláusulas (b) y (c). |
| 28 | Aerolínea (A): agentes de terceros «a su propio riesgo»; puede negarse a reconocerlos | b) | [10] | CONFIRMADA | «you do so at your own risk»; «reserves the right to refuse to recognize, interact with, or service any Third-Party Agent». |
| 29 | Aerolínea (A): sus términos de IA prohíben el acceso «por medios no autorizados» y eludir la seguridad | b) | [11] | CORREGIR | El texto existe («Access the Service through unauthorized means. Bypass our security measures»), pero esos términos rigen **las herramientas de IA de la propia aerolínea** (chatbots, búsqueda con IA, IVR), no el sitio en general. |
| 30 | Aerolínea (B): prohíbe «page-scrape, robot, crawl, index, spider», «Internet agent»; recolectar información; eludir medidas; la cuenta es personal | b) | [22] | CONFIRMADA | Literal; «circumvent any measures implemented by Southwest aimed at preventing violations»; «your account is personal to you». |
| 31 | Aerolínea (C): términos de noviembre de 2026; ningún «Automated Agent» sin permiso escrito previo (†) | b) | [17] | CONFIRMADA | Copia archivada (2026-12-01): «Last updated: 11/11/2026»; «User may not use an Automated Agent… without United's prior written permission». |
| 32 | Aerolínea (C): la definición cubre asistentes, bots, extractores y funciones del navegador aunque una persona supervise; exenciones (dada como Por confirmar, fuente secundaria) | b); Por confirmar 11 | [20] | CONFIRMADA | Lo confirma el texto primario [17]: «whether or not a person supervises or approves its actions»; exime tecnología de asistencia, navegadores comunes operados por una persona («but not any Automated Agent feature of a browser»), buscadores y herramientas de la aerolínea. |
| 33 | Aerolínea (C): no permite agentes de IA de terceros en las cuentas, ni con permiso del cliente (†) | b) | [18] | CONFIRMADA | Copia archivada: «does not currently allow third-party personal AI agents to access your account… even if you give the agent your login information or permission». |
| 34 | Aerolínea (C): el contrato de transporte restringe los agentes de IA (†) | b) | [19] | CONFIRMADA | Copia archivada: define «AI Agent» y lista «The use of AI Agents to make, modify or service a Ticket» como práctica prohibida; esas reservas pueden cancelarse. |
| 35 | Aerolínea (D): verificar el consentimiento escrito del proveedor de IA; prohíbe herramientas no autorizadas para reservas o cuentas; publica un correo para pedir aprobación (†) | b); paso 5 | [5] | CONFIRMADA | Copia archivada (2026-11-17): «verify that the third party provider… has obtained American’s express written consent»; prohíbe «unauthorized Third Party AI Tools to make or manage… bookings or to manage your AAdvantage account»; publica un correo de solicitud. |
| 36 | Aerolínea (D): el programa prohíbe dar acceso a la cuenta a servicios en línea de terceros (†) | b) | [6] | CONFIRMADA | Copia archivada (2026-12-07): «may not give or approve access… by any third party on-line service». Matiz: admite que una persona supervisada use la cuenta, con aprobación, solo para apoyo administrativo. |
| 37 | NDC es un estándar abierto de IATA basado en XML | c) | [28] | CONFIRMADA | «XML-based data transmission standard… open to any third party». |
| 38 | Entre las capacidades de NDC está la compra con programa de fidelidad (†) | c) | [29] | SIN RESPALDO | El PDF redirige a un inicio de sesión de IATA. No se intentó entrar. |
| 39 | El perfil del viajero guarda los números de fidelidad y la herramienta los copia en cada reserva | c) | [31] | CONFIRMADA | «loyalty numbers… carries over automatically into every trip booked». |
| 40 | En otra herramienta, el administrador configura códigos corporativos y comparte el perfil con el proveedor (†) | c) | [33] | SIN RESPALDO | La página de SAP Learning da 404; el PDF de la comunidad no se pudo leer. |
| 41 | En una tercera herramienta, si el número se añade después de reservar, hay que ponerlo en la reserva vigente | c) | [34] | CORREGIR | La fuente solo dice que el número del perfil se aplica a búsquedas y reservas futuras. No dice nada de las reservas ya hechas. |
| 42 | Una herramienta marca las reservas importadas o hechas fuera (†) | c) | [32] | SIN RESPALDO | La página es una aplicación sin contenido legible. |
| 43 | La API de Gmail busca con la sintaxis avanzada (`q`) | d) | [36] | CONFIRMADA | «supports most of the same advanced search syntax as the Gmail web interface». |
| 44 | `q` no funciona con el permiso de solo metadatos | d); paso 3 | [37] | CONFIRMADA | «Parameter cannot be used when accessing the api using the gmail.metadata scope». |
| 45 | El marcado de reserva de vuelo admite número de tiquete y membresía del programa | d); paso 3 | [42][43] | CONFIRMADA | `ticketNumber` y `programMembership` («frequent flyer… applied to the reservation»). |
| 46 | `gmail.readonly` es restringido; si una app guarda o transmite datos restringidos desde servidores, requiere evaluación de seguridad | d) | [35][40] | CONFIRMADA | Aparece en la tabla «Restricted scopes»; «If you store restricted scope data on servers (or transmit), then you must go through a security assessment». |
| 47 | App interna con pantalla de consentimiento interna: sin revisión adicional de Google (†) | d); paso 3 | [39] | CONFIRMADA | Lectura directa: «use of restricted or sensitive scopes doesn't require further review by Google». |
| 48 | El administrador de Workspace puede bloquear, limitar o marcar como confiable cada app, y restringir permisos de Gmail de alto riesgo (†) | d); paso 3 | [41] | CONFIRMADA | Lectura directa: Trusted, Limited, Specific Google data, Blocked; «For Gmail, Google Drive, and Google Chat, you can specifically restrict access to high-risk scopes». |
| 49 | La API de Gmail tiene cuotas por usuario y por minuto | d) | [38] | CONFIRMADA | Cuotas «Per minute per project» y «Per minute per user per project». |
| 50 | Algunos emisores entregan archivos con nombre del viajero y número de tiquete (†) | c); paso 1 | [44][45] | CONFIRMADA | Lectura directa: [44] `PAX_NM` (nombre del viajero) y `TICKET_NO`; [45] «Passenger… Name of traveler» y «Ticket #». Matiz: [44] es una cuenta de viajes centralizada, no una tarjeta individual. |
| 51 | Los tres primeros dígitos del tiquete identifican a la aerolínea emisora (código contable IATA) (†) | paso 2 | [46] | CONFIRMADA | Lectura directa: «Accounting Code… used on tickets as the first three characters of the ticket number». |
| 52 | NIST no acepta el correo como canal de autenticación (†) | paso 5; Riesgos | [47] | CONFIRMADA | Lectura directa. SP 800-63B-4: «Email SHALL NOT be used for out-of-band authentication». FAQ: «does not allow the use of email as a channel for single or multi-factor authentication processes». Ver C4-7 para la redacción precisa. |
| 53 | Varias páginas de aerolíneas negaron el acceso a solicitudes automatizadas (observado) | Riesgos | — | CONFIRMADA | Se repitió hoy: respuestas 403 o 401 en cuatro sitios de aerolíneas y sin respuesta en un quinto. |
| 54 | «Los términos revisados prohíben eludir medidas técnicas y de seguridad, y el captcha es una de ellas» | paso 4 | [10][11][22][5] | CORREGIR | Las cláusulas sobre medidas de seguridad existen, pero ninguna fuente nombra el captcha. Esa parte es **Inferido**. |
| 55 | «El alcance exacto… Las fuentes secundarias difieren» | Por confirmar 11 | [20] | CORREGIR | Solo se cita una fuente secundaria, y el texto primario archivado de [17] resuelve el alcance (fila 32). |

**Resumen del proceso 4:** 40 confirmadas, 7 a corregir, 8 sin respaldo.

### Revisión de contenido

- **Aerolínea de la empresa:** el proceso 4 no la identifica. Los nombres de aerolíneas solo aparecen en la lista de fuentes. En el cuerpo se usan etiquetas genéricas. **Sin observaciones.**
- **Nombres de la empresa o de personas:** no aparecen en ninguno de los dos informes. Solo se usan cargos (Project Manager, Gerente, TI).
- **Montos y símbolos de moneda:** no hay. Las cifras que aparecen son límites técnicos (páginas, cuotas, días, opciones).
- **Palabras vetadas** (las cinco de la lista del encargo, nombres de asistentes y de sus empresas): no aparecen.
- **Observación editorial del proceso 4:** las etiquetas no coinciden entre secciones. El «Programa (1)» de la sección (a) es la «Aerolínea (D)» de la sección (b). El «(2)» es la «(A)», el «(3)» es la «(C)» y el «(4)» es la «(B)». Conviene usar una sola numeración.

### Correcciones que hay que aplicar

#### Proceso 3

**C3-1.** Sección «a) Qué ofrece Amazon Business…», bloque **Document API**, primera viñeta. Texto propuesto:
> Descarga facturas y notas de crédito en PDF con tres operaciones: `createReport` (pide el reporte), `getReport` (se consulta hasta que termina y devuelve el identificador del documento) y `getReportDocument` (devuelve la URL y la compresión para descargarlo). La documentación advierte que los pasos varían por región [8]. **Explícito.**

**C3-2.** Sección «a)», bloque **Integraciones**, viñeta **Punchout**. Quitar [24]: esa referencia es la página de Intune. Texto propuesto:
> **Punchout.** Amazon Business declara integración con más de 300 sistemas de compras, gastos, identidad y abastecimiento, entre ellos Coupa y Oracle [nueva fuente: Amazon Business — Systems integration, https://business.amazon.com/en/solutions/systems-integration]. **Por confirmar:** es una cifra comercial y la página no se leyó directamente.

**C3-3.** Sección «Riesgos y límites», viñeta **Datos personales**. Texto propuesto:
> Los roles protegen el acceso a la información de identificación personal y a otros datos sensibles [9][12]. **Explícito.**

**C3-4.** Sección «b) ¿Amazon Business entrega números de serie?», añadir después de la segunda viñeta. No cambia la conclusión, que sigue en Por confirmar. Texto propuesto:
> En cambio, los ejemplos del modelo de la Reporting API muestran el campo lleno: dos seriales en una línea con cantidad cinco. Son ejemplos ilustrativos y no prueban que Amazon lo llene en compras reales [2]. **Explícito** (ejemplo) e **Inferido** (alcance).

**C3-5 (menor).** Paso 3, columna «Límites». Cambiar «Business Order Information no está disponible para compras por punchout» por:
> Business Order Information no está habilitado hoy para clientes que compran por punchout [15].

**C3-6 (menor).** Sección «a)», viñeta de SAP Concur. Añadir «(anuncio de 2021)». En la sección «f)» y en el paso 7, anotar que la página de [47] ya nombra el producto «Data Studio».

#### Proceso 4

**C4-1.** Sección «(a)», «Plazos para reclamar créditos retroactivos», viñeta **Programa (2) de EE. UU.** Sustituir la viñeta completa por:
> **Programa (2) de EE. UU.** Los términos oficiales del programa (copia archivada en Wayback Machine del 2023-09-28 de [8]) dicen: «If the SkyMiles for Business ID isn’t included at the time of booking or ticketing, retroactive credit is allowed for a nine (9) month period for qualifying flights purchased and flown after enrollment date». Los administradores principales y secundarios y las agencias designadas pueden enviar hasta veinte tiquetes elegibles al mes (Explícito, versión archivada; falta confirmar la vigente). La fuente secundaria [14] coincide. El mismo texto dice que no da crédito retroactivo para corregir errores de emisión de la agencia designada (Explícito, versión archivada). Las reglas del programa individual piden reportar las discrepancias por escrito dentro de nueve meses desde la actividad (Explícito; [12]).

Eliminar la frase «Páginas regionales anteriores del mismo programa hablaban de un año». En «Por confirmar», punto 9, cambiar a: «Confirmar que el plazo de nueve meses sigue vigente; solo se leyó la versión archivada de 2023».

**C4-2.** Sección «(a)», «Plazos para reclamar créditos retroactivos». Añadir una viñeta que hoy falta:
> **Programa (3) de EE. UU.** Desde el 31 de marzo de 2024 no se concede crédito retroactivo si el código de la empresa (tour code) no estaba en la reserva original. Las disputas sobre el gasto se presentan por escrito dentro de seis meses desde el viaje (Explícito; copia archivada del 2026-08-12 de [15]).

En «En cinco líneas», punto 1, añadir [15] a las referencias.

**C4-3.** Sección «(a)», «Cómo se acredita…», **Programa (1)**:
- Primera viñeta («Al reservar con la sesión iniciada…»): cambiar la etiqueta a «Por confirmar (no se pudo leer la fuente)».
- Viñeta de agencias: «Las agencias deben poner el número de empresa en el campo SSR CLID, con las observaciones del programa en SSR OTHS, antes de la salida (Explícito; copia archivada de [4])».
- Viñeta «La empresa acumula aunque…»: cambiar la etiqueta a «Explícito; copias archivadas de [3] y [4]».
- Viñeta «Los datos deben estar en la reserva…»: «En reservas por agencia, los datos del viajero deben estar en la reserva antes de la salida para ganar beneficios propios (Explícito; [4])».

En «Plazos», viñeta **Programa (1)**: «En reservas por agencia, el número de empresa puede añadirse en cualquier momento antes de la salida (Explícito; [4]). Para reservas directas no se verificó (Por confirmar). No se encontró un procedimiento para viajes ya volados (Por confirmar)».

En el «Paso nuevo… antes del vuelo»: «En al menos un programa, en reservas por agencia, el número puede añadirse hasta antes de la salida…».

**C4-4.** Sección «(b)», **Aerolínea de EE. UU. (C)**. Cambiar las tres marcas † por «Explícito (copia archivada)» y sustituir la subviñeta de la fuente secundaria por:
> La definición de «Automated Agent» cubre asistentes o agentes de IA, bots, extractores, extensiones y funciones del navegador o de apps que actúan de forma autónoma o semiautónoma, «whether or not a person supervises or approves its actions». No restringe la tecnología de asistencia, los navegadores comunes operados por una persona (pero no las funciones de agente del navegador), los buscadores que indexan páginas públicas ni las herramientas de la aerolínea (Explícito; copia archivada del 2026-12-01 de [17], «Last updated: 11/11/2026»; [20] coincide).

Ajustar también las otras dos subviñetas:
- [18]: «no permite hoy que agentes personales de IA de terceros entren a la cuenta o actúen en nombre del cliente, aunque este les dé su clave o su permiso».
- [19]: «el contrato de transporte define “AI Agent” y cuenta el uso de agentes de IA para hacer, modificar o gestionar un tiquete entre las prácticas prohibidas; esas reservas pueden cancelarse».

En «Por confirmar», punto 11: eliminarlo o reemplazarlo por «Resuelto con el texto primario de [17]».

**C4-5.** Sección «(b)», **Aerolínea de EE. UU. (A)**, tercera subviñeta. Texto propuesto:
> Sus términos de IA, que rigen las herramientas de IA de la propia aerolínea (chatbots, búsqueda con IA, atención por voz), prohíben acceder al servicio «through unauthorized means» y eludir sus medidas de seguridad (Explícito; [11]).

**C4-6.** Sección «(b)», **Aerolínea de EE. UU. (D)**:
- Cambiar † por «Explícito (copias archivadas del 2026-11-17 de [5] y del 2026-12-07 de [6])».
- Añadir a la subviñeta de [6]: «Admite que una persona del hogar o supervisada directamente use el número y la clave, con aprobación, solo para apoyo administrativo».

**C4-7.** Sección «Riesgos y límites», viñeta **Seguridad**, y paso 5, columna «Límites». Texto propuesto:
> NIST SP 800-63B-4 establece que «Email SHALL NOT be used for out-of-band authentication», porque el correo puede abrirse solo con contraseña y puede interceptarse o desviarse. Su FAQ dice que la guía no permite el correo como canal de autenticación de uno o varios factores. Los códigos de recuperación y los de verificación del correo no cuentan como autenticación (Explícito; [47], lectura directa). La guía obliga a las agencias federales de EE. UU.; aquí se usa como referencia de buena práctica (Inferido). Un asistente que lee el código anula el propósito del segundo factor (Inferido).

**C4-8.** Paso 4, columna «Límites». Cambiar por:
> Los términos revisados prohíben eludir medidas técnicas y de seguridad [5][10][11][22] (Explícito). Que el captcha sea una de esas medidas es Inferido.

**C4-9.** Sección «(a)», «Reportes o extractos», **Programa (1)**. Texto propuesto:
> La copia archivada de [3] solo dice que el portal permite revisar la actividad de la cuenta, la lista de viajeros y las millas ganadas (Explícito). Los reportes exportables en CSV, los filtros por fecha y los extractos mensuales no se pudieron leer en una fuente directa (Por confirmar). Que las millas de la empresa vayan separadas de las personales tampoco se pudo leer ([2], Por confirmar).

En la sección «(c)», viñeta «Extractos del programa», quitar [3] como respaldo explícito.

**C4-10.** Sección «(c)», tercera subviñeta de herramientas ([34]). Texto propuesto:
> En una tercera herramienta, el número se agrega en el perfil y se aplica a las búsquedas y reservas futuras (Explícito; fuente universitaria [34]). No se encontró qué pasa con las reservas ya hechas (Por confirmar).

**C4-11.** Sección «(a)», **Ejemplo de Latinoamérica (1)**:
- Primera subviñeta: «Para acumular hay que usar la cuenta de la empresa registrada en el portal corporativo o, si se compra por agencia, compartir el “Tour Code” de acumulación (Explícito; copia archivada de [24])».
- Segunda subviñeta ([23]): cambiar a «Por confirmar (no se pudo leer la fuente)».

**C4-12.** Afirmaciones con † que ya se leyeron directamente: cambiar † por «Explícito» en las citas de [39], [41], [44], [45], [46], [47] y [48]. En [44], precisar que es un archivo de una cuenta de viajes centralizada.

**C4-13.** Afirmaciones con † que siguen sin respaldo: cambiar a «Por confirmar» las que se apoyan solo en [1] (añadido automático con el tipo «Business»), [2], [3] (reportes en CSV), [23] (exención de responsabilidad), [26], [29], [32] y [33].

**C4-14 (editorial).** Usar una sola numeración para los programas de ejemplo en las secciones (a), (b) y (e) (ver «Revisión de contenido»).

## Piezas transversales

## Verificación adversarial de «Piezas transversales»

**Método.**

- Las fuentes externas se abrieron el 2026-12-23. Las páginas de Intuit, que se cargan con JavaScript, se leyeron con un lector que ejecuta la página.
- Las internas se leyeron con `git show origin/dev:<ruta>` ([I1] a [I3]) y `git show origin/feat/IFCORE-619-agente-n8n:<ruta>` ([I4] a [I8]).
- **Veredictos:**
  - **CONFIRMADA:** la fuente lo dice.
  - **CORREGIR:** la fuente dice otra cosa o algo más preciso.
  - **SIN RESPALDO:** no se pudo comprobar.

**Resultado:** 86 afirmaciones revisadas.

| Veredicto | Cantidad |
|---|---|
| CONFIRMADA | 73 |
| CORREGIR | 12 |
| SIN RESPALDO | 1 |

**Confidencialidad.** Se buscó en `transversal.md`:

- nombres de la empresa y de personas;
- montos y símbolos de moneda;
- las cinco palabras que prohíbe la regla de rastros del proyecto;
- nombres de proveedores de modelos de lenguaje y nombres de sitios del laboratorio.

**No hay ninguno.** Las coincidencias de la búsqueda eran falsos positivos: «llamada» y «scopes». [F54] omite a propósito las URL para no nombrar a los proveedores.

### Tabla

| # | Afirmación (resumida) | Sección | Fuente | Veredicto | Qué dice la fuente |
|---|---|---|---|---|---|
| 1 | El nodo Wait reanuda de cuatro formas (intervalo, hora fija, llamada a la URL, formulario). La URL es única por ejecución. Admite tiempo máximo y autenticación Basic, Header, JWT o ninguna | (a) n8n | F1 | CONFIRMADA | Lista las cuatro condiciones. «This generated URL is unique to each execution». «Limit Wait Time». Basic Auth, Header Auth, JWT Auth y None |
| 2 | «Si la espera dura 65 segundos o más, n8n guarda los datos de la ejecución en la base». En la tabla de garantías: sobrevive «si la espera dura 65 segundos o más» | (a) n8n y tabla de garantías | F1 | CORREGIR | «When the workflow pauses it offloads the execution data to the database». La excepción de los 65 segundos es solo para las esperas por tiempo: «For wait times less than 65 seconds, the workflow doesn't offload». Una espera por llamada o por formulario, que es la de una aprobación, siempre se guarda |
| 3 | La página del nodo Wait no documenta qué pasa si n8n se reinicia durante una espera | (a) n8n | F1 | CONFIRMADA | La página no lo menciona |
| 4 | Gmail «Send and Wait for Approval»: solo aprobar o aprobar y rechazar. Para aprobaciones complejas, el nodo Wait. No documenta cómo se protege el enlace | (a) n8n | F3 | CONFIRMADA | «Approve Only (default)» y «Approve and Disapprove». «For more complex approvals, consider using the Wait node». No hay nada sobre la protección del enlace |
| 5 | Slack, aprobación: restringe quién aprueba y registra el identificador, el nombre y el correo. Con la lista vacía aprueba cualquiera. Pide HTTPS público, Interactivity, el secreto de firma y una aplicación por instancia | (a) n8n | F2 | CONFIRMADA | Todo está en la página. **Matiz:** registra también el `username`, y el correo solo si la aplicación tiene el alcance `users:read.email` |
| 6 | La revisión humana de herramientas pausa antes de una herramienta marcada, por Slack, Gmail, Teams, Telegram u otros. n8n no verifica versiones de política | (a) n8n | F4 | CONFIRMADA | «The workflow pauses and sends an approval request». Lista nueve canales. Sobre `policyVersion` y los demás campos: «n8n doesn't provide them». Sugiere poner la comprobación dentro de la herramienta |
| 7 | El formulario admite varios pasos y exige empezar con un Form Trigger. La página no documenta el control de acceso | (a) n8n | F5 | CONFIRMADA | Todo está en la página. No hay nada sobre el control de acceso |
| 8 | El flujo de error empieza con un Error Trigger. `retryOf` aparece en los reintentos | (a) n8n | F6 | CONFIRMADA | «must start with the Error Trigger». `retryOf` está «only present when the execution is a retry» |
| 9 | `interrupt()` pausa y guarda. Se reanuda con `Command(resume=...)` y el mismo `thread_id`. Recomienda un guardado durable en producción | (a) LangGraph | F14 | CONFIRMADA | «You must use the same thread ID…». «use a durable checkpointer in production» |
| 10 | Al reanudar, el nodo se ejecuta otra vez desde su inicio. Lo previo debe ser idempotente | (a) LangGraph | F14 | CONFIRMADA | «The node restarts from the beginning of the node where the interrupt was called». Sección «Side effects called before interrupt must be idempotent» |
| 11 | Aprobación fuera del grafo: el valor de reanudación es un acuse; si cambia la solicitud, va un trabajo nuevo; tras una pausa larga se vuelve a leer el estado externo | (a) LangGraph | F14 | CONFIRMADA | Sección «When approval lives outside the graph»: «treat the resume value as acknowledgement…», «submit a new governed job…», «re-read external state…» |
| 12 | Tabla de modos `exit`, `async` y `sync`, con su riesgo | (a) LangGraph | F15 | CONFIRMADA | Coincide palabra por palabra. La página no dice cuál es el modo por defecto, y el informe tampoco lo afirma |
| 13 | Un hilo nuevo que se cae antes de su primer guardado queda como si nunca se hubiera iniciado | (a) LangGraph | F15 | CONFIRMADA | «indistinguishable from a thread that was never invoked» |
| 14 | Escrituras pendientes. SQLite para experimentar y Postgres, MongoDB o Cosmos DB para producción. Serializador cifrado con la clave en una variable de entorno | (a) LangGraph | F15 | CONFIRMADA | «you don't re-run the successful nodes». SQLite «Ideal for experimentation and local workflows». La clave va en `LANGGRAPH_AES_KEY` |
| 15 | Las corridas programadas del servidor de agentes usan por defecto `durability: async` | (a) LangGraph | F17 | CONFIRMADA | El esquema de Create Cron tiene `default: async` |
| 16 | `multitask_strategy` admite reject, rollback, interrupt y enqueue; el defecto es enqueue | (a) LangGraph | F17 | CONFIRMADA | Está en «Create Thread Cron», no en «Create Cron». Enumeración de los cuatro valores con `default: enqueue` |
| 17 | Cron: sobre un hilo o sobre hilos nuevos; zona IANA, UTC por defecto; fecha de fin; `on_run_completed`; `if_exists`; borrar los cron que no se usan porque generan llamadas al modelo | (b) Servidor de agentes | F16, F17 | CONFIRMADA | El campo `timezone` es IANA y nulo equivale a UTC. Hay `end_time`. `on_run_completed` es `delete` por defecto. `if_exists` admite `raise` (por defecto) o `do_nothing`. «rack up unwanted API charges to the LLM» |
| 18 | Opciones de alojamiento: nube con plan de pago, instancia propia con plan empresarial, híbrido e independiente | (b) Dónde se aloja | F18 | CONFIRMADA | «Requires a Plus plan or above» y «Requires the Enterprise plan…». En el híbrido, el plano de control lo gestiona el proveedor |
| 19 | El servidor independiente no debe correr sin servidor: escalar a cero puede perder tareas | (b) | F19 | CONFIRMADA | «Do not run standalone servers in serverless environments. Scale-to-zero may cause task loss» |
| 20 | Los disparadores instalables corren con la cuenta de quien los creó | (a) Apps Script | F20 | CONFIRMADA | «always run under the account of the person who created them» |
| 21 | No se activan con usuarios de solo lectura | (a) Apps Script | F20 | CONFIRMADA | **Matiz:** dice «They don't run if a file is opened in read-only (view or comment) mode» |
| 22 | Las ejecuciones de scripts y las llamadas por API no disparan disparadores | (a) Apps Script | F20 | CONFIRMADA | «Script executions and API requests don't cause triggers to run» |
| 23 | Si fallan, avisan por correo y quedan en el registro de ejecuciones | (a) Apps Script | F20 | CONFIRMADA | Cita el correo de aviso y el registro |
| 24 | Por horario: desde cada minuto hasta una vez al mes, en la zona del script. Un disparador de las 9 puede correr entre las 9 y las 10 | (b) Apps Script | F20 | CONFIRMADA | «as frequently as every minute or as infrequently as once per month». «Apps Script chooses a time between 9 AM and 10 AM» |
| 25 | Seis minutos por ejecución, un tiempo diario de disparadores según la cuenta y 20 disparadores por usuario y por script | (a) Límites | F21 | CONFIRMADA | 6 min por ejecución. 90 min al día (cuenta gratuita) o 6 h (Workspace). 20 por usuario y por script |
| 26 | LockService ofrece bloqueos por script, por documento y por usuario | (a) | F22 | CONFIRMADA | `getScriptLock`, `getDocumentLock` y `getUserLock`, con esa semántica |
| 27 | La aplicación web corre como el dueño o como el usuario. Las opciones de acceso no están en esa página | (a) | F23 | CONFIRMADA | «Execute the app as me» y «as user accessing». No lista las opciones de acceso |
| 28 | Desde septiembre de 2026, Apps Script tiene regiones de datos: proyectos, disparadores y propiedades quedan en la región. Procesar en la región, solo en ediciones como Enterprise Plus | (b) Tabla de lugares | F24 | CORREGIR | Publicado el 16 de septiembre de 2026. Las regiones de datos en sí, no solo el procesamiento, existen únicamente en Enterprise Plus y Frontline Plus (guardado y procesamiento) y en Education Standard y Plus (solo guardado) |
| 29 | `requestid`: único por compañía; hasta 50 caracteres, o 36 en lotes; el mismo `requestid` devuelve la respuesta original | (a) Evitar escribir dos veces | F32 | CONFIRMADA | Coincide. **Matiz:** en los lotes, el identificador de lote también tiene que ser el mismo, y con `requestid` cada uno admite 10 caracteres |
| 30 | `DocNumber` no es una clave de idempotencia. Antes de reintentar una creación, se consulta si ya existe | (a) | F32 | CONFIRMADA | «DocNumber is not a system-level idempotency key». Patrón 2, «Query before retry» |
| 31 | `SyncToken` funciona como bloqueo optimista y un valor desactualizado da el error 5010. Fuente: «foro oficial de ayuda» | (a) | F35 | CORREGIR | Es un hilo del foro **de la comunidad** («Developer Community»), de 2017, respondido por otros participantes: «Stale object means someone else has modified the data… read the record first, get the synctoken». La etiqueta Inferido es correcta. Lo que hay que corregir es la descripción de la fuente |
| 32 | OAuth por compañía: tokens atados al `realmId`, que va en la URI. El acceso dura 60 minutos. La renovación tiene un tope de cinco años. Existe un punto para revocar | (c) QuickBooks | F30, F32 | CONFIRMADA | «tied to… company (identified by the realmID)». «valid for 60 minutes». «five-year lifespan». Paso 16, revocar. **Matiz:** la renovación vence de forma renovable a los 100 días |
| 33 | Solo el administrador principal y los «Company Admin» conectan aplicaciones | (c) | F34 | CONFIRMADA | «Only the primary admin and Company Admin can connect and manage apps». También los dueños de firmas contables, para sus clientes |
| 34 | `com.intuit.quickbooks.accounting` da acceso a la API contable. Los alcances definen qué se puede «leer y actualizar» | (c) | F31 | CONFIRMADA | Texto literal de la página |
| 35 | La API contable no trae una variante de solo lectura (Inferido) | (c) | F31 | CONFIRMADA | La tabla de la API contable solo tiene `accounting`, `payment` y `openid` |
| 36 | El MCP tiene alcances de lectura (`foundations.tools.businessreports.read`, `payables.tools.bill.read`, `catalog.tools.item.read`) y uno para importar transacciones | (c) | F31 | CONFIRMADA | Los tres de lectura y `foundations.tools.transactions.write` («import transactions») |
| 37 | El MCP está en beta, es solo para la propia organización y admite hasta cinco compañías por espacio. «Seis compañías superan el tope; segundo espacio u otra vía: Por confirmar» | (c) MCP oficial y Por confirmar | F33 | CORREGIR (completar) | Lo confirma. Pero la fuente documenta vías que el informe no menciona: con el rol de contador se cargan hasta cinco identificadores de firma, y se conectan las compañías cliente vinculadas a esas firmas; un cliente de Intuit Enterprise Suite carga la compañía matriz; la lista se puede cambiar después |
| 38 | No hay ambiente de prueba para el MCP. Pide el cuestionario. Toda escritura necesita confirmación del usuario | (c) | F33 | CONFIRMADA | «MCP tools aren't currently supported in the sandbox». «App Assessment Questionnaire». «build a user confirmation workflow for any write operations» |
| 39 | Clasificación: `drive.file` no sensible, `drive.readonly` restringido, `spreadsheets.readonly` y `spreadsheets` sensibles | (c) Drive y Sheets | F25, F26 | CONFIRMADA | Coincide |
| 40 | «Si `drive.file` sirve para un libro existente sin que la persona lo abra desde la aplicación: Por confirmar» | (c) y Por confirmar | F25 | CORREGIR | La fuente lo responde: `drive.file` cubre los archivos existentes «that you open with an app or that the user shares with an app», con Google Picker o el selector de la aplicación. Sin ese paso de la persona, no los cubre |
| 41 | Una aplicación interna no necesita verificación. Una externa que guarda datos restringidos en servidores pide una evaluación renovable cada 12 meses | (c) Verificación | F29 | CONFIRMADA | Coincide. **Matiz:** lo interno exige un proyecto de la organización y el tipo de usuario «Internal». La renovación es «at least every 12 months» |
| 42 | `gmail.readonly` restringido, `gmail.send` sensible, `gmail.labels` no sensible. Ningún alcance se limita a una etiqueta | (c) Gmail | F27 | CONFIRMADA | Coincide. No hay un alcance por etiqueta |
| 43 | `q` usa casi la sintaxis del buscador. `labelIds` filtra. Las fechas se toman a medianoche del Pacífico. La API no expande los alias | (c) | F28 | CONFIRMADA | Coincide |
| 44 | En el laboratorio: etiqueta, remitentes permitidos y `gmail.readonly`. «Enviar va aparte» | (c) Gmail, «En el laboratorio» y tabla comparativa | I5, I6 | CORREGIR | I5, paso 6: «si n8n lo permite, la credencial de Gmail con "Custom Scopes" y solo `gmail.readonly`, **más el permiso de enviar para los avisos**». En n8n, leer y enviar van en la misma credencial, y solo lectura depende de que n8n lo admita. Solo el supervisor (I6) tiene un permiso propio de solo lectura |
| 45 | `/transactions/sync`: cursor, agregados, modificados y eliminados, todas las páginas, reinicio si falla, webhook, pendientes y `pending_transaction_id`, token por Item | (c) Plaid | F36 | CONFIRMADA | Coincide palabra por palabra |
| 46 | Especificación MCP 2026-07-28. Autorización opcional, basada en OAuth 2.1 en HTTP, y del entorno en stdio. El servidor es servidor de recursos, debe publicar RFC 9728 y validar la audiencia. El cliente usa RFC 8707 y nunca pone el token en la URL. Prohibido reenviar tokens | (c) MCP | F37 | CONFIRMADA | Todo está con MUST o SHOULD. «Access tokens MUST NOT be included in the URI query string». «MCP servers MUST NOT accept or transit any other tokens» |
| 47 | Buenas prácticas: consentimiento por cliente, no reenviar tokens, SSRF, un identificador de estado no es autenticación, stdio o aislamiento, alcances mínimos | (c) | F38 | CONFIRMADA | Coincide. «MUST NOT treat possession of a state handle as authentication» |
| 48 | Herramientas: una persona capaz de negar la invocación; la lista puede variar según la autorización; las anotaciones no son confiables; lo que deben hacer el servidor y el cliente | (c) | F39 | CONFIRMADA | «SHOULD always be a human in the loop». «The set MAY vary by the authorization presented… returning only the tools the caller's granted scopes permit». Lo demás coincide |
| 49 | Nodo MCP Client: Bearer, cabecera, varias cabeceras, OAuth2 o ninguna; todas, algunas o todas menos algunas; punto SSE | (c) | F13 | CONFIRMADA | Coincide. Solo menciona el punto SSE |
| 50 | `storageState` guarda cookies, almacenamiento local **e IndexedDB** | (d) Navegador | F40 | CORREGIR | «IndexedDB is not included in the snapshot by default». Hay que pedirlo con una opción |
| 51 | El archivo puede tener cookies para suplantar, y la documentación desaconseja con fuerza versionarlo. No hay API para el almacenamiento de sesión. Hay que borrar el estado cuando vence | (d) | F40 | CONFIRMADA | «We strongly discourage checking them into private or public repositories». «does not provide API to persist session storage». «delete the stored state when it expires» |
| 52 | No se admite automatizar el perfil principal. No se pueden abrir dos instancias con el mismo directorio. `connectOverCDP` tiene «significativamente menos fidelidad» | (d) | F41 | CONFIRMADA | Texto literal |
| 53 | Desde Chrome 136 se ignoran las opciones de depuración remota sobre el directorio principal, contra el robo de cookies. Se recomienda otro `--user-data-dir` o Chrome for Testing | (d) | F42 | CONFIRMADA | Coincide |
| 54 | Para pruebas automatizadas, reCAPTCHA ofrece claves de prueba que configura **el dueño del sitio** (Explícito) | (d) | F43 | CORREGIR | Para la v2 da claves de prueba públicas, que siempre pasan y muestran un aviso. Para la v3 pide crear una clave aparte para pruebas. **No dice «el dueño del sitio»:** eso es una deducción. La etiqueta debe ser Explícito para las claves e Inferido para quién las configura |
| 55 | La lista de subencargados nombra a Microsoft Azure, en la UE, como proveedor de nube | (b) Tabla de lugares | F10 | CONFIRMADA | Microsoft Azure, «Cloud service provider», «EU (e.g., Germany, Sweden)» |
| 56 | En n8n Cloud no se puede apagar la telemetría | (b) y Riesgo 9 | F8 | CONFIRMADA | «Telemetry cannot currently be switched off on n8n Cloud» |
| 57 | En una instancia propia, la telemetría se apaga con variables de entorno | (b) Tabla de lugares | F8 | CORREGIR (menor) | Se apaga con `N8N_DIAGNOSTICS_ENABLED=false` y otras variables. Pero una instancia con licencia de pago sigue informando conteos de uso y el identificador de licencia, y eso no se puede apagar |
| 58 | El historial de n8n Cloud se poda según el plan: de 7 a 30 días, sin límite de tiempo solo en el empresarial. Las copias de respaldo se borran a los 90 días de eliminar la cuenta | (b) y tabla comparativa | F8, F9 | CONFIRMADA | Coincide. **Matiz:** también hay topes de ejecuciones (2500, 25 000 y 50 000), que pueden podar antes. Al eliminar la cuenta, los datos se borran el mismo día y las copias «within 90 days» |
| 59 | Una instancia propia poda por defecto a los 14 días o a las 10 000 ejecuciones | (b) | F11 | CONFIRMADA | 336 horas, 10 000, y la poda está activa por defecto |
| 60 | Las tablas de datos tienen un límite de 200 MiB por defecto para toda la instancia | Riesgo 11 | F12 | CONFIRMADA | «limited to 200 MiB» y «light to moderate» |
| 61 | Schedule Trigger: zona del flujo o de la instancia; America/New_York en instancia propia; en la nube, la del dueño o GMT; hay que publicar; la versión 1.4 maneja las ejecuciones perdidas con el programador durable, activo desde la 2.45.0; segundos opcionales | (b) Cron en n8n | F7 | CONFIRMADA | Coincide. **Matiz:** por defecto, las ejecuciones perdidas se descartan |
| 62 | El CUR 2.0 es la forma recomendada, con FOCUS 1.2, exportación recurrente a S3, columnas por SQL y la opción de quitar datos sensibles | (e) AWS | F46 | CONFIRMADA | «CUR 2.0 is the new and recommended way». FOCUS 1.2 y 1.0. «Remove sensitive cost data» |
| 63 | Cost Explorer: punto `ce.us-east-1`, permiso explícito, ejemplo con `ce:*`, otros con `ce:Get*`. La cuenta de administración puede quitar el acceso a las vinculadas | (e) AWS | F44, F45 | CONFIRMADA | Coincide. Lo de las cuentas vinculadas está en F45 («uncheck Linked Account Access») |
| 64 | BigQuery: costo estándar, detallado, precios y FOCUS (vista previa); datos anteriores según el tipo de conjunto; la ubicación no se cambia; los roles | (e) Google Cloud | F47, F48 | CONFIRMADA | Coincide. **Matiz:** también hay una exportación de descuentos por compromiso. La de precios pide «Billing Account Administrator» y «BigQuery Admin» |
| 65 | Azure: diaria o mensual en UTC; CSV o Parquet; costo real, amortizado o FOCUS; Owner, Contributor o Reader; 13 meses desde el portal y más por API | (e) Azure | F49 | CONFIRMADA | Coincide. Por API, hasta 7 años de costo y uso. También hay exportación única |
| 66 | `subscribedSkus` devuelve unidades consumidas y prepagadas. El permiso mínimo es `LicenseAssignment.Read.All`, delegado o de aplicación | (e) Licencias | F50 | CONFIRMADA | Tabla de permisos literal. `consumedUnits` y `prepaidUnits` |
| 67 | License Manager: asignaciones por producto y SKU; administradores y delegados con «License Management»; el alcance OAuth, Por confirmar | (e) | F51 | CONFIRMADA | «account and reseller administrators». Los delegados con ese privilegio. La página no da el alcance |
| 68 | Reconciliation API: detalle por línea, medio de pago, facturas; rol «Business Purchase Reconciliation»; alta de desarrollador | (e) | F52 | CONFIRMADA | Coincide |
| 69 | `Idempotency-Key` es un borrador de la IETF, no un RFC | (a) | F53 | CONFIRMADA | Borrador activo, revisión 09 del 2026-11-21. Sin número de RFC |
| 70 | Al menos dos proveedores de modelos tienen una API de administración de uso y costo, con clave aparte y brechas | (e) | F54 | SIN RESPALDO | Las URL se omitieron en el archivo, así que no se puede comprobar aquí. Hay que verificarlo con las URL que tiene el coordinador |
| 71 | 24 de 24 comprobaciones en dos corridas. Espera, sobrevive al corte, no escribe si se rechaza, no duplica, deja de estar aprobado si cambia | (a) Lo que el laboratorio ya probó | I4, I3 | CONFIRMADA | I4 «Resultado» y la entrada del 2026-12-15 de I3 |
| 72 | El destino registra el lote y su huella. Aprobación y escritura van en el mismo paso. Una respuesta sin pausa se rechaza | (a) | I4 | CONFIRMADA | Sección «Lo que la prueba deja ver» |
| 73 | No cubre: quién aprueba, retirar una aprobación, dos procesos a la vez, pausas de días, otro almacenamiento | (a) | I4 | CONFIRMADA | Sección «Lo que no comprueba» |
| 74 | Aprobación por correo con 48 horas; sin respuesta es rechazo. Tabla «entradas-vistas». Cualquiera con el enlace aprueba | (a) Montaje con n8n | I5 | CONFIRMADA | I5, líneas de reglas y paso 6 |
| 75 | Un solo disparador cada 15 minutos. Lo programado usa la versión publicada | (b) | I5 | CONFIRMADA | «es el único disparador». «la programada usa la versión publicada» |
| 76 | El nodo MCP Client está apagado. La ruta del ERP responde «por habilitar» | (c) | I5 | CONFIRMADA | Tabla de rutas |
| 77 | `langgraph dev` en local. El supervisor corre como tarea del Mac (launchd) | (b) | I6 | CONFIRMADA | Tablas de archivos y de memoria |
| 78 | «El laboratorio mantiene las cifras fuera del modelo» | (b) Transversal | I6 | CORREGIR | I6 dice que el núcleo «nunca calcula ni escribe cifras», que las cifras salen de las herramientas, y que «que el modelo no pegue tablas es una instrucción, no un bloqueo». Además existe `leer_extracto_con_modelo`, apagada por defecto (P-03), donde el modelo transcribe el texto de un extracto |
| 79 | Para pasar a un servidor: una ventana remota y la sesión cifrada aparte, porque Playwright la exporta sin cifrar | (d) | I7 | CONFIRMADA | Tabla «Para pasarlo a un servidor» |
| 80 | El laboratorio se conecta por CDP. EventBridge Scheduler, según el documento de AgentCore | (d) y (b) | I8 | CONFIRMADA | `agentcore.md`: «El agente ya se conecta al navegador por CDP». EventBridge, marcado como Inferido |
| 81 | El equipo de la persona no es viable; la excepción es el navegador con la persona presente | (b) Tabla de lugares | I8, I2 | CORREGIR | I8 dice que esa ruta corre «en un equipo de Finanzas con navegador», que «tiene que ser de Finanzas, no solo el de» una persona, y que el equipo está por confirmar. La excepción es un equipo del área, no el del Project Manager |
| 82 | Criterio 6: no viable si solo funciona en el equipo o la sesión de una persona. Criterio 2: no duplicar lo que hace Tecnología | (b), (c) | I2 | CONFIRMADA | Tabla de los ocho criterios |
| 83 | Nunca eludir un captcha. Sin sesiones guardadas por defecto. El recorrido grabado se rompe si cambia la página. Escribir requiere aprobación | Regla, (d), riesgos | I1 | CONFIRMADA | I1: piezas 2 y 4 y las reglas del navegador supervisado |
| 84 | Riesgo 6: «Una aplicación externa con alcances restringidos requiere una evaluación de seguridad anual» | Riesgos 6 | F29 | CORREGIR | La evaluación se pide si la aplicación accede a datos restringidos desde un servidor de terceros o a través de él, o si los guarda o transmite en servidores. Se renueva «at least every 12 months». La sección (c) lo dice bien; el riesgo 6 pierde la condición |
| 85 | La lección general: el estado guardado y el destino no forman una transacción | En cinco líneas, punto 1 | I3, I4 | CONFIRMADA | I4: «El estado guardado y el destino no forman una sola transacción» |
| 86 | Pide permiso antes de abrir la cuenta. Ante un captcha se detiene y no reintenta. En un sitio que exige permiso escrito, entra la persona | (d) | I5, I6, I7 | CONFIRMADA | I6: «pide permiso antes de entrar a una cuenta (`interrupt_on`)». I5: «se detiene y no lo vuelve a intentar». I5 también: el sitio que exige permiso escrito responde «por habilitar» y una persona pega la actividad |

### Correcciones que hay que aplicar

1. **(a) n8n, «Nodo Wait», tercer punto.**
   - Reemplazar: «Si la espera dura 65 segundos o más, n8n guarda los datos de la ejecución en la base de datos.»
   - Por: «Cuando el flujo se pausa, n8n guarda los datos de la ejecución en la base. La única excepción son las esperas por tiempo de menos de 65 segundos. Una espera por llamada a la URL o por formulario, como la de una aprobación, siempre se guarda [F1]. — Explícito»

   **Tabla «Garantías ante cortes y reintentos», fila n8n, columna «Qué sobrevive a un corte».** Poner: «Los datos de la ejecución en espera: siempre en las esperas por llamada o por formulario; en las esperas por tiempo, solo si duran 65 segundos o más».

2. **(c) Gmail, «En el laboratorio» [I5][I6], y tabla comparativa, fila «Lectura de correo».**
   - Reemplazar: «Se usa una etiqueta de prueba, remitentes permitidos y `gmail.readonly`. Enviar va aparte.»
   - Por: «Se usan una etiqueta de prueba y remitentes permitidos. En n8n, la credencial de Gmail se configura, si n8n lo permite, con "Custom Scopes": `gmail.readonly` más el permiso de enviar para los avisos, en la misma credencial [I5]. Solo el supervisor tiene su propio permiso de solo lectura [I6]. — Explícito. Separar la identidad que lee de la que envía sigue pendiente. — Por confirmar»

3. **(c) QuickBooks, «Lo que no se sabe todavía del MCP», primer punto, y «Por confirmar», QuickBooks.**
   - Reemplazar: «Seis compañías superan el tope de cinco. — Por confirmar: un segundo espacio de trabajo u otra vía»
   - Por: «Seis compañías superan el tope de cinco identificadores por espacio de trabajo con el rol de dueño del negocio. La guía documenta otras vías:
     - con el rol de contador se cargan hasta cinco identificadores de firma, y se conectan las compañías cliente vinculadas a esas firmas;
     - un cliente de Intuit Enterprise Suite carga la compañía matriz;
     - la lista se puede cambiar después [F33]. — Explícito.

     Cuál aplica a las seis compañías, o si hace falta un segundo espacio: Por confirmar»

4. **(b) «Dónde corre…», fila «Nube de ofimática que ya se usa», columna «Datos y residencia».**
   - Reemplazar: «Desde septiembre de 2026, Apps Script admite regiones de datos: proyectos, disparadores y propiedades quedan en la región. El procesamiento en la región solo en ediciones como Enterprise Plus [F24].»
   - Por: «Desde el 16 de septiembre de 2026, Apps Script admite regiones de datos, solo en algunas ediciones. En ellas, los proyectos, los metadatos de los disparadores y las propiedades quedan en la región:
     - Enterprise Plus y Frontline Plus: guardado y procesamiento;
     - Education Standard y Plus: solo guardado [F24]. — Explícito.

     Qué edición tiene la empresa: Por confirmar»

5. **(b) «Transversal a cualquier lugar», segundo punto.**
   - Reemplazar: «El laboratorio mantiene las cifras fuera del modelo [I6].»
   - Por: «En el laboratorio, el núcleo no calcula ni escribe cifras: salen de las herramientas tal cual. Que el modelo no reproduzca tablas es una instrucción, no un bloqueo. La herramienta que hace transcribir un extracto al modelo está apagada por defecto y depende de P-03 [I6]. — Explícito»

6. **(c) Google Drive y Sheets, «Escritura limitada», segundo punto, y «Por confirmar», Google, primer punto.**
   - Reemplazar: «Si sirve para un libro que ya existe, sin que la persona lo abra desde la aplicación: Por confirmar»
   - Por: «Con un libro que ya existe, `drive.file` solo sirve si la persona lo abre con la aplicación o se lo comparte con el selector de archivos (Google Picker o el de la aplicación) [F25]. — Explícito. Sin ese paso, hace falta un alcance más amplio. — Inferido»

7. **(b) «Dónde corre…», fila «Equipo del Project Manager», columna «Autorización».**
   - Reemplazar: «La excepción es el navegador con la persona presente [I8]»
   - Por: «La excepción prevista es la ruta que necesita un navegador con la persona presente. Corre en un equipo de Finanzas con navegador, no solo en el de una persona, y cuál es ese equipo está por confirmar [I8]. — Explícito»

8. **(d) «Sesiones guardadas en Playwright», primer punto.**
   - Reemplazar: «`storageState` guarda cookies, almacenamiento local e IndexedDB.»
   - Por: «`storageState` guarda cookies y almacenamiento local. IndexedDB solo si se pide con una opción, porque por defecto no se incluye [F40]. — Explícito»

9. **(d) «Por qué no se usa para saltar captchas», punto «El servicio de captcha».**
   - Reemplazar: «la vía que ofrece reCAPTCHA son claves de prueba que configura **el dueño del sitio** [F43]. — Explícito»
   - Por: «para pruebas automatizadas, reCAPTCHA ofrece claves de prueba en la v2, que siempre pasan y muestran un aviso, y una clave aparte para pruebas en la v3 [F43]. — Explícito. Las tiene que poner quien integra el sitio, así que no sirven para automatizar un sitio ajeno. — Inferido»

10. **Riesgos y límites, punto 6.**
    - Reemplazar: «Una aplicación externa con alcances restringidos requiere una evaluación de seguridad anual [F27][F29].»
    - Por: «Una aplicación externa con alcances restringidos que accede a esos datos desde un servidor, o los guarda o transmite en servidores, necesita una evaluación de seguridad que se renueva al menos cada 12 meses. Una aplicación interna de la organización no necesita verificación [F27][F29]. — Explícito»

11. **(b) «Dónde corre…», fila «Servidor propio de Tecnología», columna «Datos y residencia».**
    - Reemplazar: «La telemetría de n8n se puede apagar con variables de entorno [F8].»
    - Por: «La telemetría de n8n se apaga con variables de entorno. Una instancia con licencia de pago sigue informando conteos de uso y el identificador de la licencia, y eso no se puede apagar [F8]. — Explícito»

12. **(a) «Cómo evitar escribir dos veces», punto 3, tercer guion, y fuente [F35].**
    - Reemplazar: «— Inferido (foro oficial de ayuda, no documentación de referencia)»
    - Por: «— Inferido. La fuente es un hilo de 2017 del foro de la comunidad de desarrolladores, no documentación de referencia. Conviene citar la referencia de la API sobre `SyncToken`»
    - En la lista de fuentes, [F35]: cambiar «Intuit Developer Help (foro oficial)» por «Intuit Developer Community (foro de la comunidad, 2017)».

**Matices opcionales, sin cambio de veredicto:**

| Fila | Qué agregar |
|---|---|
| 5 (Slack) | Registra también el `username`. El correo requiere el alcance `users:read.email` |
| 29 (lotes) | El identificador de lote también tiene que repetirse |
| 32 | La renovación vence de forma renovable a los 100 días |
| 58 | Topes de 2500, 25 000 y 50 000 ejecuciones |
| 61 | Por defecto, las ejecuciones perdidas se descartan |
| 65 | Por API, hasta 7 años |

**Pendiente de verificar fuera de este archivo:** [F54], con las URL que guarda el coordinador.

