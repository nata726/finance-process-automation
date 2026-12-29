---
tipo: propuesta
estado: borrador — para que Natalia decida
fecha: 2026-12-29
vigencia: vigente
---

# Alineación por proceso: lo que existe, medido contra un mismo objetivo

> **Vigencia (2026-12-29).** Los PR #19 y #25 se cerraron sin integrar. Los PR #24 (código del laboratorio) y #26 (bóveda con los seis procesos y su investigación) están integrados en `dev`. Los PR #28 (README, prueba de Adobe y guía de recibos), #29 (carpeta por proceso) y #30 (Adobe) también están integrados. Las referencias a «PR #24» de abajo apuntan ahora a código que está en `dev`. Las contradicciones 1 (LangGraph es el coordinador) y 8 (primero el reporte de QuickBooks; el lote, después) quedaron resueltas el 2026-12-29. Las contradicciones 3, 4 y 6 siguen abiertas; las demás están resueltas por decisiones anteriores. Las [decisiones](../00-decisiones.md) juntan las vigentes y las abiertas.

**Estado:** borrador. Nada de lo que sigue está decidido. Natalia fija el objetivo y resuelve cada contradicción; los modelos los valida el Project Manager. **Fecha:** 2026-12-23.

Entre el 10 y el 22 de diciembre se escribieron propuestas, pruebas y código en momentos distintos, con prioridades distintas: primero T4 y luego T6, hasta el orden del correo del Gerente. Hoy conviven cuatro conductores, tres lugares donde correr y dos maneras de aprobar. Este documento junta en un mapa lo que existe, lo mide contra el paso a paso de los cuatro primeros procesos (sesión del 2026-12-21) y contra la investigación del 23, y deja anotado lo que hay que decidir.

**Fuentes:**
- el inventario de lo que existe en `dev` (incluido lo integrado de los PR #24 y #26), hecho el 2026-12-23 y actualizado el 2026-12-29;
- los expedientes [T10](../procesos/1-recibos-pendientes/1-entendimiento.md), [T17](../procesos/2-quickbooks-sin-categorizar/1-entendimiento.md), [T1](../procesos/3-inventario/1-entendimiento.md) y [T6](../procesos/4-puntos-de-fidelidad/1-entendimiento.md);
- la investigación de [automatización por proceso](../../investigacion/automatizacion-por-proceso/README.md).

El PR #24 ya está integrado en `dev` (2026-12-28). Lo que antes solo se nombraba ahora se puede consultar en el código.

## 1. El objetivo común (propuesta)

> Que el Gerente reciba a tiempo los reportes de su correo, con datos en los que pueda confiar, y que el Project Manager haga a mano solo lo que exige criterio. Nada se escribe en QuickBooks, el ERP ni los libros sin un lote aprobado por una persona. «No automatizar» y «automatizar una parte» son resultados válidos.

— Por confirmar (lo fija Natalia)

**Lo que se desprende del objetivo.** Son criterios de medida, no decisiones:

1. **Cada pieza responde a un paso del proceso de hoy.** Si no se puede señalar el paso del expediente que cambia, la pieza no está alineada.
2. **Leer antes que escribir.** Primero solo lectura; la escritura llega después, con un lote aprobado y registrado en el destino.
3. **La persona entra y el programa lee.** Donde hay captcha, segundo factor o términos de uso que lo prohíben, nadie automatiza la entrada.
4. **No duplicar al equipo de TI ni al asistente del Project Manager.** Si el ERP va a dar el reporte, no se construye otro; si su asistente ya hace un paso, se mejora ahí. Así lo piden el [criterio de viabilidad](criterios-de-viabilidad.md) y la fase 3 de la [metodología](../00-metodologia.md).
5. **El orden es el del correo:** recibos, QuickBooks, inventario, puntos y gastos de TI. La caja (T2) va después.

## 2. Mapa por proceso

Las columnas «Se mantiene», «Se ajusta», «Archivo» y «Decidir» son una propuesta. Nada se borra ni se reescribe sin que Natalia lo decida, y los cambios de fondo van en PR aparte.

### Proceso 1 · Recibos pendientes por titular (T10, T7)

| Pieza | Dónde | Qué paso cubre | Propuesta |
|---|---|---|---|
| Expediente T10, entendimiento y modelo | `dev` y esta rama | Todo el proceso de hoy | **Se mantiene,** ya con el paso a paso del 21 |
| Recuento por titular (incremento del laboratorio) | PR #24 (código) y PR #25 (diseño de T10) | Pasos 1 y 10: leer la exportación y contar | **Se mantiene como puente,** hasta que el ERP dé su reporte (TI-1.2) |
| Lector de la exportación, reporte por tarjeta, cruce de facturas | PR #24 | Pasos 1 a 3 | **Se ajusta.** El cruce usa importe exacto y fecha del documento; el 21 se vio que el problema es la fecha de subida y el nombre del comercio (D1) |
| Descarga de facturas de un proveedor con entrada automática | PR #24 | Recolección de recibos (antes del paso 1) | **Decidir.** Entra con código de verificación del correo (ver contradicción 6) |
| Piloto de facturas con Playwright | `dev`, laboratorio de facturas | Recolección | **Archivo de referencia** |

**Lo que dice la investigación (preliminar):** automatizar una parte. Las herramientas del mercado emparejan por la fecha del recibo, no la de subida, y normalizan el comercio. Cada naranja lo sigue decidiendo el Project Manager. — Inferido ([proceso 1](../../investigacion/automatizacion-por-proceso/proceso-1.md))

### Proceso 2 · Transacciones sin categorizar en QuickBooks (T17, relacionado con T4)

| Pieza | Dónde | Qué paso cubre | Propuesta |
|---|---|---|---|
| Expediente T17, entendimiento y modelo del proceso actual | esta rama | Todo el proceso de hoy | **Se mantiene** |
| Lote semanal que deja las categorías al día | T17, sección «Propuesta anterior»; PR #24 (sincronización de categorías) | Ninguno de los pasos del reporte: corrige gastos ya registrados | **Queda para después** (contradicción 8, 2026-12-29) |
| Conector de QuickBooks (versión ficticia) | PR #24 | Paso 1 | **Se ajusta:** la API no tiene permiso de solo lectura y no da la bandeja de pendientes |
| T4, categorización del banco en el libro | `dev`, [expediente T4](../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) y laboratorio | Es el paso «Antes» de los procesos 1, 3 y 4 | **Se mantiene,** como tarea que alimenta a las demás |

**Lo que dice la investigación (preliminar):** no hay API para la bandeja de pendientes. Lo que sí se puede leer es un indicador sustituto: lo ya registrado en las cuentas sin categorizar. El error 324 aparece cuando varias compañías comparten el acceso al banco. Automatizar una parte. — Explícito y Inferido ([proceso 2](../../investigacion/automatizacion-por-proceso/proceso-2.md))

### Proceso 3 · Inventario de activos (T1)

| Pieza | Dónde | Qué paso cubre | Propuesta |
|---|---|---|---|
| Expediente T1, entendimiento y modelo | esta rama (nuevo) | Todo el proceso de hoy | **Se mantiene** |
| Agente de informes, que incluye el inventario | `dev`, [agente de informes](../archivo/04-propuesta-agentica/agentes/agente-de-informes.md) | — | **Se ajusta** con el paso a paso: hoy no hay nada construido |

**Lo que dice la investigación (preliminar):** Amazon Business une cada cargo con su orden por un reporte o una API, sin navegador; sus términos prohíben los robots. El serial se toma al recibir el equipo o de la herramienta de gestión de dispositivos. Una sola hoja con una clave por unidad. Automatizar una parte. — Explícito e Inferido ([proceso 3](../../investigacion/automatizacion-por-proceso/proceso-3.md))

### Proceso 4 · Puntos de fidelidad (T6)

| Pieza | Dónde | Qué paso cubre | Propuesta |
|---|---|---|---|
| Expediente T6 | `dev` y esta rama | Todo el proceso de hoy | **Se mantiene,** ya con el paso a paso del 21 |
| Comprobador en que la persona entra y el programa compara | `dev` y PR #24 | Pasos 5 y 6 | **Se mantiene:** es el patrón que la investigación respalda |
| Entrada automática a un programa de millas con una cuenta personal y acceso guardado | PR #24 | Pasos 4 y 5 | **Decidir** (contradicción 6) |
| Código de verificación tomado del correo por un flujo | PR #24 | Paso 5 | **Decidir** (contradicción 6; TI-4.1) |
| Montaje en n8n de la ruta de millas | PR #24; nota sin commit | Pasos 1 a 6 | **Se ajusta** según lo que se decida en la contradicción 6 |

**Lo que dice la investigación (preliminar):**
- El número de empresa tiene que ir en la reserva antes del vuelo. Revisar después llega tarde.
- Los términos de varias aerolíneas prohíben los robots y saltar el captcha.
- No hay API pública de la actividad de la cuenta.
- Propone prevenir en lugar de controlar: revisar cada confirmación al reservar y, al cierre del periodo, que una persona descargue el reporte del portal.

— Explícito e Inferido ([proceso 4](../../investigacion/automatizacion-por-proceso/proceso-4.md))

### Proceso 5 · Gastos de TI (T18)

| Pieza | Dónde | Qué paso cubre | Propuesta |
|---|---|---|---|
| Expediente T18 | [T18](../procesos/5-gastos-de-ti/1-entendimiento.md) | Todo el proceso de hoy | **Se mantiene** |
| Tableros de costos de AWS y de la API de modelos, en Grafana | del equipo de TI | Pasos 1 a 4 del expediente | **Se ajusta:** cifra en dólares sin «K» (TI-5.2) y qué agente es cada API key (TI-5.1, prioritario) |
| Pestaña D&S del libro maestro | del Project Manager | Suscripciones por proveedor y mes | **Se mantiene,** como fuente de las suscripciones |

**Lo que dice la investigación:** solo listó de dónde salen los datos, sin recomendación: las exportaciones de costos de las nubes, las API de uso y costo de los proveedores de modelos y las licencias. — Explícito ([transversal](../../investigacion/automatizacion-por-proceso/transversal.md))

### Proceso 6 · Análisis de caja semanal (T2)

| Pieza | Dónde | Qué paso cubre | Propuesta |
|---|---|---|---|
| Expediente T2 | [T2](../procesos/6-caja-semanal/1-entendimiento.md) | Todo el proceso de hoy | **Se mantiene** |
| Pestaña `Weekly Cash Analysis v3` y su tarea escrita en la guía del Project Manager | libro maestro del Project Manager | Cálculo y proyección | **Se mantiene.** Lo que se puede automatizar es lo de alrededor: traer lo real ya categorizado (TI-6.1) y armar el informe |
| Comprobación de saldos de extractos | PR #24 | Ninguno: no es este análisis | **Archivo de referencia** |

### Respuesta del equipo de TI a los pedidos (2026-12-23)

El Líder técnico comentó en el grupo de Finanzas los pedidos al equipo de TI, y Natalia respondió el mismo día. El detalle está en la [bitácora](../00-bitacora.md), entrada «Comentarios del equipo de TI a los pedidos y respuesta de Natalia». — Explícito

- **QuickBooks:** una aplicación propia para cada integración, para que no choquen los tokens ni el límite de llamadas. Falta que el Project Manager responda. Esto afecta a la contradicción 8.
- **ERP:** solo lectura. El registro ya lo sincroniza el equipo de TI, y las lecturas alimentan las hojas de Excel. Cumple el principio 2 del objetivo.
- **Amazon Business:** se evalúan la API y el login de los extractos. El login choca con los términos de Amazon, según la [investigación del proceso 3](../../investigacion/automatizacion-por-proceso/proceso-3.md). Se decide con Natalia.
- **Aerolínea:** baja prioridad para el equipo de TI, pero se mantiene en la trazabilidad que pidió el Project Manager.

## 3. Contradicciones entre piezas

Cada una lleva una propuesta de resolución, pero **la decide Natalia**.

| # | Contradicción | Dónde | Propuesta de resolución |
|---|---|---|---|
| ~~1~~ | ~~**Conductor:** Hermes recomendado en `dev` ([comparativa](../archivo/05-prueba-de-concepto/6-comparativa.md)) y excluido en [herramientas por proceso](../archivo/04-propuesta-agentica/herramientas-por-proceso.md) y en la selección del diseño; el PR #24 usa LangGraph~~ | ~~`dev`, PR #24~~ | **Resuelta (2026-12-29):** LangGraph es el coordinador del agente |
| 2 | **Marco:** Deep Agents en la [arquitectura mínima](../archivo/04-propuesta-agentica/arquitectura-minima.md) frente a create_agent en la selección del diseño | `dev` | Decidirlo junto con la 1; por ahora, ningún proceso lo necesita para leer y contar |
| 3 | **n8n:** «condicionado» o «para después» en varios documentos, y entrada central ya construida en el PR #24 | `dev`, PR #24 | Mantenerlo como disparador y aviso. La aprobación no va por su enlace de correo, que no pide iniciar sesión |
| 4 | **Dónde corre:** nube de un proveedor, servidor propio, dentro del ERP, el equipo local o AWS | `dev`, PR #24, nota sin commit | Depende de P-03 y P-61. Descartar el equipo del Project Manager como lugar fijo |
| 5 | **Aprobación:** lote por lote en la [arquitectura mínima](../archivo/04-propuesta-agentica/arquitectura-minima.md), frente a operar sin aprobar cada lote en la operación automática del diseño | `dev` | Mantener el lote aprobado, que es parte del objetivo. La autonomía sube por tipo de caso, como dice la [metodología](../00-metodologia.md) |
| 6 | **Accesos:** «entra el titular, nunca cuentas personales, los códigos no se reenvían» en la [arquitectura mínima](../archivo/04-propuesta-agentica/arquitectura-minima.md), frente a la entrada automática con una cuenta personal y el código tomado del correo en el PR #24 | `dev`, PR #24 | Alinear el PR #24 con la regla: la persona entra y el programa lee. Lo revisa TI (TI-4.1) |
| 7 | **Método:** modelo validado antes de construir, frente a lo construido en el PR #24, el #25 y T17 | `dev`, PR #24, #25 | Ya decidido por Natalia el 22 para el proceso 1. Nada pasa a operación sin la validación |
| 8 | **Proceso 2:** el Gerente pide un recuento de pendientes por compañía; lo construido corrige la categoría de gastos ya registrados | T17, PR #24 | Separar dos productos: el reporte que pide el Gerente y el lote de categorías, que es otra tarea. **Resuelta (2026-12-29):** primero el reporte; el lote queda para después |
| 9 | **Prioridad:** T4 como producto mínimo, T6 primero o el orden del correo | `dev`, PR #24, #25 | El orden del correo, decidido el 22 |
| 10 | **Canal:** Slack, WhatsApp o correo | `dev`, PR #19, PR #24 | Lo decide el Gerente (P-55) |
| 11 | **Escritura en el Excel:** el agente escribe según el montaje de n8n, pero la prueba de escritura no se ha ejecutado | nota sin commit, [laboratorio de viabilidad](../../laboratorio/viabilidad/README.md) | No escribir en los libros hasta pasar esa prueba |

## 4. Expedientes relacionados

- **T4 (categorización del banco).** Es el paso «Antes» de los procesos 1, 3 y 4: deja en el libro los cargos que los demás usan. No es uno de los reportes del correo, pero los alimenta. Se mantiene, y su prioridad se fija en función de los cuatro procesos. — Inferido
- **T9 (vuelos cancelados).** El 21 se vio que la pestaña de puntos conserva vuelos cancelados y reprogramados, cuando su regla los mandaba a T9 (ver [T6](../procesos/4-puntos-de-fidelidad/1-entendimiento.md)). Hay que revisar la frontera entre T6 y T9. — Explícito (diferencia anotada en T6)
- **T2 (caja).** No está en el correo y depende de que la categorización esté al día. Va al final. Lo que hay en el PR #24 comprueba saldos de extractos; no es el análisis de caja. — Explícito

## 5. Qué vale del laboratorio para el objetivo

| Vale, alineado | Se ajusta | Decidir |
|---|---|---|
| La pausa con aprobación y reanudación (pasó 24 de 24) | El cruce de recibos: usar la fecha del recibo y el comercio normalizado | La entrada automática con una cuenta personal |
| El comprobador de puntos con la persona presente | El conector de QuickBooks: la API no tiene solo lectura; registrar cada lote en el destino | El código de verificación leído del correo |
| El recuento por titular como puente | El montaje en n8n: no aprobar por su enlace de correo | El lote de categorías como producto del proceso 2 |

El PR #24 se revisa contra los pasos de cada expediente, no al revés. — Inferido

## 6. Qué decide Natalia

1. El objetivo común, tal como está o con cambios.
2. Las contradicciones 3, 4 y 6. La 1 (LangGraph) y la 8 (primero el reporte) quedaron resueltas el 2026-12-29. Las demás ya están resueltas por decisiones anteriores o las decide otra persona.
3. ~~Si el PR #24 se integra como está, se ajusta antes o se divide.~~ Integrado el 2026-12-28.
4. Cuándo empieza el modelo futuro de cada proceso. Según la metodología, se aprueba después de que el Project Manager valide cómo se hace hoy.
