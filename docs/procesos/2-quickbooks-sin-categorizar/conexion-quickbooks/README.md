---
tipo: guia
estado: borrador
fecha: 2026-12-31
vigencia: vigente
---

# Conexión con QuickBooks

**Estado:** borrador · **Fecha:** 2026-12-31 · **Validación:** pendiente de Tecnología

La automatización lee QuickBooks por su API oficial, con una aplicación propia. **Solo lee.** Desde el 2026-12-31 responde en la compañía de prueba del proveedor. Falta la primera compañía real.

> **Conectar no resuelve el reporte de los lunes.** La API no entrega los movimientos que esperan en la bandeja del banco, que es lo que hoy se cuenta (P-51). Falta que el Gerente defina qué quiere contar (G-2.1).

## Qué abrir

| Si buscas… | Abre |
|---|---|
| Qué piezas tiene, cómo viaja la información y dónde queda cada clave | [1. Cómo funciona](1-como-funciona.md) |
| Conectarla o resolver un error | [2. Conectar, paso a paso](2-conectar-paso-a-paso.md) |
| Qué está comprobado y qué no | [3. Pruebas y resultados](3-pruebas-y-resultados.md) |
| Qué hace falta para las compañías de la empresa | [4. Pasar a las compañías reales](4-pasar-a-companias-reales.md) |
| Qué ofrece el MCP del proveedor y cuándo convendría | [5. El MCP del proveedor](5-mcp-del-proveedor.md) |

## Cómo está hoy

| Pieza | Estado |
|---|---|
| Aplicación propia en el portal del proveedor, en desarrollo | Lista |
| Autorización de la compañía de prueba | Hecha el 2026-12-31 |
| Lectura del nombre, el plan de cuentas y el informe de movimientos | Funciona con el proveedor |
| Recuento de movimientos sin categoría | Funciona con datos inventados; falta verlo con un movimiento en la compañía de prueba |
| Consulta desde el asistente | Construida y probada con datos inventados; siempre avisa que es la compañía de prueba |
| Compañías reales | Sin conectar |

## Qué lee y qué no

| Dato | ¿Lo da la API? |
|---|---|
| Nombre y país de la compañía | Sí. — Explícito |
| Plan de cuentas: nombre y tipo, sin saldos | Sí. — Explícito |
| Cuántos movimientos ya asentados hay en cuentas «Uncategorized» | Sí. — Explícito |
| Movimientos pendientes en la bandeja del banco | **No** (P-51). — Explícito |
| Avisos de desconexión del banco | **No.** — Explícito |

Los dos recuentos miden cosas distintas. La bandeja se muestra como «sin dato», nunca como cero.

## Qué falta y de quién

| De quién | Qué | Código |
|---|---|---|
| **Gerente** | Qué cuenta como «sin categorizar»: la bandeja del banco o lo ya asentado sin categoría | G-2.1 |
| Responsable del proyecto o Project Manager | Crear un gasto de prueba y repetir la comprobación ([cómo](3-pruebas-y-resultados.md#lo-que-falta-comprobar)) | — |
| Tecnología | Servidor, dirección `https` y dónde se guardan ahí las claves | P-61 |
| Tecnología y Project Manager | Claves de producción y autorización de cada compañía | P-49, TI-2.1 |

## Dónde está el código

| Qué | Dónde |
|---|---|
| La conexión y sus dos órdenes | [quickbooks_api.py](../../../../laboratorio/finanzas/conectores/quickbooks_api.py) |
| El modelo del archivo de configuración, sin datos | [.env.example](../../../../laboratorio/finanzas/conectores/.env.example) |
| Las pruebas | [test_quickbooks_api.py](../../../../laboratorio/finanzas/pruebas/test_quickbooks_api.py) |
| Lo que sabe el asistente de este reporte | [Guía del asistente](../../../../laboratorio/finanzas/cerebro/skills/quickbooks-sin-categorizar/SKILL.md) |

El proceso completo está en [QuickBooks sin categorizar](../README.md).
