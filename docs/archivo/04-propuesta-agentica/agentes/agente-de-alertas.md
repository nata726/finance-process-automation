---
tipo: agente
tareas:
  - T12
ola: futuro
autonomia_inicial: sugerencia
estado: hipótesis
vigencia: respaldo
---

# Agente de alertas

**Tareas:** T12 · **Ola:** Futuro · **Autonomía inicial:** sugerencia · **Estado:** hipótesis

> **Hipótesis.** No compromete el diseño. Pasa a la fase 3 cuando el modelo de su tarea esté validado. Ver la [propuesta agéntica](../propuesta-agentica.md) y el [inventario de tareas](../../../02-entendimiento/inventario-de-tareas.md).

## Qué haría

Avisa a quien corresponda cuando cambia el estado de una factura o cuando hay que enviar una.

## De dónde sale la idea

- Daniel propuso ese aviso [S 17:27–18:28]. — Explícito
- Recibir los resultados por un canal de mensajería fue una propuesta de Natalia en la sesión [S 35:20]. — Inferido

## Cuentas que usaría

- [ERP, módulo de gastos](../../../02-entendimiento/cuentas/erp-modulo-de-gastos.md): MVP

## Etapas

| Etapa | Código | Modelo de lenguaje | Persona |
|---|---|---|---|
| Obtener | Consulta el estado de las facturas | — | — |
| Analizar | Detecta los cambios | Redacta el aviso | — |
| Decidir | — | — | Daniel define quién recibe cada aviso |
| Ejecutar | Envía el aviso interno | — | — |

Empieza en sugerencia y sube de escalón por tipo de caso, solo con los umbrales que fije Miki ([metodología](../../../00-metodologia.md), sección «Autonomía»).

## Límites

- Solo avisa: no envía facturas a clientes.

## Depende de

- Dónde vive el estado de las facturas y quién debe recibir el aviso.
