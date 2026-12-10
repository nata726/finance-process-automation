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

Lectura propuesta. La confirman Daniel y Fabián ([P-25](../01-contexto/preguntas-abiertas.md)).

| Expresión del ticket | Lo que se observó | Tarea del [inventario](inventario-de-tareas.md) | Etiqueta |
|---|---|---|---|
| Archivos que carga y actualización de los Excel | CSV de los bancos que un proyecto del asistente agrega y categoriza en el Excel financiero [S 09:49–15:37] | T4 | Inferido |
| «Vuelos» | Revisión de las reservas de Expedia y de los puntos en las aerolíneas [S 25:58–44:35] | T6 | Inferido |
| «Retornos de dinero» | Vuelos cancelados que deben reembolsarse; se concilia el cargo con el abono [S 45:01–47:31] | T9 (nueva) | Inferido, con confianza alta |
| «Módulo de finanzas» | Daniel quiere categorizar y revisar dentro del ERP, y exportar de ahí al Excel [S 14:29–15:37] | T4 | Por confirmar ([P-29](../01-contexto/preguntas-abiertas.md)) |

**Fuera del ticket**, salvo que se decida lo contrario: el informe de transacciones sin recibo (T10), la asignación de PO y el reembolso de viajes (T11) y la alerta de facturas (T12). Se vieron en la misma sesión y quedan en el inventario.

## Criterio 1: qué está documentado y qué falta

| Elemento | Lo que ya se sabe | Fuente | Lo que falta |
|---|---|---|---|
| **Reglas de negocio del contexto del asistente** | Once reglas candidatas (RC-1 a RC-11): procesar solo el CSV nuevo, agregar desde la última fecha, categorizar por historial, marcas de color, desglose de nómina, cuenta de puntos según la tarjeta, abono igual al importe cancelado | [Sesión](sesiones/2026-12-09-observacion.md), «Reglas candidatas» | **Los archivos MD y los «blueprints»** de cada proyecto, que son el contexto real. Daniel ofreció enviarlos [S 50:29]. Al llegar: congelarlos con hash y auditarlos ([metodología](../00-metodologia.md)) |
| **Reglas del módulo de gastos que el agente deberá respetar** | Ver la sección siguiente | Reunión | Confirmar con Fabián cuáles ya aplica el propio módulo (P-04) |
| **Archivos que carga: origen y formato** | Extractos bancarios en CSV (unos diez) de cuenta corriente y tarjetas [S 09:49]; reservas de Expedia, que se leen en la web y no se cargan como archivo [S 28:44]; correos y notificaciones de cancelación [S 46:10–46:56] | Sesión | Qué bancos y cuentas, con qué frecuencia y con qué columnas ([P-26](../01-contexto/preguntas-abiertas.md)); un CSV de ejemplo **sintético** |
| **Excel que actualiza: estructura, columnas y fórmulas** | Dos pestañas, cuenta corriente y tarjetas [S 11:55]. Columnas del CSV del banco más categoría y subcategoría; en 2026 se añadieron comercio, país y PO [R 31:34]. Las pestañas alimentan, con fórmulas, las pérdidas y ganancias, el panel, la previsión de caja y el informe [S 15:06–15:28] | Sesión y reunión | La lista exacta de columnas, el formato de cada una y las fórmulas que dependen de ellas; una plantilla sin datos ([P-27](../01-contexto/preguntas-abiertas.md)) |
| **Cada paso manual** | Pasos de T4, T6 y T9, con sus controles y excepciones | [Sesión](sesiones/2026-12-09-observacion.md) | Frecuencia de cada tarea; tiempos (línea base); los pasos en el ERP, que no se vieron en la sesión (por ejemplo, reportar gastos en nombre de otras personas [R 34:44]) |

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

## Lo que hay que pedir

| Qué | A quién | Para qué |
|---|---|---|
| Archivos MD y «blueprints» de sus proyectos, incluido el de Expedia | Daniel | Reglas del criterio 1; auditoría |
| Plantilla del Excel financiero **sin datos**, o la lista de columnas y fórmulas | Daniel | Estructura del Excel |
| Un CSV de ejemplo de cada banco, **con datos sintéticos** | Daniel | Formato de los archivos |
| Con qué herramienta y plan usa su asistente | Daniel | [P-03](../01-contexto/preguntas-abiertas.md) |
| Si el módulo de gastos podrá exportar las transacciones categorizadas, y qué puede escribir un agente en él | Fabián | [P-29](../01-contexto/preguntas-abiertas.md); evitar duplicar el trabajo del equipo técnico ([P-04](../01-contexto/preguntas-abiertas.md)) |
| Consentimiento por escrito de la grabación | Daniel | [Guía](guia-observacion-daniel.md) |

**Nunca se piden** contraseñas, códigos de acceso ni la hoja de usuarios de los programas de puntos ([RG-06](../03-restricciones-y-riesgos/riesgos-iniciales.md)).
