---
tipo: entendimiento
estado: borrador
fecha: 2026-12-21
tarea: T10
---

# T10 — Informe de transacciones sin recibo: entendimiento

**Estado:** borrador · **Creado:** 2026-12-21 · **Contrastado con las transcripciones:** 2026-12-22

Expediente de la fase 1 de la [metodología](../../00-metodologia.md) para la tarea T10 del [inventario](../../02-entendimiento/inventario-de-tareas.md), dentro del ticket [IFCORE-619](../../02-entendimiento/IFCORE-619-levantamiento.md). Lo valida Daniel. La propuesta de los cuatro modelos está en [2-modelo.md](2-modelo.md).

## Para validar

1. **Qué es.** Un informe corto que lista, por tarjetahabiente, los cargos que todavía no tienen recibo en el módulo de gastos [N1]. — Explícito
2. **Quién lo pide y quién lo recibe.** Lo pide el Gerente y se le entrega a él [N11], [S 01:44]. — Explícito. El medio de entrega: Por confirmar.
3. **Cómo se hace hoy.** Daniel exporta los gastos del módulo en CSV; su asistente los cruza con el libro de Excel y marca lo pendiente. Daniel revisa los falsos pendientes uno por uno [51:43–52:18], [01:01:33], [16:01–16:05]. — Explícito
4. **Dónde está el trabajo.** Generar el informe es inmediato. Lo lento es contrastarlo con el módulo, porque el estado «sin recibo» del módulo todavía no es fiable [56:36], [59:05], [01:00:36]. — Explícito
5. **Lectura de las fuentes.** El cruce ya está automatizado por Daniel. Lo que falta no es el cruce, sino tres cosas: una regla escrita para el falso pendiente, no depender de que Daniel descargue el listado y que el módulo exporte el informe ([sección 5](#5-qué-está-resuelto-y-qué-no)). — Inferido
6. **Daniel confirma:** las preguntas de la [sección 7](#7-preguntas-para-daniel).

## Cómo leer este documento

- **Fuentes:**
  - `[N#]`: tramo de la [sesión del 2026-12-18](../../02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md).
  - `[mm:ss]` y `[hh:mm:ss]`: minuto de esa misma sesión;
  - `[16:01]` y las demás horas entre 15:39 y 17:14: hora del reloj de la [sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md). `[R2]` es su tramo sobre recibos. En la sesión del 18 no se cita ningún minuto entre 15:39 y 17:14, para no confundirlas;
  - `[S mm:ss]`: [sesión de observación del 2026-12-09](../../02-entendimiento/sesiones/2026-12-09-observacion.md);
  - `[LLC Lnn]`: línea del blueprint de Inflight LLC que envió Daniel. No se versiona y se leyó con los dígitos enmascarados;
  - P-xx remite a las [preguntas abiertas](../../01-contexto/preguntas-abiertas.md).
- **Etiquetas:** **Explícito** (se dijo o está escrito), **Inferido** (se deduce; se indica de qué) y **Por confirmar**.
- **Datos:** no hay cifras, números de tarjeta ni nombres de titulares.

## 1. Propósito y alcance

- **Para qué sirve.** Durante el paso al módulo de gastos, el Gerente sigue qué recibos faltan y de quién [S 02:25–02:58]. — Explícito
- **Alcance.** Las tarjetas de Inflight LLC, porque de esa compañía es el blueprint. — Inferido. La ventana de meses la fija Daniel y el asistente no la amplía por su cuenta [LLC L234]. — Explícito
- **Frecuencia.** Semanal o diaria, cuando Daniel lo pide [LLC L234]. La tarea llega en el correo diario del Gerente [S 01:00–01:44]. — Explícito
- **Relación con otras tareas.** El mismo cruce copia el PO del módulo al libro (T11). Es PR-02 en el [mapa de procesos](../../02-entendimiento/mapa-de-procesos.md). — Explícito

## 2. El proceso de hoy

```mermaid
flowchart LR
    gerentePide["El Gerente pide el informe"]
    leeModulo["Daniel exporta el CSV del módulo"]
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
| 2 | Daniel exporta todos los gastos del módulo en CSV y los deja en la carpeta de su asistente. El blueprint describe otra forma, leer el módulo con la sesión de Daniel, que no se usó en las sesiones del 18 ni del 21 | Daniel | [52:18], [16:01–16:03]; la otra forma, [LLC L244] | Explícito |
| 3 | Daniel cierra el Excel para que la edición no lo dañe | Daniel | [52:44], [16:03], [LLC L256] | Explícito |
| 4 | El asistente revisa lo ya marcado: lo que sigue sin recibo queda igual y lo que ya lo tiene cambia de color | Asistente | [LLC L237–L240] | Explícito |
| 5 | Empareja cada partida del módulo con una fila del libro: mismo importe, misma tarjeta y fecha con tres días de margen, la más cercana primero | Asistente | [LLC L246] | Explícito |
| 6 | Marca el importe de lo que no tiene recibo; si lo tiene, copia el PO. Si el PO del libro es distinto, pregunta a Daniel | Asistente | [LLC L248–L253], [16:04] | Explícito |
| 7 | Daniel revisa los pendientes que no son reales y avisa al equipo técnico para que mejore el módulo. Si sabe que el recibo está, vuelve a poner la fila en verde | Daniel | [01:01:33], [16:14–16:15] | Explícito |
| 8 | Sale un Excel agrupado por tarjetahabiente, con fecha, comercio, importe y PO, un resumen arriba y el detalle por mes. Cada informe se guarda como archivo nuevo, con la fecha del día | Asistente | [LLC L256], [16:20–16:21]; el archivo con fecha, [16:03] (pantalla) | Explícito |
| 9 | Se entrega al Gerente | Daniel | [59:59], [16:21] | Explícito; el medio, Por confirmar |

## 3. El falso pendiente

Es el centro del trabajo manual.

- El módulo muestra como «sin recibo» cargos que en el libro de Daniel ya tienen factura [01:00:09–01:00:36]. — Explícito
- Daniel no se fía del filtro del módulo y revisa caso por caso [59:59], [01:01:07–01:01:33]. — Explícito
- En los viajes pasa algo parecido: una compra y su reembolso en el mismo itinerario parecen cargos repetidos [20:56–22:28]. El módulo mostraba sin recibo dos cargos que, según Daniel, no existen; por eso no puede reclamarle a un compañero basándose solo en él [28:19]. — Explícito
- El asistente no decide estos casos. Respeta las marcas propias de Daniel y las lista [LLC L240], [LLC L254]. Si una fila verde vuelve a salir sin recibo en el módulo, la pasa a naranja para verla con Tecnología [16:07], [16:13]. — Explícito
- **Cómo sabe Daniel que un pendiente es falso.** En los casos vistos, porque la factura ya está en su libro [01:00:09] o porque recuerda haber subido el recibo y lo comprueba en el módulo [16:12–16:15]. — Explícito. No hay una regla escrita ni consta que sean las únicas señales ([P-T10-03](#7-preguntas-para-daniel)). — Por confirmar
- **Por qué falla el módulo.** El caso del 21 tenía el recibo cargado, pero con la fecha de carga y un nombre distinto al del banco [16:14–16:19]. — Explícito. Los recibos que no pasaron al migrar el módulo [12:27] son otra causa posible (P-56). — Inferido

## 4. Línea base

- Generar el informe desde el libro es cosa de menos de un minuto, según Daniel [56:36], [58:49]. — Explícito
- El tiempo se va en contrastar con el módulo [59:05]. — Explícito; cuánto, Por confirmar
- Las horas que Daniel mencionó no son línea base: explicaba mientras trabajaba. La línea base se mide aparte, como pide la metodología.

## 5. Qué está resuelto y qué no

| Parte | Estado hoy | Fuente | Etiqueta |
|---|---|---|---|
| Cruzar el módulo con el libro | Lo hace el asistente de Daniel | [LLC L246] | Explícito |
| Armar el listado por tarjetahabiente | Lo hace el asistente de Daniel | [LLC L256] | Explícito |
| Decidir si un pendiente es real | Manual, sin regla escrita | [01:01:07–01:01:33], [16:12–16:15] | Explícito |
| Leer el módulo sin Daniel | No existe: él descarga el CSV o deja su sesión abierta | [16:01–16:03], [LLC L244] | Explícito |
| Que el módulo exporte el informe | Daniel se lo pidió al equipo técnico | [59:05–59:19], [16:21] | Explícito; la fecha, Por confirmar (P-47) |

**Lectura:** una parte grande de T10 ya está automatizada por Daniel. Rehacer el cruce duplicaría su trabajo. «Automatizar una parte» o «no automatizar» son resultados posibles para esta tarea. — Inferido

## 6. Lo que Daniel propuso

Mientras el equipo técnico prepara la exportación, definir con Natalia la parametrización del informe: qué columnas y qué filas, para aplicarla después al módulo [59:32–59:47]. — Explícito

El blueprint ya nombra las columnas del informe actual: fecha, comercio, importe y PO, agrupado por tarjetahabiente [LLC L256]. El que mostró el 21 trae además el detalle por mes [16:21]. Falta confirmar si son las que quiere para la exportación. — Por confirmar

## 7. Preguntas para Daniel

| # | Pregunta | Para qué |
|---|---|---|
| P-T10-01 | ¿Las columnas de la exportación son las del informe de hoy (fecha, comercio, importe y PO, por tarjetahabiente), o cambiarías algo? | Dejar lista la parametrización que propusiste |
| P-T10-02 | **Respondida (2026-12-21):** lo descarga Daniel en CSV [16:01–16:03]. Queda confirmar si la lectura con su sesión abierta ya no se usa | El blueprint la describe |
| P-T10-03 | Reconoces un falso pendiente porque la factura está en tu libro o porque recuerdas haber subido el recibo. ¿Hay otras señales? | Escribir la regla |
| P-T10-04 | ¿Qué casos de falso pendiente se repiten más? | Saber si la regla cubre la mayoría |
| P-T10-05 | ¿Cómo le entregas el informe al Gerente y cada cuánto? | Cerrar el proceso |
| P-T10-06 | ¿Cuánto te toma el contraste con el módulo en una semana normal? | Línea base |
| P-T10-07 | ¿Me recorres tres o cuatro casos reales, uno de ellos raro? | Condición de validación de la fase 1 |

## 8. Registro de validación

| Fecha | Quién | Qué se validó | Observaciones |
|---|---|---|---|
| — | — | Pendiente | — |
