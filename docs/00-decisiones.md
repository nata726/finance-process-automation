---
tipo: decisiones
estado: documento vivo
fecha: 2026-12-29
vigencia: vigente
---

# Decisiones

Decisiones vigentes del proyecto y decisiones abiertas que esperan resolución. Las vigentes ya están en la [bitácora](00-bitacora.md) con su contexto; aquí se juntan para consulta rápida.

## Vigentes

| Decisión | Fecha | Quién | Referencia |
|---|---|---|---|
| Un solo repositorio para documentación, investigación y laboratorio | 2026-12-10 | Responsable del proyecto | [Bitácora, 10 de dic.](00-bitacora.md) |
| El agente entra a las páginas para sacar los extractos | 2026-12-11 | Responsable del proyecto | [Bitácora, 11 de dic.](00-bitacora.md) |
| Método de ingeniería de procesos: entender → modelar → construir, con cuatro modelos por tarea | 2026-12-11 | Responsable del proyecto | [Bitácora, 11 de dic.](00-bitacora.md) y [metodología](00-metodologia.md) |
| Una sola responsable maneja el repositorio | 2026-12-11 | Responsable del proyecto | [Bitácora, 11 de dic.](00-bitacora.md) |
| Los extractos se obtienen del correo o de las páginas con login; la exportación manual no es el destino | 2026-12-15 | Responsable del proyecto | [Bitácora, 15 de dic.](00-bitacora.md) |
| Las secciones 14-25 del tablero se quedan como hipótesis | 2026-12-14 | Responsable del proyecto | [Bitácora, 14 de dic.](00-bitacora.md) |
| Comprobador de puntos como demostración con datos ficticios | 2026-12-16 | Responsable del proyecto | [Bitácora, 16 de dic.](00-bitacora.md) |
| El reporte de gastos sale de las transacciones del módulo; mientras no haya API, se exporta el CSV a mano | 2026-12-21 | Responsable del proyecto | [Bitácora, 21 de dic.](00-bitacora.md) |
| Skills para el agente persistente, empezando por tres | 2026-12-21 | Responsable del proyecto | [Bitácora, 21 de dic.](00-bitacora.md) |
| Categorías al día: lote aprobado por una persona. **Aplazado el 2026-12-29** | 2026-12-21 | Responsable del proyecto | [Bitácora, 21 de dic.](00-bitacora.md) |
| Exportación real de gastos del ERP: no por ahora | 2026-12-21 | Responsable del proyecto | [Bitácora, 21 de dic.](00-bitacora.md) |
| El proceso 1 se construye antes de que el Project Manager valide; nada pasa a operación sin validar | 2026-12-22 | Responsable del proyecto | [Bitácora, 22 de dic.](00-bitacora.md) |
| Orden de trabajo: los reportes del correo del Gerente, uno a la vez; la caja al final | 2026-12-22 | Responsable del proyecto | [Bitácora, 22 de dic.](00-bitacora.md) |
| Hermes descartado como motor del asistente | 2026-12-28 | Responsable del proyecto | [Bitácora, 28 de dic.](00-bitacora.md) |
| Se sigue con la interfaz de chat probada, conectada al asistente, al servicio de reglas y al acceso a cuentas | 2026-12-28 | Responsable del proyecto | [Bitácora, 28 de dic.](00-bitacora.md) |
| Excel, por reporte y por etapas: recibos, QuickBooks, inventario y puntos sin abrir Excel; gastos de TI después; la caja sigue en Excel hasta demostrar equivalencia | 2026-12-28 | Responsable del proyecto | [Bitácora, 28 de dic.](00-bitacora.md) |
| La fuente común de los reportes se busca primero en el ERP; una base propia, solo si no alcanza | 2026-12-28 | Responsable del proyecto | [Bitácora, 29 de dic.](00-bitacora.md) y [plataforma de datos](04-automatizacion/plataforma-de-datos/README.md) |
| Las facturas descargadas van al Drive compartido de Finanzas | 2026-12-28 | Responsable del proyecto | [Bitácora, 28 de dic.](00-bitacora.md) |
| Los informes al Project Manager van con copia a la contraparte técnica y a la Gerencia | 2026-12-28 | Project Manager | [Bitácora, 28 de dic.](00-bitacora.md) |
| La documentación de orquestación vive en la rama principal | 2026-12-28 | Responsable del proyecto | [Bitácora, 28 de dic.](00-bitacora.md) |
| Una carpeta por proceso, archivo sin borrar nada | 2026-12-28 | Responsable del proyecto | [Bitácora, 28 de dic.](00-bitacora.md) |
| LangGraph es el coordinador del agente | 2026-12-29 | Responsable del proyecto | [Bitácora, 29 de dic.](00-bitacora.md) |
| Proceso 2: solo el reporte de los lunes, de lectura. El lote que escribe categorías en QuickBooks queda para después | 2026-12-29 | Responsable del proyecto | [Bitácora, 29 de dic.](00-bitacora.md) |
| Amazon se actualiza con la misma metodología de Adobe: el agente entra con acceso guardado, solo lee y baja lo que falta. Riesgo aceptado: las condiciones del sitio prohíben los robots | 2026-12-30 | Responsable del proyecto | [Bitácora, 30 de dic.](00-bitacora.md) |
| La factura y el recibo de Adobe de noviembre y diciembre van a la carpeta compartida, por mes y por cuenta. Se empieza con las ocho cuentas que funcionan | 2026-12-30 | Project Manager y responsable del proyecto | [Suscripciones a Drive](04-automatizacion/plataforma-de-datos/6-suscripciones-a-drive.md) |
| QuickBooks se lee por su API, con una aplicación propia y solo de lectura. Primero la compañía de prueba | 2026-12-30 | Responsable del proyecto, con la recomendación de Tecnología | [Conexión con QuickBooks](procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/README.md) |

## Abiertas

Cada una la resuelve la responsable del proyecto, salvo donde se indica otro responsable. La recomendación es una propuesta, no una decisión.

### De la alineación por proceso

Vienen de las [contradicciones](04-automatizacion/alineacion-por-proceso.md) entre piezas construidas en momentos distintos. Ninguna de las tres decisiones del 28 (siguiente sección) las resuelve directamente: las del 28 tratan sobre millas y lotes, y estas contradicciones cubren el conductor, n8n, dónde corre, los accesos y el proceso 2.

| # | Contradicción | Recomendación |
|---|---|---|
| ~~1~~ | ~~**Conductor:** Hermes recomendado en `dev` y excluido en el diseño; el PR #24 (ya integrado) usa LangGraph~~ | **Resuelta (2026-12-29):** LangGraph es el coordinador del agente. Hermes descartado el 2026-12-28; LangGraph integrado con el PR #24 |
| ~~3~~ | ~~**n8n:** «condicionado» en documentos pero entrada central ya construida~~ | **Resuelta (2026-12-30):** el horario lo lleva el supervisor; n8n queda para correos, códigos, avisos y Drive. La aprobación no va por su enlace de correo |
| 4 | **Dónde corre:** nube, servidor propio, ERP, equipo local o AWS | Depende de P-03 y P-61. Descartar el equipo del Project Manager como lugar fijo |
| 6 | **Accesos:** «nunca cuentas personales» frente a entrada automática con cuenta personal y código del correo | Alinear con la regla: la persona entra y el programa lee. Lo revisa Tecnología (TI-4.1) |
| ~~8~~ | ~~**Proceso 2:** el Gerente pide recuento de pendientes; lo construido corrige categorías ya registradas~~ | **Resuelta (2026-12-29):** son dos productos; primero el reporte, y el lote queda para después. Sigue abierto qué cuenta como «sin categorizar», que lo define el Gerente (G-2.1) |

### Del 28 de diciembre

Registradas en la [bitácora, entrada del laboratorio de Finanzas](00-bitacora.md).

| Decisión pendiente | Recomendación |
|---|---|
| ¿La exportación de millas se sube a Drive sin pedir permiso cada vez? | Pedir permiso al menos la primera vez por periodo; después, automático si el Project Manager lo aprueba |
| ¿El lote se detiene cuando el extracto no llega hasta la fecha del corte? | Sí: sin el extracto completo, el saldo no se puede comparar con el libro |
| ~~¿Se usa el ingreso automático en LifeMiles?~~ | **Resuelta (2026-12-30):** sí. Lo decidió la responsable del proyecto. El agente entra con el acceso guardado y solo lee; el código y «soy humano» los pasa una persona. Qué cuenta de la empresa se usa sigue abierto, y la regla de accesos (contradicción 6) la revisa Tecnología |

### De la plataforma de datos

La lista completa, con quién decide cada punto, está en la [plataforma de datos](04-automatizacion/plataforma-de-datos/README.md#decisiones-abiertas). Estas esperan a la responsable del proyecto:

| Decisión pendiente | Recomendación |
|---|---|
| ¿El libro de Excel con Power Query es solo para revisar? | Sí: el reporte final sale sin abrirlo, como se decidió el 28 de diciembre |
| ~~¿Quién lleva el calendario, el supervisor o n8n?~~ | **Resuelta (2026-12-30):** el supervisor. Lo decidió la responsable del proyecto. Dónde corre sigue abierto con Tecnología |
| ¿Se reabre la exportación real del módulo de gastos? | Sí, para un corte y en modo de lectura: sin ella no se puede comparar con el reporte del Project Manager |
| ¿Qué papel tienen las plataformas de Microsoft? | Excel con Power Query para revisar y, si hay licencia, Power BI para la Gerencia. El programa propio sigue obteniendo y calculando. La contraparte técnica propuso usar las pruebas gratuitas: se prueba con un solo reporte y datos inventados, y probar no es adoptar. Ver la [comparación](04-automatizacion/plataforma-de-datos/4-plataformas-microsoft.md); depende de P-70 |
| ¿Los procesos 2 y 3 admiten laboratorio con datos inventados antes de validar su modelo? | En el 2, sí para el reporte en modo de lectura, registrado como excepción igual que la del proceso 1. En el 3, primero completar el modelo de datos. Ver la [auditoría](04-automatizacion/auditoria-y-hoja-de-ruta.md) |
| ¿Se crean tablas locales con el diseño de datos para probar la sincronización? | No todavía: las ocho propiedades del proceso 1 se prueban sin tablas nuevas, y el [modelo de datos](04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md) pide decidir antes la base |

### De la trazabilidad por cuenta

Vienen de la [revisión del 2026-12-31](04-automatizacion/viabilidad/2026-12-31-trazabilidad-por-cuenta.md).

| Decisión pendiente | Recomendación |
|---|---|
| ¿Se migra el registro real para que la entrega distinga el proveedor? | Sí, antes de entregar un segundo proveedor por mes y cuenta. Con Adobe solo no hace falta. Se hace en una copia, con el servicio apagado |
| ¿Un documento por revisar se sube a Drive? | Hoy se sube y queda marcado. Decide el Project Manager si prefiere que espere |
| ¿Quién puede retirar el permiso de una cuenta y ver el resumen? | Definirlo antes de que lo use más de una persona |
| ¿Dónde vive la hoja de seguimiento? | En la misma carpeta compartida, visible solo para Finanzas |

### Flujos de n8n

| Decisión pendiente | Recomendación |
|---|---|
| ¿Se publica el flujo de entrega que comprueba y se detiene ante carpetas repetidas? | Sí, cuando n8n tenga plan: primero se instala el agente y después el flujo, con una prueba de un solo documento |
| ¿El rediseño reemplaza al Flujo principal que hay en n8n? | Evaluar después de que el proceso 1 esté validado; hoy los dos se conservan rotulados |
