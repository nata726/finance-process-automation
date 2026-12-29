---
tipo: agente
tareas:
  - T9
ola: ola-2
autonomia_inicial: sombra
estado: hipótesis
vigencia: respaldo
---

# Agente de reembolsos de vuelos cancelados

**Tareas:** T9 · **Ola:** Segunda ola · **Autonomía inicial:** modo sombra · **Estado:** hipótesis

> **Hipótesis.** No compromete el diseño. Pasa a la fase 3 cuando el modelo de su tarea esté validado. Ver la [propuesta agéntica](../propuesta-agentica.md) y el [inventario de tareas](../../../02-entendimiento/inventario-de-tareas.md).

## Qué haría

Detecta los vuelos cancelados, busca el abono en los movimientos y concilia el importe cancelado con el reembolso. Lo que no cuadra o no llegó queda pendiente para Daniel.

## De dónde sale la idea

- Daniel propuso que un agente revise los correos de cancelación y concilie el cargo con el reembolso [S 47:16]. — Explícito
- Las cancelaciones se ven en los itinerarios de Expedia, en los correos de Alejandro y en las notificaciones [S 45:01–46:56]. — Explícito
- El control es que el importe cancelado coincida con el abono [S 47:31]. — Explícito

## Cuentas que usaría

- [Cuenta corriente de Inflight LLC](../../../02-entendimiento/cuentas/cuenta-corriente-inflight-llc.md): MVP
- [Expedia](../../../02-entendimiento/cuentas/expedia.md): Segunda ola
- [Correo con avisos de cancelación](../../../02-entendimiento/cuentas/correo-de-cancelaciones.md): Segunda ola

## Etapas

| Etapa | Código | Modelo de lenguaje | Persona |
|---|---|---|---|
| Obtener | Lee los avisos de cancelación autorizados y los movimientos | Extrae los datos del aviso | — |
| Analizar | Concilia cargo y abono | — | — |
| Decidir | — | — | Daniel confirma la conciliación y decide qué reclamar |
| Ejecutar | Marca el estado de cada reembolso | — | — |

Empieza en modo sombra y sube de escalón por tipo de caso, solo con los umbrales que fije Miki ([metodología](../../../00-metodologia.md), sección «Autonomía»).

## Límites

- Quien lee correo no envía correos ni escribe en el ERP en la misma sesión.
- No reclama a nadie por su cuenta.

## Depende de

- La autorización para leer ese correo ([P-11](../../../01-contexto/preguntas-abiertas.md)).
- Dónde se ve el abono y cuánto tarda (duda E-10 del [levantamiento](../../../02-entendimiento/IFCORE-619-levantamiento.md)).
- La tensión con las condiciones de Expedia ([P-31](../../../01-contexto/preguntas-abiertas.md)).
