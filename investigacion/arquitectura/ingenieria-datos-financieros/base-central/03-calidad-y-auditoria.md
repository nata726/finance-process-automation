---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · diseño de datos financieros
---

# 03 · Calidad, auditoría y aceptación

[Índice](README.md) · [SQL de control](sql/02-control.sql) · [Casos de negocio](../05-validacion.md)

## Qué decide la base

La vista quality.contrast conserva ambos lados mediante unión externa completa por pub y tx. La identidad ya fue resuelta por el proceso de conciliación. Los importes de Finanzas se calculan sobre un solo lado. Las filas exclusivas y las discrepancias se muestran aunque sumen cero. Para cualquier cierre, las seis reglas deben tener cero defectos en la misma ejecución y seguir cumpliéndose al sellar.

| Regla | Unidad de defecto | Acción ante fallo |
|---|---|---|
| Q01 · integridad | Lotes ausentes, parciales o con recuento distinto del manifiesto | Revisar cobertura y registros con operación |
| Q02 · valor | Lados financieros cuya cantidad o suma de unidades menores no coincide con su control | Buscar omisiones, valor alterado o conversión incorrecta |
| Q03 · aptitud | Apariciones sin titular o tarjeta, fuera de periodo o sin sentido cargo demostrado | Daniel valida dirección, titular y periodo. No publicar abonos como cargos |
| Q04 · concordancia | Casos exclusivos o con distinto titular, tarjeta, valor, dirección o distancia de fecha superior a tres días | Revisar detalle con Daniel. La ventana aplica solo a la comparación ERP y libro. El servicio valida la de Adobe |
| Q05 · soporte | Facturas seleccionadas sin pareja acreditada | Revisar con el servicio. No obliga a que todo gasto sea Adobe |
| Q06 · autorización | Cargos ERP sin decisión acreditada y penalización si no hay cargos | No certificar un cero por ausencia de datos. Proponer control específico para cierre vacío verificado |

Los controles son deliberadamente estrictos para el piloto. La cobertura no se deduce de la ausencia de excepciones. El programa que prepara los lotes tiene que comprobar el origen, titular vigente, huellas, elegibilidad, correspondencia factura–recibo, sentido y autenticidad de la decisión. SQL verifica referencias y controles recibidos. Un manifiesto incorrecto generado desde el mismo archivo incompleto puede enmascarar pérdidas.

## Cómo reproducir la prueba

Usar una base PostgreSQL **vacía y desechable**, con conexión configurada por Tecnología. El primer script crea esquemas y tablas. El segundo añade funciones, vistas y disparadores. No ejecutar en la instancia del ERP ni sobre esquemas existentes. Desde esta carpeta, con un perfil local de prueba ya definido, ejecutar en orden.

```bash
psql -X -v ON_ERROR_STOP=1 -d p1_prueba -f sql/01-modelo.sql
psql -X -v ON_ERROR_STOP=1 -d p1_prueba -f sql/02-control.sql
psql -X -v ON_ERROR_STOP=1 -d p1_prueba -f sql/03-pruebas.sql
```

El [ensayo](sql/03-pruebas.sql) revierte sus filas al terminar. Para ejecutar las consultas de diagnóstico durante la prueba, situarlas antes de ROLLBACK en una copia temporal. El esquema permanece en la base desechable. En esta entrega se ejecutaron los tres archivos en memoria con PGlite, en una sesión aislada, sin servidores externos.

| Caso probado | Evidencia esperada y obtenida |
|---|---|
| P1, revisión válida | 2 cargos, 10.000 centavos USD, 1 vínculo Adobe. Se registra el sello |
| P2, sustitución de un cargo por otro del mismo importe | Q04 detecta 2 exclusivos. Se rechaza el sello y se conserva P1 |
| P3, fila añadida después del control | Se rechaza el sello basado en el resultado anterior. Q01 detecta 1 lote incorrecto |
| P3, evaluación E con defectos adicionales | Fallan los 6 controles. La prueba comprueba el número de reglas fallidas |
| Integridad | Rechazados origen duplicado, vínculo a otra compañía, escritura en corte sellado y borrado ordinario del historial |

## Consultar incidencias y reconstruir una decisión

```sql
select pub, run_id, code, defects, checked_at
from reporting.vw_exceptions where pub='P2' order by checked_at, code;

select pub, tx, erp_id, daniel_id, erp_minor, daniel_minor, status
from quality.contrast where pub='P2' and status<>'comun';

select s.pub,s.tx,s.src,s.origin_id,r.evidence_ref,b.batch_ref,
       a.invoice_ref,a.relation_ref,d.decision_ref,d.decided_by,d.decided_at
from finance.transaction_sources s
join raw.records r using(pub,src,origin_id)
join automation.extraction_batches b using(pub,src)
left join finance.reconciliations a using(pub,src,tx)
left join finance.decisions d using(pub,src,tx)
where s.pub='P1' and s.tx='T1';

select event_id,event_at,db_actor,entity,reference
from automation.audit_log where pub='P1' order by event_id;
```

El registro conserva inserciones confirmadas. Los fallos revertidos quedan fuera de la transacción. Registrar en operación intento, hora UTC, referencia de lote y causa depurada. Un resultado de calidad negativo se conserva confirmando la evaluación en una transacción independiente del intento de cierre. Las vistas de excepciones incluyen historia, por lo que hay que filtrar por ejecución.

## Accesos y límites antes de producción

| Perfil propuesto | Permitido | Prohibido |
|---|---|---|
| Ingesta | Presentar lotes y referencias de origen de su ámbito | Aprobar o sellar |
| Datos | Ejecutar controles y explicar casos | Cambiar decisiones de Finanzas |
| Finanzas | Confirmar evidencia y autorizar el cierre por identidad verificada | Alterar originales |
| Excel | Leer exportación aprobada de su compañía | Consultar tablas internas o publicar |
| Auditoría | Leer trazabilidad y resultados dentro del alcance autorizado | Modificar o borrar historial |

La maqueta se probó con un dueño técnico. No implementa el aprovisionamiento de roles ni el aislamiento de lectura por compañía. Antes del piloto, TI debe crear interfaces de escritura con permisos mínimos, separar aprobador y cargador, restringir la exportación por compañía, denegar DDL y TRUNCATE a usuarios operativos y bloquear inserciones directas en auditoría, resultados y sellos. Probar denegación entre compañías y restauración. Un disparador contra edición ordinaria no es una garantía contra el administrador. Conservar copia independiente del historial según política. Si se comparte usuario de servicio, db_actor identifica esa sesión y decision_ref debe acreditar a la persona. No guardar secretos ni respuestas de autenticación.

**Criterio de salida** · Verificar el [acta de T10](../05-validacion.md), resolver P-64, P-65, P-69, P-73 y P-74, aprobar los controles con Daniel, validar la actualización de Excel, probar concurrencia y recuperación. Sin esos pasos, el resultado se identifica como ensayo técnico.
