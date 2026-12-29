---
tipo: entendimiento
estado: borrador
fecha: 2026-12-14
tarea: T9
vigencia: respaldo
---

# T9 — Vuelos cancelados y reembolsos: entendimiento

> **Vigencia (2026-12-23).** T9 no está en el orden de trabajo actual, que se ve en el [inicio](../../../00-inicio.md). Se conserva como respaldo.

**Estado:** borrador · **Creado:** 2026-12-11 · **Revisado:** 2026-12-14, contra la transcripción de la sesión

Expediente de la fase 1 de la [metodología](../../../00-metodologia.md) para la tarea T9 del [inventario](../../../02-entendimiento/inventario-de-tareas.md), dentro del ticket [IFCORE-619](../../../02-entendimiento/IFCORE-619-levantamiento.md). Lo valida Daniel. La propuesta de los cuatro modelos está en [2-modelo.md](2-modelo.md).

## Para validar

1. **Qué es.** Cuando se cancela un vuelo ya pagado, Daniel comprueba que el dinero vuelva: ubica el abono que corresponde a ese vuelo [S 45:28–46:10]. — Explícito
2. **Disparador.** Un evento, no un calendario: el aviso por correo que a veces envía el socio a Finanzas, la notificación de cancelación de Expedia o el vuelo cancelado que aparece en el itinerario [S 45:01], [S 46:10–46:56]. — Explícito
3. **Salida.** El abono localizado junto al vuelo cancelado; si no aparece, el caso queda pendiente [S 45:45–46:10], [S 46:56]. — Explícito. Dónde queda constancia: Por confirmar.
4. **Lectura de las fuentes.** Parece un control ocasional, por evento, más que una rutina con frecuencia fija ([sección 3](#3-primera-pregunta-rutina-o-control-ocasional)). — Inferido
5. **Daniel confirma:** si es una rutina o un control ocasional; qué anota en el Excel y dónde; con qué dato une el aviso y el abono; y qué hace si el abono no llega o no cuadra. Las preguntas están en la [sección 10](#10-tandas-de-preguntas-por-mensaje).

## Cómo leer este documento

- **Fuentes:**
  - `[S mm:ss]`: [sesión de observación del 2026-12-09](../../../02-entendimiento/sesiones/2026-12-09-observacion.md). Solo hay transcripción, no video: lo que estaba en pantalla se deduce de lo dicho;
  - `[R mm:ss]`: [reunión de arranque del 2026-12-09](../../../01-contexto/2026-12-09-reunion-arranque.md);
  - `[LLC Lnn]`: línea del blueprint de Inflight LLC que envió Daniel. No se versiona y se leyó con los dígitos enmascarados;
  - P-xx remite a las [preguntas abiertas](../../../01-contexto/preguntas-abiertas.md); E-xx, al [levantamiento](../../../02-entendimiento/IFCORE-619-levantamiento.md); RG-xx, a los [riesgos](../../../03-restricciones-y-riesgos/riesgos-iniciales.md); D1 a D7, a las decisiones de la reunión; AS-1, a los acuerdos de la sesión;
  - P-T9-xx son las preguntas para Daniel de la sección 10; D-T9-xx, las dudas de la sección 9.
- **Tres capas, siempre separadas:**
  - **Capa A — Observado:** lo que Daniel mostró o dijo que hace hoy (sección 4).
  - **Capa B — Pedido para un agente:** lo que Daniel le pediría a un agente. No describe el proceso de hoy (sección 5).
  - **Capa C — Investigación:** hipótesis para formular preguntas. No describe lo que hace Daniel (sección 6).
- **Etiquetas:**
  - **Explícito:** se dijo o se vio.
  - **Inferido:** se deduce de lo dicho; se indica de qué.
  - **Por confirmar:** no hay fuente o la fuente no alcanza; se indica la pregunta que lo resolvería.
- **Datos:**
  - no hay cifras, importes ni números de cuenta, de tarjeta, de ticket, de itinerario o de reserva, ni direcciones de correo;
  - las personas que no son Daniel, Miki, Fabián o Natalia se nombran por su rol: «el socio», «otro viajero».

## 1. Propósito y alcance

**Propósito:**
- describir cómo detecta hoy Daniel los vuelos pagados que se cancelan y cómo comprueba que llega el abono;
- separar lo observado, lo que Daniel pediría a un agente y lo que propone la investigación;
- preparar la validación por mensajes con Daniel, que decidió Natalia en el plan de trabajo del 2026-12-11.

**Qué es T9**

| Afirmación | Fuente | Etiqueta |
|---|---|---|
| La cancelación que importa es la que hace quien compró y ya no tomará el vuelo, no la que hace la aerolínea. Daniel lo aclaró cuando se propuso consultar el estado del vuelo por su número | [S 45:17–45:28] | Explícito |
| En el ejemplo, quien canceló fue el socio | [S 45:28] | Explícito |
| Daniel da el reembolso como muy probable, no como seguro. En los casos que mostró, dice que el vuelo debe reembolsarse | [S 45:28]; [S 45:45], [S 46:10], [S 46:56] | Explícito |
| Lo que el ticket llama «retornos de dinero» sería T9. La expresión no aparece en la transcripción: es un recuerdo de Natalia (P-25) | — | Por confirmar |
| Daniel trató las cancelaciones dentro del mismo tema que los puntos y se imagina un solo agente para Expedia, vuelos y puntos. Separar T9 de T6 es una decisión del análisis | [S 47:48], [S 51:07] | Inferido |

**Qué no es T9: los cuatro sentidos de «reembolso»**

| Sentido | Qué es | Dónde va | Fuente | Etiqueta |
|---|---|---|---|---|
| Abono por un vuelo cancelado | Dinero que vuelve por un vuelo pagado que quien compró canceló | T9 | [S 45:28–46:10] | Explícito |
| «Travel reimbursement» | Total de los gastos de viaje de un proyecto que se cobra al cliente | T11 | [S 05:42], [S 06:58] | Explícito |
| Reembolso de un gasto personal | Lo que corresponde cuando un gasto personal se paga con una tarjeta propia; el flujo no está mapeado | Módulo de gastos | [R 10:31] | Explícito |
| «Refund» del módulo de gastos | Abonos de la cuenta corriente que el módulo clasifica como devoluciones y que serían pagos de terceros; la lógica está pendiente | Módulo de gastos (Fabián) | [R 56:36–57:06] | Explícito. Consecuencia para T9: esa clase no sirve hoy para identificar reembolsos de vuelos — Inferido |

**Alcance**

| Tema | Situación | Fuente | Etiqueta |
|---|---|---|---|
| Cancelaciones hechas por quien compró, de vuelos ya pagados | Dentro | [S 45:17–45:28] | Explícito |
| Vuelos comprados por Expedia | Dentro: el caso con abono fue un vuelo de JetBlue comprado por Expedia | [S 45:45] | Explícito |
| Cancelaciones o cambios que hace la aerolínea | Daniel aclaró que no se refería a ellas; no dijo si quedan fuera del control | [S 45:17–45:28] | Por confirmar (P-T9-10) |
| Vuelos comprados directamente a la aerolínea | No se habló de ellos. En un aviso, la aerolínea del vuelo cancelado era American Airlines; no se dijo quién envió ese correo ni por dónde se compró el vuelo | [S 46:56] | Por confirmar (P-T9-10) |
| Hoteles, otras plataformas y viajes de otras personas | No se habló de ellos | — | Por confirmar (P-T9-10) |
| Entidad | Daniel trabaja en el Excel financiero de Inflight LLC; si entran cuentas personales u otras entidades no se dijo | [S 26:22] | Inferido; Por confirmar (P-T9-10) |
| Proceso futuro y diseño de un agente | Fuera: son las fases 2 y 3 | [Metodología](../../../00-metodologia.md) | Explícito |

## 2. Estado del conocimiento

**Solo hay un tramo corto de observación. No hay material escrito de Daniel sobre T9.**

| Material | Estado | Qué aporta | Fuente | Etiqueta |
|---|---|---|---|---|
| Sesión de observación | Disponible: un tramo corto | Dos casos, tres vías de detección, un paso manual en una vista filtrada y el pedido para un agente | [S 45:01–47:48] | Explícito |
| Reunión de arranque | Disponible | No se habló de vuelos cancelados; «reembolso» aparece en otros sentidos | [R 10:31], [R 56:36–57:06] | Explícito |
| Blueprints de Daniel | Recibidos | Ninguno describe T9 y Expedia casi no aparece. Solo hay menciones indirectas: T4 importa toda línea del banco, la guardia de American Airlines y que la conciliación con el ERP ignora los reembolsos | [LLC L78], [LLC L101], [LLC L244] | Explícito |
| [Investigación sobre conciliación de reembolsos](../../../../investigacion/archivo/referencias/conciliacion-reembolsos-vuelos.md) | Borrador | Hipótesis para formular preguntas (capa C). No describe el proceso de Daniel | Pedido del 2026-12-10 | Por confirmar |
| Material de T9 de Daniel o del proyecto de Expedia | No recibido; no se sabe si existe | — | P-35 | Por confirmar |
| Validación por mensajes y grabación corta de dos casos | Propuesta en la sección 10. Reemplaza la sesión corta | — | Plan de trabajo de Natalia, 2026-12-11 | Explícito |
| Consentimiento escrito para la grabación | Pendiente | — | [Guía de observación](../../../02-entendimiento/guia-observacion-daniel.md) | Explícito |

**Qué significa para este documento**

- De las tareas del ticket, T9 es la que menos se conoce. Daniel la presentó con dos ejemplos, en una demostración, no como un proceso paso a paso. — Inferido
- En el tramo no se vio al asistente de IA de Daniel participar en T9 [S 45:01–47:48]. — Explícito
- En el tramo no se dijo nada sobre la frecuencia, quién reclama ni quién decide [S 45:01–47:48]. — Explícito (ausencia comprobada)
- Si las respuestas no llegan antes de cerrar la fase 1, lo que falte queda como incidencia abierta, aceptada por escrito (sección 9). — Explícito ([metodología](../../../00-metodologia.md))

## 3. Primera pregunta: ¿rutina o control ocasional?

Es la primera pregunta para Daniel (P-T9-01), porque cambia qué se modela y cómo se mide.

| Indicio | Hacia dónde apunta | Fuente | Etiqueta |
|---|---|---|---|
| Daniel abre el tema diciendo que habría que ver cómo se maneja | No hay una forma establecida | [S 45:01] | Explícito lo dicho; la lectura, Inferido |
| El socio avisa por correo solo algunas veces | Disparador por evento e irregular | [S 46:10] | Explícito |
| Daniel dice que hay que estar pendiente de que llegue el abono | Atención caso por caso, no un calendario | [S 46:56] | Explícito |
| Lo presenta como otro punto, a continuación de los puntos, y lo cierra como parte de ese tema | Control ligado a la revisión de vuelos | [S 45:01], [S 47:48] | Explícito |
| No menciona una frecuencia, una lista de pendientes ni quién reclama | — | [S 45:01–47:48] | Explícito (ausencia comprobada) |
| Antes de quitar el filtro, Daniel dice que pone algo en la vista | Puede existir un registro manual de cancelaciones | [S 45:45] | Explícito lo dicho; que sea un registro, Inferido |

**Lectura:** las fuentes apuntan a un **control ocasional**. Daniel actúa cuando aparece una cancelación, por aviso, notificación o itinerario, y quizá deja una marca en el Excel. No hay indicios de una revisión periódica. — Inferido. Lo confirma Daniel (P-T9-01).

**Qué cambia según la respuesta:**
- **Control ocasional:** el modelo describe qué se hace con cada cancelación, la línea base se mide por caso, y «no automatizar» o «automatizar una parte» siguen siendo resultados válidos ([metodología](../../../00-metodologia.md)). — Explícito (metodología)
- **Rutina:** hay que conocer su frecuencia, su lista de pendientes y su cierre. — Inferido

## 4. Capa A — Lo que Daniel hace hoy (observado)

### 4.1 Casos vistos en la sesión

| Caso | Qué se vio | Fuente | Etiqueta |
|---|---|---|---|
| A. Vuelo de JetBlue comprado por Expedia y cancelado | Daniel pone algo en una vista filtrada y dice que el vuelo se canceló y debe reembolsarse; quita el filtro y aparece el abono. Después muestra el itinerario de Expedia con el vuelo cancelado y lo empareja con el abono | [S 45:45–46:10] | Explícito |
| B. Aviso de un vuelo cancelado de American Airlines | Daniel muestra un aviso con la aerolínea y el importe, y dice que hay que estar pendiente de que ese importe vuelva. En el tramo no se busca su abono | [S 46:56] | Explícito. Que el abono no hubiera llegado: Inferido |
| Correo que no era una cancelación | Entre los correos, uno era la reserva de otro viajero | [S 46:29] | Explícito |
| Notificación de cancelación de Expedia | Trae el importe y el aviso de que habrá reembolso; el resto de su contenido no se entiende en la transcripción | [S 46:56] | Explícito |

Ninguno de los dos casos se recorrió de principio a fin con un mismo disparador: del caso A no se dijo cómo se supo de la cancelación, y el caso B no llegó al abono. — Explícito

### 4.2 Disparador y vías de detección

| Vía | Lo que se sabe | Fuente | Etiqueta |
|---|---|---|---|
| Aviso por correo del socio | **Lo envía el socio a Finanzas**, solo algunas veces, con palabras de cancelación o de reembolso y el ticket. Con eso se sabe qué vuelo se canceló y su importe | [S 46:10–46:29] | Explícito |
| Notificación de cancelación de Expedia | Llega con el importe y el aviso de reembolso | [S 46:56] | Explícito |
| Itinerario de Expedia | Muestra dentro del mismo itinerario los vuelos cancelados | [S 45:01], [S 46:10] | Explícito |
| Buzón que recibe los avisos | Daniel abre los avisos en su pantalla y habla de los correos que el socio manda a Finanzas. Apunta al buzón de Daniel o a uno de Finanzas, no al del socio | [S 46:10–47:16] | Inferido. Cuál es: Por confirmar (P-T9-09) |
| Qué vía llega primero y cada cuánto se revisa | No se dijo | [S 45:01–47:48] | Por confirmar (P-T9-01) |
| Volumen y tiempo que lleva | No se dijo; no se ha medido | P-09 | Por confirmar (P-T9-16) |

**Corrección del 2026-12-14.** Notas anteriores decían que hacía falta leer el buzón del socio. La transcripción dice otra cosa: el socio **envía** los avisos a Finanzas [S 46:10], [S 47:16]. Sigue haciendo falta autorización para leer el buzón que los recibe, porque también trae reservas de otros viajeros [S 46:29] (P-11, P-30, RG-05). — Explícito lo dicho; el alcance de la autorización, Por confirmar.

### 4.3 Roles

| Rol | Qué hace en T9 | Fuente | Etiqueta |
|---|---|---|---|
| El socio | Cancela un vuelo pagado que ya no tomará; a veces avisa a Finanzas por correo, con el ticket | [S 45:28], [S 46:10–46:29] | Explícito. Dónde cancela (Expedia o la aerolínea) y si pide el reembolso: Por confirmar (P-T9-08) |
| Daniel | Lee los avisos; identifica el vuelo, la aerolínea y el importe; pone una marca en una vista filtrada; quita el filtro, busca el abono y lo empareja con el vuelo | [S 45:45–46:56] | Explícito. Que la vista sea el Excel financiero: Inferido |
| Expedia | Muestra la cancelación en el itinerario y envía la notificación con el importe y el aviso de reembolso | [S 45:01], [S 46:56] | Explícito. Quién emite el abono, Expedia o la aerolínea: Por confirmar (P-T9-06) |
| Otros viajeros | Sus reservas llegan al mismo buzón | [S 46:29] | Explícito |
| Asistente de IA de Daniel | No se le vio en T9 | [S 45:01–47:48] | Explícito. Si el proyecto de Expedia ya señala cancelaciones: Por confirmar (P-T9-12) |
| Miki | No se habló de su papel en T9 | — | Por confirmar (P-T9-17) |

### 4.4 Sistemas

| Sistema | Uso en T9 | Quién accede y cómo | Fuente | Etiqueta |
|---|---|---|---|---|
| Expedia | Itinerarios con los vuelos cancelados; notificaciones de cancelación | Daniel inicia sesión él mismo y tiende a no dar credenciales al asistente [S 28:27] | [S 45:01], [S 46:10], [S 46:56] | Explícito. Una vía compatible con sus condiciones de uso: Por confirmar (P-31) |
| Correo | Avisos del socio y notificaciones de Expedia | Daniel los abre en su pantalla | [S 46:10–46:56] | Explícito. Qué buzón y quién autoriza su lectura: Por confirmar (P-T9-09; P-11, P-30) |
| Excel financiero, pestaña de la tarjeta | Vista filtrada donde Daniel marca el vuelo y donde aparece el abono al quitar el filtro | Daniel | [S 45:45]; contexto: Daniel identifica en el Excel los vuelos de Expedia y de American Airlines [S 26:22] | Inferido (P-T9-02, P-T9-06) |
| ERP, módulo de gastos | No se vio en T9. Su conciliación con el Excel ignora las partidas de reembolso, y el módulo clasifica como «refund» pagos que no lo son | — | [LLC L244], [R 56:36–57:06] | Explícito. Que no sirva hoy para T9: Inferido |
| Aerolíneas | Aparecen como aerolínea del vuelo cancelado: JetBlue y American Airlines. No se vio a Daniel entrar en ellas para T9 | — | [S 45:45], [S 46:56] | Explícito |

### 4.5 Paso a paso trazado

| n.º | Rol | Acción | Entrada | Salida | Sistema | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| 1 | El socio | Cancelar un vuelo pagado que ya no va a tomar | Reserva pagada | Cancelación | Por confirmar | [S 45:28] | Explícito. Dónde cancela: Por confirmar (P-T9-08) |
| 2 | El socio | Avisar a Finanzas por correo, algunas veces, con el ticket | Cancelación | Aviso | Correo | [S 46:10–46:29] | Explícito |
| 3 | Expedia | Mostrar el vuelo cancelado en el itinerario y enviar la notificación con el importe y el aviso de reembolso | Cancelación | Itinerario actualizado; notificación | Expedia; correo | [S 45:01], [S 46:56] | Explícito |
| 4 | Daniel | Distinguir si un correo es una cancelación o, por ejemplo, la reserva de otro viajero | Correo | Correo de T9 o descartado | Correo | [S 46:29] | Explícito |
| 5 | Daniel | Identificar el vuelo, la aerolínea y el importe cancelado | Aviso, notificación o itinerario | Vuelo e importe que deben volver | Correo; Expedia | [S 45:45], [S 46:29–46:56] | Explícito |
| 6 | Daniel | **Paso manual en el Excel:** poner una marca en la vista filtrada sobre el vuelo cancelado que debe reembolsarse | Vista filtrada | Marca | Excel financiero | [S 45:45] | Explícito que pone algo y que dice que el vuelo se canceló y debe reembolsarse. Que sea una anotación en la fila del cargo del Excel: Inferido. Qué escribe y en qué columna: Por confirmar (P-T9-02) |
| 7 | Daniel | Quitar el filtro y buscar el abono | Vista sin filtro | Abono localizado | Excel financiero | [S 45:45] | Explícito que el filtro ocultaba el abono. Que la vista sea el Excel: Inferido |
| 8 | Daniel | Confirmar en el itinerario de Expedia que el vuelo se canceló y emparejarlo con el abono | Itinerario y abono | Cancelación con su abono | Expedia; Excel | [S 46:10] | Explícito |
| 9 | Daniel | Si el abono no aparece, estar pendiente de que llegue | Vuelo e importe | Caso pendiente | Por confirmar | [S 46:56] | Explícito que hay que estar pendiente. Cómo lo sigue y cuánto espera: Por confirmar (P-T9-04, P-T9-05) |
| 10 | Daniel | Comparar importes y dejar constancia del cierre | — | — | — | — | No se vio. Comparar importes es lo que Daniel le pediría a un agente (sección 5). Dónde queda constancia: Por confirmar (P-T9-04) |

### 4.6 Diagrama descriptivo

Muestra solo lo observado o dicho en [S 45:01–46:56]; no es el proceso futuro. Cada `(falta …)` remite a una pregunta de la sección 10.

```mermaid
flowchart LR
    subgraph carrilSocio ["El socio"]
        cancelarVuelo["Cancelar vuelo que no tomará"]
        enviarAviso["Avisar a Finanzas, a veces"]
    end
    subgraph carrilExpedia ["Expedia"]
        itinerarioExpedia["Itinerario con vuelo cancelado"]
        notificacionExpedia["Notificación con importe y reembolso"]
    end
    subgraph carrilDaniel ["Daniel"]
        inicio(["Inicio"])
        decVia{"¿Por qué vía se entera? (falta P-T9-01)"}
        leerCorreo["Leer correo de aviso"]
        decCancelacion{"¿Es una cancelación?"}
        revisarItinerario["Revisar itinerario en Expedia"]
        identificarVuelo["Identificar vuelo, aerolínea e importe"]
        marcarVista["Marcar vuelo en vista filtrada (falta P-T9-02)"]
        quitarFiltro["Quitar filtro y buscar abono"]
        decAbono{"¿Aparece el abono?"}
        emparejarAbono["Emparejar abono con la cancelación"]
        quedarPendiente["Quedar pendiente del abono (falta P-T9-05)"]
        fin(["Fin"])
    end
    subgraph carrilExcel ["Excel financiero"]
        movimientosTarjeta["Movimientos de la tarjeta (falta P-T9-06)"]
    end
    cancelarVuelo -.->|"Genera"| enviarAviso
    cancelarVuelo -.->|"Se refleja en"| itinerarioExpedia
    cancelarVuelo -.->|"Genera"| notificacionExpedia
    inicio --> decVia
    decVia -->|"Correo"| leerCorreo
    decVia -->|"Itinerario"| revisarItinerario
    leerCorreo -.->|"Lee"| enviarAviso
    leerCorreo -.->|"Lee"| notificacionExpedia
    revisarItinerario -.->|"Consulta"| itinerarioExpedia
    leerCorreo --> decCancelacion
    decCancelacion -->|"No, es una reserva"| fin
    decCancelacion -->|"Sí"| identificarVuelo
    revisarItinerario --> identificarVuelo
    identificarVuelo --> marcarVista
    marcarVista --> quitarFiltro
    quitarFiltro -.->|"Busca en"| movimientosTarjeta
    quitarFiltro --> decAbono
    decAbono -->|"Sí"| emparejarAbono
    decAbono -->|"No"| quedarPendiente
    emparejarAbono --> fin
    quedarPendiente --> fin
```

**Notas de lectura**

- No hay carril del asistente: en el tramo no se le vio intervenir en T9. — Explícito
- El caso A recorrió marcar, quitar el filtro, encontrar el abono y emparejarlo [S 45:45–46:10], pero no se dijo por qué vía se supo de la cancelación. El caso B llegó por correo y se vio hasta identificar el vuelo y el importe [S 46:56]. Que después de un correo Daniel siga los mismos pasos que en el caso A: Inferido.
- La rama «No» termina en «quedar pendiente» porque Daniel dijo que hay que estar pendiente [S 46:56]. Qué hace después no se dijo (P-T9-05). — Explícito
- No se vio comparar importes ni dejar constancia del cierre. La comparación de importes es un pedido para un agente (sección 5). — Explícito
- Que la vista filtrada sea la pestaña de la tarjeta del Excel financiero: Inferido de [S 26:22] y de [S 45:45].

### 4.7 Datos observados y clave de cruce

| Fuente | Campos que se vieron o se dijeron | Sensibilidad | Fuente | Etiqueta |
|---|---|---|---|---|
| Aviso del socio | Palabras de cancelación o de reembolso, ticket, vuelo e importe | Alta: datos de viaje e importes | [S 46:29] | Explícito |
| Notificación de Expedia | Cancelación, importe y aviso de reembolso. Si trae un identificador propio: el fragmento no se entiende | Alta | [S 46:56] | Explícito; el identificador, Por confirmar (P-T9-03) |
| Itinerario de Expedia | Vuelos del itinerario con su estado de cancelación; aerolínea y canal de compra | Alta: datos de viaje de personas | [S 45:01], [S 45:45], [S 46:10] | Explícito. Si muestra importe y estado del reembolso: Por confirmar (P-T9-11) |
| Recibo de Expedia (visto en T6) | Número de ticket, número de itinerario de Expedia, viajero y recorrido | Alta | [S 29:57–30:15] | Explícito |
| Cargo original del vuelo | Importe | Confidencial (D1) | [S 47:31] | Explícito. Fecha, descripción y tarjeta, por la estructura de la pestaña [LLC L126]: Inferido |
| Abono | Aparece como una línea al quitar el filtro | Confidencial (D1) | [S 45:45] | Explícito. Cuenta, fecha, descripción y quién lo emite: Por confirmar (P-T9-06) |
| Marca manual de Daniel | Que el vuelo se canceló y debe reembolsarse | — | [S 45:45] | Explícito que existe. Su forma y su columna: Por confirmar (P-T9-02). La pestaña de la tarjeta tiene una columna «Action» que T4 deja en blanco [LLC L76], [LLC L126]; es una candidata — Inferido |

**Clave de cruce**

- El aviso del socio trae el ticket [S 46:29]. — Explícito
- En T6, Daniel toma el número de ticket del recibo de Expedia y lo busca; el recibo trae también el número de itinerario [S 29:57–30:15]. — Explícito
- Por eso, el ticket o el número de itinerario son los candidatos para unir el aviso, el itinerario y el cargo original. — Inferido
- Que la notificación de Expedia traiga un identificador propio no se puede afirmar: esa parte de la transcripción no se entiende [S 46:56]. — Por confirmar (P-T9-03)
- Con qué dato une Daniel la cancelación con el abono (importe, fecha, aerolínea o un identificador en la descripción del banco) no se dijo. En el caso A, el abono apareció al quitar el filtro [S 45:45]. — Por confirmar (P-T9-03)

**Manejo de los datos**

- El buzón que recibe los avisos también recibe reservas de otros viajeros [S 46:29]. Leerlo exige autorización de su titular y de Miki (P-11, P-30, RG-05). — Explícito el requisito; el buzón, Por confirmar (P-T9-09)
- Los datos reales se comparten solo con Natalia, por un canal privado, y se guardan solo en `fuentes/`. En la documentación queda la estructura, nunca un importe ni un identificador ([levantamiento](../../../02-entendimiento/IFCORE-619-levantamiento.md)). — Explícito

### 4.8 Controles y excepciones observados

**Controles**

| Control | Quién | Fuente | Etiqueta |
|---|---|---|---|
| Emparejar la cancelación con su abono | Daniel | [S 46:10] | Explícito |
| Estar pendiente del abono mientras no llega | Daniel | [S 46:56] | Explícito lo dicho. Cómo lo controla: Por confirmar (P-T9-04) |
| Quitar los filtros antes de concluir que el abono no llegó | Daniel | [S 45:45] | Explícito que el filtro lo ocultaba; como control, Inferido |
| Distinguir una cancelación de una reserva | Daniel | [S 46:29] | Explícito |

**Excepciones**

| Excepción | Qué hizo Daniel | Frecuencia | Fuente | Etiqueta |
|---|---|---|---|---|
| El correo es la reserva de otro viajero, no una cancelación | Lo identificó como reserva | Por confirmar | [S 46:29] | Explícito |
| El socio no siempre avisa | La cancelación se ve también en Expedia (itinerario o notificación) | Por confirmar | [S 46:10], [S 45:01], [S 46:56] | Explícito que no siempre avisa. Que entonces la detecte por Expedia: Inferido |
| El abono no aparece hasta quitar un filtro | Quitó el filtro | Por confirmar | [S 45:45] | Explícito |
| Vuelo de una aerolínea comprado por Expedia | Lo vio en el itinerario de Expedia | Por confirmar | [S 45:45] | Explícito |

El vuelo cancelado que debe reembolsarse es el caso base, no una excepción.

## 5. Capa B — Lo que Daniel le pediría a un agente

Esto **no describe el proceso de hoy**. Son pedidos para un agente futuro, que se diseñan en la fase 3.

| # | Pedido | Fuente | Etiqueta |
|---|---|---|---|
| B-1 | Que un agente revise los correos que envía el socio y las notificaciones de Expedia | [S 47:16] | Explícito |
| B-2 (RC-11) | Que el agente haga el chequeo de tres datos: lo que se gastó, lo que se informó como cancelado y lo que entró. El único ejemplo tenía el mismo importe en el cargo y en el abono | [S 47:31] | Explícito el pedido y el ejemplo. Que sea una regla general de igualdad exacta: Por confirmar (P-T9-07) |
| B-3 | Un agente especializado en revisar Expedia, vuelos y puntos, que use el blueprint del proyecto de Expedia como conocimiento | [S 50:29–51:07] | Explícito |
| B-4 | Que alimente el Excel mientras exista, y el ERP cuando lo reemplace | [S 51:26] | Explícito; se dijo en general, no solo para T9 |
| B-5 | Que el proceso no dependa de que Daniel esté | [S 52:38–52:54] | Explícito; se dijo en general |

**RC-11 — Abono igual al importe cancelado**

- **Enunciado:** si un vuelo pagado se cancela, el abono que entra debe coincidir con el importe que se informó como cancelado [S 47:31]. — Explícito como pedido para un agente
- **Respaldo:** un solo ejemplo, con importes iguales [S 47:31]. — Explícito
- **Huecos:** si la igualdad es exacta o admite diferencias; si cubre abonos parciales, en varias partes, en otra moneda o como crédito para otro viaje; cuánto se espera. — Por confirmar (P-T9-05, P-T9-07)
- La regla se modela en [2-modelo.md](2-modelo.md), tabla 3.2.

## 6. Capa C — Hipótesis de la investigación (insumo)

Vienen de la [investigación sobre conciliación de reembolsos](../../../../investigacion/archivo/referencias/conciliacion-reembolsos-vuelos.md). Sirven para formular preguntas; no describen lo que hace Daniel. — Por confirmar todas

- Separar tres momentos: el derecho al reembolso, el importe esperado y el abono en el banco. La igualdad de importes sirve para el caso simple, no para todos.
- Un crédito para un viaje futuro no es dinero devuelto y se controla aparte.
- En una compra por una agencia en línea conviene saber qué entidad cobró, porque de ella depende quién devuelve.
- Los plazos de devolución dependen de la norma aplicable, del medio de pago y del momento en que se pide el reembolso. No se fija ninguno sin confirmarlo.
- Una cancelación voluntaria con una tarifa restringida puede no dar derecho a devolución en dinero. Es coherente con que Daniel diera el reembolso como muy probable y no como seguro [S 45:28]. — Inferido
- Excepciones posibles: reembolso parcial porque se usó un tramo; abono en varias partes; abono en otra moneda o con otra referencia; cobro repartido entre la agencia y la aerolínea; un abono ya conciliado que se vuelve a usar; tarifa sin derecho a devolución.

## 7. Relación con otras tareas

### T4: categorización en el Excel financiero

- T4 importa todas las líneas reales del banco, sin descartar ninguna [LLC L78]. — Explícito. Por eso el abono estaría en la pestaña de la tarjeta. — Inferido
- Las filas sin importe, pendientes en el banco, no se importan hasta una ejecución posterior [LLC L80]. — Explícito. Un reembolso en trámite puede tardar en verse en el Excel. — Inferido
- American Airlines va siempre a pasajes aéreos [LLC L101]. — Explícito. Cómo queda categorizada la línea de un abono, y si T4 tiene regla para las devoluciones en la tarjeta: Por confirmar (P-T9-13; hueco H-10 del [modelo de T4](../T4-categorizacion/2-modelo.md))
- Si la marca de Daniel del paso 6 sobrevive a las ejecuciones de T4 depende de su forma (texto o color). — Por confirmar (P-T9-02)

### T6: millas y puntos

- Usan la misma fuente: el itinerario de Expedia muestra los vuelos cancelados [S 45:01], y en T6 Daniel revisa los itinerarios y recibos de Expedia [S 28:44–30:32]. — Explícito
- Daniel trata cancelaciones y puntos como un mismo frente [S 47:48], [S 51:07]. — Explícito
- Un vuelo cancelado no debería figurar en T6 como vuelo sin puntos. — Inferido (D-T6-13)
- Si el reembolso llega como crédito para otro viaje, el vuelo nuevo podría no generar un cargo, y T6 no lo vería si parte de los cargos. — Inferido; Por confirmar (D-T9-11)

### T11: reembolso de viajes por proyecto

- La revisión de los viajes de Las Vegas pertenece a T11 [LLC L302–L304]. — Explícito
- El «travel reimbursement» se calcula sumando por PO los gastos de cada viaje [S 06:58]. Si un vuelo de proyecto se cancela y se reembolsa, ese total debería reflejarlo. — Inferido; Por confirmar (D-T9-09)

### ERP, módulo de gastos

- La conciliación del Excel con el ERP ignora las partidas de reembolso [LLC L244]. — Explícito
- El módulo clasifica como «refund» abonos que serían pagos de terceros [R 56:36–57:06]. — Explícito. Hoy esa clase no sirve como fuente para T9. — Inferido

## 8. Línea base

- **No hay línea base.** Los tiempos de la sesión no lo son, porque Daniel explicaba mientras mostraba ([metodología](../../../00-metodologia.md), «Línea base»). — Explícito
- Si T9 es un control ocasional, se mide **por caso**, no por ejecución. — Inferido
- Las definiciones se fijan ahora y se reutilizan sin cambios en la fase 5. Ningún valor se escribe aquí hasta medirlo.

| Métrica | Definición | Unidad y desglose | Cómo se mide | Procedencia prevista | Valor | Confianza |
|---|---|---|---|---|---|---|
| M-1 Cancelaciones | Cancelaciones de vuelos pagados que Daniel conoce en el periodo | Número por mes, por vía de detección (aviso del socio, notificación, itinerario, otra) | Autorregistro por caso; historial de avisos en el entorno restringido | Autorregistro e historial | Pendiente | — |
| M-2 Tiempo de trabajo por caso | Minutos de Daniel desde que conoce la cancelación hasta que la cierra o la deja pendiente. Se separa en: identificar el vuelo; marcar en el Excel; buscar el abono; comparar y dejar constancia. Sin la espera | Minutos: mediana, rango y número de casos | Autorregistro por caso | Autorregistro | Pendiente | — |
| M-3 Espera hasta el abono | Días calendario desde que Daniel conoce la cancelación hasta que ve el abono | Días: mediana, rango y número de casos | Autorregistro; fechas del aviso y del extracto en el entorno restringido | Autorregistro e historial | Pendiente | — |
| M-4 Retrabajo | Veces que Daniel vuelve a buscar el abono de un mismo caso | Búsquedas por caso | Autorregistro | Autorregistro | Pendiente | — |
| M-5 Resultado por caso | Abono igual; abono distinto; varios abonos; crédito para otro viaje; sin abono al cierre del mes; sin derecho a reembolso | Número por resultado | Autorregistro | Autorregistro | Pendiente | — |
| M-6 Cancelaciones sin aviso | Cancelaciones que Daniel encuentra en Expedia o en el Excel sin un aviso previo | Número y porcentaje de M-1 | Autorregistro | Autorregistro | Pendiente | — |

**Cómo se hace el autorregistro**

- Una línea por caso, que Daniel guarda en un lugar privado y no en el repositorio, con seis datos y **sin importes ni identificadores**: fecha en que conoce la cancelación; vía; fecha en que ve el abono; resultado; minutos de trabajo; número de búsquedas.
- Periodo: el que se acuerde con Daniel (P-T9-16); por ejemplo, hasta reunir un número mínimo de casos o hasta un cierre de mes.
- Al terminar, Daniel comparte solo el resumen (mediana, rango y número de casos), que se anota aquí con su procedencia y su confianza.

## 9. Dudas

| ID | Duda | Conecta con | Pregunta | ¿Puede quedar abierta al cerrar la fase 1? | Estado |
|---|---|---|---|---|---|
| D-T9-01 | Si hay una rutina o un control ocasional; qué dispara la revisión, con qué frecuencia y cuántas cancelaciones hay | E-8, P-09 | P-T9-01, P-T9-16 | No | Abierta |
| D-T9-02 | Dónde se ve el abono (tarjeta del cargo, otra cuenta, Excel o ERP), quién lo emite, cuánto tarda y qué filtro lo ocultaba; si el itinerario muestra el reembolso | E-10 | P-T9-06, P-T9-11 | No | Abierta |
| D-T9-03 | Qué hace Daniel mientras el abono no llega: cuánto espera, a quién se reclama y quién reclama | E-10, P-13 | P-T9-05 | El seguimiento de pendientes, no; el reclamo, sí, aceptado por escrito | Abierta |
| D-T9-04 | Qué hace si el abono no coincide: parcial, comisión, otra moneda, varios abonos o crédito para otro viaje | E-10, E-7 | P-T9-07 | Sí, aceptada por escrito | Abierta |
| D-T9-05 | Dónde queda constancia de la conciliación y cómo categoriza T4 el abono | E-7, E-11, P-29 | P-T9-04, P-T9-13 | No | Abierta |
| D-T9-06 | Qué buzón recibe los avisos del socio y las notificaciones de Expedia, y quién autoriza su lectura | P-11, P-30, RG-05 | P-T9-09; la autorización, Miki | Sí, aceptada por escrito | Abierta |
| D-T9-07 | Alcance: cancelaciones o cambios de la aerolínea; vuelos comprados directamente; hoteles y otras plataformas; otros viajeros; otras entidades | P-25 | P-T9-10 | Sí, aceptada por escrito | Abierta |
| D-T9-08 | Si el proyecto de Expedia ya señala hoy cancelaciones o reembolsos | E-12, AS-1 | P-T9-12 | Sí | Abierta |
| D-T9-09 | Cómo se refleja en el reembolso de viaje al cliente (T11) un vuelo de proyecto que se cancela | — | P-T9-14 | Sí | Abierta |
| D-T9-10 | Qué vía de consulta de Expedia es compatible con sus condiciones de uso | P-31 | Fabián y Miki; no va a Daniel | Sí | Abierta |
| D-T9-11 | Si un vuelo cancelado revierte puntos, y si un crédito para otro viaje deja vuelos sin cargo que T6 no vería | D-T6-13, E-9 | P-T9-15 | Sí | Abierta |
| D-T9-12 | Qué marca Daniel en la vista filtrada, en qué archivo, hoja y columna [S 45:45] | — | P-T9-02 | No | Abierta |
| D-T9-13 | Con qué dato se unen el aviso, el itinerario y el abono; qué pasa si la misma cancelación llega por dos vías | — | P-T9-03 | No | Abierta |
| D-T9-14 | Dónde cancela el socio y si alguien tiene que pedir el reembolso | — | P-T9-08 | Sí | Abierta |
| D-T9-15 | Quién decide sobre una diferencia o un crédito, a quién se escala y qué papel tiene Miki | P-13 | P-T9-17 | Sí, aceptada por escrito | Abierta |

## 10. Tandas de preguntas por mensaje

**Formato**

- Daniel valida solo por mensajes, sin reunión (plan de trabajo de Natalia, 2026-12-11). — Explícito
- Una tanda por mensaje, por un canal privado. La siguiente se envía cuando llega la respuesta de la anterior.
- Las preguntas van de mayor a menor impacto. Cada una cabe en una línea y remite a su duda.
- Las respuestas no llevan importes, tickets, itinerarios ni correos. Si hace falta un ejemplo real, va por canal privado a `fuentes/`.
- D-T9-10 y las autorizaciones son para Fabián y Miki; no van en estas tandas.

**Tanda 1 — ¿Hay un proceso y cómo se sigue?**

1. **P-T9-01.** ¿Revisas las cancelaciones con alguna frecuencia, o solo cuando llega un aviso o las ves en Expedia? ¿Qué vía te llega primero casi siempre? (D-T9-01)
2. **P-T9-02.** En la sesión, antes de quitar el filtro, pusiste algo en la vista. ¿Qué anotas, en qué archivo, hoja y columna? (D-T9-12)
3. **P-T9-03.** ¿Con qué dato unes el aviso con el abono: importe, fecha, aerolínea, ticket o número de itinerario? ¿Te ha llegado la misma cancelación por dos vías? (D-T9-13)
4. **P-T9-04.** ¿Dónde queda que un reembolso ya llegó y cuadró? ¿Llevas una lista de los pendientes? (D-T9-05)

**Tanda 2 — El abono**

5. **P-T9-05.** Si el abono no llega, ¿cuánto esperas, a quién se le reclama y quién lo hace? (D-T9-03)
6. **P-T9-06.** ¿Dónde aparece el abono: en la misma tarjeta del cargo, en otra cuenta o en el ERP? ¿Lo emite Expedia o la aerolínea? ¿Qué filtro lo ocultaba en la sesión? (D-T9-02)
7. **P-T9-07.** ¿Alguna vez el abono fue distinto del cargo, llegó en varias partes, en otra moneda o como crédito para otro viaje? ¿Qué hiciste? (D-T9-04)
8. **P-T9-08.** ¿Dónde cancela el socio, en Expedia o en la aerolínea? ¿El reembolso sale solo o alguien tiene que pedirlo? (D-T9-14)

**Tanda 3 — Avisos y alcance**

9. **P-T9-09.** ¿A qué buzón llegan los avisos del socio y las notificaciones de Expedia? ¿Los recibe alguien más? (D-T9-06)
10. **P-T9-10.** ¿Entran también las cancelaciones o los cambios de la aerolínea, los vuelos comprados directamente, los hoteles, los viajes de otras personas u otras entidades? (D-T9-07)
11. **P-T9-11.** ¿El itinerario de Expedia muestra el importe y el estado del reembolso? (D-T9-02)
12. **P-T9-12.** ¿El proyecto de Expedia de tu asistente ya señala cancelaciones o reembolsos? (D-T9-08)

**Tanda 4 — Relaciones y medición**

13. **P-T9-13.** ¿Cómo queda categorizada en el Excel la línea del abono después de la categorización? (D-T9-05)
14. **P-T9-14.** Si el vuelo cancelado era de un proyecto, ¿cambia lo que se cobra al cliente como reembolso de viaje? (D-T9-09)
15. **P-T9-15.** ¿Un vuelo cancelado revierte puntos? ¿Lo sacas de la revisión de puntos? (D-T9-11)
16. **P-T9-16.** ¿Cuántas cancelaciones hay en un mes normal? ¿Podrías anotar durante unas semanas, por caso, los seis datos de la sección 8, sin importes? (D-T9-01; P-09)
17. **P-T9-17.** Cuando el abono no cuadra, ¿quién decide qué hacer? ¿Miki aprueba algo o solo se le informa? (D-T9-15)

**Tanda 5 — Sobre el modelo propuesto** (se envía después de su primera respuesta)

18. **P-T9-18.** Si se llevara una lista de las cancelaciones pendientes, con su fecha y su estado, ¿dónde te sirve verla y cada cuánto quieres que te avise? ([modelo](2-modelo.md), 7.5)

**Pedido: grabación corta de pantalla de dos casos**

- **Qué:** una grabación de pocos minutos con dos casos reales:
  - T9-1: una cancelación cuyo abono ya llegó;
  - T9-2: una cancelación pendiente o con diferencia: abono parcial, distinto o crédito para otro viaje.
- **Qué mostrar:** de dónde sale el aviso, qué marca Daniel en el Excel y dónde y cómo busca el abono.
- **Cómo se entrega:** por un canal privado, solo a Natalia. Se guarda en `fuentes/`, que no se versiona. En el repositorio solo queda el identificador del caso (T9-1, T9-2) y lo que se aprende, sin datos.
- **Condiciones:**
  - consentimiento por escrito antes de grabar ([guía de observación](../../../02-entendimiento/guia-observacion-daniel.md));
  - los correos de otra persona se muestran solo con la autorización de su titular (P-11);
  - la grabación sirve para validar el entendimiento, no como línea base, porque Daniel explica mientras trabaja.
- Con los dos casos de la sesión y estos dos, la validación cubre cuatro casos reales, al menos uno excepcional, como pide la metodología para cerrar la fase 1. — Inferido

**Después de las respuestas**

- Actualizar las secciones 3 a 8 y [2-modelo.md](2-modelo.md), y cerrar las dudas respondidas.
- Anotar en la [bitácora](../../../00-bitacora.md) y en la sección 11 qué se validó y qué se corrigió.

## 11. Registro de validación

| Fecha | Quién valida | Qué se validó (sección, regla o paso) | Casos recorridos | Resultado | Correcciones | Incidencias abiertas aceptadas por escrito |
|---|---|---|---|---|---|---|
| | | | | | | |
