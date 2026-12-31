---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · diseño de datos financieros
---

# Base central · Ingeniería del proceso 1

[Volver al mapa de Finanzas](../README.md) · [Alcance de T10](../../../../docs/procesos/1-recibos-pendientes/modelo-automatizado.md) · [Modelo compartido](../../../../docs/04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md)

**Qué se entrega** · Diseño de referencia y prueba ejecutable en PostgreSQL para revisar pendientes por titular. Un corte reúne tres proyecciones controladas. ERP y Daniel aportan sus pendientes. Adobe respalda cargos identificados. Cada operación pesa una sola vez. Los documentos y movimientos resueltos quedan en sus sistemas de origen y se trazan por referencia.

**Qué está decidido** · La ficha 8 conserva la captura multicuenta, accesos, memoria, reintentos y entrega. Datos valida cobertura, correspondencias, importe y trazabilidad desde esa entrega hasta Excel. La API directa de QuickBooks queda en el proceso 2. [Contratos de origen](../01-fuentes-y-contratos.md). El catálogo común incluye compañía y referencia opcional al realm. No se copian los recuentos del mayor como si fueran gastos.

**Qué se propone** · Una base de referencia para un único entorno con muchas compañías. El prototipo acepta solo concordancia estricta. Ninguna aprobación humana anula un descuadre. La opción de cierres con ajustes del [modelo anterior](../03-conciliacion.md) queda pendiente de reglas aprobadas y de una versión específica. La ubicación definitiva depende de [P-69](../../../../docs/01-contexto/preguntas-abiertas.md). Sin despliegue ni migración de registros.

| Punto | Entrega | Pregunta que permite responder |
|---|---|---|
| 1 | [Diccionario y correspondencias](01-diccionario.md) | ¿Qué representa cada campo y quién lo proporciona? |
| 2 | [Diagrama y cardinalidades](01-diccionario.md#relaciones) | ¿Por qué dos PDF no duplican un gasto? |
| 3 | [Modelo físico](sql/01-modelo.sql) y [controles SQL](sql/02-control.sql) | ¿Qué se impide guardar o publicar? |
| 4 | [Carga incremental y recuperación](02-operacion.md) | ¿Qué ocurre si se repite o falla una corrida? |
| 5 | [Contraste financiero](03-calidad-y-auditoria.md) | ¿Qué partidas explican cada diferencia? |
| 6 | [Consumo desde Excel](04-excel.md) y [consulta M](control-publicado.pq) | ¿Qué corte se está mostrando? |
| 7 | [Auditoría y pruebas](03-calidad-y-auditoria.md) y [ensayo SQL](sql/03-pruebas.sql) | ¿Qué se verificó y quién autorizó el resultado? |

## Lectura para la reunión

En el ensayo, el primer cierre da dos cargos por USD 100, uno con factura vinculada. En el segundo, Daniel y ERP siguen mostrando USD 100, pero una operación desaparece de un lado y otra entra. El control detecta las dos filas y conserva el primer cierre. En el tercero, la entrada cambia después de la evaluación. Se vuelve a comprobar antes de publicar y se rechaza. Son casos inventados.

## Bitácora y procedencia

31 de diciembre de 2026 · Solicitud de Natalia de desarrollar los siete puntos en paralelo con la ficha 8. Contraste con el [inicio del proyecto](../../../../docs/00-inicio.md), [decisiones previas del modelo](../02-modelo-central.md), [matriz de validación](../05-validacion.md) y prioridades de operación de la ficha local. Se añadieron objetos de calidad y un registro de cierres. En esta referencia las apariciones quedan congeladas al sellar la revisión, sin duplicarlas en otra tabla de publicación. Si cambia el formato de reporte, conservar además el archivo exacto y la versión de la consulta.

**Siguiente hito** · Validar contratos y alcance con Daniel y Tecnología. Probar un corte supervisado y sus diferencias antes de decidir si estas tablas se alojan en el ERP o en una base administrada. El ensayo no constituye aceptación del proceso real.
