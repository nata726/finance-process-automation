---
tipo: proceso
proceso: "6"
reporte: Análisis de caja semanal
tareas:
  - T2
fase: "1. Entendimiento"
estado: Modelo en borrador en la carpeta local, sin validar
espera_a: Daniel, el Gerente y Tecnología
siguiente: Daniel comparte el informe de una semana, por canal privado
fecha: 2026-12-23
vigencia: vigente
---

# Proceso 6 · Análisis de caja semanal

**La pregunta del Gerente:** no está en su correo de los cinco reportes. Daniel contó el 2026-12-21 que el Gerente lo pidió aparte, sin una pregunta escrita que se haya visto. De qué mensaje salió: Por confirmar.

## En dos minutos

- Muestra la caja semana a semana, con proyección hasta marzo. — Explícito
- Sirve para decidir si se usa la línea de crédito o se presionan cobros. — Explícito
- El cálculo ya va con fórmulas. A mano quedan los criterios, la copia del resumen y las notas del análisis. — Explícito
- Depende de que la categorización esté al día. Va al final del orden porque se pidió aparte. — Explícito

## Cómo se hace hoy

Según la sesión del 2026-12-21 y la guía de Daniel. No se ha visto una semana completa. — Explícito, salvo lo marcado

1. Antes, en otra tarea, los movimientos del banco y de la tarjeta se categorizan y se copian al libro maestro.
2. La pestaña de caja calcula cada semana: lo real sale de esos movimientos y lo futuro, del presupuesto.
3. Daniel escribe los criterios: supuestos de cobro, fechas de pago de los clientes y decisiones manuales.
4. Lee el cierre de cada semana, del mes y de los meses siguientes.
5. Si una semana cerraría en negativo, anota el uso de la línea de crédito. Si no, sigue. La salida «no»: Inferido.
6. Copia el resumen a otro libro, el informe de caja.
7. Escribe las notas: posición de caja, cuentas por cobrar y, si hace falta, meta de cobro. Quién las redacta: Por confirmar.
8. Imprime el informe para el Gerente, que solo ve ese resumen. Se repite cada semana.

## Qué falta y de quién

Los códigos PM-6.x, TI-6.x y G-6.x solo están en la carpeta local; todavía no están en `docs/`.

| De quién | Qué falta | Código |
|---|---|---|
| Daniel | Validar el modelo | PM-6.1 |
| Daniel | Un informe de una semana, por canal privado y fuera del repositorio | PM-6.2 |
| Daniel | Qué escribe cada semana, en qué orden carga los datos y la regla de enero a marzo | PM-6.4, PM-6.6 |
| Daniel | Si lo sigue entregando los martes y por qué canal; qué parte quiere dejar de hacer a mano | PM-6.7, PM-6.8 |
| Daniel | Cuándo copia los datos al libro maestro y qué comprueba después | P-38 |
| Tecnología | Si el módulo de gastos puede entregar los movimientos ya categorizados | TI-6.1 |
| Gerente | Qué decide con el informe, qué día lo quiere y quién llama a los clientes | G-6.1, G-6.2 |

## Qué encontró la investigación

No hay investigación propia de este proceso. Lo que hay es una valoración interna, en [aplicabilidad por proceso](../04-propuesta-agentica/aplicabilidad-por-proceso.md); es propuesta, no decisión.

- Se podría preparar el resumen y comprobar los controles. — Inferido
- Los supuestos de cobro y las notas del análisis siguen siendo de Daniel. — Explícito

## Qué hay construido

Nada. Tampoco hay expediente en `docs/tareas/` todavía. El PR #24, sin integrar, comprueba saldos de extractos: no es este análisis.

## Siguiente paso

Daniel comparte el informe de una semana. Después recorre de 3 a 5 casos reales, uno de ellos excepcional, y valida el modelo.

## Dónde está todo

| Qué | Dónde |
|---|---|
| Qué se pide a cada uno | [Qué necesitamos de cada reporte](../02-entendimiento/requisitos-por-reporte.md), apartado 6 |
| Ficha de la tarea T2 | [Inventario de tareas](../02-entendimiento/inventario-de-tareas.md) |
| Dónde encaja (PR-04) | [Mapa de procesos](../02-entendimiento/mapa-de-procesos.md) |
| Dependencias y lo que decide Natalia | [Alineación por proceso](../04-propuesta-agentica/alineacion-por-proceso.md) |
| Preguntas P-xx | [Preguntas abiertas](../01-contexto/preguntas-abiertas.md) |
| La sesión | [Sesión del 2026-12-21](../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md), apartado R6 |
| Modelo en borrador y originales (local, no se versiona) | `asistentes/procesos/6-analisis-de-caja/` |
