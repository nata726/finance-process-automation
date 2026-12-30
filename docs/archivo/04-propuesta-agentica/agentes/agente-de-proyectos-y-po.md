---
tipo: agente
tareas:
  - T11
ola: futuro
autonomia_inicial: sugerencia
estado: hipótesis
vigencia: respaldo
---

# Agente de proyectos y PO

**Tareas:** T11 · **Ola:** Futuro · **Autonomía inicial:** sugerencia · **Estado:** hipótesis

> **Hipótesis.** No compromete el diseño. Pasa a la fase 3 cuando el modelo de su tarea esté validado. Ver la [propuesta agéntica](../propuesta-agentica.md) y el [inventario de tareas](../../../02-entendimiento/inventario-de-tareas.md).

## Qué haría

Propone el PO de las transacciones de un proyecto y resume los gastos de cada viaje para calcular lo que se cobra al cliente.

## De dónde sale la idea

- Daniel asigna a mano el PO y filtra por PO para resumir los gastos de cada viaje [S 04:53–07:23]. — Explícito
- Necesita las transacciones categorizadas al detalle [S 07:23]. — Explícito
- El módulo de gastos pide explicación si se usa un PO de socios en un gasto poco habitual [R 35:06]. — Explícito

## Cuentas que usaría

- [Excel financiero](../../../02-entendimiento/cuentas/excel-financiero.md): MVP
- [ERP, módulo de gastos](../../../02-entendimiento/cuentas/erp-modulo-de-gastos.md): MVP

## Etapas

| Etapa | Código | Modelo de lenguaje | Persona |
|---|---|---|---|
| Obtener | Lee las transacciones categorizadas | — | — |
| Analizar | Agrupa por proyecto y por PO | — | — |
| Decidir | — | — | Daniel aprueba el PO y el cobro al cliente |
| Ejecutar | Prepara el resumen | — | — |

Empieza en sugerencia y sube de escalón por tipo de caso, solo con los umbrales que fije Miki ([metodología](../../../00-metodologia.md), sección «Autonomía»).

## Límites

- El cobro al cliente siempre requiere aprobación.

## Depende de

- Qué es un PO y cómo se asigna ([P-07](../../../01-contexto/preguntas-abiertas.md)).
- Que T4 funcione primero.
