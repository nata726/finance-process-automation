---
tipo: diseno
estado: propuesto
fecha: 2026-12-29
vigencia: vigente
---

# Plataforma de datos de Finanzas

**Estado:** propuesto · **Fecha:** 2026-12-29 · **Validación:** pendiente del Project Manager y de Tecnología

Cómo funcionarían los reportes de la Gerencia si los datos salieran de cada cuenta, pasaran por una base común y salieran como reporte ya revisado. Los modelos de `docs/procesos/` describen **cómo se trabaja hoy**. Esta carpeta describe **cómo quedaría automatizado**. No los reemplaza: parte de ellos. Tampoco adelanta la fase de ningún proceso: es un diseño propuesto, y construir exige antes el modelo validado y el diseño aprobado ([metodología](../../00-metodologia.md)).

## Qué hay aquí

| Documento | Qué responde |
|---|---|
| Este README | Qué capas hay, qué está construido, qué falta y si es viable |
| [1. Modelo de datos](1-modelo-de-datos.md) | Qué tablas hay, con qué llave y cómo se relacionan |
| [2. Sincronización](2-sincronizacion.md) | Cómo entra un dato, cómo se repite sin duplicar y qué pasa si algo falla |
| [3. Excel y Power Query](3-excel-y-power-query.md) | A dónde va cada columna del libro y cómo se prueba en Excel |
| [4. Plataformas de Microsoft](4-plataformas-microsoft.md) | Qué herramienta se adapta mejor a cada paso y qué papel tendría Microsoft |
| [5. Recorrido de Adobe a Excel](5-recorrido-adobe-a-excel.md) | Cómo llega una factura descargada hasta el libro, qué funciona y qué falta |
| [6. Suscripciones a Drive](6-suscripciones-a-drive.md) | Cómo llegan la factura y el recibo de cada cuenta a la carpeta compartida |

Un modelo por proceso, con los mismos nueve puntos:

- [Recibos pendientes](../../procesos/1-recibos-pendientes/modelo-automatizado.md)
- [QuickBooks sin categorizar](../../procesos/2-quickbooks-sin-categorizar/modelo-automatizado.md)
- [Inventario](../../procesos/3-inventario/modelo-automatizado.md)
- [Puntos de fidelidad](../../procesos/4-puntos-de-fidelidad/modelo-automatizado.md)

El modelo automatizado de gastos de TI y de caja semanal se escribe después de validar recibos.

## Cómo se leen las fuentes

- **Propuesta:** la propuesta de modelamiento que entregó la responsable del proyecto el 2026-12-29. El original se conserva fuera del repositorio.
- **[LLC Lnn], [36PP Lnn]:** línea de las guías escritas del Project Manager.
- **[H n], [V mm:ss], [R mm:ss], [S mm:ss]:** las mismas citas que usa el expediente de cada proceso.
- **Etiquetas:** Explícito (lo dice una fuente), Inferido (se deduce) y Por confirmar. **Propuesto** marca una decisión de diseño de estos documentos.
- **Códigos G-, PM- y TI-:** preguntas de los [requisitos por reporte](../../02-entendimiento/requisitos-por-reporte.md). **Códigos P-:** [preguntas abiertas](../../01-contexto/preguntas-abiertas.md). **Códigos P-T6-:** el [entendimiento](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md) y el [modelo](../../procesos/4-puntos-de-fidelidad/2-modelo.md) de puntos.

## Las capas

```mermaid
flowchart LR
    fuentes["Cuentas y archivos de origen"]
    original["Bronze: dato original"]
    limpio["Silver: datos limpios y relacionados"]
    vistas["Gold: vistas de reporte"]
    reporte["Reporte para la Gerencia"]
    excel["Libro de revisión en Excel"]
    persona["Project Manager"]
    fuentes -->|"Extraer por cuenta"| original
    original -->|"Validar y normalizar"| limpio
    limpio -->|"Publicar un corte validado"| vistas
    vistas -->|"Generar sin abrir Excel"| reporte
    vistas -->|"Consultar"| excel
    excel -->|"Presentar"| persona
    persona -->|"Decidir con motivo y fecha"| limpio
```

| Capa | Qué guarda | Esquemas |
|---|---|---|
| **Bronze** | Lo extraído, sin cambios | `raw` |
| **Silver** | Datos limpios, relacionados y con decisiones | `core`, `finance`, `inventory`, `loyalty` |
| **Gold** | Lo que leen Excel y la Gerencia | `reporting` |
| **Control**, para las tres | Trabajos, lotes, publicaciones, entregas, excepciones y auditoría | `automation` |

Los nombres vienen de la propuesta. Un corte **validado** es el que pasó los controles automáticos. El envío del reporte es otra cosa: lo aprueba una persona.

### Dónde entra Excel

El 28 de diciembre se decidió que estos cuatro reportes salgan **sin abrir Excel** ([decisiones](../../00-decisiones.md)). La propuesta los presenta en un libro con Power Query. Las dos cosas caben si cada una tiene su papel. **Recomendación, pendiente de la responsable del proyecto:**

- **El reporte final** lo genera el sistema desde el corte publicado, sin depender de un libro abierto.
- **El libro con Power Query** sirve para revisar, comparar con el trabajo de hoy y recoger correcciones.

## En qué se aparta de la propuesta

La propuesta es sólida como arquitectura: conserva el original, separa las decisiones humanas y mantiene el último corte válido si algo falla. Al contrastarla con las fuentes y el código, estos puntos quedan así:

| # | La propuesta dice | Lo encontrado | Cómo queda |
|---|---|---|---|
| 1 | PostgreSQL es la base central | La responsable del proyecto decidió el 28 de diciembre buscar antes la fuente común en el ERP ([decisiones](../../00-decisiones.md)) | PostgreSQL es la opción recomendada. Primero se consulta a Tecnología |
| 2 | QuickBooks entra por API | La API no entrega la bandeja Pending (P-51) | Vía por resolver; ver el [modelo de QuickBooks](../../procesos/2-quickbooks-sin-categorizar/modelo-automatizado.md) |
| 3 | El cruce de recibos aparece en Power Query y también en Python | Serían dos reglas para lo mismo | Deciden Python y SQL. Power Query une por un identificador ya resuelto y presenta |
| 4 | Dos formas de organizar el libro, y además cuatro libros | No coinciden entre sí | Un libro de laboratorio con las hojas 00 a 08. Los originales no se tocan |
| 5 | Dos rutas para el primer laboratorio | La de CSV ya está construida | Para probar Excel, CSV. El trabajo empieza por recibos; ver [etapas](#etapas) |
| 6 | La columna `Receipt` trae el estado del soporte | Marca filas internas [LLC L126]. El estado está en el **color** del importe [LLC L248] | Se lee el color, con su ubicación, y se convierte en estado |
| 7 | `Country` se guarda con las compañías | Es la unidad de negocio [LLC L157] | Dos campos separados |
| 8 | n8n programa el agente | El supervisor también tiene agenda | Un solo calendario: el supervisor (decidido el 2026-12-30) |
| 9 | El agente registra en los destinos | Falta el permiso de escritura | Primero lectura y propuesta |
| 10 | Los CSV van a una carpeta sincronizada | Ya se perdió un lote guardado en Drive; la causa probable fue una resincronización [LLC L182]. Además, son datos financieros | Carpeta local en el laboratorio. Drive, con autorización y verificación |
| 11 | Varias listas de tablas con nombres distintos | No coinciden | Una sola lista, en el [modelo de datos](1-modelo-de-datos.md) |
| 12 | Los reportes viven en un libro que se actualiza | Se decidió que salgan sin abrir Excel | El libro es de revisión; ver «Dónde entra Excel» |

**Lo que la propuesta incluye y aquí queda aplazado:**

| Tema | Cuándo se retoma |
|---|---|
| Transporte, viajes, nómina y demás proveedores como fuentes | Con cada proceso que los use; antes hace falta su acceso |
| Migrar el registro local de SQLite a la base, comprobando que no se pierde ninguna factura | Etapa 3. El registro original se conserva mientras tanto |
| Usar un SQL Server de la empresa, si ya existe uno administrado | Se pregunta a Tecnología junto con la fuente común |
| Tabla de horarios | Cuando se autorice encender el calendario del supervisor |

## Qué está construido

Todo vive en [`laboratorio/finanzas/`](../../../laboratorio/finanzas/). La última columna separa lo probado con datos reales de lo probado con datos ficticios.

| Pieza | Qué hace | A qué parte corresponde | Prueba |
|---|---|---|---|
| [`cuentas/registro.py`](../../../laboratorio/finanzas/cuentas/registro.py) | Guarda cada factura una sola vez y aprende en qué tarjeta cobra cada cuenta | `finance.invoices`, `finance.documents` | Descarga y registro, con cuentas reales autorizadas. Aprender la tarjeta, con datos ficticios |
| [`analitica/adobe_csv.py`](../../../laboratorio/finanzas/analitica/adobe_csv.py) | Relee los PDF, bloquea lotes dañados y publica un CSV de una vez | Lote, publicación y versiones | Extracción y CSV, con datos reales |
| [`analitica/powerquery/`](../../../laboratorio/finanzas/analitica/powerquery/) | Cinco consultas: origen, nombres de cuenta, reporte mensual, reporte por cuenta y controles | Presentación en Excel | Preparadas, sin ejecutar en Excel |
| [`procesos/cruce_facturas.py`](../../../laboratorio/finanzas/procesos/cruce_facturas.py) | Une factura y cargo por importe, moneda y fecha; lo dudoso queda ambiguo | `finance.reconciliations` | Datos ficticios |
| [`procesos/gastos_csv.py`](../../../laboratorio/finanzas/procesos/gastos_csv.py) y [`reporte_gastos.py`](../../../laboratorio/finanzas/procesos/reporte_gastos.py) | Leen la exportación del módulo y cuentan pendientes por titular | `reporting.vw_missing_receipts` | Datos ficticios |
| [`procesos/comparar_reporte.py`](../../../laboratorio/finanzas/procesos/comparar_reporte.py) | Compara el recuento con el reporte del Project Manager y da la causa probable de cada diferencia | Etapa 1, modo sombra | Datos ficticios |
| [`procesos/lectura_erp.py`](../../../laboratorio/finanzas/procesos/lectura_erp.py) | Convierte las páginas de la lectura del ERP en un corte; si llega incompleta, no publica | Lote y publicación | Datos ficticios. Sin conectar |
| [`servicio/decisiones.py`](../../../laboratorio/finanzas/servicio/decisiones.py) | Guarda qué se mostró, quién decidió, cuándo y por qué | `finance.decisions` | Datos ficticios |
| [`servicio/categorias.py`](../../../laboratorio/finanzas/servicio/categorias.py) | Prepara un lote y no escribe sin aprobación; anota quién y cuándo | Patrón para `finance.decisions` y `automation.audit_log` | Datos ficticios |
| [`cerebro/supervisor.py`](../../../laboratorio/finanzas/cerebro/supervisor.py) | Vigila el servicio, cumple la agenda y avisa | `automation.jobs` | Servicio simulado |

El diseño previo de la base está en [Base central y siguiente etapa](../../../investigacion/arquitectura/postgresql-siguiente-etapa-2026-12-28.md).

## Qué falta para operar

1. **La validación de los modelos actuales** por el Project Manager, empezando por recibos.
2. **Una exportación real del módulo de gastos**, con su diccionario de columnas (TI-1.1, P-47). El 21 de diciembre se decidió «no por ahora»: hay que **reabrir esa decisión**.
3. **Saber qué hará el ERP:** cuándo saldrá su propio reporte de recibos (TI-1.2), si asume el inventario (TI-3.2) y si será la fuente común (P-69). Según la respuesta, una parte de este diseño puede no hacer falta.
4. **Probar el CSV en Excel**, con la [guía](3-excel-y-power-query.md#guía-de-la-prueba-en-excel). Es una prueba técnica aparte y no frena nada.
5. **Corregir estos comportamientos del código** antes de usar datos reales. La última columna dice qué bloquea cada uno: los dos que tocan la etapa 1 ya están corregidos, y los del cruce de recibos también. Los demás siguen abiertos.

| Hoy | Riesgo | Cambio propuesto | Antes de |
|---|---|---|---|
| La huella de un gasto no incluía compañía ni moneda ([`gastos_csv.py`](../../../laboratorio/finanzas/procesos/gastos_csv.py)) | Confundir cargos de dos compañías | **Corregido el 2026-12-31.** Las incluye | Contar recibos |
| Una fecha como `03/04/2026` se leía siempre como mes y día ([`gastos_csv.py`](../../../laboratorio/finanzas/procesos/gastos_csv.py)) | Mover un gasto de mes sin avisar | **Corregido el 2026-12-31.** El formato se declara por fuente y lo ambiguo detiene el corte | Contar recibos |
| Sin una fuente real, el cruce y el lote de categorías usan datos ficticios sin avisar ([`app.py`](../../../laboratorio/finanzas/servicio/app.py), líneas 110 a 125). El reporte de pendientes sí avisa | Cruzar facturas reales con cargos inventados | Responder «sin fuente». Los datos ficticios, solo en un modo de práctica visible | Cruzar facturas |
| El cruce comparaba el importe sin su signo ([`cruce_facturas.py`](../../../laboratorio/finanzas/procesos/cruce_facturas.py)) | Emparejar un reembolso con una factura del mismo valor | **Corregido el 2026-12-31.** Los reembolsos van aparte. Si salen del total lo dice la P-64 | Cruzar facturas |
| Un cargo sin moneda se emparejaba igual ([`cruce_facturas.py`](../../../laboratorio/finanzas/procesos/cruce_facturas.py)) | Unir importes de monedas distintas | **Corregido el 2026-12-31.** Sin moneda, pasa a revisión | Cruzar facturas |
| El proveedor se reconocía si su nombre aparecía dentro de otro texto ([`cruce_facturas.py`](../../../laboratorio/finanzas/procesos/cruce_facturas.py)) | Tomar por propio un comercio de nombre parecido | **Corregido el 2026-12-31.** Se compara con sus nombres conocidos completos | Cruzar facturas |
| Al confirmar un cruce se volvía a calcular todo el proveedor ([`servicio/cruce.py`](../../../laboratorio/finanzas/servicio/cruce.py)) | Dar por aprobada una pareja que la persona no vio | **Corregido el 2026-12-31.** Se confirma solo lo mostrado; lo que cambió vuelve a revisión | Cruzar facturas |
| La subida a Drive toma todo lo pendiente del proveedor, no solo la cuenta que corre ([`registro.py`](../../../laboratorio/finanzas/cuentas/registro.py), líneas 68 a 70) | Mezclar cuentas y subir facturas por revisar | Limitar a la cuenta y excluir lo que está en revisión | Entregar o programar |
| La subida no pregunta si el archivo ya está ([`drive.py`](../../../laboratorio/finanzas/cuentas/drive.py), líneas 29 a 37) | Duplicar si se pierde la respuesta | Buscar antes y releer después | Entregar o programar |
| El registro no guarda versiones ni compañía | Perder el historial y no poder asignar empresa | Añadir versión y relación cuenta y compañía | Entregar o programar |
| La agenda pide la descarga y después la anota ([`supervisor.py`](../../../laboratorio/finanzas/cerebro/supervisor.py), `_cumplir_agenda`) | Pedirla otra vez si se corta en medio | Anotar primero la intención y consultar antes de repetir | Entregar o programar |
| La memoria de millas no guarda la cuenta ([`memoria.py`](../../../laboratorio/finanzas/puntos/memoria.py), líneas 44 a 59) | Mezclar millas de la empresa y del viajero | Añadir cuenta y dueño a la llave | Puntos |
| El comprobador de millas concluye «No registrado» con plazos ya cargados ([`comprobador.html`](../../../laboratorio/finanzas/puntos/comprobador.html)) | Dar por perdidos unos puntos con un margen que nadie aprobó | No concluir hasta tener el margen (P-T6-M03) | Puntos |

## Qué hace cada herramienta

| Herramienta | Para qué | Para qué no | Cuándo |
|---|---|---|---|
| Python | Extraer, validar, normalizar y cruzar | Presentar | Etapa 1 |
| CSV | Entregar un corte a Excel | Ser la base | Prueba de Excel |
| Power Query | Traer el corte, comprobarlo y agruparlo | Decidir parejas, categorías o pendientes | Prueba de Excel |
| Excel | Revisar, comparar y recoger correcciones en una hoja aparte | Ser requisito para que salga el reporte, o guardar la única copia de una decisión | Prueba de Excel |
| PostgreSQL | Relacionar datos, versiones, permisos y vistas | Reemplazar al ERP | Etapa 3, tras consultar a Tecnología |
| n8n y supervisor | Agenda, avisos y entregas | Tener dos calendarios | Uno solo: el supervisor (decidido el 2026-12-30) |
| Power BI | Tablero para la Gerencia, si hay licencia | Calcular o decidir | Después de validar recibos; ver [plataformas de Microsoft](4-plataformas-microsoft.md) |
| dbt, Fabric, Power Automate y las demás plataformas de Microsoft | Pruebas de datos, nube y avisos | — | Opciones posteriores. No hacen falta en ninguna etapa actual; la comparación está en [plataformas de Microsoft](4-plataformas-microsoft.md) |

Dos límites comprobados en la documentación oficial el 2026-12-29:

- **PostgreSQL en Excel para Mac no figura** entre los orígenes de Power Query. En Windows figura solo en algunas ediciones ([Microsoft](https://support.microsoft.com/en-us/excel/power-query-data-sources-in-excel-versions)). Por eso la prueba de Excel usa CSV.
- **Power Automate puede decir que actualizó el libro sin haberlo hecho**, porque ese método solo funciona con orígenes de Power BI ([Microsoft](https://learn.microsoft.com/en-us/office/dev/scripts/testing/power-automate-troubleshooting)). No sirve como prueba de que el Excel está al día.

## Etapas

| Etapa | Qué se hace | Termina cuando |
|---|---|---|
| **1. Recuento de recibos** | Una exportación real, contada por titular y comparada con el reporte del Project Manager, en modo sombra. Sin base de datos, Power Query ni n8n: la [prueba mínima](../../procesos/1-recibos-pendientes/modelo-automatizado.md#prueba-mínima). Exige reabrir la decisión sobre la exportación real | Coincide con el reporte del mismo día, o cada diferencia queda explicada, con el umbral y los ciclos que se fijen (P-19) |
| **2. Cruce con facturas** | Buscar, entre las facturas ya descargadas, las que corresponden a cargos sin recibo | El Project Manager confirma o rechaza cada pareja propuesta, y los errores quedan bajo el umbral que se fije (P-19) |
| **3. Base común** | Se decide con el resultado de la etapa 1 y la respuesta de Tecnología (P-69): el ERP como fuente, o PostgreSQL si no alcanza | Los mismos reportes salen de la base con los mismos números |
| **4. QuickBooks, inventario y puntos** | En ese orden, cada uno cuando su fuente esté resuelta | Cada proceso cumple su umbral (P-19) |
| **5. Gastos de TI y caja** | Mismo método | Su modelo automatizado se escribe después de validar recibos |

**Por qué empieza por recibos:** responde la primera pregunta del Gerente, y el lector y el recuento ya existen. La prueba de Adobe en Excel comprueba una herramienta, pero no responde ninguna de esas preguntas. Se hace aparte, cuando convenga.

**Este diseño es un mapa, no una lista de obra.** Cubre cuatro procesos sin validar, así que puede cambiar. De cada etapa se construye solo lo que esa etapa necesita.

**Modo sombra:** el sistema calcula y el Project Manager sigue trabajando igual. No se envía ni se escribe nada en los orígenes.

## Evaluación preliminar de viabilidad

La revisión formal, con su plantilla, se hace antes de construir. Esta es una primera lectura con los [ocho criterios](../criterios-de-viabilidad.md) del proyecto. **Veredicto: viable con condiciones.**

| Criterio | Resultado | Condición y quién responde |
|---|---|---|
| Acceso | Con condiciones | Módulo de gastos (Tecnología, TI-1.1), Pending de QuickBooks (Gerente y Tecnología, P-51), Amazon (P-59) y cuentas de millas (Project Manager, que obtiene la autorización del titular, PM-4.5) |
| Integración | Con condiciones | Confirmar que no duplica el reporte del ERP, su inventario ni su fuente común (Tecnología, TI-1.2, TI-3.2) |
| Datos | Con condiciones | Una exportación real y copias vigentes de los libros (Project Manager, PM-1.4, PM-2.2, PM-3.4) |
| Cálculo | Cumple en el diseño | Las cifras salen de Python y SQL, nunca del texto de un modelo de lenguaje |
| Seguridad | Con condiciones | Qué datos pueden pasar por servicios externos (Gerente, P-03) |
| Operación | Con condiciones | Dónde corre sin depender de un equipo personal (Tecnología, P-61) y quién lo mantiene. QuickBooks y puntos dependen de que una persona entre: hace falta un **suplente**, o no cumplen este criterio |
| Autonomía | Cumple en el diseño | Lectura y propuesta. Todo envío o escritura pide aprobación |
| Prueba mínima | Parcial | El recuento de recibos y su comparación con el reporte del Project Manager pasan con datos ficticios; falta una fuente real. Los demás procesos tienen casos definidos |

Por proceso:

| Proceso | Veredicto | Qué lo condiciona |
|---|---|---|
| Recibos | Viable con condiciones | La exportación del módulo y la fecha del reporte propio del ERP |
| QuickBooks | Viable con condiciones; **no viable** solo con la API contable | Una vía autorizada para leer Pending |
| Inventario | Viable con condiciones | Si el ERP asume el inventario, puede no hacer falta construirlo |
| Puntos | Viable con condiciones | Una persona entra a la cuenta; el sistema lee lo que ella entrega |

## Decisiones abiertas

| Decisión | Recomendación | Quién decide |
|---|---|---|
| ¿Base propia o fuente común del ERP? | Preguntar primero; PostgreSQL si el ERP no alcanza | Responsable del proyecto con Tecnología (P-69) |
| ¿El libro de Excel es solo de revisión? | Sí; el reporte final sale sin abrirlo | Responsable del proyecto |
| ~~¿Quién lleva el calendario?~~ | **Resuelta (2026-12-30):** el supervisor; n8n, para correos, códigos, avisos y Drive | Responsable del proyecto |
| ¿Dónde corre? | Fuera de un equipo personal | Tecnología (P-61) |
| ¿Dónde corrigen las personas? | En una hoja de entradas separada de los resultados | Project Manager |
| ¿Qué datos salen a servicios externos? | Ninguno hasta tener respuesta | Gerente (P-03) |
| ¿Qué papel tiene Microsoft? | Excel con Power Query para revisar y, si hay licencia, Power BI para la Gerencia. El resto, no por ahora; ver [plataformas de Microsoft](4-plataformas-microsoft.md) | Responsable del proyecto, con la respuesta a P-70 |
