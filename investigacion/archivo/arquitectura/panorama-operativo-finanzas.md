---
tipo: investigacion
tema: operaciones
estado: borrador
vigencia: respaldo
---

# Cómo llega el trabajo de Daniel y cómo se comprueba el resultado

> **Vigencia (2026-12-23).** Respaldo. Propone empezar por el caso bancario (T4), que está en pausa desde el 2026-12-21. El [orden de trabajo](../../../docs/00-inicio.md) cambió el 2026-12-22. Cómo se hace hoy cada proceso está en su expediente, enlazado desde el [inicio](../../../docs/00-inicio.md).

## Qué problema se intenta resolver

**Explícito.** La jornada de Daniel reúne encargos del correo, extractos bancarios, información de reservas y consultas a otras plataformas. Tiene proyectos del asistente para tareas concretas. En la sesión eligió archivos, inició flujos, revisó clasificaciones y consultó cuentas. Pidió que otra persona pudiera operar en su ausencia, conservar Excel en la etapa actual y aprovechar la plataforma existente. [Observación](../../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md) [S 01:00–01:24], [S 08:45–11:35], [S 13:43], [S 33:15–33:55], [S 49:47–52:54].

**Inferido.** La dependencia central es la coordinación que hace Daniel entre la petición, su evidencia, el procedimiento y la comprobación final. Un informe puede depender de otro resultado ya producido. Una automatización de extremo a extremo debe reconocer esas dependencias y dejar visible lo pendiente. [Mapa de flujos](../../../docs/02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) · [Lectura de las guías](../referencias/lectura-finanzas-daniel.md).

## La entrada tiene tres funciones

| Función | Ejemplo y efecto sobre el trabajo | Evidencia |
|---|---|---|
| Encargo | Un correo de prioridades puede pedir el informe de recibos. El encargo identifica la tarea. Los datos para resolverla se consultan en el Excel y el ERP. | Explícito · sesión [S 01:00–01:44], [S 03:29–04:53]. |
| Documento de trabajo | En T4, Daniel descarga los CSV, los deja en una carpeta y arranca el proyecto de categorización. El libro vigente determina contra qué movimientos comparar. | Explícito · sesión [S 09:49], [S 10:48], [S 11:02–12:13] · guía de la LLC, S04 líneas 113–118. |
| Aviso sobre un caso | Un correo o una notificación informa que se canceló un vuelo. Permite abrir el seguimiento. Para cerrarlo se necesita identificar el abono correspondiente. | Explícito · sesión [S 45:45–47:31]. |

**Por confirmar.** Natalia observó que Daniel reúne archivos y material del correo en su asistente. Para cada flujo falta precisar qué entrega manualmente, qué lee el asistente desde una carpeta o conexión, y qué responsable habilitaría una entrada compartida. El buzón que recibiría extractos sigue sin identificar en el mapa de accesos. [Mapa de accesos](../../../docs/02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) · observación comunicada por Natalia.

## Mapa de procesos y evidencia de cierre

| Proceso | Entrada → trabajo → salida | Qué acredita el resultado y qué queda pendiente | Respaldo |
|---|---|---|---|
| Registro bancario · T4 | Extracto y libro vigente → comparar, incorporar y categorizar → libro actualizado y lista de casos señalados. | Comparar las filas de entrada con la copia resultante y comprobar marcas previas. Pendientes la regla de tardíos y la verificación del motor y configuración que declara la guía. | Flujo Explícito · sesión [S 09:49–13:43], S04 líneas 64–87, 113–118. Prueba Inferida · [modelo operativo](../modelos/t4-lectura-operativa.md). |
| Seguimiento de recibos | Encargo y cargos de tarjeta → consultar estado del comprobante en el ERP → lista por tarjeta para Miki. | La lista registra qué cargos siguen sin soporte al consultar el ERP. Un cargo categorizado puede seguir pendiente de recibo. | Explícito · sesión [S 02:58], [S 03:29–04:53], S04 líneas 224–255. |
| Gastos de viaje por proyecto | Gastos categorizados y referencia de la orden → Daniel asigna gastos al proyecto y los agrupa → total de viaje que se cobra al cliente. | La asignación al proyecto determina qué se incluye. Por confirmar cómo resolver las asignaciones dudosas. | Explícito · sesión [S 04:53–07:46]. |
| Reservas y puntos · T6 | Reserva disponible en el portal → identificar vuelo y viajero → consultar si se acreditaron los puntos. | Se observó la lectura de reservas con sesión iniciada y la comprobación manual en la aerolínea. Por confirmar acceso autorizado y tratamiento de puntos ausentes. | Explícito · sesión [S 27:15–30:32], [S 37:45–39:26], [S 53:58–54:17]. |
| Devolución por vuelo cancelado · T9 | Aviso de cancelación e itinerario → localizar el cargo y el abono correspondiente → caso conciliado o pendiente. | El aviso abre el caso. El cotejo con el abono es el control descrito. Por confirmar el tratamiento de créditos y devoluciones parciales. | Explícito · sesión [S 45:01–47:31] · dudas del [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md). |
| Informes y otros trabajos | Ventas compara versiones del reporte. Caja combina saldos y cobros. Seguros mantiene un registro de pólizas. | Cada producto tiene fuentes, destinatarios y criterios propios. La guía de Droneview y el documento inmobiliario describen otras entidades. | Explícito · [inventario de documentos y procesos](../referencias/lectura-finanzas-daniel.md), S01–S04. |

## Cómo abordarlo por etapas

1. **Inferido · reconstruir un caso completo.** Para cada proceso anotar encargo, fuente recibida, acción de Daniel, acción del asistente, regla aplicable, destino y evidencia de cierre. Empezar por el caso bancario. Natalia recoge la secuencia, Daniel contrasta el resultado, Fabián identifica qué puede proveer la plataforma compartida. [Metodología](../../../docs/00-metodologia.md) · [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md).
2. **Inferido · reproducir T4 con datos ficticios.** Partir de una carpeta acordada, un CSV, el libro inicial y el resultado esperado. Por cada movimiento dejar origen, regla o causa de exclusión, fila resultante o excepción. La aceptación debe distinguir un lote procesado de un pendiente aún por conciliar. [Selección técnica y pruebas](t4-tecnologia-por-operacion.md).
3. **Inferido · trasladar la operación al entorno compartido.** Evaluar primero el motor existente, la fuente del ERP y la entrega de informes. Definir quién administra el flujo, qué puede publicarse automáticamente y qué ocurre con las excepciones. Una lectura de correo futura requiere acotar buzón, tipos de mensaje, titular y permisos. [Flujos y accesos](../../../docs/02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) · [selección técnica](t4-tecnologia-por-operacion.md).

**Por confirmar · primera prueba de entendimiento.** Ante un encargo ficticio, ¿puede otra persona identificar qué archivo usar, qué proceso ejecutar, dónde verificar el resultado y qué quedó pendiente, sin preguntarle a Daniel? Esta prueba recoge su objetivo de continuidad y precede a la elección de nuevas integraciones. [Observación](../../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md) [S 33:55], [S 52:38–52:54].
