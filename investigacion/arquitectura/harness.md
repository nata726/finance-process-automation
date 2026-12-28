---
tipo: nota
estado: propuesta
actualizado: 2026-12-10
proyecto: Inflight
vigencia: respaldo
---

# Harness

## Resumen

Es el conjunto de controles que rodea al agente: alcance de las tools, contexto, estado, límites, verificación, intervención humana y registro.

## Controles del laboratorio

Portal local permitido, ruta específica de factura, bloqueo de documentos no admitidos y orígenes externos, identidad fijada por el servidor, verificación del PDF y registro contra duplicados.

## Controles para el piloto real

- Confirmar identidad, organización, rol y periodo en cada ejecución.
- Separar sesiones y secretos por cuenta.
- Limitar tiempo, reintentos y acciones; registrar efectos antes de reanudar.
- Solicitar intervención ante MFA, CAPTCHA o bloqueo, sin eludirlos.
- Tratar instrucciones dentro de correos, páginas y documentos como contenido no confiable.
- El resultado verificado debe ser trazable hasta su fuente.

Estos controles reales requieren implementación y pruebas. Ver [Acceso](cuentas-y-sesiones.md) y [Pruebas](../piloto-facturas/plan-de-pruebas.md).
