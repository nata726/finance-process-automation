---
tipo: entendimiento
estado: borrador
fecha: 2026-12-11
tarea: T9
---

# T9 — Vuelos cancelados y reembolsos: entendimiento

**Estado:** borrador · **Fecha:** 2026-12-11

Expediente de la fase 1 de la [metodología](../../00-metodologia.md) para la tarea T9 del [inventario](../../02-entendimiento/inventario-de-tareas.md), dentro del ticket [IFCORE-619](../../02-entendimiento/IFCORE-619-levantamiento.md). Lo valida Daniel.

**Cómo leer este documento**

- **Fuentes:**
  - `[S mm:ss]`: [sesión de observación del 2026-12-09](../../02-entendimiento/sesiones/2026-12-09-observacion.md);
  - `[R mm:ss]`: [reunión de arranque del 2026-12-09](../../01-contexto/2026-12-09-reunion-arranque.md);
  - `[LLC Lnn]`: línea del blueprint de T4 que envió Daniel, que no se versiona.
  - Los códigos P-xx remiten a las [preguntas abiertas](../../01-contexto/preguntas-abiertas.md); E-xx, al [levantamiento](../../02-entendimiento/IFCORE-619-levantamiento.md); RG-xx, a los [riesgos](../../03-restricciones-y-riesgos/riesgos-iniciales.md); D1 a D7, a las decisiones de la reunión; AS-1, a los acuerdos de la sesión.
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
- describir cómo detecta hoy Daniel los vuelos pagados que se cancelan y cómo comprueba que llegó el reembolso;
- separar lo que se sabe de lo que falta;
- preparar la sesión corta con Daniel.

**Qué es T9**

- Si un vuelo pagado se cancela, debe haber un reembolso [S 45:28]. — Explícito
- El caso que mostró Daniel es una cancelación del viajero: el socio titular de la tarjeta ya no iba a tomar el vuelo. No era una cancelación de la aerolínea [S 45:28]. — Explícito
- El control consiste en que el importe cancelado coincida con el abono [S 47:31]. — Explícito
- Daniel quiere que un agente revise los correos y las notificaciones y concilie el cargo con el reembolso [S 47:16]. — Explícito
- Es lo que el ticket llama «retornos de dinero». Lo dijo Daniel en la sesión, según recuerda Natalia, pero no quedó grabado con esas palabras (P-25). — Explícito

**Qué no es T9: los otros «reembolsos» del proyecto**

| Término | Qué es | Dónde va | Fuente | Etiqueta |
|---|---|---|---|---|
| Reembolso de un vuelo cancelado | Abono que devuelve lo pagado por un vuelo que se canceló | T9 | [S 45:28] | Explícito |
| «Travel reimbursement» | Total de los gastos de viaje de un proyecto que se cobra al cliente | T11 | [S 05:42], [S 06:58] | Explícito |
| Reembolso de un gasto personal | Lo que se devuelve cuando hay un gasto personal de por medio; el flujo no está mapeado | Módulo de gastos | [R 10:31] | Explícito |
| Pagos de proveedores tomados como reembolsos | Abonos que el sistema trata como devoluciones y que podrían ser ingresos | Módulo de gastos | [R 56:36–57:06] | Por confirmar |

**Alcance**

| Tema | Situación | Fuente | Etiqueta |
|---|---|---|---|
| Cancelaciones de vuelos pagados que se detectan en Expedia o por correo | Dentro | [S 45:01–46:56] | Explícito |
| Cancelaciones o cambios que hace la aerolínea | No se habló de ellas | [S 45:28] | Por confirmar (D-T9-07) |
| Vuelos comprados directamente a la aerolínea | Uno de los correos era de American Airlines; no se sabe si se compró por Expedia | [S 46:56] | Por confirmar (D-T9-07) |
| Hoteles y otras plataformas | Están entre las dudas del inventario | [Inventario](../../02-entendimiento/inventario-de-tareas.md) | Por confirmar (D-T9-07) |
| Proceso futuro y diseño del agente | Fuera: son las fases 2 y 3 | [Metodología](../../00-metodologia.md) | Explícito |

## 2. Estado del conocimiento

**Solo hay observación, y es breve. No hay material de Daniel sobre T9.**

| Material | Estado | Qué aporta | Fuente | Etiqueta |
|---|---|---|---|---|
| Sesión de observación | Disponible: un tramo corto | Tres formas de detectar la cancelación, un ejemplo de abono encontrado y RC-11 | [S 45:01–47:31] | Explícito |
| Reunión de arranque | Disponible | No se habló de vuelos cancelados. «Reembolso» aparece solo en otros sentidos | [R 10:31], [R 56:36–57:06] | Explícito |
| Material de Daniel sobre T9: instrucciones, MD, ejemplos | No recibido. No se sabe si existe | — | — | Sin material de Daniel |
| Material de T4 que envió Daniel | Recibido | Solo menciones indirectas: T4 importa todas las líneas del banco y aplica la categoría de pasajes aéreos | [LLC L78], [LLC L80], [LLC L101] | Explícito |
| [Investigación sobre conciliación de reembolsos](../../../investigacion/referencias/conciliacion-reembolsos-vuelos.md) | Borrador | Insumo para formular preguntas y excepciones. No describe el proceso de Daniel | Pedido del 2026-12-10 | Por confirmar |
| Pedido del material de T9 a Daniel | Pendiente | Natalia decidió pedírselo | Decisión de Natalia, 2026-12-11 | Explícito |
| Sesión corta grabada, solo sobre T6 y T9, de 30 a 45 minutos | Pendiente, sin fecha | Se hace si Daniel no tiene el material escrito. El guion está en la sección 11 | Decisión de Natalia, 2026-12-11 | Explícito |

**Qué significa para este documento**

- De las tareas del ticket, T9 es la que menos se conoce. Daniel la presentó con ejemplos, no como un proceso paso a paso. — Inferido
- En la sesión no se vio al asistente participar en T9. — Explícito
- Las reglas de la sección 6 son candidatas. Las hipótesis de la investigación quedan como Por confirmar y no reemplazan lo que diga Daniel. — Explícito
- Si el material no llega antes de la reunión de validación, las reglas exactas quedan como incidencia abierta, aceptada por escrito (plan del levantamiento). — Explícito

## 3. Disparador, frecuencia, roles y sistemas

### Disparador y frecuencia

| Aspecto | Lo que se sabe | Fuente | Etiqueta |
|---|---|---|---|
| Aviso por correo del socio titular de la tarjeta | A veces avisa de la cancelación con el ticket | [S 46:10–46:29] | Explícito |
| Notificación de cancelación de Expedia | Llega con el importe y el aviso de reembolso | [S 46:56] | Explícito |
| Itinerario de Expedia | Muestra dentro del mismo itinerario los vuelos que se cancelaron | [S 45:01], [S 45:45–46:10] | Explícito |
| Cuál de las tres fuentes usa primero y cada cuánto revisa | No se dijo | — | Por confirmar (E-8) |
| Volumen de cancelaciones | No se dijo | — | Por confirmar (D-T9-01) |
| Tiempo que lleva | Sin medir | P-09 | Por confirmar |

### Roles

| Rol | Qué hace en T9 | Fuente | Etiqueta |
|---|---|---|---|
| Daniel | Detecta la cancelación, identifica el vuelo y el importe, busca el abono y compara | [S 45:01–47:31] | Explícito |
| Socio titular de la tarjeta | Cancela el vuelo y a veces avisa por correo | [S 45:28], [S 46:10] | Explícito |
| Otros viajeros | Sus reservas llegan al mismo correo que los avisos | [S 46:29] | Explícito |
| Asistente de IA de Daniel | No se le vio en T9. Daniel quiere un agente que revise los correos y las notificaciones | [S 47:16] | Explícito el deseo. Participación actual: Por confirmar (D-T9-08) |

### Sistemas

| Sistema | Uso en T9 | Quién accede y cómo | Fuente | Etiqueta |
|---|---|---|---|---|
| Expedia | Itinerarios con los vuelos cancelados; notificaciones de cancelación | Daniel, con su sesión | [S 45:01], [S 45:45–46:10], [S 46:56] | Explícito. Una vía compatible con sus condiciones de uso: Por confirmar (P-31) |
| Aerolíneas | Aparecen como la aerolínea del vuelo cancelado: American Airlines y otra comprada por Expedia (JetBlue). No se vio a Daniel entrar en ellas para T9 | — | [S 45:45], [S 46:56] | Explícito. Si se consultan: Por confirmar |
| Correo | Avisos del socio titular de la tarjeta, con palabras como «fly canceled» o «refund» y el ticket; notificaciones de Expedia | Buzón por confirmar | [S 46:10–46:56] | Explícito. Qué buzón y quién autoriza su lectura: Por confirmar (P-11) |
| Extractos y Excel financiero | Abono del reembolso | Daniel; T4 los carga | [S 45:45], [LLC L78] | Inferido |
| ERP, módulo de gastos | Recibe las transacciones de EE. UU. por Plaid. No se vio en T9 | — | [R 40:24] | Inferido: el abono también llegaría ahí |

## 4. Diagrama descriptivo

Muestra el proceso tal como se observó el 2026-12-09; no es el proceso futuro. Cada `(falta …)` remite a una pregunta o duda abierta.

```mermaid
flowchart LR
    subgraph carrilDaniel ["Daniel"]
        inicio(["Inicio"])
        decFuente{"¿Por dónde llega la cancelación?"}
        leerAviso["Leer aviso de cancelación"]
        revisarItinerario["Revisar itinerario en Expedia"]
        identificarVuelo["Identificar vuelo e importe cancelado"]
        buscarAbono["Buscar abono del reembolso"]
        decAbono{"¿Aparece el abono?"}
        definirPendiente["Definir trato del pendiente (falta D-T9-03)"]
        decImporte{"¿Abono igual al importe cancelado?"}
        registrarConciliacion["Registrar reembolso conciliado (falta E-11)"]
        tratarDiferencia["Tratar la diferencia (falta D-T9-04)"]
        fin(["Fin"])
    end
    subgraph carrilAsistente ["Asistente de IA de Daniel"]
        senalarCancelaciones["Señalar cancelaciones en Expedia (falta E-12)"]
    end
    subgraph carrilExternos ["Sistemas externos"]
        correoAvisos["Correo con avisos (falta P-11)"]
        expedia["Expedia, itinerarios (falta P-31)"]
        movimientos["Movimientos con el abono (falta E-10)"]
    end
    inicio --> decFuente
    decFuente -->|"Correo"| leerAviso
    decFuente -->|"Itinerario"| revisarItinerario
    leerAviso -.->|"Lee el aviso"| correoAvisos
    revisarItinerario -.->|"Consulta el estado"| expedia
    senalarCancelaciones -.->|"Avisaría la cancelación"| revisarItinerario
    leerAviso --> identificarVuelo
    revisarItinerario --> identificarVuelo
    identificarVuelo --> buscarAbono
    buscarAbono -.->|"Busca el abono"| movimientos
    buscarAbono --> decAbono
    decAbono -->|"No"| definirPendiente
    definirPendiente --> fin
    decAbono -->|"Sí"| decImporte
    decImporte -->|"Sí"| registrarConciliacion
    decImporte -->|"No"| tratarDiferencia
    registrarConciliacion --> fin
    tratarDiferencia --> fin
```

El diagrama tiene 16 nodos y pasa el revisor de Mermaid del proyecto con 0 errores.

**Notas de lectura**

- El carril del asistente tiene un único nodo, marcado como faltante. En la sesión no se vio al asistente intervenir en T9. Si el proyecto de Expedia ya señala cancelaciones es la duda D-T9-08. — Explícito
- La rama «Correo» agrupa los avisos del socio titular de la tarjeta y las notificaciones de Expedia [S 46:10–46:56]. — Explícito
- No se observaron las salidas «No» de las dos decisiones ni el registro de la conciliación. Van marcados como faltantes. — Explícito

## 5. Paso a paso trazado

| n.º | Rol | Acción | Entrada | Salida | Sistema | Regla | Control | Excepción | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Socio titular de la tarjeta | Cancelar un vuelo pagado que ya no va a tomar | Reserva pagada | Cancelación | Expedia o la aerolínea | — | — | Que cancele la aerolínea: Por confirmar | [S 45:28] | Explícito |
| 2 | Socio titular de la tarjeta | Avisar por correo, con el ticket, a veces | Cancelación | Correo de aviso | Correo | — | — | No siempre avisa | [S 46:10–46:29] | Explícito |
| 3 | Expedia | Enviar la notificación de cancelación con el importe y el aviso de reembolso | Cancelación | Notificación | Correo | — | — | — | [S 46:56] | Explícito |
| 4 | Daniel | Leer el aviso e identificar el vuelo, la aerolínea y el importe cancelado | Correo o notificación | Vuelo e importe que deben reembolsarse | Correo | — | — | Un correo de la misma bandeja era la reserva de otro viajero, no una cancelación | [S 46:29–46:56] | Explícito |
| 5 | Daniel | Revisar el itinerario en Expedia, que muestra dentro del mismo itinerario los vuelos cancelados | Itinerario | Vuelo cancelado y su aerolínea | Expedia | — | — | Vuelo de otra aerolínea comprado por Expedia | [S 45:01], [S 45:45–46:10] | Explícito |
| 6 | Daniel | Seguir el reembolso pendiente | Vuelo cancelado e importe | Pendiente de abono | Por confirmar | — | Estar atento a que el abono llegue | — | [S 46:56] | Explícito que hay que estar atento. Cómo lo sigue: Sin material de Daniel. ¿Dónde anota los reembolsos que esperan abono? |
| 7 | Daniel | Buscar el abono del reembolso. En la sesión apareció al quitar un filtro | Vista de movimientos | Abono localizado | Excel financiero o extracto | — | — | El filtro ocultaba el abono | [S 45:45] | Explícito que lo encontró. Que la vista fuera el Excel: Inferido (D-T9-02) |
| 8 | Daniel | Comparar el cargo original, el importe cancelado y el abono | Cargo, aviso y abono | Coincide o no coincide | — | RC-11 | Igualdad de importes | — | [S 47:31] | Explícito |
| 9 | Daniel | Registrar la conciliación | Resultado de la comparación | Por confirmar | Por confirmar | — | — | — | Sin material de Daniel | Por confirmar (D-T9-05). ¿Dónde queda constancia de que un reembolso ya está conciliado? |
| 10 | Daniel | Actuar si el abono no llega o no coincide | — | — | — | — | — | — | Sin material de Daniel | Por confirmar (D-T9-03, D-T9-04). ¿Cuánto espera, a quién reclama y qué hace con una diferencia? |

## 6. Reglas observadas

### RC-11 — Abono igual al importe cancelado

**Enunciado.** Si un vuelo pagado se cancela, debe existir un abono igual al importe cancelado [S 45:28], [S 47:31]. — Explícito

**Cómo se aplicó en la sesión.** Daniel describió tres datos que deben cuadrar: lo que se gastó, lo que se informó como cancelado y lo que entró [S 47:31]. — Explícito

**Huecos**

| # | Hueco | Fuente | Etiqueta |
|---|---|---|---|
| a | Si la igualdad es exacta o admite diferencias por comisión, moneda, reembolso parcial o varios abonos | — | Sin material de Daniel (D-T9-04). ¿Alguna vez el abono fue distinto del cargo y qué se hizo? |
| b | Cuánto se espera el abono antes de actuar | — | Sin material de Daniel (D-T9-03, E-10) |
| c | Si a veces el reembolso llega como crédito para otro viaje y no como dinero | — | Por confirmar (E-10). La investigación lo señala como caso frecuente |
| d | Quién emite el abono (Expedia o la aerolínea) y cómo aparece en el extracto | [S 45:45] | Por confirmar (D-T9-02). La investigación recomienda identificar quién cobró |
| e | Si la regla cubre las cancelaciones de la aerolínea, o solo las del viajero, que fueron las que se observaron | [S 45:28] | Por confirmar (D-T9-07) |
| f | Dónde se registra que el reembolso está conciliado | — | Sin material de Daniel (D-T9-05, E-11) |

### Otras reglas mencionadas, todavía sin número

| # | Regla | Fuente | Etiqueta |
|---|---|---|---|
| T9-a | Toda cancelación de un vuelo pagado queda pendiente hasta que se ve el abono | [S 46:56] | Explícito: Daniel dijo que hay que estar atento. Como regla: Inferido |
| T9-b | La cancelación se detecta por tres vías: el itinerario de Expedia, el correo del socio titular de la tarjeta y la notificación de Expedia | [S 45:01–46:56] | Explícito |

### Hipótesis de la investigación (insumo)

Son ideas para formular preguntas. No describen lo que hace Daniel. — Por confirmar todas

- Separar tres momentos: el derecho al reembolso, el importe esperado y el abono en el banco. La igualdad de importes sirve para el caso simple, no para todos.
- Un crédito para un viaje futuro no es dinero devuelto, y se controla aparte.
- En una compra por agencia en línea, conviene saber qué entidad cobró, porque de ella depende quién devuelve.
- Los plazos de devolución dependen de la norma aplicable, del medio de pago y del momento en que se pide el reembolso. No se fija ninguno sin confirmarlo.
- Una cancelación voluntaria con una tarifa restringida puede no dar derecho a devolución en dinero.

## 7. Datos

| Fuente | Campos conocidos | Cómo se obtiene hoy | Sensibilidad | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Correo del socio titular de la tarjeta | Palabras como «fly canceled» o «refund», ticket, vuelo, aerolínea e importe | Daniel lo lee | Alta: correo de otra persona (P-11, RG-05). Los identificadores y los importes nunca van al repositorio | [S 46:10–46:56] | Explícito |
| Notificación de Expedia | Cancelación, importe y aviso de reembolso | Daniel la lee | Alta: datos de viaje e importes | [S 46:56] | Explícito |
| Itinerario de Expedia | Vuelos del itinerario, con su estado de cancelación, y la aerolínea | Daniel, con su sesión | Datos de viaje de personas | [S 45:01], [S 45:45–46:10] | Explícito |
| Cargo original del vuelo | Importe y fecha | Excel o extracto | Confidencial (D1) | [S 47:31] | Explícito el dato. De dónde lo toma: Por confirmar |
| Movimientos con el abono | Fecha, descripción e importe del abono | Excel financiero o extracto | Confidencial (D1) | [S 45:45], [LLC L78] | Inferido (D-T9-02) |
| ERP, módulo de gastos | Transacciones de EE. UU. que llegan por Plaid | No se usa hoy en T9 | Confidencial | [R 40:24] | Inferido: el abono llegaría ahí |
| Datos que propone la investigación para el control: entidad que cobró, forma de resolución (dinero o crédito) y estado del abono | — | — | Confidencial | Insumo de investigación | Por confirmar |

**Manejo de los datos**

- Leer correos de otra persona exige su autorización (P-11, RG-05). El titular depende de qué buzón recibe los avisos: el de Daniel, uno compartido de Finanzas o el del socio titular de la tarjeta. — Explícito el requisito. El buzón: Por confirmar (D-T9-06)
- Los datos reales se comparten solo con Natalia, por un canal privado, y se guardan solo en `fuentes/`. En la documentación queda la estructura, nunca una cifra (levantamiento). — Explícito
- Los avisos pueden traer datos de otros viajeros [S 46:29]. — Explícito

## 8. Controles y excepciones observados

### Controles

| Control | Quién | Fuente | Etiqueta |
|---|---|---|---|
| Compara el importe cancelado con el abono | Daniel | [S 47:31] | Explícito |
| Mantiene la cancelación como pendiente hasta ver el abono | Daniel | [S 46:56] | Explícito que hay que estar atento. Cómo lo controla: Sin material de Daniel |

### Excepciones observadas

| Excepción | Qué hizo Daniel | Frecuencia | Fuente | Etiqueta |
|---|---|---|---|---|
| Un correo de la misma bandeja era la reserva de otro viajero, no una cancelación | Lo identificó como reserva | Por confirmar | [S 46:29] | Explícito |
| El socio titular de la tarjeta no siempre avisa | Revisa también Expedia | Por confirmar | [S 46:10], [S 45:01] | Explícito que no siempre avisa. Que entonces revise Expedia: Inferido |
| El abono no aparecía hasta quitar un filtro de la vista | Quitó el filtro | Por confirmar | [S 45:45] | Explícito |
| Vuelo de otra aerolínea comprado por Expedia y cancelado | Lo vio en el itinerario | Por confirmar | [S 45:45] | Explícito |
| Vuelo cancelado que debe reembolsarse | Lo tiene en cuenta para buscar el abono | Por confirmar | [S 45:01–46:56] | Explícito |

### Excepciones que plantea la investigación (Por confirmar con Daniel)

- El reembolso se resuelve con un crédito para un viaje futuro.
- El reembolso es parcial, por ejemplo cuando un tramo se usó.
- El reembolso llega en varios abonos.
- El abono llega en otra moneda o con una referencia distinta.
- Cobraron dos entidades distintas: la agencia y la aerolínea.
- Un abono que ya se concilió vuelve a usarse para otra cancelación.
- La tarifa no da derecho a devolución.

## 9. Relación con otras tareas

### T4: categorización en el Excel financiero

- El abono del reembolso aparece en el extracto que T4 carga y categoriza. — Inferido. T4 importa todas las líneas reales del banco, sin descartar ninguna [LLC L78]. — Explícito
- Las filas sin importe, que están pendientes en el banco, no se importan hasta una ejecución posterior [LLC L80]. — Explícito. Por eso, un reembolso en trámite puede tardar en verse en el Excel. — Inferido
- No se sabe cómo categoriza T4 un abono de reembolso de un vuelo (E-7). American Airlines va siempre a pasajes aéreos [LLC L101]. — Explícito. Si un abono de esa aerolínea queda en la misma categoría, en negativo: Por confirmar (D-T9-05)
- En la sesión, el abono apareció al quitar un filtro [S 45:45]. — Explícito. Que fuera la pestaña de tarjetas que alimenta T4: Inferido

### T6: millas y puntos

- Usan la misma fuente: el itinerario de Expedia muestra los vuelos cancelados [S 45:01], y el proyecto de Expedia lee esos itinerarios para T6 [S 28:44–30:32]. — Explícito
- Un vuelo pagado lleva a T6; si se cancela, lleva a T9 y no debería esperar puntos. — Inferido (D-T6-13)
- Si el reembolso llega como crédito para otro viaje, el vuelo nuevo podría no generar un cargo, y T6 no lo vería si parte de los cargos. — Inferido; Por confirmar (D-T9-11)

### T11: reembolso de viajes por proyecto

- La revisión de los viajes de Las Vegas pertenece a T11 [LLC L302–L304]. — Explícito
- El «travel reimbursement» de T11 se calcula sumando por PO los gastos de cada viaje [S 06:58]. Si un vuelo de un proyecto se cancela y se reembolsa, ese total debería reflejarlo. — Inferido; Por confirmar (D-T9-09)

## 10. Dudas

| ID | Duda | Conecta con | Se resuelve con | Estado |
|---|---|---|---|---|
| D-T9-01 | Qué dispara la revisión, cada cuánto se hace y cuántas cancelaciones hay en un periodo normal | E-8, P-09 | Daniel, en la sesión corta | Abierta |
| D-T9-02 | Dónde se ve el abono (tarjeta original, cuenta corriente, Excel o ERP), cuánto tarda y qué filtro lo ocultaba en la sesión | E-10 | Daniel, caso T9-1 | Abierta |
| D-T9-03 | Qué hace Daniel mientras el abono no llega: cuánto espera, a quién reclama (Expedia o la aerolínea) y quién reclama | E-10, P-13 | Daniel, caso T9-3 | Abierta |
| D-T9-04 | Qué hace si el abono no coincide: si es parcial, si hay comisión, si llega en otra moneda, en varios abonos o como crédito para otro viaje | E-10, E-7 | Daniel, caso T9-3 | Abierta |
| D-T9-05 | Dónde y cómo registra la conciliación, y cómo categoriza T4 el abono | E-7, E-11, P-29 | Daniel; Fabián, para el ERP | Abierta |
| D-T9-06 | Qué buzón recibe los avisos del socio titular de la tarjeta y las notificaciones de Expedia, y quién autoriza su lectura | P-11, P-30, RG-05 | Daniel y Miki | Abierta |
| D-T9-07 | Alcance: cancelaciones del viajero o también de la aerolínea; vuelos comprados directamente; hoteles y otras plataformas; otros viajeros además del socio titular de la tarjeta | P-25 | Daniel y Miki | Abierta |
| D-T9-08 | Si el proyecto de Expedia ya señala hoy cancelaciones o reembolsos | E-12, AS-1 | Material de Daniel | Abierta |
| D-T9-09 | Cómo se refleja en el reembolso de viaje al cliente (T11) un vuelo de proyecto que se cancela | — | Daniel | Abierta |
| D-T9-10 | Qué vía de consulta de Expedia es compatible con sus condiciones de uso | P-31 | Fabián y Miki | Abierta |
| D-T9-11 | Si un vuelo cancelado revierte puntos, y si un crédito para otro viaje deja vuelos sin cargo que T6 no vería | D-T6-13, E-9 | Daniel | Abierta |

## 11. Guion de la sesión corta

### Formato

- La sesión es común a T6 y T9: de 30 a 45 minutos, grabada y solo sobre estas dos tareas. Este guion cubre la parte de T9; la de T6 está en su [expediente](../T6-millas-y-puntos/1-entendimiento.md). — Explícito (decisión de Natalia)
- Al empezar, Daniel da su consentimiento para grabar. También queda por escrito ([guía](../../02-entendimiento/guia-observacion-daniel.md)). — Explícito
- Los correos se muestran en la pantalla de Daniel. No se reenvían correos de otra persona sin su autorización (P-11). No se anotan importes, tickets ni números de reserva. — Explícito (RG-05, levantamiento)

### Reparto del tiempo

| Bloque | Minutos | Contenido |
|---|---|---|
| Apertura | 0–3 | Consentimiento y objetivo |
| T6 | 3–22 | Ver el expediente de T6 |
| T9 | 22–37 | Casos T9-1 a T9-4 |
| Cierre | 37–45 | Artefactos y próximos pasos |

### Qué observar

- Por qué vía se entera Daniel de la cancelación y cuál consulta primero (D-T9-01).
- Dónde busca el abono y con qué filtro (D-T9-02).
- Con qué datos compara: cargo, aviso y abono (RC-11).
- Qué hace si el abono no llega o no cuadra (D-T9-03, D-T9-04).
- Dónde deja constancia de la conciliación (D-T9-05).
- Si el asistente participa en algún punto (D-T9-08).
- En cada paso, preguntar: «¿qué pasa si el dato falta, llega tarde o está mal?».
- En cada regla, preguntar: «¿hay otra opción?».

### Casos para recorrer

| # | Caso | Qué pone a prueba | Tipo |
|---|---|---|---|
| T9-1 | Cancelación avisada por correo por el socio titular de la tarjeta, con el abono ya recibido | RC-11 en el caso simple; dónde se ve el abono | Normal |
| T9-2 | Cancelación que solo se vio en el itinerario o en la notificación de Expedia | Detección sin el correo del socio titular de la tarjeta | Normal |
| T9-3 | Cancelación sin abono todavía, con abono parcial o resuelta con un crédito para otro viaje | Pendientes y diferencias | Excepcional |
| T9-4 | Cancelación o cambio hecho por la aerolínea, o vuelo comprado directamente a la aerolínea | Alcance de RC-11 | Excepcional |

Daniel elige los casos. En el repositorio solo se anota el identificador del caso (T9-1…), sin sus datos. — Explícito (levantamiento)

### Artefactos que pedir

| Artefacto | Para qué | Cómo se entrega |
|---|---|---|
| Ejemplos de avisos de cancelación: un correo del socio titular de la tarjeta y una notificación de Expedia | Campos del aviso (T9); E-10, P-11 | Por un canal privado, a `fuentes/`, con la autorización del titular del correo |
| Una captura de cómo aparece un abono de reembolso en la vista donde Daniel lo busca, sin importes ni números | D-T9-02 | Igual |
| Instrucciones del proyecto de Expedia, si tratan cancelaciones o reembolsos | AS-1, D-T9-08 (T6 y T9) | Igual. Se congelan con su huella al llegar |
| Lista de cuentas de puntos, sin contraseñas, códigos ni números de socio | P-08, P-28 (T6) | Igual |

### Después de la sesión

- Actualizar las secciones 3 a 8 y cerrar las dudas que se hayan respondido.
- Anotar en la [bitácora](../../00-bitacora.md) y en la sección 12 qué se validó y qué se corrigió.

## 12. Registro de validación

| Fecha | Quién valida | Qué se validó (sección, regla o paso) | Casos recorridos | Resultado | Correcciones | Incidencias abiertas aceptadas por escrito |
|---|---|---|---|---|---|---|
| | | | | | | |

