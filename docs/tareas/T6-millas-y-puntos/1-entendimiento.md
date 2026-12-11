---
tipo: entendimiento
estado: borrador
fecha: 2026-12-11
tarea: T6
---

# T6 — Revisión de millas y puntos de los vuelos: entendimiento

**Estado:** borrador · **Fecha:** 2026-12-11

Expediente de la fase 1 de la [metodología](../../00-metodologia.md) para la tarea T6 del [inventario](../../02-entendimiento/inventario-de-tareas.md), dentro del ticket [IFCORE-619](../../02-entendimiento/IFCORE-619-levantamiento.md). Lo valida Daniel.

**Cómo leer este documento**

- **Fuentes:**
  - `[S mm:ss]`: [sesión de observación del 2026-12-09](../../02-entendimiento/sesiones/2026-12-09-observacion.md);
  - `[R mm:ss]`: [reunión de arranque del 2026-12-09](../../01-contexto/2026-12-09-reunion-arranque.md);
  - `[LLC Lnn]`: línea del blueprint de T4 que envió Daniel, que no se versiona.
  - Los códigos P-xx remiten a las [preguntas abiertas](../../01-contexto/preguntas-abiertas.md); E-xx, al [levantamiento](../../02-entendimiento/IFCORE-619-levantamiento.md); RG-xx, a los [riesgos](../../03-restricciones-y-riesgos/riesgos-iniciales.md); D1 a D7 y A5, a las decisiones y encargos de la reunión; AS-1, a los acuerdos de la sesión.
- **Etiquetas:**
  - **Explícito:** se dijo o se vio.
  - **Inferido:** se deduce de lo dicho.
  - **Por confirmar.**
  - **«Sin material de Daniel»:** no hay ninguna fuente. Se anota la pregunta que lo resolvería.
- **Datos:**
  - no hay cifras, importes ni números de cuenta, de tarjeta, de ticket, de itinerario o de reserva, ni direcciones de correo;
  - las personas que no son Daniel, Miki, Fabián o Natalia se nombran por su rol;
  - el socio que aparece en RC-9 se nombra «socio titular de la tarjeta».

## 1. Propósito y alcance

**Propósito:**
- describir cómo comprueba hoy Daniel que cada vuelo pagado generó puntos en el programa de fidelidad que corresponde;
- separar lo que se sabe de lo que falta;
- preparar la sesión corta con Daniel que cierre esos huecos.

**Qué es T6**

- Daniel comprueba a mano, vuelo por vuelo, si cada gasto de vuelo quedó asociado a su programa de fidelidad [R 45:22]. — Explícito
- Según Daniel, la única forma de hacerlo es entrar en cada proveedor donde hay una cuenta de fidelidad [S 25:58]. — Explícito
- Lo prioritario es confirmar que el vuelo generó puntos en la cuenta correcta. Registrar la cantidad no es prioritario [S 44:35]. — Explícito
- En el ticket, T6 corresponde a los «vuelos» (levantamiento, «Qué cubre el ticket»). — Inferido ([P-25](../../01-contexto/preguntas-abiertas.md))

**Alcance**

| Tema | Situación | Fuente | Etiqueta |
|---|---|---|---|
| Proceso actual tal como se observó: Expedia con el asistente y cuentas de aerolíneas a mano | Dentro | [S 25:58–44:35], [S 53:58–54:17] | Explícito |
| Programa de fidelidad de Inflight LLC | Dentro. Se empieza solo por él (D4) | [R 51:19] | Explícito |
| Cuentas personales de puntos | D4 las deja para cuando exista el módulo de gastos personal, pero hoy Daniel también las revisa | [R 51:19], [S 38:16–39:26] | Por confirmar (D-T6-08) |
| Hoteles y plataformas de viaje | Miki los incluyó en el informe que pidió, y el barrido de Expedia también trae hoteles | [R 47:26], [S 36:52] | Por confirmar (D-T6-09) |
| Vuelos cancelados y sus reembolsos | Van en [T9](../T9-vuelos-cancelados/1-entendimiento.md) | [S 45:01–47:31] | Explícito |
| Proceso futuro y diseño de la solución | Fuera: son las fases 2 y 3 | [Metodología](../../00-metodologia.md) | Explícito |

## 2. Estado del conocimiento

**Solo hay observación. No hay material de Daniel sobre T6.**

| Material | Estado | Qué aporta | Fuente | Etiqueta |
|---|---|---|---|---|
| Sesión de observación | Disponible | Pasos con Expedia y con las aerolíneas, RC-9, RC-10, accesos y excepciones | [S 25:58–44:35] | Explícito |
| Reunión de arranque | Disponible | Propuesta de Miki, programa principal, separación entre empresa y personal, decisión D4 | [R 45:22–53:14] | Explícito |
| Instrucciones, archivos MD, blueprint y código del proyecto de Expedia del asistente de IA de Daniel | No recibidos | Las reglas reales del asistente, que son lo que pide el criterio 1 del ticket | AS-1; A5 [R 01:00:32] | Sin material de Daniel |
| Material de T4 que envió Daniel | Recibido | Solo menciones indirectas: la columna de puntos, la pregunta a Daniel por los cargos de Expedia y American Airlines, y la categoría de pasajes aéreos | [LLC L76], [LLC L86], [LLC L101], [LLC L126] | Explícito |
| Investigación sobre el acceso a programas de fidelidad | Borrador | Insumo para formular preguntas. No describe el proceso de Daniel | Notas de cuenta de [American Airlines](../../02-entendimiento/cuentas/american-airlines-empresarial.md) e [Iberia](../../02-entendimiento/cuentas/iberia.md) | Por confirmar |
| Pedido del material de T6 a Daniel | Pendiente | Natalia decidió pedírselo | Decisión de Natalia, 2026-12-11 | Explícito |
| Sesión corta grabada, solo sobre T6 y T9, de 30 a 45 minutos | Pendiente, sin fecha | Se hace si Daniel no tiene el material escrito. El guion está en la sección 11 | Decisión de Natalia, 2026-12-11 | Explícito |

**Qué significa para este documento**

- Todo lo descrito sale de ver a Daniel trabajar una sola vez, mientras explicaba. — Inferido
- Las horas de la sesión no son línea base. No se ha medido el tiempo que lleva T6 (P-09). — Explícito
- Las reglas de la sección 6 son candidatas hasta que Daniel las valide. — Explícito
- Si el material no llega antes de la reunión de validación, se valida con lo observado. Las reglas exactas quedan como incidencia abierta, aceptada por escrito (plan del levantamiento). — Explícito

## 3. Disparador, frecuencia, roles y sistemas

### Disparador y frecuencia

| Aspecto | Lo que se sabe | Fuente | Etiqueta |
|---|---|---|---|
| Origen del encargo | Los puntos de cliente frecuente estaban entre los temas de un correo de Miki a Fabián, y se trataron en la reunión | [R 00:09–01:25], [R 45:22] | Explícito |
| Qué dispara cada revisión | No se dijo. En la sesión, Daniel partió de un cargo de vuelo que tenía identificado en el Excel | [S 26:22–26:50] | Explícito el ejemplo. El disparador habitual: Por confirmar (E-8) |
| Frecuencia | No se dijo. El asistente informa las reservas nuevas desde la última revisión, lo que apunta a revisiones periódicas | [S 36:39] | Por confirmar (E-8). Que sean periódicas: Inferido |
| Volumen | Miki habló de muchos gastos de vuelos al mes y dio un ejemplo de volumen | [R 45:22] | Explícito. El volumen real: Por confirmar |
| Margen de espera | Miki propuso avisar a Daniel de las millas que falten, dejando alrededor de una semana desde el vuelo | [R 45:22] | Explícito como propuesta. No es una práctica observada |
| Tiempo que lleva | Sin medir | P-09 | Por confirmar |

### Roles

| Rol | Qué hace en T6 | Fuente | Etiqueta |
|---|---|---|---|
| Daniel | Es el dueño del proceso. Identifica los cargos, inicia sesión en Expedia, cruza reservas y cargos, elige la cuenta y busca los puntos | [S 26:22–44:35] | Explícito |
| Asistente de IA de Daniel (proyecto de Expedia) | Abre Expedia, revisa los viajes, lee los recibos e informa las reservas nuevas | [S 27:15–37:07] | Explícito |
| Socio titular de la tarjeta | Es titular de cuentas personales de puntos. Da la autorización o recibe el código de acceso | [S 38:16–38:32] | Explícito |
| Otros miembros del equipo | Compran vuelos y pueden asociarlos al programa de la empresa | [R 48:08] | Explícito |
| Miki | Propuso que lo haga un agente, con un margen de espera y un informe por programa | [R 45:22], [R 47:26] | Explícito |
| Fabián | Propuso consultarlo a través del MCP de la plataforma. Para él, la fuente de verdad de los puntos es siempre el proveedor | [R 46:37], [R 47:50] | Explícito |

### Sistemas

| Sistema | Uso en T6 | Quién accede y cómo | Fuente | Etiqueta |
|---|---|---|---|---|
| Expedia | Viajes reservados y pasados, y el recibo de cada reserva | Daniel inicia sesión en su navegador y la deja abierta. El asistente navega con esa sesión. En la reunión se acordó para Expedia un navegador supervisado por una persona (D6) | [S 27:15–30:32], [R 01:00:07–01:00:29] | Explícito. Una vía compatible con sus condiciones de uso: Por confirmar (P-31) |
| American Airlines, cuenta empresarial | Viajes reservados con la cuenta de la empresa, por viajero y periodo | Daniel, como administrador. Pide un código que llega al correo de la persona | [S 31:01–32:09], [S 38:16] | Explícito |
| Cuentas personales de programas (American Airlines, Avianca y otras) | Actividad de puntos del vuelo | Cada titular. Daniel entra con su autorización o con una contraseña guardada en el navegador | [S 38:32–43:23] | Explícito |
| Iberia y otras aerolíneas | Revisión manual | Daniel | [S 53:58–54:17] | Explícito. Si la empresa tiene cuenta en ellas: Por confirmar |
| Correo | Recibe los códigos de acceso | Cada titular | [S 31:01–31:26] | Explícito |
| Extractos y Excel financiero | Cargos de vuelo; titular y tarjeta; columna de puntos | Daniel. T4 los carga | [S 26:22], [LLC L76], [LLC L126] | Explícito. Que T6 use la pestaña de tarjetas: Inferido |
| ERP, módulo de gastos | No se usa hoy en T6. Recibe las transacciones de EE. UU. por Plaid. Daniel imagina un campo de puntos en el ERP y un apartado de puntos en el MCP | — | [R 40:24], [S 39:50], [S 55:45–55:58], [R 46:37] | Explícito como idea. Uso actual: no observado |
| Registro de usuarios de los programas | Saber con qué usuario se entra en cada programa | Daniel | [S 42:34] | Explícito. Contenido: Por confirmar |

## 4. Diagrama descriptivo

Muestra el proceso tal como se observó el 2026-12-09; no es el proceso futuro. Cada `(falta …)` remite a una pregunta o duda abierta.

```mermaid
flowchart LR
    subgraph carrilDaniel ["Daniel"]
        inicio(["Inicio"])
        identificarCargos["Identificar cargos de vuelo (falta E-8)"]
        iniciarSesion["Iniciar sesión en Expedia"]
        cruzarReserva["Cruzar reserva con cargo"]
        decReserva{"¿El cargo tiene reserva?"}
        decidirCargo["Decidir el cargo a criterio (falta D-T6-06)"]
        decTarjeta{"¿Pagó el socio titular de la tarjeta?"}
        buscarEmpresa["Buscar vuelo en cuenta empresarial"]
        pedirAutorizacion["Pedir autorización al titular (falta P-28)"]
        buscarPersonal["Buscar vuelo en cuenta personal"]
        decPuntos{"¿El vuelo generó puntos?"}
        registrarConfirmacion["Registrar la confirmación (falta E-11)"]
        definirAccion["Definir acción sin puntos (falta E-9)"]
        fin(["Fin"])
    end
    subgraph carrilAsistente ["Asistente de IA de Daniel"]
        abrirExpedia["Abrir Expedia con la sesión"]
        revisarViajes["Revisar viajes línea por línea"]
        leerRecibos["Leer recibo de cada reserva"]
        informarNuevas["Informar reservas nuevas"]
    end
    subgraph carrilExternos ["Sistemas externos"]
        excelFinanciero["Excel financiero"]
        expedia["Expedia (falta P-31)"]
        cuentaEmpresa["American Airlines, cuenta empresarial"]
        correoTitular["Correo con código de acceso"]
        cuentaPersonal["Cuenta personal de aerolínea (falta P-08)"]
    end
    inicio --> identificarCargos
    identificarCargos -.->|"Consulta cargos"| excelFinanciero
    identificarCargos --> iniciarSesion
    iniciarSesion -->|"Pide la revisión"| abrirExpedia
    abrirExpedia --> revisarViajes
    revisarViajes -.->|"Lee viajes y recibos"| expedia
    revisarViajes --> leerRecibos
    leerRecibos --> informarNuevas
    informarNuevas -->|"Entrega el resumen"| cruzarReserva
    cruzarReserva --> decReserva
    decReserva -->|"No"| decidirCargo
    decidirCargo --> fin
    decReserva -->|"Sí"| decTarjeta
    decTarjeta -->|"No"| buscarEmpresa
    buscarEmpresa -.->|"Consulta viajes"| cuentaEmpresa
    buscarEmpresa -.->|"Recibe código"| correoTitular
    decTarjeta -->|"Sí"| pedirAutorizacion
    pedirAutorizacion -.->|"Recibe código"| correoTitular
    pedirAutorizacion --> buscarPersonal
    buscarPersonal -.->|"Consulta actividad"| cuentaPersonal
    buscarEmpresa --> decPuntos
    buscarPersonal --> decPuntos
    decPuntos -->|"Sí"| registrarConfirmacion
    registrarConfirmacion --> fin
    decPuntos -->|"No"| definirAccion
    definirAccion --> fin
```

El diagrama tiene 23 nodos y pasa el revisor de Mermaid del proyecto con 0 errores.

**Notas de lectura**

- La decisión sobre la tarjeta aplica RC-9, que Daniel planteó como el criterio más probable, no como una regla cerrada [S 41:18]. En American Airlines dijo que se hacen los dos chequeos, el de la empresa y el personal [S 40:58]. El diagrama muestra la cuenta que se mira primero. — Explícito. El orden: Por confirmar (D-T6-05)
- El carril del asistente solo cubre Expedia. Las cuentas de las aerolíneas siguen siendo manuales [S 53:58–54:17]. — Explícito
- No se observaron la salida «No» de la decisión de puntos ni el registro del resultado. Van marcados como faltantes. — Explícito

## 5. Paso a paso trazado

| n.º | Rol | Acción | Entrada | Salida | Sistema | Regla | Control | Excepción | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Daniel | Identificar los cargos de vuelo, sobre todo los de Expedia y American Airlines | Pestañas del Excel financiero | Cargos de vuelo por revisar | Excel financiero | Categoría de pasajes aéreos de T4 [LLC L101] | — | Cargo que parece de vuelo y no lo es (paso 8) | [S 26:22–26:50] | Explícito. Qué pestaña y con qué filtro: Por confirmar |
| 2 | Daniel | Iniciar sesión en Expedia y dejar la sesión abierta | Credenciales de Daniel | Sesión abierta | Expedia, en el navegador de Daniel | No da credenciales al asistente | El inicio de sesión lo hace una persona | Sesión que caduca a mitad de la revisión. Sin material de Daniel: ¿qué pasa entonces? | [S 28:27] | Explícito |
| 3 | Daniel | Pedir al proyecto de Expedia que revise las transacciones | Instrucción en el proyecto del asistente | Ejecución del proyecto | Asistente de IA de Daniel | Instrucciones del proyecto. Sin material de Daniel: ¿qué dicen exactamente? | — | — | [S 27:15] | Explícito |
| 4 | Asistente | Abrir Expedia en el navegador de Daniel, con la sesión ya iniciada | Sesión abierta | Sección de viajes | Expedia | — | — | — | [S 27:15–28:44] | Explícito |
| 5 | Asistente | Revisar línea por línea el historial de viajes, reservados y pasados | Historial de reservas | Reservas por leer | Expedia | — | — | — | [S 28:44–29:33] | Explícito |
| 6 | Asistente | Leer el recibo de cada reserva | Recibo de la reserva | Aerolínea, número de ticket, número de itinerario, viajero y recorrido | Expedia | — | — | — | [S 29:57–30:15] | Explícito |
| 7 | Asistente | Informar las reservas nuevas desde la última revisión, con persona, importe y fecha | Reservas leídas y el registro de revisiones del asistente | Resumen de reservas nuevas, de vuelos y de hoteles | Asistente de IA de Daniel | Solo lo nuevo desde la última revisión | Evita revisar dos veces la misma reserva (Inferido) | Una reserva de hotel en el resumen | [S 36:39–37:07] | Explícito. Dónde vive ese registro: Por confirmar (D-T6-07) |
| 8 | Daniel | Cruzar cada reserva con su cargo y confirmar que el vuelo se compró por Expedia | Resumen y cargos del paso 1 | Cargo asociado al vuelo, al viajero y al recorrido | — | — | Contrasta el cargo con el recibo del itinerario | Un cargo sin reserva en Expedia: lo descarta a criterio | [S 28:59–30:32], [S 37:23] | Explícito |
| 9 | Daniel | Elegir la cuenta de puntos según la tarjeta con que se pagó | Titular de la tarjeta del cargo | Cuenta que se revisa | Excel, columnas de titular y de tarjeta [LLC L126] | RC-9 | — | Una aerolínea en la que la empresa no tiene cuenta | [S 30:32], [S 41:18–42:11] | Explícito. Que tome el titular del Excel: Inferido |
| 10 | Daniel | Buscar el vuelo en la sección de viajes de la cuenta empresarial, filtrando por periodo | Viajero, fecha y recorrido | Vuelo encontrado o sin viajes | American Airlines, cuenta empresarial | Dos chequeos en American Airlines | Revisa la cuenta de la empresa y la personal | La cuenta pide un código que llega al correo de la persona | [S 31:01–32:09], [S 38:16], [S 40:58] | Explícito |
| 11 | Daniel | Pedir autorización o el código al titular de la cuenta personal | — | Acceso a la cuenta personal | Correo del titular; navegador con contraseñas guardadas | — | — | Contraseña no guardada: pide las credenciales a otra persona | [S 38:32], [S 42:11], [S 43:23] | Explícito |
| 12 | Daniel | Buscar el vuelo en la cuenta personal del programa de la aerolínea | Fecha y recorrido | Actividad de puntos del vuelo | Programa de American Airlines o de Avianca | — | — | — | [S 39:26], [S 42:11], [S 44:10] | Explícito |
| 13 | Daniel | Confirmar si el vuelo generó puntos | Actividad del programa | Sí o no. La cantidad es opcional | — | RC-10 | Confirma en la cuenta que corresponde | — | [S 44:35] | Explícito |
| 14 | Daniel | Registrar el resultado | Confirmación | Por confirmar | Excel, columna «Points & Rewards», que T4 deja vacía; o el ERP, donde Daniel piensa en una línea de puntos | — | — | — | [S 39:26–39:50], [LLC L76] | Por confirmar (D-T6-04). ¿Dónde se anota hoy que un vuelo ya tiene puntos? |
| 15 | Daniel | Actuar si el vuelo no generó puntos | — | — | — | — | — | — | Sin material de Daniel | Por confirmar (D-T6-03). ¿Qué haces cuando un vuelo no aparece en ninguna cuenta? |

## 6. Reglas observadas

### RC-9 — Cuenta de puntos según la tarjeta

**Enunciado.** Si el vuelo se pagó con la tarjeta del socio titular de la tarjeta, lo más probable es que los puntos vayan a su cuenta personal. Si se pagó con la tarjeta de otro miembro del equipo, deberían ir a la cuenta de la empresa en American Airlines [S 41:18]. — Explícito: Daniel lo plantea como criterio inicial

**Coherencia con el módulo de gastos.** «Pagado por» es el titular de la tarjeta, no quien la usó (D5) [R 34:20–34:44]. — Explícito. En el Excel, el titular figura en las columnas de titular y de tarjeta [LLC L126]. — Inferido

**Huecos**

| # | Hueco | Fuente | Etiqueta |
|---|---|---|---|
| a | Es probabilística («lo más probable»). Falta qué hacer si el vuelo no aparece en la cuenta esperada. En American Airlines se revisan las dos cuentas | [S 41:18], [S 40:58] | Sin material de Daniel (D-T6-05). ¿En qué orden se revisan y qué se hace si el vuelo está en las dos o en ninguna? |
| b | Solo se formuló para American Airlines. Según Daniel, la empresa solo tiene cuenta en ese programa. Falta qué pasa con el vuelo de otro miembro del equipo en otra aerolínea | [S 41:46–42:11] | Explícito; la redacción de la transcripción es ambigua. La regla: Sin material de Daniel (D-T6-05) |
| c | La cuenta no depende solo de la tarjeta. Un miembro del equipo puede asociar su vuelo al programa de la empresa, y el socio titular de la tarjeta puede comprar por Expedia o directamente en su cuenta | [R 48:08] | Explícito. Cómo se decide cada caso: Por confirmar |
| d | Un mismo vuelo podría acumular a la vez en el programa de la empresa y en la cuenta personal del viajero | Insumo de investigación | Por confirmar (D-T6-05) |
| e | Choca con D4: la rama personal queda fuera del alcance inicial, pero hoy Daniel la revisa | [R 51:19], [S 38:32–39:26] | Por confirmar (D-T6-08) |
| f | Falta saber qué tarjetas tiene cada titular | [LLC L126] | Por confirmar. En este repositorio solo se documenta el rol |

### RC-10 — Confirmar que hubo puntos; la cantidad es opcional

**Enunciado.** Lo prioritario es confirmar, en la cuenta que corresponde, que el vuelo generó puntos. Capturar la cantidad sería útil, pero no es prioritario [S 44:35]. — Explícito

**Huecos**

| # | Hueco | Fuente | Etiqueta |
|---|---|---|---|
| a | Qué cuenta como «confirmado». En la sesión fue una línea de actividad con la fecha y el recorrido del vuelo | [S 39:26] | Explícito el ejemplo. El criterio general: Sin material de Daniel. ¿Basta con que aparezca el vuelo o deben aparecer los puntos acreditados? |
| b | Cuándo se comprueba. Miki propuso esperar alrededor de una semana desde el vuelo. No se observó ningún plazo | [R 45:22] | Por confirmar (D-T6-03) |
| c | Dónde queda la confirmación. No se vio registrarla. La columna de puntos del Excel queda vacía en T4, y Daniel piensa en una línea de puntos en el ERP | [LLC L76], [S 39:26–39:50] | Por confirmar (D-T6-04) |
| d | Tensión con el entregable de Miki: un informe con las millas de cada programa exige cantidades y saldos | [R 47:26] | Inferido (D-T6-12) |
| e | Fabián propuso llevar un acumulado interno, con el proveedor como fuente de verdad | [R 47:50] | Explícito. Si se adopta: Por confirmar |

### Otras reglas mencionadas, todavía sin número

| # | Regla | Fuente | Etiqueta |
|---|---|---|---|
| T6-a | En American Airlines se hacen dos chequeos: la cuenta de la empresa y la personal | [S 40:58] | Explícito |
| T6-b | El asistente informa solo las reservas nuevas desde la última revisión | [S 36:39] | Explícito como comportamiento. Como regla: Inferido |
| T6-c | Daniel inicia la sesión; el asistente nunca recibe credenciales | [S 28:27] | Explícito |
| T6-d | Si faltan millas alrededor de una semana después del vuelo, se avisa a Daniel | [R 45:22] | Explícito como propuesta de Miki. No observada |
| T6-e | Si un programa no existe, se crea con aprobación | [R 45:22] | Explícito como propuesta de Miki. No observada |
| T6-f | Se empieza solo con el programa de Inflight LLC; los personales, después (D4) | [R 51:19] | Explícito |

## 7. Datos

| Fuente | Campos conocidos | Cómo se obtiene hoy | Sensibilidad | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Excel financiero, pestaña de tarjetas | Fecha, descripción, importe, titular y tarjeta; categoría de pasajes aéreos; columna «Points & Rewards» | La llena T4, salvo la columna de puntos | Confidencial: importes (D1). Titular, solo por rol | [S 26:22], [LLC L76], [LLC L101], [LLC L126] | Explícito. Que T6 parta de esta pestaña: Inferido |
| Expedia, viajes | Reservas actuales y pasadas | El asistente, con la sesión de Daniel | Datos de viaje de personas | [S 28:44–29:33] | Explícito |
| Expedia, recibo | Aerolínea, número de ticket, número de itinerario, viajero y recorrido | El asistente | Los identificadores nunca van al repositorio. Datos personales de viaje | [S 29:57–30:15] | Explícito |
| Resumen del asistente | Tipo de reserva (vuelo u hotel), persona, importe, fecha y recorrido | El asistente | Igual que la anterior | [S 36:39–37:07] | Explícito |
| Registro del asistente de reservas ya revisadas | Sin material de Daniel | — | Por confirmar | [S 36:39] | Explícito que existe. Contenido y ubicación: Sin material de Daniel. ¿Dónde guarda el proyecto lo que ya revisó? |
| American Airlines, cuenta empresarial | Viajes por viajero, filtro de periodo, actividad | Daniel, como administrador, con un código que llega por correo | Datos de viaje. Acceso con segundo factor | [S 31:01–32:09], [S 38:16] | Explícito |
| Cuentas personales de programas | Actividad por fecha y recorrido; puntos del vuelo | Daniel, con autorización del titular o con una contraseña guardada | Alta: cuenta personal de una persona. Fuera del alcance inicial por D4 (RG-07) | [S 38:32–39:26], [S 42:11–43:23] | Explícito |
| Registro de usuarios de los programas | Usuarios de cada programa | Archivo de Daniel | Alta. No se pide su contenido; solo su estructura, sin datos | [S 42:34] | Explícito. Contenido: Por confirmar |
| Correo de cada titular | Códigos de acceso | Le llegan a la persona | Alta: segundo factor. Nunca se pide ni se reenvía (RG-06) | [S 31:01–31:26] | Explícito |

**Manejo de los datos**

- Los datos reales se comparten solo con Natalia, por un canal privado, y se guardan solo en `fuentes/`. En la documentación queda la estructura, nunca una cifra (levantamiento). — Explícito
- Nunca se piden contraseñas ni códigos de acceso (RG-06). — Explícito
- Los puntos personales conviven con los de la empresa. Se separan por entidad (RG-07, [R 48:08]). — Explícito

## 8. Controles y excepciones observados

### Controles

| Control | Quién | Fuente | Etiqueta |
|---|---|---|---|
| Contrasta cada cargo de vuelo con el recibo del itinerario | Daniel | [S 29:33–30:32] | Explícito |
| Confirma los puntos directamente en la cuenta que corresponde | Daniel | [S 44:35] | Explícito |
| Revisa las dos cuentas en American Airlines | Daniel | [S 40:58] | Explícito |
| Inicia la sesión él mismo, sin dar credenciales al asistente | Daniel | [S 28:27] | Explícito |
| Revisa solo las reservas nuevas desde la última revisión | Asistente | [S 36:39] | Explícito. Que eso evite revisar dos veces: Inferido |

### Excepciones

| Excepción | Qué hizo Daniel | Frecuencia | Fuente | Etiqueta |
|---|---|---|---|---|
| Un cargo que parecía de vuelo no tenía reserva en Expedia | Lo descartó a criterio | Por confirmar | [S 37:23] | Explícito |
| Vuelo comprado en Expedia que va a una cuenta personal | Lo buscó en la cuenta personal | Por confirmar | [S 30:32–31:01] | Explícito |
| Viajero sin viajes en la cuenta empresarial | Pasó a la cuenta personal | Por confirmar | [S 31:46], [S 37:45] | Explícito |
| Cuenta que pide un código enviado al correo de otra persona | Pidió la autorización | Por confirmar | [S 31:01–31:26], [S 38:32] | Explícito |
| Contraseña no guardada | Tuvo que pedir las credenciales a otra persona | Por confirmar | [S 43:23] | Explícito |
| Vuelo del socio titular de la tarjeta en una aerolínea sin cuenta de la empresa (Avianca) | Lo buscó en el programa de esa aerolínea | Por confirmar | [S 41:46–42:11] | Explícito |
| Reserva de hotel en el resumen del asistente | No se vio qué hace con ella | Por confirmar | [S 36:52] | Explícito. Cómo la trata: Sin material de Daniel (D-T6-09) |
| Vuelo sin puntos | No se observó | Por confirmar | — | Sin material de Daniel (D-T6-03) |

## 9. Relación con otras tareas

### T4: categorización en el Excel financiero

- American Airlines va siempre a la categoría de pasajes aéreos. Sus cargos pequeños pueden ir a servicios de viaje, pero nunca a transporte terrestre [LLC L101]. — Explícito. T6 hereda esa categoría para reconocer los cargos de vuelo. — Inferido
- En las filas nuevas de la pestaña de tarjetas, la columna «Points & Rewards» queda vacía [LLC L76], [LLC L126]. — Explícito. Es el lugar natural para el resultado de T6, pero no se sabe si alguien la llena ni cómo. — Inferido; Por confirmar (D-T6-04)
- Un cargo nuevo de Expedia o de American Airlines sigue generando una pregunta a Daniel cuando el comercio ya tiene filas marcadas en amarillo. Ninguno de los dos está en la lista de comercios que se marcan en naranja sin preguntar [LLC L86]. — Explícito. Que esas marcas tengan que ver con la revisión de vuelos: Por confirmar
- El asistente de T4 confunde a veces tiquete de vuelo con servicios de vuelo [S 16:17–16:46]. — Explícito. Si eso pasa, T6 puede no ver un vuelo. — Inferido
- Las columnas de titular y de tarjeta del Excel aportan el dato que necesita RC-9 [LLC L126]. — Inferido
- Daniel identifica en el Excel sobre todo los vuelos de Expedia y de American Airlines [S 26:22]. — Explícito

### T9: vuelos cancelados y reembolsos

- Usan la misma fuente: el itinerario de Expedia muestra también los vuelos cancelados [S 45:01]. — Explícito
- Un vuelo pagado lleva a T6. Si ese vuelo se cancela, lleva a T9, y no debería figurar en T6 como vuelo sin puntos. — Inferido (D-T6-13)
- Si un reembolso llega como crédito para otro viaje, el vuelo nuevo podría no generar un cargo en la tarjeta. Entonces T6 no lo vería, si parte de los cargos. — Inferido; Por confirmar (D-T9-11)

### T11: reembolso de viajes por proyecto

- La revisión de los viajes de Las Vegas, con sus pestañas en el Excel, pertenece a T11, no a T6 [LLC L302–L304]. — Explícito
- T11 resume por PO los gastos de cada viaje, incluidos los tiquetes [S 06:01], [S 06:58]. — Explícito. Los vuelos de un proyecto también deberían generar puntos en la cuenta que corresponda. Hoy T6 no distingue los vuelos de proyecto. — Inferido

### T7: facturas y recibos

- Daniel ofreció documentar su flujo de Expedia en un MD (A5) cuando se hablaba de facturas y recibos [R 01:00:32]. — Explícito. Es el mismo proyecto de Expedia que se vio en T6. — Inferido. Así, un solo pedido sirve a T6, T7 y T9.

## 10. Dudas

| ID | Duda | Conecta con | Se resuelve con | Estado |
|---|---|---|---|---|
| D-T6-01 | Qué dispara cada revisión, cada cuánto se hace y cuántos vuelos se revisan en un periodo normal | E-8, P-09 | Daniel, en la sesión corta | Abierta |
| D-T6-02 | Lista completa de programas y cuentas: si son de la empresa o de una persona, quién las administra, cuál es el producto exacto de «Advantage» y qué aerolíneas agrupa | P-08, E-9, P-28 | Lista de cuentas de Daniel | Abierta |
| D-T6-03 | Qué hace Daniel si un vuelo no generó puntos: cuánto espera, si reclama y a quién avisa | E-9 | Daniel, caso T6-4 | Abierta |
| D-T6-04 | Dónde se registra el resultado (columna de puntos del Excel, ERP o ningún sitio) y quién llena esa columna | E-11, P-29 | Daniel; Fabián, para el ERP | Abierta |
| D-T6-05 | Excepciones de RC-9: orden de los dos chequeos, vuelos en aerolíneas donde la empresa no tiene cuenta, y si un vuelo puede acumular a la vez en la cuenta de la empresa y en la personal | E-9 | Daniel, casos T6-2 y T6-3 | Abierta |
| D-T6-06 | Cargos de vuelo sin reserva en Expedia: cómo se distinguen de las compras directas a la aerolínea y cómo se revisan estas | E-12 | Daniel, caso T6-4 | Abierta |
| D-T6-07 | Qué contiene el proyecto de Expedia (instrucciones, registro de reservas revisadas, código) y qué decide el asistente y qué decide Daniel | E-12, E-13, AS-1 | Material de Daniel | Abierta |
| D-T6-08 | Alcance frente a D4: si las cuentas personales entran en IFCORE-619 o esperan al módulo de gastos personal | P-25, RG-07 | Miki y Daniel | Abierta |
| D-T6-09 | Si los hoteles y las plataformas de viaje entran en T6 | P-08, P-25 | Miki y Daniel | Abierta |
| D-T6-10 | Cómo acceder sin compartir credenciales, y qué estructura tiene el registro de usuarios (sin sus datos) | P-28, P-30, RG-06 | Daniel y Miki | Abierta |
| D-T6-11 | Qué vía de consulta de Expedia es compatible con sus condiciones de uso | P-31 | Fabián y Miki | Abierta |
| D-T6-12 | Qué se entrega: una confirmación de sí o no (RC-10) o un informe con las millas de cada programa (propuesta de Miki) | P-25 | Miki y Daniel | Abierta |
| D-T6-13 | Si los vuelos cancelados se excluyen de T6, y si sus puntos se revierten | D-T9-11, E-9 | Daniel | Abierta |

## 11. Guion de la sesión corta

### Formato

- La sesión es común a T6 y T9: de 30 a 45 minutos, grabada y solo sobre estas dos tareas. Daniel comparte pantalla y trabaja con casos reales. — Explícito (decisión de Natalia)
- Al empezar, Daniel da su consentimiento para grabar. También queda por escrito, igual que el de la sesión del 2026-12-09, que sigue pendiente ([guía](../../02-entendimiento/guia-observacion-daniel.md)). — Explícito
- No se dictan, muestran ni anotan contraseñas, códigos ni números de cuenta, de tarjeta, de ticket o de reserva. Los datos reales quedan solo en `fuentes/`. — Explícito (RG-06, levantamiento)

### Reparto del tiempo

| Bloque | Minutos | Contenido |
|---|---|---|
| Apertura | 0–3 | Consentimiento y objetivo |
| T6 | 3–22 | Casos T6-1 a T6-4 |
| T9 | 22–37 | Casos de T9 (ver su [expediente](../T9-vuelos-cancelados/1-entendimiento.md)) |
| Cierre | 37–45 | Artefactos y próximos pasos |

### Qué observar

- Desde dónde empieza: el Excel, el resumen del asistente u otra fuente (D-T6-01).
- Qué le pide exactamente al proyecto de Expedia y qué recibe (D-T6-07).
- Cómo decide la cuenta: por la tarjeta, el viajero, la aerolínea o el canal de compra (RC-9, D-T6-05).
- Qué hace cuando no encuentra puntos (D-T6-03) y dónde deja el resultado (D-T6-04).
- Qué decide el asistente y qué decide Daniel (E-12).
- En cada paso, preguntar: «¿qué pasa si el dato falta, llega tarde o está mal?».
- En cada regla, preguntar: «¿hay otra opción?».

### Casos para recorrer

| # | Caso | Qué pone a prueba | Tipo |
|---|---|---|---|
| T6-1 | Vuelo reciente de American Airlines, comprado por Expedia con la tarjeta de un miembro del equipo | La rama de empresa de RC-9; el cruce de reserva y cargo | Normal |
| T6-2 | Vuelo reciente del socio titular de la tarjeta, comprado por Expedia | La rama personal de RC-9; D4; el acceso | Normal |
| T6-3 | Vuelo en una aerolínea donde la empresa no tiene cuenta | El hueco b de RC-9 | Excepcional |
| T6-4 | Vuelo que sigue sin puntos más de una semana después, o cargo de aerolínea sin reserva en Expedia | RC-10; qué se hace si no hay puntos; las compras directas | Excepcional |

Daniel elige los casos. En el repositorio solo se anota el identificador del caso (T6-1…), sin sus datos. — Explícito (levantamiento)

### Artefactos que pedir

| Artefacto | Para qué | Cómo se entrega |
|---|---|---|
| Lista de cuentas de puntos: programa, si es de la empresa o de una persona (por rol), quién la administra, cómo se entra y adónde llega el código. Sin contraseñas, códigos ni números de socio | P-08, P-28, E-9 (T6) | Por un canal privado, a `fuentes/` |
| Instrucciones del proyecto de Expedia: instrucciones, MD, blueprint, código y registro de reservas revisadas | AS-1, A5, E-12, E-13 (T6 y T9) | Igual. Se congelan con su huella al llegar |
| Una ejecución reciente del proyecto de Expedia, grabada o en captura del resumen | Ver qué devuelve el proyecto (T6) | Igual |
| Captura de la actividad de un vuelo en un programa, sin el número de socio | Saber qué cuenta como «confirmado» (T6) | Igual |
| Ejemplos de avisos de cancelación: un correo del socio titular de la tarjeta y una notificación de Expedia | E-10, P-11 (T9) | Igual, con la autorización del titular del correo |

### Después de la sesión

- Actualizar las secciones 3 a 8 y cerrar las dudas que se hayan respondido.
- Anotar en la [bitácora](../../00-bitacora.md) y en la sección 12 qué se validó y qué se corrigió.

## 12. Registro de validación

| Fecha | Quién valida | Qué se validó (sección, regla o paso) | Casos recorridos | Resultado | Correcciones | Incidencias abiertas aceptadas por escrito |
|---|---|---|---|---|---|---|
| | | | | | | |

