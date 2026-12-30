---
tipo: diseno
estado: propuesto
fecha: 2026-12-29
vigencia: vigente
---

# Excel y Power Query

**Estado:** propuesto · **Fecha:** 2026-12-29 · Parte de la [plataforma de datos](README.md)

A dónde va cada columna del libro actual, cómo se organiza el libro de revisión y cómo se prueba. El reporte final sale sin abrir Excel; ver [dónde entra Excel](README.md#dónde-entra-excel).

**Regla central:** Python y SQL deciden; Power Query comprueba, une por un identificador ya resuelto, agrupa y presenta. Una regla vive en un solo lugar.

## Las columnas del libro de tarjetas

Pestaña `CC - Bank T`. Los nombres y el orden salen de la guía [LLC L76, L126]; falta contrastarlos con el libro real (P-27). Las clases se explican en el [modelo de datos](1-modelo-de-datos.md#cuatro-clases-de-información).

| Col. | Nombre | Clase | Destino | Nota |
|---|---|---|---|---|
| A | PIC | Regla | `core.people`, por la tarjeta | El cargo guarda la tarjeta; el titular se deduce |
| B | Card | Original | `core.cards` | Texto, para no perder ceros |
| C | Txn Date | Original | `finance.transactions` | Fecha de operación |
| D | Post Date | Original | `finance.transactions` | Decide qué filas son nuevas [LLC L80] |
| E | Description | Original | `raw.records` y `finance.transactions` | Se conserva el texto íntegro |
| F | Category (banco) | Original | `finance.transactions` | No es la columna J |
| G | Type (banco) | Original | `finance.transactions` | No es la columna I |
| H | Amount, el valor | Original | `finance.transactions` | Con su signo. La moneda se toma de la cuenta: Por confirmar |
| H | Amount, el color | Mixta | `finance.reconciliations` o `finance.decisions` | Ver [los colores](#los-colores) |
| I | Type2 | Regla | `finance.transactions` | Guarda la versión de la regla |
| J | New category (GL) | Regla que corrige una persona | `core.categories` y `finance.decisions` | Origen, propuesta y decisión por separado |
| K | Sub-Cat | Regla que corrige una persona | `core.categories` y `finance.decisions` | Igual que J |
| L | Vendor | Regla | `core.providers` | Con alias. En cuenta corriente también trae personas |
| M | Country | Regla | `core.business_units` | Unidad de negocio; ni país ni compañía [LLC L157] |
| N | Description3 | Derivada o regla | `inventory.purchase_lines` | En Amazon sale de la factura |
| O | Notes | Mixta | `finance.decisions` o `automation.exceptions` | También escribe la automatización [LLC L133] |
| P | Receipt | Regla | Marca de gasto interno en `finance.transactions` | **No** es el estado del recibo [LLC L126, L153] |
| Q | Asset Registry | Por confirmar | `finance.decisions` | Sin regla escrita (PM-3.3) |
| R | ID PU Code | Mixta | `inventory.purchase_lines` o `loyalty.tickets` | Pedido, otro código, tiquete de vuelo o «N/A». Se anota después del cargo |
| S | PO# | Mixta | `core.purchase_orders` y `finance.decisions` | Un PO distinto se pregunta antes de cambiarlo [LLC L253] |
| T | Action | Por confirmar | Ninguno todavía | Queda vacía al importar [LLC L76] |
| U | Points & Rewards | Por confirmar | Ninguno todavía | Queda vacía al importar [LLC L76]. El resultado de puntos se anota en otra pestaña [H 17] |
| V | MPO# | Derivada del PO | `core.purchase_orders` | Hoy es texto fijo y puede quedar desfasado |
| W | PROJECT | Derivada del PO | `core.purchase_orders` | Igual que V |
| X | City | Derivada del PO | `core.purchase_orders` | No es la ubicación de un equipo |
| Y | MPO# match | Por confirmar | No se guarda | Columna auxiliar |
| Z | Other G&A Check | Por confirmar | No se guarda | Columna auxiliar |
| AA | MonthKey | Derivada | Vista de `reporting` | Es una fecha, no un texto [LLC L76] |
| AB | Acct | Derivada | Vista de `reporting` | Titular y tarjeta enmascarada |

La pestaña de cuenta corriente tiene otro orden y campos propios, como el saldo [LLC L127]. Su detalle se completa con la copia vigente del libro.

## Los colores

El mismo color significa cosas distintas según el lugar. Por eso se guarda el color **y** dónde está. La traducción sale de la tabla G del [modelo de recibos](../../procesos/1-recibos-pendientes/2-modelo.md).

| Color | Dónde | Qué significa | Estado |
|---|---|---|---|
| Rosado | Importe | El módulo dice que falta el recibo | Falta |
| Verde | Importe | Estuvo rosado y ya llegó, o lo cerró el Project Manager | Llegó |
| Sin relleno | Importe | Movimiento nuevo que ya tenía recibo | Ya estaba |
| Naranja | Importe | Estuvo verde y el módulo volvió a darlo sin recibo. También puede ponerlo el Project Manager [LLC L240] | Revisar con Tecnología |
| Naranja | PO | PO escrito por el Project Manager [LLC L285]. Por confirmar si sigue en uso | No cambia el recibo |
| Naranja | Fila entera | Movimiento nuevo por revisar | Nuevo |
| Amarillo | Fila o celda | Alarma que revisa el Project Manager | Por revisar |
| Amarillo | Notes | PO del módulo anotado sin reemplazar. Por confirmar si sigue en uso | No cambia el recibo |
| Rosado | PO | Número copiado del módulo | No cambia el recibo |
| Morado claro | PO | Número reemplazado con aprobación | No cambia el recibo |
| Celeste | Fila de un proveedor nuevo de suscripciones | Proveedor por revisar [LLC L133] | No cambia el recibo |
| Celeste | Filas de vuelos | Sin explicación (PM-1.3) | Desconocido |
| Magenta | — | Sin explicación (PM-1.3) | Desconocido |

La propuesta usaba el naranja como «factura encontrada con diferencias» y el blanco como «sin validar». Con esa tabla, un cargo en regla saldría como pendiente de validar.

En el libro nuevo el color se **calcula** desde el estado; nunca al revés.

## El libro de revisión

Un solo libro nuevo. Los libros originales no se abren para escribir.

| Hoja | Contenido | Origen |
|---|---|---|
| `00_Dashboard` | Resumen, fecha de corte y cobertura | Las demás hojas |
| `01_Missing_Receipts` | Pendientes por titular y detalle | `reporting.vw_missing_receipts` |
| `02_QB_Uncategorized` | Pendientes por compañía y cuenta | `reporting.vw_uncategorized_qb` |
| `03_Inventory` | Una fila por unidad | `reporting.vw_inventory` |
| `04_Loyalty_Programs` | Vuelos y resultado de puntos | `reporting.vw_loyalty` |
| `05_Exceptions` | Casos por resolver | `reporting.vw_exceptions` |
| `06_Manual_Inputs` | Dos tablas: correcciones y resolución de casos | Personas |
| `07_Parameters` | Ruta, periodo y compañías | Personas |
| `08_Control` | Corte, filas, totales por moneda y versión de reglas | `reporting.vw_execution_status` |

En la prueba de Excel solo se llenan `00_Dashboard`, `06_Manual_Inputs`, `07_Parameters` y `08_Control`, más dos hojas propias del laboratorio con los reportes de Adobe, por mes y por cuenta.

**Hojas y consultas se numeran distinto.** Las consultas conservan los nombres del [laboratorio](../../../laboratorio/finanzas/analitica/README.md): `01_Origen_Adobe`, `04_ReporteMensual`, `04_ReportePorCuenta` y `05_Controles`, más el parámetro `pRutaAdobe`. Los números 02 y 03 están reservados. La consulta `05_Controles` se carga en la hoja `08_Control`.

## Qué hace Power Query y qué no

| Sí | No |
|---|---|
| Traer el corte publicado | Entrar a una cuenta |
| Comprobar columnas, tipos y recuentos | Decidir si un recibo corresponde a un cargo |
| Unir por un identificador ya resuelto | Unir por importe y fecha |
| Filtrar, agrupar y ordenar | Quitar duplicados por su cuenta |
| Detener la carga si el corte está dañado o no cuadra. Si viene rotulado «parcial», cargarlo con el aviso a la vista | Convertir un vacío en «pendiente» |

La propuesta traía un grupo de consultas «Business Rules» con cruces, categorías y estados. Esas reglas pasan a Python y SQL.

## Mejoras a las consultas

Por lectura, las cuatro consultas coinciden con los 20 campos del CSV. Falta ejecutarlas. Antes conviene:

1. Mostrar `corte_id` en los dos reportes. Cada consulta puede leer el archivo por separado y, si se publica un corte en medio, quedarían hojas de cortes distintos.
2. Avisar cuando el corte sea viejo. `extraccion_utc` es la fecha del último cambio publicado, no la del último intento.
3. Sumar con precisión decimal explícita.
4. Dar tipos a la tabla de controles.

## Guía de la prueba en Excel

Es una prueba técnica aparte: comprueba la herramienta y no frena la [etapa 1](README.md#etapas), que es el recuento de recibos. Se hace con un libro nuevo y con datos ficticios primero. **Anotar antes:** versión de Excel, licencia y sistema.

| # | Paso | Debe pasar |
|---|---|---|
| 1 | Preparar en una carpeta local dos versiones ficticias de `actual.csv`: la segunda, con una factura más y sus controles al día | Los archivos quedan fuera del repositorio y de carpetas sincronizadas |
| 2 | Abrir el editor de Power Query en un libro nuevo | El editor abre. Si no, se anota y se detiene la prueba |
| 3 | Crear el parámetro `pRutaAdobe` con la ruta | La consulta de origen lo encuentra |
| 4 | Pegar `01_Origen_Adobe` como conexión | Carga sin errores |
| 5 | Pegar los dos reportes y `05_Controles`, y cargarlos en hojas | Los recuentos coinciden con el CSV |
| 6 | Reemplazar `actual.csv` por la segunda versión y actualizar | La factura nueva aparece una sola vez |
| 7 | Actualizar otra vez, sin cambios | Nada cambia |
| 8 | Cambiar el orden de las filas y actualizar | Los totales no cambian |
| 9 | Escribir una nota en `06_Manual_Inputs` y actualizar | La nota sigue en su lugar, con su identificador |
| 10 | Quitar una columna del CSV y actualizar | La carga falla con un mensaje claro y no muestra un total falso |
| 11 | Repetir el paso 5 con el CSV real, en local | Los recuentos coinciden con el registro |

**Resultado:** se anota qué pasó en cada paso, sin importes ni recuentos reales. Si los once pasan, la prueba queda aceptada.

**No se agrega una factura a mano en el CSV:** la consulta comprueba los recuentos y rechazaría el archivo. Las dos versiones ficticias las prepara `adobe_excel.py ensayo`.

Los pasos técnicos para generar el CSV real están en el [README del laboratorio](../../../laboratorio/finanzas/analitica/README.md).
