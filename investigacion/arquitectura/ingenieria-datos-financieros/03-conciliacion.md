---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: "IFCORE-619 · Proceso 1 · conciliación de recibos por titular"
---

# 03 · Conciliar cargo por cargo

[Inicio](README.md) · [Siguiente · Power Query](04-power-query.md)

**Objetivo** · Separar el pendiente que declara el módulo, el que Daniel reporta y el que Finanzas valida. El resultado debe poder reconstruirse sin consultar al modelo de lenguaje. [Proceso observado](../../../docs/procesos/1-recibos-pendientes/2-modelo.md) · [Reglas de la prueba](../../../docs/procesos/1-recibos-pendientes/modelo-automatizado.md).

## Paso 1 · Definir el universo

Acordar compañía, tarjetas, titulares, tratamiento de gastos personales, periodo, zona horaria, hora de referencia y fecha de negocio. Pedir libro y reporte de esa misma versión. El módulo debe incluir los estados resueltos para investigar lo que aparece solo en el reporte. Tomar una compañía y una moneda por comparación con la herramienta actual. Si hay varias, generar comparaciones independientes.

## Paso 2 · Clasificar el módulo antes de sumar

Conservar literal y clasificación según [gastos_csv](../../../agente/procesos/gastos_csv.py). Aplicar la política de [pendientes_por_titular](../../../agente/procesos/reporte_gastos.py) y comparar después con la decisión de Daniel. La semántica final requiere P-47 y PM-1.3.

| Estado o condición | Tratamiento en la prueba | Resolución |
|---|---|---|
| `pending_receipt` / Waiting for the receipt | Pendiente bruto | Buscar evidencia y titular |
| `pending_charge` / Waiting for the charge | Recibo sin cargo, separado | Esperar el movimiento y revisar antigüedad |
| `matched` | Fuera del total | Sin adjunto verificable, marcar limitación. Si se demuestra contradicción, escalar |
| `amount_mismatch` | Revisión, fuera del total | Comparar importes y versiones |
| `updated_mismatch` | Diferencia aceptada, fuera | Conservar motivo y autorización |
| `matched_without_receipt` | Aceptado sin recibo, fuera | Identificar excepción por separado |
| `needs_review` | Revisión, fuera | Finanzas o Tecnología según causa |
| `dismissed` | Descartado, fuera | Preservar original |
| Desconocido | SIN CLASIFICAR → revisión manual | Avisar y resolver antes de aceptar el corte |

**Dos ajustes clave.** El servicio aparta de su total los casos previamente resueltos que vuelven a faltar cuando recibe el historial. El comparador base selecciona directamente `recibo == "falta"`. Conservar ambos conteos y el listado de reabiertos. No restarlos dos veces. Pagos de tarjeta, intereses y reembolsos se señalan aparte pero siguen en el recuento de prueba si el módulo los marca pendientes, hasta definir P-64. No presentar ese bruto como importe final de compras.

Los IDs repetidos en CSV pueden consolidarse con prioridad al estado más pendiente. A diferencia de la entrada paginada, el CSV puede conservar dos operaciones bajo ID conflictivo. Para el cierre exigir revisión de ese conflicto. Dos compras iguales sin ID siguen siendo dos hasta que se demuestre un duplicado.

## Paso 3 · Reconstruir la referencia de Daniel

1. Leer en copia el libro de categorización y registrar el color junto con su celda. Rosado en H indica faltante. Verde indica recibido o cerrado manualmente. Sin relleno puede ser un movimiento nuevo con soporte. Naranja en H requiere revisión de reapertura, en S puede indicar intervención sobre PO y en la fila entera puede indicar alta. Amarillo indica alerta según el lugar. Consultar la [tabla de colores](../../../docs/04-automatizacion/plataforma-de-datos/3-excel-y-power-query.md). Conservar las notas y separar anotación manual de regla.
2. Contrastar los rosados por titular y mes contra el reporte enviado. Las diferencias internas del libro son incidencias propias. No inferir el color desde un CSV. Registrar la clasificación con su origen antes de presentar en Excel.
3. Preparar una copia tabular de pendientes del reporte. Una fila por cargo, sin subtotales, cabeceras repetidas ni filas decorativas. Conservar una referencia a la fila de origen. Reconciliar la cantidad y magnitud por moneda con el reporte original antes de usar la copia.

## Paso 4 · Emparejar módulo, libro y reporte en ambos sentidos

| Comparación | Regla y evidencia | Límite |
|---|---|---|
| ERP ↔ hoja de tarjetas | Identificador común verificado cuando exista. En su defecto, importe exacto bajo el mismo sentido y moneda, tarjeta compatible, distancia máxima de tres días y fecha más próxima. Confirmar qué fecha corresponde a C o D | Post Date controla altas según la guía. No sustituir Txn Date por conveniencia. Un empate requiere revisión |
| ERP ↔ detalle Missing Receipts | [comparar_reporte._parejas](../../../agente/procesos/comparar_reporte.py) toma magnitud exacta, hasta tres días y terminación compatible si ambas existen. Primero menor distancia y después mismo titular. Asigna uno a uno | Solo diagnóstico. No contrasta moneda, admite tarjeta ausente y puede resolver empates por orden. Marcar colisiones y homónimos. Con solo totales, la causa es posible |
| Cargo ↔ recibo dentro del ERP | Ventana observada de dos días y puntuación del módulo | Explica posibles falsos pendientes. No reutilizar para el cruce externo |
| Cargo ↔ factura Adobe | [cruce_facturas.cruzar](../../../agente/procesos/cruce_facturas.py) usa alias de comercio, magnitud y moneda, con `−1 ≤ fecha_cargo − fecha_factura ≤ 3` días por defecto | Propuesta técnica pendiente de validación. No sustituye el estado del módulo |

Usar la unión de claves de ambos lados. Clasificar cada caso como común, solo ERP, solo Daniel o sin resolver. Registrar además diferencias de titular, PO, fecha, tipo y valor. Si el PO del módulo no es el código o contradice S, conservar ambas versiones y consultar a Daniel. Si un titular difiere, explicar la transferencia entre grupos incluso cuando el total global coincide.

## Paso 5 · Añadir Adobe después de identificar el cargo

- Partir de todos los pendientes, incluidos comercios distintos de Adobe. Para Adobe tomar únicamente facturas de cuentas con cobertura y relación de compañía comprobadas. Usar la fecha de factura, no la de descarga. Consultar las fechas de borde.
- El servicio respeta decisiones vigentes y descartes. Una coincidencia única en ambas direcciones es propuesta. Puede priorizar una cuenta con historial de la tarjeta entre varias candidatas. Marcar ese criterio para revisión humana. Un cargo sin moneda no se confirma. Varias posibilidades sin resolver, comercio dudoso, parciales y agrupaciones van a revisión.
- Conservar las facturas sin cargo en una lista auxiliar. Si la cuenta no terminó, indicar «sin cobertura». Si terminó y no hay coincidencia, indicar «sin candidata». Ninguna de las dos situaciones elimina el cargo.
- Distinguir evidencia disponible, pareja confirmada por persona, entrega verificada y recibo resuelto en el módulo. **El pendiente del ERP se mantiene hasta que el módulo cambie de estado**, incluso si se confirmó la pareja. Si Daniel cerró el caso antes, documentar la diferencia entre las dos fuentes.

## Paso 6 · Demostrar la concordancia

En cada compañía, corte y moneda, definir E y D como conjuntos de casos pendientes comparables del módulo y del reporte. C contiene las parejas verificadas, X los exclusivos del módulo e Y los exclusivos de Daniel. Si quedan casos ambiguos, mantenerlos identificados por lado sin forzar parejas y bloquear la aprobación.

| Control | Igualdad exigida |
|---|---|
| Cobertura | Apariciones recibidas = únicas + repeticiones idénticas, una vez resueltos los rechazos. En MCP, únicas = total anunciado |
| Estados | Partidas únicas del periodo = suma de estados mutuamente excluyentes, incluidos desconocidos. Los indicadores Adobe no son estados adicionales |
| Cantidades | E = C + X y D = C + Y en número de casos. Diferencia E − D = X − Y |
| Dinero | Suma ERP − suma Daniel = suma X − suma Y + suma de diferencias de valor de las parejas. Calcular sobre magnitudes comparables, conservando signos originales |
| Titular y mes | Suma de los grupos, incluidos los sin titular, igual al detalle de cada fuente. Repetir por tarjeta y mes. Explicar reasignaciones |
| Evidencia | Tras agregar Adobe al nivel de cargo, cantidad e importe ERP antes = después. Contar pares de documentos en otro indicador |
| Evolución | Pendientes previos + entradas − salidas ± cambios de alcance aprobados = pendientes actuales. Hacer el puente de cantidades e importes, incluyendo correcciones de valor separadas |

**No basta una diferencia neta de cero.** Verificar cada pareja y exigir cero diferencias sin explicar. Para declarar igualdad estricta también deben ser cero los exclusivos, desacuerdos de identidad y diferencias individuales. Para aceptar una excepción mantener el original y registrar responsable, motivo, evidencia, fecha y aprobación. Una explicación automática sigue siendo hipótesis.

## Paso 7 · Resolver y volver a publicar

Entregar a Daniel los exclusivos y las anomalías con contexto. Ejemplos de causas son hora de corte, otro periodo, reasignación de tarjeta, duplicado comprobado, recibo que el ERP no unió y soporte cerrado a mano. Tecnología revisa defectos del módulo. Finanzas decide tratamiento y PO. Reprocesar con la misma entrada y decisión versionada. Publicar aparte total del módulo, total de referencia y total aprobado con su puente de ajustes. Si falta evidencia para un ajuste, mantener la última publicación válida y fechar el borrador.
