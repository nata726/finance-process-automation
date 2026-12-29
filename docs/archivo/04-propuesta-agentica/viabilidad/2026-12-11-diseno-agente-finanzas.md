---
tipo: viabilidad
diseno: "Agente persistente de Finanzas (investigacion/diseno/2026-12-11-agente-finanzas)"
tareas:
  - T4
  - T6
  - T9
agentes:
  - asistente persistente
veredicto: viable-con-condiciones
fecha: "2026-12-11"
estado: borrador
vigencia: respaldo
---

# Viabilidad: diseño del agente persistente de Finanzas

> **Vigencia (2026-12-23).** Queda de respaldo. Revisa un diseño con T4 como MVP, y T4 está en pausa; hoy manda el [orden del correo del Gerente](../../../00-inicio.md). Lo que falta decidir está en la [alineación por proceso](../../../04-automatizacion/alineacion-por-proceso.md).

**Diseño revisado:** `investigacion/diseno/2026-12-11-agente-finanzas/`, con 13 archivos: índice, resumen para Fabián, arquitectura y diagramas, memoria, paso a paso de T4, selección de tecnologías, plan de validación y fuentes · **Veredicto:** viable con condiciones · **Estado:** borrador

Se revisa con los [criterios de viabilidad](../../../04-automatizacion/criterios-de-viabilidad.md). Es una hipótesis: el modelo de T4 todavía no está validado.

## Resumen

El diseño es sólido y respeta el método:

- se presenta como hipótesis;
- no modifica `docs/`;
- etiqueta cada afirmación como Explícito, Inferido o Por confirmar;
- remite a las preguntas abiertas en lugar de crear un registro paralelo.

Refina la [arquitectura mínima](../arquitectura-minima.md) en puntos que la mejoran. Necesita cinco ajustes, dos de ellos de fondo: usar como entrada del MVP los datos que ya están en el módulo de gastos, y agregar una vista corta del primer ensayo.

## Lo que aporta

| Aporte | Valoración |
|---|---|
| Un harness acotado (`create_agent` con una *skill* por tarea) en lugar del ensamblado completo de Deep Agents | Razonable para T4: menos capacidades por defecto (sin shell ni escritura libre de archivos) y menos superficie que controlar. Hay que probar que las *skills* funcionan en esa configuración. — Inferido |
| Un control de publicación que revalida el lote, el contenido, las reglas y los permisos antes de escribir; una aprobación vieja no sirve para una versión nueva | Mejora la arquitectura mínima y cumple R4 de forma comprobable. — Inferido |
| Estados de «efecto incierto» y exclusión por libro: si el proceso cae después de escribir, se concilia en lugar de repetir | Resuelve un riesgo real de duplicar escrituras en el Excel. — Inferido |
| Capas de memoria separadas; una corrección no se vuelve regla sin revisión | Coherente con la metodología: las reglas las valida Daniel. — Inferido |
| Playwright como trabajador aislado, con descargas documentadas por Playwright | Coherente con el [análisis del navegador](2026-12-11-navegador-posibilidades.md) y llena el hueco de las descargas. — Inferido |
| Advierte que escribir en el Excel no recalcula las fórmulas por sí solo | Riesgo real para T4: hay que comprobar el recálculo. — Inferido |
| Quince pruebas mínimas: rechazo, aprobación obsoleta, reinicio, inyección, navegación, integridad del Excel | Cubre los criterios 4, 5 y 7. — Inferido |

## Criterios

| # | Criterio | Resultado | Evidencia o condición |
|---|---|---|---|
| 1 | Acceso | Con condiciones | Entrada por una vía permitida; el navegador viene después, con entrega del inicio de sesión. Falta usar el acceso al módulo y al MCP como primera vía ([P-05](../../../01-contexto/preguntas-abiertas.md)) |
| 2 | Integración | Con condiciones | Deja el MCP del ERP como «posterior». En la reunión, Fabián dijo que el MCP ya existe para conectar un agente [R 01:00:40], y R5 pide preferirlo. Depende de [P-29](../../../01-contexto/preguntas-abiertas.md) |
| 3 | Datos | Con condiciones | No inventa columnas ante un formato desconocido; depende del material de Daniel ([P-26](../../../01-contexto/preguntas-abiertas.md), [P-27](../../../01-contexto/preguntas-abiertas.md)) |
| 4 | Cálculo | Cumple | Normalizar, cortar, deduplicar y clasificar los hace el código; el modelo explica la ambigüedad |
| 5 | Seguridad | Cumple en el diseño | Secretos fuera del modelo; la aprobación queda ligada al contenido; el lector de correo va separado; tiene pruebas de inyección |
| 6 | Operación | Con condiciones | El servidor, la base de datos y el responsable están por definir (E-14). Nombra muchas tecnologías para el ensayo (n8n, PostgreSQL, Pinecone); conviene una vista mínima por mantenimiento (RG-12) |
| 7 | Autonomía | Cumple en el diseño | Un cambio de reglas, *skill* o modelo vuelve al modo sombra; sin promoción automática de memoria; el objetivo se puede pausar |
| 8 | Prueba mínima | Con condiciones | Etapas B a E con datos ficticios, todavía no ejecutadas |

## Ajustes pedidos

1. **Entrada del MVP.** Incorporar que la cuenta corriente y las tarjetas de Inflight LLC ya llegan por Plaid al módulo de gastos [R 40:24] y que el ERP ya tiene un MCP para conectar un agente [R 01:00:40]. El MCP del ERP pasa de «posterior» a entrada candidata del primer ensayo, condicionada a P-05 y P-29; el CSV queda como alternativa. En el resumen para Fabián, el acceso al módulo y al MCP es la primera necesidad.
2. **Vista corta del primer ensayo.** Agregar una vista solo con lo que entra:
   - LangGraph;
   - `create_agent` con una *skill*;
   - tres herramientas de código;
   - SQLite;
   - la aprobación;
   - la copia del Excel.

   Lo demás pasa a etapas posteriores: n8n, PostgreSQL, Pinecone, el canal, el RAG y el ERP para escribir. Natalia pidió una arquitectura que no sea extensa.
3. **ZIP dentro de lo que se versiona.** `investigacion/entrega-investigacion-finanzas.zip` copia toda la investigación en un binario. Revisado el 2026-12-11: no contiene nada de `docs/`, `fuentes/` ni archivos locales. Hay que sacarlo de `investigacion/` y quitar sus enlaces en `leeme.md` e `investigacion/README.md`: la entrega a Fabián se comparte por el repositorio, en el PR.
4. **Fuente local citada.** D6, en `fuentes-y-trazabilidad.md`, enlaza un archivo local que no se versiona. Hay que reemplazarlo por una fuente versionada, como el [README del laboratorio](../../../../laboratorio/facturas/README.md).
5. **Diagrama.** Usar el SVG en lugar del PNG en las notas. El PNG no tiene cifras, pero al ser binario produce un falso positivo en la comprobación de cifras, que hoy bloquea cualquier commit.

## Condiciones

- **P-05:** el acceso de Natalia al módulo y al MCP (Fabián).
- **P-29:** la exportación y qué puede escribir un agente (Fabián).
- **P-03:** qué datos pueden ir al proveedor del modelo o a servicios externos (Miki).
- **E-14:** el servidor, la base de datos y el responsable de la operación (Fabián).

## Validación

Pendiente: Fabián revisa el resumen técnico y la elección del harness; Daniel revisa el paso a paso de T4 cuando entregue su material.
