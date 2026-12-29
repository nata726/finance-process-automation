---
tipo: agente
tareas:
  - T6
ola: ola-2
autonomia_inicial: sombra
estado: hipótesis
vigencia: respaldo
---

# Agente de millas y puntos

**Tareas:** T6 · **Ola:** Segunda ola · **Autonomía inicial:** modo sombra · **Estado:** hipótesis

> **Hipótesis.** No compromete el diseño. Pasa a la fase 3 cuando el modelo de su tarea esté validado. Ver la [propuesta agéntica](../propuesta-agentica.md) y el [inventario de tareas](../../../02-entendimiento/inventario-de-tareas.md).

## Qué haría

Cruza los vuelos pagados con la actividad del programa de fidelidad de Inflight LLC y avisa si, pasada más o menos una semana, un vuelo no generó puntos. Prepara el informe por programa cuando se pide.

## De dónde sale la idea

- Miki propuso verificar que las millas se cargaron, crear el programa con aprobación si no existe y avisar si faltan [R 45:22]; y un informe por programa [R 47:26]. — Explícito
- Fabián propuso consultarlo a través del MCP de la plataforma [R 46:37]. — Explícito
- Daniel propuso un apartado de puntos dentro de ese MCP [S 55:45–55:58]. — Explícito
- Criterio inicial: la tarjeta con que se pagó indica si es de la empresa o personal [S 41:18]; lo prioritario es confirmar que hubo puntos [S 44:35]. — Explícito

## Cuentas que usaría

- [Tarjetas de crédito de Inflight LLC](../../../02-entendimiento/cuentas/tarjetas-de-credito-inflight-llc.md): MVP
- [Expedia](../../../02-entendimiento/cuentas/expedia.md): Segunda ola
- [American Airlines, cuenta empresarial](../../../02-entendimiento/cuentas/american-airlines-empresarial.md): Segunda ola
- [Avianca](../../../02-entendimiento/cuentas/avianca.md): Tercera ola
- [Iberia](../../../02-entendimiento/cuentas/iberia.md): Tercera ola
- [Cuentas personales de aerolíneas](../../../02-entendimiento/cuentas/aerolineas-cuentas-personales.md): Fuera por ahora

## Etapas

| Etapa | Código | Modelo de lenguaje | Persona |
|---|---|---|---|
| Obtener | Lee los vuelos pagados y la actividad del programa por una vía permitida | — | — |
| Analizar | Compara vuelo por vuelo y aplica el plazo de espera | Redacta el aviso | — |
| Decidir | — | — | Daniel decide si reclama; crear un programa siempre con aprobación |
| Ejecutar | Envía el aviso a Daniel | — | — |

Empieza en modo sombra y sube de escalón por tipo de caso, solo con los umbrales que fije Miki ([metodología](../../../00-metodologia.md), sección «Autonomía»).

## Límites

- No entra a cuentas personales.
- No usa la sesión de otra persona ni códigos reenviados.
- Crear un programa de fidelidad siempre requiere aprobación.

## Depende de

- La lista de programas ([P-08](../../../01-contexto/preguntas-abiertas.md)).
- Una vía de acceso sin compartir credenciales ([P-28](../../../01-contexto/preguntas-abiertas.md), [P-30](../../../01-contexto/preguntas-abiertas.md)).
- La tensión con las condiciones de Expedia ([P-31](../../../01-contexto/preguntas-abiertas.md)).
