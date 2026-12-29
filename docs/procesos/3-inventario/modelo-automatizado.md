---
tipo: diseno
estado: propuesto
fecha: 2026-12-29
tarea: T1
vigencia: vigente
---

# Inventario: modelo automatizado

**Estado:** propuesto · **Fecha:** 2026-12-29 · **Validación:** pendiente del Project Manager

Cómo saldría este reporte con la [plataforma de datos](../../04-automatizacion/plataforma-de-datos/README.md). Parte del [modelo de hoy](2-modelo.md). Las tablas están en la [lista única](../../04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md#lista-de-tablas).

**Antes de construir:** Tecnología dice que tiene un flujo de inventario en el ERP y el Project Manager dice que hoy es un Excel. Si el ERP lo asume, este modelo sirve para definir qué debe traer, no para duplicarlo (TI-3.2, P-60).

## 1. Qué pregunta responde

«Inventory report?». En la práctica: qué equipos tiene el grupo, cuánto costaron, dónde están y quién los usa. **Explícito.** Formato, frecuencia y qué decide el Gerente con él: **Por confirmar** (G-3.1).

## 2. De dónde sale

| Fuente | Qué aporta | Canal propuesto | Estado |
|---|---|---|---|
| Libro de categorización | Los cargos de equipo | Los mismos cargos del proceso 1, sin volver a cargarlos | Falta la copia vigente (P-27) |
| `Asset Purchases` | Una fila **por compra** | Carga inicial, para contrastar | Explícito |
| `Amazon Purchases` | Tres listas lado a lado; su unidad es la **línea del pedido** | Carga inicial, cada lista por separado | Inferido que sean independientes |
| `Register` | Una fila **por unidad** | Carga inicial, conservando el `Asset ID` | Falta la copia vigente (PM-3.4) |
| Amazon Business | Pedido, líneas y factura | Reporte o API oficial | Por confirmar en esta cuenta (P-59, TI-3.3) |
| Otros comercios | El recibo de quien compró | Los documentos del proceso 1 | Por confirmar |
| Registro de seguros | Cobertura de los drones | Carga de la lista vigente | Las fuentes no coinciden |
| Personas | Estado, ubicación, asignación y serial | Hoja de entradas | Explícito que hoy es a mano |

**Amazon no se consulta con un robot:** sus condiciones lo prohíben. La propuesta lo dibuja en la navegación automática, aunque también pide evaluar antes sus API oficiales: esa es la vía.

Las compras que pagan directamente la SAS y Droneview no tienen hoy una entrada identificada. **Inferido**; hay que preguntarlo.

## 3. Qué se guarda como original

- Cada fila del libro y de las tres pestañas, con sus encabezados. La posición se guarda solo como rastro.
- El pedido completo: número, envío, línea, artículo, cantidad, precio e impuesto.
- La factura, **una sola vez**, en `finance.documents`. Sirve también para el proceso de recibos.
- Los colores sin interpretar: el amarillo de `Register` no tiene significado conocido.

## 4. Cómo se normaliza y con qué identificador

Son **tres niveles**, cada uno con su llave:

```mermaid
flowchart LR
    cargo["Cargo en la tarjeta"]
    linea["Línea del pedido"]
    unidad["Unidad física"]
    asignacion["Quién la tiene y dónde"]
    cobertura["Garantía o seguro"]
    cargo <-->|"Se vinculan con importe"| linea
    linea -->|"Se abre por cantidad"| unidad
    unidad -->|"Se asigna"| asignacion
    unidad -->|"Se cubre"| cobertura
```

| Nivel | Tabla | Llave |
|---|---|---|
| Cargo | `finance.transactions` | Identificador interno; cada aparición se enlaza en `finance.transaction_sources` |
| Línea de compra | `inventory.purchase_lines` | Identificador interno. Comercio, cuenta, pedido y línea no se repiten cuando existen |
| Unidad | `inventory.assets` | Identificador interno. El `Asset ID` no se repite. La línea de compra puede faltar |

- **`Asset ID`** se conserva como código visible. No se recalcula al ordenar o insertar filas.
- **El serial** se busca único, pero no es la llave: casi siempre falta en las filas nuevas.
- **El número de pedido** aparece con cuatro nombres de columna y pasa a uno solo. El `PO#` del libro es otro dato: el PO interno.
- **`ID PU Code`** también trae tiquetes de vuelo: se separa por tipo antes de cargarlo.
- **Cinco datos que no se mezclan:** compañía dueña, compañía que usa, unidad de negocio, país físico y oficina.
- **«Not stated» y «Not recorded»** significan desconocido. Nunca inactivo ni cero.
- **Costos** en tres monedas, con su tasa. No se suman entre sí.

## 5. Qué decide el sistema y qué decide una persona

**El sistema:**

- toma como compra de equipo lo que está en las cuentas de la [tabla A del modelo](2-modelo.md); si la cuenta es dudosa, a revisión;
- trata un importe positivo como **devolución**: busca la compra original y abre un caso. No borra la unidad;
- vincula varios cargos a un mismo pedido sin crear unidades de más;
- crea una fila por unidad y, si la carga se repite, no agrega ninguna;
- comprueba que cada compra tenga todas sus unidades, sin depender de `Asset Registry`, `On Asset Registry` ni `In inventory`, que no tienen regla escrita.

**Las personas:**

| Quién | Qué decide |
|---|---|
| Project Manager | Subcategoría, estado y ubicación de cada unidad nueva |
| Project Manager | Qué parte va a Miami y cuál a Colombia |
| Project Manager | Paquetes, compras desde cuentas personales y cantidades que no coinciden (PM-3.3) |
| Por confirmar | La regla del comodato entre compañías |
| Quien usa el equipo | Confirmar que está activo y dónde |

## 6. Qué reporte alimenta

`reporting.vw_inventory` → hoja `03_Inventory`.

1. **Consolidado del grupo:** unidades, estado, valor y ubicación.
2. **Por compañía:** categorías, quién usa sus activos y comodato.
3. **Drones:** serial, registro, estado, valor y cobertura de daños.
4. **Computadores:** asignación, serial y costo.
5. **Pendientes y cobertura (nueva, Propuesto):** compras sin unidades, unidades sin costo, estado o serial, y compañías cuya fuente no llegó.

Los activos sin dueño registrado aparecen en el consolidado con su propia columna. En el reporte visto, el cuadro por país no la tenía [H 13]. **Inferido.** El valor es costo de adquisición, sin depreciar, como hoy.

## 7. Qué pasa si algo falla

| Caso | Qué hace el sistema |
|---|---|
| Cargo sin pedido, o con varios posibles | Muestra los candidatos y no une |
| Compra desde una cuenta personal | Queda «sin factura» y se pide al titular |
| Sin número de pedido | Guarda la compra con su identificador interno y la enlaza al cargo. Al llegar el recibo se completa la misma fila; el identificador no cambia |
| Serial repetido | Bloquea la confirmación y muestra las dos unidades |
| Garantía sin seriales | La registra en la línea de compra y pide el serial |
| Cobertura de un dron con fuentes distintas | «Cobertura sin confirmar». No escribe «asegurado» |
| Dos copias del inventario | No elige sola: el Project Manager indica la vigente |

## 8. Con qué se prueba

Todos con datos ficticios. Ninguna de estas pruebas existe todavía.

| # | Entrada | Resultado esperado |
|---|---|---|
| 1 | Un pedido de tres unidades, dos para una oficina y una para otra | Una factura, una línea y tres unidades |
| 2 | Un pedido de dos unidades cobrado en dos cargos | Dos cargos y dos unidades, no cuatro |
| 3 | El mismo lote dos veces, en otro orden | Las mismas unidades, con el mismo `Asset ID` |
| 4 | Una persona cambia el estado y llega otra carga | Se conserva lo que puso la persona |
| 5 | Una devolución | Enlazada a su compra; caso abierto; ninguna unidad borrada |
| 6 | Una suscripción del mismo comercio | No entra al inventario |
| 7 | `ID PU Code` con «N/A» | Compra sin factura; «N/A» no es un pedido |
| 8 | Dos pedidos con el mismo total y un solo cargo | Ambiguo, con los dos candidatos |
| 9 | El cargo dice cinco y el recibo tres | No crea unidades hasta que alguien responda |
| 10 | Dos paquetes de cinco | Queda en revisión; no crea ni dos ni diez |
| 11 | Compra la LLC, usa la SAS en Colombia | Dueña, usuaria, país y unidad de negocio en campos separados |

## 9. Qué existe, qué falta y quién responde

**Existe:** nada propio de inventario. Se pueden reutilizar el [lector de facturas en PDF](../../../laboratorio/finanzas/procesos/lector_documentos.py), el [cruce por importe y fecha](../../../laboratorio/finanzas/procesos/cruce_facturas.py) y la [lectura del libro](../../../laboratorio/finanzas/comun/libro_llc.py). Ninguno se ha probado con compras de equipo.

| Falta | Quién responde |
|---|---|
| Si el ERP tendrá inventario, cuándo y con qué campos | Tecnología (TI-3.1, TI-3.2, P-60) |
| Quién administra Amazon Business y si permite exportar | Por definir; el equipo de TI no controla esa cuenta (TI-3.3, P-59) |
| Copia vigente del inventario y confirmar el número de pedido como llave | Project Manager (PM-3.4) |
| Las automatizaciones de compras y las instrucciones del reporte | Project Manager (PM-3.2) |
| Significado de las tres marcas, paquetes y cuentas personales | Project Manager (PM-3.3) |
| Que la oficina de Colombia registre sus compras, con estado y ubicación | Project Manager (PM-3.5) |
| Cómo llegan las compras que pagan la SAS y Droneview | Project Manager (P-67) |
| Qué pasa con una unidad devuelta, dañada o dada de baja | Project Manager (P-68) |
| Validar con tres a cinco compras reales | Project Manager (PM-3.1) |
| Formato, frecuencia y uso | Gerente (G-3.1) |
