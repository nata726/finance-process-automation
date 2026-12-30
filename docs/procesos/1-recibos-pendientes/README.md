---
tipo: proceso
proceso: "1"
reporte: Recibos pendientes por titular
tareas:
  - T10
  - T7
fase: "1. Entendimiento"
estado: Modelo en borrador, sin validar
espera_a: Daniel
siguiente: Recorrer de 3 a 5 casos reales con Daniel
fecha: 2026-12-29
vigencia: vigente
---

# Proceso 1 · Recibos pendientes por titular

**La pregunta del Gerente:** «How many receipts pending by cardholder as of today». Cuántos recibos faltan, por titular de tarjeta, a hoy.

**Fase:** 1 · Entendimiento. Modelo en borrador, sin validar. Espera a: Daniel.

## En dos minutos

- El reporte ya lo arma el asistente de Daniel en cada corrida. Lo lento es revisar a mano los importes en naranja. — Explícito
- El módulo de gastos da por faltantes recibos que sí están subidos. — Explícito
- El reporte cuenta solo lo rosado del libro. Un naranja sin resolver no le llegaría al Gerente. — Por confirmar
- Nada está validado por Daniel, y Tecnología podría entregar el reporte directo desde el ERP.
- **Novedad (2026-12-30):** el ERP ya tiene una lectura de gastos para Finanzas, en desarrollo. Cubre casi todo lo que pide este reporte; es viable con condiciones. La lectura de prueba confirmó que el estado de conciliación, el titular y las razones de no emparejamiento ya vienen calculados ([revisión de viabilidad](../../04-automatizacion/viabilidad/2026-12-30-lectura-de-gastos-del-erp.md)). — Explícito (código y lectura)

## Cómo se hace hoy

1. Antes, en otra tarea, el asistente de Daniel trae al libro los cargos del banco y los categoriza.
2. Daniel exporta en CSV los gastos del módulo, los deja en la carpeta de trabajo y cierra los Excel.
3. Pide la conciliación. El asistente cruza el CSV con el libro y, si un PO no coincide, pregunta.
4. En la misma corrida, el asistente pinta los importes, lista lo que es para el equipo de TI y arma el reporte del día. Rosado es sin recibo; verde, recibo que ya llegó; naranja, revisar con TI.
5. Daniel busca cada naranja en el módulo: el recibo por un lado, el cargo por otro.
6. Si son el mismo gasto, devuelve la celda a verde y avisa a TI.
7. Si algo cambió, el asistente actualiza el reporte y conserva las notas de Daniel. — Por confirmar
8. Daniel envía el reporte al Gerente. El medio, Por confirmar.

## Qué falta y de quién

| De quién | Qué | Código |
|---|---|---|
| Daniel | Validar el modelo | PM-1.1 |
| Daniel | Compartir la tarea de conciliación y sus reglas; escribir qué significa cada color | PM-1.2, PM-1.3 |
| Daniel | Libro y reportes en una unidad compartida | PM-1.4 |
| Equipo de TI | Exportación de solo lectura con el PO real, y el reporte por titular desde el ERP | TI-1.1, TI-1.2 |
| Equipo de TI | Corregir el emparejamiento y atender la lista «For IT» | TI-1.3, TI-1.4 |
| Gerente | Frecuencia, medio, columnas y meses | G-1.1 |

## Qué encontró la investigación

Es insumo, no decisión. Recomendación preliminar: automatizar una parte.

- **Cambia el rumbo:** el arreglo de fondo está en cómo empareja el ERP. Conviene comparar la fecha del recibo, no la de subida, y normalizar el nombre del comercio. — Inferido
- El programa propondría una pareja con su evidencia para cada naranja; Daniel confirma. — Inferido
- El reporte puede salir directo del ERP si expone titular, tarjeta, fechas, importe, comercio y estado del recibo. — Por confirmar
- Entrar a portales con segundo factor necesita a una persona. — Inferido
- **Lectura de prueba del 2026-12-30:** el estado de conciliación ya viene calculado (faltante, emparejado, por revisar, discrepancia). Las razones de no emparejamiento explican cada caso. El titular viene con nombre y tarjeta. El campo de usuario del titular no siempre está. — Explícito (lectura)

## Qué hay construido

- Un recuento por titular y por mes, y un cruce de cargos con facturas, en el laboratorio y con **datos ficticios**. Está en `laboratorio/finanzas/`. Falta probarlo con la exportación real.
- **No mide lo mismo que Daniel.** El código cuenta lo que dice el módulo; Daniel cuenta lo rosado del libro. No se espera que cuadren: cada diferencia hay que explicarla.
- Es un puente. Si el ERP entrega pronto su reporte, no pasa del laboratorio.
- **Con la lectura directa del ERP** el recuento, los controles y el libro no cambian: solo cambia de dónde llegan los gastos. La lectura de prueba confirmó el formato; el lector no se adapta hasta que el equipo de TI confirme el permiso de solo lectura para un acceso de servicio y las compañías cubiertas ([revisión de viabilidad](../../04-automatizacion/viabilidad/2026-12-30-lectura-de-gastos-del-erp.md)).

## Siguiente paso

Recorrer con Daniel de 3 a 5 casos reales, uno de ellos excepcional, y registrar su validación. A la vez, pedir a TI lo que falta para usar la lectura de gastos del ERP: la dirección, un permiso de solo lectura y las compañías cubiertas ([P-73](../../01-contexto/preguntas-abiertas.md), [P-74](../../01-contexto/preguntas-abiertas.md)).

## Dónde está todo

| Qué | Dónde |
|---|---|
| Expediente | [T10, entendimiento](1-entendimiento.md) |
| Próxima sesión con Daniel | [Guía para hacerlo a mano](guia-sesion-a-mano.md) |
| Modelo (tablas A–G, integraciones, trazabilidad, línea base) | [T10, modelo](2-modelo.md) |
| Diseño, sin aprobar | [T10, requisitos y diseño](3-requisitos-y-diseno.md) |
| Cómo quedaría automatizado, propuesto | [Modelo automatizado](modelo-automatizado.md) |
| De dónde sale cada campo, dónde se guarda y cómo llega a Power Query | [Datos y recorrido](datos-y-recorrido.md) |
| Pedidos | [Qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22) |
| Investigación | [Proceso 1](../../../investigacion/automatizacion-por-proceso/proceso-1.md) |
| Contradicciones por decidir | [Alineación por proceso](../../04-automatizacion/alineacion-por-proceso.md) |
| Dificultad y autonomía | [Aplicabilidad por proceso](../../04-automatizacion/aplicabilidad-por-proceso.md) |
| Lienzo, fichas y capturas (solo local) | `asistentes/procesos/1-recibos-pendientes/` |
