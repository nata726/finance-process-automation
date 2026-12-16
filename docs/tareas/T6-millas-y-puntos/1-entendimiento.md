---
tipo: entendimiento
estado: borrador
fecha: 2026-12-14
tarea: T6
---

# T6 — Revisión de millas y puntos de los vuelos: entendimiento

**Estado:** borrador · **Fecha:** 2026-12-14 (primera versión: 2026-12-11)

## Para validar

- **Qué es:** comprobar, vuelo por vuelo, que cada vuelo pagado generó puntos en el programa de fidelidad que corresponde, entrando en Expedia y en la cuenta de puntos de cada aerolínea [S 25:58], [S 44:35]. — Explícito
- **Disparador:** en la sesión fue una tarea del correo del día que Daniel reservó para mostrarla [S 24:58–25:34]. — Inferido. El disparador habitual y la frecuencia: Por confirmar (P-T6-02).
- **Salida:** el vuelo queda «chequeado», con el canal de compra y los puntos generados [S 40:37]. No se anota en ningún sitio: el registro no se ha empezado a implementar [S 39:26]. — Explícito. Dónde debería quedar: Por confirmar (P-T6-04).
- **Qué debe confirmar Daniel:** (1) que la sección 3 describe lo que hace hoy; (2) qué hace cuando un vuelo no tiene puntos; (3) cómo se ve un vuelo con puntos en la cuenta de la empresa, que no se observó; (4) si RC-9 y RC-10 son criterios que ya aplica o los que le pondría a un agente; (5) los supuestos del [modelo](2-modelo.md).
- **Cómo:** por mensajes, en tres tandas cortas sobre el proceso actual y una pregunta posterior sobre el modelo propuesto, y con una grabación de pantalla de dos casos (sección 10).

Expediente de la fase 1 de la [metodología](../../00-metodologia.md) para la tarea T6 del [inventario](../../02-entendimiento/inventario-de-tareas.md), dentro del ticket [IFCORE-619](../../02-entendimiento/IFCORE-619-levantamiento.md). Lo valida Daniel. El modelo propuesto, sin validar, está en [2-modelo.md](2-modelo.md).

**Cómo leer este documento**

- **Fuentes:**
  - `[S mm:ss]`: [sesión de observación del 2026-12-09](../../02-entendimiento/sesiones/2026-12-09-observacion.md);
  - `[R mm:ss]`: [reunión de arranque del 2026-12-09](../../01-contexto/2026-12-09-reunion-arranque.md);
  - `[LLC Lnn]`: línea de la guía de la LLC que envió Daniel, que no se versiona.
- **Códigos:**
  - P-xx: [preguntas abiertas](../../01-contexto/preguntas-abiertas.md); P-T6-xx y P-T6-Mxx: preguntas de esta tarea para Daniel y para Miki (sección 10);
  - E-xx: [levantamiento](../../02-entendimiento/IFCORE-619-levantamiento.md); RG-xx: [riesgos](../../03-restricciones-y-riesgos/riesgos-iniciales.md);
  - D1 a D7 y A5: decisiones y encargos de la reunión; AS-1: acuerdos de la sesión;
  - R-T6-xx, H-T6-xx, C-T6-xx y S-T6-xx: reglas, huecos, controles y supuestos del [modelo](2-modelo.md).
- **Etiquetas:**
  - **Explícito:** se dijo o se vio.
  - **Inferido:** se deduce de lo dicho.
  - **Por confirmar:** no hay fuente suficiente; lleva la pregunta que lo resuelve.
- **Tres capas, siempre separadas:**
  - **Capa A, sección 3:** lo que Daniel hizo en la sesión o describió como su práctica actual.
  - **Capa B, sección 4:** lo que Daniel, Miki o Fabián le pedirían a un agente. No es práctica observada.
  - **Capa C, sección 5:** hipótesis de la investigación externa. Es insumo para preguntar; no describe el proceso de Daniel.
- **Datos:**
  - no hay cifras, importes ni números de cuenta, de tarjeta, de ticket, de itinerario o de reserva, ni direcciones de correo;
  - las personas que no son Daniel, Miki, Fabián o Natalia se nombran por su rol;
  - «el socio» es el socio titular de la tarjeta que aparece en RC-9.

## 1. Propósito y alcance

**Propósito:**
- describir cómo comprueba hoy Daniel que cada vuelo pagado generó puntos en el programa que corresponde;
- separar lo observado de lo que se le pediría a un agente y de lo que viene de la investigación;
- dejar las preguntas, por mensaje, que cierran los huecos.

**Qué es T6**

- Miki la planteó así: con muchos gastos de vuelos al mes, comprobar si todos quedaron asociados a los programas de fidelidad. Es trabajo manual y de detalle [R 45:22]. — Explícito
- Según Daniel, la única forma de revisarlo es entrar en cada proveedor donde hay una cuenta de fidelidad [S 25:58]. — Explícito
- Para Daniel, lo prioritario es confirmar que el vuelo generó puntos en la cuenta que corresponde. La cantidad sería útil, pero no es prioritaria [S 44:35]. — Explícito. Lo dijo al describir lo que esperaría de un agente (capa B).
- En el ticket, T6 corresponde a los «vuelos» (levantamiento, «Qué cubre el ticket»). — Inferido ([P-25](../../01-contexto/preguntas-abiertas.md))

**Alcance**

| Tema | Situación | Fuente | Etiqueta |
|---|---|---|---|
| Proceso actual tal como se observó: Expedia con el asistente y cuentas de aerolíneas a mano | Dentro | [S 25:58–44:35], [S 53:58–54:17] | Explícito |
| Programa de fidelidad de Inflight LLC | Dentro. Se empieza solo por él (D4) | [R 51:19] | Explícito |
| Cuentas personales de puntos | D4 las deja para cuando exista el módulo de gastos personal; en la sesión, Daniel revisó la cuenta personal del socio | [R 51:19], [S 38:32–39:26] | Por confirmar (D-T6-08, P-T6-M02) |
| Hoteles y plataformas de viaje | Miki los incluyó en el informe que pidió; el resumen del asistente también trae hoteles | [R 47:26], [S 36:52] | Por confirmar (D-T6-09) |
| Vuelos cancelados y sus reembolsos | Se tratan en [T9](../T9-vuelos-cancelados/1-entendimiento.md). Daniel los presentó dentro del mismo tema de los puntos; la separación es una decisión del análisis | [S 45:01–47:48] | Inferido |
| Proceso futuro y diseño de la solución | Fuera: son las fases 2 y 3. El [modelo](2-modelo.md) describe el proceso actual | [Metodología](../../00-metodologia.md) | Explícito |

## 2. Estado del conocimiento

| Material | Estado | Qué aporta | Fuente | Etiqueta |
|---|---|---|---|---|
| Sesión de observación | Disponible | Lo observado (capa A) y lo que Daniel le pediría a un agente (capa B) | [S 24:58–47:48], [S 50:29–55:58] | Explícito |
| Reunión de arranque | Disponible | Propuestas de Miki y de Fabián, programa principal, decisión D4 | [R 45:22–53:14] | Explícito |
| Lista de programas de fidelidad | Daniel dijo que la tiene; no recibida | Qué cuentas existen y de quién son | [R 47:42–47:49] | Explícito que existe. Contenido: Por confirmar (P-T6-09) |
| Instrucciones, blueprint y código del proyecto de Expedia del asistente de Daniel | No recibidos | Las reglas reales del asistente | AS-1; A5 [R 01:00:32]; [P-35](../../01-contexto/preguntas-abiertas.md) | Por confirmar (P-T6-11) |
| Guía de la LLC (T4) | Recibida | Solo menciones indirectas: las columnas «Action» y «Points & Rewards», que T4 deja vacías; la pregunta a Daniel por los cargos de Expedia y American Airlines; la categoría de pasajes aéreos | [LLC L76], [LLC L86], [LLC L101], [LLC L126] | Explícito |
| Las otras tres guías de Daniel | Recibidas | No tratan T6 | Lectura de las guías, 2026-12-14 | Explícito |
| Investigación sobre el acceso a programas de fidelidad y a Expedia | Borrador | Hipótesis (capa C) | [Acceso a programas](../../../investigacion/plataformas/acceso-programas-fidelidad.md), [acceso a Expedia](../../../investigacion/plataformas/acceso-reservas-expedia.md) | Por confirmar |
| Validación con Daniel | Por mensajes, sin reunión, con una grabación corta de dos casos | Cierra los huecos de las secciones 3 y 9 | Plan de validación, decisión de Natalia del 2026-12-11 | Explícito |

**Qué significa para este documento**

- Todo lo descrito sale de ver a Daniel una sola vez, mientras explicaba. Él mismo aclaró que el recorrido buscaba mostrar cómo revisaría el agente los puntos en cada plataforma [S 44:10]. — Explícito. Por eso es más una demostración que una ejecución real. — Inferido
- **La rama de la cuenta de empresa no se observó con un caso positivo.** Daniel recorrió esa cuenta sabiendo que el vuelo no estaría ahí [S 31:35]. Es la única rama que D4 deja dentro del alcance [R 51:19]. — Explícito
- **Anotar los puntos no se ha implementado.** Daniel dijo que registrar los puntos de cada vuelo no se ha empezado a implementar [S 39:26]. — Explícito. Si se confirma, no hay historial de verificaciones pasadas con el que armar el conjunto de referencia de la fase 2 ([metodología](../../00-metodologia.md), «Qué significa reproduce casos reales»). — Inferido; Por confirmar (P-T6-04)
- RC-9, RC-10 y los «dos chequeos» salen del tramo en que Daniel describe lo que le pediría a un agente [S 40:37–44:35]. Van en la capa B, no como reglas observadas. — Explícito
- Las horas de la sesión no son línea base. No se ha medido el tiempo que lleva T6 (P-09; sección 8). — Explícito

## 3. Capa A — Lo que Daniel hace hoy

### 3.1 Disparador, frecuencia y volumen

| Aspecto | Lo que se sabe | Fuente | Etiqueta |
|---|---|---|---|
| Origen del encargo | El punto de «rewards» estaba en un correo de Miki y se trató en la reunión | [R 00:09–01:25], [R 45:22] | Explícito |
| Disparador en la sesión | Daniel repasó las tareas del correo del día y dijo que esta la estaba guardando para la sesión | [S 24:58–25:34] | Explícito lo dicho. Que fuera una tarea de ese correo: Inferido |
| Disparador habitual | Miki envía cada mañana a Daniel un correo con tareas [R 01:01:00], [S 56:58]. No se dijo si T6 sale siempre de ahí | — | Por confirmar (P-T6-02) |
| Frecuencia | No se dijo. El asistente informa las reservas nuevas desde la última revisión, lo que apunta a revisiones periódicas | [S 36:39] | Inferido; Por confirmar (P-T6-02) |
| Volumen | Miki dio un ejemplo de gastos de vuelos en un mes; el valor no se copia | [R 45:22] | Explícito el ejemplo. El volumen real: Por confirmar (sección 8) |
| Tiempo que lleva | Sin medir | P-09 | Por confirmar (sección 8) |

### 3.2 Roles

| Rol | Qué hace en T6 hoy | Fuente | Etiqueta |
|---|---|---|---|
| Daniel | Dueño del proceso. Elige el cargo, inicia sesión en Expedia, pide la revisión al asistente, decide qué cuenta mirar y confirma los puntos | [S 26:50–40:37] | Explícito |
| Asistente de IA de Daniel (proyecto de Expedia) | Abre Expedia con la sesión de Daniel, recorre los viajes y los recibos, informa las reservas nuevas y busca el cargo que Daniel le indica | [S 27:15–29:33], [S 36:39–37:23] | Explícito |
| El socio | Viajero en los dos vuelos que se revisaron; tiene cuentas personales de puntos | [S 30:32], [S 38:16], [S 41:46] | Explícito |
| Titulares de cuentas | En American Airlines, cada persona maneja su cuenta individual. No se dijo quién autoriza el acceso de Daniel | [S 38:16] | Explícito. Quién autoriza: Por confirmar (P-T6-08) |
| Otros miembros del equipo | Compran vuelos y pueden asociarlos al programa de la empresa | [R 48:08] | Explícito |

### 3.3 Sistemas y accesos

| Sistema | Uso en T6 | Quién accede y cómo | Fuente | Etiqueta |
|---|---|---|---|---|
| Expedia | Viajes reservados y pasados, y el recibo de cada reserva | Daniel inicia sesión en su navegador y la deja abierta; el asistente navega con esa sesión y no recibe credenciales | [S 27:15–28:59] | Explícito |
| Programa principal de la empresa | Daniel lo llamó «Advantage» y dijo que agrupa varias aerolíneas | — | [R 48:08] | Explícito. Producto exacto y aerolíneas: Por confirmar (P-T6-09) |
| American Airlines, cuenta de empresa | Viajes agendados con la cuenta de la empresa, con filtro de periodo | Daniel tiene acceso de administrador a la cuenta principal. La página pide siempre un código que llega al correo de una persona | [S 31:01–31:46], [S 38:16] | Explícito. A quién llega el código: Por confirmar (P-T6-08). Tramo ilegible [S 31:46–32:09] |
| American Airlines, cuenta personal del socio | Actividad de puntos por fecha | Daniel entró. Dijo que normalmente le tocaría pedir una autorización, y que esta vez no se la pidieron (tramo ambiguo) | [S 38:32–39:26] | Explícito |
| Programa de fidelidad de Avianca | Intento de buscar un vuelo del socio | No había contraseña guardada; Daniel dijo que tendría que pedir las credenciales | [S 42:11–43:23] | Explícito |
| Iberia y otras aerolíneas | Revisión manual, fuera del asistente | Daniel | [S 53:58–54:17] | Explícito. Si son cuentas de la empresa o personales: Por confirmar (P-T6-09) |
| Excel financiero | Daniel identifica en él, sobre todo, los vuelos de Expedia y de American Airlines | Daniel | [S 26:22] | Explícito; la frase está fragmentada. Qué pestaña y qué columnas: Por confirmar (P-T6-02) |
| Registro de usuarios de los programas | Un Excel que Daniel está armando para poner los usuarios de todos los programas | Daniel | [S 42:34], [S 54:17] | Explícito. Está en construcción, no en uso |
| Correo | Llegan los códigos de acceso. Al buzón que Daniel abre llegan también reservas de otros viajeros | Cada titular; Daniel | [S 31:26], [S 46:29] | Explícito. Si Daniel usa esos correos en T6: Por confirmar (P-T6-12) |
| ERP, módulo de gastos | No se usa hoy en T6 | — | [S 39:26–39:50] | Inferido. Daniel lo menciona como idea (capa B) |

### 3.4 Diagrama descriptivo

Muestra solo lo que se vio el 2026-12-09 o lo que Daniel describió como su práctica. No es el proceso futuro. Las ramas que no se vieron llevan `(falta P-T6-xx)`.

```mermaid
flowchart TB
    subgraph carrilDaniel ["Daniel"]
        inicio(["Inicio"])
        elegirCargo["Elegir cargo de vuelo (falta P-T6-02)"]
        abrirSesion["Iniciar sesión en Expedia"]
        pedirRevision["Pedir revisión al asistente"]
        decReserva{"¿El cargo tiene reserva en Expedia?"}
        descartarCargo["Descartar el cargo (falta P-T6-07)"]
        decAerolinea{"¿Es de American Airlines?"}
        revisarEmpresa["Revisar cuenta de empresa (falta P-T6-01)"]
        decEnEmpresa{"¿Está el vuelo en la empresa?"}
        revisarPersonal["Revisar cuenta personal del viajero"]
        entrarPrograma["Entrar al programa de la aerolínea"]
        decClave{"¿Hay contraseña guardada?"}
        pedirCredenciales["Pedir credenciales al titular (falta P-T6-08)"]
        decPuntos{"¿El vuelo tiene puntos?"}
        darChequeado["Dar el vuelo por chequeado (falta P-T6-04)"]
        actuarSinPuntos["Actuar sin puntos (falta P-T6-03)"]
        fin(["Fin"])
    end
    subgraph carrilAsistente ["Asistente de IA de Daniel"]
        abrirExpedia["Abrir Expedia con la sesión"]
        recorrerViajes["Recorrer viajes y recibos"]
        informarNuevas["Informar reservas nuevas y el cargo"]
    end
    subgraph carrilSistemas ["Sistemas"]
        excelFinanciero["Excel financiero"]
        expedia["Expedia"]
        cuentaEmpresa["American Airlines, cuenta de empresa"]
        correoCodigo["Correo con código de acceso"]
        cuentaPersonal["Programa personal de la aerolínea"]
    end
    inicio --> elegirCargo
    elegirCargo -.->|"Consulta cargos"| excelFinanciero
    elegirCargo --> abrirSesion
    abrirSesion --> pedirRevision
    pedirRevision -->|"Da acceso al navegador"| abrirExpedia
    abrirExpedia --> recorrerViajes
    recorrerViajes -.->|"Lee viajes y recibos"| expedia
    recorrerViajes --> informarNuevas
    informarNuevas -->|"Entrega el resumen"| decReserva
    decReserva -->|"No"| descartarCargo
    descartarCargo --> fin
    decReserva -->|"Sí"| decAerolinea
    decAerolinea -->|"Sí"| revisarEmpresa
    revisarEmpresa -.->|"Consulta viajes"| cuentaEmpresa
    revisarEmpresa -.->|"Pide código"| correoCodigo
    revisarEmpresa --> decEnEmpresa
    decEnEmpresa -->|"Sí"| decPuntos
    decEnEmpresa -->|"No"| revisarPersonal
    revisarPersonal -.->|"Busca por fecha"| cuentaPersonal
    revisarPersonal --> decPuntos
    decAerolinea -->|"No"| entrarPrograma
    entrarPrograma -.->|"Consulta actividad"| cuentaPersonal
    entrarPrograma --> decClave
    decClave -->|"Sí"| decPuntos
    decClave -->|"No"| pedirCredenciales
    pedirCredenciales --> decPuntos
    decPuntos -->|"Sí"| darChequeado
    darChequeado --> fin
    decPuntos -->|"No"| actuarSinPuntos
    actuarSinPuntos --> fin
```

El diagrama tiene 25 nodos y pasa el revisor de Mermaid del proyecto con 0 errores.

**Notas de lectura**

- El orden empresa → personal es el que se vio [S 31:35–38:32] y el que Daniel describió como respaldo: si en la cuenta de empresa no hay millas, pasa a la personal [S 37:45]. — Explícito. Para los vuelos del socio, Daniel dijo que va directo a su cuenta personal [S 30:32]. — Explícito. El orden habitual: Por confirmar (P-T6-05)
- La decisión por la tarjeta con que se pagó (RC-9) no se dibuja: es el criterio que Daniel le pondría a un agente (sección 4). En los dos vuelos revisados, viajero y titular eran la misma persona. — Explícito
- La decisión «¿Es de American Airlines?» sale de que la empresa solo tiene cuenta en esa aerolínea [S 41:46–42:11]. — Explícito
- No se observaron: un vuelo encontrado en la cuenta de empresa, la salida «No» de la decisión de puntos, el registro del resultado ni qué pasa después con un cargo descartado. Van marcados como faltantes. — Explícito
- El carril del asistente solo cubre Expedia. Las cuentas de las aerolíneas son manuales [S 53:58–54:17]. — Explícito

### 3.5 Paso a paso observado

| n.º | Quién | Acción | Entrada | Salida | Sistema | Control o excepción | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|---|
| 1 | Daniel | Elegir un cargo de vuelo reciente para mostrar la revisión | Cargos identificados en el Excel, sobre todo de Expedia y de American Airlines | Cargo por revisar | Excel financiero | — | [S 26:22–26:50] | Explícito. Que el cargo saliera del Excel: Inferido. Pestaña y filtro: Por confirmar (P-T6-02) |
| 2 | Daniel | Iniciar sesión en Expedia y dejar la sesión abierta | Credenciales de Daniel | Sesión abierta | Expedia, en el navegador de Daniel | No da credenciales al asistente | [S 28:27] | Explícito |
| 3 | Daniel | Pedir al proyecto de Expedia que revise las transacciones y darle acceso a su navegador | Instrucción al proyecto | Ejecución del proyecto | Asistente de IA de Daniel | Instrucciones exactas: Por confirmar (P-T6-11) | [S 27:15–27:52] | Explícito |
| 4 | Asistente | Abrir Expedia y recorrer, línea por línea, los viajes reservados y los pasados | Sesión abierta | Reservas por leer | Expedia | — | [S 27:52–29:33] | Explícito |
| 5 | Asistente | Entrar en cada reserva y leer su recibo | Recibo | Aerolínea, número de ticket, número de itinerario, viajero y recorrido | Expedia | — | [S 29:33–30:15] | Explícito |
| 6 | Daniel | Confirmar con el recibo que el vuelo del cargo se compró por Expedia | Recibo y cargo | Vuelo asociado al cargo, al viajero y al recorrido | — | Busca el número de ticket en otro registro | [S 28:59–30:15] | Explícito. En este caso Daniel ya sabía que el cargo era de Expedia [S 28:59]. Contra qué registro busca el ticket: Por confirmar (P-T6-07) |
| 7 | Asistente | Informar las reservas nuevas desde la última revisión, con persona, importe y fecha, y buscar el cargo que Daniel le indicó | Reservas leídas y su registro de lo ya revisado | Resumen con vuelos y un hotel; el cargo indicado no tiene reserva en Expedia | Asistente de IA de Daniel | Solo informa lo nuevo | [S 36:39–37:23] | Explícito. Dónde guarda lo ya revisado: Por confirmar (P-T6-11) |
| 8 | Daniel | Descartar el cargo sin reserva: era otra cosa, como él sospechaba | Resultado del paso 7 | Cargo fuera de la revisión | — | Decisión a criterio de Daniel | [S 37:23] | Explícito. Qué hace después con él: Por confirmar (P-T6-07) |
| 9 | Daniel | Decidir dónde buscar: el vuelo era del socio, en American Airlines | Viajero y aerolínea | Cuenta por revisar | — | Para los vuelos del socio va directo a su cuenta personal | [S 30:32] | Explícito. Si decide por el viajero o por la tarjeta: Por confirmar (P-T6-05) |
| 10 | Daniel | Mostrar la cuenta de empresa en American Airlines, sabiendo que el vuelo no estaría ahí. Un primer filtro de periodo no devuelve viajes; después elige un periodo más amplio | Periodo | Sin viajes | American Airlines, cuenta de empresa | La página pide siempre un código que llega al correo de una persona | [S 31:01–32:09] | Explícito. El resultado del periodo ampliado no se distingue (tramo ilegible). Caso positivo: no observado (P-T6-01) |
| 11 | Daniel | Pasar a la cuenta personal si en la de empresa no hay millas | Resultado del paso 10 | Cuenta personal por revisar | — | Regla de respaldo | [S 37:45] | Explícito; la describió con un caso supuesto |
| 12 | Daniel | Entrar a la cuenta personal del socio | — | Acceso a la cuenta | American Airlines, cuenta personal | Normalmente pediría una autorización; esta vez no se la pidieron | [S 38:16–38:32] | Explícito; el tramo es ambiguo |
| 13 | Daniel | Buscar el vuelo por su fecha y comprobar que hay puntos asociados a ese recorrido | Fecha y recorrido | Sí, hay puntos | American Airlines, cuenta personal | Confirma en la cuenta del programa | [S 38:58–39:26] | Explícito |
| 14 | Daniel | Dar el vuelo por chequeado: canal de compra y puntos generados | Pasos 6 y 13 | Vuelo chequeado, sin anotar | — | No queda registro | [S 39:26], [S 40:37] | Explícito |
| 15 | Daniel | Segundo vuelo: uno del socio en Avianca. Como la empresa solo tiene cuenta en American Airlines, intenta entrar al programa de Avianca | Viajero y aerolínea | Sin acceso | Programa de Avianca | Sin contraseña guardada; tendría que pedir las credenciales | [S 41:46–43:23] | Explícito |
| 16 | Daniel | Cerrar la demostración sin encontrar el vuelo de Avianca | — | Sin resultado | — | — | [S 44:10] | Explícito; el tramo es parcialmente ilegible |

### 3.6 Controles y excepciones observados

**Controles**

| Control | Quién | Fuente | Etiqueta |
|---|---|---|---|
| Contrasta el cargo con el recibo del itinerario: aerolínea, ticket, viajero y recorrido | Daniel | [S 29:57–30:15] | Explícito |
| Confirma los puntos en la cuenta del programa, por fecha y recorrido | Daniel | [S 39:26] | Explícito |
| Inicia la sesión él mismo y no da credenciales al asistente | Daniel | [S 28:27] | Explícito |
| Informa solo las reservas nuevas desde la última revisión | Asistente | [S 36:39] | Explícito. Que eso evite revisar dos veces: Inferido |
| Busca en Expedia el cargo que Daniel le indica y dice si tiene reserva | Asistente | [S 37:07–37:23] | Explícito |

**Excepciones**

| Excepción | Qué hizo o dijo Daniel | Frecuencia | Fuente | Etiqueta |
|---|---|---|---|---|
| Un cargo que parecía de vuelo no tenía reserva en Expedia | Lo descartó: era otra cosa | Por confirmar | [S 37:23] | Explícito |
| Vuelo comprado en Expedia que va a la cuenta personal del socio | Lo buscó y lo encontró en la cuenta personal | Por confirmar | [S 30:32], [S 39:26] | Explícito |
| El vuelo no está en la cuenta de empresa | Pasa a la cuenta personal | Por confirmar | [S 31:35], [S 37:45] | Explícito: una demostración y una regla descrita |
| La cuenta pide un código que llega al correo de una persona | Lo mencionó como obstáculo; en la sesión entró sin tener que pedirlo | Por confirmar | [S 31:01–31:46], [S 38:32] | Explícito |
| Contraseña no guardada | Dijo que tendría que pedir las credenciales a alguien; no lo hizo en la sesión | Por confirmar | [S 43:23] | Explícito |
| Vuelo en una aerolínea sin cuenta de la empresa (Avianca) | Intentó entrar al programa de esa aerolínea; no encontró el vuelo | Por confirmar | [S 41:46–44:10] | Explícito |
| Reserva de hotel en el resumen del asistente | No se vio qué hace con ella | Por confirmar | [S 36:52] | Explícito. Cómo la trata: Por confirmar (P-T6-14) |
| Vuelo sin puntos | No se observó | Por confirmar | — | Por confirmar (P-T6-03) |

### 3.7 Lo que no se observó

- Un vuelo de un miembro del equipo con puntos en la cuenta de la empresa, que es la rama que D4 deja dentro del alcance [S 31:35], [R 51:19]. — Explícito (P-T6-01)
- Qué hace Daniel cuando un vuelo no tiene puntos, cuánto espera y a quién avisa. — Por confirmar (P-T6-03)
- Dónde queda el resultado y quién lo recibe. Hoy no se anota [S 39:26]. — Explícito; el destino: Por confirmar (P-T6-04)
- Cómo se revisan los vuelos comprados directamente a la aerolínea, sin Expedia [R 48:08]. — Por confirmar (P-T6-07)
- Si se revisan las cuentas individuales de otros miembros del equipo. — Por confirmar (P-T6-10)
- Las esperas: acreditación de los puntos, códigos y autorizaciones. — Por confirmar (sección 8)

## 4. Capa B — Lo que se le pediría a un agente

No es práctica observada. Sale del tramo en que Daniel explica cómo lo haría un agente [S 40:37–44:35], de otros momentos de la sesión [S 33:15–33:55], [S 47:16–55:58] y de la reunión.

### 4.1 Lo que pediría Daniel

#### RC-9 — Cuenta de puntos según la tarjeta

**Enunciado.** Es «el criterio principal» que Daniel le pondría al agente: si el vuelo se pagó con la tarjeta del socio, lo más probable es que los puntos vayan a su cuenta personal; si se pagó con la tarjeta de otro miembro del equipo, deberían ir a la cuenta de la empresa en American Airlines [S 41:18]. — Explícito como criterio para un agente. Si Daniel lo aplica hoy: Por confirmar (P-T6-05)

- **Coherencia con el módulo de gastos.** «Pagado por» es el titular de la tarjeta, no quien la usó (D5) [R 34:20–34:44]. — Explícito. En el Excel, el titular está en las columnas de titular y de tarjeta [LLC L126]. — Inferido
- **Diferencia con lo observado.** En la sesión, Daniel eligió la cuenta por el viajero: «cuando es del socio» [S 30:32]. En los dos vuelos revisados, viajero y titular eran la misma persona, así que la sesión no distingue entre los dos criterios. — Inferido (P-T6-05)

| # | Hueco | Fuente | Etiqueta |
|---|---|---|---|
| a | Es probabilística («lo más probable»). Falta qué hacer si el vuelo no aparece en la cuenta esperada | [S 41:18] | Por confirmar (P-T6-05) |
| b | Solo se formuló para American Airlines, porque la empresa solo tiene cuenta ahí [S 41:46–42:11]. Pero el programa principal agrupa otras aerolíneas [R 48:08] | [S 41:46–42:11], [R 48:08] | Por confirmar (P-T6-09) |
| c | La cuenta no depende solo de la tarjeta: un miembro del equipo puede asociar su vuelo al programa de la empresa, y el socio puede comprar por Expedia o directamente en su cuenta | [R 48:08] | Explícito. Cómo se decide cada caso: Por confirmar (P-T6-06) |
| d | Choca con D4: la rama personal queda fuera del alcance inicial, pero hoy se revisa | [R 51:19], [S 38:32–39:26] | Por confirmar (P-T6-M02) |
| e | Qué tarjetas tiene cada titular. En este repositorio solo se documenta el rol | [LLC L126] | Por confirmar |

#### RC-10 — Confirmar que hubo puntos; la cantidad es opcional

**Enunciado.** Lo importante es que el agente confirme si el vuelo generó puntos, directamente en la cuenta que corresponde. Capturar la cantidad sería bueno, pero no es prioritario [S 44:35]. — Explícito como requisito para un agente

| # | Hueco | Fuente | Etiqueta |
|---|---|---|---|
| a | Qué cuenta como «confirmado». En el vuelo revisado fue una línea de actividad con la fecha y el recorrido del vuelo, con puntos | [S 39:26] | Explícito el ejemplo. El criterio general: Por confirmar (P-T6-03) |
| b | Cuándo se comprueba. Miki propuso esperar alrededor de una semana desde el vuelo; no se observó ningún plazo | [R 45:22] | Por confirmar (P-T6-03, P-T6-M03) |
| c | Dónde queda la confirmación. Hoy en ninguna parte [S 39:26]. Las columnas «Action» y «Points & Rewards» del Excel quedan vacías en T4 [LLC L76], [LLC L126] | [S 39:26], [LLC L76], [LLC L126] | Por confirmar (P-T6-04) |
| d | Diferencia con el entregable que pidió Miki (sección 4.3) | [R 47:26] | Por confirmar (P-T6-M01) |

#### Los «dos chequeos» en American Airlines

Si el agente ve un vuelo de American Airlines, hace los dos chequeos: la cuenta de la empresa y la personal [S 40:58]. — Explícito como pedido para un agente. Hoy, con el vuelo del socio, Daniel va directo a la cuenta personal [S 30:32]. — Explícito. El orden, y si se revisan las dos aunque el vuelo aparezca en una: Por confirmar (P-T6-05)

#### Otros pedidos de Daniel

| Pedido | Fuente | Etiqueta |
|---|---|---|
| Por cada vuelo, saber por qué canal se compró y qué puntos generó, y hacerlo en cada sitio donde haya cuenta | [S 40:37] | Explícito |
| Una base con todas las cuentas, para que el agente sepa dónde buscar | [S 40:58] | Explícito |
| Usar el Excel de usuarios que Daniel está armando como base para que el agente entre donde haga falta, y revisarlo con Natalia | [S 42:34], [S 54:17] | Explícito. Choca con no dar credenciales al asistente [S 28:27] y con RG-06: Por confirmar (P-T6-13, P-28) |
| Darle al agente la ruta exacta de navegación de cada sitio, para que no gaste explorando | [S 54:17] | Explícito |
| Daniel duda de cómo lo haría un agente, porque la cuenta de empresa siempre pide código | [S 31:01] | Inferido: la transcripción dice «la gente», que se lee como «el agente» |
| Que el agente funcione en otros equipos y lo pueda usar otra persona cuando Daniel no esté | [S 33:15–33:55], [S 52:38–52:54] | Explícito |
| Un solo agente para Expedia, los vuelos, los puntos y los avisos de cancelación | [S 47:16], [S 51:07] | Explícito |
| Que escriba en el Excel mientras exista y, después, en el ERP | [S 51:26] | Explícito |
| Una línea de puntos por vuelo, quizá en el ERP | [S 39:26–39:50] | Explícito como idea |
| Un apartado de puntos en el MCP de la plataforma | [S 55:45–55:58] | Explícito como idea |

### 4.2 Lo que propusieron Miki y Fabián en la reunión

| Quién | Propuesta | Fuente | Etiqueta |
|---|---|---|---|
| Miki | Que un agente compruebe que las millas de cada vuelo estén cargadas en su programa | [R 45:22] | Explícito como propuesta |
| Miki | Si un programa no existe, crearlo con aprobación | [R 45:22] | Explícito como propuesta. No observado |
| Miki | Si faltan millas alrededor de una semana después del vuelo, avisar a Daniel | [R 45:22] | Explícito como propuesta. No observado |
| Miki | Entregable: un informe de millas o puntos, también de hoteles y de Expedia, que diga cuántas millas hay en cada programa cuando se pida | [R 47:26] | Explícito |
| Miki | Empezar por el programa de Inflight LLC, que por ahora es uno, y replicar después a lo personal (D4) | [R 51:19] | Explícito |
| Fabián | Identificar los programas y consultar las millas a través del MCP de la plataforma | [R 46:37] | Explícito |
| Fabián | Llevar un acumulado interno, con el proveedor siempre como fuente de verdad | [R 47:50] | Explícito |
| Fabián y Miki | Para Expedia, una persona inicia la consulta en el navegador. Es una propuesta de Fabián que Miki aceptó en principio (D6) | [R 01:00:07–01:00:29] | Explícito |

### 4.3 Diferencia de expectativas sobre el resultado

- Miki pidió como entregable un informe con las millas de cada programa [R 47:26]. — Explícito
- Daniel puso como prioridad confirmar, vuelo por vuelo, que hubo puntos, con la cantidad como algo deseable [S 44:35]. — Explícito
- Fabián propuso un acumulado interno, con el proveedor como fuente de verdad [R 47:50]. — Explícito
- Un informe de saldos por programa exige cantidades y acceso a cada cuenta. Una confirmación por vuelo, no. — Inferido
- Lo decide Miki: pregunta P-T6-M01 (sección 10.4). — Inferido (método: Miki aprueba el modelo futuro)

## 5. Capa C — Hipótesis de la investigación (insumo)

Vienen de notas de investigación en borrador, sin validar: [acceso a programas de fidelidad](../../../investigacion/plataformas/acceso-programas-fidelidad.md) y [acceso a Expedia](../../../investigacion/plataformas/acceso-reservas-expedia.md). No describen el proceso de Daniel; sirven para formular preguntas.

| Hipótesis | Para qué sirve | Etiqueta |
|---|---|---|
| Un mismo vuelo podría acumular a la vez en el programa de empresa y en la cuenta personal del viajero. El medio de pago no prueba que haya una sola cuenta de destino | Pregunta P-T6-05; hueco del modelo | Por confirmar |
| El portal empresarial de American Airlines permite seguir la actividad, pero no se confirmó un rol de solo lectura | Acceso sin compartir credenciales (P-28) | Por confirmar |
| En el programa de empresa de Iberia, el administrador debe ser un empleado | Quién puede tener el acceso | Por confirmar |
| No se encontró una API pública para leer la actividad de estas cuentas | Viabilidad, en la fase 3 | Por confirmar |
| El plazo de acreditación de los puntos no es el mismo en todos los programas | Margen de espera (P-T6-M03) | Por confirmar |
| Tres estados posibles para el resultado: confirmado, pendiente de acreditación o requiere aclaración | Tabla de resultado del [modelo](2-modelo.md) | Inferido |
| Las condiciones de uso de Expedia prohíben el acceso automatizado. La vía compatible está por definir | P-31 | Por confirmar |

## 6. Datos observados

| Fuente | Campos conocidos | Cómo se obtiene hoy | Sensibilidad | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Excel financiero, pestaña de tarjetas | Fecha, descripción, importe, titular y tarjeta; categoría de pasajes aéreos; columnas «Action» y «Points & Rewards» | La llena T4, que deja vacías las dos últimas columnas | Confidencial: importes (D1). Titular, solo por rol | [S 26:22], [LLC L76], [LLC L101], [LLC L126] | Explícito. Que T6 parta de esta pestaña: Inferido |
| Expedia, viajes | Reservas actuales, pasadas y canceladas | El asistente, con la sesión de Daniel | Datos de viaje de personas | [S 28:44–29:17], [S 45:01] | Explícito |
| Expedia, recibo | Aerolínea, número de ticket, número de itinerario, viajero y recorrido | El asistente | Los identificadores nunca van al repositorio | [S 29:57–30:15] | Explícito |
| Resumen del asistente | Tipo de reserva (vuelo u hotel), persona, importe, fecha y recorrido; si un cargo tiene reserva | El asistente | Igual que la anterior | [S 36:39–37:23] | Explícito |
| Registro del asistente de lo ya revisado | Desconocidos | El asistente | Por confirmar | [S 36:39] | Explícito que existe («su base de datos»). Contenido y lugar: Por confirmar (P-T6-11) |
| American Airlines, cuenta de empresa | Viajes agendados con la cuenta; filtro de periodo | Daniel, como administrador, con un código | Datos de viaje; acceso con segundo factor | [S 31:01–31:46], [S 38:16] | Explícito |
| Cuentas personales de programas | Actividad por fecha y recorrido; puntos del vuelo | Daniel, con acceso del titular | Alta: cuenta de una persona (RG-07) | [S 38:32–39:26] | Explícito |
| Registro de usuarios de los programas | En construcción | Daniel | Alta. Solo se pide su estructura, sin datos | [S 42:34], [S 54:17] | Explícito |
| Correo | Códigos de acceso; reservas de otros viajeros | Llegan a cada titular y al buzón que abre Daniel | Alta: segundo factor. Nunca se piden ni se reenvían (RG-06) | [S 31:26], [S 46:29] | Explícito |

El detalle de cada campo, sus claves de cruce y sus huecos está en el [modelo de datos](2-modelo.md).

**Manejo de los datos**

- Los datos reales se comparten solo con Natalia, por un canal privado, y se guardan solo en `fuentes/`. En la documentación queda la estructura, nunca una cifra (levantamiento). — Explícito
- Nunca se piden contraseñas ni códigos de acceso (RG-06). — Explícito
- Los puntos personales conviven con los de la empresa y se separan por entidad (RG-07, [R 48:08]). — Explícito

## 7. Relación con otras tareas

### T4: categorización en el Excel financiero

- American Airlines va siempre a la categoría de pasajes aéreos; sus cargos pequeños pueden ir a servicios de viaje, pero nunca a transporte terrestre [LLC L101]. — Explícito. Que T6 use esa categoría para reconocer los cargos de vuelo. — Inferido
- En las filas nuevas de la pestaña de tarjetas, las columnas «Action» y «Points & Rewards» quedan vacías [LLC L76], [LLC L126]. — Explícito. Que sean el lugar del resultado de T6. — Inferido; Por confirmar (P-T6-04)
- Un cargo nuevo de Expedia o de American Airlines sigue generando una pregunta a Daniel cuando el comercio ya tiene filas marcadas en amarillo. Ninguno de los dos está en la lista de comercios que se marcan sin preguntar [LLC L86]. — Explícito. Que eso tenga que ver con la revisión de vuelos: Por confirmar
- El asistente de T4 a veces confunde un pasaje con un servicio de vuelo; Daniel lo distingue por el importe [S 16:30–16:46]. — Explícito. Si eso pasa, T6 podría no ver un vuelo. — Inferido
- Las columnas de titular y de tarjeta del Excel aportan el dato que necesita RC-9 [LLC L126]. — Inferido

### T9: vuelos cancelados y reembolsos

- Usan la misma fuente: el itinerario de Expedia muestra también los vuelos cancelados [S 45:01]. — Explícito
- Daniel trata las cancelaciones dentro del tema de los puntos y piensa en un solo agente para los dos [S 47:48], [S 51:07]. — Explícito. La separación en dos tareas es del análisis. — Inferido
- Un vuelo cancelado pasa a T9 y no debería figurar en T6 como vuelo sin puntos. — Inferido (D-T6-13)
- Si un reembolso llega como crédito para otro viaje, el vuelo nuevo podría no generar un cargo en la tarjeta, y T6 no lo vería si parte de los cargos. — Inferido; Por confirmar (D-T9-11)

### T11: reembolso de viajes por proyecto

- La revisión de los viajes de Las Vegas, con sus pestañas en el Excel, pertenece a T11, no a T6 [LLC L302–L304]. — Explícito
- T11 resume por PO los gastos de cada viaje, incluidos los tiquetes [S 06:01], [S 06:58]. — Explícito. Los vuelos de un proyecto también deberían generar puntos. Hoy T6 no distingue los vuelos de proyecto. — Inferido

### T7: facturas y recibos

- Daniel ofreció documentar en un MD su flujo de Expedia (A5) [R 01:00:32]. — Explícito. Es el mismo proyecto de Expedia que se vio en T6. — Inferido. Un solo pedido sirve a T6, T7 y T9.

## 8. Línea base

- Los tiempos de la sesión **no son línea base**: Daniel explicaba mientras trabajaba ([metodología](../../00-metodologia.md), «Línea base»). — Explícito
- **No hay historial** con el que reconstruir revisiones pasadas, porque el resultado no se anota [S 39:26]. — Explícito. Solo queda medir hacia adelante con autorregistro. Las fechas de revisión que guarde el asistente podrían servir para la frecuencia. — Inferido; Por confirmar (P-T6-11)
- Las definiciones de esta tabla se fijan ahora y se reutilizan sin cambios en la fase 5. Los valores se llenan cuando haya registros; aquí no se anota ninguno.

| Métrica | Definición | Unidad y desglose | Cómo se mide | Procedencia prevista | Valor | Confianza |
|---|---|---|---|---|---|---|
| M-T6-1 Tiempo por revisión | Tiempo de trabajo de Daniel desde que elige los cargos hasta que da por chequeado el último vuelo. Se separa en: Expedia (pedir la revisión y leer el resumen) y cuentas de aerolínea (entrar y buscar). Las esperas por códigos, autorizaciones o el asistente se miden aparte | Minutos: mediana, rango y número de revisiones | Autorregistro en cada revisión | Autorregistro | Pendiente | — |
| M-T6-2 Frecuencia y volumen | Revisiones por mes y vuelos revisados en cada revisión | Número: mediana, rango y número de revisiones | Autorregistro; fechas del registro del asistente, si existen | Autorregistro e historial | Pendiente | — |
| M-T6-3 Casos con hallazgo | Vuelos sin puntos, vuelos encontrados en una cuenta distinta de la esperada y cargos sin reserva en Expedia, divididos por los vuelos revisados | Porcentaje, por tipo de hallazgo | Autorregistro | Autorregistro | Pendiente | — |
| M-T6-4 Accesos bloqueados | Vuelos que no se pudieron revisar por un código, una contraseña o una autorización | Número y porcentaje por revisión | Autorregistro | Autorregistro | Pendiente | — |

**Autorregistro propuesto.** Daniel anota una línea por revisión, durante sus próximas revisiones reales, sin pensar en voz alta:

- fecha, hora de inicio y hora de fin;
- minutos de espera, y por qué (código, autorización, asistente);
- vuelos revisados; con puntos; sin puntos; encontrados en otra cuenta;
- cargos sin reserva en Expedia; accesos bloqueados;
- observaciones, sin nombres, números de cuenta, de ticket ni de reserva.

El registro se comparte con Natalia por un canal privado y se guarda en `fuentes/`. En este documento solo entran las cifras agregadas: mediana, rango, número de revisiones, procedencia y confianza. Lo pide P-T6-17.

## 9. Dudas

La última columna dice si la duda puede quedar como incidencia abierta, aceptada por escrito, al cerrar la fase 1.

| ID | Duda | Conecta con | Se resuelve con | ¿Puede quedar abierta? | Estado |
|---|---|---|---|---|---|
| D-T6-01 | Qué dispara cada revisión, cada cuánto se hace y cuántos vuelos se revisan | E-8, P-09 | P-T6-02; línea base | No: es el proceso | Abierta |
| D-T6-02 | Lista completa de programas y cuentas: de la empresa o de una persona, quién las administra, producto exacto de «Advantage» y aerolíneas que agrupa | P-08, E-9, P-28 | P-T6-09; lista de cuentas de Daniel | Sí, si se valida la estructura de la lista | Abierta |
| D-T6-03 | Qué hace Daniel si un vuelo no generó puntos: cuánto espera, si reclama y a quién avisa; qué cuenta como «confirmado» | E-9 | P-T6-03; caso B de la grabación | No: es el proceso | Abierta |
| D-T6-04 | Dónde se registra el resultado y quién lo recibe; uso de las columnas «Action» y «Points & Rewards» | E-11, P-29 | P-T6-04; Fabián, para el ERP | No: es el proceso | Abierta |
| D-T6-05 | Cómo se elige la cuenta: por el viajero o por la tarjeta; orden de los dos chequeos; qué pasa si el vuelo está en las dos o en ninguna | E-9 | P-T6-01, P-T6-05; caso A de la grabación | No: es el proceso | Abierta |
| D-T6-06 | Cargos de vuelo sin reserva en Expedia: cómo se distinguen de las compras directas a la aerolínea y cómo se revisan estas | E-12 | P-T6-07 | No: es el proceso | Abierta |
| D-T6-07 | Qué contiene el proyecto de Expedia (instrucciones, registro de lo revisado, código) y qué decide el asistente y qué decide Daniel | E-12, E-13, AS-1 | P-T6-11 | Sí: las reglas exactas del asistente | Abierta |
| D-T6-08 | Alcance frente a D4: si las cuentas personales entran en IFCORE-619 o esperan al módulo de gastos personal | P-25, RG-07 | P-T6-M02 | Sí: decide Miki | Abierta |
| D-T6-09 | Si los hoteles y las plataformas de viaje entran en T6 | P-08, P-25 | P-T6-14, P-T6-M02 | Sí: decide Miki | Abierta |
| D-T6-10 | Cómo acceder sin compartir credenciales, y qué estructura tiene el registro de usuarios, sin sus datos | P-28, P-30, RG-06 | P-T6-08, P-T6-13 | Sí: decide Miki | Abierta |
| D-T6-11 | Qué vía de consulta de Expedia es compatible con sus condiciones de uso | P-31 | Fabián y Miki | Sí: decide Fabián con Miki | Abierta |
| D-T6-12 | Qué se entrega: una confirmación por vuelo (RC-10), un informe de millas por programa o los dos | P-25 | P-T6-M01 | Sí: decide Miki | Abierta |
| D-T6-13 | Si los vuelos cancelados se excluyen de T6, y si sus puntos se revierten | D-T9-11, E-9 | P-T6-15 | Sí | Abierta |
| D-T6-14 | Qué número de viajero frecuente lleva cada reserva, quién lo pone y si se ve en el recibo | E-9 | P-T6-06 | Sí | Abierta |
| D-T6-15 | Si los correos de reserva que llegan al buzón de Daniel sirven para saber qué revisar | E-8 | P-T6-12 | Sí | Abierta |
| D-T6-16 | Qué pasa si la sesión de Expedia caduca mientras el asistente revisa | RG-06 | P-T6-16 | Sí | Abierta |
| D-T6-17 | Si Daniel revisa las cuentas individuales de otros miembros del equipo o solo las del socio | RG-07 | P-T6-10 | No: es el proceso | Abierta |

## 10. Validación por mensajes

### 10.1 Cómo se valida

- Daniel valida por mensajes, sin reunión (plan de validación, decisión de Natalia del 2026-12-11). — Explícito
- Las preguntas sobre el proceso actual van en tres tandas cortas, de mayor a menor impacto. La tanda 4 es sobre el modelo propuesto y se envía después de su primera respuesta. Cada respuesta se anota con su fecha en la [bitácora](../../00-bitacora.md) y en la sección 11. — Explícito (plan)
- Casos: los tres que se vieron en la sesión (vuelo con puntos en la cuenta personal, intento en Avianca y cargo descartado) y los dos de la grabación, uno de ellos excepcional. Con eso se llega a los 3 a 5 casos reales que pide la metodología. — Inferido
- Nunca se piden contraseñas, códigos ni números de socio, de ticket o de reserva (RG-06). — Explícito

### 10.2 Tandas de preguntas para Daniel

**Tanda 1 — Lo que define el proceso**

| ID | Pregunta | Cierra |
|---|---|---|
| P-T6-01 | ¿Puedes mostrar un vuelo de un miembro del equipo, no del socio, que sí tenga puntos en la cuenta de la empresa en American Airlines? ¿Qué se ve ahí: puntos de la empresa, del viajero o de los dos? | D-T6-05; rama no observada |
| P-T6-02 | ¿Qué te hace empezar esta revisión: el correo de Miki, una fecha fija o un vuelo nuevo? ¿Cada cuánto la haces y cuántos vuelos revisas cada vez? ¿Partes del Excel? | D-T6-01 |
| P-T6-03 | Cuando un vuelo no aparece o no tiene puntos, ¿qué haces: esperas, reclamas a la aerolínea o avisas a alguien? ¿Cuánto esperas desde el vuelo? ¿Te basta con ver el vuelo en la actividad o necesitas ver los puntos? | D-T6-03 |
| P-T6-04 | Hoy, ¿dónde queda que un vuelo ya se revisó? ¿Usas las columnas «Action» y «Points & Rewards» del Excel? Por vuelo, ¿qué debería quedar: sí o no, la cuenta, el canal o la cantidad? ¿A quién le informas y por dónde? | D-T6-04 |
| P-T6-05 | Para un vuelo de American Airlines, ¿miras primero la cuenta de la empresa o la personal? ¿Decides por quién viaja o por la tarjeta con que se pagó? ¿Cuándo revisas las dos? | D-T6-05 |

**Tanda 2 — Datos y excepciones**

| ID | Pregunta | Cierra |
|---|---|---|
| P-T6-06 | Al reservar, ¿quién pone el número de viajero frecuente y cuál pone? ¿Se ve en el recibo de Expedia? | D-T6-14 |
| P-T6-07 | Un cargo de aerolínea sin reserva en Expedia, ¿cómo sabes si es un vuelo comprado directamente o un cargo de servicio? ¿Cómo revisas los vuelos comprados directamente? | D-T6-06 |
| P-T6-08 | ¿Quién autoriza que entres a una cuenta personal? Cuando el código llega al correo de otra persona, ¿cómo lo pides? (sin enviar códigos ni contraseñas) | D-T6-10 |
| P-T6-09 | Un vuelo de una aerolínea asociada al programa principal, como Iberia o British Airways, ¿dónde lo buscas: en la cuenta de la empresa o en el programa de esa aerolínea? ¿Nos compartes la lista de programas, solo con el programa, si es de la empresa o de una persona (por rol) y quién lo administra? | D-T6-02 |
| P-T6-10 | ¿Revisas también las cuentas individuales de otros miembros del equipo o solo las del socio? | D-T6-17 |

**Tanda 3 — Material y contexto**

| ID | Pregunta | Cierra |
|---|---|---|
| P-T6-11 | ¿Puedes compartir por un canal privado las instrucciones del proyecto de Expedia y explicar dónde guarda lo que ya revisó? | D-T6-07 |
| P-T6-12 | Los correos de reserva que te llegan, ¿los usas para saber qué revisar? | D-T6-15 |
| P-T6-13 | El Excel de usuarios que estás armando: ¿qué columnas tendrá, quién lo verá y si guardará contraseñas? Solo la estructura, sin llenarlo | D-T6-10 |
| P-T6-14 | En el resumen del asistente aparece un hotel. ¿Revisas también los puntos de los hoteles? | D-T6-09 |
| P-T6-15 | Un vuelo cancelado, ¿lo sacas de la revisión de puntos? ¿Y un vuelo cambiado? | D-T6-13 |
| P-T6-16 | ¿Qué pasa si la sesión de Expedia caduca mientras el asistente revisa? | D-T6-16 |
| P-T6-17 | En tus próximas revisiones, ¿puedes anotar inicio, fin, esperas, vuelos revisados y hallazgos, como en la sección 8? | Línea base |

**Tanda 4 — Sobre el modelo propuesto** (se envía después de su primera respuesta)

| ID | Pregunta | Cierra |
|---|---|---|
| P-T6-18 | Si recibieras la lista de los vuelos por revisar, ¿te serviría anotar por vuelo el viajero, el recorrido, la fecha y si tiene puntos, o te daría más trabajo que hoy? ¿Dónde te resultaría más fácil anotarlo? | CP-T6-01 y CP-T6-03 del [modelo](2-modelo.md); P-42 |

### 10.3 Pedido de una grabación corta de pantalla

Se le pide a Daniel una grabación corta de pantalla, de unos minutos, con dos casos reales, hecha mientras trabaja y sin pensar en voz alta.

| Caso | Qué muestra | Qué cierra |
|---|---|---|
| T6-A | Un vuelo de un miembro del equipo, no del socio, en American Airlines, buscado en la cuenta de la empresa y con puntos | La rama de empresa (P-T6-01, P-T6-05) |
| T6-B (excepcional) | Un vuelo que no aparece o no tiene puntos. Si no hay ninguno, un cargo de aerolínea comprado directamente, sin Expedia | Qué se hace sin puntos o con una compra directa (P-T6-03, P-T6-07) |

**Condiciones**

- Daniel inicia sesión antes de empezar a grabar.
- No se muestran contraseñas, códigos ni números de socio, de ticket o de reserva; si aparecen, se tapan.
- Se comparte por un canal privado y se guarda solo en `fuentes/`. En este repositorio quedan el identificador del caso (T6-A, T6-B) y lo que se aprendió, sin datos.
- Daniel da por escrito su consentimiento para usar la grabación, igual que el de la sesión del 2026-12-09, que sigue pendiente ([guía](../../02-entendimiento/guia-observacion-daniel.md)).

### 10.4 Preguntas para Miki

| ID | Pregunta | Cierra |
|---|---|---|
| P-T6-M01 | ¿Qué espera recibir de T6: una confirmación por vuelo de que generó puntos en la cuenta correcta, un informe con las millas de cada programa o los dos? ¿Con qué frecuencia y para quién? | D-T6-12 |
| P-T6-M02 | ¿Entran en IFCORE-619 las cuentas personales, que hoy también se revisan, o esperan al módulo de gastos personal (D4)? ¿Y los hoteles? | D-T6-08, D-T6-09 |
| P-T6-M03 | ¿Cuántos días se espera desde el vuelo antes de dar por faltantes los puntos? ¿Quién aprueba crear un programa o reclamar millas a una aerolínea? | RC-10, P-13, P-19 |
| P-T6-M04 | Mientras no haya una vía permitida a Expedia (P-31), ¿Daniel sigue leyéndola con su asistente o se detiene esa lectura? Se decide con Fabián | CP-T6-04 del [modelo](2-modelo.md); D-T6-11 |

Quedan para Fabián la vía de consulta de Expedia (D-T6-11, P-31) y si el ERP tendrá un campo de puntos (D-T6-04, P-29).

### 10.5 Después de las respuestas

- Actualizar las capas A y B, el [modelo](2-modelo.md) y las dudas que se cierren.
- Anotar en la bitácora y en la sección 11 qué se validó, quién y cuándo.
- Si una respuesta contradice el modelo, la tarea vuelve a la fase que corresponde y el cambio queda anotado ([metodología](../../00-metodologia.md)).

## 11. Registro de validación

| Fecha | Quién valida | Qué se validó (sección, regla o paso) | Casos recorridos | Resultado | Correcciones | Incidencias abiertas aceptadas por escrito |
|---|---|---|---|---|---|---|
| | | | | | | |
