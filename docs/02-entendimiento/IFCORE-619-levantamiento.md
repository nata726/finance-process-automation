---
tipo: levantamiento
estado: borrador
fecha: 2026-12-10
tarea: IFCORE-619
vigencia: vigente
---

# IFCORE-619 — Levantamiento

> **Vigencia (2026-12-23).** Sigue valiendo para los criterios del ticket. Se centra en T4, T6 y T9 y deja fuera T10; hoy manda el [orden del correo del Gerente](../00-inicio.md), que empieza por T10, con T4 en pausa y T9 sin puesto. Falta que Miki y Fabián actualicen el alcance ([P-39](../01-contexto/preguntas-abiertas.md)).

**Estado:** borrador · **Fecha:** 2026-12-10 · **Actualizado:** 2026-12-11, con los archivos de Daniel

Seguimiento de los criterios de aceptación de [IFCORE-619](https://inflightllc-team.atlassian.net/browse/IFCORE-619), dentro de la épica [IFCORE-618](https://inflightllc-team.atlassian.net/browse/IFCORE-618). El ticket corresponde a la **fase 1 (entendimiento)** de la [metodología](../00-metodologia.md).

**Fuentes:**

- **[R mm:ss]:** [reunión de arranque](../01-contexto/2026-12-09-reunion-arranque.md) del 2026-12-09.
- **[S mm:ss]:** [sesión de observación](sesiones/2026-12-09-observacion.md) del 2026-12-09.
- **Jira:** el ticket, creado por Fabián el 2026-12-10.
- **[LLC Lnn], [DV Lnn], [36PP Lnn], [Sales Lnn]:** línea de uno de los cuatro archivos MD que envió Daniel (AS-1), recibidos el 2026-12-11. No se versionan; sus huellas están en la [bitácora](../00-bitacora.md) y las siglas, en el [mapa de procesos](mapa-de-procesos.md).

**Documentos de la ingeniería de procesos** (borrador, los valida Daniel): el [mapa de procesos de Finanzas](mapa-de-procesos.md) y los expedientes de [T4](../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) (con su [modelo](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md)), [T6](../procesos/4-puntos-de-fidelidad/1-entendimiento.md) y [T9](../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md).

## Qué pide el ticket

- **Proceso:** hoy Daniel actualiza a mano los gastos en el módulo de finanzas y en los Excel de Finanzas. Carga archivos («vuelos y retornos de dinero») en su asistente de IA, que aplica reglas de negocio guardadas en su contexto. — Explícito (Jira)
- **Objetivo final:** un flujo agéntico que haga lo mismo sin pasos manuales. — Explícito (Jira)
- **Criterio 1:** quedan documentados:
  - las instrucciones y reglas de negocio de ese contexto;
  - los archivos que carga, con su origen y formato;
  - los Excel que actualiza, con su estructura, columnas y fórmulas;
  - cada paso manual.
- **Criterio 2:** Finanzas revisa las reglas y las valida como fuente de verdad del asistente. Quedan versionadas, no solo en un chat.

## Qué cubre el ticket, según lo observado

Lectura propuesta. La fila de los «retornos de dinero» ya está confirmada; el resto lo confirman Daniel y Fabián ([P-25](../01-contexto/preguntas-abiertas.md)).

| Expresión del ticket | Lo que se observó | Tarea del [inventario](inventario-de-tareas.md) | Etiqueta |
|---|---|---|---|
| Archivos que carga y actualización de los Excel | CSV de los bancos que un proyecto del asistente agrega y categoriza en el Excel financiero [S 09:49–15:37]. Los archivos de Daniel lo describen en detalle [LLC L109–L118] | T4 | Inferido |
| «Vuelos» | Revisión de las reservas de Expedia y de los puntos en las aerolíneas [S 25:58–44:35]. Los archivos de Daniel no traen esta tarea ([P-35](../01-contexto/preguntas-abiertas.md)) | T6 | Inferido |
| «Retornos de dinero» | Vuelos cancelados que deben reembolsarse; se concilia el cargo con el abono [S 45:01–47:31] | T9 (nueva) | Explícito: lo dijo Daniel en la sesión, según recuerda Natalia (2026-12-10) |
| «Módulo de finanzas» | Daniel quiere categorizar y revisar dentro del ERP, y exportar de ahí al Excel [S 14:29–15:37] | T4 | Por confirmar ([P-29](../01-contexto/preguntas-abiertas.md)) |

**Fuera del ticket**, salvo que se decida lo contrario: el informe de transacciones sin recibo (T10), la asignación de PO y el reembolso de viajes (T11) y la alerta de facturas (T12). Se vieron en la misma sesión y quedan en el inventario.

**Lo que agregan los archivos de Daniel (2026-12-11):** describen nueve procesos, de tres entidades: Inflight LLC, Droneview y 36PP. T4 aparece en las tres [LLC L109], [DV L1–L10], [36PP L1–L4]. El levantamiento se centra en T4 de Inflight LLC; las variantes de las otras dos entidades y las cuatro tareas candidatas que propone el [mapa de procesos](mapa-de-procesos.md) (sección 7) quedan para que las decida Miki ([P-39](../01-contexto/preguntas-abiertas.md)).

## Criterio 1: qué está documentado y qué falta

| Elemento | Lo que ya se sabe | Fuente | Lo que falta |
|---|---|---|---|
| **Reglas de negocio del contexto del asistente** | Once reglas candidatas de la sesión (RC-1 a RC-11). Con los archivos de Daniel, las de T4 quedan precisadas o corregidas y aparecen cuatro nuevas (RC-12 a RC-15); el primer borrador de las tablas de decisión está en el [modelo de T4](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), sección 3. Las reglas que mandan en T4 ya no están en el MD: están en el archivo de reglas de una *skill* [LLC L60–L68] | [Sesión](sesiones/2026-12-09-observacion.md); archivos de Daniel | **El archivo de reglas `rules/inflight.json`, el motor, `ds_vendors.json` y la guía de categorización**, para confirmar las tablas ([P-34](../01-contexto/preguntas-abiertas.md)). **T6 y T9:** sin material escrito ([P-35](../01-contexto/preguntas-abiertas.md)) |
| **Reglas del módulo de gastos que el agente deberá respetar** | Ver la sección siguiente | Reunión | Confirmar con Fabián cuáles ya aplica el propio módulo (P-04) |
| **Archivos que carga: origen y formato** | Extractos bancarios en CSV (unos diez) de cuenta corriente y tarjetas [S 09:49]; reservas de Expedia, que se leen en la web y no se cargan como archivo [S 28:44]; correos y notificaciones de cancelación [S 46:10–46:56]. En Inflight LLC: dos cuentas de Chase, una tarjeta y una cuenta corriente, en CSV acumulados desde el inicio del mes, que se renombran con «Processed -» al usarlos [LLC L109], [LLC L115], [LLC L117]. Columnas: [modelo de T4](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), sección 2 | Sesión; archivos de Daniel | Los CSV reales del último periodo, que se guardan solo en `fuentes/`; de qué entidades eran los unos diez CSV de la sesión; las cuentas de Colombia ([P-26](../01-contexto/preguntas-abiertas.md)) |
| **Excel que actualiza: estructura, columnas y fórmulas** | Dos pestañas, cuenta corriente y tarjetas [S 11:55]. Columnas del CSV del banco más categoría y subcategoría; en 2026 se añadieron comercio, país y PO [R 31:34]. Las pestañas alimentan, con fórmulas, las pérdidas y ganancias, el panel, la previsión de caja y el informe [S 15:06–15:28]. **Son dos libros:** el asistente escribe en un archivo de trabajo, copia del libro maestro [LLC L74], [LLC L116], y Daniel copia después los datos al libro maestro [LLC L309], cuyo P&L y flujo de caja leen columnas y textos exactos [LLC L469], [LLC L498]. Columnas de las pestañas CC y ChK y lo que no se puede romper: [modelo de T4](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), sección 2, y [entendimiento de T4](../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md), sección 8 | Sesión, reunión y archivos de Daniel | El Excel actual, con sus datos, para confirmar columnas y fórmulas; se guarda solo en `fuentes/` y aquí se documenta únicamente su estructura ([P-27](../01-contexto/preguntas-abiertas.md)). Cómo se hace la copia al libro maestro ([P-38](../01-contexto/preguntas-abiertas.md)) |
| **Cada paso manual** | Pasos de T4, T6 y T9, con sus controles y excepciones. T4 de Inflight LLC, trazado en 38 pasos con su fuente, y sus pasos manuales ([entendimiento de T4](../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md), secciones 6 y 7). T6 y T9, con lo observado ([T6](../procesos/4-puntos-de-fidelidad/1-entendimiento.md), [T9](../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md)) | [Sesión](sesiones/2026-12-09-observacion.md); archivos de Daniel | Frecuencia de cada tarea; tiempos (línea base); el material de T6 y T9; los pasos en el ERP, que no se vieron en la sesión (por ejemplo, reportar gastos en nombre de otras personas [R 34:44]) |

## Cuentas y accesos que usa el proceso

Desde qué cuenta se extrae cada dato y quién la usa. La vista gráfica, el orden para revisar las cuentas y el tratamiento del inicio de sesión están en el [mapa de flujos y accesos](IFCORE-619-mapa-de-flujos-y-accesos.md). Cada cuenta tiene su nota en la carpeta `cuentas/`, enlazada desde la tabla de la sección 3 del mapa, y los agentes que las usarían están en la [propuesta agéntica](../archivo/04-propuesta-agentica/propuesta-agentica.md), que es una hipótesis. Se documenta **sin contraseñas ni códigos**; el inventario completo lo entrega Daniel ([P-28](../01-contexto/preguntas-abiertas.md), [RG-06](../03-restricciones-y-riesgos/riesgos-iniciales.md)).

| Sistema | Tarea | Para qué | Cuenta de la empresa o personal | Quién inicia sesión y cómo | Código de verificación | Fuente | Estado |
|---|---|---|---|---|---|---|---|
| Bancos (cuenta corriente y tarjetas) | T4 | Descargar los extractos en CSV | De la empresa | Daniel; método por confirmar | Por confirmar | [S 09:49], [LLC L109] | Inflight LLC: Chase, una tarjeta y una cuenta corriente. Por confirmar el método y las cuentas de Colombia (P-26) |
| Excel financiero | T4 | Destino de las transacciones categorizadas; alimenta los informes | De la empresa | Daniel; el asistente escribe en el archivo de trabajo | — | [S 11:55–15:28], [LLC L32], [LLC L74], [LLC L116] | Dos libros en el Drive compartido: el archivo de trabajo y el libro maestro |
| ERP (módulo de gastos) | T10 | El Excel se conecta para listar transacciones sin recibo | De la empresa | Con el navegador, la sesión de Daniel y una interfaz de solo lectura | Por confirmar | [S 03:50], [LLC L244] | Falta una vía autorizada para leerlo (P-05) |
| Expedia | T6, T9 | Reservas, viajeros, cancelaciones | Por confirmar | Daniel inicia la sesión en su navegador y el asistente la usa | Por confirmar | [S 27:15–28:27] | Por confirmar |
| American Airlines, cuenta empresarial | T6 | Comprobar puntos | De la empresa | Daniel, como administrador | Por confirmar | [S 38:16] | Por confirmar |
| Cuentas personales de aerolíneas (el socio y otros) | T6 | Comprobar puntos | Personal | Cada titular | A veces hace falta la autorización del titular [S 38:32]; el código que siempre llega al correo de una persona se dijo de la cuenta empresarial de American Airlines [S 31:01–31:26] | [S 38:16–38:32], [S 42:11–43:23] | Por confirmar el acceso |
| Otras aerolíneas (Iberia y otras) | T6 | Comprobar puntos | Por confirmar | Daniel, a mano | Por confirmar | [S 53:58–54:17] | Por confirmar |
| Correo (avisos de cancelación y notificaciones de Expedia) | T9 | Detectar cancelaciones | Por confirmar | Por confirmar | — | [S 46:10–46:56] | Requiere autorización (P-11) |
| Proveedor de nómina | T4 | Desglose de los cargos | De la empresa | En gestión un acceso para crear una API | Por confirmar | [S 21:28–23:37] | Por confirmar |

## Contexto del asistente de Daniel (para la ingeniería inversa)

Después de la sesión se anotó que Daniel trabaja con un proyecto del asistente por tarea, cada uno con un «blueprint» general y un archivo MD por tarea [S 08:45–09:49]. Se comprometió a enviar los MD y los blueprints (AS-1) [S 50:29–51:07].

**Lo que muestran los archivos (recibidos el 2026-12-11; decisión 1 de la revisión, aprobada por Natalia):**

- **Un blueprint por espacio de trabajo o por entidad,** no un proyecto por tarea. Cada blueprint tiene una sección o una guía por tarea [LLC L3–L7], [36PP L1–L4], [DV L1–L10], [Sales L11–L18]. — Explícito
- **Una conversación del asistente por tarea,** que edita solo su propia sección del blueprint [LLC L5], [LLC L224], [LLC L407]. — Explícito
- **Las reglas de T4 de Inflight están fuera del blueprint:** desde el 2026-12-11 son una *skill* con un motor común y un archivo de reglas por entidad; si el blueprint y ese archivo no coinciden, manda el archivo [LLC L60–L68]. — Explícito
- **Documentos vivos:** cada ejecución añade reglas nuevas, errores y cómo se corrigieron [LLC L5], [36PP L3–L4], [Sales L7]. — Explícito

El detalle está en el [mapa de procesos](mapa-de-procesos.md), sección 1.

**Qué se recibió y qué falta** de lo que hace falta para reconstruir el proceso:

| # | Qué hace falta | Estado (2026-12-11) |
|---|---|---|
| 1 | Las instrucciones del proyecto | Falta |
| 2 | Los archivos de conocimiento: el blueprint y los MD de cada tarea | Recibidos: cuatro blueprints. Faltan los archivos que citan y no llegaron: la carpeta del motor con `rules/inflight.json`, `ds_vendors.json`, la guía de categorización y los que acompañan a 36PP y a ventas ([P-34](../01-contexto/preguntas-abiertas.md)) |
| 3 | Las herramientas activadas: navegador, cuentas de Google, carpetas del equipo | En parte: los blueprints mencionan el Drive compartido y el navegador para el ERP [LLC L32], [LLC L244] |
| 4 | Las carpetas y los archivos que lee y escribe | En parte: la carpeta del Drive y sus subcarpetas [LLC L32], [LLC L38] |
| 5 | Si es posible, la grabación de una ejecución normal | Falta |
| 6 | El producto y el plan que usa ([P-03](../01-contexto/preguntas-abiertas.md)) | Falta |
| 7 | La estructura de carpetas y qué archivos generados alimentan a otros flujos o informes. Según Fabián, los flujos con MD dependen de archivos que se generan en una carpeta, y hay procesos encadenados: un informe se arma con otros informes ya generados (conversación con Fabián, 2026-12-10). — Explícito | Respuesta propuesta en el [mapa de procesos](mapa-de-procesos.md), sección 4 (E-13) |
| 8 | El material de T6 y T9 | Falta: ningún archivo trae esas tareas ([P-35](../01-contexto/preguntas-abiertas.md)) |

Al recibirlo:

1. Se guarda en `fuentes/` con su huella y no se modifica. Puede contener datos de la empresa: no va al repositorio ni a servicios externos. — Hecho con los cuatro blueprints (2026-12-11).
2. Cada instrucción se cruza con los pasos y las reglas observados (RC-1 a RC-11). — Hecho para T4: [modelo de T4](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), sección 3.5.
3. Se separa lo que decide el asistente de lo que decide Daniel; es la base del modelo de control. — Hecho para T4: modelo, sección 4.
4. Se traza el recorrido de los datos: cuenta de origen → transformación → Excel. — Hecho para T4: modelo, sección 2.4.
5. Cada diferencia se convierte en una duda. — Las de T4 son D-T4-01 a D-T4-22, en el [entendimiento de T4](../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md), sección 11.

## Reglas del módulo de gastos mencionadas en la reunión

Quedaron fuera del alcance el 2026-12-09. Entran ahora, porque el ticket pide actualizar gastos en ese módulo.

| Regla | Fuente | Etiqueta |
|---|---|---|
| «Pagado por» es el titular de la tarjeta, aunque la usara otra persona; «reportado por» es quien presenta el gasto | [R 34:20–34:44] | Explícito |
| Se rechazan los recibos sin importe visible o sin datos de cuenta | [R 29:30] | Explícito |
| En los gastos de transporte se piden el origen y el destino; si no se dan, se rechaza el recibo | [R 39:37] | Explícito |
| Si se usa un PO de socios para un gasto que no es habitual, el agente pide una explicación | [R 35:06] | Explícito |
| Un gasto se puede repartir entre varias personas; las iniciales escritas en el recibo indican quiénes | [R 35:06], [R 36:30] | Explícito |
| Si un gasto no encaja en ninguna categoría habitual, el agente pregunta si es personal; Finanzas debe poder ver y editar esa marca | [R 08:42–10:53] | Explícito |
| La hora de referencia es la de Miami mientras se aclara la de Plaid | [R 14:06–15:11] | Explícito |
| El comercio del recibo y la entidad fiscal del banco pueden no coincidir; se concilia por categoría, cuenta, fecha e importe, y en los dudosos se comprueba la dirección | [R 18:17–24:45] | Explícito |
| Los pagos de proveedores que el sistema toma como reembolsos podrían ser ingresos; está por definir | [R 56:36–57:06] | Por confirmar. **No confundir con los «retornos de dinero» del ticket** |

## Criterio 2: cómo se valida

1. Con los archivos MD de Daniel y lo observado, se arma el **modelo de reglas** de cada tarea: tablas de decisión con su política de resolución y una regla por defecto «sin clasificar → revisión manual» ([metodología](../00-metodologia.md)). El primer borrador de T4 está en su [modelo](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), sección 3; se confirma contra `rules/inflight.json` cuando llegue ([P-34](../01-contexto/preguntas-abiertas.md)).
2. Las reglas se versionan en este repositorio. Es lo que pide el ticket: no solo en un chat.
3. **Reunión de validación con Finanzas** (Daniel y Miki), antes del cierre del sprint el 2026-12-18:
   - se recorren 3 a 5 casos reales recientes, al menos uno excepcional;
   - se pregunta en cada regla si hay otra opción;
   - la versión aprobada y quién la aprobó se registran en la [bitácora](../00-bitacora.md).
4. La aprobación de Daniel en el PR que cierra la validación es obligatoria ([CONTRIBUTING.md](../../CONTRIBUTING.md)).

## Espacio para mejorar el entendimiento

Sección viva. Se actualiza cada vez que llega una fuente nueva (archivos MD, Excel, CSV, una grabación o una reunión) y antes de modelar.

### Dudas abiertas

| # | Duda | Tarea | Se resuelve con | Estado |
|---|---|---|---|---|
| E-1 | Cómo decide la categoría cuando el historial no alcanza (comercio nuevo o descripción ambigua) | T4 | Daniel, con ejemplos | En parte (2026-12-11): según el MD, una cascada de historial, palabras clave y categoría del banco; lo que no tiene base se marca para revisión [LLC L137]. Falta confirmarla contra el archivo de reglas (D-T4-03, D-T4-15) |
| E-2 | Qué significa cada marca de color, quién la cambia y cuándo una transacción queda revisada | T4 | Archivos MD y Daniel | En parte (2026-12-11): el naranja, el amarillo y el azul de T4, y el rosa de la conciliación con el ERP, están en el [modelo de T4](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), sección 3.3 [LLC L82–L86], [LLC L133], [LLC L249–L253]. Siguen abiertos el magenta, el morado y qué cuenta como «revisado» (D-T4-07, D-T4-17) |
| E-3 | Si las categorías y subcategorías son una lista cerrada, y cuál es | T4 | Excel | Abierta: hace falta el archivo de reglas o el Excel |
| E-4 | Si las marcas de color son una columna o solo formato | T4 | Excel | En parte (2026-12-11): según el MD, el estado vive en el relleno de las celdas [LLC L82], [LLC L84–L86]. Que no haya una columna de estado se confirma con el Excel |
| E-5 | Qué fórmulas dependen de cada pestaña y qué no se puede romper | T4 | Excel | En parte (2026-12-11): el P&L y el flujo de caja del libro maestro leen columnas y textos exactos con SUMIFS [LLC L469], [LLC L498]; ver el [entendimiento de T4](../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md), sección 8. Se confirma con el Excel |
| E-6 | Si la fecha de contabilización y la de la transacción difieren, y cómo se tratan los movimientos pendientes o repetidos entre extractos | T4 | CSV | En parte (2026-12-11): los CSV son acumulados; el corte va por fecha de contabilización y por firma, y se omiten el día en curso y los pendientes [LLC L80], [LLC L115]. Siguen abiertos los duplicados legítimos y las filas anteriores al corte (D-T4-02, D-T4-14) |
| E-7 | Cómo se tratan la nómina, las transferencias entre cuentas propias, los cargos en otra moneda, los gastos personales y los reembolsos | T4 | Daniel | En parte (2026-12-11): la nómina está en el MD, con una diferencia frente a la sesión (D-T4-21) [LLC L143]. Otra moneda, gastos personales y devoluciones no tienen regla en el MD de Inflight (D-T4-04 a D-T4-06) |
| E-8 | Qué dispara cada tarea y con qué frecuencia | T4, T6, T9 | Daniel | En parte (2026-12-11): T4 se lanza cuando Daniel deja CSV nuevos y lo pide; las fuentes no coinciden en la frecuencia (D-T4-12) [LLC L109], [LLC L118]. T6 y T9, sin material |
| E-9 | Qué cuentas de puntos existen y qué se hace si un vuelo no generó puntos | T6 | Daniel (P-08, P-28) | Abierta; dudas detalladas en el [expediente de T6](../procesos/4-puntos-de-fidelidad/1-entendimiento.md) |
| E-10 | Dónde se ve el abono de un reembolso, cuánto tarda y si a veces llega como crédito y no como dinero | T9 | Daniel e investigación | Abierta; dudas detalladas en el [expediente de T9](../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) |
| E-11 | Alcance del ticket y destino del resultado: Excel, ERP o ambos | Todas | P-25, P-29, P-39 | Abierta |
| E-12 | Qué decide el asistente y qué decide Daniel en cada paso | T4, T6 | Archivos MD y grabación | T4: borrador en el [modelo de T4](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), secciones 4.1 y 4.2, que valida Daniel. T6: abierta |
| E-13 | Mapa de dependencias: qué archivos y carpetas genera cada flujo, cuáles consume y qué informes se arman con otros informes | T4 y los informes que dependen del Excel | Archivos MD, carpetas de Daniel; Fabián ofreció ayuda | Respuesta propuesta (2026-12-11) en el [mapa de procesos](mapa-de-procesos.md), sección 4. La validan Daniel y Fabián |
| E-14 | Qué partes del proceso deben quedar dentro del ERP y cuáles pueden ejecutarse en local; si hace falta una base de datos o basta con el agente | Todas | Fabián; es una decisión de diseño (fase 3), relacionada con P-29 | Respondida en parte (Slack con Fabián, 2026-12-14): lo local corre en el escritorio con Python y SQLite, sin desplegar; lo que depende del ERP irá por el MCP. Falta en qué equipo corre y quién lo opera |

### Registro de aprendizajes

Una fila por cada fuente nueva.

| Fecha | Fuente | Qué confirmó | Qué cambió o contradijo | Qué abrió |
|---|---|---|---|---|
| 2026-12-09 | [Sesión de observación](sesiones/2026-12-09-observacion.md) | Los pasos de T4 y T6; las reglas candidatas RC-1 a RC-11 | Lo que el ticket llama «retornos de dinero» parece corresponder a T9, los reembolsos de vuelos cancelados | E-1 a E-12 |
| 2026-12-10 | Natalia, sobre la sesión del 2026-12-09 | Que los «retornos de dinero» son los reembolsos de vuelos cancelados (T9): lo dijo Daniel | La fila del ticket pasa de Inferido a Explícito; ya no hace falta preguntarlo | — |
| 2026-12-10 | Conversación con Fabián (Slack, 12:39–12:44) | Que Daniel trabaja con flujos basados en MD; el ticket IFCORE-619 | Los flujos no son independientes: dependen de archivos generados en una carpeta, y algunos informes se arman con otros informes | E-13, E-14 |
| 2026-12-11 | Reunión de Natalia con Fabián | — | Fabián pide una ingeniería detallada de los procesos, lo antes posible. Se responde con el [mapa de procesos](mapa-de-procesos.md) y los expedientes de T4, T6 y T9 | — |
| 2026-12-11 | Los cuatro archivos MD de Daniel (AS-1) | Los pasos de T4 y las reglas RC-1 a RC-7, que quedan precisadas o corregidas; que los informes se encadenan (E-13) | Un blueprint por espacio de trabajo, no un proyecto por tarea. Las reglas que mandan en T4 están en un archivo de reglas que no llegó. T4 existe en tres entidades. Aparecen nueve procesos y cuatro tareas candidatas. RC-8 a RC-11 no aparecen: son de T6, T9 y T11 | D-T4-01 a D-T4-22; P-34 a P-39 |
| 2026-12-14 | Conversación con Fabián (Slack, 13:52–13:58) | Que lo local no necesita despliegue; que el ERP tiene los flujos de gastos, ingresos e inventario | Lo que Daniel hace en Excel no está en el ERP. Los cargos de la tarjeta, las millas y el inventario faltan por exponer en el MCP | — |

### Preparación de la reunión de validación

Sigue la [guía de observación](guia-observacion-daniel.md), aplicada a T4:

- **Casos:** 3 a 5 transacciones reales recientes, al menos una excepcional. Para T4 se proponen cinco (decisión 5 de la revisión de los archivos): un comercio con historial, un comercio nuevo, un cargo de Apple, la cuota del préstamo de Intuit y uno excepcional, como otra moneda o una devolución.
- **Preguntas:** las de T4 están listas en su [modelo](../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), sección 7 (P-T4-01 a P-T4-22).
- **Periodo reservado:** un mes que no se use para escribir las reglas, para comprobarlas después.
- **Acierto:** categoría y subcategoría exactas. El umbral lo fija Miki ([P-19](../01-contexto/preguntas-abiertas.md)).
- **En cada regla:** «¿hay otra opción?». **En cada paso:** «¿qué pasa si el dato falta, llega tarde o está mal?».

### Plan hasta el cierre del sprint (2026-12-18)

La entrega es hasta el viernes 2026-12-18, fin del sprint, adelantando lo más posible (lo informó Natalia el 2026-12-11). Lo que pide el ticket para esa fecha es el levantamiento (criterio 1) y su validación con Finanzas (criterio 2). La propuesta agéntica se presenta como hipótesis. El plan es una propuesta y depende de que llegue el material de Daniel.

**Ajuste del 2026-12-11:** los blueprints llegaron antes de lo previsto y Fabián pidió la ingeniería detallada de los procesos. El mapa de procesos y los expedientes de T4, T6 y T9 ya están en borrador, así que el plan se adelanta.

| Día | Qué se hace | Criterio | Depende de |
|---|---|---|---|
| Vie 11 | **Hecho:** blueprints guardados en `fuentes/` con su huella; revisión punto por punto; mapa de procesos y expedientes de T4, T6 y T9 en borrador. **Pendiente:** enviar el mensaje a Daniel con lo que falta y, si sigue pendiente después de la reunión con Fabián, el de Fabián | 1 | Natalia |
| Lun 14 | Revisión de Natalia del mapa y de los expedientes. Presentar el mapa a Fabián. Recibir el archivo de reglas, el Excel y los CSV, y confirmar contra ellos las tablas de decisión de T4 | 1 | Daniel ([P-34](../01-contexto/preguntas-abiertas.md), [P-26](../01-contexto/preguntas-abiertas.md), [P-27](../01-contexto/preguntas-abiertas.md)), Fabián |
| Mar 15 | Sesión corta de T6 y T9 con Daniel, si no hay material escrito. Completar sus expedientes | 1 | Daniel ([P-35](../01-contexto/preguntas-abiertas.md)) |
| Mié 16 | Incorporar las respuestas de Fabián (exportación, MCP, servidor y secretos). Preparar la validación con los cinco casos de T4 y las preguntas P-T4 | 2 | Fabián ([P-29](../01-contexto/preguntas-abiertas.md)), Daniel |
| Jue 17 | Reunión de validación con Finanzas; anotar en la bitácora lo validado y lo corregido | 2 | Daniel, Miki |
| Vie 18 | Cerrar el levantamiento, actualizar el ticket, dejar los PR listos para revisión y presentar la propuesta agéntica como hipótesis | 1 y 2 | Revisores ([P-23](../01-contexto/preguntas-abiertas.md)) |

**Si el archivo de reglas no llega antes de la validación:** se valida con los blueprints y lo observado, y la confirmación contra el archivo de reglas queda como incidencia abierta, aceptada por escrito, como permite la [metodología](../00-metodologia.md) para cerrar la fase 1. **Si no hay material ni sesión de T6 y T9:** se validan con lo observado en la sesión del 2026-12-09.

## Lo que hay que pedir

| Qué | A quién | Para qué |
|---|---|---|
| De cada proyecto de su asistente: instrucciones, archivos MD y «blueprints», herramientas activadas, carpetas que lee y escribe y, si se puede, la grabación de una ejecución. **Recibidos los blueprints (2026-12-11);** falta el resto (ver «Contexto del asistente de Daniel») | Daniel | Reglas del criterio 1; ingeniería inversa |
| La carpeta del motor de categorización con `rules/inflight.json`, `ds_vendors.json`, la guía de categorización de Inflight, el X-Ray y la evidencia de la prueba de equivalencia | Daniel | Las reglas que mandan en T4 ([P-34](../01-contexto/preguntas-abiertas.md)) |
| El material de T6 y T9 o, si no está escrito, una sesión corta solo de esas dos tareas | Daniel | T6 y T9 no aparecen en los blueprints ([P-35](../01-contexto/preguntas-abiertas.md)) |
| Acceso de Natalia al módulo de gastos (usuario de solo lectura) y al MCP, donde ya llegan las transacciones de Inflight LLC por Plaid [R 40:24], [R 01:00:40] | Fabián | Es el bloqueo principal del MVP ([P-05](../01-contexto/preguntas-abiertas.md)) |
| Los correos diarios de Miki con las tareas [R 01:01:00] | Daniel | Ver qué le piden a Daniel y con qué frecuencia |
| Las hojas de gastos de 2025 y 2026 [R 32:15] | Daniel | Historial para las reglas y para los casos de validación |
| El Excel financiero actual, **con sus datos**, por un canal privado | Daniel | Estructura del Excel y casos reales para validar |
| Los CSV de los bancos del último periodo, por el mismo canal, indicando de qué cuenta sale cada uno | Daniel | Formato de los archivos y casos reales |
| Inventario de las cuentas que usa, sin contraseñas (tabla «Cuentas y accesos») | Daniel | Saber desde dónde se extrae cada dato |
| Con qué herramienta y plan usa su asistente | Daniel | [P-03](../01-contexto/preguntas-abiertas.md) |
| Si el módulo de gastos podrá exportar las transacciones categorizadas, y qué puede escribir un agente en él | Fabián | [P-29](../01-contexto/preguntas-abiertas.md); evitar duplicar el trabajo del equipo técnico ([P-04](../01-contexto/preguntas-abiertas.md)) |
| Consentimiento por escrito de la grabación | Daniel | [Guía](guia-observacion-daniel.md) |

La lista completa de lo que falta de cada proceso, por persona (Daniel, Fabián y Miki), está en el [mapa de procesos](mapa-de-procesos.md), sección 6.

**Datos reales:** se comparten solo con Natalia por un canal privado, se guardan solo en `fuentes/` y no van al repositorio ni a servicios externos ([P-03](../01-contexto/preguntas-abiertas.md)). En la documentación queda la estructura, nunca una cifra.

**Nunca se piden** contraseñas ni códigos de acceso ([RG-06](../03-restricciones-y-riesgos/riesgos-iniciales.md)).
