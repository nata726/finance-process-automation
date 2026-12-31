---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · diseño de datos financieros
---

# 01 · Diccionario de datos y modelo entidad-relación

[Índice](README.md) · [Definición exacta de tipos y claves](sql/01-modelo.sql) · [Campos de origen](../01-fuentes-y-contratos.md)

## Relaciones

```mermaid
erDiagram
 COMPANIES ||--o{ PUBLICATIONS : delimita
 CURRENCIES ||--o{ PUBLICATIONS : determina_escala
 COMPANIES ||--o{ TRANSACTIONS : identifica
 PUBLICATIONS ||--o{ EXTRACTION_BATCHES : reune
 EXTRACTION_BATCHES ||--o{ RECORDS : acredita
 RECORDS ||--o| TRANSACTION_SOURCES : aporta_fila
 TRANSACTIONS ||--o{ TRANSACTION_SOURCES : aparece
 TRANSACTION_SOURCES ||--o| RECONCILIATIONS : tiene_respaldo
 RECORDS ||--o| RECONCILIATIONS : acredita_factura
 TRANSACTION_SOURCES ||--o| DECISIONS : aprobacion
 PUBLICATIONS ||--o{ RESULTS : evalua
 RULES ||--o{ RESULTS : define
 PUBLICATIONS ||--o| SEALS : congela
 PUBLICATIONS ||--o{ AUDIT_LOG : documenta
```

Relaciones lógicas. El rastro de auditoría referencia la publicación por valor. Las relaciones con cuentas, tarjetas, facturas, PDF y entregas operativas permanecen en el [modelo común](../../../../docs/04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md). El ensayo consume sus identificadores. No administra sus ciclos de vida.

## Diccionario por entidad

Los identificadores son texto opaco. Preservar ceros y mayúsculas. Fechas de negocio en formato ISO, instantes con zona horaria, unidades monetarias menores enteras. Un nulo significa desconocido o no aplicable según el campo.

| Entidad y responsable | Campos y significado | Grano e integridad |
|---|---|---|
| core.companies · Tecnología | company, compañía legal interna. erp_org, organización MCP. qb_realm, compañía API opcional | Una correspondencia exclusiva por ambiente. Si existen varias organizaciones por compañía, ampliar el maestro antes de usar |
| core.currencies · Finanzas | currency, código de tres letras. scale, decimales admitidos de 0 a 4 | Una escala validada por moneda. El patrón no certifica que el código exista |
| automation.publications · Datos | pub, candidato. company y currency, alcance. period_start y period_end, límites incluidos. cutoff, instante acordado. revision, secuencia. ruleset, política. fingerprint, huella del conjunto | Un corte por ámbito, hora y revisión. Una huella por ámbito, hora y reglas |
| automation.extraction_batches · Datos | pub, src, batch_ref de origen, expected de filas comparables, expected_minor de suma independiente, coverage_ok y observed_at | Un lote consolidado por publicación y fuente. Para Adobe se omite la suma porque solo aporta evidencia |
| raw.records · Datos | pub, src, origin_id y evidence_ref hacia la versión privada de la fila o factura | Una aparición por fuente. No almacena material de autenticación ni los archivos |
| finance.transactions · Datos | company y tx, identidad económica persistente | El ID se reutiliza entre cortes. Una coincidencia por monto no crea identidad |
| finance.transaction_sources · Datos | pub, src, origin_id y company enlazan al original. tx resuelve el caso. holder, ID del titular vigente. card_ref, token interno de tarjeta. day_tx, día de operación. minor, magnitud. direction, cargo, abono o desconocido | Máximo una aparición por lado y transacción en cada revisión. Titular o tarjeta ausentes admitidos para diagnóstico, bloquean cierre |
| finance.reconciliations · Servicio de cruce | pub, src ERP, tx, doc_src ADOBE, invoice_ref de factura y relation_ref de decisión vigente | Una pareja verificada por cargo y una por factura. Para parciales o relaciones múltiples abrir excepción |
| finance.decisions · Finanzas | pub, src, tx, reason, decision_ref, decided_by y decided_at | Una referencia a la aprobación vigente del caso por revisión. La decisión original y sus cambios viven en el registro del servicio |
| quality.rules y results · Datos | code y criterion describen el control. pub, run_id, code, defects, checked_at describen una ejecución | Un resultado por regla y ejecución. No sumar defectos entre reglas como cargos únicos |
| automation.seals · Responsable de cierre | pub, run_id aprobado, sealed_at y approved_by desde la sesión de base | Un sello por publicación. Requiere recalcular controles |
| automation.audit_log · Auditoría | event_id secuencial, pub, event_at, db_actor, entity y reference con claves de correlación | Inserciones de cortes, lotes, filas, enlaces, decisiones, resultados y sellos. Sin contenido de PDF ni valores monetarios |

## Correspondencia desde cada entrada

| Entrada | Identidad de origen → destino | Datos que decide conservar el adaptador |
|---|---|---|
| ERP MCP o CSV autorizado | expense_id → origin_id. Organización → company. La fecha, el estado y la versión se conservan en la evidencia | Selección de pendientes con regla versionada. holder_user_id se mapea al titular. card_last4 requiere correspondencia de tarjeta. El importe positivo del MCP por sí solo deja direction desconocida |
| Libro CC y reporte de Daniel | Versión + hoja + fila → origin_id de esa foto. La referencia estable tx se resuelve aparte | PIC y Card → holder y card_ref. Txn Date → day_tx tras validación. Amount con signo y moneda declarada → minor y direction. PO, notas y color con ubicación en evidencia protegida |
| Adobe | Cuenta + número + versión → invoice_ref del vínculo. Lote consolidado → batch_ref | Relación aprobada por el servicio. PDF de factura y recibo de una misma compra justifican una referencia de factura |
| QuickBooks | realmId → qb_realm | Solo mapeo de compañía en P1. La salida agregada del mayor no tiene identidad suficiente para unir cargos |

**Ejemplo de conversión** · Una compra USD −59,99 en una fuente que identifica cargos negativos y USD +59,99 en otra que certifica el sentido cargo producen minor 5999 y direction cargo. Si la segunda fuente no distingue dirección, queda desconocida. La comparación de magnitudes no resuelve el signo. Con escala 2, rechazar 59,999 antes de convertir. Separar monedas y evitar coma flotante.

**Rastro** · Desde una fila de Excel seguir pub y tx hasta las dos apariciones, sus origin_id, sus referencias privadas y los lotes. Consultar relation_ref para evidencia Adobe. Usar decision_ref, run_id y event_id para reconstruir revisión y cierre.
