---
tipo: modelo
estado: borrador — propuesta sin validar
fecha: 2026-12-14
tarea: T9
---

# T9 — Vuelos cancelados y reembolsos: modelo

**Estado:** borrador — propuesta sin validar · **Fecha:** 2026-12-14

> **Aviso.**
> - **Desviación del método, registrada.** T9 sigue en la fase 1. Este modelo se redacta antes de cerrarla para validar el entendimiento y el modelo en la misma ronda de mensajes con Daniel (plan de trabajo de Natalia, 2026-12-11). Falta anotar la decisión en la [bitácora](../../00-bitacora.md).
> - Modela el **proceso actual**, no el futuro. No propone diseño ni herramientas: eso es la fase 3 ([metodología](../../00-metodologia.md)).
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
  - «no automatizar» o «automatizar una parte» siguen siendo resultados válidos. — Explícito ([metodología](../../00-metodologia.md))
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
| F-03 | Tipo de mensaje | Aviso o notificación | Correo | Enumerado: cancelación; reserva; otro | Sí | Sale de texto libre: necesita casos de prueba propios ([metodología](../../00-metodologia.md)) | [S 46:29] | Explícito |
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
| R-T9-099 | Mínima | No aplica ninguna regla | SIN CLASIFICAR → revisión manual | Inflight LLC | Un correo del socio sin palabras de cancelación ni ticket | [Metodología](../../00-metodologia.md) | Inferido |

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
| R-T9-103 | 3 | E1 = varios, o E2 = menor, mayor o no comparable | Estado «diferencia»; revisión de Daniel | Inflight LLC | Cancelación por el importe X; llega un abono por la mitad de X → diferencia | Investigación | Por confirmar (P-T9-07) |
| R-T9-104 | 4 | E1 = uno; E2 = igual; E3 ≠ crédito; E4 = no | Estado «conciliado» (RC-11) | Inflight LLC | Cargo por el importe X, aviso por el importe X y abono por el importe X → conciliado | [S 47:31] | Explícito como pedido para un agente, con un ejemplo de igualdad. Igualdad exacta: Por confirmar (U-T9-02) |
| R-T9-105 | 5 | E1 = ninguno y E5 = dentro del plazo | Estado «pendiente»; volver a buscar | Inflight LLC | El caso C-B lleva poco tiempo sin abono → sigue pendiente | [S 46:56] | Explícito estar pendiente; como regla, Inferido |
| R-T9-106 | 5 | E1 = ninguno y E5 = fuera del plazo | Estado «vencido»: reclamar o escalar | Inflight LLC | El caso C-C pasó el plazo sin abono → se escala a quien corresponda | — | Por confirmar (P-T9-05, P-T9-17) |
| R-T9-199 | Mínima | No aplica ninguna regla | SIN CLASIFICAR → revisión manual | Inflight LLC | Hay un abono igual al importe, pero no se sabe si ya se usó en otro caso | [Metodología](../../00-metodologia.md) | Inferido |

### 3.3 Tabla C — Señales

**Política de resolución: Recolectar.** Devuelve todas las señales que se disparen; ninguna cambia el estado del caso por sí sola. — Inferido

| ID | Condición | Señal | Entidad | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| R-T9-201 | Línea de abono de una aerolínea o de Expedia sin caso abierto | «Abono sin caso»: posible cancelación no avisada | Inflight LLC | Aparece un abono de la aerolínea Y y no hay caso → se revisa el itinerario | [S 45:45] | Inferido |
| R-T9-202 | Caso en estado «pendiente» fuera del plazo U-T9-01 | «Pendiente vencido» | Inflight LLC | El caso C-B sigue sin abono pasado el plazo | [S 46:56] | Inferido; el plazo, Por confirmar |
| R-T9-203 | Dos casos con el mismo ticket o itinerario | «Caso duplicado» | Inflight LLC | Los casos C-A y C-E tienen el mismo ticket ficticio | — | Inferido |
| R-T9-204 | Vuelo de un caso de T9 que en T6 figura sin puntos | Aviso para T6 | Inflight LLC | El vuelo del caso C-B aparece en T6 como vuelo sin puntos | D-T6-13 | Inferido |
| R-T9-205 | Vuelo de un caso de T9 con PO de proyecto | Aviso para T11 | Inflight LLC | El vuelo del caso C-D era de un proyecto ficticio P-A | [S 06:58] | Inferido; Por confirmar (P-T9-14) |
| R-T9-299 | No se puede evaluar: falta la descripción o el importe | SIN CLASIFICAR → revisión manual | Inflight LLC | Una línea de abono sin descripción legible | [Metodología](../../00-metodologia.md) | Inferido |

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
| C-11 | Se envía un reclamo a Expedia o a la aerolínea sin aprobación | Todo envío externo con aprobación previa | Aprobación registrada | Daniel; los umbrales, Miki | No se sabe quién reclama | [Metodología](../../00-metodologia.md) | Explícito (metodología); quién reclama, Por confirmar (P-T9-05) |
| C-12 | T4 borra la marca manual de Daniel | T4 conserva lo existente | Comparar versiones del archivo | Daniel | Depende de la forma de la marca | [Modelo de T4](../T4-categorizacion/2-modelo.md), 3.3 | Por confirmar (P-T9-02) |
| C-13 | Se toma la clase «refund» del ERP como fuente de T9 | No usarla mientras no se corrija | — | Fabián | No aplica hoy | [LLC L244], [R 56:36–57:06] | Explícito el problema; el control, Inferido |

### 4.3 Puntos de aprobación

| Punto | Quién aprueba hoy | Fuente | Etiqueta |
|---|---|---|---|
| Abrir un caso | Daniel, al leer el aviso o el itinerario | [S 46:29–46:56] | Inferido |
| Dar un caso por conciliado | Daniel | [S 46:10] | Inferido |
| Aceptar una diferencia o un crédito | Por confirmar: Daniel o Miki | — | Por confirmar (P-T9-17; P-13) |
| Reclamar a Expedia o a la aerolínea | Siempre con aprobación, por ser un envío externo; quién aprueba, Por confirmar | [Metodología](../../00-metodologia.md) | Explícito (metodología) |
| Leer el buzón que recibe los avisos | Su titular y Miki | P-11, P-30 | Por confirmar |
| Fijar el plazo de espera y la tolerancia | Miki, con la descripción de Daniel | P-13, P-19 | Por confirmar |

### 4.4 Qué nunca se sobrescribe

- **Las líneas del cargo y del abono en el Excel.** T4 importa toda línea real y nunca descarta una [LLC L78]. Este control no las modifica. — Explícito para T4; para T9, propuesta
- **La marca manual de Daniel** (F-15). — Propuesta
- **Los correos y el itinerario:** se leen, no se modifican. — Propuesta
- **Un emparejamiento de caso y abono ya cerrado:** no se reasigna sin la revisión de Daniel (R-T9-101). — Propuesta
- **Los colores y las marcas de T4 y de la conciliación con el ERP** ([modelo de T4](../T4-categorizacion/2-modelo.md), 3.3). — Explícito (T4)
- **Los importes:** se toman de las fuentes, nunca de un texto redactado por un modelo de lenguaje ([metodología](../../00-metodologia.md)). — Explícito (metodología)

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
- La validación de Daniel del modelo actual, anotada en la [bitácora](../../00-bitacora.md) y en la sección 11 del entendimiento.
- Para salir de la fase 2: un conjunto de referencia reconstruido con avisos pasados y el extracto, en el entorno restringido (P-03), y los umbrales fijados antes de medir (P-19).
