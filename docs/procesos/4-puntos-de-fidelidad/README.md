---
tipo: proceso
proceso: "4"
reporte: Puntos de fidelidad
tareas:
  - T6
fase: "1. Entendimiento"
estado: Modelo en borrador, sin validar
espera_a: Daniel, Tecnología y el Gerente
siguiente: Daniel recorre de 3 a 5 casos reales y valida
fecha: 2026-12-29
vigencia: vigente
---

# Proceso 4 · Puntos de fidelidad

**La pregunta del Gerente:** «Loyalty points report?». Falta saber si quiere una confirmación vuelo por vuelo o un informe de saldos por programa (G-4.1).

**Fase:** 1 · Entendimiento. Modelo en borrador, sin validar. Espera a: Daniel, Tecnología y el Gerente.

## En dos minutos

- Comprueba si los viajes pagados por la empresa sumaron puntos en la cuenta de empresa de la aerolínea. — Explícito
- El reporte sería una pestaña del libro de categorización, impresa. El 2026-12-21 no estaba terminada ni enviada. — Explícito
- El captcha necesitó a una persona. El código de segundo factor llega por correo, y Tecnología debe decir si un asistente puede usarlo (TI-4.1). — Explícito
- Nada está validado por Daniel. La frecuencia está por confirmar.
- **Novedad (2026-12-30):** la lectura de gastos del ERP sirve de lista de entrada: los cargos de viaje para armar Loyalty Programs. No filtra por categoría y muchos gastos llegan sin ella, así que una parte queda por revisar. Es el único aporte del ERP a este proceso; todo lo demás depende del sitio de la aerolínea. — Explícito (lectura)

## Cómo se hace hoy

Según la sesión del 2026-12-21. — Explícito, salvo lo marcado

1. Antes, en otra tarea, los cargos de las tarjetas quedan categorizados en el libro.
2. Un asistente reúne vuelos, hoteles y alquileres de auto en la pestaña `Loyalty Programs`. Cuál de sus asistentes lo hace: Inferido.
3. Daniel descarta lo personal, los hoteles, las otras aerolíneas y lo comprado por agencia en línea. El criterio no está escrito.
4. El asistente del navegador busca los tiquetes que quedan en el correo y abre el sitio de la aerolínea.
5. Daniel pone la clave y resuelve el captcha.
6. El asistente toma el código del correo, entra y busca cada tiquete en la cuenta de empresa. Que esa vez lo leyera el asistente: Por confirmar.
7. Daniel anota el resultado a mano. Ese día solo escribió «No».
8. Al terminar todas las filas, imprimiría la pestaña para el Gerente.

## Qué falta y de quién

| De quién | Qué falta | Código |
|---|---|---|
| Daniel | Validar el modelo | PM-4.1 |
| Daniel | Cómo se arma la pestaña, el criterio para elegir tiquetes y qué significan «Exp» y los colores | PM-4.2, PM-4.3 |
| Daniel | Programa y número de socio de cada viaje; autorización del titular de la cuenta | PM-4.4, PM-4.5 |
| Tecnología | Si un asistente puede usar el segundo factor; si hay bloqueo a servidores o una vía oficial | TI-4.1, TI-4.2 |
| Tecnología y Daniel | En qué equipo corre lo que entra con usuario y clave | P-61 |
| Gerente | Vuelo por vuelo o saldos; si quiere un plan para recuperar millas | G-4.1, G-4.2 |

El texto de cada pedido está en [Qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md).

## Qué encontró la investigación

Es insumo, no decisión. Revisó programas de ejemplo, no el de la empresa.

- El número de empresa debe ir en la reserva, casi siempre antes del vuelo. Un control posterior puede llegar tarde. — Explícito
- Varias aerolíneas prohíben robots y asistentes sin permiso escrito. — Explícito
- No se encontró una API pública para leer la actividad de una cuenta de empresa. — Inferido
- Recomienda que la persona entre y descargue el reporte del portal una vez por periodo, y que el programa compare. También, revisar cada reserva antes del vuelo. — Inferido
- **Lectura de prueba del 2026-12-30:** la lectura de gastos del ERP aporta los cargos de viaje para Loyalty Programs (paso 1). Dice quién pagó, no quién voló. Es un insumo menor: el cuello de botella sigue siendo el sitio de la aerolínea (captcha, 2FA, cuenta de empresa). — Explícito (lectura)

## Qué hay construido

- Un comprobador de laboratorio. La persona entra y el programa compara. Usa datos ficticios y no está en operación.
- **Por decidir si se usa:** una prueba de entrada automática a otro programa, hecha con una cuenta personal. Choca con la regla de no usar cuentas personales: es la contradicción 6 de la [alineación](../../04-automatizacion/alineacion-por-proceso.md), y la decide Natalia.

## Siguiente paso

Daniel recorre de 3 a 5 casos reales, uno de ellos excepcional, y valida el modelo. El trabajo va un proceso a la vez: este es el cuarto.

## Dónde está todo

| Qué | Dónde |
|---|---|
| Cómo se hace hoy, con sus fuentes | [Entendimiento de T6](1-entendimiento.md) |
| Modelo de proceso, datos, reglas y control | [Modelo de T6](2-modelo.md) |
| Cómo quedaría automatizado, propuesto | [Modelo automatizado](modelo-automatizado.md) |
| Investigación | [Proceso 4](../../../investigacion/automatizacion-por-proceso/proceso-4.md) |
| Qué se automatizaría y qué no | [Aplicabilidad por proceso](../../04-automatizacion/aplicabilidad-por-proceso.md) |
| Lo que decide Natalia | [Alineación por proceso](../../04-automatizacion/alineacion-por-proceso.md) |
| Preguntas P-xx | [Preguntas abiertas](../../01-contexto/preguntas-abiertas.md) |
| La sesión | [Sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md) |
| Originales y lienzo (local, no se versiona) | `asistentes/procesos/4-puntos-de-fidelidad/` |
