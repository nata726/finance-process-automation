---
tipo: agente
tareas:
  - T1
  - T2
  - T3
ola: futuro
autonomia_inicial: sugerencia
estado: hipótesis
vigencia: respaldo
---

# Agente de informes

**Tareas:** T1, T2, T3 · **Ola:** Futuro · **Autonomía inicial:** sugerencia · **Estado:** hipótesis

> **Hipótesis.** No compromete el diseño. Pasa a la fase 3 cuando el modelo de su tarea esté validado. Ver la [propuesta agéntica](../propuesta-agentica.md) y el [inventario de tareas](../../../02-entendimiento/inventario-de-tareas.md).

## Qué haría

Prepara el informe de inventario, el de flujo de caja y el plan de negocio a partir del Excel y del ERP. El código calcula las cifras y el modelo de lenguaje solo redacta y explica.

## De dónde sale la idea

- Miki quiere obtener esa información con un clic, y parte de las lógicas ya está en el asistente de Daniel [R 01:01:00]. — Explícito
- Varios informes dependen de las pestañas del Excel [S 15:06–15:28]. — Explícito

## Cuentas que usaría

- [Excel financiero](../../../02-entendimiento/cuentas/excel-financiero.md): MVP
- [ERP, módulo de gastos](../../../02-entendimiento/cuentas/erp-modulo-de-gastos.md): MVP

## Etapas

| Etapa | Código | Modelo de lenguaje | Persona |
|---|---|---|---|
| Obtener | Lee el Excel y el ERP | — | — |
| Analizar | Calcula con reglas probadas | Redacta el resumen | — |
| Decidir | — | — | Daniel revisa antes de enviar |
| Ejecutar | Entrega el informe a Daniel | — | — |

Empieza en sugerencia y sube de escalón por tipo de caso, solo con los umbrales que fije Miki ([metodología](../../../00-metodologia.md), sección «Autonomía»).

## Límites

- Ninguna cifra sale del texto del modelo.
- No envía nada a nadie sin aprobación.

## Depende de

- Dónde están las lógicas ([P-10](../../../01-contexto/preguntas-abiertas.md)) y qué es «cerrar el inventario» ([P-12](../../../01-contexto/preguntas-abiertas.md)).
- El mapa de dependencias entre informes (duda E-13).
- Que T1, T2 y T3 pasen por su propio entendimiento.
