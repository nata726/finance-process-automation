---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · diseño de datos financieros
---

# 02 · Carga incremental, operación y recuperación

[Índice](README.md) · [Reglas previas de emparejamiento](../03-conciliacion.md) · [Sincronización del proyecto](../../../../docs/04-automatizacion/plataforma-de-datos/2-sincronizacion.md)

## Frontera de trabajo

La ficha 8 entrega referencias de corrida, cuenta, cobertura, documento, versión, entrega y decisión. El equipo de datos las consume en lectura. Un error de descarga se devuelve al responsable de operación. No se crea otro calendario, perfil de navegador, webhook, registro de accesos o mecanismo de reintentos.

La propuesta comparte una base por ambiente con varias compañías. Para el primer ensayo aislar una sola compañía, moneda y periodo. No cruzar ambientes. Los esquemas SQL son una referencia independiente para una base vacía. Antes de integrar, contrastar las tablas equivalentes del ERP y reutilizar las que cumplan las claves, historial, permisos y recuperación.

## Paso a paso propuesto

1. **Acordar el corte.** Finanzas fija tarjetas, compañía legal, moneda, mes, huso y hora de corte. Confirmar que el periodo concuerda con el instante local. Guardar la definición con el manifiesto. Una observación tardía no cambia retroactivamente la foto.
2. **Recibir las fuentes completas.** Conservar el original privado y su versión. Para ERP verificar total paginado, IDs, duplicados, filtros y estados antes de seleccionar pendientes. Para Daniel comprobar hoja, detalle, notas y total por titular. Para Adobe consolidar cuentas esperadas, intentadas, completas y faltantes. Cuenta sin terminar significa cobertura parcial. No copiar bases de ejecución a Git.
3. **Controlar la reducción.** Por cada fuente registrar total de entrada, duplicados, descartados por regla, resueltos, excepciones y pendientes comparables. Cuadrar cada partición con su original. Calcular expected y expected_minor desde el control de origen, independientemente de la tabla cargada. El total anunciado del MCP incluye estados ajenos al conjunto de pendientes. No usarlo directamente como expected.
4. **Resolver identidad y cambios.** Buscar por compañía, sistema, cuenta e ID estable. Conservar tx al cambiar una nota o el estado. Para filas sin ID usar candidatos con huella y ordinal. Revisar empates y registrar la equivalencia en la evidencia. Una compra que pasa a resuelta deja de aparecer en el nuevo conjunto de pendientes solo si hay una transición demostrable. Una desaparición sin motivo detiene la revisión.
5. **Reducir Adobe sin perder cobertura.** Incluir en la proyección de P1 una fila por factura pertinente al ámbito de los cargos, nunca una por PDF. Mantener candidatos no resueltos en el lote para que Q05 los detecte. Registrar facturas de otros periodos o de cargos ya resueltos como exclusiones justificadas en el manifiesto previo. Cero facturas pertinentes requiere cobertura comprobada.
6. **Cargar por diferencias.** Mantener el último lote aceptado por origen y cuenta. Cuando no hay cursor fiable, releer la foto completa y comparar IDs y versiones. Reutilizar identidades sin cambios. Insertar solo nuevas identidades en finance.transactions. Materializar cada revisión con todas sus apariciones, incluidas las que no cambiaron. Así un cambio incremental nunca deja incompleto el informe.
7. **Evitar repeticiones.** Calcular fuera del SQL una huella reproducible sobre ámbito, corte, reglas, versiones de origen, manifiestos, vínculos y decisiones ordenados por clave. Excluir horas de reintento. Buscar la publicación por clave única antes de insertar. Si ya existe y coincide, reutilizarla. Si está incompleta, verificar cada clave y contenido antes de añadir faltantes. No ignorar conflictos. Cambios de contenido exigen otra revisión.
8. **Validar y aprobar.** Tras cargar, ejecutar quality.evaluate con un ID nuevo por evaluación. Confirmar la transacción de resultados incluso si devuelve falso. Registrar alertas de bloqueo en el sistema de incidencias vigente. Finanzas comprueba casos y aprueba por referencia. El cierre verifica de nuevo bajo bloqueo de la publicación. Serializar cargas y cierres por ámbito y usar transacciones breves con aislamiento READ COMMITTED en el ensayo.
9. **Entregar.** Solo avanzar la referencia al último éxito después del sello. Exportar una publicación concreta a una ruta privada temporal. Verificar contenido y reemplazar la referencia visible en un único paso. La entrega externa la conserva la ficha 8.

## Escenarios de recuperación

| Suceso | Conducta y evidencia |
|---|---|
| Corte de conexión durante carga | Revertir la transacción parcial. Consultar el resultado por huella antes de repetir. El registro operativo conserva el fallo |
| Cuenta nueva o sin titular | Registrar incidencia antes de aprobar. No reasignar históricos a la persona actual |
| Archivo corregido o aprobación revocada | Invalidar la propuesta anterior en operación. Crear otra revisión con nueva referencia de evidencia y nueva aprobación |
| Error detectado después de cerrar | Detener distribución y mostrar explícitamente el último archivo autorizado. No borrar el sello. Emitir corrección con mayor revisión. La vista automática aún no admite retirar un cierre, resolver esa capacidad antes de producción |
| Carga histórica | Conservar cutoff original. Las vistas priorizan hora de corte y después revisión dentro del mismo periodo |
| Pérdida del servidor | Restaurar copia y referencias privadas en ambiente aislado. Comprobar claves, sellos, recuentos y totales por moneda contra últimos manifiestos. Autorizar retorno solo después de la revisión |

## Decisiones de infraestructura pendientes

P-69 determina si el ERP puede custodiar el histórico o si se necesita PostgreSQL administrado. Acordar con Tecnología custodio, respaldo, objetivo de pérdida y tiempo de recuperación, retención, exportación y separación de ambientes. Probar restauración y concurrencia antes de usar información real. Medir tiempos por volumen y revisar índices con los planes reales antes de particionar. No se ha creado un servidor, un cursor de producción ni una tarea programada.
