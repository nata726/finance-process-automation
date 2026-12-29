---
tipo: cuenta
segmento: "1. Bancos y tarjetas"
tareas:
  - T4
entidad: "Inflight LLC"
ola: mvp
acceso_actual: "A"
acceso_objetivo: "C"
estado: borrador
vigencia: vigente
---

# Cuenta corriente de Inflight LLC

**Segmento:** 1. Bancos y tarjetas · **Tareas:** T4 · **Ola:** MVP · **Estado:** borrador

Forma parte de la segmentación de cuentas del [mapa de flujos y accesos](../IFCORE-619-mapa-de-flujos-y-accesos.md), sección 3. Se documenta sin contraseñas ni códigos.

## Para qué sirve

Sus movimientos se categorizan y se agregan a la pestaña de la cuenta corriente del Excel financiero.

## Cómo se obtiene hoy

- Daniel descarga el CSV en una carpeta y su asistente agrega las transacciones posteriores a la última fecha de la pestaña [S 09:49–13:27]. — Explícito
- Las cuentas de EE. UU. también llegan por Plaid al módulo de gastos [R 40:24]. — Explícito

## Acceso

| Hoy | Objetivo |
|---|---|
| A. Archivos | C. Integración |

Los niveles están definidos en la sección 5 del [mapa de flujos y accesos](../IFCORE-619-mapa-de-flujos-y-accesos.md). El nivel objetivo es una propuesta (Inferido) que se decide con Daniel y Miki ([P-30](../../01-contexto/preguntas-abiertas.md)).

## Por confirmar

- Qué banco es y con qué frecuencia se descarga ([P-26](../../01-contexto/preguntas-abiertas.md)).
- Si el extracto llega por correo con el archivo o solo como aviso ([P-30](../../01-contexto/preguntas-abiertas.md)).
- Si el módulo de gastos podrá exportar estas transacciones ([P-29](../../01-contexto/preguntas-abiertas.md)).

## Agentes que la usarían

- [Agente de captura y normalización](../../archivo/04-propuesta-agentica/agentes/agente-de-captura.md)
- [Agente categorizador](../../archivo/04-propuesta-agentica/agentes/agente-categorizador.md)
- [Agente de reembolsos de vuelos cancelados](../../archivo/04-propuesta-agentica/agentes/agente-de-reembolsos.md)

Son parte de la [propuesta agéntica](../../archivo/04-propuesta-agentica/propuesta-agentica.md), que es una hipótesis.
