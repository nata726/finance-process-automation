---
tipo: agente
tareas:
  - T5
ola: por-definir
autonomia_inicial: sugerencia
estado: hipótesis
vigencia: respaldo
---

# Agente de revisión de gastos

**Tareas:** T5 · **Ola:** Por definir con el equipo técnico · **Autonomía inicial:** sugerencia · **Estado:** hipótesis

> **Hipótesis.** No compromete el diseño. Pasa a la fase 3 cuando el modelo de su tarea esté validado. Ver la [propuesta agéntica](../propuesta-agentica.md) y el [inventario de tareas](../../../02-entendimiento/inventario-de-tareas.md).

## Qué haría

Señala gastos que parecen anomalías, por ejemplo cuánto gastó una persona en un comercio, para que Daniel decida.

## De dónde sale la idea

- Miki lo planteó como un tema general: hasta dónde llega el agente y dónde aprueba una persona [R 43:41]. — Explícito
- Fabián: los agentes del módulo de gastos son agentes autónomos que se pueden desplegar [R 45:17]. — Explícito

## Cuentas que usaría

- [Tarjetas de crédito de Inflight LLC](../../../02-entendimiento/cuentas/tarjetas-de-credito-inflight-llc.md): MVP
- [ERP, módulo de gastos](../../../02-entendimiento/cuentas/erp-modulo-de-gastos.md): MVP

## Etapas

| Etapa | Código | Modelo de lenguaje | Persona |
|---|---|---|---|
| Obtener | Consulta los gastos en el módulo | — | — |
| Analizar | Calcula los indicadores de anomalía | Explica por qué un gasto llama la atención | — |
| Decidir | — | — | Daniel decide si es una anomalía |
| Ejecutar | — | — | — |

Empieza en sugerencia y sube de escalón por tipo de caso, solo con los umbrales que fije Miki ([metodología](../../../00-metodologia.md), sección «Autonomía»).

## Límites

- Solo señala: no rechaza ni bloquea gastos.
- Se coordina con los agentes del módulo de gastos para no duplicarlos (R8).

## Depende de

- Qué cubrirán los agentes del módulo de gastos ([P-04](../../../01-contexto/preguntas-abiertas.md)) y el límite de autonomía ([P-13](../../../01-contexto/preguntas-abiertas.md)).
