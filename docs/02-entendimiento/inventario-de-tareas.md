---
tipo: inventario
estado: borrador
vigencia: vigente
---

# Inventario de tareas

**Estado:** borrador. Lo debe validar Daniel en la reunión de validación.
**Fuentes:** [reunión de arranque](../01-contexto/2026-12-09-reunion-arranque.md) y [sesión de observación](sesiones/2026-12-09-observacion.md), ambas del 2026-12-09. Las marcas `[mm:ss]` sin prefijo son de la reunión; las `[S mm:ss]`, de la sesión. Desde el 2026-12-11, también los cuatro archivos MD de Daniel: `[LLC Lnn]`, `[DV Lnn]`, `[36PP Lnn]` y `[Sales Lnn]` son líneas de esos archivos, que no se versionan (siglas en el [mapa de procesos](mapa-de-procesos.md)).

Tareas de Daniel que se mencionaron como candidatas a automatizar, más las tareas en que se pidió el apoyo de Natalia. Todas están en la **fase 1 (entendimiento)** de la [metodología](../00-metodologia.md).

T1–T8 salieron de la reunión. La sesión de observación completó T4 y T6 y añadió cuatro candidatas, T9–T12, que hay que confirmar con Daniel.

Los archivos de Daniel (2026-12-11) describen nueve procesos. El [mapa de procesos de Finanzas](mapa-de-procesos.md) los relaciona con estas tareas y propone cuatro candidatas más, T13–T16, y dos variantes de T4. Están al final de este inventario y las decide Miki ([P-39](../01-contexto/preguntas-abiertas.md)).

## Resumen

| ID | Tarea | Frecuencia | Prioridad tentativa | Cruce con el equipo técnico | Fase |
|----|-------|-----------|---------------------|-----------------------------|------|
| T1 | Informe de inventario — [expediente](../procesos/3-inventario/1-entendimiento.md) y [modelo](../procesos/3-inventario/2-modelo.md) | semanal (lunes) | Alta | Sí: conexión del inventario al ERP | 1; modelo en borrador |
| T2 | Informe de flujo de caja — [expediente](../procesos/6-caja-semanal/1-entendimiento.md) | semanal (martes) y pedidos puntuales | Alta | Medio: exportación de las pestañas del banco ya categorizadas (TI-6.1) | 1, expediente en borrador |
| T3 | Plan de negocio | anual | Media (comparte lógicas con T2) | Bajo | 1 |
| T4 | Registro manual de movimientos bancarios en Excel | cada pocos días, según los archivos de Daniel; por confirmar | Por definir (depende de [P-04](../01-contexto/preguntas-abiertas.md)) | Alto: módulo de gastos | 1 |
| T5 | Revisión de gastos y detección de anomalías | diaria | Media (depende de P-04 y P-13) | Alto: agentes del módulo de gastos | 1 |
| T6 | Verificación de millas y puntos | por confirmar | Media | Medio: usa datos del módulo de gastos y el MCP | 1 |
| T7 | Recuperación de facturas y recibos | por confirmar | Media-alta | Medio: MCP y conexión con plataformas | 1 |
| T8 | Apoyo a la migración de gastos históricos | una vez | Por definir (la lleva Fabián) | La lleva el equipo técnico | 1 |
| T9 | Vuelos cancelados y reembolsos | por confirmar | Por definir (dentro de IFCORE-619) | Medio: cargos y abonos del módulo de gastos | 1 |
| T10 | Informe de transacciones sin recibo | casi diaria en la transición | Por definir | Alto: depende de los recibos del ERP | 1 |
| T11 | Asignación de PO y reembolso de viajes por proyecto | por proyecto | Por definir | Medio: PO del ERP | 1 |
| T12 | Alerta de cambio de estado de facturas | por confirmar | Por definir | Por confirmar | 1 |
| T13 | Comparación con la categorización del LLM de TI (candidata) | cuando hay una versión nueva | Por definir ([P-36](../01-contexto/preguntas-abiertas.md)) | Por confirmar | 1, por confirmar |
| T14 | Registro de seguros (candidata) | cuando hace falta y en cada renovación | Por definir | Por confirmar | 1, por confirmar |
| T15 | Libro mayor de 36PP (candidata) | mensual | Por definir | Por confirmar | 1, por confirmar |
| T16 | Resumen semanal de ventas (candidata) | semanal | Por definir; ya está automatizado | Por confirmar | 1, por confirmar |
| T17 | Categorías al día en QuickBooks (candidata; número provisional) — [expediente](../procesos/2-quickbooks-sin-categorizar/1-entendimiento.md) y [modelo](../procesos/2-quickbooks-sin-categorizar/2-modelo.md) | semanal (lunes) | Alta según el Gerente; por confirmar ([P-39](../01-contexto/preguntas-abiertas.md)) | Sí: accesos al módulo y a QuickBooks | 1; modelo en borrador |
| T18 | Reporte de gastos de TI (candidata; número provisional) — [expediente](../procesos/5-gastos-de-ti/1-entendimiento.md) | por confirmar | Por definir; está en la lista del Gerente | Sí: tableros de costos, qué agente es cada API key (TI-5.1) y módulo de gastos | 1, expediente en borrador |

### La lista de reportes del Gerente (2026-12-21)

El Gerente recibe seis reportes del Project Manager. La [sesión del 2026-12-21](sesiones/2026-12-21-reportes-del-gerente.md) los revisó uno por uno, y [Qué necesitamos de cada reporte](requisitos-por-reporte.md) dice qué hace falta para cada uno y de quién.

**Orden de trabajo (decisión de Natalia, 2026-12-22).** Los cinco primeros van en el orden del correo del Gerente [15:39–15:40] y se trabajan uno a la vez, de arriba abajo. El análisis de caja no está en ese correo: lo pidió aparte y va al final. — Explícito. Corrección (2026-12-23): el pedido está en la reunión de arranque del 9 [R 01:01:00]; a las 16:59 del 21 el Project Manager lo recuerda ([T2](../procesos/6-caja-semanal/1-entendimiento.md)).

| Reporte | Tarea | Qué cambia en la tarea |
|---|---|---|
| Recibos pendientes por titular | T10 y T7 | Se agrupa por titular y usa estados de color (P-54). El destino es el ERP |
| Transacciones sin categorizar en QuickBooks | T17 | Es un reporte por compañía, para seis compañías; mide lo que les falta a los contadores externos. La API no entrega los pendientes del banco (P-51) |
| Inventario de activos fijos | T1 | Cruza la base de inventario con las compras de activos. Entrar a Amazon y completar el inventario es manual (P-59, P-60) |
| Puntos de fidelidad | T6 | Parte de una pestaña con todos los viajes, que incluye hoteles y autos |
| Gastos de TI | T18 | Tarea nueva |
| Análisis de caja semanal | T2 | Depende de que la categorización esté al día |

**Estado al 2026-12-23.** Los seis siguen en la fase 1 y ninguno está validado. — Explícito
- **Procesos 1 a 4:** tienen en `docs/procesos/` su expediente, con el modelo de cómo se hacen hoy, en borrador.
- **Procesos 5 y 6:** tienen un modelo en borrador, solo en la carpeta local `asistentes/procesos/`. Falta abrir su expediente.
- **Qué falta para cerrar la fase 1:** que Daniel recorra de 3 a 5 casos reales, uno de ellos excepcional, y valide.

Los pedidos de los procesos 1 a 4 están en [Qué necesitamos de cada reporte](requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22), y el registro, en la [bitácora](../00-bitacora.md).

La prioridad es **tentativa**: sale solo de lo dicho en la reunión. La definitiva se fija con los [criterios de priorización](../03-restricciones-y-riesgos/restricciones-y-criterios.md), después de medir la línea base y validarla con Miki.

## Ticket en Jira

Desde el 2026-12-10 el trabajo tiene un ticket, [IFCORE-619](https://inflightllc-team.atlassian.net/browse/IFCORE-619), dentro de la épica [IFCORE-618 «Finanzas y automatización»](https://inflightllc-team.atlassian.net/browse/IFCORE-618). Fuente: Jira, ticket creado por Fabián el 2026-12-10.

**Qué pide el ticket:**

- **Proceso que describe:** la actualización manual de gastos en el módulo de finanzas y en los Excel de Finanzas. Daniel carga archivos de **vuelos** y de **retornos de dinero** en su asistente de IA, que aplica las reglas de negocio que tiene en su contexto. — Explícito
- **Objetivo final:** un flujo agéntico que tome esos insumos, aplique las mismas reglas y actualice el módulo y los Excel sin pasos manuales. — Explícito
- **Criterios de aceptación de esta etapa:** solo el levantamiento, que corresponde a la fase 1 de la [metodología](../00-metodologia.md). — Explícito
  1. Quedan documentados:
     - las instrucciones y reglas de negocio del contexto de su asistente;
     - los tipos de archivo que carga, con su origen y su formato;
     - los Excel que actualiza, con su estructura, columnas y fórmulas;
     - cada paso manual.
  2. Finanzas revisa esas reglas y las valida como fuente de verdad del asistente. Quedan versionadas, no solo en un chat.

**Relación con este inventario.** Según la sesión de observación, el ticket cubre:

- **T4:** cargar los CSV de los bancos y actualizar el Excel financiero.
- **T6:** los «vuelos».
- **T9:** los «retornos de dinero», es decir, los reembolsos de vuelos cancelados.

T10, T11 y T12 quedan fuera, salvo que se decida otra cosa. El detalle está en el [levantamiento de IFCORE-619](IFCORE-619-levantamiento.md). — T9, Explícito (lo dijo Daniel en la sesión, según recuerda Natalia, 2026-12-10); T4 y T6, Inferido; los confirman Daniel y Fabián ([P-25](../01-contexto/preguntas-abiertas.md))

**Relación con la skill de Daniel.** Las reglas que pide documentar el ticket son, probablemente, las que viven en la skill que Daniel ya usa. Su auditoría, descrita en la [metodología](../00-metodologia.md), cubre el primer criterio. — Inferido

---

## T1 — Informe de inventario

**Qué sabemos**
- Miki le pide a Daniel cerrar el inventario y enviarle un informe todos los lunes [01:01:00], [acta]. — Explícito
- Erika y Daniel ya cerraron el inventario hasta la fecha. Miki teme que se acumulen pendientes si se retrasa [11:54]. — Explícito
- Los datos con que trabaja Daniel no están en el ERP, sino en Google Sheets y Excel [01:01:00]. — Explícito; que aplique a esta tarea en concreto: por confirmar

**Cruce con el equipo técnico**
- La conexión de los datos de inventario y equipos al ERP está pendiente, con prioridad media; la llevan Fabián y Andrés [11:12]–[12:17]. Si se hace, cambia la fuente del informe. — Explícito

**Qué falta saber**
- Qué significa «cerrar el inventario» y de qué inventario se trata (equipos, drones, insumos).
- Fuentes, pasos, formato del informe y tiempo que lleva.
- Ver P-12.

**Expediente** (2026-12-23): [entendimiento](../procesos/3-inventario/1-entendimiento.md) y [modelo](../procesos/3-inventario/2-modelo.md), en borrador y sin validar. Recogen lo que se vio el 2026-12-21, que responde parte de lo anterior. — Explícito

## T2 — Informe de flujo de caja

**Qué sabemos**
- Daniel cierra el flujo de caja y lo envía cada semana, los martes [01:01:00], [acta]. — Explícito
- Lo hace con «lógicas», y algunas ya las cargó en un asistente de IA [01:01:00]. — Explícito
- Miki percibe que Daniel dedica mucho tiempo a afinar esas lógicas en conversaciones con el asistente. Su objetivo es obtener la información con un clic [01:01:00]. — Explícito
- Hay pedidos puntuales con plazos cortos; por ejemplo, una proyección «hasta marzo» para entregar en una hora [54:50]. — Explícito; el año: por confirmar (P-15)

**Por qué es buena candidata para modelar** (Inferido)
- Es recurrente.
- La entrega está comprometida con Miki.
- Las reglas ya están parcialmente escritas, así que el modelo de reglas puede partir de ahí.

**Lo que dicen los archivos de Daniel** (2026-12-11)
- El blueprint de Inflight LLC describe cómo se construye el flujo de caja semanal [LLC L407–L454]. Sus datos reales salen, con fórmulas, de las pestañas de banco y de tarjetas del libro maestro, que alimenta T4 [LLC L448–L449], [LLC L469]. — Explícito. Detalle: PR-04 en el [mapa de procesos](mapa-de-procesos.md).
- La rutina semanal está marcada como pendiente de confirmar con Daniel [LLC L433]. — Explícito

**Qué falta saber**
- Fuentes de datos y dónde están las lógicas (P-10, respondida en parte).
- Qué parte lleva más tiempo y qué cambia de una semana a otra.
- Formato de la entrega.

## T3 — Plan de negocio

**Qué sabemos**
- Se hace todos los años, con lógicas [01:01:00]. — Explícito

**Qué falta saber**
- Cuándo se hace y con qué fuentes.
- Si comparte lógicas con el flujo de caja. Si es así, modelar T2 adelanta T3. — Inferido

## T4 — Registro manual de movimientos bancarios en Excel

**Qué sabemos**
- Daniel alimenta a mano un archivo de Excel: descarga los movimientos del banco, los copia y pega, y describe cada transacción [30:27]. — Explícito
- Sigue el mismo modelo que el archivo de Andrés: columnas del extracto del banco más categoría y subcategoría. En 2026 se añadieron comercio, país y PO [31:34]. — Explícito
- Sirve de historial para análisis y alertas; por ejemplo, detectar que aumentó el número de cuentas de un servicio de software [30:27]. — Explícito

**Cruce con el equipo técnico**
- El módulo de gastos ya recibe transacciones de las cuentas de EE. UU. a través de Plaid [40:24]. Las cuentas colombianas no están conectadas [53:36]. — Explícito
- Este registro manual podría quedar reemplazado en parte por el módulo. Antes de automatizarlo hay que confirmarlo con Fabián (P-04). — Inferido

**Lo observado en la sesión** (detalle en la [nota de la sesión](sesiones/2026-12-09-observacion.md))
- El proceso ya está en parte automatizado con un proyecto de su asistente de IA. Daniel descarga los CSV de los bancos en una carpeta. El asistente toma el CSV nuevo, agrega al Excel las transacciones posteriores a la última fecha de cada pestaña (cuenta corriente y tarjetas), las categoriza por historial y las marca en naranja [S 09:49–13:27]. — Explícito
- Daniel revisa las nuevas y corrige los errores [S 13:43], [S 16:17–16:46]. — Explícito
- Las dos pestañas alimentan, con fórmulas, las pérdidas y ganancias, el panel, la previsión de caja y el informe [S 15:06–15:28]. — Explícito
- Los cargos del proveedor de nómina se desglosan por historial en ingreso neto e impuestos [S 23:37–24:17]. — Explícito
- Lo que quiere Daniel: categorizar y revisar dentro del ERP, y exportar de ahí al Excel ya categorizado [S 14:29–15:37]. — Explícito
- Forma parte de [IFCORE-619](IFCORE-619-levantamiento.md). — Inferido

**Lo que dicen los archivos de Daniel** (2026-12-11; detalle en el [expediente de T4](../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) y su [modelo](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md))
- En Inflight LLC, Daniel exporta cada pocos días los CSV de dos cuentas de Chase, una tarjeta y una cuenta corriente [LLC L109]. — Explícito
- Desde el 2026-12-11, la tarea corre como una *skill* del asistente: un motor común y un archivo de reglas por entidad, `rules/inflight.json`, que manda sobre el blueprint [LLC L60–L68]. — Explícito
- El asistente escribe en un archivo de trabajo, copia del libro maestro; después, Daniel copia los datos al libro maestro [LLC L116], [LLC L309]. — Explícito
- **Variantes en otras entidades:** Droneview y 36PP tienen su propia categorización, con el mismo modelo y otras reglas [DV L1–L10], [36PP L1–L4]. El mapa propone registrarlas como variantes de T4 (PR-06 y PR-07). — Explícito que existen; registrarlas así, Por confirmar ([P-39](../01-contexto/preguntas-abiertas.md))

**Qué falta saber**
- Frecuencia real, las cuentas de Colombia ([P-26](../01-contexto/preguntas-abiertas.md)), el Excel para confirmar su estructura ([P-27](../01-contexto/preguntas-abiertas.md)) y tiempo que lleva.
- Las reglas exactas: están en `rules/inflight.json`, que no llegó ([P-34](../01-contexto/preguntas-abiertas.md)).
- Cómo se hace la copia al libro maestro ([P-38](../01-contexto/preguntas-abiertas.md)) y si la cuenta corriente se categoriza también en 36PP ([P-37](../01-contexto/preguntas-abiertas.md)).
- Las 22 dudas del [expediente](../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md), sección 11.

## T5 — Revisión de gastos y detección de anomalías

**Qué sabemos**
- Daniel hace trabajo manual todos los días en el ERP. Por ejemplo, revisa cuánto gastó una persona en un comercio y si eso es una anomalía [43:41]. — Explícito
- Miki lo planteó como «tema general para Natalia y para Fabián». Hay que entender hasta dónde llega el agente y dónde hace falta la aprobación de una persona [43:41]. — Explícito
- Fabián: «son agentes autónomos que podemos desplegar» [45:17]. — Explícito

**Qué falta saber**
- Qué revisa cada día, qué considera una anomalía y qué hace cuando encuentra una.
- Qué parte cubrirán los agentes del módulo de gastos (P-04) y el límite de autonomía (P-13).

## T6 — Verificación de millas y puntos

**Qué sabemos**
- Hay muchos gastos de vuelos al mes (Miki puso de ejemplo unos cuarenta). Daniel verifica a mano si cada vuelo quedó asociado a su programa de fidelidad [45:22]. — Explícito
- Lo que propuso Miki [45:22]. — Explícito
  - verificar que las millas se cargaron;
  - si el programa no existe, crearlo con aprobación;
  - si faltan millas, avisar a Daniel dejando alrededor de una semana después del vuelo.
- Resultado esperado: un informe de millas o puntos por programa (aerolíneas, hoteles, plataformas de viaje), cuando se pida [47:26]. — Explícito
- Daniel tiene la lista de programas. Según él, el principal de la empresa es «Advantage» [47:49]–[48:08]. — Explícito
- Hay que separar los puntos de la empresa de los personales del socio y otras personas [48:08]. — Explícito
- Se empieza solo con el programa de Inflight LLC; los personales, después del módulo de gastos personal [51:19]. — Explícito
- Fabián propuso consultarlo desde un asistente de IA a través del MCP de la plataforma [46:37]. — Explícito

**Lo observado en la sesión** (detalle en la [nota de la sesión](sesiones/2026-12-09-observacion.md))
- Expedia ya está en un proyecto del asistente de IA: abre el navegador de Daniel, con la sesión iniciada, y revisa las reservas línea por línea (ticket, itinerario, viajero, recorrido) para asociar cada cargo a su vuelo [S 27:15–30:32]. — Explícito
- Las cuentas de las aerolíneas (American Airlines, Iberia y otras) se revisan a mano [S 53:58–54:17]. — Explícito
- Criterio inicial: vuelo pagado con la tarjeta del socio → su cuenta personal; con otra tarjeta del equipo → la cuenta de la empresa [S 41:18]. — Explícito. Si decide por el viajero o por la tarjeta: Por confirmar ([expediente de T6](../procesos/4-puntos-de-fidelidad/1-entendimiento.md))
- Lo prioritario es confirmar que se generaron puntos; la cantidad es opcional [S 44:35]. — Explícito
- La cuenta empresarial de American Airlines siempre pide un código, que llega al correo de una persona [S 31:01–31:26]. — Explícito
- Forma parte de [IFCORE-619](IFCORE-619-levantamiento.md). — Inferido

**Lo que dicen los archivos de Daniel** (2026-12-11)
- Ninguno trae esta tarea. Se pide el material y dos casos grabados; la validación es por mensajes ([P-35](../01-contexto/preguntas-abiertas.md)). Lo observado está en su [expediente](../procesos/4-puntos-de-fidelidad/1-entendimiento.md), y el modelo propuesto, sin validar, en su [modelo](../procesos/4-puntos-de-fidelidad/2-modelo.md) (2026-12-14). — Explícito

**Qué falta saber**
- Con qué frecuencia lo hace y cuánto tiempo le lleva.
- Cómo acceder a cada cuenta sin compartir credenciales ([P-28](../01-contexto/preguntas-abiertas.md), [RG-06](../03-restricciones-y-riesgos/riesgos-iniciales.md)).
- La lista de programas (P-08).

## T7 — Recuperación de facturas y recibos

**Qué sabemos**
- Las facturas llegan a los correos de varias personas (Alejandro, Peter, Ed, Miki, Daniel). Daniel tiene que pedírselas a cada una; por ejemplo, Miki busca en su correo y se la reenvía [57:32]. — Explícito
- Miki propuso abrir cuentas empresariales en Uber, Lyft, Expedia y Airbnb, y que un agente haga la conciliación a través de sus API [58:16]. Las plataformas que se usan son Uber, Lyft, Expedia, Airbnb y quizá Booking [59:45]–[59:52]. — Explícito
- Según Fabián, Expedia no permite esa integración [59:56]. Se acordó una solución con navegador y una persona que la supervise [01:00:07]–[01:00:29]. — Explícito
- Daniel ya tiene un flujo automatizado que lo hace y se ofreció a documentarlo [01:00:32]. — Explícito
- Fabián propuso revisar las integraciones una por una [59:16] y gestionarlas con el MCP [01:00:40]. — Explícito

**Qué falta saber**
- Cuántas facturas persigue Daniel por semana, a quién, por qué canal y cuánto tarda.
- Qué hace su flujo actual y qué límites tiene.
- Autorizaciones para leer correos de otras personas (P-11).

## T8 — Apoyo a la migración de gastos históricos

**Qué sabemos**
- Los gastos de 2025 y 2026 están en Excel, en archivos separados. Los de 2024 quizá estén, pero con campos incompletos [30:07]–[32:15]. — Explícito
- Fabián propuso un proceso para leer, analizar, clasificar, segmentar y cargar esos datos en la plataforma, y relacionarlos con los POs y con información geográfica [32:32]. — Explícito
- Fabián señaló este punto como uno en que se podría trabajar con Natalia: un desarrollo de un solo uso para migrar los históricos [29:52], [43:02]–[43:27]. — Explícito
- Miki pidió anotar todos los puntos y priorizar al final para Natalia [33:06]. — Explícito

**Qué falta saber**
- Si Natalia participa y con qué papel (P-16).
- Qué relación tiene con T4: los archivos parecen los mismos. — Inferido

## T9 — Vuelos cancelados y reembolsos

**Qué sabemos**
- Cuando quien compró cancela un vuelo pagado, Daniel lo da como muy probable reembolso. Se detecta en los itinerarios de Expedia, en los avisos que el socio envía a Finanzas, solo algunas veces, y en las notificaciones de Expedia [S 45:01–46:56]. — Explícito. Corregido el 2026-12-14 ([expediente de T9](../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md))
- El control es que el importe cancelado coincida con el abono registrado [S 47:31]. — Explícito
- Daniel propuso que un agente revise esos correos y concilie el cargo con el reembolso [S 47:16]. — Explícito
- Es lo que el ticket llama «retornos de dinero»: lo dijo Daniel en la sesión, según recuerda Natalia (2026-12-10). — Explícito ([P-25](../01-contexto/preguntas-abiertas.md))

**Lo que dicen los archivos de Daniel** (2026-12-11)
- Ninguno trae esta tarea; la conciliación con el ERP ignora los reembolsos [LLC L244]. Se pide el material y dos casos grabados; la validación es por mensajes ([P-35](../01-contexto/preguntas-abiertas.md)). Lo observado está en su [expediente](../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md), y el modelo propuesto, sin validar, en su [modelo](../procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md) (2026-12-14). — Explícito

**Qué falta saber**
- Cuántas cancelaciones hay al mes y cuánto tarda en llegar un reembolso.
- Si hay reembolsos de otro tipo (hoteles, otras plataformas).
- Autorización para leer el buzón que recibe los avisos, que también trae reservas de otros viajeros ([P-11](../01-contexto/preguntas-abiertas.md), [RG-05](../03-restricciones-y-riesgos/riesgos-iniciales.md)).

## T10 — Informe de transacciones sin recibo

**Qué sabemos**
- Un Excel conectado al ERP mediante un proyecto del asistente lista, por tarjeta, las transacciones que todavía no tienen recibo en el ERP y las resalta en morado [S 02:40–04:38]. — Explícito
- Se envía a Miki para el seguimiento de los recibos durante la transición al módulo nuevo [S 02:25–02:58]. — Explícito

**Lo que dicen los archivos de Daniel** (2026-12-11)
- Desde el 2026-12-07, la conciliación de recibos y PO con el ERP es la tarea principal de una conversación del asistente. Lee el ERP con el navegador, la sesión de Daniel y una interfaz de solo lectura [LLC L228], [LLC L244]. Cubre T10 y T11: es PR-02 en el [mapa de procesos](mapa-de-procesos.md). — Explícito

**Qué falta saber**
- Si el propio módulo de gastos ya ofrece este listado (P-04).

**Expediente** (2026-12-21): [entendimiento](../procesos/1-recibos-pendientes/1-entendimiento.md) y [propuesta de modelo](../procesos/1-recibos-pendientes/2-modelo.md), en borrador. Una parte grande del cruce ya la hace el asistente de Daniel; falta la regla del falso pendiente, un acceso que no dependa de su sesión y la exportación del módulo. — Inferido

**Incremento en el laboratorio** (2026-12-22): el recuento de recibos pendientes por titular, con datos inventados. Sus [requisitos y diseño](../procesos/1-recibos-pendientes/3-requisitos-y-diseno.md) están en borrador, sin aprobar, y el modelo sigue sin validar. La tarea no cambia de fase. — Explícito ([bitácora](../00-bitacora.md), 2026-12-22)

## T11 — Asignación de PO y reembolso de viajes por proyecto

**Qué sabemos**
- Daniel asigna a mano un PO a transacciones de un proyecto que no tienen recibo, y filtra por PO para resumir los gastos de cada viaje y calcular el reembolso que se cobra al cliente [S 04:53–07:23]. — Explícito
- Requiere que las transacciones estén categorizadas al detalle [S 07:23]. — Explícito

**Qué falta saber**
- Con qué frecuencia aparecen proyectos así y cuánto tiempo lleva.

## T12 — Alerta de cambio de estado de facturas

**Qué sabemos**
- El informe de ventas ya está automatizado. Daniel propuso un aviso cuando cambie el estado de una factura o haya que enviar una [S 17:27–18:28]. — Explícito

**Lo que dicen los archivos de Daniel** (2026-12-11)
- El resumen semanal de ventas compara el PDF de la Finance DB con la foto anterior guardada [Sales L36–L48]. Es la base sobre la que se armaría la alerta: PR-09 en el [mapa de procesos](mapa-de-procesos.md) y T16 candidata. — Explícito; que T12 se apoye en él, Inferido

**Qué falta saber**
- Dónde vive el estado de las facturas y quién debe recibir el aviso.

## Candidatas que aparecen en los archivos de Daniel (por confirmar)

Las propone el [mapa de procesos](mapa-de-procesos.md), sección 7, el 2026-12-11. Entran en la fase 1 solo si Miki las incluye ([P-39](../01-contexto/preguntas-abiertas.md)); la prioridad sigue la decisión D2 de priorizar con todas las tareas listadas [33:06].

| ID | Tarea | Proceso del mapa | Por qué es una tarea aparte | Fuente |
|---|---|---|---|---|
| T13 | Comparación con la categorización del LLM de TI | PR-03 | Tiene otro cliente (TI), otra salida y otro disparador. Hay que saber qué es ese LLM y si sigue haciendo falta ([P-36](../01-contexto/preguntas-abiertas.md)) | [LLC L228], [LLC L263] |
| T14 | Registro de seguros | PR-05 | No usa movimientos bancarios: responde preguntas sobre las pólizas y prepara las renovaciones | [LLC L325], [LLC L335] |
| T15 | Libro mayor de 36PP | PR-08 | Otra fuente, el libro mayor, y otras reglas | [36PP L131–L141] |
| T16 | Resumen semanal de ventas | PR-09 | Ya existe y está automatizado; T12 se apoyaría en él | [Sales L36–L46], [S 17:27–18:01] |

**Variantes de T4.** La categorización de Droneview (PR-06) y la de 36PP (PR-07) siguen el mismo modelo que T4, con otra entidad y otras reglas. Se propone registrarlas dentro de T4, con un anexo por entidad en su expediente [DV L10], [LLC L65], [36PP L72]. — Por confirmar
