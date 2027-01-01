---
tipo: indice
estado: borrador
fecha: 2026-12-31
vigencia: vigente
---

# Documentación

La fuente principal del proyecto. Se entra por el **[inicio](00-inicio.md)**.

## Por dónde empezar

1. [Inicio](00-inicio.md) — dónde estamos y los seis procesos.
2. [Qué tenemos hoy](00-que-tenemos-hoy.md) — qué existe, qué funciona, qué es prototipo y qué falta, en una página.
3. [Metodología](00-metodologia.md) — cómo se trabaja: fases por tarea, los cuatro modelos y la validación.
4. Las notas de proceso, una por reporte, empezando por [recibos pendientes](procesos/1-recibos-pendientes/README.md).
5. La [bitácora](00-bitacora.md) para ver qué se decidió y cuándo (lo último, al final); las [decisiones](00-decisiones.md) juntan las vigentes y las abiertas.

## Cómo está organizado

Cuatro partes, con niveles de madurez distintos:

| Carpeta | Qué es | Madurez |
|---|---|---|
| [`docs/`](README.md) | La documentación: el entendimiento, los modelos, las decisiones y la bitácora. Es la fuente principal del proyecto. | Vigente |
| [`investigacion/`](../investigacion/README.md) | Material de trabajo que sostiene el modelado: opciones técnicas, plataformas y fuentes. Es insumo, no decisiones. | De apoyo |
| [`agente/`](../agente/README.md) | Todo lo del agente: por dónde se llama, sus herramientas, el servicio, las conexiones y las pruebas. | En prueba |
| [`laboratorio/`](../laboratorio/README.md) | Pruebas de concepto con datos ficticios, para ver si algo es viable. No son implementaciones aprobadas. | Respaldo |

Lo confidencial (transcripciones, extractos) queda fuera del repositorio: no se versiona y se cita por fecha.

## El estado, en claro

- Los seis procesos están en la primera fase (entender), con el modelo en borrador. **Ninguno está validado todavía** por el Project Manager.
- El agente funciona en un equipo del proyecto, en `agente/`. Los reportes se prueban todavía con datos ficticios. El detalle está en [Qué tenemos hoy](00-que-tenemos-hoy.md).
- El acceso se probó con cuentas reales: ocho de las diez de Adobe entran y descargan las facturas, y se leyó una de LifeMiles ([orquestación](05-orquestacion/README.md)).
- El uso de los gastos reales depende de la autorización de la Gerencia.

## Qué está probado

El agente trae un conjunto amplio de pruebas automáticas —sobre las reglas, el servicio y el comportamiento del asistente—, siempre con datos ficticios y sin red. Son la evidencia de que las piezas funcionan como se describe. Las reglas de cada proceso, en cambio, son una propuesta: las valida el Project Manager, no las pruebas.

## Convenciones para leer

- Cada documento dice su **vigencia**: vigente (se usa hoy), respaldo (en pausa) o histórico (registro).
- Cada afirmación lleva una etiqueta: **Explícito**, **Inferido** o **Por confirmar**.
- Las cifras de la empresa son confidenciales: no aparecen en la documentación; los ejemplos usan datos inventados.
- Fechas en formato `AAAA-MM-DD`.

## Mapa de `docs/`

- `00-*` — entrada y método: [inicio](00-inicio.md), [qué tenemos hoy](00-que-tenemos-hoy.md), [decisiones](00-decisiones.md), [metodología](00-metodologia.md), [bitácora](00-bitacora.md).
- [`01-contexto/`](01-contexto/preguntas-abiertas.md) — reunión de arranque, actores, glosario y preguntas abiertas.
- [`02-entendimiento/`](02-entendimiento/inventario-de-tareas.md) — inventario de tareas, mapa de procesos, requisitos por reporte, notas de sesiones y una ficha por cuenta.
- [`03-restricciones-y-riesgos/`](03-restricciones-y-riesgos/restricciones-y-criterios.md) — restricciones, criterios y riesgos.
- [`04-automatizacion/`](04-automatizacion/alineacion-por-proceso.md) — alineación, aplicabilidad, conceptos, criterios de viabilidad y la [plataforma de datos](04-automatizacion/plataforma-de-datos/README.md) propuesta.
- [`05-orquestacion/`](05-orquestacion/README.md) — cómo se coordina y se opera el agente, y sus [habilidades](05-orquestacion/habilidades/README.md).
- `procesos/` — una carpeta por proceso, con su expediente (entendimiento, modelo y lo que siga).
- [`archivo/`](archivo/README.md) — notas de respaldo: propuesta agéntica, prueba de concepto y propuesta final.
- [`plantillas/`](plantillas/) — plantillas de nota de cuenta, de agente, de revisión de viabilidad y de modelo.
