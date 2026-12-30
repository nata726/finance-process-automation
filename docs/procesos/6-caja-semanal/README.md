---
tipo: proceso
proceso: "6"
reporte: Análisis de caja semanal
tareas:
  - T2
fase: "1. Entendimiento"
estado: Modelo v2 en borrador, con expediente; sin validar
espera_a: Daniel, el Gerente y Tecnología
siguiente: Daniel comparte el informe de una semana, por canal privado
fecha: 2026-12-29
vigencia: vigente
---

# Proceso 6 · Análisis de caja semanal

**La pregunta del Gerente:** no está en su correo de los cinco reportes. La pidió en la [reunión de arranque](../../01-contexto/2026-12-09-reunion-arranque.md) del 9: un reporte de cash flow «cada semana, el martes» [R 01:01:00], «hasta marzo» [R 54:50]. — Explícito

**Fase:** 1 · Entendimiento. Modelo en borrador, con expediente; sin validar. Espera a: Daniel, el Gerente y Tecnología.

## En dos minutos

- Muestra la caja semana a semana, con proyección hasta marzo. — Explícito
- Sirve para decidir si se usa la línea de crédito o se presionan cobros. — Explícito
- El cálculo ya va con fórmulas. A mano quedan los criterios, la copia del resumen y las notas del análisis. — Explícito
- Depende de que la categorización esté al día. Va al final del orden porque se pidió aparte. — Explícito

## La proyección, en palabras de Daniel

- La pestaña toma «las "assumptions", los criterios que nosotros le pongamos y hace una proyección ya del "forecast", del "budget"» (sesión del 21, 17:00). — Explícito
- El budget lo armaron el Gerente y Daniel en P&L Dashboard, «mes a mes, desde mayo», «categoría por categoría». Lo proyectado es «lo que dijimos que posiblemente nos íbamos a gastar», y al lado va lo real (17:02–17:06). — Explícito
- Para enero a marzo de 2027, «un cálculo por las categorías del promedio». En pantalla se repite el valor de diciembre: Por confirmar.
- Debe quedar un mínimo de caja mensual, en dólares (17:06). — Explícito

## Cómo se hace hoy

Solo lo que Daniel dijo o mostró el 2026-12-21 (modelo v2). — Explícito

1. Antes, las pestañas `ChK - Bank Transactions` y `CC - Bank T`, ya categorizadas, se pegan en el libro maestro.
2. Teclea los criterios («lo que asumo que pueda pasar») y la fecha de pago proyectada por cliente.
3. `Weekly Cash Analysis v3` recalcula semana a semana lo real frente al forecast y el budget, hasta marzo de 2027.
4. Mira si habrá «caja suficiente para responder a los gastos». Si no, escribe el giro de la credit line.
5. Copia el «summary» y lo pega en el informe «Inflight dec 26 - march 27 cashflow».
6. Escribe las NOTES: posición de caja, cuentas por cobrar y meta de cobro.
7. Imprime el reporte y lo manda al Gerente, que ve solo el resumen. Se repite cada semana.

## Qué falta y de quién

Los códigos completos están en [Qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#6-análisis-de-caja-semanal-2026-12-23), y lo que se necesita para la proyección, con su reunión y minuto, en el [expediente](1-entendimiento.md).

| De quién | Qué falta | Código |
|---|---|---|
| Daniel | Validar el modelo; la regla de enero a marzo; la lógica por escrito; qué teclea; el mínimo de caja; cómo guarda el informe; el business plan | PM-6.1 a PM-6.7 |
| Equipo de TI | Exportar ChK y CC ya categorizadas; conectar el libro con la base de finanzas | TI-6.1, TI-6.2 |
| Gerente | Confirmar el martes y el horizonte; qué espera de «con un clic»; quién decide la credit line y los cobros | G-6.1 a G-6.3 |

## Qué encontró la investigación

No hay investigación propia de este proceso. Lo que hay es una valoración interna, en [aplicabilidad por proceso](../../04-automatizacion/aplicabilidad-por-proceso.md); es propuesta, no decisión.

- Se podría preparar el resumen y comprobar los controles. — Inferido
- Los supuestos de cobro y las notas del análisis siguen siendo de Daniel. — Explícito

## Qué hay construido

Nada de nuestro lado. La pestaña de caja ya existe con fórmulas, en el libro del Project Manager. Expediente: [T2](1-entendimiento.md). El laboratorio de Finanzas comprueba saldos de extractos: no es este análisis.

## Siguiente paso

Daniel comparte el informe de una semana. Después recorre de 3 a 5 casos reales, uno de ellos excepcional, y valida el modelo.

## Dónde está todo

| Qué | Dónde |
|---|---|
| Qué se pide a cada uno | [Qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md), apartado 6 |
| Ficha de la tarea T2 | [Inventario de tareas](../../02-entendimiento/inventario-de-tareas.md) |
| Dónde encaja (PR-04) | [Mapa de procesos](../../02-entendimiento/mapa-de-procesos.md) |
| Dependencias y lo que decide Natalia | [Alineación por proceso](../../04-automatizacion/alineacion-por-proceso.md) |
| Preguntas P-xx | [Preguntas abiertas](../../01-contexto/preguntas-abiertas.md) |
| La sesión | [Sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md), apartado R6 |
| Modelo en borrador y originales (local, no se versiona) | `asistentes/procesos/6-analisis-de-caja/` |
