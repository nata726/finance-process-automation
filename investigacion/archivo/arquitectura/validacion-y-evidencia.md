---
tipo: nota
estado: propuesta
actualizado: 2026-12-10
proyecto: Inflight
vigencia: respaldo
---

# Validación y evidencia

## Resumen

Un resultado se acepta por su evidencia y sus comprobaciones, no porque un modelo afirme haber terminado.

## Comprobar antes de registrar

Cuenta y organización, tipo de documento, reserva/transacción, periodo, importe, moneda, integridad y duplicados. Un recibo o una reserva no se etiquetan automáticamente como factura.

| Estado | Interpretación |
| --- | --- |
| completed | Documento y resultado verificados |
| pending_document | Falta el soporte requerido |
| needs_input | Se necesita intervención autorizada |
| needs_review | Resultado o efecto incierto que requiere conciliación |

Cada informe identifica su trabajo, fuente, alcance y validaciones. El manejo de PDF externos requerirá controles adicionales al verificador de los PDF ficticios del laboratorio.

Ver [Plan de pruebas](../piloto-facturas/plan-de-pruebas.md).
