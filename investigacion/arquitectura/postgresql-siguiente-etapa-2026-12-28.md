---
tipo: diseno
estado: propuesto
fecha: 2026-12-28
vigencia: vigente
---

# Base central y siguiente etapa

**Propuesto.** Preparación del laboratorio 2; no es una base implementada, migración ejecutada ni decisión de despliegue. Depende de completar la prueba de Power Query del [laboratorio 1](../../laboratorio/finanzas/analitica/README.md) y confirmar con Tecnología el contrato del ERP. [Diagnóstico y procedencia](continuidad-datos-2026-12-28.md).

## Decisión a validar

Reutilizar SQLite para extracción y persistencia local existente. Evaluar PostgreSQL como capa central cuando existan consumidores concurrentes, permisos separados y un servicio de base de datos mantenido. Si el ERP ya ofrece la fuente común y las capacidades necesarias, consumirlas antes de crear otra autoridad financiera. Azure, RDS y Supabase serían opciones de alojamiento, no nuevos modelos de datos. No llevar información real a esos servicios con el permiso de este laboratorio.

## Modelo candidato

```mermaid
erDiagram
    COMPANY ||--o{ ACCOUNT_COMPANY : autoriza
    ACCOUNT ||--o{ ACCOUNT_COMPANY : pertenece_en_periodo
    PROVIDER ||--o{ ACCOUNT : ofrece
    ACCOUNT ||--o{ BATCH : extrae
    BATCH ||--o{ RAW_RECORD : conserva
    ACCOUNT ||--o{ INVOICE : emite
    INVOICE ||--o{ INVOICE_VERSION : versiona
    DOCUMENT ||--o{ INVOICE_VERSION : respalda
    COMPANY ||--o{ TRANSACTION : registra
    INVOICE_VERSION ||--o{ RECONCILIATION : propone
    TRANSACTION ||--o{ RECONCILIATION : recibe
    INVOICE_VERSION ||--o{ DECISION : fundamenta
    BATCH ||--o{ PUBLICATION : habilita
    ACCOUNT ||--o{ ROUTE : enruta
    ROUTE ||--o{ DELIVERY : entrega
    JOB ||--o{ BATCH : ejecuta
    JOB ||--o{ EXCEPTION : registra
    PURCHASE_LINE ||--o{ ASSET : individualiza
    ASSET ||--o{ ASSIGNMENT : asigna
    TRIP ||--o{ SEGMENT : contiene
    LOYALTY_ACCOUNT ||--o{ POINT_EVENT : acredita
    SEGMENT ||--o{ POINT_EVENT : respalda
    TRANSACTION ||--o{ PURCHASE_LINE : origina
    TRANSACTION ||--o{ TRIP : financia
```

Las relaciones de compras y viajes son candidatas: una transacción puede financiar varias compras o viajes y una compra/viaje puede pagarse con varios cargos. Antes del DDL definitivo deben convertirse en tablas puente N:M con importes asignados y moneda. El dibujo muestra dependencia funcional, no impone una relación definitiva de pago. Una factura puede contener varias líneas de compra. Documentos pueden relacionarse también con órdenes y viajes mediante tablas puente específicas, no una FK polimórfica sin integridad.

## Diccionario y restricciones candidatas

| Capa / entidad | Identidad y campos esenciales | Integridad / acceso |
|---|---|---|
| `core.companies` | UUID, referencia de empresa del ERP, nombre controlado | Referencia única por sistema; no inferir desde cuentas enmascaradas |
| `core.providers` | UUID, código estable de plataforma | Código único |
| `core.accounts` | UUID, proveedor FK, identificador externo controlado, referencia segura de perfil, autorización y responsable | Único proveedor/identificador; jamás secreto o cookie en filas |
| `core.account_companies` | Cuenta FK, compañía FK, vigencia, evidencia y rol económico | Impedir periodos incompatibles según regla validada; no asumir 1:1 |
| `core.account_routes` | UUID, origen FK, proceso, destino autorizado FK, vigencia y regla versionada | Un documento puede activar varias rutas; comprobar empresa y permiso antes de escribir |
| `core.currencies` | Código ISO, escala decimal y vigencia | Importes exactos; no convertir ni sumar monedas sin política y tasa con procedencia |
| `automation.jobs` | UUID, proceso, cuenta, inicio/fin de ventana UTC, revisión, estado y lease | Único proceso/cuenta/ventana/revisión; límites y renovaciones del lease |
| `automation.extraction_batches` | UUID, trabajo FK, cuenta FK, fecha de captura, corte de origen, cobertura esperada/observada, integridad, estado | Solo lote completo y validado se publica; unicidad compuesta lote/cuenta para FK consistentes |
| `raw.records` | UUID, lote/cuenta FK compuesta, clave externa, esquema, payload original, hash | Append-only; originales controlados fuera de notas; hashes no reemplazan permisos |
| `finance.documents` | UUID, hash binario, tamaño, tipo, referencia documental controlada | Disponibilidad verificada y fecha separadas de presencia de enlace; un mismo contenido puede tener varias ubicaciones |
| `finance.invoices` | UUID, cuenta FK, número original, proveedor vía cuenta | Candidato único cuenta/número; excepciones de numeración deben validarse antes de imponerlo |
| `finance.invoice_versions` | Factura FK, versión, lote FK, documento FK, fecha, periodo, moneda FK, importe original, importe normalizado | Único factura/versión; `numeric(20,4)`, `date`, `timestamptz`; escala acorde a moneda; no float |
| `finance.transactions` | UUID, compañía/cuenta financiera, sistema/ID externo, fechas de transacción y contabilización, moneda e importe | Identidad externa estable; nunca firma de importe/fecha como única clave |
| `finance.reconciliations` | UUID, versión de factura FK, cargo FK, importe asignado, moneda, regla, estado, evidencia | N:M; propuesta local, confirmación local y adjunto efectivo tienen estados y evidencias distintos |
| `finance.decisions` | UUID, entidad versionada FK, campo, original, transformado, propuesta, corrección, aprobado, actor, fecha, motivo | Append-only; versión esperada y permiso; no aplicar corrección obsoleta; conservar rechazo e historial |
| `automation.publications` | UUID, cuenta, proceso, lote, fecha, estado y referencia de entrega | Puntero transaccional al último corte válido por cuenta/proceso; no borrar por falla de una cuenta |
| `automation.delivery_log` | UUID, ruta FK, publicación, destino, clave idempotente, intento, respuesta y verificación | Separar preparado/enviado/recibido/verificado; recuperación de resultado incierto antes de reenviar |
| `automation.exceptions`, `audit_log` | UUID, trabajo, tipo, estado, actor, fecha y referencia de evidencia | Sin credenciales ni payload financiero en mensajes al modelo; retención por definir |
| `inventory.purchase_lines`, `assets`, `assignments` | Línea, cantidad, unidad/serial, garantía, ubicación, país, responsable y vigencia | Un activo por unidad cuando aplique; devoluciones conservan historial |
| `loyalty.accounts`, `tickets`, `segments`, `points_transactions` | Programa/cuenta, viaje, boleto, tramo, elegibilidad, consulta y acreditación | Consulta, anotación y reclamación son operaciones separadas con permisos propios |
| `reporting` | Vistas de facturas, pendientes, inventario, puntos y estado de ejecuciones | Solo lectura; reportes de pendientes requieren datos Expenses, no solo facturas Adobe |

Índices candidatos: las claves únicas anteriores; FK usadas para joins; versiones por factura/fecha descendente; lotes por cuenta/estado/fecha; excepciones abiertas por trabajo; entregas por clave/estado. No indexar indiscriminadamente JSON o cada columna. La selección final depende del volumen y planes de consulta.

Permisos candidatos: propietario de migraciones separado del servicio; extractor inserta en raw; normalizador escribe versiones; aprobador registra decisiones mediante API con identidad verificada; reportero solo SELECT sobre vistas autorizadas. Restringir compañías por política de acceso y verificar rutas. El aislamiento por fila y su interacción con roles deben probarse, no darse por hechos.

## Migraciones y pruebas preparadas como plan

| Versión prevista | Alcance | Evidencia exigida antes de continuar |
|---|---|---|
| `001_core` | Monedas, compañías, proveedores, cuentas y mapa autorizado | Restricciones, separación de compañías y reversibilidad en base sintética |
| `002_raw_automation` | Trabajos, leases, lotes, registros originales y excepciones | Dos peticiones simultáneas crean un solo trabajo; caída antes/después de commit |
| `003_invoices` | Documentos, factura y versiones | Reimportación idéntica no duplica; cambio de PDF/enlace produce versión controlada |
| `004_decisions_reconciliation` | Correcciones, asignaciones N:M, auditoría | Decisión obsoleta bloqueada; no sobreasignar importes; autorización por destino |
| `005_publications_reporting` | Punteros, vistas y entregas | Cuenta fallida conserva su corte; parcial no publica cero; lectura de vuelta de resultados |

No existen todavía archivos SQL ejecutados ni importador PostgreSQL. El siguiente bloque de construcción debe convertir este plan en DDL revisado, un importador que lea SQLite en modo ro y pruebas contra una instancia aislada. Importar primero datos sintéticos y después únicamente el subconjunto real autorizado. Conciliar cantidad, identidades, totales por moneda, documentos y diferencias por cuenta. Registrar también registros rechazados y su motivo sin datos en el chat.

Recuperación propuesta: respaldar antes de cambios con herramientas nativas; restaurar en una **segunda base vacía**, comprobar migraciones, FK, recuentos y totales por moneda; interrumpir una carga y reintentar sin duplicados; volver a publicar el último corte válido mediante transacción. No reemplazar el origen SQLite, borrar volúmenes ni confiar en que existe backup sin probar restauración. Definir RPO/RTO, retención, cifrado de backups, responsable y presupuesto con Tecnología.

## Herramientas evaluadas para este incremento

**Investigación inicial**, no comparativa exhaustiva ni cotización. Consulta de fuentes oficiales el 2026-12-28.

| Herramienta | Problema / compatibilidad | Infraestructura, seguridad y mantenimiento | Evaluación |
|---|---|---|---|
| [SQLite](https://www.sqlite.org/whentouse.html) | Reutiliza Python y el registro local; salida CSV para Excel y servicio para n8n | Archivo local, permisos del SO, un escritor; backup controlado | Probado; se conserva en laboratorio 1 |
| Python existente | Normalización, controles, exportación; ya integra lectores y servicio | Entorno actual; sin nuevas dependencias para el exportador | Probado con el código y entorno actuales |
| [PostgreSQL](https://www.postgresql.org/docs/current/ddl-constraints.html) | Restricciones y repositorio compartido; Python/servicio/n8n consumirían la misma capa | Servidor administrado, roles, migraciones, respaldo y restauración | Candidato; no probado ni elegido como autoridad |
| [Power Query Mac](https://support.microsoft.com/en-us/excel/import-and-shape-data-in-excel-for-mac-power-query) | CSV y libros, editor y reportes durante transición | Requiere licencia/canal compatible y acceso al origen; no ejecutar lógica crítica solo allí | Documentado; falta prueba local |
| [Power Query PostgreSQL](https://learn.microsoft.com/en-us/power-query/connectors/postgresql) | Conexión directa de la alternativa A | Soporte depende del host; no extrapolar requisitos de Windows al Mac | Pendiente de conector realmente disponible |
| [n8n](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/) | Eventos y notificaciones del sistema existente | Publicación, zona horaria y agenda única; permisos y secretos fuera de exportaciones | Se reutiliza; no se activó nada |
| [Office Scripts / Power Automate](https://learn.microsoft.com/en-us/office/dev/scripts/testing/power-automate-troubleshooting) | Automatización de Excel web y correcciones controladas | Licencias y origen autorizados; refresco general de conexiones no soportado en ese contexto | No acredita cierre del recorrido de actualización |

No se han investigado en profundidad SQL Server, Azure PostgreSQL, RDS, Supabase, ERP, Pandas, Polars, DuckDB, dbt Core, Great Expectations, Pandera, Fabric Dataflow Gen2, Graph, Drive API, Airbyte, Power Automate completo, Power BI, Metabase ni herramientas financieras especializadas. No se introducen por esta enumeración. Evaluar cada una solo contra un problema medido y con costo/licencia, macOS, operación autónoma, seguridad, mantenimiento e integración verificados. La investigación de API de QuickBooks y Amazon Business sigue aparte, sin nuevos accesos.

## Hoja de ruta de los cuatro procesos

1. Recibos: terminar Excel/CSV; recibir All y referencia del mismo corte; cruzar en lectura reutilizando `gastos_csv`, `cruce_facturas`, `reporte_gastos`, `servicio/gastos` y `servicio/cruce`; validar con el Project Manager; luego estudiar adjuntos efectivos y permisos.
2. QuickBooks: inventario de seis compañías y conexiones, aplicación/OAuth por compañía y prueba de disponibilidad de Pending; no considerar un token como prueba de cobertura. Conservar fuentes alternativas como pendientes de autorización.
3. Inventario: recorrer factura con múltiples líneas/unidades y devoluciones; reutilizar `asset-purchases-sync` si se confirma su contrato; evaluar las API oficiales de Amazon Business sin asumir elegibilidad.
4. Fidelidad: relacionar compra/viaje/tramos/programa/cuenta, verificar acreditación y reglas de elegibilidad; una consulta no autoriza reclamar millas. Mantener seguimiento local separado.

IT Expenses y caja se contemplan mediante categorías, asignaciones y vistas futuras, sin desplazar estas prioridades ni reconstruir ahora los modelos no validados.
