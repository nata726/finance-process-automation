---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Entrega de investigación del agente persistente de Finanzas

> **Vigencia (2026-12-23).** Respaldo. Toda la carpeta diseña el agente de T4, que está en pausa desde el 2026-12-21. El [orden de trabajo](../../../../docs/00-inicio.md) cambió el 2026-12-22.

**Para:** revisión técnica de Fabián. **Estado:** hipótesis de diseño; no desplegada ni validada con Finanzas. **Alcance:** T4 primero; T6 y T9 como evolución. El estado oficial permanece en la [documentación del proyecto](../../../../docs/00-inicio.md).

**Objetivo solicitado por Natalia:** operación automática para casos previamente autorizados, con intervención humana por excepción. Abrir [operación automática](operacion-automatica.md). Las vistas de aprobación por lote se conservan como piloto supervisado, no como límite del objetivo. Fuente: instrucción del 2026-12-11; diseño Inferido y pendiente de validación.

## Ruta de lectura

| Orden | Documento | Qué permite revisar |
| --- | --- | --- |
| 1 | [Resumen para Fabián](resumen-para-fabian.md) | Problema, recomendación y respuesta técnica breve |
| 2 | [Primer ensayo mínimo](primer-ensayo.md) | Piezas que se montarían primero, sin ampliaciones |
| 3 | [Arquitectura y diagramas](arquitectura-y-diagramas.md) | Componentes, límites y recorrido del trabajo |
| 4 | [Memoria y continuidad](memoria-y-continuidad.md) | Qué conserva, cómo recupera y qué no aprende solo |
| 5 | [Paso a paso de T4](paso-a-paso-t4.md) | Qué hace cada capacidad y cuándo necesita intervención |
| 6 | [Selección y descarte](seleccion-y-descarte.md) | Qué se propone usar, posponer o excluir y por qué |
| 7 | [Plan de validación](plan-de-validacion.md) | Incrementos, pruebas y evidencia necesaria |
| 8 | [Fuentes y trazabilidad](fuentes-y-trazabilidad.md) | Recorrido de la investigación y documentos originales |
| 9 | [Herramientas y controles](herramientas-y-controles.md) | Implementación candidata, contratos de tools y criterios de aceptación |

![Operación automática objetivo](diagramas/operacion-automatica.svg)

[Vista supervisada del piloto](arquitectura-y-diagramas.md)

Abrir el [mapa de lectura en Obsidian](mapa-entrega.canvas). Los diagramas también se conservan en [SVG](diagramas/arquitectura-finanzas.svg) y [Mermaid editable](diagramas/arquitectura-finanzas.mmd).

## Cómo interpretar esta carpeta

**Explícito documental:** el proyecto sigue en entendimiento y la arquitectura mínima está marcada como hipótesis. Fuentes: D1–D3 del [registro](fuentes-y-trazabilidad.md).

**Inferido:** la carpeta organiza la investigación en una propuesta única. No crea una bitácora, preguntas oficiales ni decisiones paralelas. Las propuestas para integrar se enlazan en [pendientes para documentación](../../../pendientes-para-documentacion.md).

**Por confirmar:** reglas, columnas, fórmulas, accesos, servidor, destino e interfaz de aprobación. La falta de esos datos no se rellena con supuestos silenciosos.

## Revisión y consulta

La carpeta contiene la síntesis completa para revisión. Las notas originales se mantienen enlazadas, sin copiar docs/ ni materiales privados. La [revisión de viabilidad de la entrega](../../../../docs/archivo/04-propuesta-agentica/viabilidad/2026-12-11-diseno-agente-finanzas.md) sigue en borrador y con condiciones; esta carpeta no modifica su veredicto.

El SVG y los Mermaid son los diagramas de la propuesta. Los anexos descargables se conservan por separado en la caché local ya excluida del repositorio. En la bóveda original no hace falta mover archivos.

**Explícito sobre esta entrega:** documentación y diagramas; no se ejecutó el agente ni se activaron cuentas.
