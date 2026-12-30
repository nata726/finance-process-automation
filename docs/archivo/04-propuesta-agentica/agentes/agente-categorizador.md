---
tipo: agente
tareas:
  - T4
ola: mvp
autonomia_inicial: sombra
estado: hipótesis
vigencia: respaldo
---

# Agente categorizador

**Tareas:** T4 · **Ola:** MVP · **Autonomía inicial:** modo sombra · **Estado:** hipótesis

> **Hipótesis.** No compromete el diseño. Pasa a la fase 3 cuando el modelo de su tarea esté validado. Ver la [propuesta agéntica](../propuesta-agentica.md) y el [inventario de tareas](../../../02-entendimiento/inventario-de-tareas.md).

## Qué haría

Propone la categoría y la subcategoría de cada transacción con las reglas de Daniel y el historial. Lo que no encaja queda «sin clasificar» y pasa a revisión. Cada propuesta va con la evidencia de dónde sale.

## De dónde sale la idea

- El asistente de Daniel categoriza por historial y marca lo nuevo en naranja [S 09:49–13:27]. — Explícito
- Daniel revisa las transacciones nuevas y corrige los errores [S 13:43], [S 16:17–16:46]. — Explícito
- Los cargos de nómina se desglosan por historial [S 23:37–24:17]. — Explícito
- El módulo de gastos ya tiene reglas que hay que respetar, como preguntar si un gasto es personal [R 08:42–10:53]. — Explícito

## Cuentas que usaría

- [Cuenta corriente de Inflight LLC](../../../02-entendimiento/cuentas/cuenta-corriente-inflight-llc.md): MVP
- [Tarjetas de crédito de Inflight LLC](../../../02-entendimiento/cuentas/tarjetas-de-credito-inflight-llc.md): MVP
- [Proveedor de nómina](../../../02-entendimiento/cuentas/proveedor-de-nomina.md): Segunda ola

## Etapas

| Etapa | Código | Modelo de lenguaje | Persona |
|---|---|---|---|
| Obtener | Recibe el lote normalizado | — | — |
| Analizar | Aplica las tablas de decisión y busca transacciones parecidas en el historial | Solo describe los casos ambiguos, marcados como tales | — |
| Decidir | Regla por defecto: sin clasificar → revisión manual | — | Daniel aprueba o corrige cada propuesta |
| Ejecutar | Pasa lo aprobado al agente de registro | — | — |

Empieza en modo sombra y sube de escalón por tipo de caso, solo con los umbrales que fije Miki ([metodología](../../../00-metodologia.md), sección «Autonomía»).

## Límites

- No escribe en ningún destino.
- No crea categorías fuera de la lista cerrada (duda E-3).

## Depende de

- Las reglas exactas, que están en los MD de Daniel (AS-1).
- El Excel con sus categorías ([P-27](../../../01-contexto/preguntas-abiertas.md)) y las dudas E-1, E-2 y E-7 del [levantamiento](../../../02-entendimiento/IFCORE-619-levantamiento.md).
- Los umbrales para subir de escalón, que fija Miki ([P-13](../../../01-contexto/preguntas-abiertas.md), [P-19](../../../01-contexto/preguntas-abiertas.md)).
