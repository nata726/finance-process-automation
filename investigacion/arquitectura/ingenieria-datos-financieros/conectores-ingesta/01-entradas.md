---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · ingesta de datos financieros
---

# 01 · Preparar las cuatro entradas

[Inicio](README.md) · [Diccionario y fuentes del proyecto](../01-fuentes-y-contratos.md) · [Siguiente · carga](02-carga.md)

## 1. Fijar el alcance antes de leer

1. Finanzas identifica compañía legal, periodo inclusivo, zona horaria, instante de corte, moneda, decimales y responsable. Tecnología acredita ambiente, organización ERP y, para P2, el `realmId`. Validar contra `core.companies` y `core.currencies`. Una credencial válida por sí sola no acredita la compañía.
2. Crear una referencia privada para cada extracción con origen, versión del contrato, filtros, instante real de captura, fecha de negocio, origen de la hora, huella del original, filas, importes, exclusiones, responsable y localizador protegido. Conservar el original autorizado fuera del repositorio. Los identificadores de la base apuntan a esa evidencia. Mantener cada ambiente separado.
3. Registrar la correspondencia de tarjetas y titulares con vigencia. Confirmar identificadores estables. Dos tarjetas con igual terminación o dos personas homónimas exigen resolución. Corroborar el sentido de cada movimiento con evidencia enlazada al registro. No deducirlo de un importe positivo.
4. Definir qué cuentas y meses Adobe se esperan y el criterio de relevancia para P1. Obtener los totales de control **antes** de transformar. No calcular la expectativa contando la misma salida que se intenta auditar.

## 2. ERP de Inflight por MCP

**Esta lectura espera el permiso de Finanzas ([P-03](../../../../docs/01-contexto/preguntas-abiertas.md)).** Hasta tenerlo no se consultan gastos, titulares ni tarjetas, tampoco en desarrollo. Los pasos siguientes describen cómo se haría.

**Existe** el [lector de páginas](../../../../agente/procesos/lectura_erp.py), el [lector de gastos](../../../../agente/procesos/gastos_csv.py) y el [servicio](../../../../agente/servicio/gastos.py). El [cliente genérico](../../../../agente/integraciones/conectores/mcp_lectura.py) y la visibilidad de herramientas en `erp-dev` no acreditan acceso autónomo a Finanzas en producción. Ver [evidencia de desarrollo](../../../../docs/04-automatizacion/viabilidad/2026-12-30-lectura-de-gastos-del-erp.md).

1. Para el futuro transporte autorizado comprobar `expense_my_organizations`. Si falta la organización esperada, detener la lectura. Confirmar con Tecnología el alcance de solo lectura para servicio, disponibilidad y campos de producción. Leer `expense_finance_holders` por organización y `expense_categories` como apoyo.
2. Recorrer `expense_finance_list` con `organization_id` explícito. Guardar la secuencia de páginas y el total anunciado, sin filtro por persona ni por estado. Rechazar una respuesta parcial, cursor repetido sin avance, cambios de esquema o errores. Mientras no haya filtro temporal fiable, completar primero la población y segmentar después. Contrastar estabilidad del corte con el origen. Un total constante por sí solo no prueba estabilidad.
3. `paginas_erp` recibe un **sobre propuesto** con `org`, `total` y `expenses`. Confirmar los nombres reales contra el servidor antes de conectar. Convertir decimales desde el texto original sin pasar por coma flotante. Usar `expense_id`, `date` ISO, `amount`, `currency`, `status`, `merchant`, `card_last4` como texto, `holder_name` y `category`. `po_verificado` es una proyección opcional de una orden inequívoca. Conservar `holder_user_id` y todas las órdenes en la evidencia protegida.
4. `leer_erp` llama a `publicar` en una carpeta temporal exclusiva. Solo lee el archivo devuelto si el estado es `listo`. El lector exige cantidad de IDs únicos igual al total y contenido estable por ID. Un solapamiento idéntico cuenta una vez. Si se dispone de una exportación CSV autorizada, usar `gastos_csv.leer` sobre la versión fijada con su declaración. Elegir un único canal para cada lote.
5. `pendientes_erp` exige lectura declarada, sin ilegibles, conflictos, faltantes técnicos o repetidos residuales. Proyecta únicamente `pending_receipt` clasificado como cargo pendiente. La declaración actual `distingue_abonos=false` exige evidencia externa de sentido. Si falta, se emite `desconocido`. El control Q03 impide cerrar. El filtro por periodo se aplica sobre la población leída y validada antes de formar el lote. El SQL vuelve a revisar las fechas.
6. Cuadrar IDs únicos del corte completo contra pendientes incluidos, otros estados, fuera de periodo, otros ámbitos y casos en revisión, con grupos mutuamente excluyentes. `expected` de ERP es el número de pendientes comparables de esa partición. Ante exclusiones sin explicar declarar cobertura incompleta. La revisión de P-74 y del estado bancario sigue a cargo de Tecnología.

## 3. Excel del Project Manager

1. Fijar una copia de `Missing Receipts` con fecha y hora certificadas. La hoja `CC - Bank T` es contexto de categorización y de signo. Su columna P no determina la lista de pendientes. Ver [estructura de los libros](../../../../docs/04-automatizacion/plataforma-de-datos/3-excel-y-power-query.md).
2. Verificar que la primera hoja es el detalle esperado, que los encabezados son únicos, las fórmulas tienen valores actualizados y los subtotales están identificados. Aislar compañía y moneda. Si solo existe un resumen se pueden comparar cantidades, pero el lote monetario se detiene.
3. Conservar por fila efectiva la versión, hoja, número de fila, texto original, fecha, importe firmado, moneda y prueba de sentido. El [lector existente](../../../../agente/procesos/comparar_reporte.py) usa el valor absoluto, normaliza el titular, recorta la tarjeta y omite blancos y Total. Mantener la correspondencia fuera del libro en ese orden exacto. `leer_excel` contrasta la longitud, titular normalizado, comercio, fecha, terminación e importe de control. Conservar ceros iniciales.
4. Usar la [regla de conciliación](../03-conciliacion.md) para justificar `tx`. Coincidencias por importe y fecha solamente se revisan. Una fila exclusiva recibe una identidad distinta y permanece visible en Q04. Comprobar importes y cantidades por titular, moneda y mes antes del consolidado. No actualizar el original desde Power Query.

## 4. Adobe y la ficha 8

1. Solicitar una instantánea coherente por compañía, proveedor, cuenta y periodo. Consultar las vistas de [actividad](../../../../agente/integraciones/cuentas/actividad.py) y [seguimiento](../../../../agente/integraciones/cuentas/seguimiento.py) para explicar corrida, resultado de ingreso, extracción y entrega. La hoja de n8n refleja el registro. La consulta de ingresos tiene límite por defecto de 500. Ninguna de estas hojas determina importes ni prueba por sí sola cobertura histórica.
2. En las salidas de [Registro](../../../../agente/integraciones/cuentas/registro.py), usar `documentos()` para distinguir factura y recibo, `entregas_con_pago()` para contrastar pago disponible y `para_cruce("adobe")` para obtener candidatas. Verificar factura, recibo, referencias de entrega, cuenta, número, fechas, moneda y total contra el comprobante. El lector permite validación histórica nula. Una fila elegible no basta para declarar `verificada=true`.
3. Recuperar `filas("adobe")` de [Cruce](../../../../agente/servicio/cruce.py) de la misma versión de gastos. `evidencia_adobe` exige una única pareja confirmada para vincular, con cargo y versión coincidentes y referencia de la decisión. No ejecutar `ver` o `confirmar` para producir una aprobación durante la ingesta. La prueba simula ese acto en un registro ficticio independiente.
4. Entregar una fila por factura relevante. Una factura y un recibo son dos documentos y un solo respaldo económico. Mantener filas sin vínculo con referencias nulas para Q05. Si falta una factura esperada o una cuenta quedó a medias declarar `complete=false` y mantener la expectativa inicial. Q05 solo inspecciona lo recibido. La falta total se detecta con Q01. Caso sin Adobe aplicable requiere evidencia de alcance vacío.
5. Conservar el identificador de documento y corrida en la fuente privada. No recorrer Drive ni deducir entrega por la existencia de una carpeta. Los documentos de otros proveedores se mantienen en su frente hasta validar sus propias reglas.

## 5. QuickBooks Online por API directa

1. Usar el [cliente del proyecto](../../../../agente/integraciones/conectores/quickbooks_api.py) ya autorizado. Verificar `compania()` y asociar la sesión al `realmId` registrado. Las autorizaciones y renovaciones siguen en el conector existente. El entorno de prueba tiene [antecedentes independientes](../../../../docs/procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/3-pruebas-y-resultados.md).
2. `leer_qb` solicita `cuentas()`, que recorre Account por páginas de 1.000. Retener tamaño del catálogo y verificar las cuentas candidatas por nombre e ID con Finanzas. `sin_categorizar` pide GeneralLedger con esas cuentas y fechas. Cuenta filas fechadas en cada sección. No inferir una transacción única por fila.
3. `mayor_qb` contrasta catálogo, nombres únicos de las candidatas, recuentos y suma. Cero con informe vacío explícito es diferente de ausencia de cuentas, fallo o informe incompleto. Rechazar duplicados de ID, nombres ambiguos o una medición bancaria en este contrato. Usar la extracción por compañía y periodo, evitando perder el realm en un resumen agregado.
4. Publicar aparte por ID de cuenta. `bank_pending=null` significa sin medición. Para una conciliación transaccional futura se necesitan tipo e ID del asiento, línea, importe, moneda, sentido, fecha, contrapartida y reversión. El mayor resumido actual no respalda ese cruce.
