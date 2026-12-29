---
tipo: agente
tareas:
  - T4
ola: mvp
autonomia_inicial: sombra
estado: hipótesis
vigencia: respaldo
---

# Agente de captura y normalización

**Tareas:** T4 · **Ola:** MVP · **Autonomía inicial:** modo sombra · **Estado:** hipótesis

> **Hipótesis.** No compromete el diseño. Pasa a la fase 3 cuando el modelo de su tarea esté validado. Ver la [propuesta agéntica](../propuesta-agentica.md) y el [inventario de tareas](../../../02-entendimiento/inventario-de-tareas.md).

## Qué haría

Toma los movimientos de cada fuente, los lleva a un formato común, filtra por la fecha de corte de cada pestaña y quita los repetidos entre extractos. No inicia sesión en ningún banco.

## De dónde sale la idea

- El asistente de Daniel ya toma el CSV nuevo de una carpeta y agrega lo posterior a la última fecha de cada pestaña [S 09:49–13:27]. — Explícito
- Daniel prefiere partir del ERP y exportar desde ahí [S 14:29–15:37]. — Explícito

## Cuentas que usaría

- [Cuenta corriente de Inflight LLC](../../../02-entendimiento/cuentas/cuenta-corriente-inflight-llc.md): MVP
- [Tarjetas de crédito de Inflight LLC](../../../02-entendimiento/cuentas/tarjetas-de-credito-inflight-llc.md): MVP
- [Tarjetas subordinadas](../../../02-entendimiento/cuentas/tarjetas-subordinadas.md): Segunda ola
- [Cuentas de Colombia en Bancolombia](../../../02-entendimiento/cuentas/cuentas-de-colombia-bancolombia.md): Fuera por ahora
- [Proveedor de nómina](../../../02-entendimiento/cuentas/proveedor-de-nomina.md): Segunda ola
- [Correo donde llegan los extractos](../../../02-entendimiento/cuentas/correo-de-extractos.md): Por confirmar
- [ERP, módulo de gastos](../../../02-entendimiento/cuentas/erp-modulo-de-gastos.md): MVP

## Etapas

| Etapa | Código | Modelo de lenguaje | Persona |
|---|---|---|---|
| Obtener | Lee los CSV de la carpeta o la exportación del módulo de gastos | — | Daniel indica qué archivos entran |
| Analizar | Unifica columnas, filtra por fecha y detecta repetidos | — | — |
| Decidir | — | — | — |
| Ejecutar | Entrega el lote normalizado al categorizador | — | — |

Empieza en modo sombra y sube de escalón por tipo de caso, solo con los umbrales que fije Miki ([metodología](../../../00-metodologia.md), sección «Autonomía»).

## Límites

- Solo lectura en el origen; no entra a la página de ningún banco.
- No escribe en el Excel ni en el ERP.

## Depende de

- Qué bancos y qué formato tienen los CSV ([P-26](../../../01-contexto/preguntas-abiertas.md)).
- Si el módulo de gastos exporta ([P-29](../../../01-contexto/preguntas-abiertas.md)) y si los extractos llegan por correo ([P-30](../../../01-contexto/preguntas-abiertas.md)).
- Cómo se tratan las fechas y los movimientos repetidos (duda E-6 del [levantamiento](../../../02-entendimiento/IFCORE-619-levantamiento.md)).
