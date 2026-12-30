---
fecha: '2026-12-10'
tipo: modelo
estado: borrador
tarea: T4
validacion: pendiente
modelo: reglas
vigencia: respaldo
---

# T4 borrador de reglas y decisiones

## Naturaleza de las reglas

Explícito documental: RC-1 a RC-7 son reglas candidatas de la nota de observación, no el contenido auditado de los archivos MD. Sus citas se conservan en la tabla. La transcripción de esas reglas a condiciones de decisión es Inferida y pendiente de validación.

## Tabla de decisión

Entradas conceptuales propuestas: marca de procesado, relación temporal con el corte de la pestaña, descripción e historial, marca de revisión, tipo de movimiento y disponibilidad de recibo. Tipos técnicos, valores exactos y forma de comparación: Por confirmar en los archivos MD y formatos.

| ID | Etapa | Condición de entrada | Salida o acción candidata | Fuente y etiqueta documental | Ejemplo ficticio sin cifras |
| --- | --- | --- | --- | --- | --- |
| RC-1 | Selección | CSV sin marca de procesado | Seleccionarlo para procesar; uno ya marcado no se vuelve a seleccionar por esta regla | [S 11:35] — Explícito | Un archivo ficticio «pendiente» se selecciona; otro «procesado» no |
| RC-2 | Incorporación | Fecha de contabilización posterior al último corte de la pestaña correspondiente | Agregar la transacción a esa pestaña | [S 12:13] — Explícito | Un movimiento ficticio posterior al corte entra; uno con la misma fecha no cumple la condición documentada |
| RC-3 | Clasificación | Descripción existente en el historial con categoría y subcategoría | Repetir la categoría y subcategoría del antecedente | [S 12:34–12:49] — Explícito | «Comercio Ficticio Azul» tiene antecedente consistente: se propone esa misma clasificación |
| RC-4 | Señalización | Transacción nueva categorizada por el flujo, o elemento que Daniel quiere revisar | Naranja para lo nuevo categorizado; amarillo para revisión de Daniel | [S 13:06–13:27] — Explícito | Una fila ficticia nueva queda naranja; Daniel señala otra dudosa en amarillo |
| RC-5 | Conflicto con revisión | Nuevo cargo de un comercio previamente marcado en amarillo por Daniel | No reclasificar solo; preguntar si queda amarillo o naranja | [S 12:49–13:27] — Explícito, redacción exacta del MD Por confirmar | «Comercio Ficticio Ámbar» tiene antecedente amarillo: se consulta antes de cambiar su tratamiento |
| RC-6 | Informe relacionado | Gasto sin recibo en el ERP | Resaltar en morado | [S 04:19] — Explícito; pertenece al informe sin recibos, no se presume paso de T4 | Un gasto ficticio sin recibo aparece morado en ese informe; no se supone que se coloree igual en T4 |
| RC-7 | Desglose de nómina | Cargo de nómina cuyo detalle se conoce por historial | Desglosar en «ingreso neto» e impuestos, conservando la terminología de la nota | [S 23:37–24:17] — Explícito | Un cargo ficticio con antecedente de nómina se separa conceptualmente; sin antecedente no se inventan beneficiario ni reparto |

## Política de resolución propuesta

**Inferido — hipótesis de modelado, no política observada en el MD:** separar la decisión por etapa. Aplicar RC-1 al archivo y RC-2 a la incorporación; recolectar salidas compatibles de clasificación y señalización. No usar la primera fila coincidente como criterio.

Para colisiones de clasificación y colores, proponer prioridad de revisión humana (RC-5) sobre la repetición automática (RC-3/RC-4). El orden exacto, la persistencia de los colores y su resolución deben confirmarse con Daniel. RC-7 necesita una decisión de desglose distinta; RC-6 se evalúa en el informe relacionado. Fuente: marcas de cada regla y metodología, sección Tablas de decisión.

| Regla por defecto | Condición | Resultado | Fuente | Etiqueta |
| --- | --- | --- | --- | --- |
| SIN CLASIFICAR | Falta antecedente utilizable, hay contradicción o ninguna regla da una clasificación justificada | SIN CLASIFICAR → revisión manual | Metodología, Tablas de decisión; levantamiento, Criterio 2 | Inferido como propuesta para T4; no tiene marca S propia |

Ejemplo ficticio del caso por defecto: descripción «Comercio Ficticio Nuevo» sin historial ni aclaración; no asignar una categoría por suposición.

## Solapes, huecos y límites

| Caso | Tratamiento del borrador | Fuente y etiqueta |
| --- | --- | --- |
| Historial ambiguo o clasificación errónea | Revisar con Daniel, no resolver por coincidencia textual superficial | [S 16:17–16:46] — Explícito en el error; control propuesto Inferido |
| Antecedente amarillo junto con coincidencia histórica | Consulta de RC-5; precedencia propuesta, no validada | [S 12:49–13:27] — Inferido |
| Cargo de nómina sin detalle suficiente | No inventar el desglose; pedir explicación del antecedente | [S 21:02], [S 23:37–24:17] — Inferido |
| Fecha igual al corte o movimiento corregido | RC-2 solo describe posteriores; recuperación y duplicados Por confirmar | [S 12:13] |
| Reglas exactas y fórmulas | Obtener MD y plantilla; no deducir el algoritmo completo de la demostración | [S 50:29–51:07], [S 51:48–52:13], levantamiento — Por confirmar |

No se añaden expresiones regulares, puntuaciones, cálculos de nómina ni umbrales sin fuente.

## Fuentes y alcance

[S] remite a la [nota de observación](../../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md); se conservan sus marcas de tiempo. El [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md) aporta el alcance y los faltantes; la [metodología](../../../docs/00-metodologia.md) define la forma del modelo. Son documentos de trabajo: este borrador no acredita validación de Daniel.

Ver [pedido](../pedidos/2026-12-10-modelo-T4-categorizacion.md), [borradores de T4](t4-borradores.md) y [tablero](../../tablero.base). Los cambios de documentación se proponen en [el registro existente](../../pendientes-para-documentacion.md).
