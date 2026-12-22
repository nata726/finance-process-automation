# Qué necesitamos de cada reporte

**Estado:** borrador · **Fecha:** 2026-12-21 · **Orden actualizado:** 2026-12-22 · **Para:** el Project Manager, el Gerente y Tecnología

Son los seis reportes de la lista del Gerente, revisados en la [sesión del 2026-12-21](sesiones/2026-12-21-reportes-del-gerente.md), citada como [R1] a [R6]. Por cada uno: qué es, qué hace falta para automatizarlo y de quién. Sin eso no se puede avanzar más allá de las pruebas con datos inventados.

Lo que dice cada reporte sale de la sesión, ya contrastada con su transcripción (Explícito). Las marcas [hh:mm] son la hora del reloj. Lo que se pide es una propuesta: lo ajusta cada responsable.

**Orden.** Los cinco primeros van en el orden del correo del Gerente, que es el orden en que se trabajan, un proceso a la vez (decisión de Natalia, 2026-12-22). El análisis de caja no está en ese correo: el Gerente lo pidió aparte [16:59] y queda al final. Las marcas [R1] a [R6] son las de la nota de la sesión y no siguen este orden. — Explícito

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
| Project Manager | Validar la regla del cruce y el margen de días ([T10](../tareas/T10-informe-sin-recibo/2-modelo.md)) | Hoy es una propuesta |
| Project Manager | Decir si quiere este reporte de nuestro lado o solo los recibos que faltan | No duplicar lo que ya hace su asistente |
| Tecnología | Para cuándo estará el reporte directo del ERP | Si llega pronto, no se construye otro |
| Tecnología | Qué estados tiene un gasto y dónde se adjunta un recibo ([P-47](../01-contexto/preguntas-abiertas.md)) | Leer bien el archivo y devolver el recibo |
| Gerente | Autorizar los buzones de las cuentas de proveedores ([P-11](../01-contexto/preguntas-abiertas.md)) | El código de verificación llega ahí |

**Ya hay.** Un lector de la exportación, un reporte por tarjeta y mes, el cruce de cargos con facturas por importe exacto y fecha del documento, y la descarga de facturas de un proveedor. No se ha probado con la exportación real ni agrupa por titular.

**Para Tecnología.** Aparecieron cinco fallos en el cruce del ERP: usa la fecha de carga, no reconoce el comercio por la descripción, acepta importes distintos, pone un identificador interno donde va el PO y marca como cruzados gastos sin recibo [R2].

## 2. Transacciones sin categorizar en QuickBooks

**Qué es.** Cada lunes el Gerente recibe los movimientos del banco que QuickBooks tiene pendientes de categorizar, por compañía y por mes, con la categoría sugerida. Muestra lo que les falta a los contadores externos [15:40]. Hoy se arma a mano, en seis compañías. El objetivo es que un agente aplique las categorías ya aprobadas en el ERP, o en el Excel donde todavía no hay módulo [R1].

**Límite que hay que resolver primero.** QuickBooks no deja leer ni aceptar esos pendientes por su API: solo entrega lo ya registrado. El proveedor propone crear el gasto por la API y que una persona descarte la copia del banco ([fuente](sesiones/2026-12-21-reportes-del-gerente.md)). — Explícito (documentación del proveedor)

**Vía oficial que sí llega a los pendientes (2026-12-21).** El proveedor tiene un conector para el asistente que usa el Project Manager: revisa y categoriza esos movimientos cuando la persona confirma. Funciona solo dentro del asistente, así que no sirve a un agente aparte. El detalle y sus límites están en el hallazgo técnico de la [sesión del 21](sesiones/2026-12-21-reportes-del-gerente.md). — Explícito (documentación del proveedor)

| De quién | Qué necesitamos | Para qué |
|---|---|---|
| Project Manager | Saber qué conexión de QuickBooks tiene su asistente y si ya revisa con ella los pendientes | Puede ser el camino más corto para este reporte ([P-51](../01-contexto/preguntas-abiertas.md)) |
| Project Manager | El Excel del reporte actual, como modelo | Entregar el reporte con la misma forma |
| Project Manager | El Excel con las categorías de las compañías que no tienen módulo | Es la otra fuente de categorías |
| Project Manager | Validar las reglas del lote ([T17](../tareas/T17-categorias-quickbooks/1-entendimiento.md)) y decir por dónde aprueba | Nada se escribe sin su aprobación |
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

**Ya hay.** Un comprobador en el que la persona entra a la cuenta y el programa compara, y un agente que lee otro programa de puntos con una cuenta de práctica.

## 5. Gastos de TI

**Qué es.** El gasto en la nube, en servicios de IA y en licencias y suscripciones, por concepto y por departamento. Sale de los tableros de costos, de la hoja de licencias y de la pestaña de suscripciones. La meta es verlo en el módulo de gastos [R5].

| De quién | Qué necesitamos | Para qué |
|---|---|---|
| Project Manager | La hoja de licencias **sin las columnas de claves** ([P-58](../01-contexto/preguntas-abiertas.md)), la pestaña de suscripciones y la lista de departamentos | Hacer el desglose |
| Tecnología | Quién retoma los tableros de costos ([P-53](../01-contexto/preguntas-abiertas.md)) | Hoy no tienen responsable |
| Tecnología | Lectura de los costos y el nombre de negocio de cada llave o agente | Clasificar sin renombrar en origen |
| Gerente | Formato y frecuencia | No están definidos |

**Ya hay.** Nada como proceso. Relacionado: las facturas descargadas de un proveedor de licencias.

## 6. Análisis de caja semanal

**Qué es.** El flujo de caja de la semana con su proyección, para decidir sobre la línea de crédito y los cobros. Hoy se copia el resumen a un libro de reporte, se agregan notas y se imprime [R6].

| De quién | Qué necesitamos | Para qué |
|---|---|---|
| Project Manager | El libro de reporte, como modelo | La rutina ya la mostró [17:00–17:06]; falta el archivo |
| Project Manager | Qué parte quiere automatizar: copiar e imprimir, o también las notas | Las notas son su análisis |
| Gerente | Qué decide con el reporte | Saber qué no puede fallar |

**Ya hay.** Nada. Depende de que la categorización esté al día: por eso va después del reporte 2 [R6].
