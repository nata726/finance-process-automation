---
tipo: cuenta
segmento: "3. Reservas de viaje"
tareas:
  - T6
  - T7
  - T9
entidad: "Inflight LLC"
ola: ola-2
acceso_actual: "A"
acceso_objetivo: "D"
estado: borrador
vigencia: vigente
---

# Expedia

**Segmento:** 3. Reservas de viaje · **Tareas:** T6, T7, T9 · **Ola:** Segunda ola · **Estado:** borrador

Forma parte de la segmentación de cuentas del [mapa de flujos y accesos](../IFCORE-619-mapa-de-flujos-y-accesos.md), sección 3. Se documenta sin contraseñas ni códigos.

## Para qué sirve

Reservas, viajeros, cancelaciones y recibos de los vuelos.

## Cómo se obtiene hoy

- Un proyecto del asistente de Daniel abre su navegador con la sesión iniciada y revisa las reservas línea por línea [S 27:15–30:32]. — Explícito
- Las cancelaciones se ven en los itinerarios [S 45:01]. — Explícito
- Una skill compara los itinerarios con los cargos de tarjeta, guarda un registro propio con ocho estados y llena solo celdas vacías. Usa la sesión abierta del Project Manager y cubre una sola cuenta [S-expedia L19–L20, L34–L44] ([entrega del 29](../sesiones/2026-12-29-entrega-del-project-manager.md#skill-3-conciliación-de-expedia)). — Explícito
- Según Fabián, Expedia no permite integración, y se acordó un navegador con una persona que supervise [R 59:56], [R 01:00:07–01:00:29]. — Explícito
- Sus condiciones de uso prohíben el acceso con robots ([investigación](../../../investigacion/archivo/plataformas/acceso-reservas-expedia.md)). — Por confirmar qué producto usa la empresa

## Acceso

| Hoy | Objetivo |
|---|---|
| A. Archivos | D. Usuario propio |

Los niveles están definidos en la sección 5 del [mapa de flujos y accesos](../IFCORE-619-mapa-de-flujos-y-accesos.md). El nivel objetivo es una propuesta (Inferido) que se decide con Daniel y Miki ([P-30](../../01-contexto/preguntas-abiertas.md)).

## Por confirmar

- Cómo se concilia lo acordado en la reunión con sus condiciones de uso ([P-31](../../01-contexto/preguntas-abiertas.md)).
- Si existe un rol o un informe para empresas ([P-30](../../01-contexto/preguntas-abiertas.md)).
- Si la cuenta que usa Daniel es de la empresa o personal: Miki propuso abrir cuentas empresariales de Expedia [R 58:16], y el [levantamiento](../IFCORE-619-levantamiento.md) deja el titular por confirmar.

## Agentes que la usarían

- [Agente de millas y puntos](../../archivo/04-propuesta-agentica/agentes/agente-de-millas-y-puntos.md)
- [Agente de reembolsos de vuelos cancelados](../../archivo/04-propuesta-agentica/agentes/agente-de-reembolsos.md)
- [Agente de facturas y recibos](../../archivo/04-propuesta-agentica/agentes/agente-de-facturas-y-recibos.md)

Son parte de la [propuesta agéntica](../../archivo/04-propuesta-agentica/propuesta-agentica.md), que es una hipótesis.
