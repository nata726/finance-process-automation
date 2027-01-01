---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · ingesta de datos financieros
---

# 02 · Cargar, revisar y recuperar

[Inicio](README.md) · [Paso anterior](01-entradas.md) · [SQL de entrada](sql/01-ingesta.sql) · [Ejemplo completo](pruebas/ejemplo.py) · [Prueba](03-prueba.md)

## 1. Preparar una entrega reproducible

El integrador arma los dos mensajes a partir de las proyecciones de [adaptadores.py](adaptadores.py). Las referencias de evidencia deben poder resolverse en un almacén privado de Finanzas. La base recibe claves opacas, no nombres, archivos ni respuestas externas completas. La prueba suministra las correspondencias de forma explícita. El maestro real, el archivo de evidencias y el transporte hacia la base quedan por integrar.

| Parte de P1 | Campos obligatorios y procedencia |
|---|---|
| Cabecera | `version=v1`, `environment`, `batch`, `company`, `org`, `currency`, `scale`, `start`, `end`, `cutoff`, `revision`, `lots`. Una revisión positiva por compañía, moneda, periodo y corte |
| `lots` | Exactamente `ERP`, `DANIEL` y `ADOBE`. Cada uno declara `company`, `currency`, `ref` del manifiesto, `observed`, `expected`, `expected_minor`, `complete` y `rows`. Para Adobe el total de control monetario es nulo. Su importe se coteja por vínculo |
| ERP y reporte del Project Manager | `origin` es ID del ERP o referencia estable de la fila en esa versión del libro. `evidence` apunta al original y sus comprobaciones. `tx` identifica el caso dentro de la compañía. `holder` y `card` son claves del maestro o nulas. `day` es la fecha de la operación, `minor` su magnitud entera y `direction` su sentido |
| Adobe | `origin` identifica la factura en su cuenta, `evidence` apunta al expediente, `minor` es el total. `tx`, `erp_origin` y `relation` se entregan juntos o todos nulos. Una relación y una factura por cargo en esta versión. Pagos parciales o agrupados pasan a revisión |

**Contrato QB**. Enviar `version`, `environment`, `batch`, `company`, `realm`, `start`, `end`, `observed`, `catalog_size`, `total`, `bank_pending` nulo, `evidence` y `accounts` con `id`, `type` y `count`. Tipo es el código de cuenta del catálogo. El total de cabecera se repite en la vista. Sumar únicamente `posted_count` para un lote, sin acumular instantáneas sucesivas.

**Formato**. Fechas AAAA-MM-DD e instantes con segundos y zona explícita. Un importe de "10.70" y escala 2 da 1070. Sin redondeos implícitos ni conversión de divisas. IDs de 1 a 120 caracteres ASCII, inicial alfanumérica y resto alfanumérico o `._:-`. Si el ID nativo no cabe, asignar clave de correspondencia y conservar el original protegido. Ordenar filas por origen e IDs contables por ID antes de calcular la huella. Transportar enteros sin pérdida de precisión.

## 2. Preparar las referencias que necesita cada adaptador

- ERP usa un mapa por ID y el reporte del Project Manager una lista en orden de fila. Cada referencia aporta `origen`, `evidencia`, `tx`, `titular`, `tarjeta`, `terminacion`, `fecha_origen`, `sentido` y `prueba_sentido`. El reporte agrega `titular_origen`, `comercio` y `minor_control`. Archivar la prueba de sentido detrás de `evidencia`. El código verifica presencia de referencia, la validez de la prueba corresponde al revisor.
- Adobe recibe un mapa por clave con `cuenta`, `numero`, `factura`, `evidencia` y `verificada`. Para vincular agrega `cargo`, `version_pareja`, `tx` y `relacion`. El número visible y la terminación de tarjeta no reemplazan la identidad económica.
- El responsable del corte comprueba que las fotos sean comparables a la hora acordada, aunque la captura termine después. Si una fuente no permite reconstruir el mismo instante, declarar `complete=false`. La base conserva las horas informadas y no puede demostrar sola que se usó el mismo corte.

## 3. Recibir una vez

En una base de ensayo vacía aplicar [modelo](../base-central/sql/01-modelo.sql), [controles](../base-central/sql/02-control.sql) y luego [ingesta](sql/01-ingesta.sql) una sola vez. Declarar un único ambiente en `ingest.environment` y validar las correspondencias de `core`. Para el ensayo usar el [ejecutor en memoria](pruebas/comprobar.mjs), que prepara todo y lo descarta al terminar.

El controlador debe enlazar el parámetro JSON con el driver, sin interpolar texto. Cada llamada es independiente y atómica.

```sql
select ingest.load_p1(cast(:mensaje as jsonb));
-- En otra transacción para el proceso 2
select ingest.load_qb(cast(:mensaje as jsonb));
```

1. Las funciones validan forma, ambiente y correspondencias. `ingest.intakes` registra canal, lote, compañía, hora de recepción, usuario de base y huella SHA-256 del JSONB salvo `batch`. La huella identifica el mensaje recibido, no autentica la fuente.
2. La misma clave y el mismo contenido devuelven `repetido`. Reutilizar la clave con cambios falla. Presentar exactamente el mismo mensaje con otra clave también falla. Conservar horas, revisión, referencias y orden originales en un reintento. Cambiar esos campos altera la huella.
3. P1 registra publicación candidata, manifiestos, referencias originales, identidades y relaciones. Ejecuta seis controles con `run_id=ingesta-v1` y devuelve `candidato` aunque haya diferencias. QB verifica el desglose y devuelve `contable`. No hay sello automático.
4. Los errores estructurales revierten toda la llamada. Para operación se necesita registrar los intentos fallidos **fuera de esa transacción** en el seguimiento existente, con ID de intento, canal, lote, hora, clase de error y acción. Omitir contenido, datos personales y trazas con parámetros. No se implementó ese emisor en la prueba.

## 4. Revisar antes de publicar

```sql
select stream,batch,company,received_at,db_actor,digest
from ingest.intakes where batch=:lote;
select code,defects from quality.results
where pub=:publicacion and run_id='ingesta-v1' order by code;
select status,count(*) as casos,sum(erp_minor) as erp,sum(daniel_minor) as libro
from quality.contrast where pub=:publicacion group by status;
select account_id,account_type,posted_count,bank_pending
from reporting.vw_qb_posted_snapshot where batch=:lote;
```

| Control | Qué hacer si falla |
|---|---|
| Q01 · manifiestos | Identificar fuente incompleta. Reponer la extracción o aclarar qué cuentas se esperaban |
| Q02 · cantidades e importes | Comparar contra controles originales por fuente y moneda. Revisar exclusiones y escala |
| Q03 · identificación y sentido | Verificar titular, tarjeta, periodo y cargo frente a abono. Mantener desconocidos en revisión |
| Q04 · comparación bilateral | Investigar exclusivos y discrepancias de importe, tarjeta, titular, sentido o fechas separadas por más de tres días. La ventana es del modelo de referencia |
| Q05 · respaldo | Revisar facturas recibidas sin vínculo válido con la ficha 8 |
| Q06 · decisión | El revisor deja motivo y evidencia por cada cargo. Un corte sin cargos también queda bloqueado hasta definir el cierre vacío |

Revisar los [controles y el sello](../base-central/03-calidad-y-auditoria.md) con identidad separada. Solo después de registrar decisiones y repetir la evaluación con un identificador nuevo se permite sellar un resultado limpio. Consultar [Power Query](../base-central/04-excel.md) con el identificador de publicación y comprobar compañía, moneda, revisión y antigüedad. Las excepciones históricas de una evaluación inicial siguen trazadas.

## 5. Recuperación y paso a producción

- Ante caída de red después del envío, consultar el lote y repetir el mismo mensaje si quedó incierto. Si cambia la evidencia, conservar el candidato anterior y preparar una nueva revisión y lote. Nunca corregir filas selladas.
- Si falla el origen, mantener el último cierre visible con su fecha. Reanudar desde un corte íntegro. Si falla únicamente Excel, refrescar la vista ya publicada. Si falla QB, mantener P1 independiente.
- Antes de habilitar servicio, resolver P-69, aislar ambientes, definir respaldo y restauración probada, retención y accesos por compañía. El ensayo corre como propietario. Revocar funciones públicas no crea por sí solo la separación de permisos. Diseñar y probar una entrada restringida que impida al cargador escribir directamente, decidir o sellar. El consumidor requiere solo vistas autorizadas.
- Operar primero en paralelo al reporte manual de una compañía, moneda y periodo aprobados. El Project Manager contrasta filas, recuentos y montos. Registrar diferencias y decisión de aceptación. Una prueba ficticia satisfactoria no autoriza reemplazar el reporte.
