---
tipo: entendimiento
estado: borrador
fecha: 2026-12-21
tarea: T10
---

# T10 — Informe de transacciones sin recibo: entendimiento

**Estado:** borrador · **Creado:** 2026-12-21

Expediente de la fase 1 de la [metodología](../../00-metodologia.md) para la tarea T10 del [inventario](../../02-entendimiento/inventario-de-tareas.md), dentro del ticket [IFCORE-619](../../02-entendimiento/IFCORE-619-levantamiento.md). Lo valida Daniel. La propuesta de los cuatro modelos está en [2-modelo.md](2-modelo.md).

## Para validar

1. **Qué es.** Un informe corto que lista, por tarjetahabiente, los cargos que todavía no tienen recibo en el módulo de gastos [N1]. — Explícito
2. **Quién lo pide y quién lo recibe.** Lo pide el Gerente y se le entrega a él [N11], [S 01:44]. — Explícito. El medio de entrega: Por confirmar.
3. **Cómo se hace hoy.** El asistente de Daniel lee el módulo, lo cruza con el libro de Excel y marca lo pendiente. Daniel revisa los falsos pendientes uno por uno [N9], [LLC L232–L256]. — Explícito
4. **Dónde está el trabajo.** Generar el informe es inmediato. Lo lento es contrastarlo con el módulo, porque el estado «sin recibo» del módulo todavía no es fiable [N9], [N11]. — Explícito
5. **Lectura de las fuentes.** El cruce ya está automatizado por Daniel. Lo que falta no es el cruce, sino tres cosas: una regla escrita para el falso pendiente, no depender de la sesión de Daniel y que el módulo exporte el informe ([sección 5](#5-qué-está-resuelto-y-qué-no)). — Inferido
6. **Daniel confirma:** las preguntas de la [sección 7](#7-preguntas-para-daniel).

## Cómo leer este documento

- **Fuentes:**
  - `[N#]`: tramo de la [sesión del 2026-12-18](../../02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md). La transcripción solo conserva marcas de tiempo en los dos primeros tramos;
  - `[S mm:ss]`: [sesión de observación del 2026-12-09](../../02-entendimiento/sesiones/2026-12-09-observacion.md);
  - `[LLC Lnn]`: línea del blueprint de Inflight LLC que envió Daniel. No se versiona y se leyó con los dígitos enmascarados;
  - P-xx remite a las [preguntas abiertas](../../01-contexto/preguntas-abiertas.md).
- **Etiquetas:** **Explícito** (se dijo o está escrito), **Inferido** (se deduce; se indica de qué) y **Por confirmar**.
- **Datos:** no hay cifras, números de tarjeta ni nombres de titulares.

## 1. Propósito y alcance

- **Para qué sirve.** Durante el paso al módulo de gastos, el Gerente sigue qué recibos faltan y de quién [S 02:25–02:58]. — Explícito
- **Alcance.** Solo las tarjetas de Inflight LLC; la ventana de meses la fija Daniel y el asistente no la amplía por su cuenta [LLC L234]. — Explícito
- **Frecuencia.** Semanal o diaria, cuando Daniel lo pide [LLC L234]. La tarea llega en el correo diario del Gerente [S 01:00–01:44]. — Explícito
- **Relación con otras tareas.** El mismo cruce copia el PO del módulo al libro (T11). Es PR-02 en el [mapa de procesos](../../02-entendimiento/mapa-de-procesos.md). — Explícito

## 2. El proceso de hoy

```mermaid
flowchart LR
    gerentePide["El Gerente pide el informe"]
    leeModulo["Lee el listado del módulo"]
    cruzaLibro["El asistente lo cruza con el libro"]
    marcaPendiente["Marca lo que sigue sin recibo"]
    esReal{"¿El pendiente es real?"}
    descartaFalso["Descarta el falso pendiente"]
    avisaEquipo["Avisa al equipo técnico"]
    listadoTitular["Listado por tarjetahabiente"]
    entregaGerente["Entrega al Gerente"]
    gerentePide -->|"Inicia"| leeModulo
    leeModulo -->|"Entrega partidas"| cruzaLibro
    cruzaLibro -->|"Empareja"| marcaPendiente
    marcaPendiente -->|"Revisa uno por uno"| esReal
    esReal -->|"No"| descartaFalso
    descartaFalso -->|"Reporta el caso"| avisaEquipo
    esReal -->|"Sí"| listadoTitular
    listadoTitular -->|"Guarda con fecha"| entregaGerente
```

| Paso | Qué pasa | Quién | Fuente | Etiqueta |
|---|---|---|---|---|
| 1 | El Gerente pide el informe, o Daniel lo corre por su cuenta | Gerente, Daniel | [S 01:44], [LLC L234] | Explícito |
| 2 | Se lee el módulo. Hay dos versiones: el asistente lo lee con la sesión de Daniel por una consulta de solo lectura, y Daniel dijo que descarga el listado | Asistente o Daniel | [LLC L244], [N9] | Explícito; cuál es la vigente, Por confirmar |
| 3 | Daniel cierra el Excel para que la edición no lo dañe | Daniel | [N9], [LLC L256] | Explícito |
| 4 | El asistente revisa lo ya marcado: lo que sigue sin recibo queda igual y lo que ya lo tiene cambia de color | Asistente | [LLC L237–L240] | Explícito |
| 5 | Empareja cada partida del módulo con una fila del libro: mismo importe, misma tarjeta y fecha con tres días de margen, la más cercana primero | Asistente | [LLC L246] | Explícito |
| 6 | Marca el importe de lo que no tiene recibo; si lo tiene, copia el PO | Asistente | [LLC L248–L253] | Explícito |
| 7 | Daniel revisa los pendientes que no son reales y avisa al equipo técnico para que mejore el módulo | Daniel | [N9] | Explícito |
| 8 | Sale un Excel agrupado por tarjetahabiente, con fecha, comercio, importe y PO, y un resumen arriba. Se guarda con la fecha del día | Asistente | [LLC L256], [N11] | Explícito |
| 9 | Se entrega al Gerente | Daniel | [N11] | Explícito; el medio, Por confirmar |

## 3. El falso pendiente

Es el centro del trabajo manual.

- El módulo muestra como «sin recibo» cargos que en el libro de Daniel ya tienen factura [N9]. — Explícito
- Daniel no se fía del filtro del módulo y revisa caso por caso [N9]. — Explícito
- En los viajes pasa algo parecido: una compra y su reembolso en el mismo itinerario parecen recibos repetidos, y Daniel dice que sin certeza no puede reclamarle a un compañero [N6]. — Explícito
- El asistente no decide estos casos: respeta las marcas propias de Daniel en el libro y solo las lista [LLC L240], [LLC L254]. — Explícito
- **Cómo sabe Daniel que un pendiente es falso:** Por confirmar. No hay una regla escrita ([P-T10-03](#7-preguntas-para-daniel)).

## 4. Línea base

- Generar el informe desde el libro es inmediato, según Daniel [N11]. — Explícito
- El tiempo se va en contrastar con el módulo [N11]. — Explícito; cuánto, Por confirmar
- Las horas que Daniel mencionó no son línea base: explicaba mientras trabajaba. La línea base se mide aparte, como pide la metodología.

## 5. Qué está resuelto y qué no

| Parte | Estado hoy | Fuente | Etiqueta |
|---|---|---|---|
| Cruzar el módulo con el libro | Lo hace el asistente de Daniel | [LLC L246] | Explícito |
| Armar el listado por tarjetahabiente | Lo hace el asistente de Daniel | [LLC L256] | Explícito |
| Decidir si un pendiente es real | Manual, sin regla escrita | [N9] | Explícito |
| Leer el módulo sin la sesión de Daniel | No existe: depende de que él haya iniciado sesión | [LLC L244] | Explícito |
| Que el módulo exporte el informe | Daniel se lo pidió al equipo técnico | [N9], [N11] | Explícito; la fecha, Por confirmar (P-47) |

**Lectura:** una parte grande de T10 ya está automatizada por Daniel. Rehacer el cruce duplicaría su trabajo. «Automatizar una parte» o «no automatizar» son resultados posibles para esta tarea. — Inferido

## 6. Lo que Daniel propuso

Mientras el equipo técnico prepara la exportación, definir con Natalia la parametrización del informe: qué columnas y qué filas, para aplicarla después al módulo [N9]. — Explícito

El blueprint ya nombra las columnas del informe actual: fecha, comercio, importe y PO, agrupado por tarjetahabiente [LLC L256]. Falta confirmar si son las que quiere para la exportación. — Por confirmar

## 7. Preguntas para Daniel

| # | Pregunta | Para qué |
|---|---|---|
| P-T10-01 | ¿Las columnas de la exportación son las del informe de hoy (fecha, comercio, importe y PO, por tarjetahabiente), o cambiarías algo? | Dejar lista la parametrización que propusiste |
| P-T10-02 | ¿Hoy el listado del módulo lo lee tu asistente o lo descargas tú? | Hay dos versiones en las fuentes |
| P-T10-03 | Cuando un pendiente es falso, ¿cómo lo reconoces? ¿Siempre es porque la factura ya está en tu libro? | Escribir la regla |
| P-T10-04 | ¿Qué casos de falso pendiente se repiten más? | Saber si la regla cubre la mayoría |
| P-T10-05 | ¿Cómo le entregas el informe al Gerente y cada cuánto? | Cerrar el proceso |
| P-T10-06 | ¿Cuánto te toma el contraste con el módulo en una semana normal? | Línea base |
| P-T10-07 | ¿Me recorres tres o cuatro casos reales, uno de ellos raro? | Condición de validación de la fase 1 |

## 8. Registro de validación

| Fecha | Quién | Qué se validó | Observaciones |
|---|---|---|---|
| — | — | Pendiente | — |
