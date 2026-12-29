---
tipo: agente
tareas:
  - T7
  - T10
ola: ola-3
autonomia_inicial: sugerencia
estado: hipótesis
vigencia: respaldo
---

# Agente de facturas y recibos

**Tareas:** T7, T10 · **Ola:** Tercera ola · **Autonomía inicial:** sugerencia · **Estado:** hipótesis

> **Hipótesis.** No compromete el diseño. Pasa a la fase 3 cuando el modelo de su tarea esté validado. Ver la [propuesta agéntica](../propuesta-agentica.md) y el [inventario de tareas](../../../02-entendimiento/inventario-de-tareas.md).

## Qué haría

Lista, por tarjeta, las transacciones que no tienen recibo y busca el recibo en las cuentas empresariales o en los correos autorizados. Lo que encuentra lo propone para adjuntar.

## De dónde sale la idea

- Un Excel conectado al ERP ya lista las transacciones sin recibo por tarjeta [S 02:40–04:38]. — Explícito
- Miki propuso cuentas empresariales en Uber, Lyft, Expedia y Airbnb y conciliar por sus API [R 58:16]. — Explícito
- Fabián propuso revisar las integraciones una por una [R 59:16] y gestionarlas con el MCP [R 01:00:40]. — Explícito
- Daniel ya tiene un flujo que lo hace y ofreció documentarlo [R 01:00:32]. — Explícito
- Hay un laboratorio con datos ficticios ([piloto de facturas](../../../../investigacion/archivo/piloto-facturas/ficha-del-primer-piloto.md)). — Validado solo con datos ficticios

## Cuentas que usaría

- [Tarjetas de crédito de Inflight LLC](../../../02-entendimiento/cuentas/tarjetas-de-credito-inflight-llc.md): MVP
- [Expedia](../../../02-entendimiento/cuentas/expedia.md): Segunda ola
- [Booking](../../../02-entendimiento/cuentas/booking.md): Tercera ola
- [Uber](../../../02-entendimiento/cuentas/uber.md): Tercera ola
- [Lyft](../../../02-entendimiento/cuentas/lyft.md): Tercera ola
- [Airbnb](../../../02-entendimiento/cuentas/airbnb.md): Tercera ola
- [Correos con facturas y avisos de pago](../../../02-entendimiento/cuentas/correos-de-facturas.md): Tercera ola
- [ERP, módulo de gastos](../../../02-entendimiento/cuentas/erp-modulo-de-gastos.md): MVP

## Etapas

| Etapa | Código | Modelo de lenguaje | Persona |
|---|---|---|---|
| Obtener | Lista las transacciones sin recibo y consulta las fuentes autorizadas | — | — |
| Analizar | Verifica que el documento sea una factura y coincida con la transacción | Lee el documento | — |
| Decidir | — | — | Daniel aprueba adjuntar; pedir una factura a otra persona siempre con aprobación |
| Ejecutar | Adjunta lo aprobado | — | — |

Empieza en sugerencia y sube de escalón por tipo de caso, solo con los umbrales que fije Miki ([metodología](../../../00-metodologia.md), sección «Autonomía»).

## Límites

- No pide facturas a terceros sin aprobación: es un envío externo.
- No entra a cuentas personales.

## Depende de

- Quién autoriza leer cada correo ([P-11](../../../01-contexto/preguntas-abiertas.md)).
- Si el módulo de gastos ya ofrece el listado ([P-04](../../../01-contexto/preguntas-abiertas.md)).
- Si la empresa abre cuentas empresariales en esas plataformas.
