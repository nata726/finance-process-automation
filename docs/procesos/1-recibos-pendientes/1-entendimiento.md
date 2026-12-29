---
tipo: entendimiento
estado: borrador
fecha: 2026-12-21
tarea: T10
vigencia: vigente
---

# T10 — Informe de transacciones sin recibo: entendimiento

**Estado:** borrador · **Creado:** 2026-12-21 · **Contrastado con las transcripciones:** 2026-12-22 · **Actualizado con el paso a paso:** 2026-12-23 · **Contrastado con las fichas y el modelo local:** 2026-12-29

Expediente de la fase 1 de la [metodología](../../00-metodologia.md) para la tarea T10 del [inventario](../../02-entendimiento/inventario-de-tareas.md), dentro del ticket [IFCORE-619](../../02-entendimiento/IFCORE-619-levantamiento.md). Es el proceso 1 de la lista del Gerente, «recibos pendientes por titular» ([sesión del 21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md), [R2]). Lo valida Daniel. La propuesta de los cuatro modelos está en [2-modelo.md](2-modelo.md).

## Para validar

1. **Qué es.** Un reporte por titular de tarjeta con los cargos de Inflight LLC que siguen sin recibo: arriba, un resumen por titular; debajo, el detalle de cada cargo, por mes [N1], [H 14], [V 41:15]. Sale del libro de categorización, que el asistente de Daniel alinea antes con el módulo de gastos [H 14]. — Explícito
2. **Quién lo pide y quién lo recibe.** Lo pide el Gerente en su correo de tareas y se le entrega a él [N11], [S 01:44], [V 23:46], [V 43:00]. — Explícito. El medio: Por confirmar.
3. **Cómo se hace hoy.** En diez pasos ([sección 2](#2-el-proceso-de-hoy)). Antes, otra tarea del asistente trae al libro los cargos del banco. Daniel exporta en CSV los gastos del módulo, los deja en una carpeta del Drive, cierra los Excel y pide correr la conciliación. El asistente cruza el CSV con el libro, pregunta si un PO no coincide, pinta las celdas del importe y del PO, escribe una lista para el equipo de TI y arma el reporte del día, todo en la misma corrida. Después Daniel revisa en el módulo, uno por uno, los importes que quedaron en naranja; si el recibo sí está, los devuelve a verde y avisa al equipo de TI. Al final envía el reporte al Gerente [V 23:46]–[V 43:00], [H 1–15]. — Explícito
4. **Dónde está el trabajo.** Generar el informe es inmediato, y ya lo hace el asistente en cada corrida. Lo lento es revisar en el módulo los importes en naranja, porque el módulo da por faltantes recibos que sí están [56:36], [59:05], [01:00:36], [V 36:00–39:00]. — Explícito
5. **Lectura de las fuentes.** El cruce ya está automatizado por Daniel. Faltan cuatro cosas: una regla escrita del naranja y de qué entra al reporte; no depender de que Daniel exporte y deje el CSV; que el módulo empareje bien y exporte el informe; y tener por escrito la conciliación, que no es una skill ([sección 5](#5-qué-está-resuelto-y-qué-no)). — Inferido
6. **Lo que cambió con el paso a paso del 21** está en la [sección 8](#8-lo-que-cambió-con-el-paso-a-paso-del-21). Lo principal:
   - el reporte se arma antes de revisar los naranjas;
   - el naranja en la celda del importe quiere decir «revisar con el equipo de TI», y lo pone el asistente;
   - hay dos avisos al equipo de TI;
   - un naranja sin resolver no entraría al reporte (Por confirmar).
7. **Daniel confirma:** las preguntas de la [sección 7](#7-preguntas-para-daniel).

## Cómo leer este documento

- **Fuentes:**
  - `[N#]`: tramo de la [sesión del 2026-12-18](../../02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md).
  - `[mm:ss]` y `[hh:mm:ss]`: minuto de esa misma sesión.
  - `[16:01]` y las demás horas entre 15:39 y 17:14: hora del reloj de la [sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md). Se conservan en lo escrito antes del 2026-12-23. `[R2]` es su tramo sobre recibos. En la sesión del 18 no se cita ningún minuto entre 15:39 y 17:14, para no confundirlas.
  - `[V mm:ss]`: minuto del video de la sesión del 2026-12-21. Es la forma de citar lo agregado el 2026-12-23. Para pasar a la hora del reloj se suman unas 15 h 37 min: [V 36:00] ≈ 16:13. La transcripción por minutos agrupa lo dicho en bloques largos. Cuando algo cae dentro de un bloque, el minuto se calcula desde la hora del reloj y puede correrse un minuto.
  - `[H n]`: hoja n del documento de capturas comentadas del proceso 1, de 15 hojas, que preparó Natalia con la pantalla que Daniel compartió el 21. La «captura 14.2» se cita [H 14]. No se versiona, porque tiene datos reales.
  - **Ficha n:** punto n de ese documento, con su propia numeración (1, 1.1 … 2.6, más «1.5 (segundo)» y «6.1 (sin nota)»). La trazabilidad de las 18 fichas está en la [sección 11](#11-trazabilidad-de-las-fichas).
  - `[S mm:ss]`: [sesión de observación del 2026-12-09](../../02-entendimiento/sesiones/2026-12-09-observacion.md).
  - `[LLC Lnn]`: línea del blueprint de Inflight LLC que envió Daniel, del 2026-12-11. No se versiona y se leyó con los dígitos enmascarados.
  - P-xx remite a las [preguntas abiertas](../../01-contexto/preguntas-abiertas.md).
- **Nombres:**
  - Daniel es el Project Manager. En los diagramas y en la columna «Quién» van los cargos.
  - «El equipo de TI» es el mismo «equipo técnico» o «Tecnología» de otras notas.
  - «El módulo» es el módulo de gastos del ERP. Su «agente» es el del ERP, no el asistente de Daniel.
  - «El libro de categorización» es el «archivo de categorización» de otras notas. Su pestaña de tarjetas es la «pestaña CC». En ella, la columna H es el importe y la S, el PO.
  - «La carpeta de trabajo» es la carpeta del proyecto del asistente, dentro de `1.4.11 Financial and Expenses Reports` en el Drive.
- **Etiquetas:** **Explícito** (se dijo o está escrito), **Inferido** (se deduce; se indica de qué) y **Por confirmar**.
- **Datos:** no hay cifras, números de tarjeta ni nombres de titulares. Los comercios van como «comercio A», «comercio B»…

## 1. Propósito y alcance

- **Para qué sirve.** Durante el paso al módulo de gastos, el Gerente sigue qué recibos faltan y de quién [S 02:25–02:58]. — Explícito. Es la primera pregunta de su lista: cuántos recibos faltan por titular a la fecha [V 23:46], [H 1]. — Explícito
- **Alcance.**
  - Las tarjetas de Inflight LLC. El 2026-12-22 esto era una inferencia del blueprint. Ahora se ve en pantalla: el módulo tiene tres organizaciones y Daniel exporta solo Inflight LLC [V 23:46], [H 1]. — Explícito. Si las tarjetas de las otras dos organizaciones deben entrar: Por confirmar.
  - La ventana de meses la fija Daniel, y el asistente no la amplía por su cuenta [LLC L234]. — Explícito. Hoy es noviembre y diciembre, y así se titula el reporte [H 14]. — Explícito
  - Noviembre se revisó también contra el módulo anterior [H 14]. — Explícito
  - El Gerente pregunta «a la fecha», pero lo anterior a noviembre no entra. — Inferido
- **Frecuencia.** Semanal o diaria, cuando Daniel lo pide [LLC L234]. La tarea llega en el correo diario del Gerente [S 01:00–01:44]. — Explícito. El 21 se exportó el CSV y se corrió la comparación con el módulo dos veces en el mismo día, una en la mañana y otra en la tarde [H 3], [H 6]. — Explícito. Cada cuánto se entrega el reporte: Por confirmar.
- **Relación con otras tareas.**
  - El mismo cruce copia el PO del módulo al libro (T11). Es PR-02 en el [mapa de procesos](../../02-entendimiento/mapa-de-procesos.md). — Explícito
  - Depende de la categorización del banco, otra tarea del asistente, que deja antes en el libro los cargos nuevos ([expediente de T4](../tareas-de-apoyo/T4-categorizacion/1-entendimiento.md)) [V 25:57], [H 4–6], [LLC L241]. — Explícito que el 21 corrió antes. Que tenga que correr siempre antes: Por confirmar.

## 2. El proceso de hoy

Paso a paso de la sesión del 21, apoyado en las 18 fichas del documento de capturas. Los números 1 a 10 son los del modelo de carriles, con un ciclo por cada importe en naranja. Las letras marcan decisiones y resultados que en ese modelo no llevan número. Es el nivel descriptivo, para validar con Daniel. El nivel analítico, con esperas y excepciones, está en el [modelo](2-modelo.md#1-modelo-de-proceso).

La versión anterior de esta sección, del 2026-12-22, tenía nueve pasos y ponía el reporte después de la revisión. Lo que cambió está en la [sección 8](#8-lo-que-cambió-con-el-paso-a-paso-del-21).

### 2.1 Paso a paso

| N.º | Quién (cargo) | Qué hace | Con qué (archivo, pestaña o sistema) | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Inicio | Gerente | Pide en su correo de tareas del día cuántos recibos faltan por titular, a la fecha. Es la primera pregunta de su lista | Correo del Gerente, a la vista detrás del Excel | [V 23:46], [H 1]; ficha 1 | Explícito (pantalla). El texto exacto y la frecuencia del correo, Por confirmar |
| Antes | Asistente del Project Manager | Horas antes, en otra tarea, trae al libro los cargos nuevos del banco y los categoriza. Antes de escribir pregunta lo dudoso y Daniel responde. Las filas nuevas quedan con toda la franja en naranja, y los CSV del banco se renombran como procesados | Tarea «Inflight categorization task» del proyecto «LLC Finance Workspace»; skill `bank-transaction-categorization`; pestañas `CC - Bank T` y `ChK - Bank Transactions` del libro de categorización | [V 25:57], [V 28:56], [H 4–7]; [LLC L58–L118]; fichas 1.5 (segundo), 1.6 y 1.7 | Explícito |
| 1 | Project Manager | Entra al módulo, cambia la organización a Inflight LLC y deja la pestaña «All» sin filtros. Exporta todo en CSV, aunque el módulo avisa que la exportación es grande | Módulo de gastos (ERP), bandeja de Finanzas; botones «Export CSV» y «Export anyway» | [V 23:46], [H 1], [H 2]; fichas 1.1 y 1.2 | Explícito. Daniel dice que esta parte la tiene automatizada, pero en pantalla es manual. — Inferido |
| 2 | Project Manager | Pasa el CSV de Descargas a la carpeta `ERP CSV` y cierra los Excel, porque el asistente no guarda si el libro está abierto | Drive de escritorio: `1.4.11 Financial and Expenses Reports`, carpeta de trabajo, `Categorization Comparison › ERP CSV` | [V 25:06], [V 25:57], [H 3]; [LLC L256]; fichas 1.3 y 1.4 | Explícito. Que lo arrastre a mano, Inferido |
| 3 | Project Manager y asistente | Daniel pide «run the task» en la tarea de conciliación. El asistente cruza el CSV con la pestaña CC del libro: mismo importe, misma tarjeta y fecha con tres días de margen | Tarea «ERP Receipt & PO# Reconciliation» del proyecto «LLC Finance Workspace»; libro de categorización, pestaña CC | [V 25:57], [H 4], [H 6]; [LLC L246]; fichas 1.5 y 6.1 (sin nota) | Explícito el pedido. Qué archivos abre, Inferido: la pantalla no lo muestra. Esa mañana la misma comparación se pidió desde la tarea de categorización [H 6]. — Explícito |
| 3a | Asistente del Project Manager | Se detiene si el PO del libro es distinto del que trae el módulo, y pregunta | Pregunta en el chat, con cuatro opciones | [V 25:57], [H 4]; [LLC L253]; ficha 1.5 | Explícito |
| 3b | Project Manager | Elige: reemplazar el PO, que queda en morado claro; dejar «Internal»; dejarlo y anotar el del módulo en Notes, en amarillo; u otra cosa. El 21 eligió reemplazar | La misma pregunta | [V 25:57], [H 4]; ficha 1.5 | Explícito |
| 4 | Asistente del Project Manager | En la misma corrida pinta las celdas del importe (H) y del PO (S), escribe una nota con lo que cambió y una lista «For IT», y arma el reporte del día sin que se lo pidan. El CSV del módulo queda renombrado como procesado | Libro de categorización, pestaña CC; chat de la tarea; carpeta `Excel Files › Missing Receipts`, archivo `Missing receipts report - Nov-Dec 2026 (fecha).xlsx` | [V 28:56], [V 41:15], [H 3], [H 8], [H 9], [H 14]; fichas 1.8 y 1.4 | Explícito. El blueprint dice que el reporte se hace solo a pedido [LLC L256]. El renombre se ve en los CSV anteriores; en el de la tarde, Inferido |
| 4a | Resultado en el libro y en el reporte | En H: rosado, sin recibo; verde, antes rosado y ya con recibo; sin relleno, fila nueva que ya tiene recibo y PO; naranja, revisar con el equipo de TI. El reporte toma solo los cargos en rosado | Pestaña CC; reporte con resumen por titular y un bloque por titular | [V 28:56], [V 34:09], [H 8], [H 9], [H 13], [H 14]; fichas 2, 1.8 y 2.6 | Explícito |
| 4b | Equipo de TI | Recibe la lista «For IT»: la columna PO de la exportación trae un identificador interno en lugar del número, hay cargos unidos a recibos de otro importe y partidas dadas por emparejadas sin recibo | Sección «For IT» del chat | [V 31:00–32:00] ([16:08–16:09]), [H 9]; ficha 1.9 | Explícito la lista. Quién la envía y por qué canal, Por confirmar |
| 5 | Project Manager | Abre el libro desde el Drive de escritorio y busca el caso que el asistente cambió | Excel del libro de categorización | [V 33:18]–[V 34:09], [H 8], [H 9]; ficha 1.9 | Explícito |
| 5a | Project Manager | Mira si queda un importe en naranja sin revisar | Celda del importe (H) | [V 34:09]–[V 36:00], [H 9]; ficha 2.2 | Explícito el caso. Que repase todos los naranjas de la corrida, Inferido |
| 6 | Project Manager | Lo busca en el módulo en tres comprobaciones: (a) abre la ficha del recibo con «Open expense» y ve «Waiting for the charge»; la ficha muestra la regla del agente del módulo; (b) busca por importe en el buscador del Inbox; (c) encuentra el cargo del banco, ya publicado y «Waiting for the receipt», con el mismo importe y la misma tarjeta. El caso del 21 ya había pasado por la categorización, donde entró como 6330 Fairs & Events y el Project Manager lo confirmó; en el ERP el cargo tiene fecha del 19 de diciembre, pero en el CSV del banco es del 20 | Tablero «Inflight Tools», Expenses, bandeja en la pestaña «All»; «Open expense»; buscador | [V 36:00–38:00], [H 10–13], [H 5.1]; fichas 2.3, 2.4 y 1.6 | Explícito. La discrepancia de fechas entre las fuentes, Explícito (capturas) |
| 6a | Project Manager | Decide si el recibo y el cargo son el mismo gasto, que el módulo no emparejó. La ficha del recibo explica que el agente no encontró un gasto dentro de dos días con el puntaje mínimo (0.87), y la fecha con que el módulo recibió el recibo no coincide con la del cargo del banco | Ficha del gasto, con el motivo por el que el módulo no lo emparejó | [V 37:00–38:00], [H 11], [H 12]; ficha 2.4 | Explícito el caso y la regla del agente. El criterio de Daniel (mismo importe, misma tarjeta, fechas cercanas), Inferido |
| 7 | Project Manager | Si son el mismo gasto, devuelve a mano la celda del importe a verde | Excel, color de relleno | [V 38:00], [H 12], [H 13]; ficha 2.4 | Explícito |
| 8 | Equipo de TI | Recibe el mensaje de Daniel: el módulo da por faltante un recibo que él ya subió. El módulo no se corrige durante la sesión | Mensaje de Daniel; el canal no se ve ([P-55](../../01-contexto/preguntas-abiertas.md)) | [V 38:00–39:00], [V 39:53]–[V 41:15]; ficha 2.4 | Explícito. El canal, Por confirmar |
| 7n | Resultado en el libro | Si no aparecen los dos, la celda queda en naranja. Como el reporte cuenta solo lo rosado, ese cargo no le llega al Gerente | Celda del importe (H) | [H 14]; ficha 2 | Por confirmar: el 21 no se vio este caso |
| ↺ | Project Manager | Vuelve a 5a con el siguiente naranja | — | Modelo de carriles | Inferido |
| 9a | Project Manager | Decide si algo cambió en la revisión. El 21, después de devolver un naranja a verde, escribió en el chat el pedido de actualizar el reporte, pero el reporte de la corrida ya existía desde las 4:05 PM. El pedido estaba escrito en el campo de mensaje con el botón de enviar activo; si lo envió, no se ve | — | [V 41:15], [H 14]; ficha 2.5 | Por confirmar: se vio el pedido pero no que se enviara |
| 9 | Asistente del Project Manager | Actualiza el reporte del día y conserva las notas que Daniel escribió a mano: «Under Review», «No in IT» e «IT reviewing» | La misma tarea; carpeta `Missing Receipts` | [V 41:15], [H 9], [H 14]; ficha 2.5 | Explícito que el reporte de la corrida conserva las notas. Que se actualice después de la revisión, Por confirmar |
| 10 | Project Manager | Lee el reporte por titular y por mes, y se lo envía al Gerente | Reporte de Excel; el medio no se ve | [V 41:15], [V 43:00], [H 14], [H 15]; ficha 2.6 | Explícito el destinatario. El medio, Por confirmar. Al final se ve el hilo del correo del Gerente: que responda por ahí, Inferido |
| Fin | Gerente | Recibe los recibos faltantes por titular | — | ficha 2.6 | Explícito |

### 2.2 Diagrama por carriles

```mermaid
flowchart TB
    subgraph gerente ["Gerente"]
        inicio(["Pedir los recibos faltantes por titular"])
        fin(["Recibir el reporte por titular"])
    end
    subgraph projectManager ["Project Manager"]
        decidePo["3b Decidir qué hacer con el PO"]
        revisaLibro["5 Revisar a mano el libro"]
        quedaNaranja{"5a ¿Queda un naranja sin revisar?"}
        cambioAlgo{"9a ¿Cambió algo en la revisión?"}
        enviaReporte["10 Enviar el reporte al Gerente"]
    end
    subgraph erp ["Módulo de gastos (ERP)"]
        exportaCsv["1 Exportar en CSV los gastos de Inflight LLC"]
        buscaCaso["6 Buscar el recibo y el cargo"]
        mismoGasto{"6a ¿Son el mismo gasto sin emparejar?"}
    end
    subgraph asistente ["Asistente del Project Manager"]
        categoriza["Antes: categorizar los cargos del banco"]
        concilia["3 Correr la conciliación con el módulo"]
        chocaPo{"3a ¿El PO del libro choca con el del módulo?"}
        pinta["4 Pintar, listar For IT y armar el reporte"]
        actualiza["9 Actualizar el reporte conservando las notas"]
    end
    subgraph libro ["Libro de categorización en Drive"]
        dejaCsv["2 Dejar el CSV en ERP CSV y cerrar los Excel"]
        colores["4a El reporte cuenta solo lo rosado"]
        vuelveVerde["7 Devolver el importe a verde a mano"]
        sigueNaranja["7n Queda en naranja fuera del reporte (por confirmar)"]
    end
    subgraph equipoTi ["Equipo de TI"]
        recibeForIt["4b Recibir la lista For IT"]
        recibeAviso["8 Recibir el aviso del Project Manager"]
    end
    inicio --> categoriza
    categoriza -->|"Deja los cargos en el libro"| exportaCsv
    exportaCsv --> dejaCsv
    dejaCsv -->|"Pide la corrida"| concilia
    concilia --> chocaPo
    chocaPo -->|"Sí"| decidePo
    chocaPo -->|"No"| pinta
    decidePo --> pinta
    pinta --> colores
    pinta -.->|"Quién la envía, por confirmar"| recibeForIt
    colores --> revisaLibro
    revisaLibro --> quedaNaranja
    quedaNaranja -->|"Sí"| buscaCaso
    buscaCaso --> mismoGasto
    mismoGasto -->|"Sí"| vuelveVerde
    mismoGasto -->|"No"| sigueNaranja
    vuelveVerde -.->|"Mensaje del Project Manager"| recibeAviso
    vuelveVerde -->|"Siguiente naranja"| quedaNaranja
    sigueNaranja -->|"Siguiente naranja"| quedaNaranja
    quedaNaranja -->|"No"| cambioAlgo
    cambioAlgo -->|"Sí"| actualiza
    cambioAlgo -->|"No"| enviaReporte
    actualiza --> enviaReporte
    enviaReporte --> fin
```

Las flechas punteadas son avisos que no continúan el flujo: ni la lista «For IT» ni el mensaje de Daniel esperan respuesta dentro del proceso [H 9], [V 38:00]. — Explícito que no la esperan en la sesión; que nunca la esperen, Inferido

### 2.3 Decisiones y ciclos

En cada punto se aplica una sola regla, y la última fila es la regla por defecto. La tabla completa de colores por columna está en el [modelo](2-modelo.md#tabla-g--qué-significa-cada-color-según-la-columna).

| Regla | Punto | Condición | Qué pasa | Fuente | Etiqueta |
|---|---|---|---|---|---|
| R-01 | 2 y 4 | El libro o el reporte están abiertos al guardar | El asistente no guarda y pide cerrarlos. Por eso Daniel los cierra antes de correr | [V 25:06], [LLC L256] | Explícito la regla. Que sea el motivo del cierre, Inferido |
| R-02 | 3a | El PO del libro está vacío y el módulo trae uno | Se copia sin preguntar, con la celda S en rosado | [LLC L253], [H 8] | Explícito |
| R-03 | 3a y 3b | El PO del libro es distinto del que trae el módulo | El asistente pregunta y Daniel elige una de las cuatro salidas. Si reemplaza, la celda S queda en morado claro | [V 25:57], [H 4], [LLC L253] | Explícito. Para las tarjetas con «Internal», el blueprint también dice reportar sin cambiar [LLC L258]. Cuál vale, Por confirmar |
| R-04 | 4 | Fila rosada que ya tiene recibo en el módulo | Pasa a verde y se copia el PO si falta | [LLC L238], [H 8] | Explícito |
| R-05 | 4 | Fila verde que el módulo vuelve a dar sin recibo | La celda del importe pasa a naranja: revisar con el equipo de TI | [V 28:56], [V 36:00], [H 8], [H 9] | Explícito. El blueprint dice rosado [LLC L239]: es una discrepancia ([sección 8](#8-lo-que-cambió-con-el-paso-a-paso-del-21)) |
| R-06 | 4 | Fila nueva sin recibo en el módulo | El importe va en rosado | [LLC L252], [V 28:56] | Explícito |
| R-07 | 4 | Fila nueva que ya tiene recibo y PO en el módulo | El importe queda sin relleno y el PO va a S, en rosado. No hace falta revisarla | [LLC L251], [V 34:09] | Explícito |
| R-08 | 4a | Celda del importe en rosado | Entra al reporte. Ningún otro color entra | [H 14] | Explícito |
| R-09 | 5a, ciclo | Queda un importe en naranja sin revisar | Daniel lo busca en el módulo (paso 6). Si no queda ninguno, pasa a 9a | [V 34:09]–[V 36:00], [H 9] | Explícito el caso. Que repase todos, Inferido |
| R-10 | 6a | El recibo está «Waiting for the charge» y el cargo está publicado, con el mismo importe, la misma tarjeta y fechas cercanas | Es el mismo gasto sin emparejar: verde a mano (paso 7) y aviso al equipo de TI (paso 8) | [V 37:00–38:00], [H 10–13] | Explícito el caso. El criterio, Inferido |
| R-11 | 6a, por defecto | No aparecen el recibo y el cargo | La celda queda en naranja y no entra al reporte | [H 14] | Por confirmar (dolor D8 del modelo) |
| R-12 | 9a | Algo cambió en la revisión | Se actualiza el reporte del día, conservando las notas. Si nada cambió, se envía el de la corrida | [V 41:15], [H 14] | Por confirmar |
| R-13 | Siguiente corrida | Una celda que Daniel devolvió a verde sigue sin emparejar en el módulo | Puede volver a naranja, porque cada corrida revisa otra vez lo ya marcado | [V 43:00], [LLC L239], [LLC L205] | Inferido: al final del tramo el módulo seguía igual |
| R-14 | Cualquiera, por defecto | Un caso que ninguna regla cubre | Decide Daniel | — | Por confirmar |

**Ciclos:**
- **Por cada importe en naranja:** 5a → 6 → 6a → 7 y 8, o 7n → 5a. — Explícito un caso; el ciclo, Inferido
- **Por cada corrida:** la conciliación vuelve a revisar todo lo marcado dentro de la ventana [LLC L236–L242]. Por eso un verde puesto a mano puede volver a naranja (R-13). — Inferido

## 3. El falso pendiente

Es el centro del trabajo manual.

- El módulo muestra como «sin recibo» cargos que en el libro de Daniel ya tienen factura [01:00:09–01:00:36]. — Explícito
- Daniel no se fía del filtro del módulo y revisa caso por caso [59:59], [01:01:07–01:01:33]. — Explícito
- En los viajes pasa algo parecido: una compra y su reembolso en el mismo itinerario parecen cargos repetidos [20:56–22:28]. El módulo mostraba sin recibo dos cargos que, según Daniel, no existen; por eso no puede reclamarle a un compañero basándose solo en él [28:19]. — Explícito
- El asistente no decide estos casos. Respeta las marcas propias de Daniel y las lista [LLC L240], [LLC L254]. Si una fila verde vuelve a salir sin recibo en el módulo, pasa a naranja **la celda del importe**, no la fila, para que Daniel la revise con el equipo de TI [16:07], [16:13], [H 8], [H 9]. — Explícito
  - **Cambio (2026-12-23):** el texto anterior decía «la pasa a naranja», como si fuera la fila. El naranja de toda la fila es otra marca: la fila nueva que trae la categorización [H 13], [LLC L82]. El naranja de la celda lo pone el asistente de la conciliación, no Daniel [H 8].
- **Cómo lo comprueba Daniel en el módulo (caso del 21).**
  - Abre la ficha del recibo, que está «Waiting for the charge». La ficha explica que el módulo no encontró un gasto dentro de dos días con el puntaje mínimo de parecido, y que todavía no hay cargo del banco.
  - Más abajo encuentra el cargo, ya publicado por el banco, con el mismo importe y la misma tarjeta, en «Waiting for the receipt».
  - Con los dos a la vista, devuelve la celda a verde y avisa al equipo de TI.

  Fuente: [V 36:00–39:00], [H 10–13]. — Explícito
- **Cómo sabe Daniel que un pendiente es falso.** En los casos vistos, porque la factura ya está en su libro [01:00:09], o porque recuerda haber subido el recibo y lo comprueba en el módulo [16:12–16:15]. El 21 encontró en el módulo el recibo y el cargo, con el mismo importe, la misma tarjeta y fechas cercanas [H 11], [H 12]. — Explícito el caso. Que ese sea su criterio: Inferido. No hay una regla escrita, ni consta que sean las únicas señales ([P-T10-03](#7-preguntas-para-daniel)). — Por confirmar
- **Por qué falla el módulo.**
  - El caso del 21 tenía el recibo cargado, pero con la fecha de carga y un nombre distinto al del banco [16:14–16:19]. — Explícito
  - La ficha del recibo muestra además la regla del módulo: solo propone pareja dentro de dos días y por encima de un puntaje mínimo de parecido [H 11]. — Explícito
  - El asistente, en cambio, acepta tres días de margen [LLC L246]. Esa diferencia explicaría que el libro dijera verde y el módulo, faltante. — Inferido
  - Los recibos que no pasaron al migrar el módulo [12:27] son otra causa posible (P-56). — Inferido
- **«Sin cargo del banco» no quiere decir que el banco no lo reportó.** La ficha decía que no había cargo, aunque el cargo, con fecha de dos días antes, ya estaba publicado [H 11], [H 12]. Quiere decir que el módulo no le encontró pareja. — Explícito lo que se ve; la lectura, Inferido. En la conversación se leyó como si el banco no lo hubiera reportado [V 39:21].
- **La fecha del cargo no siempre coincide entre las fuentes.** En el caso del 21, el cargo del comercio A tiene fecha del 19 de diciembre en el ERP y del 20 en el CSV del banco [H 12], [H 5.1]. La diferencia es Explícita (capturas). Si influyó en que el módulo no emparejara el recibo, Por confirmar con Tecnología: la causa pudo ser el nombre del comercio, que tampoco coincidía — Inferido
- **El módulo tiene un botón «Fix a match» y un desplegable MATCH STATUS en la ficha de cada gasto** [H 12]. No se usaron durante la sesión. Permitirían, en principio, que el Project Manager o el equipo de TI enlacen a mano un recibo con su cargo. — Por confirmar con Tecnología
- **La fecha del recibo tiene una trampa.** La única fecha visible en el recibo era la del evento, no la de la compra [H 11]. Para «usar la fecha del documento» hay que saber cuál de sus fechas. — Por confirmar
- **El caso al revés.** La lista «For IT» trae partidas que el módulo da por emparejadas sin recibo adjunto, y cargos unidos a recibos de otro importe [V 31:00–32:00] ([16:08–16:09]). — Explícito (pantalla)
- **El peso que le da Daniel.** Llama a esta revisión «momentánea»: sirve para afinar el módulo, y no le dedicaría mucho. Pidió verlo con el Líder técnico [V 35:00], [V 38:00]. — Explícito

## 4. Línea base

- Generar el informe desde el libro es cosa de menos de un minuto, según Daniel [56:36], [58:49]. — Explícito. El 21 el asistente lo armó solo, dentro de la corrida [H 8]. — Explícito
- El tiempo se va en contrastar con el módulo [59:05], es decir, en revisar uno por uno los importes en naranja [V 36:00–39:00]. — Explícito; cuánto, Por confirmar
- Las horas que Daniel mencionó no son línea base: explicaba mientras trabajaba. La línea base se mide aparte, como pide la metodología.

## 5. Qué está resuelto y qué no

| Parte | Estado hoy | Fuente | Etiqueta |
|---|---|---|---|
| Traer los cargos del banco al libro | Lo hace la categorización, una skill del asistente, en otra tarea y antes | [H 4–7], [LLC L60–L66] | Explícito |
| Cruzar el módulo con el libro | Lo hace el asistente de Daniel en la tarea de conciliación. No es una skill: su lógica vive en las instrucciones o la memoria de esa tarea | [LLC L246], [H 7], [V 28:56] | Explícito que no es una skill. Dónde vive, Por confirmar |
| Armar el listado por tarjetahabiente | Lo hace el asistente en cada corrida, sin que se lo pidan | [LLC L256], [H 8], [H 14], [V 41:15] | Explícito |
| Decidir si un pendiente es real | Manual, sin regla escrita: Daniel revisa en el módulo cada importe en naranja | [01:01:07–01:01:33], [16:12–16:15], [V 36:00–39:00] | Explícito |
| Leer el módulo sin Daniel | No existe: él exporta el CSV y lo deja en la carpeta, o deja su sesión abierta | [16:01–16:03], [LLC L244], [H 2], [H 3] | Explícito |
| Que el módulo empareje bien | No: da por faltantes recibos que sí están y por emparejadas partidas sin recibo | [H 9], [H 11] | Explícito |
| Avisar al equipo de TI | Manual: un mensaje de Daniel, y la lista «For IT» del asistente, que no se ve enviar | [V 38:00], [H 9] | Explícito; quién envía la lista, Por confirmar |
| Que el módulo exporte el informe | Daniel se lo pidió al equipo técnico | [59:05–59:19], [16:21] | Explícito; la fecha, Por confirmar (P-47) |

**Cambio (2026-12-23):** la tabla anterior no tenía las filas de la categorización, del emparejamiento del módulo ni de los avisos. Decía que el asistente cruza el módulo con el libro, sin aclarar que esa lógica no es una skill [H 7].

**Skills publicadas.** El Project Manager tiene seis skills activas ([V 28:56], [H 7.2]). Tres marcadas «Nuevo»: Asset purchases sync, Bank transaction categorization y Expedia reconciliation. Las otras tres: Inflight email drafting, Inflight financial consultant y Partner financial report. Ninguna se llama conciliación de recibos. El Project Manager dijo «creo que este hace parte también de ese skill… no estoy seguro» ([V 28:56]). La lógica de la conciliación vive en las instrucciones o la memoria de la tarea, no en una skill. — Explícito. Dónde vive la lógica: Por confirmar (pedido PM-1.2)

La categorización es la skill `bank-transaction-categorization`, con un motor (`engine/engine.py`, `engine/build_rows.py`) y reglas por compañía (`rules/inflight.json`) en la carpeta `Categorization Engine/` del proyecto [LLC L65]. Si el blueprint y las reglas no coinciden, gana el archivo de reglas [LLC L66]. — Explícito

**Lectura:** una parte grande de T10 ya está automatizada por Daniel. Rehacer el cruce duplicaría su trabajo. «Automatizar una parte» o «no automatizar» son resultados posibles para esta tarea. — Inferido

## 5b. Dónde están los archivos

El Project Manager trabaja en `Finance & Accounting / 1.4 Reporting / 1.4.11 Financial and Expenses Reports` [LLC L32], con la versión de escritorio de Google Drive [V 33:49–34:09]. La estructura que se ve en pantalla y en el blueprint:

```
1.4.11 Financial and Expenses Reports/
└── [carpeta del proyecto]/                          [LLC L38]
    ├── [libro de categorización].xlsx                libro de trabajo [LLC L74]
    ├── CSV Files/
    │   ├── CC transactions/   CSV del banco, tarjeta [LLC L115]
    │   └── ChK Transactions/  CSV del banco, cuenta corriente [LLC L115]
    ├── JSON Files/
    │   └── ds_vendors.json    lista de comercios de suscripciones [LLC L159]
    ├── MD Files/              guías de las tareas [LLC L38]
    ├── Python Files/          lugar propuesto para los scripts [LLC L103]
    ├── Categorization Engine/ skill de categorización [LLC L65]
    │   ├── engine/            engine.py, build_rows.py
    │   └── rules/             inflight.json (gana sobre el blueprint) [LLC L66]
    ├── Categorization Comparison/
    │   ├── ERP CSV/           CSV exportado del módulo [H 3.2]; ausente del blueprint
    │   └── Deliverables/      libros de revisión para el equipo de TI [LLC L281]
    ├── Excel Files/
    │   └── Missing Receipts/  reportes por titular, con fecha [H 3.1], [H 14.1]
    └── Backups/               [H 3.1]; ausente del blueprint
```

Lo que se vio el 21 y el blueprint no nombra: `ERP CSV/`, `Missing Receipts/` como subcarpeta, `Backups/`, y la subcarpeta `state/backups` dentro de `Categorization Engine` [H 3.1], [H 3.2], [H 7.1], [H 9.1]. — Explícito (pantalla); ausente del blueprint

Los scripts `categorize.py` y `build3.py` del blueprint [LLC L103] evolucionaron a `engine.py` y `build_rows.py` [LLC L65]. Si quedaron guardados en `Python Files/`: Por confirmar.

## 6. Lo que Daniel propuso

Mientras el equipo técnico prepara la exportación, definir con Natalia la parametrización del informe: qué columnas y qué filas, para aplicarla después al módulo [59:32–59:47]. — Explícito. El 21 repitió que quiere poder descargar este reporte desde el módulo, y que ya se lo pidió al equipo de TI [V 43:00]. — Explícito

El blueprint nombra las columnas del informe: fecha, comercio, importe y PO, agrupado por tarjetahabiente [LLC L256]. El del 21 trae más [H 14]. — Explícito

- **Resumen:** Cardholder, Cards, #Receipts, Total, Nov y Dec, con una fila de total.
- **Bloque por titular:** Date, Merchant, Amount, PO#, Card y Notes, del más reciente al más antiguo, con un subtotal.
- **Fila de fuente:** declara que sale de la exportación CSV del módulo y que toma solo los cargos en rosado de la pestaña CC.

Falta confirmar si son las columnas que quiere para la exportación ([P-T10-01](#7-preguntas-para-daniel)). — Por confirmar

## 7. Preguntas para Daniel

| # | Pregunta | Para qué |
|---|---|---|
| P-T10-01 | El reporte del 21 trae, además de fecha, comercio, importe y PO, la tarjeta, las notas y un resumen por mes. ¿Son las columnas de la exportación, o cambiarías algo? | Dejar lista la parametrización que propusiste |
| P-T10-02 | **Respondida (2026-12-21):** lo descarga Daniel en CSV [16:01–16:03], y el reporte lo declara como su fuente [H 14]. Queda confirmar si la lectura con su sesión abierta ya no se usa | El blueprint la describe |
| P-T10-03 | Reconoces un falso pendiente porque la factura está en tu libro, o porque encuentras en el módulo el recibo y el cargo con el mismo importe, la misma tarjeta y fechas cercanas. ¿Hay otras señales? | Escribir la regla |
| P-T10-04 | ¿Qué casos de falso pendiente se repiten más? | Saber si la regla cubre la mayoría |
| P-T10-05 | ¿Cómo le entregas el informe al Gerente y cada cuánto? ¿Respondes en el hilo de su correo? | Cerrar el proceso |
| P-T10-06 | ¿Cuánto te toma el contraste con el módulo en una semana normal? | Línea base |
| P-T10-07 | ¿Me recorres tres o cuatro casos reales, uno de ellos raro? | Condición de validación de la fase 1 |
| — | Si una fila verde vuelve a faltar en el módulo, ¿qué regla vale hoy: naranja, como hizo el asistente el 21, o rosado, como dice el blueprint? ¿Dónde está escrita? | Escribir la regla R-05 |
| — | Las filas en naranja, que están con el equipo de TI, ¿cuentan en el reporte que recibe el Gerente? | Cerrar R-11 y el dolor D8 |
| — | ¿Rehaces el reporte después de revisar los naranjas, o envías el de la corrida? ¿Cuál de los archivos del día es el que se envía? | Cerrar R-12 y el dolor D6 |
| — | ¿Quién envía la lista «For IT» al equipo de TI, y por qué canal? | Cerrar el paso 4b |
| — | ¿Cómo distingues el naranja de una fila nueva del naranja en la celda del importe? ¿Los «moraditos» son el rosado de la columna H ([P-54](../../01-contexto/preguntas-abiertas.md))? | Leer bien los colores |
| — | ¿Qué significan «Under Review», «No in IT» e «IT reviewing»? | Saber qué casos están con el equipo de TI |
| — | ¿La categorización corre siempre antes de la conciliación? ¿En qué tarea se corre la conciliación, si el 21 se pidió en las dos? | Fijar el orden y el disparador |
| — | El blueprint apunta a una dirección del ERP y en pantalla el trabajo se hace en otra, la del módulo de gastos [H 3.2], [LLC L244]. ¿Son el mismo sistema, comparten datos, o el viejo se va a apagar? | Saber qué ERP automatizar; cerrar con Tecnología |
| — | El módulo tiene un botón «Fix a match» y un desplegable MATCH STATUS en la ficha de cada gasto [H 12]. ¿Permite enlazar a mano un recibo con su cargo? ¿Lo usa Tecnología? | Saber si hay un camino sin colores para corregir el emparejamiento |
| — | Los scripts `categorize.py` y `build3.py` del blueprint [LLC L103] ¿quedaron guardados en `Python Files/`? ¿Cuáles se usan hoy: esos o `engine.py` y `build_rows.py`? | Saber qué código vive en Drive |

## 8. Lo que cambió con el paso a paso del 21

Contraste de lo que decía este expediente el 2026-12-22 con el paso a paso de la sesión del 21, punto por punto. Lo anterior no se borra: queda aquí, con la fuente que lo corrige.

| # | Lo que decía el expediente | Lo que muestra el paso a paso | Fuente | Etiqueta |
|---|---|---|---|---|
| 1 | El asistente marca, Daniel revisa los pendientes y después sale el Excel por titular (pasos 7 y 8 de la versión anterior) | El reporte se arma en la misma corrida, a las 4:05 p. m. y sin que se lo pidan, **antes** de revisar los naranjas. La revisión fue después. El blueprint dice que el reporte se hace a pedido [LLC L256] | [H 8], [H 14], [V 41:15] | Explícito |
| 2 | Si una fila verde vuelve a salir sin recibo, la pasa a naranja para verla con Tecnología (sección 3). Tabla A del modelo: el naranja es una marca propia de Daniel | El naranja está en la celda del importe, no en la fila. Quiere decir «revisar con el equipo de TI», y lo pone el asistente. El naranja de toda la fila es la fila nueva de la categorización. En el blueprint, el naranja en H es una marca propia de Daniel [LLC L240] | [H 8], [H 9], [H 13], [V 36:00] | Explícito |
| 3 | Daniel avisa al equipo técnico para que mejore el módulo (paso 7) | Hay dos avisos al equipo de TI, y ninguno continúa el flujo: la lista «For IT» del asistente y el mensaje de Daniel por el caso naranja | [H 9], [V 38:00] | Explícito; quién envía la lista, Por confirmar |
| 4 | El falso pendiente no va al informe (tabla D del modelo). El reporte del 07-dic incluía los naranjas y los amarillos de Daniel [LLC L296] | El reporte del 21 cuenta solo lo rosado. Un naranja que no se resuelve no llegaría al Gerente (D8) | [H 14] | Por confirmar |
| 5 | «Su asistente» cruza el CSV con el libro, como una sola tarea | Son dos tareas del asistente: la categorización, antes y en otra tarea, y la conciliación | [H 4], [H 5], [H 6] | Explícito |
| 6 | Supuesto 1 del modelo: el blueprint describe lo que el asistente hace hoy, con dos diferencias | Hay al menos cuatro más: lee un CSV y no el módulo con la sesión; arma el reporte en cada corrida; el reporte trae más columnas; usa las carpetas `ERP CSV` y `Missing Receipts`, que el blueprint no nombra. Además, la conciliación no es una skill | [H 3], [H 7], [H 14], [LLC L9] | Explícito |
| 7 | Tres estados en la tabla A del modelo: sin recibo, recibo recibido y naranja | El color depende de la columna. En H: rosado, verde, sin relleno y naranja. En S: rosado (PO copiado) y morado claro (PO reemplazado). En la fila: naranja (nueva) y amarillo (alarma de Daniel). Hay un celeste sin explicar. Daniel llama «moraditos» a los que no tienen recibo | [H 8], [H 13], [V 34:09], [V 41:15] | Explícito; el celeste y los «moraditos», Por confirmar (P-54) |
| 8 | Causa del falso pendiente: el recibo tenía la fecha de carga y un nombre distinto al del banco (sección 3) | Además, la regla del módulo: solo propone pareja dentro de dos días y con un puntaje mínimo. El asistente acepta tres días. El cargo estaba publicado | [H 11], [H 12] | Explícito; que explique la diferencia, Inferido |
| 9 | Tabla D del modelo: solo el falso pendiente | Hay otros errores del módulo: un identificador interno en la columna PO, cargos unidos a recibos de otro importe y partidas emparejadas sin recibo | [H 9], [16:08–16:09] | Explícito (pantalla) |
| 10 | Fecha, comercio, importe y PO por tarjetahabiente, con un resumen arriba y el detalle por mes | Más columnas (sección 6). El reporte conserva las notas a mano de Daniel. Ese día quedaron dos archivos: uno con fecha, del asistente, y otro sin fecha, editado a mano | [H 14] | Explícito |
| 11 | Frecuencia semanal o diaria [LLC L234] | El 21 hubo dos exportaciones y dos comparaciones: una en la mañana, desde la tarea de categorización, y otra en la tarde | [H 3], [H 6] | Explícito; la frecuencia de entrega, Por confirmar |
| 12 | Alcance: Inflight LLC, Inferido | El módulo tiene tres organizaciones y se exporta solo Inflight LLC | [H 1] | Explícito |
| 13 | Si el PO del libro es distinto, el asistente pregunta a Daniel (paso 6) | La pregunta trae cuatro salidas; si reemplaza, la celda queda en morado claro. El blueprint se contradice para las tarjetas con «Internal» [LLC L258] | [H 4], [V 25:57] | Explícito |
| 14 | Daniel vuelve a poner «la fila» en verde (paso 7) | Lo que vuelve a verde es la celda del importe, a mano y sin rastro. La próxima corrida puede volver a pasarla a naranja | [H 12], [H 13], [LLC L205], [LLC L239] | Explícito el cambio de color; que vuelva a naranja, Inferido |
| 15 | No figuraba | El CSV del módulo se renombra como procesado, igual que los del banco. El blueprint solo lo dice para los del banco [LLC L117] | [H 3], [H 6] | Explícito |

**Fuera de este expediente.** La [nota de la sesión del 21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md) también pone el reporte después de la revisión ([R2], pasos 4 y 5), y los [requisitos por reporte](../../02-entendimiento/requisitos-por-reporte.md) dicen que el asistente «marca cada fila con un color». Las dos chocan con los puntos 1 y 2. No se corrigen aquí.

## 9. Registro de validación

Lo valida Daniel, el Project Manager. Nada de este documento está validado todavía.

| Fecha | Quién | Qué se validó | Observaciones |
|---|---|---|---|
| — | — | Pendiente | — |

## 10. Lo que se necesita de cada rol

Los pedidos llevan el código de la [lista de pedidos del modelo de cada proceso](../../02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22). Los dolores D1 a D8 están en el [modelo](2-modelo.md#6-dónde-duele).

| Código | A quién | Qué | Para qué |
|---|---|---|---|
| PM-1.1 | Project Manager | Validar este modelo. | Pasar de la fase 1: [registro de validación](#9-registro-de-validación) y P-T10-07 |
| PM-1.2 | Project Manager | Compartir la tarea de conciliación y la skill de categorización con sus reglas. | Saber dónde vive la lógica de los pasos «Antes», 3 y 4 (D7) |
| PM-1.3 | Project Manager | Escribir qué significa cada color y cada nota del libro. | Cerrar las reglas R-05 a R-08 y la pregunta P-54 |
| PM-1.4 | Project Manager | Libro y carpeta Missing Receipts en una unidad compartida, un archivo por día. | Que el libro no dependa de su Drive y que haya un solo reporte vigente (D6) |
| TI-1.1 | Equipo de TI | Exportación de solo lectura del ERP con el número de PO real. | Quitar la exportación manual del paso 1 y el identificador interno de la columna PO (D5) |
| TI-1.2 | Equipo de TI | El reporte por titular generado desde el ERP. | Lo que Daniel ya pidió (sección 6); P-47 |
| TI-1.3 | Equipo de TI | Corregir el emparejamiento: fecha del recibo, nombre y margen de 2 días. | Que el módulo no dé por faltantes recibos que están (pasos 6 a 8, D1) |
| TI-1.4 | Equipo de TI | Atender la lista «For IT». | Paso 4b (D4 y D5) |
| G-1.1 | Gerente | Frecuencia, medio, columnas y meses del reporte. | Cerrar el paso 10, P-T10-05 y [P-55](../../01-contexto/preguntas-abiertas.md) |

## 11. Trazabilidad de las fichas

Las 18 fichas del documento de capturas del proceso 1 y dónde quedó cada una.

| Ficha | Paso o sección donde quedó |
|---|---|
| 1 | Paso Inicio; sección 1 (la pregunta y la ventana de meses) |
| 1.1 | Paso 1 (elegir Inflight LLC); sección 1 (alcance: tres organizaciones); modelo, tabla F (estados en pantalla) |
| 1.2 | Paso 1; sección 8, fila 11 (dos exportaciones); dolor D5 del modelo |
| 1.3 | Paso 2 (carpeta `ERP CSV`) |
| 1.4 | Pasos 2 y 4 (renombre del CSV); sección 8, fila 15 |
| 1.5 | Pasos 3, 3a y 3b; reglas R-01 a R-03; dolor D7 del modelo |
| 1.5 (segundo) | Paso Antes; sección 8, fila 5 (dos tareas) |
| 1.6 | Paso Antes; modelo, tabla G (naranja de fila nueva y amarillo) |
| 6.1 (sin nota) | Paso 3 (la comparación de la mañana, desde la tarea de categorización); sección 8, fila 11 |
| 1.7 | Paso Antes; sección 5 (la conciliación no es una skill); dolor D7 del modelo; pedido PM-1.2 |
| 1.8 | Pasos 4 y 4a; reglas R-04 a R-07 |
| 1.9 | Pasos 4b y 5; pedido PM-1.4 (dónde vive el libro) |
| 2 | Paso 4a; reglas R-05 a R-08; paso 7n (D8); modelo, tabla G |
| 2.2 | Paso 5a; regla R-05; sección 8, fila 2 |
| 2.3 | Paso 6; dolor D2 del modelo |
| 2.4 | Pasos 6a, 7 y 8; regla R-10; sección 3; dolores D1, D3 y D4 del modelo |
| 2.5 | Pasos 9a y 9; regla R-12; dolor D6 del modelo |
| 2.6 | Paso 10 y Fin; paso 4a (qué cuenta el reporte); sección 6 (columnas); dolores D6 y D8 del modelo |
