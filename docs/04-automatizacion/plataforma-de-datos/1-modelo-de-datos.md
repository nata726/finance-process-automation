---
tipo: diseno
estado: propuesto
fecha: 2026-12-29
vigencia: vigente
---

# Modelo de datos

**Estado:** propuesto · **Fecha:** 2026-12-29 · Parte de la [plataforma de datos](README.md)

Esta es la **única lista de tablas**. Los modelos de cada proceso usan estos nombres. Es un modelo lógico: no hay ninguna base creada.

## Cuatro clases de información

Cada campo pertenece a una sola clase. Es lo que evita que un cálculo borre una decisión.

| Clase | Qué es | Quién la cambia | Ejemplo |
|---|---|---|---|
| **Original** | Lo que entregó la fuente | Nadie; llega una versión nueva | La descripción del banco |
| **Derivada** | Se calcula de otros datos | El sistema, cada vez | El mes de un cargo |
| **Regla de negocio** | Resultado de una regla escrita y con versión | El sistema, al cambiar la regla | La categoría propuesta |
| **Decisión humana** | Lo que resolvió una persona | Esa persona o quien la reemplace | «Este pendiente es falso» |

Una decisión guarda autor, fecha, motivo, valor anterior y la evidencia que se miró. Si la evidencia cambia, el caso se reabre. La siguiente carga nunca la borra.

## Lista de tablas

«Añadida» marca las que salieron de contrastar la propuesta con los procesos. Las demás vienen de la propuesta o del [diseño previo de la base](../../../investigacion/arquitectura/postgresql-siguiente-etapa-2026-12-28.md).

**Cada tabla de Silver y de control tiene un identificador interno propio, que nunca cambia.** La columna «No se repite» dice qué combinación debe ser única cuando existe. Así, un equipo sin pedido o un vuelo sin tiquete también se pueden guardar.

**«Cuándo» dice qué necesita primero cada tabla** (Propuesto): recibos, el cruce con facturas, QuickBooks, inventario, puntos o un proceso posterior. Ninguna se crea antes de tres cosas: la decisión sobre la base (P-69), el modelo de su proceso validado y su diseño aprobado. La [etapa 1](README.md#etapas) no usa ninguna: trabaja con archivos.

### Bronze

| Tabla | Una fila es | No se repite | Cuándo |
|---|---|---|---|
| `raw.records` | Un registro tal como llegó, con la huella del contenido | Lote + identificador externo o, si no hay, posición en el lote. La posición es solo un rastro | Recibos |

### Silver: datos maestros

| Tabla | Una fila es | No se repite | Cuándo |
|---|---|---|---|
| `core.companies` | Una compañía, con el nombre que usa cada sistema | Código propio | Recibos |
| `core.business_units` | Una unidad de negocio contable: la columna `Country` | Código propio | Posterior |
| `core.providers` | Un proveedor o comercio, con sus alias | Código propio | Cruce |
| `core.accounts` | Una cuenta en una plataforma o un banco | Plataforma + identificador externo | Recibos |
| `core.account_companies` | A qué compañía sirve una cuenta, y desde cuándo | Cuenta + compañía + inicio | Recibos |
| `core.account_routes` | A qué destino autorizado va lo de una cuenta | Cuenta + proceso + destino + inicio | Cruce |
| `core.people` | Una persona, con sus papeles: titular, viajero o responsable de un equipo | Referencia interna | Recibos |
| `core.cards` | Una tarjeta, con su titular y vigencia. La terminación se guarda con acceso restringido, solo para cruzar | Referencia interna; nunca el número completo | Recibos |
| `core.categories` | Una categoría, por compañía y tipo de lista | Compañía + tipo + código, o el nombre exacto si no hay código | QuickBooks |
| `core.purchase_orders` **(añadida)** | Un PO interno, con su MPO, proyecto y ciudad | Compañía + número de PO | Recibos |

### Silver: finanzas

| Tabla | Una fila es | No se repite | Cuándo |
|---|---|---|---|
| `finance.transactions` | Un cargo o abono, **una sola vez** aunque llegue por varias fuentes. Guarda la compañía dueña de la cuenta y la imputada | Solo su identificador interno | Recibos |
| `finance.transaction_sources` **(añadida)** | Cada aparición de ese cargo: módulo, banco o libro, y el último lote donde se vio | Origen + compañía + cuenta + identificador externo, o huella + número de repetición | Recibos |
| `finance.account_snapshots` **(añadida)** | Cómo estaba una cuenta en un corte: conexión, última descarga y recuento | Cuenta + corte + mes. La fila sin mes lleva la conexión y el total | QuickBooks |
| `finance.pending_transactions` **(añadida)** | Un pendiente de QuickBooks visto en un corte, con su categoría sugerida | Corte + cuenta + huella + número de repetición | QuickBooks |
| `finance.receipts` **(añadida)** | Un recibo según el módulo, con o sin cargo y con o sin archivo | Origen + identificador externo, o huella + número de repetición | Recibos |
| `finance.documents` | Un archivo: factura, recibo o evidencia | Huella del archivo | Cruce |
| `finance.invoices` | Una factura | Cuenta del proveedor + número | Cruce |
| `finance.invoice_versions` | Una versión de esa factura | Factura + versión | Cruce |
| `finance.reconciliations` | Un vínculo entre un cargo y **un solo destino**: recibo, factura, línea de compra o tiquete. Guarda el importe que cubre y su estado | Cargo + destino + versión de la regla | Cruce |
| `finance.allocations` **(añadida)** | Una parte de un cargo repartido | Cargo + número de parte | Posterior |
| `finance.decisions` | Una decisión de una persona, con la versión de la evidencia que miró | Entidad + campo + secuencia | Recibos |

### Silver: inventario

| Tabla | Una fila es | No se repite | Cuándo |
|---|---|---|---|
| `inventory.purchase_lines` | Una línea de un pedido | Comercio + cuenta + pedido + línea, cuando existen | Inventario |
| `inventory.assets` | Una unidad física, con su compañía dueña. La línea de compra puede faltar | `Asset ID`; y línea + número de unidad, cuando hay línea | Inventario |
| `inventory.assignments` | Qué compañía y qué persona la usan, con qué base, dónde y desde cuándo | Unidad + inicio | Inventario |
| `inventory.asset_coverages` **(añadida)** | Una garantía o un seguro de una unidad o, si faltan los seriales, de una línea de compra. El inicio puede ser desconocido | Unidad o línea + tipo + documento | Inventario |

### Silver: fidelidad

| Tabla | Una fila es | No se repite | Cuándo |
|---|---|---|---|
| `loyalty.programs` | Un programa, con su margen de espera y plazo de reclamo | Código propio | Puntos |
| `loyalty.accounts` | Una cuenta del programa, con su dueño: una compañía o una persona | Programa + referencia interna | Puntos |
| `loyalty.tickets` | Un viaje comprado. El número de tiquete puede faltar | Aerolínea emisora + número, cuando existe | Puntos |
| `loyalty.segments` | Un tramo del tiquete | Tiquete + número de tramo | Puntos |
| `loyalty.points_transactions` | Un movimiento de millas | Cuenta + identificador del programa, o huella con número de repetición | Puntos |
| `loyalty.verifications` **(añadida)** | Una consulta: qué cuenta se miró, cuándo, qué periodo cubría y qué se vio | Tramo + cuenta + fecha y hora de consulta | Puntos |

### Control

| Tabla | Una fila es | No se repite | Cuándo |
|---|---|---|---|
| `automation.jobs` | Un trabajo programado | Proceso + cuenta + ventana de tiempo + revisión | Recibos |
| `automation.extraction_batches` | Un lote extraído, con cobertura esperada y observada | Trabajo + cuenta + intento | Recibos |
| `automation.business_rules` | Una versión de una regla, con quién la aprobó y desde cuándo rige | Regla + versión | Recibos |
| `automation.publications` | Un corte publicado, con su cobertura y el resultado de los controles | Proceso + fecha de corte + versión | Recibos |
| `automation.publication_items` **(añadida)** | Una fila del reporte tal como se publicó, con la versión de sus datos | Publicación + número de fila | Recibos |
| `automation.deliveries` | Una entrega a un destino, comprobada | Publicación o documento + ruta | Recibos |
| `automation.exceptions` | Un caso por resolver, con responsable | Causa + entidad, mientras siga abierta | Recibos |
| `automation.audit_log` | Una acción registrada | Secuencia | Recibos |

`automation.jobs` y `automation.extraction_batches` llevan un campo **origen: real o práctica**. Un corte real nunca puede usar un lote de práctica.

### Qué hay hoy en el registro local

| Tabla local | Corresponde a |
|---|---|
| `facturas` (con `huella`, `neto`, `impuestos`, `total` y la fecha de cada paso) | `finance.invoices`, `finance.documents` y `automation.deliveries` |
| `lineas` y `articulos` | El detalle de cada factura |
| `versiones` | `finance.invoice_versions` |
| `corridas` | `automation.extraction_batches` |
| `hechos` | `automation.audit_log`, solo de los ingresos y las entregas |
| `cuentas` (sin instalar) | Las cuentas autorizadas, con su empresa y su carpeta |
| `entregas` y `salidas` (la segunda, sin instalar) | `automation.deliveries`: el control de cada mes y cada documento enviado |
| `seguimiento` (sin instalar) | Qué filas ya tiene la hoja de Drive |

Es una base en un archivo. Cuando se decida dónde vive la base común, se pasa con esta correspondencia.

### El registro local, tabla por tabla

Lo que hay hoy más lo que está listo para instalar (2026-12-31). No es la base común, que sigue sin decidir (P-69).

```mermaid
erDiagram
    CUENTAS ||--o{ CORRIDAS : "se pide"
    CORRIDAS ||--o{ HECHOS : "deja"
    CORRIDAS ||--o{ FACTURAS : "baja"
    FACTURAS ||--o| RECIBOS : "tiene"
    FACTURAS ||--o{ VERSIONES : "cambia"
    CUENTAS ||--o{ ENTREGAS : "debe cada mes"
    CUENTAS ||--o{ SALIDAS : "envía"
    FACTURAS ||--o{ SALIDAS : "sale como"
    CUENTAS {
        text cuenta PK
        text proveedor
        text empresa
        text carpeta
        text estado
    }
    CORRIDAS {
        text corrida PK
        text proveedor
        text trabajo
        text titular
        text estado
        text inicio
        text fin
    }
    HECHOS {
        text hecho PK
        text corrida FK
        text tipo
        text visita
        text intento
        text reto
        text hora
    }
    FACTURAS {
        text proveedor PK
        text clave PK
        text titular
        text huella
        text corrida FK
    }
    RECIBOS {
        text proveedor PK
        text clave PK
        text estado
        text huella
        text corrida FK
    }
    VERSIONES {
        text proveedor FK
        text clave FK
        text huella
        text corrida FK
    }
    ENTREGAS {
        text proveedor PK
        text cuenta PK
        text mes PK
        text factura
        text recibo
    }
    SALIDAS {
        text entrega PK
        text cuenta FK
        text periodo
        text tipo
        int version
        text estado
        text huella
    }
```

| Tema | Cómo se resuelve |
|---|---|
| **Identificadores** | No cambian. El de una entrega sale de destino, proveedor, cuenta, mes, tipo, referencia y huella: repetirla da el mismo |
| **No se repite** | Una factura por proveedor y clave; una entrega por mes, cuenta y proveedor; una salida por documento, destino y versión; una sola confirmación por entrega |
| **Versiones** | Otro contenido con la misma referencia es una versión nueva. Si la anterior pudo llegar a Drive, decide una persona |
| **De dónde salió** | Cada fila lleva su corrida, y la corrida, el trabajo que la pidió |
| **Actualizar** | Los hechos y la bitácora solo se agregan. Las demás filas cambian de estado |
| **Borrar** | Nada se borra. Por cuánto tiempo se guarda está sin decidir |
| **Titular** | Una marca que distingue dos cuentas sin guardar el correo. No sale en ninguna vista |
| **Cambios de estructura** | Solo agregan. El único que no, la llave de las entregas, se hace en una copia y se revierte |

**Las diez capas, de la fuente a la auditoría:** fuentes (portales, ERP y QuickBooks) → pedido → corrida y hechos → documento guardado en el equipo → lectura y validación → registro → salida hacia Drive → comprobación → vistas del Excel y de la hoja → bitácora.

**Las vistas para Power Query** van en el mismo `Facturas.xlsx`: Estado, Ingresos, Documentos, Pendientes y Corte. Siempre con los mismos nombres. Si algo no cuadra, queda el archivo anterior con su fecha.

### Qué llena la lectura del ERP

La lista de gastos del ERP sirve a los cuatro primeros procesos. **«En la muestra»** es lo que llegó lleno en una parte de los gastos de desarrollo, leída el 2026-12-30. Casi todos eran de cuentas y tarjetas de prueba: muestra la forma, no cómo llega en operación (P-73). Se conservan los recuentos, no las filas. — Explícito (lectura)

| Dato | Va a | En la muestra | Regla |
|---|---|---|---|
| Identificador del gasto | `finance.transaction_sources` o `finance.receipts` | Es la llave de la lista | Quita los repetidos entre páginas |
| Fecha, importe y moneda | `finance.transactions` | Sin medir | El importe llega siempre en positivo. El ERP guarda aparte si es cargo o abono, y la lectura no lo trae: un reembolso no se distingue (P-64) |
| Estado del recibo | Decide las tablas; ver abajo | Siempre | Ocho estados, en el [modelo de recibos](../../procesos/1-recibos-pendientes/modelo-automatizado.md#4-cómo-se-normaliza-y-con-qué-identificador) |
| Motivo del emparejamiento | `finance.reconciliations` | En la mayoría | Texto libre: se muestra, no se interpreta |
| Confianza del emparejamiento | No se usa | Nunca | Si algún día llega, se revisa |
| Comercio | `core.providers`, como alias | Casi siempre | Es la descripción del banco. Se conserva tal cual |
| Tarjeta | `core.cards` | Casi siempre | Terminación con acceso restringido |
| Titular | `core.people` | Casi nunca | Vacío es «sin titular». No se deduce del nombre de la tarjeta |
| Categoría | `core.categories`, como propuesta del ERP | Poco más de la mitad | Llega por nombre; el código se busca en el catálogo de categorías. No reemplaza la decisión de una persona |
| Empresa o personal | `finance.transactions` | Sin medir | — |
| PO y personas del gasto | `core.purchase_orders` y `core.people` | Casi nunca | Vacío no quiere decir gasto interno hasta confirmarlo |

**Una fila del ERP no es siempre un cargo:**

| Estado | Crea |
|---|---|
| Espera el recibo, o confirmado sin recibo | Un cargo |
| Espera el cargo | Un recibo |
| Emparejado, importe distinto o diferencia aceptada | Un cargo, un recibo y el vínculo entre los dos |
| Por revisar | Lo que traiga, y un caso por resolver |
| Descartado | Solo el original. No entra a los reportes |

**La lectura no trae:** estado del banco, si es cargo o abono, fecha y archivo del recibo, ni notas. Tampoco filtra por fechas, comercio o categoría (P-74). El inventario tiene su propia lectura, en el [modelo de inventario](../../procesos/3-inventario/modelo-automatizado.md).

### Gold: vistas

| Vista | Alimenta |
|---|---|
| `reporting.vw_missing_receipts` | Recibos pendientes por titular |
| `reporting.vw_uncategorized_qb` | Pendientes de QuickBooks por compañía |
| `reporting.vw_inventory` | Inventario por unidad |
| `reporting.vw_loyalty` | Vuelos y puntos |
| `reporting.vw_adobe_invoices` | Facturas de Adobe |
| `reporting.vw_exceptions` | Casos por resolver |
| `reporting.vw_execution_status` | Qué cuentas se leyeron, cuándo, cuántas filas y qué controles pasaron |

Una vista normal de PostgreSQL no guarda un corte: consulta los datos cada vez ([documentación](https://www.postgresql.org/docs/current/sql-createview.html)). Por eso las vistas de reporte leen las filas congeladas en `automation.publication_items`, de la última publicación válida, y muestran su fecha. Así, si la carga de hoy falla, el corte anterior sigue intacto.

### Dónde vive la historia

- **La versión original** queda siempre en `raw.records`, que nunca se reescribe.
- **Cada fila de Silver** apunta al registro original vigente y al último lote donde se vio. Un registro que dejó de venir se marca, no se borra.
- **Las facturas** tienen además `finance.invoice_versions`, porque se consultan por versión.

### Por qué las tablas añadidas

| Tabla | Qué problema resuelve |
|---|---|
| `core.purchase_orders` | MPO, proyecto y ciudad dependen del PO. Si se copian en cada fila, quedan desfasados cuando el PO cambia |
| `finance.transaction_sources` | El mismo gasto aparece en el módulo, en el banco y en el libro. Debe contarse una vez |
| `finance.account_snapshots` | Un «cero verificado» y un «sin dato» no son transacciones: no caben en otra tabla |
| `finance.pending_transactions` | Un pendiente de QuickBooks todavía no está asentado. Si se mezclara con los cargos, se contaría dos veces |
| `finance.receipts` | El módulo tiene recibos que esperan su cargo, y la exportación no trae el archivo |
| `finance.allocations` | Hoy hay cargos que se dividen a mano [LLC L78]. Sin ella habría que inventar movimientos |
| `inventory.asset_coverages` | Una unidad puede tener garantía y seguro a la vez, y el reporte pide los dos |
| `loyalty.verifications` | «No aparece» y «no se pudo entrar» no son movimientos de millas, pero cambian el resultado |
| `automation.publication_items` | Sin ella no se puede volver a mostrar el último corte válido |

No se crean tablas para ubicaciones de documentos, validaciones de factura ni monedas: caben como campos de las tablas existentes.

## Relaciones

### Cuentas, cargos y facturas

```mermaid
erDiagram
    ACCOUNTS ||--o{ TRANSACTIONS : "mueve"
    COMPANIES ||--o{ ACCOUNT_COMPANIES : "usa"
    ACCOUNTS ||--o{ ACCOUNT_COMPANIES : "sirve a"
    PROVIDERS ||--o{ ACCOUNTS : "ofrece"
    PEOPLE ||--o{ CARDS : "tiene"
    CARDS |o--o{ TRANSACTIONS : "paga"
    BUSINESS_UNITS |o--o{ TRANSACTIONS : "clasifica"
    COMPANIES ||--o{ TRANSACTIONS : "registra"
    ACCOUNTS ||--o{ ACCOUNT_SNAPSHOTS : "se observa en"
    TRANSACTIONS ||--o{ TRANSACTION_SOURCES : "aparece en"
    RAW_RECORDS ||--o{ TRANSACTION_SOURCES : "respalda"
    TRANSACTIONS ||--o{ RECONCILIATIONS : "se vincula por"
    RECEIPTS |o--o{ RECONCILIATIONS : "soporta"
    INVOICES |o--o{ RECONCILIATIONS : "justifica"
    DOCUMENTS |o--o{ RECEIPTS : "contiene"
    TRANSACTIONS ||--o{ ALLOCATIONS : "se reparte en"
    ACCOUNTS ||--o{ INVOICES : "emite"
    INVOICES ||--o{ INVOICE_VERSIONS : "tiene"
    DOCUMENTS ||--o{ INVOICE_VERSIONS : "contiene"
    PURCHASE_ORDERS |o--o{ TRANSACTIONS : "agrupa"
    ACCOUNTS ||--o{ PENDING_TRANSACTIONS : "muestra"
```

### Compras, equipos y vuelos

```mermaid
erDiagram
    TRANSACTIONS ||--o{ RECONCILIATIONS : "se vincula por"
    PURCHASE_LINES |o--o{ RECONCILIATIONS : "se paga con"
    PURCHASE_LINES |o--o{ ASSETS : "se convierte en"
    COMPANIES |o--o{ ASSETS : "es dueña de"
    ASSETS ||--o{ ASSIGNMENTS : "se asigna en"
    PEOPLE |o--o{ ASSIGNMENTS : "usa"
    ASSETS |o--o{ ASSET_COVERAGES : "se cubre con"
    PEOPLE |o--o{ TICKETS : "viaja con"
    TICKETS |o--o{ RECONCILIATIONS : "se paga con"
    TICKETS ||--o{ SEGMENTS : "contiene"
    PROGRAMS ||--o{ LOYALTY_ACCOUNTS : "agrupa"
    LOYALTY_ACCOUNTS ||--o{ POINTS_TRANSACTIONS : "recibe"
    LOYALTY_ACCOUNTS ||--o{ VERIFICATIONS : "se consulta en"
    SEGMENTS ||--o{ VERIFICATIONS : "se comprueba en"
    SEGMENTS |o--o{ POINTS_TRANSACTIONS : "acredita"
```

Relaciones que se confunden con facilidad:

- **Un vínculo une un cargo con un solo destino.** En el dibujo los destinos salen opcionales porque cada fila usa uno.
- **Un cargo puede pagar varios documentos y un documento puede pagarse con varios cargos.** `finance.reconciliations` guarda cuánto cubre cada vínculo.
- **Una cuenta puede servir a más de una compañía.** La compañía no se deduce de la cuenta sin una relación validada.
- **La compañía dueña de la cuenta, la compañía a la que se imputa y la unidad de negocio son tres datos.** En los libros a veces difieren [36PP L72, L108].

## Normalización

| Dato | Regla |
|---|---|
| Fechas | Formato ISO, leídas según la región del origen. Operación, contabilización, documento, carga y captura van separadas |
| Hora de captura | Con zona horaria |
| Importes | Decimal exacto con su signo original. La naturaleza (compra, devolución o pago) va aparte |
| Moneda | Siempre escrita. Nunca se suman monedas distintas |
| Identificadores | Como texto: facturas, pedidos, tiquetes, PO y tarjetas conservan sus ceros |
| Proveedores | El texto original se conserva y se enlaza a un alias. Si no hay alias, queda sin resolver |
| Estados | Lista cerrada. Un valor nuevo queda «desconocido» y se avisa |
| Vacíos | «Desconocido», «pendiente» y «cero» son tres valores distintos |
| Colores | Valor exacto y **ubicación**: fila, importe o PO. Después se traducen a estado |

## Cuando no hay identificador

Pasa en varias fuentes: la exportación del módulo, la bandeja Pending y los movimientos de millas. La regla es la misma en todas:

1. Se guarda una **huella** del contenido, con compañía, cuenta y moneda, más un número de repetición.
2. La huella **propone** candidatos. No decide.
3. Dos filas iguales pueden ser dos compras reales: se conservan las dos.
4. Si no se pueden distinguir, decide una persona.
5. Nunca se identifica por el número de fila, ni solo por importe y fecha.

## Permisos

- Excel y los reportes leen solo `reporting`, con un usuario de solo lectura.
- Los datos de personas, seriales y tarjetas se muestran enmascarados o a quien los necesite.
- La terminación de una tarjeta no sale en los reportes generales ni se versiona.
- Las contraseñas, los códigos y las sesiones no se guardan en ninguna tabla.
