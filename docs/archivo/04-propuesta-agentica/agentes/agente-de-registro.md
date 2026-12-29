---
tipo: agente
tareas:
  - T4
ola: mvp
autonomia_inicial: sombra
estado: hipótesis
vigencia: respaldo
---

# Agente de registro en el Excel y el ERP

**Tareas:** T4 · **Ola:** MVP · **Autonomía inicial:** modo sombra · **Estado:** hipótesis

> **Hipótesis.** No compromete el diseño. Pasa a la fase 3 cuando el modelo de su tarea esté validado. Ver la [propuesta agéntica](../propuesta-agentica.md) y el [inventario de tareas](../../../02-entendimiento/inventario-de-tareas.md).

## Qué haría

Escribe en el Excel las filas que Daniel aprobó, sin tocar las fórmulas. Más adelante escribiría en el módulo de gastos a través del MCP de la plataforma, si se confirma que puede hacerlo.

## De dónde sale la idea

- El asistente de Daniel agrega las transacciones al Excel [S 11:55–13:27]. — Explícito
- El ticket pide actualizar el módulo y los Excel sin pasos manuales (IFCORE-619). — Explícito
- Daniel quiere categorizar en el ERP y exportar al Excel [S 14:29–15:37]. — Explícito

## Cuentas que usaría

- [Excel financiero](../../../02-entendimiento/cuentas/excel-financiero.md): MVP
- [ERP, módulo de gastos](../../../02-entendimiento/cuentas/erp-modulo-de-gastos.md): MVP

## Etapas

| Etapa | Código | Modelo de lenguaje | Persona |
|---|---|---|---|
| Obtener | Recibe las filas aprobadas | — | — |
| Analizar | Comprueba que no haya repetidos y que no se rompa ninguna fórmula | — | — |
| Decidir | — | — | Daniel aprueba el lote antes de escribir |
| Ejecutar | Escribe y deja registro de cada cambio; al principio, en una copia | — | — |

Empieza en modo sombra y sube de escalón por tipo de caso, solo con los umbrales que fije Miki ([metodología](../../../00-metodologia.md), sección «Autonomía»).

## Límites

- Solo escribe lo aprobado.
- No lee correos: quien escribe en el ERP no lee correo en la misma sesión.

## Depende de

- La estructura del Excel ([P-27](../../../01-contexto/preguntas-abiertas.md)) y las dudas E-4 y E-5.
- Qué puede escribir un agente en el módulo de gastos ([P-29](../../../01-contexto/preguntas-abiertas.md)).
