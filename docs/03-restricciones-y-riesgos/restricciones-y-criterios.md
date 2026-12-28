---
tipo: criterio
estado: borrador
vigencia: vigente
---

# Restricciones y criterios

**Estado:** borrador
**Fuente principal:** [reunión de arranque del 2026-12-09](../01-contexto/2026-12-09-reunion-arranque.md)

## Restricciones

Condiciones que cualquier solución tiene que cumplir. Se aplican a todas las tareas del [inventario](../02-entendimiento/inventario-de-tareas.md).

| ID | Restricción | Qué implica en la práctica | Fuente | Etiqueta |
|----|-------------|----------------------------|--------|----------|
| R1 | **Confidencialidad.** Las cifras de la empresa no se comparten ni dentro de ella; solo las personas de la reunión tienen acceso | Sin cifras en la documentación; ejemplos con datos sintéticos; definir qué datos pueden pasar por herramientas externas (P-03); accesos mínimos | [16:23]–[17:22] | Explícito |
| R2 | **Entregar primero.** La automatización no puede retrasar lo que Daniel tiene que entregar, y no se dedican semanas a algo que no es prioritario | El proceso manual sigue siendo el oficial hasta validar el producto; se prioriza antes de construir; tiempo máximo por fase | [01:03:39], [33:06] | Explícito |
| R3 | **Alcance local y soluciones rápidas.** Lo que pide una integración grande se evalúa con Fabián | En el diseño se compara siempre la opción sencilla con la integración; Fabián valida | [00:09], [01:04:14] | Explícito |
| R4 | **Una persona aprueba.** Hay que definir en cada tarea hasta dónde actúa el agente solo y dónde aprueba una persona | Cada tarea tiene un modelo de control; crear programas de fidelidad requiere aprobación; lo de Expedia se hace con una persona supervisando | [43:41], [45:22], [01:00:21] | Explícito |
| R5 | **Transferible al ERP.** Lo que se construya debería poder pasarse más adelante al ERP de Inflight | Preferir componentes que se conecten a la plataforma (por ejemplo, su MCP) antes que sistemas aislados; documentar las reglas fuera del código | [02:24], [01:00:40] | Explícito (la implicación es inferida) |
| R6 | **Orden de entidades.** Inflight LLC → entidades personales → Inflight Colombia → Inflight Dubái | Las soluciones que dependan de datos por entidad empiezan por Inflight LLC | [49:01]–[51:19] | Explícito |
| R7 | **Separar lo personal de lo de la empresa.** Los puntos y gastos personales de los socios no se mezclan con los de la empresa | Millas: primero solo el programa de Inflight LLC; los datos personales se tratan aparte | [48:08], [51:19] | Explícito |
| R8 | **No duplicar al equipo técnico.** | Antes de diseñar T4 o T5 se acuerda con Fabián qué parte cubre el módulo de gastos (P-04) | [43:41], [45:17] | Inferido |

## Criterios de priorización (propuesta)

Sirven para ordenar las tareas una vez medida la línea base. Se valoran como alto, medio o bajo y la decisión final la toma Miki.

| Criterio | Pregunta | Cómo se obtiene |
|----------|----------|-----------------|
| **Valor** | ¿Cuánto tiempo de Daniel se libera al mes? (frecuencia × tiempo por vez) | Línea base de la observación |
| **Urgencia** | ¿Es una entrega comprometida con Miki o con los socios? | Reunión, correos de tareas |
| **Riesgo** | ¿Qué pasa si falla? (dinero, datos, confianza) ¿Toca datos confidenciales o personales? | Modelo de datos y de control |
| **Dependencias** | ¿Necesita a otro equipo, accesos nuevos o integraciones externas? | Preguntas abiertas, Fabián |
| **Datos disponibles** | ¿Los datos existen y se puede acceder a ellos hoy? | Observación |
| **Reversibilidad** | ¿Se puede apagar y volver al proceso manual sin pérdidas? | Diseño |
| **Solapamiento** | ¿Lo va a cubrir el módulo de gastos? | Fabián (P-04) |
| **Tiempo de construcción** | ¿Días o semanas? | Diseño preliminar |

**Regla de partida:** primero lo que tiene valor alto, riesgo bajo, pocas dependencias y se construye en días. Una tarea de valor alto pero con dependencias fuertes se prepara (entendimiento y modelado) mientras se resuelven esas dependencias.

## Criterios de éxito (propuesta, a validar con Miki y Daniel)

1. Daniel entrega lo mismo, a tiempo o antes, dedicando menos tiempo propio que en la línea base.
2. Los resultados del producto coinciden con los del proceso manual en la validación en paralelo, o las diferencias están explicadas y aceptadas.
3. Ninguna cifra queda expuesta a personas no autorizadas.
4. Cada producto en operación tiene su ficha de producto: responsable, punto de aprobación, forma de apagarlo y métricas ([metodología](../00-metodologia.md)).
5. Natalia puede explicar cualquier resultado del producto siguiendo la cadena de trazabilidad.
