---
tipo: requisitos
estado: borrador
fecha: 2026-12-21
vigencia: vigente
---

# Qué necesitamos de cada reporte

**Estado:** borrador · **Fecha:** 2026-12-21 · **Orden actualizado:** 2026-12-22 · **Pedidos por proceso:** 2026-12-22 · **Para:** el Project Manager, el Gerente y Tecnología

Son los seis reportes de la lista del Gerente, revisados en la [sesión del 2026-12-21](sesiones/2026-12-21-reportes-del-gerente.md), citada como [R1] a [R6]. Por cada uno: qué es, qué hace falta para automatizarlo y de quién. Sin eso no se puede avanzar más allá de las pruebas con datos inventados.

Lo que dice cada reporte sale de la sesión, ya contrastada con su transcripción (Explícito). Las marcas [hh:mm] son la hora del reloj. Lo que se pide es una propuesta: lo ajusta cada responsable.

**Orden.** Los cinco primeros van en el orden del correo del Gerente, que es el orden en que se trabajan, un proceso a la vez (decisión de Natalia, 2026-12-22). El análisis de caja no está en ese correo: el Gerente lo pidió aparte [16:59] y queda al final. Corrección (2026-12-23): a las 16:59 el Project Manager recuerda un pedido anterior; el pedido del Gerente está en la reunión de arranque del 9, minuto 01:01:00: «cada semana, el martes», «hasta marzo». Las marcas [R1] a [R6] son las de la nota de la sesión y no siguen este orden. — Explícito

## En una página

| Reporte | Del Project Manager | De Tecnología | Del Gerente |
|---|---|---|---|
| **1. Recibos pendientes** | El archivo de categorización y qué significa cada color | El reporte directo del ERP; los estados de un gasto | Autorizar los buzones y las cuentas de proveedores |
| **2. Sin categorizar en QuickBooks** | El Excel del reporte y el de las compañías sin módulo; validar las reglas | Conexión con QuickBooks y empresa de prueba; lectura del módulo de gastos | Decidir el camino ante el límite de QuickBooks; autorizar la escritura contable |
| **3. Inventario de activos** | La base, la pestaña de compras y su skill | Si el inventario se leerá del ERP | Frecuencia y qué quiere ver |
| **4. Puntos de fidelidad** | La pestaña de viajes; qué programas y de quién es cada cuenta | Un equipo que no sea solo el suyo | Aceptar que entra una persona, o pedir el permiso a la aerolínea |
| **5. Gastos de TI** | La hoja de licencias, sin claves, y la pestaña de suscripciones | Quién retoma los tableros; lectura de los costos | Formato y frecuencia |
| **6. Caja semanal** | El libro de reporte de modelo | Nada directo | Qué decide con el reporte |

**Común a todos:** un equipo siempre encendido con dirección fija, la autorización sobre servicios externos ([P-03](../01-contexto/preguntas-abiertas.md)), el canal de avisos y las skills que el Project Manager va a compartir.

## 1. Recibos pendientes por titular

**Qué es.** La lista de gastos sin recibo, por titular de tarjeta y por mes. Hoy el Project Manager exporta los gastos del ERP y su asistente los compara con el archivo de categorización y marca cada fila con un color. El objetivo es bajar el reporte directo del ERP, ya pedido a Tecnología [R2].

| De quién | Qué necesitamos | Para qué |
|---|---|---|
| Project Manager | El archivo que exporta del módulo de gastos | Contar los pendientes por titular mientras no haya lectura directa |
| Project Manager | El archivo de categorización; aclarar el morado ([P-54](../01-contexto/preguntas-abiertas.md)) | Usar los mismos estados; los demás colores ya están claros |
| Project Manager | Validar la regla del cruce y el margen de días ([T10](../procesos/1-recibos-pendientes/2-modelo.md)) | Hoy es una propuesta |
| Project Manager | Decir si quiere este reporte de nuestro lado o solo los recibos que faltan | No duplicar lo que ya hace su asistente |
| Tecnología | Para cuándo estará el reporte directo del ERP | Si llega pronto, no se construye otro |
| Tecnología | Qué estados tiene un gasto y dónde se adjunta un recibo ([P-47](../01-contexto/preguntas-abiertas.md)) | Leer bien el archivo y devolver el recibo |
| Gerente | Autorizar los buzones de las cuentas de proveedores ([P-11](../01-contexto/preguntas-abiertas.md)) | El código de verificación llega ahí |

**Ya hay.** Un lector de la exportación, un reporte por tarjeta y mes, el cruce de cargos con facturas por importe exacto y fecha del documento, y la descarga de facturas de un proveedor. Desde el 2026-12-22 también cuenta por titular y mes, con datos ficticios (laboratorio de Finanzas). No se ha probado con la exportación real.

**Novedad (2026-12-30).** El MCP del ERP ya tiene, en desarrollo, una lista de todos los gastos para Finanzas, con titular y estado del recibo. Sirve para este reporte, con condiciones: falta la dirección, un permiso de solo lectura que también pueda usar un acceso de servicio, y saber qué compañías cubre ([revisión de viabilidad](../04-automatizacion/viabilidad/2026-12-30-lectura-de-gastos-del-erp.md)). — Explícito (código)

**Para Tecnología.** Aparecieron cinco fallos en el cruce del ERP: usa la fecha de carga, no reconoce el comercio por la descripción, acepta importes distintos, pone un identificador interno donde va el PO y marca como cruzados gastos sin recibo [R2].

## 2. Transacciones sin categorizar en QuickBooks

**Alcance (2026-12-29).** Primero, solo el reporte, de lectura. Los pedidos sobre el lote y la escritura contable quedan para después.

**Qué es.** Cada lunes el Gerente recibe los movimientos del banco que QuickBooks tiene pendientes de categorizar, por compañía y por mes, con la categoría sugerida. Muestra lo que les falta a los contadores externos [15:40]. Hoy se arma a mano, en seis compañías. El objetivo es que un agente aplique las categorías ya aprobadas en el ERP, o en el Excel donde todavía no hay módulo [R1].

**Límite que hay que resolver primero.** QuickBooks no deja leer ni aceptar esos pendientes por su API: solo entrega lo ya registrado. El proveedor propone crear el gasto por la API y que una persona descarte la copia del banco ([fuente](sesiones/2026-12-21-reportes-del-gerente.md)). — Explícito (documentación del proveedor)

**Vía oficial que sí llega a los pendientes (2026-12-21).** El proveedor tiene un conector para el asistente que usa el Project Manager: revisa y categoriza esos movimientos cuando la persona confirma. Funciona solo dentro del asistente, así que no sirve a un agente aparte. El detalle y sus límites están en el hallazgo técnico de la [sesión del 21](sesiones/2026-12-21-reportes-del-gerente.md). — Explícito (documentación del proveedor)

| De quién | Qué necesitamos | Para qué |
|---|---|---|
| Project Manager | Saber qué conexión de QuickBooks tiene su asistente y si ya revisa con ella los pendientes | Puede ser el camino más corto para este reporte ([P-51](../01-contexto/preguntas-abiertas.md)) |
| Project Manager | El Excel del reporte actual, como modelo | Entregar el reporte con la misma forma |
| Project Manager | El Excel con las categorías de las compañías que no tienen módulo | Es la otra fuente de categorías |
| Project Manager | Validar las reglas del lote ([T17](../procesos/2-quickbooks-sin-categorizar/1-entendimiento.md)) y decir por dónde aprueba | Nada se escribe sin su aprobación |
| Tecnología | Acceso a la conexión con QuickBooks y una empresa de prueba ([P-49](../01-contexto/preguntas-abiertas.md)) | Probar sin tocar la contabilidad real |
| Tecnología | Saber si cada compañía tiene su propia conexión ([P-52](../01-contexto/preguntas-abiertas.md)) | Son seis y hoy se probó una |
| Tecnología | Lectura del módulo de gastos por su MCP ([P-05](../01-contexto/preguntas-abiertas.md), [P-20](../01-contexto/preguntas-abiertas.md)) | De ahí salen las categorías |
| Gerente | Decidir el camino ante el límite ([P-51](../01-contexto/preguntas-abiertas.md)) | Define qué se construye |
| Gerente | Autorizar la escritura en la contabilidad, después de un periodo de comparación | Es un cambio contable |
| Gerente | El canal del reporte ([P-55](../01-contexto/preguntas-abiertas.md)) | Hoy el aviso sale por correo |

**Ya hay.** Un lote semanal con aprobación, probado con datos inventados. Cambia la categoría de gastos ya registrados, en una sola compañía. No lee los pendientes del banco ni detecta un banco desconectado.

## 3. Inventario de activos fijos

**Qué es.** Unidades y valor de los activos por compañía, categoría y país, con los seguros y los equipos asignados. Sale de la base de inventario y de la pestaña de compras de activos; una skill cruza las dos. Entrar a Amazon por el detalle de cada pedido, y completar estado y ubicación, es manual [R3].

| De quién | Qué necesitamos | Para qué |
|---|---|---|
| Project Manager | La base de inventario y la pestaña de compras, para ver su forma | No se ha visto ninguna |
| Project Manager | La skill de compras de activos y un reporte de modelo | Partir de lo que ya funciona |
| Project Manager y Gerente | Cómo entrar al detalle de los pedidos de Amazon ([P-59](../01-contexto/preguntas-abiertas.md)) | Es la parte más manual y hoy depende de su sesión |
| Tecnología | Si el inventario se leerá del ERP, y cuándo ([P-60](../01-contexto/preguntas-abiertas.md)) | Evitar dos fuentes |
| Gerente | Cada cuánto lo quiere y qué decide con él | Fijar la frecuencia |

**Ya hay.** Nada construido.

## 4. Puntos de fidelidad

**Qué es.** Comprobar si cada viaje acumuló puntos para la empresa. Parte de una pestaña con todos los viajes (vuelos, hoteles y alquiler de autos) y revisa cada tiquete en la cuenta del programa. El captcha obliga a que entre una persona [R4].

| De quién | Qué necesitamos | Para qué |
|---|---|---|
| Project Manager | La pestaña de viajes, como lista de entrada | Hoy se parte de otra fuente |
| Project Manager | Qué programas entran y de quién es cada cuenta | Hoteles y autos no estaban previstos. En la sesión solo se revisó American Airlines [16:42] |
| Tecnología | Un equipo encendido que no sea solo el del Project Manager | Que no dependa de su portátil |
| Gerente | Aceptar que en la aerolínea entra una persona, o gestionar su permiso escrito | Sus condiciones no permiten programas sin permiso |

**Ya hay.** Un comprobador en el que la persona entra a la cuenta y el programa compara, y un agente que lee otro programa de puntos con una cuenta de práctica, probado después con una cuenta personal (laboratorio de Finanzas; usarlo está por decidir).

## 5. Gastos de TI

**Qué es.** El gasto en la nube, en servicios de IA y en licencias y suscripciones, por concepto y por departamento. Sale de los tableros de costos, de la hoja de licencias y de la pestaña de suscripciones. La meta es verlo en el módulo de gastos [R5].

| De quién | Qué necesitamos | Para qué |
|---|---|---|
| Project Manager | La hoja de licencias **sin las columnas de claves** ([P-58](../01-contexto/preguntas-abiertas.md)), la pestaña de suscripciones y la lista de departamentos | Hacer el desglose |
| Tecnología | Quién retoma los tableros de costos ([P-53](../01-contexto/preguntas-abiertas.md)) | Hoy no tienen responsable |
| Tecnología | Lectura de los costos y el nombre de negocio de cada llave o agente | Clasificar sin renombrar en origen |
| Gerente | Formato y frecuencia | No están definidos |

**Ya hay.** Nada como proceso.

**Corrección (2026-12-23).** Sí hay piezas armadas, aunque no el reporte: dos tableros de costos en Grafana, el de AWS y el de la API de modelos, que se actualizan solos; la pestaña D&S del libro maestro, con fórmulas por proveedor y mes; y la hoja de licencias de edición [16:51], [16:53] y hojas 1 a 7 del documento de capturas. Lo que faltaba el 21 era armar el reporte. Detalle en [T18](../procesos/5-gastos-de-ti/1-entendimiento.md). — Explícito Relacionado: las facturas descargadas de un proveedor de licencias.

## 6. Análisis de caja semanal

**Qué es.** El flujo de caja de la semana con su proyección, para decidir sobre la línea de crédito y los cobros. Hoy se copia el resumen a un libro de reporte, se agregan notas y se imprime [R6].

| De quién | Qué necesitamos | Para qué |
|---|---|---|
| Project Manager | El libro de reporte, como modelo | La rutina ya la mostró [17:00–17:06]; falta el archivo |
| Project Manager | Qué parte quiere automatizar: copiar e imprimir, o también las notas | Las notas son su análisis |
| Gerente | Qué decide con el reporte | Saber qué no puede fallar |

**Corrección (2026-12-23).** La pestaña `Weekly Cash Analysis v3` del libro maestro ya calcula la caja con fórmulas, y la tarea está escrita en la guía del Project Manager [LLC L407]. A mano quedan los criterios, la copia del resumen al informe y las notas. Detalle en [T2](../procesos/6-caja-semanal/1-entendimiento.md). — Explícito

**Ya hay (texto del 2026-12-21).** Nada. Depende de que la categorización esté al día: por eso va después del reporte 2 [R6]. En el orden del 2026-12-22 va al final, porque el Gerente lo pidió aparte.

## Pedidos del modelo de cada proceso (2026-12-22)

Salen del modelo de cómo se hace hoy cada proceso, construido con la sesión del 2026-12-21: la grabación, el documento de capturas comentadas y los documentos del Project Manager ([bitácora](../00-bitacora.md), entrada del 2026-12-22). Completan las tablas de arriba y llevan un código para seguirlos: PM para el Project Manager, TI para el equipo de TI y G para el Gerente. Son propuestas y las ajusta cada responsable. — Por confirmar

### 1. Recibos pendientes por titular

| Código | De quién | Qué necesitamos |
|---|---|---|
| PM-1.1 | Project Manager | Validar este modelo. |
| PM-1.2 | Project Manager | Compartir la tarea de conciliación y la skill de categorización con sus reglas. |
| PM-1.3 | Project Manager | Escribir qué significa cada color y cada nota del libro. |
| PM-1.4 | Project Manager | Libro y carpeta Missing Receipts en una unidad compartida, un archivo por día. |
| TI-1.1 | Equipo de TI | Exportación de solo lectura del ERP con el número de PO real. |
| TI-1.2 | Equipo de TI | El reporte por titular generado desde el ERP. |
| TI-1.3 | Equipo de TI | Corregir el emparejamiento: fecha del recibo, nombre y margen de 2 días. |
| TI-1.4 | Equipo de TI | Atender la lista «For IT». |
| TI-1.5 | Equipo de TI | Para la lectura de gastos del ERP (2026-12-30): confirmar que está publicada, la dirección y si desarrollo tiene datos reales; un permiso de solo lectura que también pueda usar un acceso de servicio; y las compañías cubiertas ([revisión de viabilidad](../04-automatizacion/viabilidad/2026-12-30-lectura-de-gastos-del-erp.md)). |
| G-1.1 | Gerente | Frecuencia, medio, columnas y meses del reporte. |

### 2. Transacciones sin categorizar en QuickBooks

| Código | De quién | Qué necesitamos |
|---|---|---|
| PM-2.1 | Project Manager | Validar este modelo. |
| PM-2.2 | Project Manager | Excel 36PP y de Grupo Somos en una unidad compartida, con responsable. |
| PM-2.3 | Project Manager | Las tarjetas que ya no se usan y su reemplazo. |
| PM-2.4 | Project Manager | Formato fijo del Excel: título, fecha de corte y total. |
| TI-2.1 | Equipo de TI | API de QuickBooks: aplicación con OAuth, seis autorizaciones, solo lectura. |
| TI-2.2 | Equipo de TI | MCP del ERP con los cargos de Plaid: dirección, usuario de solo lectura y compañías cubiertas. |
| G-2.1 | Gerente | Qué cuenta como «sin categorizar», hora, formato y quién aprueba. |

### 3. Inventario de activos

| Código | De quién | Qué necesitamos |
|---|---|---|
| PM-3.1 | Project Manager | Validar este modelo. |
| PM-3.2 | Project Manager | Compartir asset-purchases-sync, la automatización de Amazon y las instrucciones del asistente. |
| PM-3.3 | Project Manager | Definir las marcas «en inventario», la regla de paquetes y las compras personales. |
| PM-3.4 | Project Manager | Una copia vigente del inventario y el número de orden como llave del cruce. |
| PM-3.5 | Project Manager | Que la oficina de Colombia registre sus compras. |
| TI-3.1 | Equipo de TI | Estado de la regla de activo, serial y garantía en el módulo de gastos. |
| TI-3.2 | Equipo de TI | Si habrá módulo de inventario en el ERP. **Novedad (2026-12-30):** el ERP ya lo tiene, según su código; falta un listado completo de solo lectura. |
| TI-3.3 | Equipo de TI | Si Amazon Business permite exportar pedidos y facturas. |
| G-3.1 | Gerente | Si el formato del reporte le sirve y cada cuánto lo quiere. |

### 4. Puntos de fidelidad

| Código | De quién | Qué necesitamos |
|---|---|---|
| PM-4.1 | Project Manager | Validar este modelo. |
| PM-4.2 | Project Manager | Cómo se arma Loyalty Programs y si se refresca sola. |
| PM-4.3 | Project Manager | El criterio para elegir tiquetes y qué significan «Exp» y los colores. |
| PM-4.4 | Project Manager | Llenar el programa y el número de socio de cada viaje. |
| PM-4.5 | Project Manager | La autorización del titular de la cuenta de aerolínea. |
| TI-4.1 | Equipo de TI | Si es aceptable que un asistente use el código de segundo factor. |
| TI-4.2 | Equipo de TI | Si aplica el bloqueo desde servidores y si hay una vía oficial. |
| TI-4.3 | Equipo de TI | Un campo de programa de puntos en el ERP. |
| G-4.1 | Gerente | Confirmar vuelo por vuelo o un informe de saldos por programa. |
| G-4.2 | Gerente | Si quiere un plan para recuperar millas. |

### 5. Gastos de TI (2026-12-23)

Salen del modelo v2, que solo recoge lo que dijo el Project Manager o mostró en pantalla en la sesión del 2026-12-21. El pedido TI-5.1 es el prioritario: lo pidió el Project Manager con insistencia [16:55]–[16:56], y la prioridad la marca Natalia. Expediente: [T18](../procesos/5-gastos-de-ti/1-entendimiento.md). — Explícito

| Código | De quién | Qué necesitamos |
|---|---|---|
| TI-5.1 | Equipo de TI | **Prioritario.** Por cada API key del tablero de costos de la API de modelos, qué agente es, qué hace y a qué área pertenece, sin renombrar la llave, como se hizo con los servicios de AWS. |
| TI-5.2 | Equipo de TI | «Costo AWS del periodo» y «Mes anterior completo» con la cifra completa en dólares, sin «K». |
| TI-5.3 | Equipo de TI | La categoría de Transfer Family, CloudWatch y Lightsail, que hoy caen en «Otros». |
| TI-5.4 | Equipo de TI | Quién se hace cargo de los tableros de costos. |
| TI-5.5 | Equipo de TI | Los tableros dentro del módulo de Expenses del ERP. |
| PM-5.1 | Project Manager | Validar el modelo y los tres datos por llave: agente, función y área. |
| PM-5.2 | Project Manager | Si la cifra en dólares lleva centavos. |
| PM-5.3 | Project Manager | La lista de departamentos del desglose. |
| PM-5.4 | Project Manager | Las suscripciones que faltan en «1 · 2026 Subscriptions – Master List». |
| PM-5.5 | Project Manager | El periodo del reporte: noviembre se tomó como ejemplo. |
| G-5.1 | Gerente | Confirmar el alcance: «todo lo que es relacionado a IT». |
| G-5.2 | Gerente | Si el «contrato con IT» que mencionó en la reunión de arranque del 9, minuto 42:50, entra en este reporte. |

### 6. Análisis de caja semanal (2026-12-23)

Salen del modelo v2 y de lo que se dijo sobre la proyección en el arranque y la observación del 9 y en las sesiones del 16, del 18 y del 21. Expediente: [T2](../procesos/6-caja-semanal/1-entendimiento.md). — Explícito

| Código | De quién | Qué necesitamos |
|---|---|---|
| PM-6.1 | Project Manager | Validar el modelo. |
| PM-6.2 | Project Manager | La regla de enero a marzo de 2027: promedio por categoría, como lo dijo, o el valor de diciembre, como se ve en pantalla. |
| PM-6.3 | Project Manager | La lógica del cash flow por escrito: reglas por categoría y supuestos. |
| PM-6.4 | Project Manager | Qué celdas teclea cada semana: criterios, fechas de cobro y filas «your amounts». |
| PM-6.5 | Project Manager | El mínimo de caja mensual vigente, en dólares, y dónde se compara. |
| PM-6.6 | Project Manager | Cómo guarda cada actualización del informe y qué bloque es el «summary». |
| PM-6.7 | Project Manager | Si el business plan anual alimenta el budget de P&L Dashboard. |
| TI-6.1 | Equipo de TI | Que el módulo de Expenses del ERP exporte a Excel `ChK - Bank Transactions` y `CC - Bank T` ya categorizadas. |
| TI-6.2 | Equipo de TI | Conectar el libro con la base de datos de finanzas, con una lectura de datos independiente de la fuente. |
| G-6.1 | Gerente | Confirmar «cada semana, el martes» y «hasta marzo» de 2027. |
| G-6.2 | Gerente | Qué espera de «con un clic». |
| G-6.3 | Gerente | Quién decide el giro de la credit line y la presión a los clientes. |
