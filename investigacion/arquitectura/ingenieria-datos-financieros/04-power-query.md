---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: "IFCORE-619 · Proceso 1 · conciliación de recibos por titular"
---

# 04 · Del cruce a Excel con Power Query

[Inicio](README.md) · [Siguiente · comprobaciones y acta](05-validacion.md)

**Orden de uso** · A muestra el cruce de tres fuentes sin credenciales. B reproduce las dos consultas de recibos que ya están en el proyecto. C describe la primera comparación autorizada con Daniel. D define cómo conectar las salidas una vez exista una publicación común. Los ejemplos A y B son independientes.

## A · Ver una diferencia oculta en los totales

1. Abrir un libro vacío. Crear una consulta en blanco en el editor de Power Query, desde Datos → Obtener datos. En el editor avanzado, reemplazar el contenido por el texto completo de [ejemplo-control.pq](ejemplo-control.pq). Los nombres de menú pueden variar según la edición.
2. Nombrar la consulta `P1_Control_Demo`, aceptar, cerrar y cargar como tabla en una hoja nueva. La consulta contiene sus tres entradas ficticias y no lee archivos ni usa la red.
3. Revisar la columna `contraste`. Filtrar «Solo ERP» y «Solo Daniel». Volver a quitar el filtro para controlar los totales. Los números son centavos de USD. Un nulo indica ausencia de fila, nunca un cargo de valor cero.

| Caso | ERP | Daniel | Adobe | Qué explica |
|---|---:|---:|---|---|
| C01 | 2.000 | 2.000 | F01, dos PDF | Una factura y su recibo, un cargo que sigue pendiente |
| C02 | 3.500 | 3.500 | Sin fila | Pendiente común |
| C03 | 1.500 | 1.500 | Sin fila | Pendiente común |
| C04 | 3.000 | — | Sin fila | Solo ERP. Consultar cierre manual o diferencia de hora |
| C05 | — | 3.000 | Sin fila | Solo Daniel. Revisar cobertura y estado del módulo |

**Resultado esperado** · Cinco casos, cuatro pendientes por lado, tres comunes por USD 70, una diferencia de USD 30 en cada dirección. Ambos totales dan USD 100. T1 y T2 también cuadran en cantidad e importe. C04 y C05 son operaciones distintas ya identificadas en el ejemplo. Sumarlas a los tres comunes como si fueran cinco pendientes sería incorrecto.

4. En una copia de la consulta, sustituir el último `"C05"` de la tabla Daniel por `"C02"`. Debe fallar por caso repetido. Restaurar. Después intercambiar en Daniel los importes de C01 y C02. Deben aparecer dos parejas en revisión aunque el total no cambie.
5. El ejemplo ya trae una clave de caso resuelta, una publicación, una empresa y una moneda. Usa [Table.Group](https://learn.microsoft.com/es-es/powerquery-m/table-group) para reducir la evidencia a una fila por caso y [Table.NestedJoin](https://learn.microsoft.com/es-es/powerquery-m/table-nestedjoin) para unir cada origen al conjunto de claves. Conserva ambos importes. Los controles numéricos fijos solo pertenecen a la demostración. La clave ficticia no se puede deducir de los CSV actuales.

## B · Repetir la prueba de recibos del repositorio

Desde la raíz del repositorio, en la misma terminal y con el entorno del proyecto preparado. Usar un directorio privado nuevo para no tocar cortes anteriores. La [prueba existente](../../../agente/procesos/analitica/recibos/README.md) genera datos ficticios. No usa el libro de Daniel.

```bash
P1="$(mktemp -d "$HOME/PruebaRecibos-XXXXXXXX")" &&
uv run --project agente python agente/procesos/analitica/recibos/prueba_recibos.py --salida "$P1" corte 1
printf '%s\n' "$P1"
```

1. Conservar la carpeta indicada. En un **segundo libro vacío** crear una consulta en blanco por cada archivo de texto de su subcarpeta `consultas`. Abrir el editor avanzado y pegar primero `Recibos_Origen.txt` con nombre `Recibos_Origen` como conexión. Después cargar `Recibos_PorTitular.txt` con nombre `Recibos_PorTitular` como tabla. Guardar el libro como `Revision.xlsx` dentro de la carpeta indicada, separado del reporte generado por el programa.
2. Alternativa para mantener la ruta parametrizada en lugar de los textos generados. Definir parámetro de texto `pRutaRecibos` con la ruta absoluta a **ese** `actual.csv`. Pegar [Recibos_Origen.pq](../../../agente/procesos/analitica/recibos/Recibos_Origen.pq) y [Recibos_PorTitular.pq](../../../agente/procesos/analitica/recibos/Recibos_PorTitular.pq) en ese orden y con esos nombres. Elegir una sola modalidad.
3. Revisar la vista previa de origen. Debe leer UTF-8, coma, tipos con cultura en-US, IDs y tarjeta como texto, fechas como fecha e importe como decimal fijo. Comprobar 16 campos. Los primeros nueve son `id, fecha, mes, titular, tarjeta, comercio, po, importe, moneda`. Siguen `situacion, dias, antiguedad, fecha_corte, corte_id, esperadas, pendientes`.
4. Confirmar que la suma de Pendientes coincida con el corte y con la suma de los tres tramos. Generar el segundo corte con la misma carpeta.

```bash
uv run --project agente python agente/procesos/analitica/recibos/prueba_recibos.py --salida "$P1" corte 2
```

5. En Excel usar **Actualizar todo**, esperar que termine, confirmar la fecha, guardar el libro y contrastar la tabla guardada.

```bash
uv run --project agente python agente/procesos/analitica/recibos/prueba_recibos.py --salida "$P1" comprobar "$P1/Revision.xlsx"
```

La [función comprobar](../../../agente/procesos/analitica/recibos/prueba_recibos.py) busca los encabezados `titular` y `Pendientes` y compara recuentos por nombre. El origen rechaza vacío, número de filas distinto, ID repetido o cantidad de faltantes distinta de la declarada en la primera fila. El resumen filtra `Falta el recibo`, agrupa por nombre y calcula tramos 0–30, 31–60 y más de 60 días. **COINCIDE** en esta prueba no valida importes, decisiones, titular histórico ni libro original.

## C · Primer corte de Daniel, antes de conectar el libro

Con autorización, seguir la [prueba mínima de T10](../../../docs/procesos/1-recibos-pendientes/modelo-automatizado.md). Usar un archivo de gastos en formato de exportación del módulo, no el `actual.csv` de la consulta, y una copia del [reporte tabular](03-conciliacion.md) en su primera hoja con encabezado en la primera fila.

- Preferir `Titular, Fecha, Importe, Comercio, Tarjeta` con fecha ISO, cargos identificados y tarjeta como texto. Si solo hay `Titular, Pendientes`, informar «comparación de recuentos». La hoja no debe incluir fórmulas sin valores guardados.
- La plantilla siguiente requiere sustituir las tres rutas por ubicaciones privadas fuera del repositorio. No se ejecutó con datos reales.

```bash
make -C agente comparar EXPORTACION="/ruta/privada/modulo.csv" REPORTE="/ruta/privada/pendientes.xlsx" SALIDA="/ruta/privada/revision"
```

- Revisar `Resumen`, `Por titular` y `Diferencias` del resultado. En el [comparador](../../../agente/procesos/comparar_reporte.py) `pasa` indica ausencia de causas «sin explicar», mientras `coincide` exige ausencia de diferencias detectadas. Una causa posible no es una resolución aprobada. Confirmar las filas con Daniel, incluyendo importes, signos y moneda.
- Para los casos Adobe revisar en el servicio la pareja, su versión y su decisión. Si solo existe [01_Origen_Adobe](../../../agente/procesos/analitica/powerquery/01_Origen_Adobe.pq), usar `pRutaAdobe` para su propio `actual.csv` y [05_Controles](../../../agente/procesos/analitica/powerquery/05_Controles.pq) para verificar cobertura documental. Ver [instrucciones de la vista](../../../agente/procesos/analitica/README.md). El recuento documental no es el total de pendientes.

## D · Conexión de las tres fuentes en la versión operativa propuesta

1. El programa de conciliación entrega un manifiesto y las tres proyecciones de una misma publicación. El manifiesto indica el lote de cada fuente, hora, versión, ámbito, filas, totales por moneda y cobertura de cuentas. Rechazar versiones mezcladas incluso si el primer registro es correcto.
2. En Power Query cargar como conexiones el detalle pendiente del ERP, la referencia del reporte y los vínculos documentales resueltos. Validar el tipo y los identificadores, la integridad del conjunto y la unicidad por origen. Mantener una fila por caso en cada lado financiero. Aislar el documento sin cargo y los casos ambiguos en excepciones.
3. Proyectar las claves `publicacion, empresa, moneda, caso_id` de ambos lados, anexar y quitar duplicados **solo en la lista de claves**. La asignación de caso se resuelve aguas arriba. No comparar por similitud ni inventar claves en Excel.
4. Combinar la lista por esas cuatro claves mediante dos uniones externas izquierdas. Expandir las referencias e importes por separado. Agrupar antes los documentos por caso y contar facturas distintas y archivos de cada tipo. Unir ese resumen a la lista. Verificar que no cambien las sumas por lado.
5. Cargar en hojas separadas el resumen aprobado por titular, moneda y mes, el detalle de casos, las diferencias y los controles. Mostrar fecha y cobertura en cada salida. No contar todas las filas del contraste como pendientes. Para cada lado contar solo las referencias presentes.
6. Si la publicación ya expone la vista final completa, consumirla directamente y reservar este contraste para auditoría. En ambos casos las reglas y decisiones viven una sola vez. No reemplazar la publicación por una actualización de Excel fallida.

**Pendiente técnico** · El corte actual carece de compañía, ID estable de titular y puente a Daniel y Adobe. El ejemplo de recibos elimina el signo en `preparar`. La [documentación del recorrido](../../../docs/procesos/1-recibos-pendientes/datos-y-recorrido.md) también identifica el problema de cargos desaparecidos y nombres. Resolver esas brechas antes de usar el diseño D con datos financieros.
