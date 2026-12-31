---
tipo: proceso
proceso: "2"
reporte: QuickBooks sin categorizar por compañía
tareas:
  - T17
fase: "1. Entendimiento"
estado: Modelo en borrador, listo para validar; falta definir qué se cuenta
espera_a: Gerente y Daniel
siguiente: Que el Gerente defina qué cuenta como «sin categorizar»
fecha: 2026-12-29
vigencia: vigente
---

# Proceso 2 · QuickBooks sin categorizar por compañía

**La pregunta del Gerente:** «How many uncategorized QB transactions by company as of today». Cuántas transacciones sin categorizar hay en QuickBooks, por compañía, a hoy.

**Fase:** 1 · Entendimiento. Modelo en borrador, listo para validar; falta definir qué se cuenta. Espera a: Gerente y Daniel.

**Alcance (2026-12-29):** solo el reporte de los lunes, de lectura. Escribir categorías en QuickBooks queda para después.

> **Conexión con QuickBooks:** ya lee la compañía de prueba. Todo está en [su carpeta](conexion-quickbooks/README.md).

## En dos minutos

- Cada lunes Daniel recorre a mano seis compañías, cuenta por cuenta, y lo anota en un Excel. — Explícito
- Solo cuenta y anota la categoría que correspondería. Quien categoriza en QuickBooks es el contador externo. — Explícito
- Si el banco está desconectado, el recuento no vale. El 21 había avisos en cinco de las seis compañías. — Explícito
- La API de QuickBooks no lee la bandeja de pendientes, que es lo que Daniel cuenta. — Explícito

## Cómo se hace hoy

1. Daniel entra a QuickBooks con una sola cuenta, que ve las seis compañías, y elige una.
2. Abre Bank transactions y lee los avisos de conexión. A veces deja una nota para que el Gerente reconecte el banco.
3. Abre cada cuenta en la pestaña Pending y anota el mes y cuántas hay. Si no hay, suele anotar «clear».
4. Busca la categoría de cada pendiente: en el módulo de gastos para la principal, en el Excel 36PP para las cuatro de propiedades y de memoria para Grupo Somos.
5. Anota esa categoría junto a la cuenta y sigue con la compañía siguiente.
6. Guarda el Excel en Descargas y lo entrega al Gerente. El canal, Por confirmar.

## Qué falta y de quién

| De quién | Qué | Código |
|---|---|---|
| **Gerente** | **Qué cuenta como «sin categorizar»**, hora, formato y quién aprueba | G-2.1 |
| Daniel | Validar el modelo | PM-2.1 |
| Daniel | Excel 36PP y de Grupo Somos en una unidad compartida; tarjetas en desuso | PM-2.2, PM-2.3 |
| Daniel | Formato fijo del Excel: título, fecha de corte y total | PM-2.4 |
| Equipo de TI | API de QuickBooks, con seis autorizaciones | TI-2.1 |
| Equipo de TI | MCP del ERP con los cargos del banco | TI-2.2 |
| Equipo de TI | Si los gastos del módulo ya se sincronizan con QuickBooks, y qué datos llevan | P-49 |

## Qué encontró la investigación

Es insumo, no decisión. Recomendación preliminar: automatizar una parte.

- **Cambia el rumbo:** no hay API pública para la bandeja de pendientes. La API sí entrega lo ya registrado en cuentas sin categorizar, pero ese indicador mide otra cosa. — Explícito
- Otra vía es comparar los cargos que el ERP recibe del banco con lo registrado en QuickBooks. Tampoco da un recuento exacto. — Inferido
- El permiso de la API no tiene versión de solo lectura, y TI-2.1 la pide así. Hay que limitarlo de otra forma. — Explícito el permiso; lo demás, Inferido
- El error 324 aparece cuando varias compañías comparten el acceso al banco. Podría explicar los avisos del 21. — Por confirmar
- **La lectura del ERP trae una categoría en parte de los gastos de Inflight LLC** (lectura de prueba del 2026-12-30). Llega por su nombre; el código está en el catálogo aparte. Ayuda en el paso 6b del modelo. Las otras cinco compañías siguen dependiendo de TI-2.1. — Explícito (lectura)

## Qué hay construido

- Un lote semanal que **corrige categorías** de gastos ya registrados, con aprobación. Usa **datos ficticios**, en una sola compañía, y está en `laboratorio/finanzas/`.
- **No hace el recuento que pide el Gerente:** no lee los pendientes ni detecta un banco desconectado.
- **La conexión por la API,** solo de lectura. Desde el 2026-12-31 lee la compañía de prueba del proveedor y el asistente la ve. Falta la primera compañía real ([carpeta de la conexión](conexion-quickbooks/README.md)).
- Son dos productos distintos: el lote queda para después ([decisiones](../../00-decisiones.md)).

## Siguiente paso

Que el Gerente responda G-2.1: ¿cuenta lo que está en la bandeja de pendientes o lo ya registrado sin categoría? De eso depende la vía técnica. En paralelo, la [sesión de validación](guia-sesion-validacion.md) con Daniel: de 3 a 5 casos reales, uno excepcional.

## Dónde está todo

| Qué | Dónde |
|---|---|
| Expediente | [T17, entendimiento](1-entendimiento.md) |
| **Conexión con QuickBooks** | [Carpeta de la conexión](conexion-quickbooks/README.md): cómo funciona, guía, pruebas y paso a las compañías reales |
| Próxima sesión con Daniel | [Guía de validación](guia-sesion-validacion.md) |
| Modelo (tablas A–D, integraciones, trazabilidad, línea base) | [T17, modelo](2-modelo.md) |
| Cómo quedaría automatizado, propuesto | [Modelo automatizado](modelo-automatizado.md) |
| Diseño | No existe. La [propuesta anterior](1-entendimiento.md#3-propuesta-anterior-el-lote-semanal-sin-aprobar) del lote queda para después |
| Pedidos | [Qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22) |
| Investigación | [Proceso 2](../../../investigacion/automatizacion-por-proceso/proceso-2.md) |
| Contradicciones por decidir | [Alineación por proceso](../../04-automatizacion/alineacion-por-proceso.md) |
| Dificultad y autonomía | [Aplicabilidad por proceso](../../04-automatizacion/aplicabilidad-por-proceso.md) |
| Lienzo, fichas y capturas (solo local) | `asistentes/procesos/2-pendientes-quickbooks/` |
