---
tipo: investigacion
estado: adaptacion
actualizado: 2026-12-10
proyecto: Inflight
---

# Conceptos de Abad aplicados a Inflight

## Resumen

Se retoman principios del compendio aportado por la usuaria; no se copia la arquitectura completa de otro dominio.

| Concepto | Aplicación en Inflight |
| --- | --- |
| Conductor determinista | LangGraph mantiene etapas y condiciones para avanzar |
| Harness | Permisos, límites, aislamiento, verificación y trazabilidad |
| Tools con contratos | Operaciones pequeñas con entradas y salidas verificables |
| Modelo como juicio acotado | Proponer clasificación o acción entre opciones permitidas; sin conceder permisos |
| Persistencia | Estado del trabajo y registro de efectos para recuperación y deduplicación |
| Abstención e intervención humana | needs_input / needs_review ante falta de acceso o incertidumbre |
| Memoria separada | Checkpoints, conocimiento aprobado y secretos en capas distintas |

## Qué no trasladamos automáticamente

Jev, umbrales de otro dominio, colas distribuidas, PostgreSQL, una topología multiagente o cifras de desempeño de Abad. Cada incorporación necesita una necesidad de Inflight y evidencia propia.

Fuentes locales aportadas: 01_agentes_y_harness.md, 02_conductor_y_jev.md y 10_datos_colas_y_operacion.md del compendio_conceptos. Las afirmaciones verificadas en Abad no acreditan que Inflight ya las implemente.

Ver [Harness](../02%20Arquitectura/Harness.md) y [Memoria](../02%20Arquitectura/Memoria%20y%20RAG.md).
