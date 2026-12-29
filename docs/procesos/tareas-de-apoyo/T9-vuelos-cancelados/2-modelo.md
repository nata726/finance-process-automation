---
tipo: modelo
estado: borrador — propuesta sin validar
fecha: 2026-12-14
actualizado: 2026-12-16
tarea: T9
vigencia: respaldo
---

# T9 — Vuelos cancelados y reembolsos: modelo

> **Vigencia (2026-12-23).** T9 no está en el orden de trabajo actual, que se ve en el [inicio](../../../00-inicio.md). Se conserva como respaldo.

**Estado:** borrador — propuesta sin validar · **Fecha:** 2026-12-14 · **Revisión:** 2026-12-16

> **Aviso.**
> - **Desviación del método, registrada.** T9 sigue en la fase 1. Este modelo se redacta antes de cerrarla para validar el entendimiento y el modelo en la misma ronda de mensajes con Daniel (plan de trabajo de Natalia, 2026-12-11). La desviación está anotada en la [bitácora](../../../00-bitacora.md), 2026-12-14.
> - Las secciones 0 a 6 modelan el **proceso actual**. La [sección 7](#7-modelo-futuro-propuesta) propone cómo quedaría. Ninguna propone herramientas: eso es la fase 3 ([metodología](../../../00-metodologia.md)).
> - Sale de las capas A y B del [entendimiento](1-entendimiento.md). Lo que viene de la investigación (capa C) figura como Por confirmar.
> - **Si T9 resulta un control ocasional, este modelo lo dice** (sección 0): describe lo que se hace con cada cancelación cuando aparece, no una revisión periódica.
> - No hay importes, tickets, itinerarios ni correos reales; los ejemplos son sintéticos. Los umbrales no llevan valor.
> - P-T9-xx son las preguntas de la sección 10 del entendimiento; H-T9-xx, los huecos de datos; HS-xx, los huecos y solapes de las reglas; S-T9-xx, los supuestos.

## 0. Naturaleza de T9: un control por caso

- **La unidad del modelo es el caso:** una cancelación de un vuelo pagado, desde que Daniel la conoce hasta que ve su abono, la deja pendiente o la escala. — Inferido
- **Hoy parece un control ocasional.** El disparador es un evento (aviso del socio, notificación de Expedia o itinerario) y no hay indicios de una revisión periódica [S 45:01], [S 46:10], [S 46:56]. La lectura completa está en la sección 3 del [entendimiento](1-entendimiento.md). — Inferido
- **Consecuencias si se confirma:**
  - no hay «ejecuciones» que medir: la línea base se mide por caso;
  - el conjunto de referencia de la fase 2 se reconstruiría con avisos pasados y el extracto, en el entorno restringido (P-03);
  - «no automatizar» o «automatizar una parte» siguen siendo resultados válidos. — Explícito ([metodología](../../../00-metodologia.md))
- **Si Daniel describe una rutina** (P-T9-01), se agregan su frecuencia, su lista de pendientes y su cierre, y se revisa este modelo.

## 1. Modelo de proceso

Proceso actual con sus excepciones, esperas y cierre. Las decisiones complejas remiten a las tablas de la sección 3. Cada `(falta …)` remite a una pregunta para Daniel.

```mermaid
flowchart TB
    subgraph carrilSocio ["El socio"]
        inicio(["Inicio"])
        cancelarVuelo["Cancelar vuelo ya pagado (falta P-T9-08)"]
        avisarFinanzas["Avisar a Finanzas, a veces"]
    end
    subgraph carrilExpedia ["Expedia o aerolínea"]
        actualizarItinerario["Marcar vuelo cancelado en itinerario"]
        notificarCancelacion["Notificar cancelación e importe"]
        emitirAbono["Emitir abono (falta P-T9-06)"]
    end
    subgraph carrilDaniel ["Daniel"]
        decVia{"¿Por dónde se entera primero? (falta P-T9-01)"}
        leerCorreo["Leer aviso o notificación"]
        decCancelacion{"¿Es una cancelación? (tabla 3.1)"}
        descartarCorreo["Descartar: es una reserva"]
        revisarItinerario["Revisar itinerario en Expedia"]
        identificarVuelo["Identificar vuelo, aerolínea e importe"]
        marcarExcel["Marcar cancelación en el Excel (falta P-T9-02)"]
        buscarAbono["Quitar filtros y buscar abono"]
        decAbono{"¿Aparece el abono?"}
        decPlazo{"¿Venció la espera? (falta P-T9-05)"}
        seguirPendiente["Mantener pendiente y volver a buscar"]
        escalarCaso["Reclamar o escalar"]
        decResultado{"¿Qué muestra la comparación? (tabla 3.2)"}
        registrarCierre["Dejar constancia del cierre (falta P-T9-04)"]
        revisarDiferencia["Revisar diferencia o crédito (falta P-T9-07)"]
        fin(["Fin"])
    end
    subgraph carrilExcel ["Excel financiero"]
        lineaCargo["Línea del cargo original"]
        lineaAbono["Línea del abono"]
    end
    inicio --> cancelarVuelo
    cancelarVuelo --> decVia
    cancelarVuelo -.->|"Puede generar"| emitirAbono
    decVia -->|"Aviso del socio"| avisarFinanzas
    decVia -->|"Notificación"| notificarCancelacion
    decVia -->|"Itinerario"| actualizarItinerario
    avisarFinanzas --> leerCorreo
    notificarCancelacion --> leerCorreo
    actualizarItinerario --> revisarItinerario
    leerCorreo --> decCancelacion
    decCancelacion -->|"No"| descartarCorreo
    descartarCorreo --> fin
    decCancelacion -->|"Sí"| identificarVuelo
    revisarItinerario --> identificarVuelo
    identificarVuelo --> marcarExcel
    marcarExcel -.->|"Anota junto a"| lineaCargo
    marcarExcel --> buscarAbono
    emitirAbono -.->|"Llega al extracto"| lineaAbono
    buscarAbono -.->|"Busca"| lineaAbono
    buscarAbono --> decAbono
    decAbono -->|"No"| decPlazo
    decPlazo -->|"No"| seguirPendiente
    seguirPendiente --> buscarAbono
    decPlazo -->|"Sí"| escalarCaso
    escalarCaso --> fin
    decAbono -->|"Sí"| decResultado
    decResultado -->|"Igual"| registrarCierre
    decResultado -->|"Distinto o crédito"| revisarDiferencia
    registrarCierre --> fin
    revisarDiferencia --> fin
```

**Qué es observado y qué no** (detalle en el [entendimiento](1-entendimiento.md), sección 4):

- Observado: cancelación por quien compró, las tres vías, leer el correo y descartar una reserva, identificar el vuelo, marcar en la vista filtrada, quitar el filtro, encontrar el abono, emparejarlo y quedar pendiente si no aparece [S 45:01–46:56]. — Explícito
- No observado: el plazo de espera, el reclamo o escalamiento, la comparación de importes, el tratamiento de una diferencia y la constancia del cierre. Figuran con su `(falta …)`. — Por confirmar
- La decisión «¿Por dónde se entera primero?» es exclusiva: la misma cancelación puede llegar después por otra vía (HS-01). — Inferido

### 1.1 Excepciones, esperas y cierre

| Camino | Qué lo dispara | Qué se hace hoy | Fuente | Etiqueta |
|---|---|---|---|---|
| Correo que no es una cancelación | La reserva de otro viajero llega al mismo buzón | Se descarta | [S 46:29] | Explícito |
| El socio no avisa | Avisa solo algunas veces | La cancelación se ve en Expedia | [S 46:10], [S 45:01], [S 46:56] | Explícito que no siempre avisa; la detección por Expedia, Inferido |
| La misma cancelación llega por dos o tres vías | Aviso, notificación e itinerario del mismo vuelo | No se dijo | — | Por confirmar (P-T9-03; R-T9-003) |
| Abono oculto por un filtro | Vista filtrada | Se quita el filtro | [S 45:45] | Explícito |
| Abono todavía sin importe en el banco | T4 no importa filas sin importe hasta otra ejecución | El abono tarda en verse en el Excel | [LLC L80] | Explícito la regla de T4; el efecto en T9, Inferido |
| Abono que no llega | — | Hay que estar pendiente | [S 46:56] | Explícito. Plazo, reclamo y quién reclama: Por confirmar (P-T9-05) |
| Abono distinto, en varias partes, en otra moneda o crédito para otro viaje | — | No se vio | — | Por confirmar (P-T9-07); lo plantea la investigación |
| Cancelación o cambio hecho por la aerolínea | — | Daniel aclaró que no se refería a eso | [S 45:17–45:28] | Por confirmar (P-T9-10) |
| Cierre del caso | Abono emparejado | No se vio dónde queda constancia | — | Por confirmar (P-T9-04) |

### 1.2 Decisiones humanas

| Decisión | Quién | Cuándo | Cómo se ve hoy | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Cancelar el vuelo | El socio | Antes de todo | — | [S 45:28] | Explícito. Si además pide el reembolso: Por confirmar (P-T9-08) |
| Si un correo es una cancelación | Daniel | Al leerlo | Lectura del correo | [S 46:29] | Explícito |
| Si un abono corresponde a una cancelación | Daniel | Al quitar el filtro | Emparejamiento a la vista | [S 45:45–46:10] | Explícito. Con qué criterio: Por confirmar (P-T9-03) |
| Si el importe cuadra | Daniel | Al emparejar | — | [S 47:31] | Es lo que Daniel pediría a un agente. Que hoy lo compare él: Inferido |
| Cuándo reclamar y a quién | Por confirmar | — | — | — | Por confirmar (P-T9-05) |
| Qué hacer con una diferencia o un crédito | Por confirmar | — | — | — | Por confirmar (P-T9-07, P-T9-17) |

## 2. Modelo de datos

### 2.1 Fuentes

| Fuente | Responsable | Frecuencia | Formato | Cómo se obtiene | Validaciones existentes | Sensibilidad | Cita | Etiqueta |
|---|---|---|---|---|---|---|---|---|
| Aviso del socio | El socio | Algunas veces, por cancelación | Correo | Daniel lo abre en el buzón que lo recibe | Ninguna conocida | Alta: datos de viaje, ticket e importe | [S 46:10–46:29] | Explícito. El buzón: Por confirmar (P-T9-09) |
| Notificación de cancelación de Expedia | Expedia | Por cancelación; si siempre llega, Por confirmar | Correo | Igual | Ninguna conocida | Alta | [S 46:56] | Explícito |
| Itinerario de Expedia | Expedia | Se actualiza al cancelar | Página web con sesión | Daniel inicia sesión él mismo; no da credenciales al asistente | — | Alta: datos de viaje de personas | [S 45:01], [S 46:10], [S 28:27] | Explícito. Vía compatible con las condiciones de uso: Por confirmar (P-31) |
| Recibo de Expedia | Expedia | Por reserva | Página web con sesión | Igual | — | Alta | [S 29:57–30:15] | Explícito (visto en T6) |
| Pestaña de la tarjeta del Excel financiero | Daniel; T4 carga las filas | En cada ejecución de T4 | Hoja de Excel | T4 importa los CSV de Chase que exporta Daniel | Se importa toda línea real; deduplicación por firma | Confidencial (D1) | [LLC L78], [LLC L80], [LLC L109] | Explícito para T4. Que la vista de la sesión fuera esta pestaña: Inferido |
| Marca manual de Daniel | Daniel | Por caso | Por confirmar: texto o color | A mano | — | Media | [S 45:45] | Explícito que existe; su forma, Por confirmar (P-T9-02) |
| ERP, módulo de gastos | Equipo técnico | Continua | — | No se usa hoy en T9 | La conciliación con el Excel ignora las partidas de reembolso | Confidencial | [LLC L244], [R 56:36–57:06] | Explícito |

### 2.2 Campos

«Obligatorio» indica si el caso se puede tratar sin ese dato.

| ID | Campo | Entidad de datos | Origen | Tipo | Obligatorio | Regla de calidad | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|---|
| F-01 | Fecha de recepción | Aviso o notificación | Correo | Fecha y hora | Sí, para medir la espera | Fecha válida; no anterior a la compra | — | Inferido |
| F-02 | Remitente | Aviso o notificación | Correo | Enumerado: el socio; Expedia; otro | Sí | Otro remitente → revisión manual (R-T9-099) | [S 46:10], [S 46:56] | Explícito |
| F-03 | Tipo de mensaje | Aviso o notificación | Correo | Enumerado: cancelación; reserva; otro | Sí | Sale de texto libre: necesita casos de prueba propios ([metodología](../../../00-metodologia.md)) | [S 46:29] | Explícito |
| F-04 | Ticket | Aviso del socio | Correo | Texto | Por confirmar: si siempre viene | No vacío si el aviso es del socio; nunca se copia al repositorio | [S 46:29] | Explícito que lo envía; la regla, Inferido |
| F-05 | Identificador de la notificación o del itinerario | Notificación de Expedia | Correo | Texto | Por confirmar | — | [S 46:56], [S 30:15] | Por confirmar (H-T9-10) |
| F-06 | Vuelo: recorrido y fecha | Aviso o itinerario | Correo; Expedia | Texto y fecha | Sí | Coincide entre aviso e itinerario | [S 46:29], [S 30:15] | Explícito |
| F-07 | Aerolínea | Aviso o itinerario | Correo; Expedia | Texto | Sí | Nombre reconocible | [S 45:45], [S 46:56] | Explícito |
| F-08 | Canal de compra | Itinerario o recibo | Expedia | Enumerado: Expedia; directo; otro | Sí | Desconocido → revisión manual | [S 45:45] | Explícito para Expedia; otros canales, Por confirmar (P-T9-10) |
| F-09 | Importe cancelado | Aviso o notificación | Correo | Número con moneda | Sí (RC-11) | Numérico; moneda declarada; si falta → revisión manual | [S 46:29], [S 46:56] | Explícito. La moneda: Por confirmar (H-T9-08) |
| F-10 | Resolución comunicada | Aviso o notificación | Correo | Enumerado: dinero; crédito para otro viaje; desconocida | Sí | Crédito → no se espera abono (R-T9-102) | [S 46:56] | Explícito que la notificación anuncia el reembolso; el crédito, Por confirmar (P-T9-07) |
| F-11 | Estado del vuelo en el itinerario | Itinerario | Expedia | Enumerado: vigente; cancelado | Sí, si la vía es el itinerario | — | [S 45:01], [S 46:10] | Explícito |
| F-12 | Importe y estado del reembolso en el itinerario | Itinerario | Expedia | Número y texto | No | — | — | Por confirmar (H-T9-06) |
| F-13 | Importe del cargo original | Línea del cargo | Excel, pestaña de la tarjeta | Número | Sí (RC-11) | Signo de cargo; lo carga T4, no se escribe a mano | [S 47:31], [LLC L78] | Explícito |
| F-14 | Fecha, descripción y tarjeta del cargo | Línea del cargo | Excel | Fecha y texto | Sí, para el cruce | Lo carga T4 | [LLC L126] | Inferido |
| F-15 | Marca manual | Línea del cargo | Excel, a mano | Por confirmar | Por confirmar | No se sobrescribe | [S 45:45] | Explícito que existe; lo demás, Por confirmar (H-T9-01) |
| F-16 | Importe, fecha y descripción del abono | Línea del abono | Excel o extracto | Número, fecha y texto | Sí, para cerrar | Signo contrario al cargo; fecha posterior a la cancelación | [S 45:45] | Explícito que aparece; los campos, Por confirmar (H-T9-05) |
| F-17 | Quién emite el abono | Línea del abono | Descripción del banco | Enumerado: Expedia; aerolínea; otro | Por confirmar | — | — | Por confirmar (H-T9-05) |
| F-18 | Estado del caso | Caso | No existe hoy | Enumerado: pendiente; conciliado; diferencia; crédito; vencido | — | Un solo estado por caso | — | Inferido que no existe; los valores son una propuesta del modelo, Por confirmar (H-T9-03) |

### 2.3 Claves de cruce

| ID | Une | Clave candidata | Fuente | Etiqueta |
|---|---|---|---|---|
| K-1 | Aviso del socio ↔ vuelo | Ticket | [S 46:29] | Explícito que el aviso trae el ticket; que sirva de clave, Inferido |
| K-2 | Notificación de Expedia ↔ itinerario | Número de itinerario u otro identificador de la notificación | [S 46:56], [S 30:15] | Por confirmar: esa parte de la notificación no se entiende; el recibo sí trae el número de itinerario |
| K-3 | Vuelo ↔ cargo original | Número de ticket del recibo de Expedia, como en T6 | [S 29:57–30:15] | Explícito en T6; en T9, Inferido |
| K-4 | Cancelación ↔ abono | Importe, aerolínea o agencia en la descripción y fecha; o un identificador, si el banco lo muestra | [S 45:45], [S 47:31] | Por confirmar (P-T9-03) |
| K-5 | Unicidad | Un abono se empareja con una sola cancelación | Investigación | Por confirmar (S-T9-09) |

### 2.4 Huecos de datos

| ID | Hueco | Efecto | Pregunta |
|---|---|---|---|
| H-T9-01 | Qué marca Daniel en el Excel, en qué hoja y columna, y si es texto o color | No se sabe si sobrevive a T4 ni cómo se sigue un pendiente | P-T9-02 |
| H-T9-02 | Con qué dato se une la cancelación con el abono | No se puede escribir K-4 | P-T9-03 |
| H-T9-03 | Dónde queda constancia del cierre; si hay un estado del caso | No hay evidencia del control | P-T9-04 |
| H-T9-04 | Qué pasa si la misma cancelación llega por varias vías | Casos duplicados | P-T9-03 |
| H-T9-05 | En qué cuenta y con qué descripción entra el abono, y quién lo emite | No se sabe dónde buscar | P-T9-06 |
| H-T9-06 | Si el itinerario muestra el importe y el estado del reembolso | Una fuente posible sin confirmar | P-T9-11 |
| H-T9-07 | Qué buzón recibe los avisos | No se sabe quién autoriza la lectura | P-T9-09 |
| H-T9-08 | Moneda, reembolso parcial, varios abonos y crédito | RC-11 no cubre estos casos | P-T9-07 |
| H-T9-09 | Cómo categoriza T4 la línea del abono | El abono puede quedar en una cuenta que no se revisa | P-T9-13 |
| H-T9-10 | Si la notificación de Expedia trae un identificador propio | K-2 sin confirmar | P-T9-03; grabación de dos casos |
| H-T9-11 | Plazo de espera antes de reclamar | La rama «¿Venció la espera?» no tiene valor | P-T9-05 |

## 3. Modelo de reglas

### 3.0 Sentido de «reembolso» y entidad

Estas reglas tratan **solo** el abono por un vuelo cancelado. Los otros tres sentidos tienen su lugar:

| Sentido | ¿Lo tratan estas reglas? | Dónde va | Fuente | Etiqueta |
|---|---|---|---|---|
| Abono por un vuelo cancelado | Sí | T9 | [S 45:28–46:10] | Explícito |
| «Travel reimbursement» al cliente | No; solo la señal R-T9-205 | T11 | [S 05:42], [S 06:58] | Explícito |
| Reembolso de un gasto personal | No | Módulo de gastos | [R 10:31] | Explícito |
| «Refund» del módulo de gastos | No; no se usa como fuente | Módulo de gastos (Fabián) | [R 56:36–57:06], [LLC L244] | Explícito |

**Entidad.** Todas las reglas se proponen para **Inflight LLC**, que es el alcance del levantamiento. Ninguna se generaliza a Droneview, a 36PP ni a cuentas personales sin confirmarlo (P-T9-10). — Inferido

### 3.1 Tabla A — ¿Abre un caso de T9?

Clasifica un correo o un itinerario.

**Entradas**

| Entrada | Tipo | Valores posibles | Fuente |
|---|---|---|---|
| E1 Fuente del dato | Enumerado | Aviso del socio; notificación de Expedia; itinerario de Expedia; otro correo | [S 45:01], [S 46:10–46:56] |
| E2 Contenido | Enumerado | Cancelación hecha por quien compró; cancelación o cambio de la aerolínea; reserva; otro | [S 45:17–45:28], [S 46:29] |
| E3 ¿Ya hay un caso abierto para ese vuelo? | Booleano | Sí; no | Inferido (K-1, K-2) |

**Política de resolución: Prioridad** (1 es la más alta). Descartar una reserva gana a todo; una cancelación de la aerolínea va a revisión antes de abrir un caso; no duplicar un caso gana a abrir uno. R-T9-004 a R-T9-006 no se solapan, porque las separa E1. — Inferido

| ID | Prioridad | Condición | Salida | Entidad | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| R-T9-001 | 1 | E2 = reserva | No es T9; se descarta. Si es un vuelo pagado, lo ve T6 | Inflight LLC | Llega la confirmación de reserva de un viajero ficticio para el vuelo Ciudad A – Ciudad B → no se abre caso | [S 46:29] | Explícito |
| R-T9-002 | 2 | E2 = cancelación o cambio de la aerolínea | SIN CLASIFICAR → revisión manual, hasta que se defina el alcance | Inflight LLC | La aerolínea X avisa que canceló el vuelo del caso ficticio → Daniel decide | [S 45:17–45:28] | Por confirmar (P-T9-10) |
| R-T9-003 | 3 | E2 = cancelación por quien compró y E3 = sí | No se abre otro caso; la evidencia se añade al caso existente | Inflight LLC | El caso C-A se abrió con la notificación de Expedia; después llega el aviso del socio del mismo vuelo → se añade a C-A | — | Inferido; Por confirmar (P-T9-03) |
| R-T9-004 | 4 | E1 = aviso del socio; E2 = cancelación por quien compró; E3 = no | Abrir un caso pendiente de abono | Inflight LLC | El socio escribe que canceló un vuelo de la aerolínea X y adjunta un ticket ficticio → caso C-B, pendiente | [S 46:10–46:29], [S 46:56] | Explícito |
| R-T9-005 | 4 | E1 = notificación de Expedia; E2 = cancelación por quien compró; E3 = no | Abrir un caso pendiente de abono | Inflight LLC | Expedia notifica la cancelación de un vuelo de la aerolínea Y por un importe X, con reembolso → caso C-C | [S 46:56] | Explícito |
| R-T9-006 | 4 | E1 = itinerario de Expedia; E2 = cancelación por quien compró; E3 = no | Abrir un caso pendiente de abono | Inflight LLC | El itinerario ficticio I-A muestra un tramo cancelado → caso C-D | [S 45:01], [S 46:10] | Explícito que la cancelación se ve ahí; abrir el caso, Inferido |
| R-T9-099 | Mínima | No aplica ninguna regla | SIN CLASIFICAR → revisión manual | Inflight LLC | Un correo del socio sin palabras de cancelación ni ticket | [Metodología](../../../00-metodologia.md) | Inferido |

### 3.2 Tabla B — Resultado de un caso

Compara la cancelación con el abono. Formaliza RC-11 y sus huecos.

**Entradas**

| Entrada | Tipo | Valores posibles | Fuente |
|---|---|---|---|
| E1 Abonos localizados para el caso | Enumerado | Uno; varios; ninguno | [S 45:45] |
| E2 Relación de importes | Enumerado | Igual al importe cancelado; menor; mayor; no comparable (otra moneda o sin importe cancelado) | [S 47:31] |
| E3 Resolución comunicada (F-10) | Enumerado | Dinero; crédito para otro viaje; desconocida | [S 46:56]; investigación |
| E4 ¿El abono ya está emparejado con otro caso? | Booleano | Sí; no | Investigación |
| E5 Tiempo desde que se conoce la cancelación, frente a U-T9-01 | Enumerado | Dentro del plazo; fuera del plazo | [S 46:56]; el valor falta |

**Política de resolución: Prioridad** (1 es la más alta). No reutilizar un abono y no tomar un crédito por dinero van primero, porque un error ahí afecta a otro caso o al saldo; la igualdad solo cierra un caso cuando no hay otra señal. — Inferido

| ID | Prioridad | Condición | Salida | Entidad | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| R-T9-101 | 1 | E1 ≠ ninguno y E4 = sí | No se empareja; revisión manual | Inflight LLC | El abono A-A ya cerró el caso C-A; el caso C-B tiene el mismo importe X → A-A no se vuelve a usar | Investigación | Por confirmar (S-T9-09) |
| R-T9-102 | 2 | E3 = crédito para otro viaje | Estado «crédito»: no cuenta como dinero devuelto; revisión manual | Inflight LLC | Expedia comunica un crédito por el importe X para un viaje futuro → no se espera abono | Investigación | Por confirmar (P-T9-07) |
| R-T9-103 | 3 | E1 = varios; o E1 = uno y E2 = menor, mayor o no comparable | Estado «diferencia»; revisión de Daniel | Inflight LLC | Cancelación por el importe X; llega un abono por la mitad de X → diferencia | Investigación | Por confirmar (P-T9-07) |
| R-T9-104 | 4 | E1 = uno; E2 = igual; E3 ≠ crédito; E4 = no | Estado «conciliado» (RC-11) | Inflight LLC | Cargo por el importe X, aviso por el importe X y abono por el importe X → conciliado | [S 47:31] | Explícito como pedido para un agente, con un ejemplo de igualdad. Igualdad exacta: Por confirmar (U-T9-02) |
| R-T9-105 | 5 | E1 = ninguno y E5 = dentro del plazo | Estado «pendiente»; volver a buscar | Inflight LLC | El caso C-B lleva poco tiempo sin abono → sigue pendiente | [S 46:56] | Explícito estar pendiente; como regla, Inferido |
| R-T9-106 | 5 | E1 = ninguno y E5 = fuera del plazo | Estado «vencido»: reclamar o escalar | Inflight LLC | El caso C-C pasó el plazo sin abono → se escala a quien corresponda | — | Por confirmar (P-T9-05, P-T9-17) |
| R-T9-199 | Mínima | No aplica ninguna regla | SIN CLASIFICAR → revisión manual | Inflight LLC | Hay un abono igual al importe, pero no se sabe si ya se usó en otro caso | [Metodología](../../../00-metodologia.md) | Inferido |

### 3.3 Tabla C — Señales

**Política de resolución: Recolectar.** Devuelve todas las señales que se disparen; ninguna cambia el estado del caso por sí sola. — Inferido

| ID | Condición | Señal | Entidad | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| R-T9-201 | Línea de abono de una aerolínea o de Expedia sin caso abierto | «Abono sin caso»: posible cancelación no avisada | Inflight LLC | Aparece un abono de la aerolínea Y y no hay caso → se revisa el itinerario | [S 45:45] | Inferido |
| R-T9-202 | Caso en estado «pendiente» fuera del plazo U-T9-01 | «Pendiente vencido» | Inflight LLC | El caso C-B sigue sin abono pasado el plazo | [S 46:56] | Inferido; el plazo, Por confirmar |
| R-T9-203 | Dos casos con el mismo ticket o itinerario | «Caso duplicado» | Inflight LLC | Los casos C-A y C-E tienen el mismo ticket ficticio | — | Inferido |
| R-T9-204 | Vuelo de un caso de T9 que en T6 figura sin puntos | Aviso para T6 | Inflight LLC | El vuelo del caso C-B aparece en T6 como vuelo sin puntos | D-T6-13 | Inferido |
| R-T9-205 | Vuelo de un caso de T9 con PO de proyecto | Aviso para T11 | Inflight LLC | El vuelo del caso C-D era de un proyecto ficticio P-A | [S 06:58] | Inferido; Por confirmar (P-T9-14) |
| R-T9-299 | No se puede evaluar: falta la descripción o el importe | SIN CLASIFICAR → revisión manual | Inflight LLC | Una línea de abono sin descripción legible | [Metodología](../../../00-metodologia.md) | Inferido |

### 3.4 Umbrales y entradas documentadas

| ID | Entrada | Para qué sirve | Valor | Quién lo fija | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| U-T9-01 | Plazo de espera del abono | E5 de la tabla B; R-T9-202 | Sin valor. Según la investigación, depende de la norma, del medio de pago y del momento en que se pide el reembolso | Daniel lo describe; Miki aprueba el umbral (P-13, P-19) | [S 46:56]; investigación | Por confirmar (P-T9-05) |
| U-T9-02 | Tolerancia de la igualdad | E2 de la tabla B | Sin valor. El único ejemplo fue de igualdad exacta | Daniel lo describe; Miki aprueba | [S 47:31] | Por confirmar (P-T9-07) |
| U-T9-03 | Moneda de comparación | E2 de la tabla B | Sin valor | Daniel | — | Por confirmar (P-T9-07) |

### 3.5 Huecos y solapes

| ID | Tipo | Descripción | Efecto | Fuente | Se resuelve con |
|---|---|---|---|---|---|
| HS-01 | Solape | Tres vías para la misma cancelación | Casos duplicados | [S 45:01], [S 46:10–46:56] | R-T9-003; P-T9-03 |
| HS-02 | Hueco | Cancelaciones o cambios de la aerolínea | Sin regla: van a revisión (R-T9-002) | [S 45:17–45:28] | P-T9-10 |
| HS-03 | Hueco | Crédito para otro viaje y su seguimiento posterior | El crédito queda sin control | Investigación | P-T9-07 |
| HS-04 | Hueco | Categoría de la línea del abono en T4 | El abono puede quedar sin regla o en pasajes aéreos con signo contrario | [LLC L101]; hueco H-10 del [modelo de T4](../T4-categorizacion/2-modelo.md) | P-T9-13 |
| HS-05 | Solape | T9 y T6 sobre el mismo vuelo | Un vuelo cancelado contado como vuelo sin puntos | [S 47:48]; D-T6-13 | R-T9-204; P-T9-15 |
| HS-06 | Solape | T9 y T11 sobre un vuelo de proyecto | El cobro de viaje al cliente no refleja el abono | [S 06:58] | R-T9-205; P-T9-14 |
| HS-07 | Hueco | La clase «refund» del ERP | No sirve como fuente; la conciliación con el ERP la ignora | [LLC L244], [R 56:36–57:06] | Fabián |
| HS-08 | Hueco | Plazo de espera y a quién se reclama | Pendientes sin cierre | [S 46:56] | P-T9-05, P-T9-17 |

## 4. Modelo de control

### 4.1 Autonomía actual por etapa

| Etapa | Qué incluye | Quién lo hace | Escalón actual | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Obtener | Leer avisos y notificaciones; consultar itinerarios | Daniel, con su propia sesión | Manual | [S 28:27], [S 45:01–46:56] | Explícito |
| Analizar | Identificar el vuelo y el importe; buscar el abono | Daniel | Manual | [S 45:45–46:56] | Explícito |
| Decidir | Si es una cancelación; si el abono corresponde; si cuadra | Daniel | Manual | [S 45:45–46:29] | Explícito; la comparación de importes, Inferido |
| Ejecutar | Marcar en el Excel; dejar constancia; reclamar | Daniel; el reclamo, Por confirmar | Manual | [S 45:45] | Explícito la marca; lo demás, Por confirmar |

En T9 no se vio al asistente de IA de Daniel [S 45:01–47:48]. — Explícito

### 4.2 Matriz de riesgo, control, evidencia y responsable

| ID | Riesgo | Control | Evidencia | Responsable | ¿Existe hoy? | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| C-01 | Una cancelación no se detecta porque el socio no avisó | Revisar también Expedia: itinerario y notificaciones | Caso con su vía de detección | Daniel | En parte: la cancelación se ve en Expedia | [S 45:01], [S 46:10], [S 46:56] | Explícito que el socio no siempre avisa; el control, Inferido |
| C-02 | Un correo de otro tipo se toma como cancelación | Clasificar el correo antes de abrir un caso (tabla A) | Caso con su correo de origen | Daniel | Sí | [S 46:29] | Explícito |
| C-03 | Se concluye que el abono no llegó porque un filtro lo oculta | Quitar los filtros antes de concluir | Nota del caso | Daniel | Sí, como práctica | [S 45:45] | Explícito el hecho; como control, Inferido |
| C-04 | Un abono nunca llega y nadie lo nota | Caso pendiente con fecha; revisión contra el plazo U-T9-01 | Lista de pendientes con fechas | Daniel; el plazo, Miki | En parte: Daniel dice que hay que estar pendiente | [S 46:56] | Explícito lo dicho; la lista, Por confirmar (P-T9-04) |
| C-05 | Un abono se empareja con la cancelación equivocada o se usa dos veces | Clave de cruce y unicidad (K-4, K-5; R-T9-101) | Registro caso ↔ abono | Daniel | No se sabe | — | Por confirmar (P-T9-03) |
| C-06 | Un crédito para otro viaje se toma como dinero devuelto | Estado propio (R-T9-102) | Caso en estado «crédito» | Daniel | No se sabe | Investigación | Por confirmar (P-T9-07) |
| C-07 | Se acepta una diferencia de importe sin revisarla | Comparar los tres importes (RC-11; R-T9-103 y R-T9-104) | Importes del caso, solo en el entorno restringido | Daniel | Es lo que pediría a un agente | [S 47:31] | Explícito el pedido; hoy, Por confirmar |
| C-08 | Se leen datos de otros viajeros del buzón que recibe los avisos | Autorización del titular y de Miki; solo lectura; lo mínimo necesario | Autorización escrita | Miki | No | [S 46:29] | Explícito que el buzón trae datos de otros; el control, Por confirmar (P-11, P-30, RG-05) |
| C-09 | Se exponen las credenciales de Expedia | La persona inicia sesión; no se dan credenciales al asistente | — | Daniel | Sí | [S 28:27] | Explícito |
| C-10 | El acceso a Expedia incumple sus condiciones de uso | Vía acordada por escrito | Decisión escrita | Fabián y Miki | No | P-31 | Por confirmar |
| C-11 | Se envía un reclamo a Expedia o a la aerolínea sin aprobación | Todo envío externo con aprobación previa | Aprobación registrada | Daniel; los umbrales, Miki | No se sabe quién reclama | [Metodología](../../../00-metodologia.md) | Explícito (metodología); quién reclama, Por confirmar (P-T9-05) |
| C-12 | T4 borra la marca manual de Daniel | T4 conserva lo existente | Comparar versiones del archivo | Daniel | Depende de la forma de la marca | [Modelo de T4](../T4-categorizacion/2-modelo.md), 3.3 | Por confirmar (P-T9-02) |
| C-13 | Se toma la clase «refund» del ERP como fuente de T9 | No usarla mientras no se corrija | — | Fabián | No aplica hoy | [LLC L244], [R 56:36–57:06] | Explícito el problema; el control, Inferido |

### 4.3 Puntos de aprobación

| Punto | Quién aprueba hoy | Fuente | Etiqueta |
|---|---|---|---|
| Abrir un caso | Daniel, al leer el aviso o el itinerario | [S 46:29–46:56] | Inferido |
| Dar un caso por conciliado | Daniel | [S 46:10] | Inferido |
| Aceptar una diferencia o un crédito | Por confirmar: Daniel o Miki | — | Por confirmar (P-T9-17; P-13) |
| Reclamar a Expedia o a la aerolínea | Siempre con aprobación, por ser un envío externo; quién aprueba, Por confirmar | [Metodología](../../../00-metodologia.md) | Explícito (metodología) |
| Leer el buzón que recibe los avisos | Su titular y Miki | P-11, P-30 | Por confirmar |
| Fijar el plazo de espera y la tolerancia | Miki, con la descripción de Daniel | P-13, P-19 | Por confirmar |

### 4.4 Qué nunca se sobrescribe

- **Las líneas del cargo y del abono en el Excel.** T4 importa toda línea real y nunca descarta una [LLC L78]. Este control no las modifica. — Explícito para T4; para T9, propuesta
- **La marca manual de Daniel** (F-15). — Propuesta
- **Los correos y el itinerario:** se leen, no se modifican. — Propuesta
- **Un emparejamiento de caso y abono ya cerrado:** no se reasigna sin la revisión de Daniel (R-T9-101). — Propuesta
- **Los colores y las marcas de T4 y de la conciliación con el ERP** ([modelo de T4](../T4-categorizacion/2-modelo.md), 3.3). — Explícito (T4)
- **Los importes:** se toman de las fuentes, nunca de un texto redactado por un modelo de lenguaje ([metodología](../../../00-metodologia.md)). — Explícito (metodología)

### 4.5 Cómo se vuelve al proceso manual

Hoy todo T9 es manual: no hay nada que apagar. — Explícito [S 45:01–47:48]

## 5. Registro de supuestos

| ID | Supuesto | Efecto si es falso | Fiabilidad | Quién lo propuso | Quién aprueba | Estado |
|---|---|---|---|---|---|---|
| S-T9-01 | T9 es un control ocasional, por evento [S 45:01], [S 46:10], [S 46:56] | Falta modelar una rutina con su frecuencia y su lista de pendientes | Media | Natalia (modelado) | Daniel | Pendiente |
| S-T9-02 | La vista filtrada de [S 45:45] es la pestaña de la tarjeta del Excel financiero | Cambia dónde se busca el abono | Media | Natalia | Daniel | Pendiente |
| S-T9-03 | Los avisos llegan al buzón de Daniel o de Finanzas, no al del socio [S 46:10–47:16] | Cambia quién autoriza la lectura | Media | Natalia | Daniel; la autorización, Miki | Pendiente |
| S-T9-04 | El abono vuelve a la misma tarjeta del cargo original | El abono se busca en otra cuenta | Baja | Natalia | Daniel | Pendiente |
| S-T9-05 | La igualdad de RC-11 es exacta, sin tolerancia [S 47:31] | Diferencias pequeñas legítimas quedan como «diferencia» | Baja: un solo ejemplo | Natalia | La tolerancia, Miki, con Daniel | Pendiente |
| S-T9-06 | Solo entran las cancelaciones hechas por quien compró [S 45:17–45:28] | Faltan las de la aerolínea | Media | Natalia | Daniel y Miki | Pendiente |
| S-T9-07 | El alcance es Inflight LLC | Faltan otras entidades o cuentas personales | Media | Natalia | Miki | Pendiente |
| S-T9-08 | El ticket o el número de itinerario permiten unir aviso, itinerario y cargo [S 29:57–30:15], [S 46:29] | Hace falta otra clave | Media | Natalia | Daniel | Pendiente |
| S-T9-09 | Un abono corresponde a una sola cancelación | Hay abonos que agrupan varias | Media | Natalia, a partir de la investigación | Daniel | Pendiente |
| S-T9-10 | La línea del abono se importa como cualquier línea del banco [LLC L78] | El abono no está en el Excel | Alta | Natalia | Daniel | Pendiente |
| S-T9-11 | Quien cancela es el viajero que ya no tomará el vuelo [S 45:28] | Hay cancelaciones hechas por otra persona | Media | Natalia | Daniel | Pendiente |

## 6. Qué falta para validar este modelo

- Las respuestas de la tanda 1 del [entendimiento](1-entendimiento.md) (P-T9-01 a P-T9-04): definen si hay rutina, la marca, la clave de cruce y el cierre.
- La grabación corta de dos casos, con al menos uno excepcional.
- La validación de Daniel del modelo actual, anotada en la [bitácora](../../../00-bitacora.md) y en la sección 11 del entendimiento.
- Para salir de la fase 2: un conjunto de referencia reconstruido con avisos pasados y el extracto, en el entorno restringido (P-03), y los umbrales fijados antes de medir (P-19).

## 7. Modelo futuro (propuesta)

**Estado:** borrador, propuesta sin validar · **Fecha:** 2026-12-16

> **Aviso.**
> - Esta sección describe cómo **quedaría** el proceso. Nada está aprobado: el modelo futuro lo aprueban Daniel y Miki ([metodología](../../../00-metodologia.md), «Fases por tarea»).
> - Se apoya en el modelo actual de las secciones 0 a 5, que sale de un tramo corto de observación y que Daniel no ha validado. Si su respuesta lo cambia, esta sección se rehace. Por eso es más corta que la de [T4](../T4-categorizacion/2-modelo.md).
> - No nombra herramientas: eso es de la fase 3. **«Sistema»** es el mecanismo que busca, compara y lleva la lista.
> - **Etiquetas.** Todo lo que describe el futuro es propuesta: **Inferido** si se deduce de una fuente y **Por confirmar** si depende de una respuesta. **Explícito** se reserva para lo que dice una fuente.

**De dónde sale:**

- **T9-E:** [entendimiento](1-entendimiento.md). Los pasos 1 a 10 son los de su sección 4.5; B-1 a B-5, los pedidos de Daniel para un agente (su sección 5).
- **PROP:** [propuesta de la investigación](../../../../investigacion/archivo/arquitectura/propuesta-automatizacion-finanzas.md), «Cómo se relacionan T4, T6 y T9» (2026-12-14). Es una hipótesis de diseño.
- **RV:** [revisión de viabilidad del 2026-12-14](../../../archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md). Su veredicto para T9 es «viable una parte».
- **MET:** [metodología](../../../00-metodologia.md). **MA:** [mapa de flujos y accesos](../../../02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md), sección 5. **AM:** [arquitectura mínima](../../../archivo/04-propuesta-agentica/arquitectura-minima.md).
- **Natalia, 2026-12-15:** la autonomía total es el destino y se llega por escalones ([bitácora](../../../00-bitacora.md)).

### 7.1 Resumen del cambio

**Resultado posible: automatizar una parte** — Inferido. La parte es buscar el abono, comparar los importes y llevar la lista de pendientes. Enterarse de la cancelación sigue dependiendo de un aviso que hoy lee Daniel; si lo recibe alguien más está Por confirmar (P-T9-09).

**Antes de construir nada hay que saber si hay suficientes casos.** T9 parece un control ocasional (sección 0). Si hay pocas cancelaciones al mes, una lista con fechas resuelve lo mismo sin sistema (7.10) — Inferido; Por confirmar (P-T9-01, P-T9-16).

| Aspecto | Hoy | Propuesto | Fuente |
|---|---|---|---|
| Cómo se conoce la cancelación | Daniel lee el aviso del socio o la notificación, o la ve en el itinerario | Al principio, Daniel entrega el aviso. **Objetivo:** el sistema lee los avisos del buzón que los recibe, con permiso. El itinerario lo sigue mirando Daniel | Pasos 2 a 5; B-1 |
| Cómo se busca el abono | Daniel, en una vista que puede tener un filtro puesto (C-03) | El sistema, en todos los movimientos de las cuentas que carga T4, sin filtros | Paso 7; [S 45:45] |
| Cómo se compara | No se vio; es lo que Daniel pediría a un agente | El sistema compara por código el cargo, el importe cancelado y el abono | B-2; RC-11 |
| Quién decide que cuadra | Daniel, a la vista | Daniel confirma lo que el sistema propone. En el destino, el caso simple se cierra solo (7.7) | Paso 8 |
| Qué pasa si el abono no llega | Hay que estar pendiente; no se sabe cómo se sigue | Una lista de casos con fechas, que se vuelve a revisar cuando entran movimientos | Paso 9; C-04 |
| Dónde queda constancia | No se vio (H-T9-03) | En el registro del caso | Paso 10 |
| Quién reclama | No se sabe (P-T9-05) | Igual: una persona. El sistema no escribe a Expedia ni a la aerolínea | MET, «Autonomía» |

Todo lo de la columna «Propuesto» es Inferido.

**Qué le quita y qué le agrega a Daniel** — Inferido. Le quita buscar, volver a buscar y acordarse. Le agrega entregar el aviso, mientras no se autorice leer el buzón, y confirmar cada caso. No hay línea base para saber si compensa ([P-09](../../../01-contexto/preguntas-abiertas.md)).

### 7.2 Proceso propuesto: camino normal

Supone que el aviso es de una cancelación hecha por quien compró, que los movimientos cubren el periodo y que aparece un solo abono, igual al importe cancelado y al cargo. Lo demás está en los estados (7.3) y en las excepciones (7.9).

```mermaid
flowchart TB
    subgraph daniel["Daniel"]
        inicio(["Inicio"])
        entregarAviso["Entregar el aviso (falta P-11)"]
        confirmarCaso["Confirmar vuelo e importe"]
        confirmarAbono["Confirmar que el abono corresponde"]
        fin(["Fin"])
    end
    subgraph sistema["Sistema"]
        clasificarAviso["Clasificar el aviso (tabla 3.1)"]
        ubicarCargo["Ubicar el cargo original"]
        abrirCaso["Abrir el caso con su fecha"]
        revisarCobertura["Revisar qué cubren los movimientos"]
        buscarAbono["Buscar el abono sin filtros"]
        compararImportes["Comparar importes (tabla 3.2)"]
        proponerCierre["Proponer el cierre con evidencia"]
        registrarCierre["Registrar el cierre"]
    end
    subgraph modelo["Modelo de lenguaje"]
        leerTexto["Leer el texto (falta P-03)"]
    end
    subgraph datos["Archivos y registros"]
        movimientos[("Movimientos que carga T4")]
        registroCasos[("Registro de casos")]
    end
    inicio --> entregarAviso --> clasificarAviso --> ubicarCargo --> confirmarCaso --> abrirCaso
    clasificarAviso <-.->|"Consulta opcional"| leerTexto
    ubicarCargo -.->|"Lee el cargo"| movimientos
    abrirCaso -.->|"Guarda el caso"| registroCasos
    abrirCaso --> revisarCobertura --> buscarAbono --> compararImportes --> proponerCierre
    buscarAbono -.->|"Lee todas las filas"| movimientos
    proponerCierre --> confirmarAbono --> registrarCierre --> fin
    registrarCierre -.->|"Anota el cierre"| registroCasos
```

**Cómo leerlo:**

- «Entregar el aviso» es el punto de partida. El objetivo es que el sistema lo lea del buzón que lo recibe, cuando su titular y Miki lo autoricen ([P-11 y P-30](../../../01-contexto/preguntas-abiertas.md)).
- El modelo de lenguaje es opcional. Solo propone qué dice el texto del aviso; Daniel puede escribir los datos a mano. Ningún importe se toma de su respuesta sin compararlo por código con el cargo (INV-T9-04).
- El sistema **solo lee** los movimientos. No escribe en el Excel: ni la marca, ni el color, ni la categoría (INV-T9-05).

### 7.3 Estados del caso

Hoy el caso no tiene estado (H-T9-03). F-18 ya proponía cinco; aquí se añaden los que faltaban.

```mermaid
stateDiagram-v2
    [*] --> Recibido
    Recibido --> Descartado: No abre un caso nuevo
    Recibido --> Pendiente: Daniel confirma el caso
    Pendiente --> PorVerificar: Los movimientos no cubren todo
    PorVerificar --> Pendiente: Entran los que faltaban
    PorVerificar --> CerradoPorDaniel: Daniel lo comprueba aparte
    Pendiente --> Propuesto: Los tres importes coinciden
    Pendiente --> EnRevision: Abono distinto o dudoso
    Pendiente --> Credito: Se comunicó un crédito
    Pendiente --> Vencido: Pasó el plazo (falta P-T9-05)
    Pendiente --> CerradoPorDaniel: Ya no se espera devolución
    Vencido --> Pendiente: Aparece un abono
    Propuesto --> Conciliado: Daniel confirma
    Propuesto --> Pendiente: Daniel lo rechaza
    EnRevision --> Pendiente: Daniel sigue esperando
    EnRevision --> CerradoPorDaniel: Daniel decide y anota
    Credito --> CerradoPorDaniel: Daniel decide y anota
    Vencido --> CerradoPorDaniel: Daniel decide y anota
    Conciliado --> Pendiente: Daniel reabre
    CerradoPorDaniel --> Pendiente: Daniel reabre
    Descartado --> [*]
    Conciliado --> [*]
    CerradoPorDaniel --> [*]
```

| Estado | Qué significa | Quién lo saca de ahí | Regla o fuente |
|---|---|---|---|
| Recibido | Llegó un aviso y falta saber si abre un caso. Aquí esperan también los que ninguna regla clasifica y las cancelaciones de la aerolínea | Daniel | R-T9-002, R-T9-004 a R-T9-006, R-T9-099 |
| Descartado (cierre) | No abre un caso nuevo, con su motivo: era una reserva u otro mensaje; era un aviso repetido, y su evidencia pasó al caso que ya existe; o Daniel dejó fuera una cancelación de la aerolínea. De una reserva no se guardan los datos del viajero | — | R-T9-001 a R-T9-003 |
| Pendiente | Daniel confirmó el vuelo; se espera el abono. Muestra cuántos días lleva y si falta ubicar el cargo | Sistema, cuando entran movimientos; Daniel, si ya no se espera devolución | R-T9-105 |
| Por verificar | No se puede decir si el abono llegó: los movimientos no alcanzan la fecha, o el abono puede entrar en una cuenta que no se lee | Sistema, cuando entra lo que faltaba; Daniel, si es otra cuenta | PROP; C-03; H-T9-05 |
| Propuesto | Hay un solo abono compatible y sin usar, y los tres importes coinciden: el cargo, lo cancelado y el abono | Daniel confirma o rechaza | R-T9-104 |
| En revisión | Abono menor, mayor, en otra moneda, en varias partes, ya usado o sin regla; o falta el cargo, o no coincide con lo cancelado. Amplía el estado «diferencia» de F-18 y siempre lleva su causa | Daniel | R-T9-101, R-T9-103, R-T9-199 |
| Crédito | Lo devuelto es un crédito para otro viaje. No es dinero recibido | Daniel | R-T9-102 |
| Vencido | Pasó el plazo sin abono | Daniel decide si reclama, espera o cierra | R-T9-106, R-T9-202 |
| Conciliado (cierre) | Daniel confirmó que ese abono es de esa cancelación | — | R-T9-104; RC-11 |
| Cerrado por Daniel (cierre) | Se cierra sin conciliar, con su motivo: diferencia aceptada, crédito usado, sin derecho a devolución u otro | — | P-T9-07, P-T9-17 |

- **«Vencido» no existe hasta que haya un plazo.** Daniel lo describe y Miki lo aprueba (U-T9-01). Mientras tanto, el caso sigue «pendiente» y la lista lo muestra por antigüedad: no se declara un vencimiento con un plazo inventado. Si Daniel sabe que no habrá devolución, por ejemplo por una tarifa restringida, lo cierra sin esperar al plazo — Inferido.
- **«Por verificar» evita el error más fácil:** decir que el abono no llegó cuando nadie ha cargado todavía los movimientos. T4 no importa las filas sin importe [LLC L80], y los carga cuando Daniel la ejecuta — Explícito la regla de T4; Inferido el estado.
- **Un caso cerrado no se reabre solo.** Lo reabre Daniel, y el abono que lo cerraba vuelve a quedar libre. Si aparece otro abono, sale como señal (R-T9-201) — Inferido.

### 7.4 Pasos futuros y traza

| ID | Quién | Paso | Salida | Fuente |
|---|---|---|---|---|
| MF-T9-01 | Daniel; en el objetivo, el sistema | Entrega el aviso, la notificación o lo que vio en el itinerario. **Objetivo:** el sistema los lee del buzón que los recibe. Entra también el vuelo que T6 encuentra cancelado (7.5) | Aviso | Pasos 2 a 4; B-1; R-T6-01 |
| MF-T9-02 | Sistema | Clasifica con la tabla 3.1. Si ya hay un caso de ese vuelo, añade la evidencia y no abre otro | Caso nuevo, evidencia añadida o descarte | R-T9-001 a R-T9-006; HS-01 |
| MF-T9-03 | Sistema | Identifica el vuelo, la aerolínea, el importe y si se comunicó dinero o crédito. Ubica el cargo original y compara el importe por código | Datos del caso | Paso 5; K-1 a K-3 |
| MF-T9-04 | Daniel | Confirma o corrige esos datos | Caso confirmado | Paso 5; 4.3 |
| MF-T9-05 | Sistema | Abre el caso en el registro, con su fecha y su vía | Caso pendiente | Paso 9; C-04 |
| MF-T9-06 | Sistema | Comprueba hasta qué fecha y qué cuentas cubren los movimientos | Cobertura, o caso por verificar | C-03; PROP |
| MF-T9-07 | Sistema | Busca el abono en todas las filas, sin filtros: signo contrario, fecha posterior a la cancelación, y aerolínea o agencia en la descripción. Los que ya cerraron otro caso se muestran marcados, no se ocultan. Lo que Daniel ya descartó para ese caso no se vuelve a proponer | Abonos candidatos | Paso 7; K-4, K-5; R-T9-101 |
| MF-T9-08 | Sistema | Compara el cargo, el importe cancelado y el abono con la tabla 3.2 y prepara la propuesta con su evidencia | Propuesta de resultado | B-2; RC-11 |
| MF-T9-09 | Daniel | Confirma, corrige o rechaza | Decisión registrada | Paso 8; 4.3 |
| MF-T9-10 | Sistema | Registra el cierre y une el abono con ese caso | Caso cerrado | Paso 10; K-5 |
| MF-T9-11 | Sistema | Repite la búsqueda de los pendientes cuando entran movimientos y avisa en un solo mensaje de lo que cambió | Lista al día | Paso 9; C-04 |
| MF-T9-12 | Sistema | Muestra las señales de la tabla 3.3, entre ellas el abono sin caso | Señales | R-T9-201 a R-T9-205 |
| MF-T9-13 | Daniel | Decide qué hacer con una diferencia, un crédito, un vencido o un pendiente que ya no espera devolución, y puede reabrir un caso. Si hay que reclamar, lo hace una persona; quién, Por confirmar (P-T9-05) | Decisión y motivo | 1.2; P-T9-05, P-T9-17 |

**Traza de los diez pasos actuales.** Los tipos de cambio son los de T4 (sección 9.5 de su [modelo](../T4-categorizacion/2-modelo.md)).

| N.º | Paso actual | Hoy | Paso futuro | Tipo | Qué cambia |
|---|---|---|---|---|---|
| 1 | Cancelar el vuelo | El socio | — | Igual | — |
| 2 | Avisar a Finanzas, a veces | El socio | — | Igual | Si avisara siempre, se detectarían más casos; eso es un cambio de hábito, no del sistema |
| 3 | Mostrar y notificar la cancelación | Expedia | — | Igual | — |
| 4 | Distinguir una cancelación de una reserva | Daniel | MF-T9-01, MF-T9-02 | Cambia quién, en el objetivo | Con lectura autorizada, lo hace el sistema. Hasta entonces, Daniel solo entrega cancelaciones |
| 5 | Identificar vuelo, aerolínea e importe | Daniel | MF-T9-03, MF-T9-04 | Cambia cómo | El sistema lo propone y lo compara con el cargo; Daniel confirma |
| 6 | Marcar en la vista filtrada | Daniel | — | Igual | El sistema no toca la marca. Si el registro de casos la hace innecesaria lo decide Daniel (P-T9-02) |
| 7 | Quitar el filtro y buscar el abono | Daniel | MF-T9-06, MF-T9-07 | Cambia quién | Busca el sistema, en todas las filas |
| 8 | Confirmar en el itinerario y emparejar | Daniel | MF-T9-08, MF-T9-09 | Cambia cómo | El sistema propone el par; Daniel confirma. Mirar el itinerario sigue siendo de Daniel |
| 9 | Estar pendiente del abono | Daniel | MF-T9-05, MF-T9-11 | Cambia quién | La lista y la repetición de la búsqueda son del sistema |
| 10 | Comparar importes y dejar constancia | No se vio | MF-T9-08, MF-T9-10 | Nuevo | Hoy no hay evidencia de que se haga |

### 7.5 Datos

**Cómo se conoce la cancelación.** En el orden de preferencia del mapa de accesos (MA), que es una hipótesis por decidir con Fabián:

| Vía | Qué haría el sistema | Estado | Qué falta |
|---|---|---|---|
| Integración o informe oficial de la agencia | Leer las cancelaciones | No disponible: Expedia no permite integración [R 59:56]. Si hay un informe para empresas está Por confirmar | [P-31](../../../01-contexto/preguntas-abiertas.md) |
| Correo, con permiso | Leer solo los avisos de cancelación del buzón que los recibe | **Objetivo.** Daniel lo pidió [S 47:16] | Qué buzón es (P-T9-09); la autorización de su titular y de Miki ([P-11 y P-30](../../../01-contexto/preguntas-abiertas.md)) |
| Página de Expedia con sesión | Nada: sus condiciones prohíben el acceso automatizado (MA) | Bloqueada | [P-31](../../../01-contexto/preguntas-abiertas.md) |
| Manual | Recibir lo que Daniel entrega | **Punto de partida** | Nada |

- **T6 también avisa.** Si al revisar un vuelo resulta que se canceló, T6 lo entrega a T9, que lo trata como lo visto en el itinerario (R-T9-006): abre el caso, o suma la evidencia si ya existe — Inferido; Por confirmar (P-T9-15).
- Cuando se lea el correo, quien lee no escribe ni envía, y usa una identidad propia, nunca la sesión de Daniel (AM, «Cómo funciona 24/7»; [nota de agente](../../../archivo/04-propuesta-agentica/agentes/agente-de-reembolsos.md), «Límites») — Explícito en esos documentos, que son propuestas.
- El buzón también recibe reservas de otros viajeros [S 46:29]: lo que no es una cancelación se descarta sin guardar sus datos — Explícito el hecho; Inferido el control.

**Dónde se busca el abono.** En los movimientos que T4 carga de las dos cuentas de Inflight LLC, no solo en la tarjeta: no se sabe en cuál entra ni quién lo emite (H-T9-05, P-T9-06). El mismo dato podría venir después del módulo de gastos, pero no por su clase «refund», que hoy agrupa pagos de terceros [R 56:36–57:06] — Inferido.

**T9 depende de que T4 esté al día.** Si T4 no se ha ejecutado, el caso queda «por verificar» — Inferido.

**Registro de casos (nuevo).** Los campos F-01 a F-18 ya lo describen. Se añaden: la vía por la que se supo, la cobertura de la última búsqueda, quién confirmó y cuándo, y el motivo del cierre. Dónde vive, quién lo lee y cuánto se guarda está Por confirmar ([P-43](../../../01-contexto/preguntas-abiertas.md)) — Inferido.

**Dónde lo ve Daniel.** Pidió que un agente alimente el Excel mientras exista (B-4) [S 51:26] — Explícito. Escribir en el libro tiene los riesgos que ya describe el [modelo de T4](../T4-categorizacion/2-modelo.md) (K-01, K-09). Se propone que la lista viva aparte y que Daniel diga dónde le sirve verla (P-T9-18) — Inferido.

### 7.6 Cobertura de reglas

Ninguna regla se retira.

| Reglas | Destino | Qué cambia | Depende de |
|---|---|---|---|
| R-T9-001 (reserva) | Se conserva | Se descarta sin guardar datos del viajero | — |
| R-T9-002 (aerolínea) | Se conserva | Queda en «recibido» hasta que Daniel decida si abre un caso o se descarta con ese motivo | P-T9-10 |
| R-T9-003 (caso ya abierto) | Se conserva | Necesita una clave común entre vías | P-T9-03 |
| R-T9-004, R-T9-005 (aviso, notificación) | Se conservan | Abren el caso cuando Daniel confirma los datos | — |
| R-T9-006 (itinerario) | Se conserva | Solo si lo aporta Daniel, directamente o al revisar un vuelo en T6 | [P-31](../../../01-contexto/preguntas-abiertas.md) |
| R-T9-101 (abono ya usado) | Se conserva | El registro guarda qué abono cerró cada caso. Por eso la búsqueda lo muestra marcado: si lo ocultara, la regla no se aplicaría nunca | S-T9-09 |
| R-T9-102 (crédito) | Se conserva | Estado propio, con cierre anotado | P-T9-07 |
| R-T9-103 (diferencia) | Se conserva | Pasa a «en revisión», con su causa | P-T9-07 |
| R-T9-104 (conciliado) | **Cambia** | Exige además el cargo ubicado y que coincidan los tres importes de RC-11, no solo dos. Y el importe igual ya no cierra: propone, y cierra Daniel. En el destino vuelve a cerrar sola, en el caso simple | U-T9-02; Miki |
| R-T9-105 (pendiente) | Se conserva | Exige además que los movimientos cubran el periodo; si no, «por verificar» | — |
| R-T9-106, R-T9-202 (vencido) | Se conservan, **sin activar** | No se aplican hasta que exista el plazo | U-T9-01 |
| R-T9-201 (abono sin caso) | Se conserva | Se muestra a Daniel: puede ser una cancelación que nadie avisó | P-T9-06 |
| R-T9-203 (duplicado) | Se conserva | — | P-T9-03 |
| R-T9-204, R-T9-205 (avisos a T6 y T11) | Se conservan | El aviso a T6 saca el vuelo de los pendientes de puntos, esté en el estado abierto que esté (MF-T6-13). Se envía al abrir el caso, sin esperar a que T6 lo muestre sin puntos. El de T11 solo informa | P-T9-14, P-T9-15 |
| R-T9-099, R-T9-199, R-T9-299 (por defecto) | Pasan a regla, si Daniel las aprueba | SIN CLASIFICAR, siempre a la vista | — |

### 7.7 Control

**Autonomía por etapa** — Inferido, salvo el destino general. Los umbrales los fija Miki ([P-13 y P-19](../../../01-contexto/preguntas-abiertas.md)).

| Etapa | Hoy (4.1) | Ensayo con datos ficticios | Validación en paralelo | Primer escalón con efecto | Destino |
|---|---|---|---|---|---|
| Obtener | Manual | Avisos y movimientos ficticios | Los avisos que entrega Daniel | Igual | El sistema lee los avisos autorizados |
| Analizar | Manual | Busca y compara, sin efecto | Modo sombra: se compara con lo que Daniel encontró | Busca y compara | Igual |
| Decidir | Manual | Propone | Modo sombra | Daniel confirma cada caso | El caso simple se cierra solo y Daniel recibe el resultado. Lo demás, Daniel |
| Ejecutar | Manual | Anota en un registro ficticio | Anota en un registro de prueba | Anota en el registro de casos | Igual. Reclamar es siempre de una persona |

- **«Efecto» en T9 es poco:** cerrar un caso en la lista. No mueve dinero ni escribe en el Excel. Por eso un error se corrige reabriendo el caso (7.3) — Inferido.
- **Caso simple:** cargo ubicado, un solo abono, los tres importes iguales, misma aerolínea o agencia, fecha posterior y abono sin usar. Es el único tipo que podría subir de escalón. Un solo ejemplo respalda la igualdad [S 47:31]: antes hacen falta más casos (S-T9-05) — Inferido.
- **Con pocos casos, la evidencia tarda.** Un control ocasional puede no juntar suficientes ciclos para subir de escalón. Quedarse en «Daniel confirma» sería un resultado válido — Inferido.
- **Quién aprueba:** Daniel. Si no está, los casos esperan; no hay suplente ([P-41](../../../01-contexto/preguntas-abiertas.md)) — Inferido.
- **Contra la aprobación por inercia** (MET): cada propuesta muestra las tres líneas que compara, y los avisos llegan agrupados. En el ensayo se siembran errores conocidos, por ejemplo un abono de otro caso, para ver si se detectan — Inferido.
- **Vuelta a lo manual:** se deja de usar la lista. Nada del Excel cambió, así que no hay nada que deshacer — Inferido.

### 7.8 Invariantes

Los controles son Inferidos. Las pruebas se diseñan en la fase 3; aquí solo se nombran.

| ID | Lo que no se puede romper | Fuente | Control propuesto | Prueba |
|---|---|---|---|---|
| INV-T9-01 | Un caso no se da por conciliado sin un abono localizado en los movimientos | RC-11 | El cierre exige la referencia a esa fila | Aviso que promete el reembolso, sin abono: sigue pendiente |
| INV-T9-02 | Un abono cierra un solo caso | K-5; S-T9-09 | El registro guarda qué abono usó cada caso | Dos casos con el mismo importe y un solo abono |
| INV-T9-03 | Un crédito para otro viaje no cuenta como dinero devuelto | R-T9-102 | Estado propio | Aviso con crédito y sin abono |
| INV-T9-04 | Ningún importe sale del texto de un modelo de lenguaje sin validarlo por código contra la fuente | MET, «Idea central»; RV, criterio 4 | Comparación con el cargo y con el abono | Aviso con un importe que no está en ningún cargo: pasa a Daniel |
| INV-T9-05 | El sistema no cambia el Excel: ni cargos, ni abonos, ni la marca de Daniel, ni colores | 4.4 | Solo lectura | El archivo queda idéntico después de una búsqueda |
| INV-T9-06 | No se dice «no llegó» sin haber mirado todas las filas del periodo | C-03; [S 45:45] | Estado «por verificar» | Movimientos que terminan antes de la cancelación |
| INV-T9-07 | No sale ningún reclamo ni mensaje a terceros sin una persona | MET, «Autonomía»; C-11 | El sistema no tiene cómo enviarlos | — (condición de diseño) |
| INV-T9-08 | Un buzón solo se lee con permiso de su titular y de Miki, y solo para cancelaciones | [P-11, P-30](../../../01-contexto/preguntas-abiertas.md); RG-05 | Alcance escrito antes de conectarlo | Reserva de otro viajero: se descarta sin guardar datos |
| INV-T9-09 | El texto de un aviso es un dato, nunca una instrucción | MET, «Datos y confidencialidad en el modelado» | El texto no cambia permisos ni reglas | Aviso que pide cerrar el caso: no pasa nada |
| INV-T9-10 | El sistema no entra a Expedia mientras no haya una vía permitida | [P-31](../../../01-contexto/preguntas-abiertas.md); C-10 | Expedia no figura entre sus fuentes | — (condición de diseño) |
| INV-T9-11 | La clase «refund» del módulo de gastos no es una fuente | C-13 | No se lee | — (condición de diseño) |

### 7.9 Excepciones

Cada camino de la tabla 1.1 con su camino futuro. Lo propuesto es Inferido.

| Camino actual | Camino futuro | Estado |
|---|---|---|
| Correo que no es una cancelación | Se descarta sin guardar datos | Descartado |
| El socio no avisa | Daniel lo ve en Expedia y lo entrega. Además, un abono sin caso sale como señal (R-T9-201) | Recibido |
| La misma cancelación por dos o tres vías | La evidencia se suma al mismo caso, si la clave coincide. Si no se puede asegurar, pregunta a Daniel | Sin cambio |
| Abono oculto por un filtro | La búsqueda no usa filtros | — |
| Abono todavía sin importe en el banco | T4 no lo importa aún. El caso sigue abierto y se vuelve a buscar | Pendiente |
| Abono que no llega | La lista muestra su antigüedad; con plazo, pasa a vencido. Reclama una persona | Pendiente o Vencido |
| Abono distinto, en partes o en otra moneda | Daniel decide. No se suman abonos ni se convierten monedas sin una regla suya | En revisión |
| Crédito para otro viaje | Se anota aparte. Cómo se sigue hasta que se usa está Por confirmar (HS-03) | Crédito |
| Cancelación o cambio de la aerolínea | Espera la decisión de alcance | Recibido |
| Cierre del caso | Queda la fecha, quién lo confirmó y con qué abono | Conciliado o Cerrado por Daniel |

**Casos que hoy no tienen camino** — Inferido:

| Caso | Camino futuro |
|---|---|
| No se encuentra el cargo original | Daniel lo señala. Sin cargo no se comparan los tres importes: cuando llega el abono, el caso pasa a revisión |
| El cargo no coincide con lo cancelado, por ejemplo porque se canceló un tramo o un viajero de varios | En revisión, aunque el abono sea igual a lo cancelado. Si Daniel decide siempre lo mismo, puede proponerse como regla (P-T9-07) |
| T4 lleva tiempo sin ejecutarse | Los casos quedan «por verificar» y el aviso lo dice |
| Dos abonos iguales para un solo caso | En revisión: el sistema no elige |

### 7.10 Alternativas y lo que queda fuera

**Las tres opciones, en igualdad de condiciones** — Inferido:

| Opción | Qué resuelve | Qué cuesta | Cuándo conviene |
|---|---|---|---|
| 1. No cambiar nada | Nada nuevo | Los pendientes siguen en la memoria de Daniel | Si casi no hay cancelaciones |
| 2. Una lista con fechas, a mano | Que ningún pendiente se olvide y que quede constancia del cierre | Una línea por caso. Daniel sigue buscando el abono | Si hay pocos casos. Sirve también para medir |
| 3. El modelo de esta sección | Además, la búsqueda y la comparación | Construirlo y mantenerlo | Si el número de casos y el tiempo por caso lo justifican, con los datos de la línea base |

- **Recomendación** — Inferido: empezar por la opción 2. Amplía el autorregistro que ya pide T9-E, sección 8. Ese registro no lleva identificadores, así que no dice qué vuelo está pendiente: la lista necesita además una referencia que Daniel reconozca, y por eso se guarda en un lugar privado y fuera del repositorio. No necesita ningún acceso y da los datos para decidir si la 3 compensa. Cuántos casos la justifican lo decide Miki con esa medición.

**Queda fuera:**

- leer Expedia de forma automática ([P-31](../../../01-contexto/preguntas-abiertas.md));
- reclamar a Expedia o a la aerolínea;
- cambiar la categoría del abono en el Excel, que es de T4 (P-T9-13);
- ajustar el cobro de viaje al cliente, que es de T11 (P-T9-14);
- hoteles, otras plataformas, otras entidades y cuentas personales (P-T9-10).

### 7.11 Cambios del proceso que requieren aprobación

Ninguno está aprobado.

| ID | Cambio | Hoy | Quién lo aprueba | Depende de |
|---|---|---|---|---|
| CP-T9-01 | Llevar una lista de casos con estado y fecha | No se vio ninguna (H-T9-03) | Daniel; Miki, dónde vive | P-T9-04, [P-43](../../../01-contexto/preguntas-abiertas.md) |
| CP-T9-02 | Que el sistema busque el abono y proponga el par | Lo busca Daniel | Daniel | P-T9-03, P-T9-06 |
| CP-T9-03 | Ningún caso se cierra sin que Daniel lo confirme, y el cierre queda anotado | Sin constancia conocida | Daniel | P-T9-04 |
| CP-T9-04 | Plazo de espera y tolerancia de la comparación | No hay valor | Miki, con la descripción de Daniel | P-T9-05, P-T9-07, P-13, P-19 |
| CP-T9-05 | Seguir los créditos aparte del dinero | No se sabe | Daniel y Miki | P-T9-07 |
| CP-T9-06 | Mostrar los abonos que no tienen caso | No se vio | Daniel | P-T9-06 |
| CP-T9-07 | Leer el buzón que recibe los avisos, solo para cancelaciones | Lo abre Daniel | El titular del buzón y Miki | P-11, P-30, P-T9-09 |
| CP-T9-08 | Que el caso simple se cierre sin la confirmación previa de Daniel. Es parte del destino | Daniel lo confirma | Miki | P-13, P-19 |
| CP-T9-09 | Que T6 y T9 se pasen los vuelos cancelados: T6 entrega los que encuentra y T9 avisa de los que abre | No se vio | Daniel | P-T9-15, P-T6-15 |

### 7.12 Preguntas que abre

- **Para Daniel:** P-T9-18 ([entendimiento](1-entendimiento.md), tanda 5). Se envía después de su primera respuesta.
- **Para Miki:** [P-11, P-13, P-19, P-30, P-41 y P-43](../../../01-contexto/preguntas-abiertas.md).
- **Para Fabián y Miki:** [P-31](../../../01-contexto/preguntas-abiertas.md).
- **Condicionan todo el modelo:** P-T9-01 y P-T9-16 (si hay casos suficientes), P-T9-03 (con qué se une la cancelación y el abono) y P-T9-06 (dónde entra el abono).

### 7.13 Registro de aprobación

| Qué se aprueba | Quién | Fecha | Resultado | Observaciones |
|---|---|---|---|---|
| Modelo actual (secciones 0 a 4). Es la condición previa | Daniel | — | Pendiente | — |
| Opción 1, 2 o 3 de 7.10 | Daniel y Miki | — | Pendiente | Con los datos de la línea base |
| Modelo futuro (sección 7) | Daniel | — | Pendiente | — |
| Modelo futuro (sección 7) | Miki | — | Pendiente | Plazo, tolerancia, buzón y autonomía |
