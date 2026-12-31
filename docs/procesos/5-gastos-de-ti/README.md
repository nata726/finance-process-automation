---
tipo: proceso
proceso: "5"
reporte: Gastos de TI
tareas:
  - T18
fase: "1. Entendimiento"
estado: Modelo v2 en borrador, con expediente; sin validar
espera_a: el Gerente, Daniel y Tecnología
siguiente: el Gerente define qué entra, el periodo y el formato
fecha: 2026-12-29
vigencia: vigente
---

# Proceso 5 · Gastos de TI

**La pregunta del Gerente:** «IT Expenses?». El correo no dice alcance, periodo, formato ni frecuencia.

**Fase:** 1 · Entendimiento. Modelo en borrador, con expediente; sin validar. Espera a: el Gerente, Daniel y Tecnología.

## En dos minutos

- Reúne lo que se paga en nube, servicios de IA, licencias y suscripciones. El alcance «todo lo relacionado a IT» es la lectura del Project Manager; el correo solo dice «IT Expenses?». — Explícito
- El 2026-12-21 el reporte no estaba armado. Daniel mostró de dónde saldría y dijo que lo enviaría el 22. Si se envió: Por confirmar.
- La hoja de licencias tiene claves vigentes. Solo se debe compartir una copia sin esas columnas (P-58).

## Lo que pide el Project Manager

1. **La cifra completa en dólares, sin «K».** «No quiero ese K… Quiero [importe] dólares» (sesión del 21, 16:51). — Explícito
2. **Prioritario: el consumo identificable por agente.** Por cada API key, qué agente es, qué hace y de qué área es, sin renombrar la llave, como se hizo con los servicios de AWS (16:55–16:56). Ya se lo había pedido al desarrollador de los tableros. — Explícito. La prioridad la marca Natalia.

3. **Las suscripciones en un solo lugar.** Verlas en el ERP con su detalle por departamento, y que el sistema avise si aparece una nueva y pida quién la usa ([sesión del 30](../../02-entendimiento/sesiones/2026-12-30-suscripciones-y-quickbooks.md) [11:00–12:32]). — Explícito. El listado está pendiente (P-78).

## Cómo se hace hoy

Solo lo que Daniel dijo o mostró el 2026-12-21 (modelo v2). Lo inferido quedó como pregunta en el [expediente](1-entendimiento.md). — Explícito

1. Abre Dashboards › Inflight › «AWS costs» y cambia el periodo de «Last 3 months» (UTC) al mes.
2. Lee «Costo AWS del periodo», que el tablero abrevia con «K».
3. Lee «Costo por categoría» (Desarrollo, Almacenamiento, Soporte y Otros) y el detalle por servicio. Transfer Family, CloudWatch y Lightsail siguen en «Otros».
4. Abre el tablero de costos de la API de modelos y lee «Gasto por automatización»: el gasto del mes por API key, con su nombre técnico.
5. Abre «EDITION LOGINS» › «IMAGE EDITING AND LICENCES»: las cuentas de Adobe y a quién están asignadas.
6. En la pestaña D&S del libro maestro, que suma la cuenta 6140 por proveedor y mes, arrastra las fórmulas y agrega lo que falta en la Master List.
7. Dijo que desglosaría por departamento y enviaría «el reporte de IT» al Gerente.

## Qué falta y de quién

Los códigos completos están en [Qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#5-gastos-de-ti-2026-12-23).

| De quién | Qué falta | Código |
|---|---|---|
| Equipo de TI | **Prioritario:** qué agente es cada API key, qué hace y su área, sin renombrarla | TI-5.1 |
| Equipo de TI | La cifra en dólares sin «K»; el grupo de los servicios de «Otros»; quién se hace cargo de los tableros; los tableros dentro del módulo de Expenses | TI-5.2 a TI-5.5, P-53 |
| Daniel | Validar el modelo; centavos; departamentos; suscripciones que faltan; periodo | PM-5.1 a PM-5.5 |
| Gerente | El alcance y si el «contrato con IT» entra en el reporte | G-5.1, G-5.2 |

## Qué encontró la investigación

No hay investigación propia de este proceso. La [investigación transversal](../../../investigacion/automatizacion-por-proceso/transversal.md) solo lista fuentes posibles, en su apartado (e). Es insumo, no decisión.

- Las nubes principales ofrecen exportaciones de costos y roles de lectura. — Explícito
- Al menos dos proveedores de modelos tienen una API de uso y costo, con una clave de administración aparte. — Por confirmar

## Qué hay construido

Nada de nuestro lado. Los dos tableros de costos y la pestaña D&S ya existen y son del equipo de TI y del Project Manager. Expediente: [T18](1-entendimiento.md).

## Siguiente paso

Acordar con el Gerente qué quiere ver y pedir a Daniel el reporte que iba a enviar el 22. Después, Daniel recorre de 3 a 5 casos reales, uno de ellos excepcional, y valida el modelo.

## Dónde está todo

| Qué | Dónde |
|---|---|
| Qué se pide a cada uno | [Qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md), apartado 5 |
| Ficha de la tarea T18 | [Inventario de tareas](../../02-entendimiento/inventario-de-tareas.md) |
| Dificultad y qué se automatizaría | [Aplicabilidad por proceso](../../04-automatizacion/aplicabilidad-por-proceso.md) |
| Lo que decide Natalia | [Alineación por proceso](../../04-automatizacion/alineacion-por-proceso.md) |
| Preguntas P-xx | [Preguntas abiertas](../../01-contexto/preguntas-abiertas.md) |
| La sesión | [Sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md), apartado R5 |
| Modelo en borrador y originales (local, no se versiona) | `asistentes/procesos/5-gastos-de-ti/` |
