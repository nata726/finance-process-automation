---
tipo: prueba-de-concepto
estado: borrador
fecha: 2026-12-16
vigencia: respaldo
---

# Los procesos

> **Vigencia (2026-12-23).** Queda de respaldo. Cubre T4, T9 y T6; hoy manda el [orden del correo del Gerente](../../00-inicio.md), que empieza por los recibos. Cómo se hacen hoy está en los expedientes de [T10](../../procesos/1-recibos-pendientes/1-entendimiento.md) y [T6](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md).

**Estado:** borrador, sin validar por Daniel · **Fecha:** 2026-12-16 · **Datos:** ficticios

Tres procesos funcionan con datos ficticios. Sus reglas son una propuesta tomada de los expedientes de [categorización](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), [vuelos cancelados](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md) y [millas](../../procesos/4-puntos-de-fidelidad/2-modelo.md).

## Categorización del banco

**Para Daniel:** recibe los movimientos nuevos ya clasificados y solo mira los dudosos.

```mermaid
flowchart TB
    extracto["Llega el extracto"] --> formato{"¿Tiene el formato esperado?"}
    formato -->|"No"| revision["Queda en revisión"]
    formato -->|"Sí"| repetido{"¿Ya estaba en el libro?"}
    repetido -->|"Sí"| omitir["Se omite"]
    repetido -->|"No"| regla{"¿Hay una regla clara?"}
    regla -->|"No"| pendiente["Queda sin clasificar, para Daniel"]
    regla -->|"Sí"| controles["Controles de cuadre"]
    pendiente --> controles
    controles --> copia["Escribe la copia y la vuelve a leer"]
    copia --> informe["Informe"]
```

## Vuelos cancelados

**Para Daniel:** una lista de casos abiertos, con el abono que podría corresponder.

```mermaid
flowchart TB
    aviso["Vuelo cancelado"] --> cargo["Busca el cargo en la tarjeta"]
    cargo --> abono{"¿Hay un abono candidato?"}
    abono -->|"No"| abierto["Sigue abierto"]
    abono -->|"Sí"| importes{"¿Coinciden los importes?"}
    importes -->|"No"| revisar["Daniel revisa la diferencia"]
    importes -->|"Sí"| propone["Propone la pareja"]
    propone --> decide["Daniel confirma y el caso se cierra"]
```

No declara un reembolso «vencido»: falta que se apruebe el plazo (P-T9-05).

## Millas y puntos

**Para Daniel:** sabe qué vuelos le falta mirar y en qué página.

```mermaid
flowchart TB
    cargos["Vuelos pagados en la tarjeta"] --> lista["Arma la lista por aerolínea"]
    lista --> enlace["Muestra el enlace de la cuenta"]
    enlace --> mira["Una persona entra y mira"]
    mira --> anota{"¿Aparecen los puntos?"}
    anota -->|"Sí"| cierra["Lo anota y se cierra"]
    anota -->|"No"| sigue["Sigue en la lista"]
```

El agente no entra a las cuentas. American Airlines exige permiso escrito para usar herramientas de IA y Expedia no admite robots (P-31): [enlaces y condiciones](../../../agente/integraciones/portales/ENLACES.md).

## En qué orden se miran los pendientes

El orden lo pone el código, con reglas fijas, y cada caso muestra el motivo de su puesto. Es una propuesta por validar con Daniel. — Por confirmar

| Puesto | Caso |
|---|---|
| 1 | Detiene el lote |
| 2 | Posible correo falso |
| 3 | Coincide todo lo que se compara: solo falta confirmar |
| 4 | Hay una diferencia o falta un dato |
| 5 | Solo hay que esperar |

En vuelos cancelados, «coincide» significa la misma aerolínea, un abono posterior a la cancelación y los tres importes iguales.

**Opción apagada: Jev.** Es un modelo de TypeSafe AI que podría sugerir el orden de los casos del puesto 4. Funciona solo en la nube, así que depende de P-03. No se creó una cuenta ni se envió ningún dato. Antes de usarlo habría que compararlo con casos ya resueltos ([documentación del fabricante](https://docs.typesafe.ai), consultada el 2026-12-16).

## Recibos y órdenes de compra: hipótesis

No está construido. Se dibuja para conversarlo con Fabián, porque el módulo de gastos podría cubrirlo ya (P-04). Parte de la [ficha PR-02](../../02-entendimiento/mapa-de-procesos.md).

```mermaid
flowchart TB
    erpGastos["Gastos y recibos del ERP (falta P-05)"] --> empareja{"¿Un solo cargo coincide?"}
    tarjeta["Cargos de la tarjeta"] --> empareja
    empareja -->|"No"| manual["Daniel lo revisa"]
    empareja -->|"Sí"| recibo{"¿Tiene recibo?"}
    recibo -->|"No"| falta["Entra al informe de faltantes"]
    recibo -->|"Sí"| orden["Propone la orden de compra"]
    orden --> aprueba["Daniel aprueba el cambio"]
```

## Los demás

| Proceso | Qué falta | Quién lo resuelve |
|---|---|---|
| Comparación con TI | Saber si todavía se usa (P-36) | Fabián |
| Flujo de caja semanal | Observar la rutina y hacer el modelo (P-38) | Daniel |
| Registro de seguros | Decidir si entra y qué documentos se pueden usar (P-39, P-03) | Miki |
| Movimientos de Droneview | Decidir si entra; tiene reglas propias (P-39) | Miki |
| Gastos de 36PP | Decidir si entra; una cuenta se registra dos veces (P-39, P-37) | Miki y Daniel |
| Libro mayor de 36PP | Decidir si entra (P-39) | Miki |
| Resumen semanal de ventas | Nada: ya funciona y no se propone cambiarlo | — |
