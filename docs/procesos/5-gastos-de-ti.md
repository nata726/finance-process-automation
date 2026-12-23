---
tipo: proceso
proceso: "5"
reporte: Gastos de TI
tareas:
  - T18
fase: "1. Entendimiento"
estado: Modelo en borrador en la carpeta local, sin validar
espera_a: el Gerente, Daniel y Tecnología
siguiente: el Gerente define qué entra, el periodo y el formato
fecha: 2026-12-23
vigencia: vigente
---

# Proceso 5 · Gastos de TI

**La pregunta del Gerente:** «IT Expenses?». El correo no dice alcance, periodo, formato ni frecuencia.

## En dos minutos

- Reúne lo que se paga en nube, servicios de IA, licencias y suscripciones. — Explícito
- El 2026-12-21 el reporte no estaba armado. Daniel mostró de dónde saldría y dijo que lo enviaría el 22. Si se envió: Por confirmar.
- Lo más difícil no es técnico: faltan el formato, la lista de departamentos y la regla de reparto. — Inferido
- La hoja de licencias tiene claves vigentes. Solo se debe compartir una copia sin esas columnas (P-58).

## Cómo se hace hoy

Los pasos 1 a 6 son lo que Daniel mostró el 2026-12-21; el 7 y el 8, lo que falta para cerrar el reporte. — Explícito

1. Abre el tablero de costos de la nube y pone el mes a mano.
2. Lee el total y el reparto en desarrollo, almacenamiento, soporte y otros. Varios servicios siguen sin grupo.
3. Abre el tablero de la API de modelos, pone el mismo mes y lee el gasto por llave. Daniel sabe a qué agente corresponde cada una.
4. Abre la hoja de licencias de edición y ve las cuentas y a quién están asignadas.
5. Abre la pestaña de suscripciones del libro maestro, que suma por proveedor y mes, y arrastra las fórmulas.
6. Agrega las suscripciones que faltan en la lista.
7. Falta: separar por departamento.
8. Falta: juntar las cuatro fuentes y enviar el reporte al Gerente.

## Qué falta y de quién

Los códigos PM-5.x, TI-5.x y G-5.x solo están en la carpeta local; todavía no están en `docs/`.

| De quién | Qué falta | Código |
|---|---|---|
| Gerente | Qué entra, periodo, formato y frecuencia; por departamento o por servicio | G-5.1 a G-5.3 |
| Daniel | Validar el modelo | PM-5.1 |
| Daniel | Lista de departamentos y regla de reparto | PM-5.2 |
| Daniel | Copia de la hoja de licencias sin claves | PM-5.4, P-58 |
| Daniel | Si se reporta el consumo de los tableros o lo cobrado en la tarjeta | PM-5.6 |
| Tecnología | Quién retoma los tableros y en qué va llevarlos al módulo de gastos | TI-5.1, P-53 |
| Tecnología | El grupo de cada servicio y el nombre de negocio de cada llave | TI-5.2, TI-5.3 |

## Qué encontró la investigación

No hay investigación propia de este proceso. La [investigación transversal](../../investigacion/automatizacion-por-proceso/transversal.md) solo lista fuentes posibles, en su apartado (e). Es insumo, no decisión.

- Las nubes principales ofrecen exportaciones de costos y roles de lectura. — Explícito
- Al menos dos proveedores de modelos tienen una API de uso y costo, con una clave de administración aparte. — Por confirmar

## Qué hay construido

Nada. Tampoco hay expediente en `docs/tareas/` todavía.

## Siguiente paso

Acordar con el Gerente qué quiere ver y pedir a Daniel el reporte que iba a enviar el 22. Después, Daniel recorre de 3 a 5 casos reales, uno de ellos excepcional, y valida el modelo.

## Dónde está todo

| Qué | Dónde |
|---|---|
| Qué se pide a cada uno | [Qué necesitamos de cada reporte](../02-entendimiento/requisitos-por-reporte.md), apartado 5 |
| Ficha de la tarea T18 | [Inventario de tareas](../02-entendimiento/inventario-de-tareas.md) |
| Dificultad y qué se automatizaría | [Aplicabilidad por proceso](../04-propuesta-agentica/aplicabilidad-por-proceso.md) |
| Lo que decide Natalia | [Alineación por proceso](../04-propuesta-agentica/alineacion-por-proceso.md) |
| Preguntas P-xx | [Preguntas abiertas](../01-contexto/preguntas-abiertas.md) |
| La sesión | [Sesión del 2026-12-21](../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md), apartado R5 |
| Modelo en borrador y originales (local, no se versiona) | `asistentes/procesos/5-gastos-de-ti/` |
