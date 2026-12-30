---
tipo: sesion
estado: borrador
fecha: 2026-12-16
vigencia: vigente
---

# Reunión de avance del agente de Finanzas — 2026-12-16

**Estado:** borrador. Registrado el 2026-12-21 a partir de la transcripción. Falta que el Project Manager y el Líder técnico lo validen.

| Campo | Valor |
|-------|-------|
| Fecha y hora | miércoles 2026-12-16, 2:59 p. m. La conversación va del minuto 11:58 al 53:06 de la grabación; antes hay espera — Explícito |
| Duración | 01:05:01 |
| Participantes | Natalia, el Project Manager de Finanzas y el Líder técnico, que se une en [16:20] — Explícito |
| Modalidad | Reunión de avance por videollamada. Natalia presenta y comparte pantalla |
| Relación con otras sesiones | Sigue a la [observación del 9](2026-12-09-observacion.md) y fija lo que se revisó el lunes 21. La [sesión del 21](2026-12-21-reportes-del-gerente.md) retoma varios de sus puntos |
| Fuente | Transcripción automática de Notta, «Avance de agente autónomo en finanzas», sin corregir. La copia está en una carpeta local que no se versiona; falta depositarla en `fuentes/` |
| Citas | **[mm:ss]** = minuto de esta grabación. **[S mm:ss]** = [observación del 9](2026-12-09-observacion.md). **[R mm:ss]** = [reunión de arranque](../../01-contexto/2026-12-09-reunion-arranque.md). **[21 hh:mm]** = hora del reloj en la sesión del 21 |

## Cómo leer este documento

- Cada afirmación lleva su cita y una etiqueta: **Explícito** (se dijo), **Inferido** (se deduce de lo dicho) o **Por confirmar**.
- No hay cifras ni nombres de personas, salvo Natalia. Las herramientas de asistente se nombran como «su asistente» o «una herramienta de asistente».
- La transcripción es automática y tiene errores de reconocimiento en los nombres de herramientas y de programas. Se leyó por el sentido de la frase. — Inferido
- Varias intervenciones seguidas de una persona comparten la misma marca de tiempo.

## Lo esencial

1. **Lo automatizado no puede vivir solo en el equipo y la cuenta del Project Manager.** Si él no está, nadie más lo puede correr. Lo quiere disponible para todo Finanzas [23:57]. — Explícito
2. **El destino es el módulo, no las hojas de cálculo.** Un agente hecho solo para las hojas se pierde cuando el módulo las reemplace [23:57]. — Explícito
3. **Procesos pequeños, no un agente que haga todo** [27:15]. — Explícito (Líder técnico)
4. **Lo que entra con navegador, usuario y clave corre en un equipo local.** Lo que tiene API o no depende de claves se puede desplegar [27:15]. — Explícito (Líder técnico)
5. **La prioridad es comprobar los puntos de fidelidad,** con dos programas, para el lunes 21 a las 9:30 a. m. [26:34], [51:01–52:13]. — Explícito
6. **El Líder técnico pidió otra vez la lista de tareas separada por dependencia con Tecnología.** No estaba hecha [37:58–40:20]. — Explícito

## Qué presentó Natalia

- **Dos caminos.** Construir desde cero un agente persistente, con un disparador que lo arranque cada cierto tiempo, lo que toma más tiempo. O probar antes con un agente ya existente, instalado en un equipo local y con un modelo local, para que la información no salga del equipo [11:58], [20:21]. — Explícito
- **Qué accesos necesita.** Pidió saber a qué fuentes y cuentas entraría: el correo de donde salen los extractos, las cuentas de millas y las de transporte [11:58], [15:12]. — Explícito. En la reunión no quedó una lista. — Explícito
- **Prueba hecha.** Con su cuenta personal de millas, el agente entró a la página y extrajo los datos de la cuenta y el acumulado por meses a un archivo [15:12], [31:16]. No la pudo mostrar en la reunión [31:16]. — Explícito
- **Estado del agente desde cero.** Solo había investigación y documentación en el repositorio; no había un producto para mostrar [40:32], [42:03], [50:06]. — Explícito

## Qué dijo el Project Manager

**Sobre dónde vive lo automatizado** [23:57] — Explícito:

- Si el agente está en su equipo, no corre cuando el equipo está apagado.
- Ya tiene automatizados muchos procesos sobre sus hojas de cálculo.
- Esas hojas van a dejar de existir cuando el módulo sea el área de trabajo. Si el agente se adapta al módulo, sirve; si solo trabaja con las hojas, no vale la pena.
- Todas sus automatizaciones están en su cuenta y en su equipo. La idea es que las pueda correr él, otra persona de Finanzas o alguien que entre nuevo.

**Sobre los puntos de fidelidad:**

- Es lo que más necesita ahora [26:34]. Por cada tiquete quiere saber si se registraron puntos o no [14:49]. — Explícito
- La empresa tiene cuenta en unos programas; un titular tiene cuentas personales en otros [23:57]. — Explícito
- Para el lunes pidió una solución o un mapa más aterrizado del chequeo, con LifeMiles y AAdvantage. Se puede probar con cualquier credencial: importa ver si captura la información, cómo, qué captura y qué límites tiene. Después se reparte el resto de las automatizaciones [51:01]. — Explícito

**Sobre las claves:**

- No le entrega ninguna credencial a su asistente. Él deja la sesión abierta en el navegador y el asistente trabaja sobre ella [37:44]. Ya lo había dicho el día 9 [S 28:27]. — Explícito
- Preguntó si sirve un gestor de contraseñas [36:45]. — Explícito

**Otros puntos:**

- El viernes anterior compartió un documento con todas sus automatizaciones [26:34]. — Explícito
- Preguntó qué quería decir «investigación» y qué se había hecho en concreto [43:52]. — Explícito
- Le preocupa que las herramientas de asistente empiecen a cobrar más y que los proveedores de correo limiten la lectura de los agentes [48:06–48:52]. — Explícito

## Qué dijo el Líder técnico

**Qué corre en local y qué se despliega** [27:15] — Explícito:

| Qué | Dónde | Por qué |
|---|---|---|
| Entrar con navegador a páginas como las de millas o la agencia de viajes | Equipo local | Si el sitio bloquea la dirección de un servidor, ese servidor ya no se puede volver a conectar. En un equipo local la dirección cambia. Algunos proveedores bloquean a los agentes |
| Claves y conexión con el correo | Equipo local | En local las claves no quedan gestionadas en otro lado |
| Lo que no depende de usuario y clave, como las hojas | Se puede desplegar | No tiene ese riesgo |
| Lo que tenga conexión por API | Se puede desplegar | Sin API no se puede llevar a un servidor |

- **Fuente de datos intercambiable.** La lectura de datos no se ata a una hoja. Si mañana la configuración dice «leer del módulo» en vez de «leer de la hoja», todo debe funcionar igual, sin cambiar el agente [27:15]. — Explícito
- **Procesos pequeños.** No un agente que haga todo. Cada proceso local sabe a dónde entrar, extrae los datos y los entrega al módulo [27:15]. — Explícito
- **Qué se le entrega al Project Manager.** Pidió ver los pasos de la prueba y saber si el navegador se ve o corre oculto, para que él sepa qué va a recibir [27:15]. — Explícito
- **Credenciales.** Guardarlas en el llavero del equipo, sin que queden visibles. Hay que revisar cómo las obtiene, las usa y las transporta el agente [36:07–36:58]. Otra opción son las llaves de acceso del dispositivo, en los sitios que las admiten: no son la clave y se pueden revocar [37:58]. — Explícito
- **La lista por dependencia.** El lunes anterior recibió una lista de tareas y pidió separarla: cuáles dependen de Tecnología y cuáles se pueden empezar con el Project Manager. Al revisarla vio que muchas sí dependen de lo que su equipo está construyendo [37:58–39:35]. Natalia dijo que no la tenía organizada [40:01]. — Explícito
- **Otra ruta.** Ya programó tareas en una herramienta de asistente y se están ejecutando. Propuso reevaluar e ir por ahí para las millas [40:41]. Con tareas programadas y el MCP se resolvería la conexión segura con el correo, que llevaban tiempo buscando [47:50]. — Explícito
- **Consumo.** Preguntó por qué se había gastado tan rápido el consumo de la herramienta [43:26]. — Explícito
- **Dónde van los documentos.** La información es confidencial: los documentos deben estar en una cuenta creada con el correo de la empresa, a la que Tecnología da permiso, y no en un repositorio personal [46:35]. Natalia aclaró que no estaba en uno personal [46:56]. Él no tenía permiso y lo obtuvo durante la reunión [47:06], [49:43]. — Explícito. Si hay que mover el repositorio a una cuenta de la empresa queda **Por confirmar**

## Acuerdos

| Quién | Qué | Cuándo |
|---|---|---|
| Natalia | Mostrar el chequeo de puntos con LifeMiles y AAdvantage: qué captura, cómo y con qué límites [51:01] | Lunes 21, 9:30 a. m. |
| Natalia | Enviar la invitación a la reunión [52:13] | El mismo día |
| Natalia | La lista de tareas separada por dependencia con Tecnología [37:58–40:20] | Sin fecha; segunda vez que se pide |
| Project Manager y Líder técnico | Revisar los procesos documentados en el repositorio [44:42–45:02] | Sin fecha |

## Lo que se repite en las reuniones

Leídas juntas la reunión de arranque, la observación, esta reunión y la sesión del 21, piden lo mismo desde el primer día. — Inferido; cada fila cita dónde se dijo

| Qué piden | Dónde se dijo |
|---|---|
| Resultados pequeños y con fecha | No pasar un mes en algo que no era prioritario [R 33:06]; se trabaja por resultados [R 01:03:39]; procesos pequeños [27:15]; un paso pequeño para la semana siguiente [21 17:09] |
| Que se pueda compartir, sin depender de una persona | Si el agente puede funcionar en varios equipos [S 33:15]; lo automatizado está solo en su cuenta [S 52:21], [23:57]; su objetivo es compartirlo y no sabe cómo [21 17:07] |
| La lista por dependencia con Tecnología | Pedida antes de esta reunión y de nuevo en ella [37:58–40:20]; el Project Manager la pidió para el martes 22 [21 17:08–17:10] |
| No atarse a las hojas de cálculo | El destino es el módulo [23:57]; la fuente de datos debe poder cambiar [27:15]; cuando haya módulo se cambia la fuente [21 15:59–16:00] |
| Reserva con las cifras | También dentro de la empresa [R 16:23–17:22]; documentos en una cuenta de la empresa [46:35] |
| Las claves no se entregan a un asistente | [S 28:27], [37:44]; en la aerolínea, los datos los puso él [21 16:44–16:45] |

## Qué pasó después

- La revisión quedó para el lunes 21 a las 9:30 a. m. [52:13]. No hay transcripción de esa reunión: qué se decidió ahí queda **Por confirmar**
- El 21 por la tarde, el Project Manager revisó AAdvantage con una herramienta de asistente y tuvo que pasar él mismo el control antirrobots; LifeMiles no se revisó ([R4] de la [sesión del 21](2026-12-21-reportes-del-gerente.md)). — Explícito
- La lista por dependencia quedó para el martes 22 ([R7] de la sesión del 21). — Explícito
- Dónde corre lo que entra con usuario y clave sigue sin decidirse: el Líder técnico dice que en local [27:15] y el Project Manager no quiere depender de su equipo [23:57]. Queda como [P-61](../../01-contexto/preguntas-abiertas.md). — Inferido

## Pendientes

- [ ] Natalia: depositar la transcripción en `fuentes/`.
- [ ] Natalia: confirmar qué se decidió en la reunión del lunes 21 a las 9:30 a. m.
- [ ] Líder técnico: decidir en qué equipo corre lo que entra con usuario y clave (P-61).
- [ ] Líder técnico: confirmar si los documentos deben pasar a una cuenta con correo de la empresa (P-63).
- [ ] Project Manager y Líder técnico: validar este documento.
