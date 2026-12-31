---
tipo: proceso
proceso: "3"
reporte: Inventario de activos
tareas:
  - T1
fase: "1. Entendimiento"
estado: Modelo en borrador; nada construido
espera_a: Daniel
siguiente: Recorrer de 3 a 5 compras reales con Daniel
fecha: 2026-12-29
vigencia: vigente
---

# Proceso 3 · Inventario de activos

**La pregunta del Gerente:** «Inventory report?». Qué equipos tiene el grupo, cuánto costaron, dónde están y quién los usa.

**Fase:** 1 · Entendimiento. Modelo en borrador; nada construido. Espera a: Daniel.

## En dos minutos

- El resultado es un PDF con los activos de tres compañías: por categoría, por país, los drones con su cobertura y los computadores con su asignación. — Explícito
- Buena parte ya pasa por las herramientas de asistente de Daniel. — Inferido
- A mano queda entrar a Amazon por cada cargo, corregir cada fila nueva y comprobar que ninguna compra quede sin registrar. — Explícito
- El serial no se registra en las filas nuevas. Sin él no se sabe qué unidad tiene la garantía. — Explícito
- **Novedad (2026-12-30):** el ERP ya tiene un módulo de inventario, con ficha por equipo, y su lista de gastos trae las compras con tarjeta. La lista no filtra por cuenta y muchos gastos llegan sin categoría: ayuda a armar Asset Purchases, no la reemplaza sola ([modelo automatizado](modelo-automatizado.md)). — Explícito (lectura)

## Cómo se hace hoy

1. El asistente de Daniel refresca la pestaña `Asset Purchases` con las compras de equipo del libro de gastos.
2. Por cada cargo de Amazon, Daniel entra a la cuenta, ubica el pedido y baja la factura.
3. El número de orden se pega en el libro y una automatización detalla los artículos. Si el pedido es para dos oficinas, Daniel lo parte.
4. Otra herramienta de asistente escribe en el inventario una fila por unidad.
5. Daniel corrige a mano la subcategoría, el estado y la ubicación.
6. Comprueba que no quede ninguna compra sin registrar y pide el serial si hay garantías mezcladas.
7. La herramienta arma el PDF y Daniel lo envía al Gerente. El medio, Por confirmar.

## Qué falta y de quién

| De quién | Qué | Código |
|---|---|---|
| Daniel | Validar el modelo | PM-3.1 |
| Daniel | Compartir la skill de compras, la automatización de Amazon y las instrucciones del reporte | PM-3.2 |
| Daniel | Definir las marcas «en inventario», los paquetes y las compras personales | PM-3.3 |
| Daniel | Una copia vigente con el número de orden como llave; que Colombia registre sus compras | PM-3.4, PM-3.5 |
| Equipo de TI | Si el ERP pedirá activo, serial y garantía en cada compra; cuál manda, su inventario o el Excel; y un listado completo de equipos | TI-3.1, TI-3.2, P-60 |
| Equipo de TI | Si Amazon Business permite exportar pedidos y facturas | TI-3.3 |
| Gerente | Si el formato le sirve y cada cuánto lo quiere | G-3.1 |

## Qué encontró la investigación

Es insumo, no decisión. Recomendación preliminar: automatizar una parte.

- **Cambia el rumbo:** Amazon Business une cada cargo con su orden y su factura por un reporte o una API, sin abrir pedido por pedido. Falta comprobarlo en la cuenta de la empresa (TI-3.3). — Explícito que existe
- Sus términos prohíben los robots, así que no se recomienda automatizar el navegador. — Explícito los términos; la recomendación, Inferido
- El serial conviene tomarlo al recibir el equipo o de la herramienta que administra los dispositivos. — Inferido
- Una sola hoja compartida, con una clave por unidad, reemplazaría las copias con fecha. — Inferido
- **Lectura de prueba del 2026-12-30:** la lectura de gastos del ERP filtrada por cuentas de equipo (5130–5260, 6223) reemplaza parcialmente la foto que hoy arma la skill. Los catálogos de subcategoría y ubicación sirven de referencia. La búsqueda de ítems verifica si un equipo ya existe. — Explícito (lectura)

## Qué hay construido

Todavía nada: ni código ni prueba. Lo que funciona hoy son las herramientas de Daniel, que todavía no se han revisado.

## Siguiente paso

Recorrer con Daniel de 3 a 5 compras reales, una de ellas excepcional, y registrar su validación. A la vez, decidir con TI cuál manda, el inventario del ERP o el Excel (TI-3.2): de eso depende qué se construye.

## Dónde está todo

| Qué | Dónde |
|---|---|
| Expediente | [T1, entendimiento](1-entendimiento.md) |
| Modelo | [T1, modelo](2-modelo.md) |
| Cómo quedaría automatizado, propuesto | [Modelo automatizado](modelo-automatizado.md) |
| Diseño | No existe todavía |
| Pedidos | [Qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22) |
| Investigación | [Proceso 3](../../../investigacion/automatizacion-por-proceso/proceso-3.md) |
| Contradicciones por decidir | [Alineación por proceso](../../04-automatizacion/alineacion-por-proceso.md) |
| Dificultad y autonomía | [Aplicabilidad por proceso](../../04-automatizacion/aplicabilidad-por-proceso.md) |
| Lienzo, fichas y capturas (solo local) | `asistentes/procesos/3-inventario/` |
