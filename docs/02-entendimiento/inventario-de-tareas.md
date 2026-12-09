# Inventario de tareas

**Estado:** borrador. Lo debe validar Daniel después de la sesión de observación.
**Fuente principal:** [reunión de arranque del 2026-12-09](../01-contexto/2026-12-09-reunion-arranque.md)

Tareas de Daniel que se mencionaron como candidatas a automatizar, más las tareas en que se pidió el apoyo de Natalia. Todas están en la **fase 1 (entendimiento)** de la [metodología](../00-metodologia.md).

Lo que hay aquí sale solo de la reunión. La sesión de observación confirmará, corregirá o completará cada ficha, y puede aparecer alguna tarea que no está en esta lista.

## Resumen

| ID | Tarea | Frecuencia | Prioridad tentativa | Cruce con el equipo técnico | Fase |
|----|-------|-----------|---------------------|-----------------------------|------|
| T1 | Informe de inventario | semanal (lunes) | Alta | Sí: conexión del inventario al ERP | 1 |
| T2 | Informe de flujo de caja | semanal (martes) y pedidos puntuales | Alta | Bajo | 1 |
| T3 | Plan de negocio | anual | Media (comparte lógicas con T2) | Bajo | 1 |
| T4 | Registro manual de movimientos bancarios en Excel | por confirmar | Por definir (depende de [P-04](../01-contexto/preguntas-abiertas.md)) | Alto: módulo de gastos | 1 |
| T5 | Revisión de gastos y detección de anomalías | diaria | Media (depende de P-04 y P-13) | Alto: agentes del módulo de gastos | 1 |
| T6 | Verificación de millas y puntos | por confirmar | Media | Medio: usa datos del módulo de gastos y el MCP | 1 |
| T7 | Recuperación de facturas y recibos | por confirmar | Media-alta | Medio: MCP y conexión con plataformas | 1 |
| T8 | Apoyo a la migración de gastos históricos | una vez | Por definir (la lleva Fabián) | La lleva el equipo técnico | 1 |

La prioridad es **tentativa**: sale solo de lo dicho en la reunión. La definitiva se fija con los [criterios de priorización](../03-restricciones-y-riesgos/restricciones-y-criterios.md), después de medir la línea base y validarla con Miki.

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

**Qué falta saber**
- Fuentes de datos y dónde están las lógicas (P-10).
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

**Qué falta saber**
- Frecuencia, qué cuentas, cómo decide la categoría y el PO, y tiempo que lleva.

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
- Hay que separar los puntos de la empresa de los personales de Alejandro y otras personas [48:08]. — Explícito
- Se empieza solo con el programa de Inflight LLC; los personales, después del módulo de gastos personal [51:19]. — Explícito
- Fabián propuso consultarlo desde un asistente de IA a través del MCP de la plataforma [46:37]. — Explícito

**Qué falta saber**
- Cómo lo verifica hoy, con qué frecuencia y cuánto tiempo le lleva.
- Quién tiene las credenciales de los programas (información sensible).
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
