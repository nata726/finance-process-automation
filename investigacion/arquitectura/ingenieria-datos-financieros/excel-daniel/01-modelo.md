---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · ingeniería inversa del libro maestro
---

# Modelo relacional y reglas de lectura

[Índice](README.md) · [Definición SQL](01-modelo.sql) · [Reproducción](02-operacion.md)

## Qué representa cada registro

`excel.libros` identifica una versión por SHA-256 de los bytes. `excel.hojas` respeta el orden, los espacios finales en nombres y la dimensión declarada. `excel.columnas` describe las posiciones de las dos hojas bancarias. `excel.dependencias` cuenta referencias explícitas entre hojas y `excel.errores` retiene la coordenada y la clase de error. `excel.version` registra la huella del SQL de instalación. Los datos del original permanecen en la fuente protegida.

```mermaid
erDiagram
    LIBROS ||--|{ HOJAS : contiene
    HOJAS ||--o{ COLUMNAS : documenta
    HOJAS ||--o{ ERRORES : ubica
    HOJAS ||--o{ DEPENDENCIAS : origen
    HOJAS ||--o{ DEPENDENCIAS : destino
    HOJAS ||--o{ APUNTES : identifica
    COMPANIES ||--o{ APUNTES : delimita
    CURRENCIES ||--o{ APUNTES : escala
    APUNTES ||--o| CLASIFICACION : conserva
    APUNTES ||--o| AUXILIARES : contrasta
    APUNTES ||--o| ENLACES : documenta
    TRANSACTIONS ||--o{ ENLACES : vincula
```

Una fila queda identificada por `(huella, hoja, fila)`. El ID interno enlaza su clasificación observada, su caché y una posible correspondencia. La compañía y moneda deben existir en `core`. Un enlace exige la misma compañía en `finance.transactions`, evidencia y revisor. La restricción `(company, huella, tx)` impide asignar dos filas del mismo libro a una transacción. Dos versiones del libro pueden reflejar el mismo hecho. Nunca sumar versiones. Los pagos agrupados, fraccionados o ambiguos quedan fuera de este enlace uno a uno. Antes de admitir rectificaciones de enlaces hace falta un flujo de revisión versionado.

## Correspondencia de las columnas

En el orden mostrado, cada letra corresponde al campo de la misma posición. La consulta de diccionario en [operación](02-operacion.md) devuelve cada encabezado original y su destino. Un sufijo `_ref` identifica una referencia protegida que deberá resolver el servicio en la futura carga, sin copiar descripciones ni números completos de tarjeta al repositorio.

| Hoja | Letras | Destino en `excel` | Campos en orden |
|---|---|---|---|
| CC - Bank T | A–H | apuntes | pic_ref, tarjeta_ref, operacion, contabilizacion, descripcion_ref, categoria_banco, tipo, importe |
| CC - Bank T | I–O | clasificacion | tipo2, categoria, subcategoria, proveedor_ref, pais, descripcion3_ref, notas_ref |
| CC - Bank T | P–U | clasificacion | receipt, activo, codigo_pu, pedido, accion, puntos |
| CC - Bank T | V–AB | auxiliares | mpo, proyecto, ciudad, fila_mpo, otros, mes, cuenta |
| ChK - Bank Transactions | A–H | apuntes | pic_ref, tarjeta_ref, detalle_ref, contabilizacion, descripcion_ref, importe, tipo, saldo |
| ChK - Bank Transactions | I–P | clasificacion | tipo2, categoria, subcategoria, proveedor_ref, descripcion3_ref, notas_ref, lugar, pedido |
| ChK - Bank Transactions | Q–W | auxiliares | otros, mes, cuenta, mpo, proyecto, ciudad, fila_mpo |

**Riesgo de unificar por posición.** H en tarjeta es importe y H en cuenta corriente es saldo. En cuenta corriente el importe está en F. Mantener el signo original en unidades monetarias menores con `core.currencies.scale`. La futura conversión debe usar precisión decimal, rechazar decimales excedentes y conservar la dirección por separado al integrar con `finance.transaction_sources`. Nunca sumar saldos de cuenta como gasto. C se llama `Transaction Date` en la tarjeta de este libro, mientras [la lectura existente](../../../../agente/comun/libro_llc.py) usa `Txn Date` como nombre interno. En ChK, C es `Details`. M de CC conserva el rótulo Country, cuya interpretación como unidad de negocio debe mantenerse separada de la ciudad derivada.

## Las catorce posiciones calculadas

Reglas identificadas en las fórmulas de referencia de ambas hojas. La comprobación nueva por fila abarca MonthKey. Las demás reglas requieren validación antes de sustituir las fórmulas.

| Auxiliar | CC | ChK | Fuente y tratamiento |
|---|---|---|---|
| MonthKey | AA | R | Primer día del mes de C en CC y de D en ChK. Convertir los números de serie usando la época del propio libro. |
| Acct | AB | S | PIC y Card de A y B. Usar solo como etiqueta restringida. No emparejar por texto concatenado. |
| Other G&A Check | Z | Q | Buscar J en `Others!A39:A46`. Versionar el catálogo antes de automatizarlo. |
| MPO# match | Y | W | Comparar S de CC o P de ChK con B de MPO#. La posición devuelta puede cambiar si se ordena la hoja. Separar vacío, sin coincidencia y duplicado. |
| MPO# | V | T | Obtener A de MPO# a partir de la posición válida. |
| PROJECT | W | U | Obtener C de MPO# usando la misma posición. |
| City | X | V | Obtener E de MPO# usando la misma posición. |

El diagnóstico archivado en el material privado reportó coincidencias y celdas sin evaluar por búsquedas vacías en las fórmulas auxiliares. Es un control anterior con otro alcance. No equivale a recalcular en Excel todas las fórmulas. La dimensión declarada de CC es mucho mayor que su contenido. Contar filas por importe y comprobar las fechas evita interpretar celdas de formato como movimientos.

## Cómo llegar a la conciliación

1. **Corte.** Elegir una versión, compañía, moneda y periodo. Conservar fecha de operación, fecha contabilizada, zona de corte y vigencia de la tarjeta. Si faltan cuenta o titular, abrir excepción, sin asignar por los últimos cuatro dígitos.
2. **ERP mediante MCP.** Este paso espera el permiso de Finanzas ([P-03](../../../../docs/01-contexto/preguntas-abiertas.md)). Con él, recuperar los gastos paginados de `expense_finance_list` y la titularidad de `expense_finance_holders` para la organización aprobada. Confirmar ID estable, fecha, signo, dirección, moneda y estado del recibo. Un fallo de conexión deja el lote incompleto. Consultar los [contratos](../01-fuentes-y-contratos.md) antes de asumir campos.
3. **Excel de pendientes.** Comparar el detalle de Missing Receipts contra el ERP en ambos sentidos. Una fila del maestro puede aportar clasificación y referencia de pedido. Solo una correspondencia acreditada entra a `excel.enlaces`. Una coincidencia por importe y día es candidata.
4. **Adobe y QuickBooks.** Reutilizar la referencia de evidencia del registro de entregas. Una factura y su recibo pueden justificar un mismo gasto. El estado pendiente sigue dependiendo del ERP. Comparar la contabilidad de QuickBooks por compañía y moneda, sin mezclar desarrollo con producción ni interpretar el mayor como una lista de recibos.
5. **Cuadre.** Por fuente y moneda comparar cantidad de filas, cargos, abonos y neto con signo, separando saldos, duplicados, rechazos, desfases y cobertura parcial. Verificar que cada lado se descompone en vinculados y excepciones sin multiplicar por documentos. Guardar la explicación de cualquier diferencia antes de publicar en Power Query. La versión de prueba del maestro no ha pasado este control financiero.
