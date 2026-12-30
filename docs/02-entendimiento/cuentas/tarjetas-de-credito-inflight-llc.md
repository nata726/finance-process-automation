---
tipo: cuenta
segmento: "1. Bancos y tarjetas"
tareas:
  - T4
  - T6
  - T10
entidad: "Inflight LLC"
ola: mvp
acceso_actual: "A"
acceso_objetivo: "C"
estado: borrador
vigencia: vigente
---

# Tarjetas de crédito de Inflight LLC

**Segmento:** 1. Bancos y tarjetas · **Tareas:** T4, T6, T10 · **Ola:** MVP · **Estado:** borrador

Forma parte de la segmentación de cuentas del [mapa de flujos y accesos](../IFCORE-619-mapa-de-flujos-y-accesos.md), sección 3. Se documenta sin contraseñas ni códigos.

## Para qué sirve

Sus cargos se categorizan en la pestaña de tarjetas del Excel. También sirven para saber qué vuelos se pagaron y qué transacciones no tienen recibo.

## Cómo se obtiene hoy

- Daniel descarga los CSV y su asistente los agrega a la pestaña de tarjetas [S 09:49–13:27]. — Explícito
- Llegan por Plaid al módulo de gastos, como las demás cuentas de EE. UU. [R 40:24]. — Explícito
- La tarjeta con que se pagó un vuelo indica si sus puntos van a la cuenta de la empresa o a una personal [S 41:18]. — Explícito

## Acceso

| Hoy | Objetivo |
|---|---|
| A. Archivos | C. Integración |

Los niveles están definidos en la sección 5 del [mapa de flujos y accesos](../IFCORE-619-mapa-de-flujos-y-accesos.md). El nivel objetivo es una propuesta (Inferido) que se decide con Daniel y Miki ([P-30](../../01-contexto/preguntas-abiertas.md)).

## Por confirmar

- Qué tarjetas son y de quién es cada una ([P-26](../../01-contexto/preguntas-abiertas.md)).
- Si el módulo de gastos podrá exportarlas ([P-29](../../01-contexto/preguntas-abiertas.md)).

## Agentes que la usarían

- [Agente de captura y normalización](../../archivo/04-propuesta-agentica/agentes/agente-de-captura.md)
- [Agente categorizador](../../archivo/04-propuesta-agentica/agentes/agente-categorizador.md)
- [Agente de millas y puntos](../../archivo/04-propuesta-agentica/agentes/agente-de-millas-y-puntos.md)
- [Agente de facturas y recibos](../../archivo/04-propuesta-agentica/agentes/agente-de-facturas-y-recibos.md)
- [Agente de revisión de gastos](../../archivo/04-propuesta-agentica/agentes/agente-de-revision-de-gastos.md)

Son parte de la [propuesta agéntica](../../archivo/04-propuesta-agentica/propuesta-agentica.md), que es una hipótesis.
