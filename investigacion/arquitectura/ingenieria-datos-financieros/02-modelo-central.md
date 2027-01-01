---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: "IFCORE-619 · Proceso 1 · conciliación de recibos por titular"
---

# 02 · Un movimiento financiero y todas sus evidencias

[Inicio](README.md) · [Siguiente · conciliación](03-conciliacion.md)

**Decisión propuesta** · Usar el [modelo único del proyecto](../../../docs/04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md) y su [estrategia de sincronización](../../../docs/04-automatizacion/plataforma-de-datos/2-sincronizacion.md). Estos son contratos lógicos. No se han creado tablas en un servidor. Para P-69 Tecnología debe valorar primero el ERP con historial y lectura estable y después una base administrada por la empresa. La prueba comparativa puede avanzar con archivos controlados.

## 1. Congelar la evidencia · Bronze

Asignar una publicación candidata por proceso, compañía legal, periodo de negocio, instante de corte con zona horaria y revisión. Asociar por separado los lotes ERP, libro, reporte y Adobe que la sustentan. El identificador local de cada origen puede ser diferente. No unir `corte_id` de Adobe con `corte_id` del módulo aunque ambos archivos se llamen `actual.csv`.

| Registro propuesto | Campos mínimos | Control |
|---|---|---|
| `automation.extraction_batches` | lote, origen, ambiente, organización, compañía, cuenta, filtros, inicio y fin UTC, instante declarado, versión de esquema, filas esperadas, recibidas, únicas, rechazadas y huella del archivo | Un intento por cuenta. Marcar cobertura desconocida cuando no hay total independiente |
| `raw.records` | lote, ID externo o posición, huella y referencia al original protegido, página o archivo/hoja/fila/celda | Poder explicar una fila hasta la fuente sin guardar extractos en Git. Registrar el número de apariciones repetidas en el control de lote |
| `automation.business_rules` | regla, versión, vigencia, aprobador | Poder reproducir decisiones de un corte pasado |

Una organización de desarrollo, una compañía de prueba de QuickBooks y una cuenta de Adobe real nunca forman un corte. Si el libro solo indica día, documentar la diferencia horaria y no asegurar simultaneidad. Para diciembre conservar los días de borde del mes anterior y siguiente para buscar evidencia. El cargo pertenece a un solo periodo aprobado.

## 2. Identificar sin multiplicar importes · Silver

```mermaid
erDiagram
    LOTE ||--o{ ORIGINAL : contiene
    ORIGINAL ||--o{ APARICION : respalda
    CARGO ||--|{ APARICION : reune
    TARJETA o|--o{ CARGO : identifica
    CARGO ||--o{ VINCULO : tiene
    FACTURA o|--o{ VINCULO : destino
    RECIBO o|--o{ VINCULO : destino
    FACTURA ||--|{ VERSION_FACTURA : conserva
    CARGO ||--o{ FILA_PUBLICADA : aparece
    PUBLICACION ||--o{ FILA_PUBLICADA : congela
```

Cada vínculo de P1 apunta a un único destino. Una factura puede tener varias versiones y archivos. El gráfico simplifica la relación temporal entre persona y tarjeta. Un recibo sin cargo sigue existiendo sin vínculo.

| Objeto compartido | Identidad y cardinalidad | Política para P1 |
|---|---|---|
| `core.companies`, `core.accounts`, `core.account_companies` | Compañía interna ↔ sistema, ambiente e ID externo. Cuenta + compañía + vigencia | Separar propietario de la cuenta e imputación. Si varias compañías pueden usarla, exigir evidencia por operación |
| `core.cards`, `core.people` | Tarjeta interna → persona vigente en fecha de compra | Intervalos sin solapamiento. Una persona puede tener dos tarjetas. Si no hay asignación, mantener grupo por tarjeta y pendiente de identificación |
| `finance.transactions` | Un cargo o abono económico con ID interno | Conservar importe original, sentido, valor normalizado decimal, moneda, fecha de compra y de contabilización separadas |
| `finance.transaction_sources` | Origen, compañía, cuenta e ID externo → cargo interno | Varias apariciones de un cargo. Sin ID, huella contextual y ordinal para compras iguales. La huella solo propone |
| `finance.receipts` | Referencia del recibo del módulo aun sin cargo | Distinguir recibo del módulo, PDF de recibo y factura del proveedor |
| `finance.invoices`, `finance.invoice_versions`, `finance.documents` | Cuenta del proveedor + número, versión y huella de cada archivo | Una corrección crea versión. Dos PDF no crean dos gastos |
| `finance.reconciliations` | Cargo + destino + versión de regla | Guardar motivo, estado, importe cubierto y versiones de ambos lados. No sumar dos veces un pago respaldado por factura y recibo |
| `finance.decisions` | Entidad, campo, secuencia, responsable, momento y evidencia | Conservar propuesta, decisión y motivo. Si cambia la evidencia, revisar la vigencia sin borrar el historial |

**Dinero** · Conservar el texto que llegó y convertirlo con escala declarada por moneda. Para la prueba de comparación usar la magnitud de cargos identificados. Para el control de movimientos usar cargos positivos y abonos negativos como convención analítica documentada, sin alterar la fuente. Comparar por moneda en unidades menores enteras o decimales exactos. Rechazar fracciones ilegales, moneda desconocida o dirección no demostrable para el cierre monetario. Un campo ausente queda nulo. No convertir divisas, redondear diferencias ni deducir el sentido del valor absoluto.

## 3. Entrega de la ficha 8 a datos

| Lo mantiene la ficha 8 | Lo consume el proceso 1 | Si falta |
|---|---|---|
| Cuenta autorizada, corrida, resultado y periodo | Referencia de lote y cobertura por cuenta | Mostrar «cobertura incompleta». No concluir que no hay factura |
| Factura, recibo, versión y validación | Clave de factura y evidencia por tipo | Bloquear propuesta sobre evidencia no válida |
| Registro de entrega y verificación en Drive | Indicador y referencia de entrega confirmada | Diferenciar descargado de entregado |
| Errores y recuperación | Último resultado, fecha y motivo depurado | Remitir el incidente a operación, sin iniciar otra sesión |

La conciliación consume el [cruce del servicio](../../../agente/servicio/cruce.py). Reutilizar el identificador de la corrida y el registro de decisiones. La ficha 8 conserva sus métricas de acceso. No copiar credenciales, desafíos, perfiles, correos, rutas personales ni trazas de autenticación a la capa financiera.

## 4. Publicar el resultado · Gold

1. Preparar una revisión en `automation.publications`. Congelar filas de `automation.publication_items` solo cuando pasen los controles. El libro y el reporte automático deben apuntar a la misma revisión.
2. Proyectar `reporting.vw_missing_receipts` para `01_Missing_Receipts`. Una fila por publicación, compañía y cargo pendiente. Incluir ID interno, titular y tarjeta enmascarada, mes, fechas, importe y moneda, comercio, PO de referencia, estado original, evidencia, motivo, responsable y referencia a decisión. Agrupar la evidencia antes de unirla. Los campos son el contrato objetivo.
3. Conservar aparte el detalle de comparación de ambos lados, incluidos los exclusivos de Daniel. Exponer incidencias en `reporting.vw_exceptions`, cobertura en `reporting.vw_execution_status` y facturas en `reporting.vw_adobe_invoices`. QuickBooks mantiene `reporting.vw_uncategorized_qb` separado.
4. Habilitar la revisión aprobada de forma indivisible. Un error conserva el corte válido con su hora y aviso de antigüedad. Un reintento del mismo contenido y reglas no duplica filas ni entregas. Una corrección genera otra revisión. Para retirar un resultado, señalar la última revisión válida y registrar el motivo, sin borrar la rechazada.
5. Reservar el detalle a Finanzas. El asistente recibe indicadores depurados. Las notas y decisiones viven fuera de las tablas que Excel refresca. La decisión sobre servidor, copias, restauración, retención y roles se registra antes de migrar datos reales.

**Rastro de ejemplo ficticio** · Publicación DEMO-01 → caso C01 → cargo E01 → fila D01 del reporte → factura F01 → PDF de factura y de recibo → decisión de Finanzas. El número que se suma se toma una vez del cargo. Las otras referencias explican su estado.
