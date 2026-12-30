---
fecha: '2026-12-10'
tipo: modelo
estado: borrador
tarea: T4
validacion: pendiente
modelo: control
vigencia: respaldo
---

# T4 borrador del modelo de control

## Controles documentados y frontera de T4

| Control | Quién lo aplica | Alcance | Fuente | Etiqueta |
| --- | --- | --- | --- | --- |
| Revisar cada transacción nueva categorizada y corregir errores | Daniel | T4 | [S 13:43], [S 16:17], [S 16:17–16:46] | Explícito |
| Señalar en amarillo lo dudoso para volver a revisarlo | Daniel | T4 | [S 13:06] | Explícito |
| Contrastar cargo de vuelo con recibo del itinerario | Daniel | T6, contexto relacionado; no se añade como paso de T4 | [S 29:33–30:32] | Explícito |
| Comparar importe cancelado con el abono | Daniel | T9, contexto relacionado | [S 47:31] | Explícito |
| Consultar el tratamiento de un comercio antes marcado amarillo | Flujo y Daniel | T4; mecanismo exacto por confirmar | [S 12:49–13:27] | Explícito documental, MD Por confirmar |

## Excepciones de la nota de observación

| Excepción | Alcance | Frecuencia documentada | Tratamiento disponible o pendiente | Fuente y etiqueta |
| --- | --- | --- | --- | --- |
| Descripción ambigua: comida/gasolina, tiquete/servicios de vuelo | T4 | Vista en sesión; frecuencia Por confirmar | Daniel revisa y corrige | [S 16:17–16:46] — Explícito |
| Cargo de nómina sin detalle en extracto | T4 | Recurrente, Inferido en la nota | Uso del historial; manejo sin antecedente Por confirmar | [S 21:02], [S 23:37–24:17] — Explícito en la excepción |
| Transacción de proyecto sin recibo ni PO | Relacionado | Frecuente durante transición, Inferido en la nota | Asignación manual descrita fuera de T4; no se presume regla automática | [S 04:53–05:09] — Explícito en la excepción |
| Compra de Expedia por cuenta personal | T6 relacionado | Por confirmar | Titularidad y autorización Por confirmar | [S 30:32–31:01] |
| Código de aerolínea enviado al correo de otra persona | T6 relacionado | Por confirmar | Responsable y acceso delegado Por confirmar; no solicitar códigos | [S 31:01–31:26] |
| Vuelo cancelado por reembolsar | T9 relacionado | Por confirmar | Conciliar con abono; no cambiar T4 por esa excepción | [S 45:01–46:56], [S 47:31] |

## Autonomía observada y controles aún no establecidos

| Etapa | Papel documentado | Qué no se puede afirmar | Fuente y etiqueta |
| --- | --- | --- | --- |
| Iniciar y preparar entradas | Daniel descarga e inicia | Que exista programación o acceso bancario autónomo | [S 09:49], [S 10:48], [S 11:02] — Explícito; automatización adicional Por confirmar |
| Selección e incorporación | El flujo toma CSV nuevo y agrega posteriores al corte | Que haya deduplicación general, transacción atómica o copia de seguridad | [S 11:35], [S 11:55–12:13] — Explícito; garantías Por confirmar |
| Clasificación | Repetición por historial y marcas | Que el resultado quede aprobado sin Daniel | [S 12:34–12:49], [S 13:27], [S 13:43] — Explícito |
| Desglose | Daniel conoce el antecedente de nómina | Que una API del proveedor ya funcione o resuelva todos los cargos | [S 21:02], [S 21:28–23:37], [S 23:37–24:17] — Por confirmar respecto a la API |
| Recuperación | La nota no describe apagado, rollback ni reanudación | Procedimientos de respaldo, restauración y repetición segura | Sin marca S propia; contraste con las etapas citadas y metodología — Por confirmar |

Inferido — hipótesis para control futuro: detener y conservar el caso ante un dato no sustentado, evitar reintentos de escritura hasta conciliar efectos y definir retorno al proceso manual. No son controles ya observados. Fuente: metodología, modelo de control y reversibilidad.

## Fuentes y alcance

[S] remite a la [nota de observación](../../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md); se conservan sus marcas de tiempo. El [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md) aporta el alcance y los faltantes; la [metodología](../../../docs/00-metodologia.md) define la forma del modelo. Son documentos de trabajo: este borrador no acredita validación de Daniel.

Ver [pedido](../pedidos/2026-12-10-modelo-T4-categorizacion.md), [borradores de T4](t4-borradores.md) y [tablero](../../tablero.base). Los cambios de documentación se proponen en [el registro existente](../../pendientes-para-documentacion.md).
