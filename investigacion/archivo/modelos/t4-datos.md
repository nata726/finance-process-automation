---
fecha: '2026-12-10'
tipo: modelo
estado: borrador
tarea: T4
validacion: pendiente
modelo: datos
vigencia: respaldo
---

# T4 borrador del modelo de datos

## Inventario de datos de la nota

Las filas conservan el inventario documental completo, distinguiendo lo propio de T4 de los procesos relacionados. No incorporan esos otros procesos al alcance de T4.

| Fuente | Transformación documentada | Destino | Alcance respecto a T4 | Fuente y etiqueta |
| --- | --- | --- | --- | --- |
| CSV bancarios de cuenta corriente y tarjetas | Filtrar por fecha, categorizar por historial y marcar color | Pestañas de cuenta corriente y tarjetas del Excel | Núcleo de T4 | [S 09:49–13:27] — Explícito |
| Excel financiero | Fórmulas | Pérdidas y ganancias, panel, previsión de caja e informe | Dependencias de salida de T4 | [S 15:06–15:28] — Explícito |
| ERP con transacciones con y sin recibo | Cruce con listado del Excel | Informe de transacciones sin recibo | Proceso relacionado; no se presume paso de T4 | [S 03:50–04:38] — Explícito |
| Transacciones con PO | Filtro por PO y suma por viaje | Reembolso de viaje por proyecto | Proceso relacionado | [S 06:58] — Explícito |
| Expedia, historial y recibos | Lectura por reserva | Cargo relacionado con vuelo, viajero y recorrido | T6; no entrada directa de T4 confirmada | [S 28:44–30:32] — Explícito |
| Cuentas de aerolíneas | Búsqueda del vuelo | Confirmación de puntos | T6 | [S 37:45–39:26] — Explícito |
| Avisos por correo de cancelación y notificaciones de Expedia | Cruce con cargos y abonos | Conciliación de reembolsos | T9; no habilita lectura de buzones | [S 46:10–47:31] — Explícito |

## Estructura del Excel según el levantamiento

| Elemento | Información disponible | Información pendiente | Fuente y etiqueta |
| --- | --- | --- | --- |
| Pestañas | Cuenta corriente y tarjetas | Nombres técnicos, rangos y estructura exacta | [S 11:55] — Explícito; detalle Por confirmar |
| Corte | Última fecha de contabilización de cada pestaña | Tipo, formato, zona horaria y tratamiento de fechas iguales o corregidas | [S 11:55–12:13], [S 12:13] — Explícito; detalles Por confirmar |
| Categorización | Categoría y subcategoría se repiten desde el historial | Catálogo, criterio de coincidencia, conflictos y normalización | [S 12:34–12:49] — Explícito; detalles Por confirmar |
| Dependencias | Fórmulas hacia pérdidas y ganancias, panel, previsión de caja e informe | Fórmulas, referencias y comportamiento exactos; plantilla sin datos | [S 15:06–15:28] — Explícito; detalles Por confirmar |
| Columnas adicionales | El levantamiento menciona comercio, país y PO | Lista completa, formatos y obligatoriedad | Fila del Excel del levantamiento: [R 31:34], no tiene marca S equivalente — Explícito documental; detalle Por confirmar |
| Formatos de origen | CSV bancarios | Bancos, columnas, codificaciones y variantes; ejemplos sintéticos | [S 09:49]; fila de entradas del levantamiento — Por confirmar |

No se sustituye una marca R por una S inventada. El esquema completo de columnas y fórmulas no está disponible; las tablas anteriores no son un contrato de datos aprobado.

## Campos para el modelo futuro de datos

Inferido — hipótesis de representación basada en las dos tablas anteriores: describir fuente, campo, formato, transformación, destino, sensibilidad y comprobación cuando se reciba la plantilla. Sensibilidad propuesta: restringida para datos bancarios, nómina y viajes; clasificación formal y responsables por confirmar. No se guardan datos, cuentas ni cifras reales.

## Fuentes y alcance

[S] remite a la [nota de observación](../../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md); se conservan sus marcas de tiempo. El [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md) aporta el alcance y los faltantes; la [metodología](../../../docs/00-metodologia.md) define la forma del modelo. Son documentos de trabajo: este borrador no acredita validación de Daniel.

Ver [pedido](../pedidos/2026-12-10-modelo-T4-categorizacion.md), [borradores de T4](t4-borradores.md) y [tablero](../../tablero.base). Los cambios de documentación se proponen en [el registro existente](../../pendientes-para-documentacion.md).
