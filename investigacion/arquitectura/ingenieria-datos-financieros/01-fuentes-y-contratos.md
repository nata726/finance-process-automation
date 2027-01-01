---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: "IFCORE-619 · Proceso 1 · conciliación de recibos por titular"
---

# 01 · De dónde se obtiene cada dato

[Inicio](README.md) · [Siguiente · modelo central](02-modelo-central.md)

**Confirmado** significa observado en código o en la evidencia citada. **Propuesto** indica cómo recibir los datos del primer corte controlado. **Pendiente** identifica lo que impide afirmar que representa la operación real. Las referencias a funciones señalan dónde comprobarlo aunque cambie la numeración de líneas.

## 1. ERP de Inflight · entrada del proceso 1

### Lo que funciona hoy

El [servicio de gastos](../../../agente/servicio/gastos.py) toma la exportación más reciente de la ubicación configurada en `GASTOS_CSV`. `Gastos._leidos` llama a [gastos_csv.leer](../../../agente/procesos/gastos_csv.py). `cargos()` entrega las filas con `recibo == "falta"` al cruce. `todos()` conserva los demás estados. El servicio distingue recuentos y archivos locales de trabajo con detalle. La fecha de modificación del CSV ayuda a localizarlo, pero por sí sola no certifica la hora de corte.

1. Para la prueba aprobada, obtener una exportación sin filtro de estado, de una sola compañía y del periodo acordado. Mantener archivos de distintos canales y compañías en carpetas privadas separadas. Registrar filtros y hora real del módulo.
2. Desde la primera lectura declarar `compania` en `fuente.json` junto al archivo. Acordar `formato_fecha` (mes/dia o dia/mes) y `signo_del_cargo` (positivo o negativo) según el origen. Si cambia la compañía declarada cambian las huellas de gastos sin ID. Verificar el sentido con una compra y un abono conocidos.
3. Inspeccionar encabezados, campos faltantes, ilegibles, fechas ambiguas, IDs en conflicto, repetidos y estados desconocidos. El lector reconoce variantes. La aprobación financiera exige más que una lectura sin error.
4. Fijar el archivo por huella y lote antes de comparar. Si mientras se trabaja llega uno más reciente, abrir otro lote. No cruzar con una versión distinta a la registrada.

### Qué falta para tomar el mismo corte por MCP

La [viabilidad del ERP](../../../docs/04-automatizacion/viabilidad/2026-12-30-lectura-de-gastos-del-erp.md) describe el servidor de desarrollo `erp-dev`. El [cliente genérico](../../../agente/integraciones/conectores/mcp_lectura.py) permite `listar_gastos`, `listar_ingresos` y `listar_inventario`. No equivale a una integración activa de la lista de Finanzas. El [adaptador de páginas](../../../agente/procesos/lectura_erp.py) ya transforma páginas normalizadas en una exportación compatible, sin conectarse al servidor.

| Secuencia propuesta | Qué devuelve o qué se comprueba | Si falla |
|---|---|---|
| 1 · `expense_my_organizations` | Alcance de la identidad. La consulta de catálogos del 31 devolvió una lista vacía | Verificar con Tecnología los permisos y el identificador explícito. Nunca suponer Inflight LLC |
| 2 · `expense_finance_holders` | Referencia de personas y terminaciones por organización. Confirmar vigencia de la asignación | No adjudicar por nombre de tarjeta, correo o alias de Adobe |
| 3 · `expense_finance_list` | Una organización explícita con `organization_id`, todas las páginas, más reciente primero. Registrar el total declarado. Evitar filtrar por `holder_user_id` o `status` en el corte base | Si hay timeout, cambio del total o una página incompleta, suspender el lote. Un fallo no significa cero |
| 4 · `expense_categories` | Catálogo de referencia y jerarquía para contrastar la categoría propuesta | Dejar el código sin asignar cuando el nombre no sea único. No cambia el estado del recibo |
| 5 · Normalización propuesta → `lectura_erp.publicar` | Entregar cada página con `gastos` y `total`. Conservar el original antes de reducir columnas | Verificar estructura, tipos y organización antes de llamar al adaptador |
| 6 · Control y entrega | El adaptador exige total constante, mismo contenido por ID y cantidad única igual al total. Escribe CSV y declaración con `distingue_abonos=false` | Repetición idéntica entre páginas cuenta una vez. Conflicto o carpeta de otra fuente bloquea el reemplazo |

Hoy faltan filtros de fecha en esa lista. Aplicar periodo después de verificar todas las páginas. Un total constante no demuestra una foto estable si hubo altas y bajas simultáneas. Pedir versión de corte o comparar una segunda lectura acotada por política de TI si no la hay. Un lote vacío requiere confirmación de cobertura, incluso si anuncia cero. Validar aparte los importes iguales a cero porque el exportador usa `g.get(c) or ""` y puede dejar vacío un cero numérico.

### Diccionario de entrada

Los nombres externos proceden del inventario técnico de desarrollo del 30 de diciembre y su análisis de cobertura. Los internos son los de `lectura_erp.COLUMNAS`. La equivalencia es propuesta hasta contrastar el esquema vigente. Ver [cobertura consolidada](../../../docs/04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md).

| MCP | Campo interno → CSV | Uso y tratamiento |
|---|---|---|
| `expense_id` | id → ID | Texto estable dentro del origen y organización. Identifica la partida, que puede ser un recibo sin cargo |
| `date` | fecha → Date | Fecha de negocio. Confirmar semántica y zona. Distinguir compra, contabilización y carga del recibo |
| `amount`, `currency` | importe → Amount, moneda → Currency | Decimal y moneda explícita. Valor positivo en la lista. Falta sentido cargo/abono |
| `status` | estado → Status | Guardar literal y normalizado. Ver [reglas](03-conciliacion.md) |
| `merchant` | comercio → Expense | Conservar descripción íntegra más alias controlado |
| `card_last4`, `card_name` | tarjeta → Account | Terminación como texto, incluidos ceros. Pedir ID de tarjeta para separar colisiones |
| `holder_user_id`, `holder_name` | persona → Person | Nombre para presentación. Retener ID en el modelo protegido. El CSV plano no tiene columna para este ID |
| `purchase_orders[]` | po → PO | Guardar todos los vínculos. Solo proyectar un código inequívoco. Revisar vacíos, múltiples o IDs internos |
| `category` | categoria → Category | Referencia del ERP. Preservar la categoría decidida en el libro |
| Canal y tipo de origen | origen → Source | Verificar el significado antes de mapear. No inventar una transacción bancaria |
| `expense_type`, `people[]` | Sin columna específica | Empresa/personal y personas asociadas. Conservar aparte. No reemplazan al titular |
| `match_reason`, `match_confidence` | Sin columna específica | Evidencia de la propuesta del ERP. Un vacío no representa confianza cero |

El adaptador exige id, fecha, comercio, tarjeta, importe, moneda y estado. El análisis parcial de desarrollo detectó comercios y tarjetas vacíos y apenas **1 titular informado en 249 filas**. Por tanto hay que probar el rechazo de la página antes del piloto y acordar si se corrige en origen o se permite una excepción explícita. No descartar las filas. Esa muestra no estima cobertura productiva. Tratar desarrollo como restringido aunque contenga pruebas.

**Pendiente con Tecnología** · P-65, P-73 y P-74. Confirmar organización, disponibilidad en producción, asignaciones, credencial de servicio con permiso de lectura específico, límites de página y estabilidad. Las herramientas de consulta requieren hoy permiso de edición para usuario en el entorno documentado. Falta recibir estado bancario, sentido, fecha del recibo, indicador o referencia de adjunto y notas. Evaluar `expense_get` solo para excepciones autorizadas y con cobertura comprobada. No abrir cuentas ni usar permisos de escritura para este diseño.

## 2. Adobe · evidencia por cuenta

El [recorrido de Adobe](../../../docs/04-automatizacion/plataforma-de-datos/5-recorrido-adobe-a-excel.md) y la [entrega a Drive](../../../docs/04-automatizacion/plataforma-de-datos/6-suscripciones-a-drive.md) son el antecedente. La ficha 8 mantiene la operación. Consumir su registro sin pedir una descarga adicional.

| Nivel | Dato necesario | Qué demuestra |
|---|---|---|
| Cuenta y cobertura | proveedor, cuenta, periodo, lote, resultado, compañía autorizada | Distinguir cuenta sin actividad de cuenta que no terminó |
| Factura | clave, número, fecha de emisión, periodo de servicio, moneda, total, versión y validación | Existencia del documento. No certifica pago ni identifica tarjeta |
| Evidencia y entrega | tipo factura o recibo, huella, ID de entrega, verificación y enlace restringido si corresponde | Diferenciar descargado, validado y entregado. Ruta observada `Subscription Receipts/Adobe/AAAA-MM/<alias>/` |
| Relación | ID de cargo, estado propuesto/confirmado/rechazado, motivo y versión | Permite seguir la decisión. La subida a Drive no cambia el estado en el ERP |

[adobe_csv.normalize](../../../agente/procesos/analitica/adobe_csv.py) usa proveedor, cuenta y número para la identidad, revisa fecha, escala de moneda, validación y PDF. Su salida contiene `id` de factura, `cuenta_id`, `importe`, `documento_sha256`, `version`, `con_enlace` y `cargo_vinculado`. **Este último es un indicador**. Ni el ID de factura ni ese indicador son la llave del cargo. Hace falta la relación controlada del servicio y la correspondencia de compañía. Si faltan, mostrar Adobe por separado.

**Por qué interesan ambos PDF** · En la [sesión del 30 de diciembre](../../../docs/02-entendimiento/sesiones/2026-12-30-suscripciones-y-quickbooks.md) Daniel necesitaba identificar qué cuenta de Adobe originó un pago. La factura da el detalle y el recibo puede aportar fecha de pago, total y terminación de tarjeta. La hoja local `Entrega` de `Facturas.xlsx` está documentada como referencia. Contrastar la pareja validada en el [registro de entrega](../../../agente/integraciones/cuentas/entrega.py) y solicitar esos campos como evidencia opcional. Una terminación incompatible manda la pareja a revisión. Un dato ilegible queda vacío. No asumir que el CSV de facturas ya lo incluye.

**Cobertura de partida** · El encargo documental de noviembre y diciembre de 2026 priorizó ocho cuentas operables de diez. Ese antecedente no fija los meses ni las compañías de T10. Para cada cuenta, mes y factura efectiva comprobar por separado `Factura-<número>.pdf` y `Recibo-<número>.pdf` de la misma fila. Si solo se entregó la factura, el par sigue incompleto. No multiplicar cuentas por meses para dar por hecho cuántos cobros hubo.

## 3. El Excel de Daniel · dos entradas distintas

| Entrada | Qué tomar | Qué evitar |
|---|---|---|
| Copia sin cambios del libro de categorización, hoja `CC - Bank T` | A PIC, B Card, C Txn Date, D Post Date, E Description, G Type, H Amount con signo y color, L Vendor, O Notes, S PO#. Identificar por encabezado. Registrar versión, hoja, fila y referencia de celda | M Country es unidad de negocio. P Receipt marca gasto interno según la guía. No contar los Yes. No sumar AA MonthKey ni usar AB Acct como ID |
| Reporte `Missing Receipts` del mismo corte | Resumen por titular, meses y detalle de pendientes con respectivas notas. Pedir los importes y moneda para demostrar igualdad monetaria | No alimentar el comparador con todo el libro de categorización. Un resumen solo permite comparar cantidades |
| Reporte anterior y decisiones | Responsable, nota, resolución, fecha y soporte revisado | No perder intervenciones al actualizar la consulta |

La [matriz de columnas y colores](../../../docs/04-automatizacion/plataforma-de-datos/3-excel-y-power-query.md) y [libro_llc.columnas](../../../agente/comun/libro_llc.py) distinguen CC y ChK. La cuenta corriente tiene otro esquema y queda fuera de esta primera comparación. Verificar el encabezado real y documentar alias antes de cambiarlo. El libro ficticio prueba la forma. No se compara contra una compañía real.

## 4. QuickBooks Online · contraste posterior

La conexión del proyecto es **API directa de Intuit**. [Evidencia de la compañía de prueba](../../../docs/procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/3-pruebas-y-resultados.md) · [Código de la conexión](../../../agente/integraciones/conectores/quickbooks_api.py).

La ficha 8, apartado 9, consigna 89 cuentas activas, 3 candidatas y 0 filas en el mayor filtrado de prueba. Son antecedentes de esa consulta, no métricas actuales. La [guía técnica](../../../docs/procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/1-como-funciona.md) documenta la restricción de lectura en código. Reutilizar la aplicación y el mecanismo de renovación existentes, sin copiar credenciales a consultas o tablas.

1. Autorizar la compañía mediante OAuth y asociar el `realmId` al entorno. `compania()` lee `companyinfo` y devuelve nombre y país. Registrar la correspondencia verificada entre compañía legal, organización ERP y realm. No vincular por nombre.
2. `cuentas()` consulta `Account` por páginas de 1.000, con inicio en 1 y avance según lo recibido. Conserva `Id`, `Name` y `AccountType`. Verificar integridad por ID.
3. `sin_categorizar()` selecciona por prefijo de nombre las cuentas candidatas en inglés y español. Consulta `reports/GeneralLedger` por IDs, fechas de inicio y fin y columnas `tx_date,txn_type`. `_contar` recorre secciones y cuenta filas fechadas bajo cada cuenta. Validar la lista con Finanzas. La salida agrupa por nombre y dos nombres iguales pueden ocultar el desglose.
4. Distinguir sin cuentas candidatas, informe explícitamente vacío, error y datos. El resultado trae fechas, recuentos por cuenta y total. `pendientes_del_banco=None` significa **sin medición**. La prueba documentada no encontró movimientos en esas cuentas. No certifica la bandeja bancaria ni recibos.
5. Para un contraste individual futuro pedir, por compañía autorizada, tipo e ID de transacción, ID de línea cuando aplique, cuenta y tarjeta mapeadas, fechas, valor, sentido, moneda, proveedor y estado de reversión. Medir cobertura y distinguir líneas de importes de cabecera antes de vincular. Esa salida no existe en el recuento actual. Su ausencia no impide la comparación T10.
