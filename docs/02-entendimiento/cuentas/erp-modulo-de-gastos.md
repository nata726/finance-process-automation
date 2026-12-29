---
tipo: cuenta
segmento: "7. Destinos"
tareas:
  - T4
  - T5
  - T10
  - T11
  - T12
entidad: "Inflight LLC"
ola: mvp
acceso_actual: "C"
acceso_objetivo: "C"
estado: borrador
vigencia: vigente
---

# ERP, módulo de gastos

**Segmento:** 7. Destinos · **Tareas:** T4, T5, T10, T11, T12 · **Ola:** MVP · **Estado:** borrador

Forma parte de la segmentación de cuentas del [mapa de flujos y accesos](../IFCORE-619-mapa-de-flujos-y-accesos.md), sección 3. Se documenta sin contraseñas ni códigos.

## Para qué sirve

Recibe las transacciones de las cuentas de EE. UU. y es el destino a largo plazo de lo que se construya.

## Cómo se obtiene hoy

- Recibe las cuentas de EE. UU. por Plaid [R 40:24]. — Explícito
- Miki pidió llevar el módulo también a las entidades personales ([glosario](../../01-contexto/glosario.md)) [R 01:05:08]. Fabián explicó que el módulo está abierto por organización: al crear esas organizaciones y enlazar sus cuentas por Plaid, se verían [R 01:05:35]. — Explícito
- Daniel quiere categorizar y revisar dentro del ERP, y exportar de ahí al Excel [S 14:29–15:37]. — Explícito
- La plataforma expone un MCP, y Fabián propuso gestionar las integraciones con él [R 01:00:40]. — Explícito
- Lo que se construya debe poder pasar después al ERP [R 02:24]. — Explícito
- Hoy tiene tres flujos: gastos (EXPENSES), ingresos (INCOME) e inventario (INVENTARIO) (Slack con Fabián, 2026-12-14). — Explícito
- Los cargos de la tarjeta ya entran como fuente, pero todavía no se exponen por el MCP. Del MCP, algunos temas ya están y otros no (Slack con Fabián, 2026-12-14). — Explícito
- Lo que Daniel lleva en Excel, como los movimientos y los reportes, no está en el ERP (Slack con Fabián, 2026-12-14). — Explícito

## Acceso

| Hoy | Objetivo |
|---|---|
| C. Integración | C. Integración |

Los niveles están definidos en la sección 5 del [mapa de flujos y accesos](../IFCORE-619-mapa-de-flujos-y-accesos.md). El nivel objetivo es una propuesta (Inferido) que se decide con Daniel y Miki ([P-30](../../01-contexto/preguntas-abiertas.md)).

## Por confirmar

- Si podrá exportar las transacciones categorizadas y qué puede escribir un agente ([P-29](../../01-contexto/preguntas-abiertas.md)).
- Qué temas expone hoy el MCP y cuándo se exponen la tarjeta, las millas y el inventario ([P-05](../../01-contexto/preguntas-abiertas.md)).

## Agentes que la usarían

- [Agente de captura y normalización](../../archivo/04-propuesta-agentica/agentes/agente-de-captura.md)
- [Agente de registro en el Excel y el ERP](../../archivo/04-propuesta-agentica/agentes/agente-de-registro.md)
- [Agente de revisión de gastos](../../archivo/04-propuesta-agentica/agentes/agente-de-revision-de-gastos.md)
- [Agente de facturas y recibos](../../archivo/04-propuesta-agentica/agentes/agente-de-facturas-y-recibos.md)
- [Agente de proyectos y PO](../../archivo/04-propuesta-agentica/agentes/agente-de-proyectos-y-po.md)
- [Agente de alertas](../../archivo/04-propuesta-agentica/agentes/agente-de-alertas.md)
- [Agente de informes](../../archivo/04-propuesta-agentica/agentes/agente-de-informes.md)

Son parte de la [propuesta agéntica](../../archivo/04-propuesta-agentica/propuesta-agentica.md), que es una hipótesis.
