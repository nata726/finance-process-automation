---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · diseño de datos financieros
---

# 04 · Salida de la base a Excel

[Índice](README.md) · [Consulta de control](control-publicado.pq) · [Prueba anterior de tres fuentes](../04-power-query.md)

## Entrega propuesta

| Vista | Nivel | Uso |
|---|---|---|
| reporting.vw_execution_status | Última publicación sellada por compañía, moneda y periodo | Validar corte con el manifiesto. No reemplaza el monitoreo de sesiones |
| reporting.vw_missing_receipts | Un cargo aprobado por publicación | Detalle con titular, tarjeta interna, fecha, ambos valores y vínculo Adobe |
| reporting.vw_by_holder | Publicación, titular y mes de operación | Conteo, importe en unidades menores y subconjunto vinculado |
| reporting.vw_exceptions | Una regla fallida por ejecución | Revisión restringida por Calidad. No entregar todos los incidentes a Excel |

Las vistas de cierres solo exponen revisiones selladas. Los periodos pueden solaparse. El exportador debe seleccionar una sola publicación autorizada. El detalle de Daniel aún requiere enriquecer comercio, PO y notas desde las referencias aprobadas. Las consultas existentes del agente permanecen intactas.

## Preparar un archivo controlado

1. Resolver el ID exacto del cierre autorizado, compañía, periodo y moneda. Obtener el manifiesto aprobado independientemente. Proteger el archivo y entregar solo al destinatario habilitado.
2. Ejecutar una consulta parametrizada como la siguiente desde el exportador. Los parámetros representan publicación, compañía y moneda. Este ejemplo SQL no instala un exportador.

```sql
select v.*, b.expected as expected_rows, b.expected_minor as expected_sum
from reporting.vw_missing_receipts v
join automation.extraction_batches b on b.pub=v.pub and b.src='ERP'
where v.pub=:publicacion and v.company=:compania and v.currency=:moneda
order by v.tx;
```

3. Rechazar archivo vacío. Exportar con encabezados, UTF-8, delimitador coma, fechas ISO, instantes con zona y enteros sin separador de miles. Contrastar cantidad, suma y huella con el manifiesto antes de reemplazar el archivo privado. Conservar su versión. Excel no debe leer una carpeta con múltiples revisiones.
4. En un libro nuevo crear parámetros de texto pArchivoP1 con la ruta completa y pPublicacionP1 con el ID esperado del manifiesto. Crear una consulta en blanco llamada P1_Detalle. Pegar [control-publicado.pq](control-publicado.pq) en el editor avanzado y cargar como tabla. La consulta valida que el lote sea único, las filas e importes cuadren y no haya cargos repetidos.
5. Crear una referencia a P1_Detalle. Agrupar por pub, company, currency, scale, holder y mes derivado de day_tx. Contar filas y sumar erp_minor. Contrastar con vw_by_holder. Para presentar, dividir el total entre 10 elevado a scale. No sumar daniel_minor a erp_minor. Evitar redondeos de Excel para el control contable. Mantener en SQL la comparación exacta.
6. Mostrar fecha de corte, moneda y revisión junto al resumen. Al fallar una actualización, señalar el último cierre correcto y su fecha. Probar un archivo truncado, una publicación equivocada y una operación duplicada antes de habilitar el libro.

**Pendiente** · Ejecutar este archivo M en la edición de Excel de la empresa y confirmar los permisos. El CSV contiene los controles repetidos en cada fila, lo que no protege frente a una modificación simultánea del archivo y sus totales. El manifiesto independiente sigue siendo necesario.
