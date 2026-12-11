# IFCORE-619 — Levantamiento

**Estado:** borrador · **Fecha:** 2026-12-10

Seguimiento de los criterios de aceptación de [IFCORE-619](https://inflightllc-team.atlassian.net/browse/IFCORE-619), dentro de la épica [IFCORE-618](https://inflightllc-team.atlassian.net/browse/IFCORE-618). El ticket corresponde a la **fase 1 (entendimiento)** de la [metodología](../00-metodologia.md).

**Fuentes:**

- **[R mm:ss]:** [reunión de arranque](../01-contexto/2026-12-09-reunion-arranque.md) del 2026-12-09.
- **[S mm:ss]:** [sesión de observación](sesiones/2026-12-09-observacion.md) del 2026-12-09.
- **Jira:** el ticket, creado por Fabián el 2026-12-10.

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
| Archivos que carga y actualización de los Excel | CSV de los bancos que un proyecto del asistente agrega y categoriza en el Excel financiero [S 09:49–15:37] | T4 | Inferido |
| «Vuelos» | Revisión de las reservas de Expedia y de los puntos en las aerolíneas [S 25:58–44:35] | T6 | Inferido |
| «Retornos de dinero» | Vuelos cancelados que deben reembolsarse; se concilia el cargo con el abono [S 45:01–47:31] | T9 (nueva) | Explícito: lo dijo Daniel en la sesión, según recuerda Natalia (2026-12-10) |
| «Módulo de finanzas» | Daniel quiere categorizar y revisar dentro del ERP, y exportar de ahí al Excel [S 14:29–15:37] | T4 | Por confirmar ([P-29](../01-contexto/preguntas-abiertas.md)) |

**Fuera del ticket**, salvo que se decida lo contrario: el informe de transacciones sin recibo (T10), la asignación de PO y el reembolso de viajes (T11) y la alerta de facturas (T12). Se vieron en la misma sesión y quedan en el inventario.

## Criterio 1: qué está documentado y qué falta

| Elemento | Lo que ya se sabe | Fuente | Lo que falta |
|---|---|---|---|
| **Reglas de negocio del contexto del asistente** | Once reglas candidatas (RC-1 a RC-11): procesar solo el CSV nuevo, agregar desde la última fecha, categorizar por historial, marcas de color, desglose de nómina, cuenta de puntos según la tarjeta, abono igual al importe cancelado | [Sesión](sesiones/2026-12-09-observacion.md), «Reglas candidatas» | **Los archivos MD y los «blueprints»** de cada proyecto, que son el contexto real. Daniel ofreció enviarlos [S 50:29]. Al llegar: congelarlos con hash y auditarlos ([metodología](../00-metodologia.md)) |
| **Reglas del módulo de gastos que el agente deberá respetar** | Ver la sección siguiente | Reunión | Confirmar con Fabián cuáles ya aplica el propio módulo (P-04) |
| **Archivos que carga: origen y formato** | Extractos bancarios en CSV (unos diez) de cuenta corriente y tarjetas [S 09:49]; reservas de Expedia, que se leen en la web y no se cargan como archivo [S 28:44]; correos y notificaciones de cancelación [S 46:10–46:56] | Sesión | Qué bancos y cuentas, con qué frecuencia y con qué columnas ([P-26](../01-contexto/preguntas-abiertas.md)); los CSV reales del último periodo, que se guardan solo en `fuentes/` |
| **Excel que actualiza: estructura, columnas y fórmulas** | Dos pestañas, cuenta corriente y tarjetas [S 11:55]. Columnas del CSV del banco más categoría y subcategoría; en 2026 se añadieron comercio, país y PO [R 31:34]. Las pestañas alimentan, con fórmulas, las pérdidas y ganancias, el panel, la previsión de caja y el informe [S 15:06–15:28] | Sesión y reunión | La lista exacta de columnas, el formato de cada una y las fórmulas que dependen de ellas. Se obtienen del Excel actual, con sus datos, que se guarda solo en `fuentes/`; aquí se documenta únicamente su estructura ([P-27](../01-contexto/preguntas-abiertas.md)) |
| **Cada paso manual** | Pasos de T4, T6 y T9, con sus controles y excepciones | [Sesión](sesiones/2026-12-09-observacion.md) | Frecuencia de cada tarea; tiempos (línea base); los pasos en el ERP, que no se vieron en la sesión (por ejemplo, reportar gastos en nombre de otras personas [R 34:44]) |

## Cuentas y accesos que usa el proceso

Desde qué cuenta se extrae cada dato y quién la usa. La vista gráfica, el orden para revisar las cuentas y el tratamiento del inicio de sesión están en el [mapa de flujos y accesos](IFCORE-619-mapa-de-flujos-y-accesos.md). Cada cuenta tiene su nota en la carpeta `cuentas/`, enlazada desde la tabla de la sección 3 del mapa, y los agentes que las usarían están en la [propuesta agéntica](../04-propuesta-agentica/propuesta-agentica.md), que es una hipótesis. Se documenta **sin contraseñas ni códigos**; el inventario completo lo entrega Daniel ([P-28](../01-contexto/preguntas-abiertas.md), [RG-06](../03-restricciones-y-riesgos/riesgos-iniciales.md)).

| Sistema | Tarea | Para qué | Cuenta de la empresa o personal | Quién inicia sesión y cómo | Código de verificación | Fuente | Estado |
|---|---|---|---|---|---|---|---|
| Bancos (cuenta corriente y tarjetas) | T4 | Descargar los extractos en CSV | Por confirmar | Daniel; método por confirmar | Por confirmar | [S 09:49] | Por confirmar qué bancos (P-26) |
| Excel financiero | T4 | Destino de las transacciones categorizadas; alimenta los informes | Por confirmar | Daniel; el asistente lo abre y escribe | — | [S 11:55–15:28] | Por confirmar dónde vive: equipo, Drive u otro |
| ERP (módulo de gastos) | T10 | El Excel se conecta para listar transacciones sin recibo | De la empresa | Por confirmar cómo se conecta | Por confirmar | [S 03:50] | Por confirmar |
| Expedia | T6, T9 | Reservas, viajeros, cancelaciones | Por confirmar | Daniel inicia la sesión en su navegador y el asistente la usa | Por confirmar | [S 27:15–28:27] | Por confirmar |
| American Airlines, cuenta empresarial | T6 | Comprobar puntos | De la empresa | Daniel, como administrador | Por confirmar | [S 38:16] | Por confirmar |
| Cuentas personales de aerolíneas (Alejandro y otros) | T6 | Comprobar puntos | Personal | Cada titular | Llega al correo de cada persona | [S 31:01–31:26], [S 38:32] | Por confirmar el acceso |
| Otras aerolíneas (Iberia y otras) | T6 | Comprobar puntos | Por confirmar | Daniel, a mano | Por confirmar | [S 53:58–54:17] | Por confirmar |
| Correo (avisos de cancelación y notificaciones de Expedia) | T9 | Detectar cancelaciones | Por confirmar | Por confirmar | — | [S 46:10–46:56] | Requiere autorización (P-11) |
| Proveedor de nómina | T4 | Desglose de los cargos | De la empresa | En gestión un acceso para crear una API | Por confirmar | [S 21:28–23:37] | Por confirmar |

## Contexto del asistente de Daniel (para la ingeniería inversa)

Daniel trabaja con un proyecto del asistente por tarea, cada uno con un «blueprint» general y un archivo MD por tarea [S 08:45–09:49]. Se comprometió a enviar los MD y los blueprints (AS-1) [S 50:29–51:07]. Para reconstruir el proceso hace falta, de cada proyecto:

1. Las instrucciones del proyecto.
2. Los archivos de conocimiento: el blueprint y los MD de cada tarea.
3. Las herramientas activadas: navegador, cuentas de Google, carpetas del equipo.
4. Las carpetas y los archivos que lee y escribe.
5. Si es posible, la grabación de una ejecución normal.
6. El producto y el plan que usa ([P-03](../01-contexto/preguntas-abiertas.md)).
7. La estructura de carpetas y qué archivos generados alimentan a otros flujos o informes. Según Fabián, los flujos con MD dependen de archivos que se generan en una carpeta, y hay procesos encadenados: un informe se arma con otros informes ya generados (conversación con Fabián, 2026-12-10). — Explícito

Al recibirlo:

1. Se guarda en `fuentes/` con su huella y no se modifica. Puede contener datos de la empresa: no va al repositorio ni a servicios externos.
2. Cada instrucción se cruza con los pasos y las reglas observados (RC-1 a RC-11).
3. Se separa lo que decide el asistente de lo que decide Daniel; es la base del modelo de control.
4. Se traza el recorrido de los datos: cuenta de origen → transformación → Excel.
5. Cada diferencia se convierte en una duda de la sección siguiente.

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

1. Con los archivos MD de Daniel y lo observado, se arma el **modelo de reglas** de cada tarea: tablas de decisión con su política de resolución y una regla por defecto «sin clasificar → revisión manual» ([metodología](../00-metodologia.md)).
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
| E-1 | Cómo decide la categoría cuando el historial no alcanza (comercio nuevo o descripción ambigua) | T4 | Daniel, con ejemplos | Abierta |
| E-2 | Qué significa cada marca de color, quién la cambia y cuándo una transacción queda revisada | T4 | Archivos MD y Daniel | Abierta |
| E-3 | Si las categorías y subcategorías son una lista cerrada, y cuál es | T4 | Excel | Abierta |
| E-4 | Si las marcas de color son una columna o solo formato | T4 | Excel | Abierta |
| E-5 | Qué fórmulas dependen de cada pestaña y qué no se puede romper | T4 | Excel | Abierta |
| E-6 | Si la fecha de contabilización y la de la transacción difieren, y cómo se tratan los movimientos pendientes o repetidos entre extractos | T4 | CSV | Abierta |
| E-7 | Cómo se tratan la nómina, las transferencias entre cuentas propias, los cargos en otra moneda, los gastos personales y los reembolsos | T4 | Daniel | Abierta |
| E-8 | Qué dispara cada tarea y con qué frecuencia | T4, T6, T9 | Daniel | Abierta |
| E-9 | Qué cuentas de puntos existen y qué se hace si un vuelo no generó puntos | T6 | Daniel (P-08, P-28) | Abierta |
| E-10 | Dónde se ve el abono de un reembolso, cuánto tarda y si a veces llega como crédito y no como dinero | T9 | Daniel e investigación | Abierta |
| E-11 | Alcance del ticket y destino del resultado: Excel, ERP o ambos | Todas | P-25, P-29 | Abierta |
| E-12 | Qué decide el asistente y qué decide Daniel en cada paso | T4, T6 | Archivos MD y grabación | Abierta |
| E-13 | Mapa de dependencias: qué archivos y carpetas genera cada flujo, cuáles consume y qué informes se arman con otros informes | T4 y los informes que dependen del Excel | Archivos MD, carpetas de Daniel; Fabián ofreció ayuda | Abierta |
| E-14 | Qué partes del proceso deben quedar dentro del ERP y cuáles pueden ejecutarse en local; si hace falta una base de datos o basta con el agente | Todas | Fabián; es una decisión de diseño (fase 3), relacionada con P-29 | Abierta |

### Registro de aprendizajes

Una fila por cada fuente nueva.

| Fecha | Fuente | Qué confirmó | Qué cambió o contradijo | Qué abrió |
|---|---|---|---|---|
| 2026-12-09 | [Sesión de observación](sesiones/2026-12-09-observacion.md) | Los pasos de T4 y T6; las reglas candidatas RC-1 a RC-11 | Lo que el ticket llama «retornos de dinero» parece corresponder a T9, los reembolsos de vuelos cancelados | E-1 a E-12 |
| 2026-12-10 | Natalia, sobre la sesión del 2026-12-09 | Que los «retornos de dinero» son los reembolsos de vuelos cancelados (T9): lo dijo Daniel | La fila del ticket pasa de Inferido a Explícito; ya no hace falta preguntarlo | — |
| 2026-12-10 | Conversación con Fabián (Slack, 12:39–12:44) | Que Daniel trabaja con flujos basados en MD; el ticket IFCORE-619 | Los flujos no son independientes: dependen de archivos generados en una carpeta, y algunos informes se arman con otros informes | E-13, E-14 |

### Preparación de la reunión de validación

Sigue la [guía de observación](guia-observacion-daniel.md), aplicada a T4:

- **Casos:** 3 a 5 transacciones reales recientes, al menos una excepcional (un comercio nuevo o un cargo de nómina).
- **Periodo reservado:** un mes que no se use para escribir las reglas, para comprobarlas después.
- **Acierto:** categoría y subcategoría exactas. El umbral lo fija Miki ([P-19](../01-contexto/preguntas-abiertas.md)).
- **En cada regla:** «¿hay otra opción?». **En cada paso:** «¿qué pasa si el dato falta, llega tarde o está mal?».

## Lo que hay que pedir

| Qué | A quién | Para qué |
|---|---|---|
| De cada proyecto de su asistente: instrucciones, archivos MD y «blueprints», herramientas activadas, carpetas que lee y escribe y, si se puede, la grabación de una ejecución | Daniel | Reglas del criterio 1; ingeniería inversa |
| El Excel financiero actual, **con sus datos**, por un canal privado | Daniel | Estructura del Excel y casos reales para validar |
| Los CSV de los bancos del último periodo, por el mismo canal, indicando de qué cuenta sale cada uno | Daniel | Formato de los archivos y casos reales |
| Inventario de las cuentas que usa, sin contraseñas (tabla «Cuentas y accesos») | Daniel | Saber desde dónde se extrae cada dato |
| Con qué herramienta y plan usa su asistente | Daniel | [P-03](../01-contexto/preguntas-abiertas.md) |
| Si el módulo de gastos podrá exportar las transacciones categorizadas, y qué puede escribir un agente en él | Fabián | [P-29](../01-contexto/preguntas-abiertas.md); evitar duplicar el trabajo del equipo técnico ([P-04](../01-contexto/preguntas-abiertas.md)) |
| Consentimiento por escrito de la grabación | Daniel | [Guía](guia-observacion-daniel.md) |

**Datos reales:** se comparten solo con Natalia por un canal privado, se guardan solo en `fuentes/` y no van al repositorio ni a servicios externos ([P-03](../01-contexto/preguntas-abiertas.md)). En la documentación queda la estructura, nunca una cifra.

**Nunca se piden** contraseñas ni códigos de acceso ([RG-06](../03-restricciones-y-riesgos/riesgos-iniciales.md)).
