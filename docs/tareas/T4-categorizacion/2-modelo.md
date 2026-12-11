---
tipo: modelo
estado: borrador
fecha: 2026-12-11
tarea: T4
---

# T4 — Categorización de los movimientos bancarios de Inflight LLC: modelo

**Estado:** borrador · **Fecha:** 2026-12-11

> **Aviso.**
> - Este es un **primer borrador hecho desde el MD** de Daniel [LLC L58–L220].
> - Desde el 2026-12-11, las reglas que mandan están en `rules/inflight.json`. Si el MD y la configuración no coinciden, manda la configuración [LLC L66]. Cada regla de este documento se confirma contra ese archivo cuando llegue.
> - Ningún umbral lleva su valor aquí: los valores se quedan en `fuentes/`.
> - El entendimiento, las dudas D-T4-nn y los pasos numerados están en [1-entendimiento.md](1-entendimiento.md).

## 1. Modelo de proceso (nivel analítico)

El diagrama repite el tramo central «por cada cuenta» (tarjeta y cuenta corriente). Las decisiones de categoría remiten a las tablas de la sección 3.

```mermaid
flowchart TB
    subgraph daniel["Daniel"]
        inicio(["Inicio"])
        pedirEjecucion["Pedir ejecutar la categorización"]
        responderPreguntas["Responder preguntas pendientes"]
        cerrarArchivo["Cerrar el archivo en Excel"]
        revisarFilas["Revisar y corregir filas naranjas"]
        copiarMaestro["Copiar datos al libro maestro (falta P-T4-01)"]
        fin(["Fin"])
    end
    subgraph asistente["Asistente de IA de Daniel"]
        copiarVersion["Copiar versión viva y anotar fecha"]
        quedanCuentas{"¿Quedan cuentas por procesar?"}
        csvSinMarca{"¿Hay CSV sin marca de procesado?"}
        saltarCuenta["Saltar cuenta sin CSV nuevo"]
        aplicarSeleccion["Aplicar corte y tabla 3.1"]
        hayImporteVacio{"¿Hay filas sin importe?"}
        dejarPendientes["Dejar pendientes para otra ejecución"]
        hayDuplicado{"¿Hay transferencias grandes idénticas?"}
        retenerSegunda["Retener la segunda y anotar pregunta"]
        categorizarFilas["Aplicar tabla de categorización 3.2"]
        haySinBase{"¿Hay filas sin base?"}
        marcarRevision["Marcar SIN CLASIFICAR para revisión"]
        requiereDaniel{"¿La fila requiere decisión de Daniel?"}
        anotarPregunta["Anotar pregunta con evidencia"]
        hayPreguntas{"¿Hay preguntas pendientes?"}
        esperarRespuesta["Preguntar y esperar respuesta"]
        aplicarRespuestas["Aplicar respuestas a las filas"]
        construirArchivo["Insertar filas y aplicar colores"]
        verificacionOk{"¿Verificación correcta?"}
        detenerEjecucion["Detener sin escribir e informar"]
        estadoDrive{"¿Archivo abierto o modificado?"}
        rehacerCambios["Recargar archivo y rehacer cambios"]
        escribirDrive["Escribir archivo en Drive"]
        renombrarCsv["Renombrar CSV como procesados"]
        informarResumen["Informar resumen y filas amarillas"]
    end
    subgraph driveExcel["Drive y Excel"]
        recalcularInformes["Recalcular resultados y flujo de caja"]
    end
    inicio --> pedirEjecucion --> copiarVersion --> quedanCuentas
    quedanCuentas -->|"Sí"| csvSinMarca
    csvSinMarca -->|"No"| saltarCuenta --> quedanCuentas
    csvSinMarca -->|"Sí"| aplicarSeleccion --> hayImporteVacio
    hayImporteVacio -->|"Sí"| dejarPendientes --> hayDuplicado
    hayImporteVacio -->|"No"| hayDuplicado
    hayDuplicado -->|"Sí"| retenerSegunda --> categorizarFilas
    hayDuplicado -->|"No"| categorizarFilas
    categorizarFilas --> haySinBase
    haySinBase -->|"Sí"| marcarRevision --> requiereDaniel
    haySinBase -->|"No"| requiereDaniel
    requiereDaniel -->|"Sí"| anotarPregunta --> quedanCuentas
    requiereDaniel -->|"No"| quedanCuentas
    quedanCuentas -->|"No"| hayPreguntas
    hayPreguntas -->|"Sí"| esperarRespuesta --> responderPreguntas --> aplicarRespuestas --> construirArchivo
    hayPreguntas -->|"No"| construirArchivo
    construirArchivo --> verificacionOk
    verificacionOk -->|"No"| detenerEjecucion --> fin
    verificacionOk -->|"Sí"| estadoDrive
    estadoDrive -->|"Abierto"| cerrarArchivo --> estadoDrive
    estadoDrive -->|"Modificado"| rehacerCambios --> construirArchivo
    estadoDrive -->|"Sin cambios"| escribirDrive --> renombrarCsv --> informarResumen --> revisarFilas --> copiarMaestro --> recalcularInformes --> fin
```

**Caminos de error, esperas y plazos**

| Camino | Qué lo dispara | Qué se hace hoy | Fuente | Etiqueta |
|---|---|---|---|---|
| CSV ya procesado | El nombre empieza por «Processed -» | Se salta | [LLC L117], [S 11:35] | Explícito |
| No hay CSV nuevo para una cuenta | — | La cuenta no se toca. En 36PP se renombran también los CSV sin filas nuevas | [36PP L85] | Inferido para Inflight |
| Importe vacío o no numérico | Cargo pendiente en el banco | Se omite y entra en una ejecución posterior | [LLC L80] | Explícito |
| Fecha de hoy | El día no está cerrado | Se omite | [LLC L80] | Explícito |
| Transferencia grande duplicada | Dos transferencias grandes idénticas | Se pregunta antes de importar la segunda | [LLC L96] | Explícito |
| Fila sin base | No aplica ninguna regla | Se marca para revisión; en CC, además, se usa la categoría del banco | [LLC L97], [LLC L137] | Explícito; cómo se ve la marca está Por confirmar (D-T4-03) |
| Coincidencia con un amarillo, o cargo de Apple fuera de la tabla | — | Se pregunta | [LLC L86], [LLC L99] | Explícito |
| Espera de la respuesta de Daniel | Pregunta abierta | No se finaliza hasta que responde | [LLC L86] | Explícito; el plazo y qué pasa si no responde están Por confirmar (D-T4-18) |
| Falla la verificación | — | No se entrega | [LLC L171] | Inferido |
| Archivo modificado durante la ejecución | Cambió la fecha de modificación | Se recarga, se vuelve a derivar la estructura y se rehacen los cambios; nunca se fuerza | [LLC L105] | Explícito |
| Archivo abierto en Excel | Archivo de bloqueo «~$» | En la tarea del ERP y en 36PP: no se guarda y se pide a Daniel que lo cierre. En T4 no está escrito | [LLC L203], [LLC L256], [36PP L104] | Por confirmar para T4 (D-T4-16) |
| Archivo revertido por la sincronización | Dos copias en Drive | Se deduplica contra el archivo real y se confirma la fecha de la fila superior | [LLC L182] | Explícito |
| Resumen sin recalcular | Valores en caché | Recálculo al abrir; si no, recálculo manual | [LLC L180] | Explícito |
| Plazos entre la ejecución, la revisión y la copia al libro maestro | — | No hay plazo escrito | — | Por confirmar |

## 2. Modelo de datos

### 2.1 Fuentes

| Fuente | Responsable | Frecuencia | Formato | Cómo se obtiene | Campos | Validaciones existentes | Sensibilidad | Cita |
|---|---|---|---|---|---|---|---|---|
| CSV de tarjeta | Daniel | En cada ejecución | CSV de Chase, acumulado desde el inicio del mes. Nombre: `Chase<últimos dígitos>_Activity_AAAAMMDD.csv` | Exportación manual a `CSV Files/CC transactions/` | Card, Transaction Date, Post Date, Description, Category, Type, Amount, Memo (Inferido de 36PP) | Prefijo «Processed -»; corte; firma; importe vacío; fecha de hoy | Alta: tarjetas, titulares, comercios y viajes | [LLC L80], [LLC L109], [LLC L115], [LLC L117], [36PP L81] |
| CSV de cuenta corriente | Daniel | En cada ejecución | CSV de Chase, acumulado | Exportación manual a `CSV Files/ChK Transactions/` | Details, Posting Date, Description, Amount, Type, Balance, Check or Slip # (Inferido de 36PP) | Las mismas, más que el saldo cuadre | Alta: nómina, contratistas, clientes y préstamos | [LLC L78], [LLC L115], [36PP L80] |
| Pestaña CC (archivo de trabajo) | Escribe el asistente; Daniel revisa y edita | En cada ejecución | Hoja de Excel, columnas A–AB | Archivo en Drive | Ver 2.2 | Se vuelve a derivar la estructura; verificación; se conservan las marcas | Alta | [LLC L74], [LLC L126] |
| Pestaña ChK (archivo de trabajo) | Ídem | En cada ejecución | Hoja de Excel, columnas A–W | Archivo en Drive | Ver 2.3 | Ídem | Alta | [LLC L74], [LLC L127] |
| Libro maestro v9 | Daniel | Por confirmar | Excel en el Drive compartido | Daniel copia los datos | Pestañas que consumen: Weekly Cash Analysis, P&L, Dashboard, Transactions Summary y Others | El flujo de caja compara el saldo con el banco | Alta | [LLC L32], [LLC L129], [LLC L309], [LLC L448–L449], [LLC L469], [LLC L498] |
| `ds_vendors.json` | El asistente lo actualiza cuando Daniel confirma | Cuando aparece un proveedor nuevo | JSON | Carpeta de archivos del asistente | Proveedores de suscripciones | Confirmación de Daniel | Media | [LLC L159] |
| `rules/inflight.json` | Por confirmar | Cuando cambia una regla | JSON | Carpeta del motor de categorización | Reglas de Inflight | Prueba de equivalencia | Media o alta: proveedores, personas e importes | [LLC L65–L68]. **Pendiente de recibir** |
| Lista de supresión | La definió Daniel el 2026-12-07 | — | Lista de cuatro proveedores | En el MD; si también está en la configuración, Por confirmar | Adobe, Uber, El Bajareque y Portofino | — | Baja | [LLC L86] |
| Historial | Daniel (correcciones) y asistente (filas nuevas) | Crece en cada ejecución | Filas de CC y ChK | El propio archivo | Descripción normalizada, J, K y L | Se toma la moda. Las marcas internas siguen la regla y no el historial viejo | Alta | [LLC L137], [LLC L153] |
| Tabla de titulares y tarjetas | Daniel | Cambia cuando se da de alta una tarjeta | Tabla del MD | Sección 0 del MD | Código del titular y su tarjeta | — | Alta: no se copia aquí | [LLC L21–L30] |
| Rango «Others» del libro maestro | Daniel | — | Rango de la pestaña Others | Se localiza por su contenido | Ocho cuentas de gastos generales | Se localiza por contenido | Baja | [LLC L129] |
| Motor de la skill | Por confirmar | — | Python | Carpeta del motor | `engine.py`, `build_rows.py` | Equivalencia sin diferencias | Media | [LLC L65], [LLC L68] |

### 2.2 Columnas de la pestaña CC

Orden vigente desde el 2026-12-08. Se vuelve a derivar en cada ejecución por el nombre del encabezado [LLC L76], [LLC L126] — Explícito.

| Col. | Nombre | Origen | Quién escribe | Quién la lee | Fuente |
|---|---|---|---|---|---|
| A | PIC | Regla: tabla de titulares | Asistente | — | [LLC L135] |
| B | Card | CSV | Asistente | — | [LLC L126], [LLC L135] |
| C | Txn Date | CSV | Asistente | Flujo de caja | [LLC L449], [LLC L498] |
| D | Post Date | CSV | Asistente | Corte | [LLC L80] |
| E | Description | CSV | Asistente | Categorización | [LLC L137] |
| F | Category (from CSV) | CSV | Asistente | Regla de respaldo | [LLC L137] |
| G | Type | CSV | Asistente | — | [LLC L126] |
| H | Amount | CSV | Asistente; la tarea del ERP le pone color | Flujo de caja; conciliación con el ERP | [LLC L249], [LLC L449], [LLC L498] |
| I | Type2 | Regla | Asistente | Pagos de tarjeta | [LLC L498] |
| J | New category (GL) | Regla | Asistente; Daniel corrige | P&L y flujo de caja | [LLC L449], [LLC L498] |
| K | Sub-Cat | Regla | Asistente; Daniel corrige | P&L | [LLC L498] |
| L | Vendor | Regla | Asistente | — | [LLC L126] |
| M | Country (unidad de negocio) | Regla | Asistente | P&L por unidad (Inferido) | [LLC L157] |
| N | Description3 | Regla | Asistente | — | [LLC L126] |
| O | Notes | Regla; «NEW» para un proveedor nuevo | Asistente | — | [LLC L133] |
| P | Receipt («Yes») | Regla | Asistente | — | [LLC L153] |
| Q | Asset Registry | Por confirmar | Por confirmar | — | [LLC L126] |
| R | ID PU Code | Por confirmar | Por confirmar | — | [LLC L126] |
| S | PO# («Internal») | Regla; Daniel pone el ADM; la tarea del ERP copia el PO | Asistente, Daniel y tarea del ERP | Vistas por proyecto; ERP | [LLC L52], [LLC L153], [LLC L251] |
| T | Action | En blanco | — | — | [LLC L76] |
| U | Points & Rewards | En blanco | — | — | [LLC L76] |
| V–X | MPO#, PROJECT, City | Valor fijo: «Internal» o «No Info» | Asistente | — | [LLC L76] |
| Y | MPO# match | Auxiliar | Por confirmar | — | [LLC L126] |
| Z | Other G&A Check | Auxiliar (rango «Others») | Por confirmar | — | [LLC L126], [LLC L129] |
| AA | MonthKey | Número de serie del primer día del mes | Asistente | — | [LLC L76] |
| AB | Acct | «<PIC> # <tarjeta>» | Asistente | — | [LLC L76] |

La banda naranja de las filas nuevas va de A a S [LLC L82] — Explícito.

### 2.3 Columnas de la pestaña ChK

| Col. | Nombre | Origen | Quién escribe | Quién la lee | Fuente |
|---|---|---|---|---|---|
| A | PIC («InF ChK») | Fijo | Asistente | — | [LLC L127] |
| B | Card (número de cuenta) | Fijo; el valor está en `fuentes/` | Asistente | — | [LLC L127] |
| C | Details | CSV | Asistente | — | [LLC L127] |
| D | Posting Date | CSV | Asistente | Corte; flujo de caja | [LLC L80], [LLC L448], [LLC L469] |
| E | Description | CSV | Asistente | Categorización | [LLC L127] |
| F | Amount | CSV | Asistente | Flujo de caja | [LLC L448], [LLC L469] |
| G | Type | CSV | Asistente | — | [LLC L127] |
| H | Balance | CSV | Asistente | Saldo inicial y final | [LLC L78], [LLC L448] |
| I | Type2 | Regla | Asistente | — | [LLC L149] |
| J | New category (GL) | Regla | Asistente; Daniel corrige | Flujo de caja y P&L | [LLC L448], [LLC L469] |
| K | Sub-Cat | Regla | Asistente | Flujo de caja | [LLC L469] |
| L | Vendor (contraparte) | Regla | Asistente | — | [LLC L141] |
| M | Description3 (programa o producto) | Regla | Asistente | Flujo de caja | [LLC L141], [LLC L448] |
| N | Notes (contexto) | Regla | Asistente | — | [LLC L141] |
| O | Country/City (unidad de negocio) | Regla | Asistente | P&L por unidad (Inferido) | [LLC L157] |
| P | PO# («Internal») | Regla; ADM (Por confirmar, D-T4-09) | Asistente y Daniel | Vistas por proyecto | [LLC L52], [LLC L127], [LLC L155] |
| Q | «Others» | Auxiliar | Por confirmar | — | [LLC L127], [LLC L129] |
| R | MonthKey | Número de serie | Asistente | — | [LLC L76] |
| S | Acct | Texto fijo de la cuenta; el valor está en `fuentes/` | Asistente | — | [LLC L76] |
| T–V | Auxiliares | Valor fijo «Internal» | Asistente | — | [LLC L76] |
| W | MPO# match | Auxiliar | Por confirmar | — | [LLC L127] |

La banda naranja de las filas nuevas va de A a P [LLC L82] — Explícito.

### 2.4 Recorrido de los datos

1. CSV de Chase → motor de la skill, que lee `rules/inflight.json`, `ds_vendors.json` y el historial → pestañas CC y ChK del archivo de trabajo [LLC L65], [LLC L109], [LLC L137], [LLC L159] — Explícito.
2. Archivo de trabajo → revisión de Daniel → copia manual → libro maestro v9 [LLC L309] — Explícito.
3. Libro maestro v9 → SUMIFS → P&L, Dashboard y Weekly Cash Analysis [LLC L448–L449], [LLC L469], [LLC L498] — Explícito.
4. La pestaña CC del archivo de trabajo también la usa la conciliación con el ERP, que le cambia los colores de H y el PO de S [LLC L226], [LLC L241–L253] — Explícito.
5. Las correcciones de Daniel pasan a ser el historial de la ejecución siguiente [LLC L137] — Inferido.

## 3. Modelo de reglas

### 3.1 Selección de filas: importar, omitir o preguntar

**Entradas**

| Entrada | Tipo | Valores posibles | Fuente |
|---|---|---|---|
| E1 Marca del CSV | Texto (nombre del archivo) | Sin prefijo; «Processed -» | [LLC L117] |
| E2 Importe | Número o texto | Numérico; vacío; no numérico | [LLC L80] |
| E3 Fecha de contabilización respecto del corte | Fecha | Posterior; igual o anterior | [LLC L80] |
| E4 ¿La fecha de contabilización es hoy? | Booleano | Sí; no | [LLC L80] (que se use la fecha de contabilización es Inferido) |
| E5 ¿La firma ya está en el archivo? | Booleano | Sí; no | [LLC L80] |
| E6 ¿Es una transferencia grande con otra idéntica? | Booleano, con el umbral «grande» | Sí; no | [LLC L96] (umbral no documentado) |

**Política de resolución: Prioridad.**

- Gana la regla de prioridad más alta; 1 es la más alta.
- Omitir gana sobre Preguntar, y Preguntar gana sobre Importar. Motivo: importar una fila dos veces daña el saldo, mientras que las omisiones de esta tabla se recuperan en la ejecución siguiente. — Inferido.

| ID | Prioridad | Condición | Salida | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| R-001 | 1 | E1 = «Processed -» | Omitir el archivo | Un CSV de tarjeta cuyo nombre empieza por «Processed -» no se abre | [LLC L117], [S 11:35] | Explícito |
| R-002 | 2 | E2 = vacío o no numérico | Omitir la fila; entra en otra ejecución | Un cargo de hotel aún pendiente llega sin importe y no se importa todavía | [LLC L80] | Explícito |
| R-003 | 3 | E4 = sí | Omitir la fila: el día no está cerrado | Un cargo de supermercado de esta mañana espera a la ejecución siguiente | [LLC L80] | Explícito |
| R-004 | 4 | E3 = igual o anterior | Omitir la fila | Una comida del día del corte, ya cargada antes, no se repite | [LLC L80] | Explícito. Choca con RC-12 si la fila falta en el archivo (H-01) |
| R-005 | 5 | E3 = posterior y E5 = sí | Omitir la fila | Una fila posterior al corte que ya está en el archivo no se duplica | [LLC L80] | Explícito; el caso de uso es Inferido |
| R-006 | 6 | E3 = posterior, E5 = no y E6 = sí | Preguntar a Daniel antes de importar la segunda | Dos abonos internacionales iguales del mismo cliente y el mismo día: se pregunta por el segundo | [LLC L96] | Explícito; que la primera se importe sin preguntar es Inferido |
| R-007 | 7 | E3 = posterior, E5 = no y E6 = no | Importar. Toda línea real entra, aunque después haya que dividirla | Entra un taxi de ayer; entra también la cuota del préstamo, con su nota de división | [LLC L78], [LLC L80] | Explícito |
| R-099 | Mínima | No aplica ninguna regla: fecha ilegible, cuenta sin identificar o columnas inesperadas | SIN CLASIFICAR → revisión manual | Un CSV con una columna renombrada por el banco | [Metodología](../../00-metodologia.md) | Inferido; el MD no lo define |

### 3.2 Categorización

**Entradas**

| Entrada | Tipo | Valores posibles | Fuente |
|---|---|---|---|
| E1 Cuenta | Enumerado | CC; ChK | [LLC L122] |
| E2 Descripción normalizada | Texto | Patrón «contiene», del MD o de la configuración | [LLC L137] |
| E3 Sentido del importe | Enumerado | Cargo (negativo); abono (positivo) | [LLC L194], [LLC L469] |
| E4 Importe respecto del umbral | Enumerado | Habitual; no habitual; en la tabla; fuera de la tabla (ver 3.4) | [LLC L78], [LLC L99] |
| E5 Originador de nómina | Enumerado | Impuestos y neto; comisión de la plataforma (identificadores en `fuentes/`) | [LLC L143] |
| E6 Historial de la descripción | Enumerado | Moda única de J, K y L; sin historial; empate | [LLC L137] |
| E7 Mapa de palabras clave | Booleano | Coincide; no coincide | [LLC L137] |
| E8 Categoría del CSV (solo CC) | Texto | Food & Drink; Gas; Travel; Entertainment; Office; Bills & Utilities; otras | [LLC L137] |

**Salidas:** nivel de la cascada; I (tipo); J (cuenta); K (subcuenta); L (proveedor); M o N (descripción y notas); acción (ninguna, preguntar o revisión).

**Política de resolución: Prioridad, por nivel.**

- Orden: N1 regla fija > N2 historial > N3 palabra clave > N4 categoría del banco con marca de revisión > N5 SIN CLASIFICAR → revisión manual.
- Dentro de N1, las reglas no deberían solaparse; está Por confirmar con el JSON.
- **Fuentes:**
  - el orden lo aprobó Natalia el 2026-12-11 (revisión AS-1, punto 5);
  - [LLC L137] dice «primero el historial»;
  - [LLC L153] dice «seguir la regla, no el historial viejo»;
  - [LLC L101] fuerza una corrección.
- **Etiqueta:** el orden entre N1 y N2 es Inferido (H-04).
- **Nombres de cuentas:** se citan por su nombre. El texto exacto, con su código, está en `rules/inflight.json`.

| ID | Nivel | Condición | Salida | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| R-101 | N1 | ChK; proveedor de nómina; originador = impuestos y neto | J = salarios o impuestos de nómina, según el importe habitual de cada grupo; L = grupo de nómina A o B | Cargo del proveedor de nómina por el importe habitual de impuestos del grupo A → impuestos de nómina, con L = grupo de nómina A | [LLC L143], [S 23:37–24:17] | Explícito |
| R-102 | N1 | ChK; proveedor de nómina; originador = comisión de la plataforma | J = «Legal & Professional  Services» (con doble espacio); K = comisiones de procesamiento de nómina; L = plataforma de nómina | Cargo de comisión del proveedor de nómina → servicios profesionales, subcuenta de nómina | [LLC L143] | Explícito |
| R-103 | N1 | ChK; transferencia al contratista A (nacional, quincenal) o al contratista B (otro banco, fin de mes), por el importe habitual | J = contratistas; L = contratista | Transferencia nacional quincenal al contratista A → contratistas | [LLC L144] | Explícito |
| R-104 | N1 | ChK; transferencia internacional a Bancolombia | J = honorarios de servicios de Colombia; unidad = Colombia; L en blanco | Transferencia de fin de mes a Bancolombia → Colombia | [LLC L141], [LLC L145] | Explícito |
| R-105 | N1 | ChK; WIO Bank, Abu Dhabi o «Collaboration Fee Tranche N» | J = fotografía y video; M = «Droneview Photography»; N = «Collaboration fee - Tranche N»; unidad = Dubai; L en blanco | Transferencia con «Collaboration Fee Tranche» → Dubái | [LLC L141], [LLC L146] | Explícito |
| R-106 | N1 | ChK; proveedor con nombre en el MD (TI, legal, seguros, telefonía o software contable) | Su cuenta y su subcuenta; L = proveedor; N = número de factura o contexto | Transferencia a un proveedor de infraestructura de TI con «Invoice» → TI y nube, con la factura en N | [LLC L91–L95], [LLC L147] | Explícito |
| R-107 | N1 | ChK; abono de un cliente: DEPOSIT ID, abono FEDWIRE o CHIPS, REMOTE ONLINE DEPOSIT, BOOK TRANSFER CREDIT o Bill.com | J = «Sales Revenue»; I = «Income»; N = «…confirm source» | Un depósito remoto de un cliente → ventas, con N pidiendo confirmar el origen | [LLC L91], [LLC L148–L149] | Explícito |
| R-108 | N1 | ChK; «Payment to Chase card» | J = «Credit card payment»; L en blanco | El pago semanal de la tarjeta → pago de tarjeta | [LLC L141], [LLC L150] | Explícito |
| R-109 | N1 | ChK; «Intuit Financing» o «QBC_PMTS» | J = préstamo a plazo de QuickBooks; N = nota para dividir a mano (préstamo, línea de crédito e intereses); naranja; se menciona en el resumen; si el importe no es el habitual, se avisa | La cuota mensual → préstamo, con la nota de división | [LLC L78], [LLC L150] | Explícito |
| R-110 | N1 | ChK; SBA EIDL | J = intereses; K = SBA | El cargo mensual del préstamo SBA → intereses SBA | [LLC L150] | Explícito |
| R-111 | N1 | ChK; desembolso de WebBank o Intuit GPWEB | J = línea de crédito de QuickBooks | Un abono de disposición de la línea → línea de crédito | [LLC L95] | Explícito |
| R-112 | N1 | ChK; Intuit Payment Solutions, o «INTUIT» seguido de dígitos | J = «Ask My Accountant»; N = «Intuit QB Payments settlement - confirm» | Un par de abono y comisión que se anulan → «Ask My Accountant» | [LLC L94] | Explícito |
| R-113 | N1 | ChK; Zelle a una persona | J = «Ask My Accountant»; N = «Zelle to <nombre> - confirm payee». No se adivina a quién se paga | Un Zelle a una persona sin ficha → «Ask My Accountant» | [LLC L151] | Explícito |
| R-114 | N1 | ChK; transferencia de consultoría a un grupo consultor, o a un banco de México | J = «Ask My Accountant»; queda como asunto abierto | Transferencia de consultoría sin cuenta definida → «Ask My Accountant» | [LLC L93], [LLC L95] | Explícito; la cuenta definitiva está Por confirmar |
| R-115 | N1 | ChK; transferencia en línea a otra cuenta corriente propia | J = comisión de ventas | Transferencia interna en línea → comisión de ventas | [LLC L95], [LLC L190] | Explícito; el historial la reparte con honorarios de consultoría (Por confirmar) |
| R-116 | N1 | ChK; transferencia nacional a un consultor individual | J = otros honorarios de consultoría; L = consultor | Transferencia al consultor individual → otros honorarios | [LLC L92] | Explícito |
| R-120 | N1 | CC; American Airlines | J = viajes; K = pasajes aéreos. Un cargo pequeño puede ir a servicios de viaje. Nunca va a transporte terrestre | Un cargo de American Airlines que el historial ponía como terrestre → pasajes aéreos | [LLC L101] | Explícito; el umbral de «pequeño» está Por confirmar |
| R-121 | N1 | CC; Apple.com/Bill con un importe de la tabla | J = suscripciones; K = aplicaciones; L = proveedor según la tabla | Un cargo de Apple con un importe de la tabla → el proveedor de la tabla | [LLC L99] | Explícito |
| R-122 | N1 | CC; Apple.com/Bill con el importe que se reparte por día | Hasta el día 15 del mes de cobro, L = Google Photos; después, iCloud+ | El mismo importe cobrado un día 20 → iCloud+ | [LLC L99] | Explícito |
| R-123 | N1 | CC; Apple.com/Bill con un importe que no está en la tabla | Preguntar. Con el visto bueno, L = «Apple.com/Bill» y amarillo | Un importe de Apple nunca visto → pregunta y fila amarilla | [LLC L99] | Explícito |
| R-124 | N1 | CC; proveedores con nombre en el MD: despacho legal, Runpod, Metropolis Parking, suscripción «INTUIT *», T-Mobile | Su cuenta: legal; TI y nube; vehículos (estacionamiento); SaaS con L = Quickbooks; internet | Un cargo de Metropolis Parking → estacionamiento | [LLC L95], [LLC L97] | Explícito |
| R-125 | N1 | CC; Google Workspace, permisos, Starlink, hoteles, alquiler de carros o estacionamientos que el banco clasifica como «Bills & Utilities» | La cuenta propia de cada uno, no la del banco | Un hotel que el banco clasifica como servicios → hotel | [LLC L214] | Explícito; las cuentas exactas están en la configuración |
| R-126 | N1 | CC; dos proveedores de hotel con nombre en el MD | J = servicios de viaje | Una reserva de hotel por un programa de fidelidad → servicios de viaje | [LLC L215] | Explícito |
| R-130 | N2 | No aplica ninguna regla fija y la descripción tiene historial con moda única | J, K y L = moda del historial | Una cafetería que siempre fue comidas → comidas | [LLC L137], [S 12:34–12:49] | Explícito |
| R-140 | N3 | Sin regla fija ni historial; coincide con el mapa de palabras clave | La cuenta del mapa | Un comercio nuevo con «parking» en la descripción → estacionamiento | [LLC L137] | Explícito; el mapa está en la configuración |
| R-150 | N4 | CC, sin regla, sin historial y sin palabra clave; la categoría del CSV tiene equivalencia | Food & Drink → comidas; Gas → vehículos (combustible); Travel → viajes (terrestre, pasajes o servicios); Entertainment → entretenimiento; Office → suscripciones SaaS; Bills & Utilities → servicios (internet). En todos los casos, con marca de revisión | Un comercio nuevo que el banco clasifica como Food & Drink → comidas, para revisar | [LLC L97], [LLC L137] | Explícito; cómo se ve la marca está Por confirmar (D-T4-03). Probable origen de los errores de [S 16:17–16:46] (Inferido) |
| R-199 | N5 (mínima) | No aplica ninguna regla | SIN CLASIFICAR → revisión manual | Una transferencia de un ordenante desconocido en ChK | [LLC L137], [metodología](../../00-metodologia.md) | Explícito que no se adivina; la forma está Por confirmar |

**3.2.b Campos derivados: marcas internas y unidad de negocio.** Política: Prioridad (1 es la más alta).

| ID | Prioridad | Condición | Salida | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| R-160 | 1 | La celda del PO ya tiene un PO que empieza por «ADM» | Se conserva; nunca se cambia por «Internal» | Una fila que Daniel pasó a ADM se desplaza intacta | [LLC L50], [LLC L155] | Explícito |
| R-161 | 2 | CC; titular A o titular B | P = «Yes»; S = «Internal»; V–X = «Internal» | Una comida pagada con la tarjeta del titular A → interna | [LLC L76], [LLC L153] | Explícito |
| R-162 | 2 | CC; J = suscripciones o servicios (Utilities) | P = «Yes»; S = «Internal»; V–X = «Internal» | Una suscripción de software en cualquier tarjeta → interna | [LLC L153] | Explícito |
| R-163 | 3 | CC; ninguna de las anteriores | V–X = «No Info»; P y S, Por confirmar | Un taxi en la tarjeta de otro titular → «No Info» | [LLC L76] | Explícito para V–X |
| R-164 | 2 | ChK; fila nueva | P = «Internal»; T–V = «Internal» | Cualquier movimiento nuevo de la cuenta corriente | [LLC L76], [LLC L127] | Explícito; que se aplique a toda fila está Por confirmar |
| R-170 | 1 | CC; K contiene «Colombia» | M = Colombia | Una subcuenta de TI de Colombia → Colombia | [LLC L157] | Explícito; que tenga la prioridad más alta es Inferido (H-05) |
| R-171 | 2 | ChK; J = fotografía y video | O = Dubai | Transferencia de colaboración → Dubái | [LLC L157] | Explícito |
| R-172 | 2 | ChK; J = honorarios de servicios de Colombia | O = Colombia | Transferencia a Bancolombia → Colombia | [LLC L157] | Explícito |
| R-173 | 3 | ChK; cualquier otro caso | O = USA | Pago de seguro → USA | [LLC L157] | Explícito |
| R-174 | 2 | CC; titular A; J = TI, desarrollo | M = Colombia | Herramienta de desarrollo del titular A → Colombia | [LLC L157] | Explícito |
| R-175 | 2 | CC; titular A; J = suscripciones; proveedor de una lista corta de software (en `fuentes/`) | M = Colombia; si el proveedor no está en la lista, USA | Software de video de la lista → Colombia | [LLC L157] | Explícito |
| R-176 | 2 | CC; titular A; J = TI, nube | M = USA, salvo un proveedor de IA concreto (en `fuentes/`) | Alojamiento en la nube → USA | [LLC L157] | Explícito; que ese proveedor vaya a Colombia es Inferido |
| R-177 | 3 | CC; resto de titulares | M = USA. En un grupo de titulares, «manual» | Comida de otro titular → USA | [LLC L157] | Explícito; qué significa «manual» está Por confirmar |
| R-179 | Mínima | Ninguna de las anteriores | SIN CLASIFICAR → revisión manual | Una tarjeta nueva sin titular en la tabla | [Metodología](../../00-metodologia.md) | Inferido |

### 3.3 Marcas y estados (colores) de Inflight

**Política: Prioridad.** Conservar lo existente > amarillo confirmado > azul > naranja > regla por defecto. Las marcas cambian de una entidad a otra; esa es la corrección de RC-4.

| ID | Prioridad | Situación | Color y rango | Significado | Quién la pone y quién la quita | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|---|
| R-201 | 1 | Celda con un PO ADM | Se conservan el valor y el color | Revisión con los socios | Daniel | Fila ADM desplazada intacta | [LLC L155] | Explícito |
| R-202 | 1 | Fila existente con relleno amarillo, rosa o magenta | Se conserva igual, byte a byte | Marca de Daniel o de la tarea del ERP | T4 no la toca | Una fila amarilla de la semana anterior baja de posición sin cambios | [LLC L85] | Explícito; el significado del magenta está Por confirmar |
| R-203 | 1 | Fila existente con un naranja que Daniel no ha quitado | Se conserva | Pendiente de revisión | La pone T4; la quita Daniel | Fila del lote anterior aún naranja | [LLC L82] | Explícito |
| R-204 | 1 | H o S con rosa, verde o morado claro | Se conserva | Ver la tabla del ERP más abajo | Tarea del ERP | Importe rosa de un cargo sin recibo | [LLC L85], [LLC L249–L253] | Explícito el rosa; verde y morado claro, Inferido por la copia byte a byte |
| R-205 | 2 | Fila nueva cuyo proveedor tiene una fila amarilla, no está en la lista de supresión y Daniel lo confirma | Amarillo en lugar de naranja | Alerta de Daniel | T4, después de confirmar | Un cargo nuevo de un proveedor marcado antes → amarillo | [LLC L86] | Explícito |
| R-206 | 2 | Fila nueva de Apple.com/Bill fuera de la tabla, con el visto bueno de Daniel | Amarillo; L = «Apple.com/Bill» | Daniel la termina de clasificar | T4 | Importe de Apple sin tabla → amarillo | [LLC L99] | Explícito |
| R-207 | 3 | Fila nueva con un proveedor nuevo de suscripciones | Azul claro #BDD7EE y «NEW» en la columna O de CC | Proveedor por confirmar | T4 | Software nuevo → azul y «NEW» | [LLC L133], [LLC L159] | Explícito; que reemplace al naranja es Inferido |
| R-208 | 4 | Cualquier otra fila nueva, incluidos los proveedores de la lista de supresión | Naranja #FFC000 en toda la banda: CC A–S y ChK A–P, también las celdas vacías. Las columnas auxiliares quedan sin color | Nueva, pendiente de revisión | La pone T4; la quita Daniel al revisar | Un viaje en Uber nuevo → naranja sin preguntar | [LLC L82], [LLC L86] | Explícito |
| R-209 | 5 | Fila sin relleno | — | Revisada | Daniel, al quitar el naranja | Fila corregida y limpia | [LLC L82], [LLC L205] | Inferido |
| R-299 | Mínima | Relleno que no se reconoce | Se conserva y se informa | SIN CLASIFICAR → revisión manual | — | Un color que no está en la tabla | [Metodología](../../00-metodologia.md) | Inferido |

**Colores de la conciliación con el ERP.** T4 no los pone, solo los conserva [LLC L249–L253] — Explícito:

| Color | Celda | Significado |
|---|---|---|
| Rosa (del tema) | H | El ERP indica que falta el recibo |
| Verde #92D050 | H | Estaba en rosa y ahora el recibo está en el ERP |
| Rosa #FFC0CB | S | PO copiado del ERP en una celda vacía |
| Morado claro #E4DFEC | S | PO reemplazado con la aprobación de Daniel |

**Variantes por entidad.** Corrección aprobada de RC-4:

| Entidad | Fila nueva | Por revisar | Amarillo | Fuente |
|---|---|---|---|---|
| Inflight | Naranja #FFC000 en toda la banda | El mismo naranja, más las preguntas en el chat | Alerta de Daniel | [LLC L82], [LLC L84], [S 13:06] |
| Droneview | Naranja claro #FCE4D6 en R:V | Naranja #FFC000 con «Confirm» | — | [DV L158–L161] |
| 36PP | Naranja #FFC000, que significa «necesita revisión» | — | Amarillo #FFFF00 = revisado, se conserva | [36PP L84] |

### 3.4 Reglas por importe

Cada umbral es una entrada documentada; su valor está en `fuentes/` o falta.

| ID | Regla | Umbral | Valor | Si se cumple | Si no se cumple | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| U-01 | Cuota del préstamo de Intuit | Importe habitual de la cuota (umbral documentado en `fuentes/`) | `fuentes/` | Préstamo a plazo, con la nota de división | Además, se avisa a Daniel; por ejemplo, si se canceló el préstamo | [LLC L78] | Explícito |
| U-02 | Apple.com/Bill | Tabla que asigna un proveedor a cada importe (umbral documentado en `fuentes/`) | `fuentes/` | El proveedor de la tabla | Se pregunta y la fila va en amarillo | [LLC L99] | Explícito |
| U-03 | Apple.com/Bill con un importe compartido | Importe concreto (documentado en `fuentes/`) y día de cobro 15 | `fuentes/` | Hasta el día 15, un proveedor; después, el otro | — | [LLC L99] | Explícito |
| U-04 | Nómina por grupo | Importe habitual por grupo y por concepto (umbral documentado en `fuentes/`) | `fuentes/` | Grupo A o B, salarios o impuestos | No está escrito | [LLC L143] | Explícito; el caso contrario está Por confirmar |
| U-05 | Contratistas | Importe habitual y periodicidad (umbral documentado en `fuentes/`) | `fuentes/` | Contratistas, con su nombre en L | No está escrito | [LLC L144] | Explícito; el caso contrario está Por confirmar |
| U-06 | Transferencias grandes idénticas | «Grande» | No documentado | Se pregunta antes de importar la segunda | Se importan las dos (Inferido) | [LLC L96] | Por confirmar el umbral |
| U-07 | Consultoría de un grupo consultor | Rango habitual (umbral documentado en `fuentes/`) | `fuentes/` | «Ask My Accountant», asunto abierto | — | [LLC L93] | Explícito |
| U-08 | Transferencia a otra cuenta propia | Importe concreto (documentado en `fuentes/`) | `fuentes/` | Comisión de ventas | No está escrito | [LLC L95] | Explícito |
| U-09 | Cargo pequeño de American Airlines | «Pequeño» | No documentado | Puede ir a servicios de viaje | Pasajes aéreos | [LLC L101] | Por confirmar el umbral |
| U-10 | Abono mínimo de verificación de un cliente | «Mínimo» | No documentado | Otros gastos misceláneos | Ventas | [LLC L214] | Explícito; el umbral está Por confirmar |

### 3.5 Conciliación de las reglas candidatas

| RC | Regla de la sesión | Lo que dice el MD | Estado | Regla del modelo | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| RC-1 | Solo se procesa el CSV sin marca de procesado | Después de usarlo se renombra con «Processed -». La deduplicación se hace contra el archivo, no contra el nombre | Precisada | R-001 | [S 11:35], [LLC L115], [LLC L117] | Explícito |
| RC-2 | Solo entran las filas posteriores a la última fecha de contabilización de cada pestaña | Estrictamente posteriores a la fila superior, y además: firma, sin la fecha de hoy y sin importes vacíos | Precisada | R-002 a R-007 | [S 12:13], [LLC L80] | Explícito |
| RC-3 | El historial repite la categoría y la subcategoría | El historial va primero dentro de una cascada (moda de J, K y L), pero mandan las reglas fijas y hay reglas de respaldo | Precisada | R-130 (N2) | [S 12:34–12:49], [LLC L137], [LLC L153] | Explícito |
| RC-4 | Naranja para lo nuevo; amarillo para lo que Daniel quiere revisar | Naranja en toda la banda; amarillo de Daniel y amarillo confirmado; azul para un proveedor nuevo. Los colores dependen de la entidad | Corregida | R-201 a R-209 | [S 13:06–13:27], [LLC L82], [LLC L84–L86], [LLC L133], [DV L158–L161], [36PP L84] | Explícito |
| RC-5 | Si llega un cargo nuevo de un comercio en amarillo, se pregunta | Se pregunta antes de finalizar, salvo para los cuatro proveedores de la lista de supresión. Si Daniel confirma, la fila va en amarillo | Precisada | R-205, R-208 | [S 12:49–13:27], [LLC L86] | Explícito |
| RC-6 | Lo que no tiene recibo va en morado | El rosa en el importe significa que falta el recibo; el morado claro, que el PO se reemplazó. Es de la tarea del ERP | Corregida; discrepancia pendiente de Daniel (D-T4-07) | R-204 | [S 04:19], [LLC L249–L253] | Explícito |
| RC-7 | La nómina se desglosa por historial en neto e impuestos | Se desglosa por el identificador del originador (impuestos y neto, o comisión) y por el importe habitual de cada grupo | Precisada | R-101, R-102 | [S 23:37–24:17], [LLC L143] | Explícito |
| RC-8 | El reembolso de un viaje se calcula filtrando por PO | No aparece en la sección de T4; vive en las pestañas del proyecto de viajes | No aparece | — | [S 06:58], [LLC L74] | Explícito |
| RC-9 | Vuelo pagado con la tarjeta de un titular concreto → su cuenta personal de puntos | No aparece (es T6) | No aparece | — | [S 41:18] | Explícito |
| RC-10 | En puntos se confirma que se generaron; la cantidad es opcional | No aparece (es T6) | No aparece | — | [S 44:35] | Explícito |
| RC-11 | Vuelo cancelado → abono por el mismo importe | No aparece (es T9). La conciliación con el ERP ignora los reembolsos | No aparece | — | [S 45:28], [LLC L244] | Explícito |
| RC-12 | — | Se importa toda línea real del banco; nunca se descarta una en silencio | Nueva | R-007, R-109 | [LLC L78] | Explícito |
| RC-13 | — | Si hay dos transferencias grandes idénticas, se confirma antes de importar la segunda | Nueva | R-006 | [LLC L96] | Explícito |
| RC-14 | — | Un PO ADM puesto a mano nunca se revierte, y el asistente nunca asigna ADM | Nueva | R-160, R-201 | [LLC L50], [LLC L155] | Explícito |
| RC-15 | — | Un proveedor nuevo de suscripciones va en azul con «NEW» y entra en la lista cuando Daniel lo confirma | Nueva | R-207 | [LLC L133], [LLC L159] | Explícito |

### 3.6 Huecos y solapes

| ID | Tipo | Descripción | Efecto | Fuente | Se resuelve con |
|---|---|---|---|---|---|
| H-01 | Hueco | Una fila igual o anterior al corte que no está en el archivo se omite sin aviso | Choca con RC-12: el saldo puede no cuadrar | [LLC L78], [LLC L80] | P-T4-18 |
| H-02 | Hueco | Duplicados legítimos dentro del lote, porque la descripción es opcional en la firma | Riesgo de perder un cargo legítimo o de importarlo dos veces | [LLC L80], [LLC L96] | P-T4-04 |
| H-03 | Hueco | Varios CSV pendientes de una misma cuenta | No está definido cuál se usa | [LLC L115], [S 09:49] | P-T4-13 |
| H-04 | Solape | Regla fija frente a historial: «primero el historial» frente a «la regla, no el historial viejo» y la corrección forzada | El orden de la cascada no está escrito | [LLC L101], [LLC L137], [LLC L153] | P-T4-17 |
| H-05 | Solape | Unidad de negocio: no está escrito si «K contiene Colombia» va antes o después de las reglas por titular | Unidad distinta según el orden | [LLC L157] | JSON; P-T4-17 |
| H-06 | Solape | Una misma fila nueva podría merecer azul y amarillo a la vez | Color ambiguo | [LLC L86], [LLC L133] | JSON |
| H-07 | Hueco | La marca de revisión de N4 y N5 no tiene un estado visible propio | Lo que no tiene base no se distingue del resto de filas naranjas | [LLC L97], [LLC L137] | P-T4-05 |
| H-08 | Hueco | Moneda extranjera y sus comisiones | Sin regla | [LLC L193], [DV L8] | P-T4-06 |
| H-09 | Hueco | Gastos personales en tarjetas de la empresa | Sin regla | [R 08:42–10:53] | P-T4-07 |
| H-10 | Hueco | Devoluciones y abonos en tarjeta | Sin regla de tipo ni de cuenta | [LLC L244], [DV L90] | P-T4-08 |
| H-11 | Hueco | Empate en el historial (sin moda única) | No está definido | [LLC L137] | JSON |
| H-12 | Solape | ADM en la columna O o en la P de ChK | Se podría pisar la unidad de negocio | [LLC L127], [LLC L155] | P-T4-11 |
| H-13 | Solape | «Internal» por regla frente al PO de proyecto del ERP | Las dos tareas dan valores distintos a la misma celda | [LLC L153], [LLC L258] | P-T4-10 |
| H-14 | Hueco | Qué pasa si Daniel no responde a una pregunta | La ejecución queda abierta | [LLC L86] | P-T4-16 |
| H-15 | Hueco | Columnas sin regla: en CC, Q, R, Y y Z; en ChK, W | No se sabe quién las llena | [LLC L126–L127] | P-T4-21 |
| H-16 | Hueco | Los valores de I en CC (tipo), salvo el de los pagos | El flujo de caja depende de I | [LLC L149], [LLC L498] | JSON; P-27 |
| H-17 | Hueco | Revisar el signo de cada transferencia es un control, pero no está escrito como regla | Riesgo de tomar un ingreso por un gasto | [LLC L194] | JSON |

## 4. Modelo de control

### 4.1 Autonomía actual por etapa

| Etapa | Qué incluye | Quién lo hace | Escalón actual | Aprobación | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Obtener | Exportar los CSV (Daniel); leer los CSV y el archivo vivo (asistente) | Daniel y asistente | Exportación manual; lectura automática | Ninguna para leer | [LLC L105], [LLC L109] | Explícito |
| Analizar | Corte, firma, cascada y coincidencias con amarillos | Asistente | Ejecución | Ninguna | [LLC L80], [LLC L86], [LLC L137] | Explícito |
| Decidir | Categoría de las filas con base; casos reservados | El asistente decide las filas con base; Daniel, los casos reservados | Ejecución con revisión posterior en lo rutinario; aprobación previa en los casos reservados | Daniel, antes de finalizar (amarillos, Apple, duplicados) y después (revisión de las naranjas) | [LLC L82], [LLC L86], [LLC L96], [LLC L99] | Explícito |
| Ejecutar | Escribir el archivo de trabajo y renombrar los CSV (asistente); copiar al libro maestro (Daniel) | Asistente y Daniel | El asistente ejecuta con revisión posterior sobre una copia; el libro maestro lo toca solo Daniel | No hay aprobación antes de escribir. La copia manual funciona como compuerta | [LLC L105], [LLC L116], [LLC L309] | Explícito; lo de la compuerta es Inferido |

### 4.2 Decisiones reservadas a Daniel

| Decisión | Cuándo | Cómo se ve | Fuente | Etiqueta |
|---|---|---|---|---|
| Qué archivo de trabajo se usa | Al inicio | Pregunta | [LLC L116] | Explícito |
| Amarillo o naranja para un proveedor que tiene una fila amarilla | Antes de finalizar | Pregunta | [LLC L86] | Explícito |
| A qué corresponde un cargo de Apple fuera de la tabla | Antes de finalizar | Pregunta; amarillo | [LLC L99] | Explícito |
| Si se importa la segunda de dos transferencias grandes idénticas | Antes de importar | Pregunta | [LLC L96] | Explícito |
| Si se añade un proveedor nuevo a `ds_vendors.json` | Después | Azul con «NEW» | [LLC L159] | Explícito |
| Cómo se divide la línea del préstamo | Después | Línea naranja con nota | [LLC L78] | Explícito |
| Si se cambia «Internal» por un PO ADM | Después | A mano | [LLC L50], [LLC L155] | Explícito |
| Cuenta definitiva de los asuntos abiertos | Después | Lista en el MD | [LLC L93], [LLC L184–L197] | Explícito |
| Corrección de categorías | En la revisión | Quita el naranja | [LLC L82], [S 13:43] | Explícito |
| Copia al libro maestro | Después | A mano | [LLC L309] | Explícito |

### 4.3 Controles existentes

| Control | Qué detecta | Cuándo | Quién | Limitación | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Verificación antes de entregar | Archivo dañado, partes cambiadas de más, fórmulas perdidas | Antes de entregar | Asistente | No se sabe qué pasa si falla | [LLC L171] | Explícito |
| Protección por fecha de modificación | Ediciones de Daniel durante la ejecución | Antes de escribir | Asistente | No cubre el caso de un archivo abierto que aún no se guardó | [LLC L105] | Explícito; la limitación es Inferida |
| Comprobación de archivo abierto | Bloqueo de Excel | Antes de escribir | Asistente | Solo está escrita para la tarea del ERP y para 36PP | [LLC L256], [36PP L104] | Por confirmar en T4 |
| Volver a derivar la estructura | Columnas, hojas y estilos movidos | En cada ejecución | Asistente | — | [LLC L74], [LLC L76], [LLC L122] | Explícito |
| Deduplicar contra el archivo real | Lotes perdidos o repetidos | En cada ejecución | Asistente | No cubre H-01 | [LLC L115], [LLC L182] | Explícito |
| Importar toda línea | Que el saldo no cuadre | En cada ejecución | Asistente | — | [LLC L78] | Explícito |
| Conservar marcas y ADM | Que se pierda el trabajo de Daniel | En cada ejecución | Asistente | — | [LLC L85], [LLC L155] | Explícito |
| Guardia de American Airlines | Pasajes puestos como transporte terrestre | Al categorizar | Asistente | Solo cubre a ese proveedor | [LLC L101] | Explícito |
| Revisar el signo de cada transferencia | Un ingreso tomado por un gasto | Al categorizar | Asistente y Daniel | No está escrito como regla (H-17) | [LLC L194] | Explícito |
| Recálculo al abrir | Resúmenes desactualizados | Al escribir | Asistente | Excel y Sheets lo quitan en cada guardado | [LLC L170], [LLC L180] | Explícito |
| Informe de amarillos | Alertas abiertas | Después de cada ejecución | Asistente | — | [LLC L87] | Explícito |
| Revisión de las filas naranjas | Errores de categoría | Después | Daniel | No deja registro | [LLC L82], [LLC L205], [S 13:43] | Explícito |
| Prueba de equivalencia | Diferencias entre el motor y el proceso anterior | Cuando se creó la skill | — | No se ha recibido la evidencia | [LLC L68] | Explícito |
| Comparación del saldo con el banco | Que el saldo no se encadene | En el flujo de caja | Libro maestro | Depende de la copia manual | [LLC L448] | Explícito |

### 4.4 Fragilidad del estado guardado en colores

- **El estado de cada fila solo vive en el relleno de las celdas** [LLC L82], [LLC L84–L86], [LLC L133], [LLC L249–L253] — Explícito. Que no exista una columna de estado es Inferido (E-4 del levantamiento). Los estados que se codifican así:
  - pendiente de revisión;
  - alerta;
  - proveedor nuevo;
  - recibo que falta;
  - PO copiado o reemplazado.
- **Dos tareas pintan las mismas celdas.** La banda naranja de T4 en CC va de A a S, e incluye H y S, que también colorea la conciliación con el ERP [LLC L82], [LLC L249–L253] — Explícito; el conflicto es Inferido.
- **Los índices de estilo cambian entre ejecuciones**, y los estilos se clonan cada vez [LLC L82], [LLC L181] — Explícito.
- **Pasar el libro entre Sheets y Excel lo remodela** [LLC L32] — Explícito; el efecto sobre los rellenos está Por confirmar.
- **Antecedente en 36PP.** Una comprobación no reconoció el naranja al recargar el archivo, y al reordenar se borraron las marcas [36PP L113] — Explícito.
- **El mismo color significa cosas distintas según la entidad.** El amarillo es una alerta en Inflight y significa «revisado» en 36PP [S 13:06], [LLC L84], [36PP L84] — Explícito.
- **«Revisado» solo significa que la fila ya no tiene naranja.** No queda registro de quién revisó ni de cuándo [LLC L82], [LLC L205] — Explícito.
- **Si la copia al libro maestro no lleva los colores, el estado se pierde aguas abajo** — Por confirmar (D-T4-01).

### 4.5 Gobierno de las reglas

- **Cada tarea mantiene su propia sección del manual.** Cada chat edita solo la suya y la actualiza el mismo día en que aprende algo o corrige un error [LLC L5] — Explícito. En la práctica, el asistente reescribe su propio documento de reglas: el registro de cambios dice que el chat redactó la sección [LLC L215] — Explícito.
- **No está claro qué fuente manda.**
  - El MD manda sobre las notas del chat [LLC L7] — Explícito.
  - Las guías de tareas escritas por personas son la fuente de verdad de las reglas [LLC L38] — Explícito.
  - Desde el 2026-12-11, manda la configuración [LLC L66] — Explícito.
  - La jerarquía entre las tres está Por confirmar (D-T4-11).
- **Muchas reglas nacen de un comentario de Daniel con fecha.** No hay un registro de aprobación aparte del registro de cambios [LLC L86], [LLC L99], [LLC L101] — Explícito; que falte ese registro es Inferido.
- **Tensión con el criterio 2 de IFCORE-619.** Ese criterio pide que Finanzas revise y valide las reglas como fuente de verdad, y que queden versionadas, no solo en un chat ([levantamiento](../../02-entendimiento/IFCORE-619-levantamiento.md)). Hoy los cambios los escribe el asistente y la aprobación de Daniel queda implícita. Además, no se sabe quién cambia `rules/inflight.json` ni cómo queda registrado — Inferido; Por confirmar (D-T4-20).

### 4.6 Incidentes

| Fecha | Incidente | Efecto | Corrección | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Sin fecha | Guardado completo con una librería | Archivo dañado | Edición quirúrgica del XML | [LLC L176] | Explícito |
| Sin fecha | Resumen sin recalcular | Informes desactualizados | Recálculo al abrir | [LLC L180] | Explícito |
| 2026-10-01 | Se perdió un lote por la sincronización de Drive con el archivo abierto | Faltaba una semana de movimientos | Se reimportó gracias a que los CSV son acumulados | [LLC L182], [LLC L215] | Explícito |
| 2026-10-12 | Un ingreso se clasificó como gasto | P&L y caja distorsionados | Corregido a ventas | [LLC L194], [LLC L214] | Explícito |
| 2026-10-19 a 2026-11-02 | Regla de descartar la línea del préstamo | El saldo no cuadraba | Regla revertida | [LLC L78], [LLC L212] | Explícito |
| 2026-10-26 | Vínculos externos al libro maestro en las columnas auxiliares | Riesgo de errores de referencia | Daniel rompió los vínculos | [LLC L211], [LLC L309] | Explícito |
| Hacia el 2026-12-08 | Cargos de American Airlines puestos como transporte terrestre | Error de cuenta | Guardia forzada | [LLC L101] | Inferido que el error ocurrió |
| 2026-12-09 | Comida confundida con gasolina; pasaje confundido con servicios de vuelo | Correcciones manuales | Daniel corrige | [S 16:17–16:46] | Explícito |

### 4.7 Cómo se vuelve al proceso manual

- **No hay un procedimiento escrito para apagar la skill** — Por confirmar.
- **El asistente no escribe en el libro maestro: la copia la hace Daniel** [LLC L116], [LLC L309] — Explícito. Por eso el libro maestro sigue siendo manual aunque la skill falle — Inferido.
- **Antes, Daniel hacía todo a mano:** descargaba, copiaba y pegaba, y describía cada transacción [R 30:27] — Explícito.
- **Recálculo manual de respaldo** [LLC L180] — Explícito.
- **Antes de la skill**, un chat nuevo reconstruía los scripts a partir de la sección del MD [LLC L103] — Explícito (histórico).
- **No se sabe cómo se deshace una escritura en Drive.** Se supone que con el historial de versiones de Drive o con copias fechadas, como recomienda [LLC L203] — Inferido; Por confirmar.

## 5. Auditoría de la skill

Los siete pasos son los de la [metodología](../../00-metodologia.md). Todos están **pendientes**, porque la skill todavía no se ha recibido.

| Paso | Qué pide | Estado | Lo que ya se sabe | Lo que falta | Fuente |
|---|---|---|---|---|---|
| 1. Congelarla | Copia intacta con su huella, herramienta y modelo, y de 3 a 5 ejecuciones reales | Pendiente | El MD llegó el 2026-12-11 y se guarda en `fuentes/` con su huella. La skill vive en la carpeta del motor (`engine/engine.py`, `engine/build_rows.py` y `rules/inflight.json`) y se invoca desde un chat nuevo | La carpeta del motor, `ds_vendors.json`, la herramienta y el plan (P-03) y las ejecuciones con sus entradas y salidas | [LLC L62], [LLC L65] |
| 2. Revisar la seguridad | Llamadas de red, accesos a archivos y operaciones ajenas a su propósito | Pendiente | Lee los CSV y el archivo de Drive, escribe el archivo, renombra los CSV y entrega archivos en el chat. La tarea hermana del ERP usa el navegador con la sesión de Daniel | Revisar el código del motor | [LLC L105], [LLC L244] |
| 3. Convertir instrucciones en reglas | Reglas con identificador y tipo | En borrador desde el MD | Tablas 3.1 a 3.4 de este documento | Contrastarlas con `rules/inflight.json` | [LLC L66] |
| 4. Hacer explícitos los supuestos | Corte, tipo de cambio, signos, duplicados, redondeo y fuente que manda | En borrador | Corte: estrictamente posterior y sin la fecha de hoy. Signos: negativo es una salida, y se revisa el signo de cada transferencia. Duplicados: por la firma. La fuente que manda es la configuración, pero choca con la guía. El tipo de cambio y el redondeo no están documentados | La zona horaria de «hoy»; la moneda extranjera | [LLC L38], [LLC L66], [LLC L80], [LLC L194], [LLC L469] |
| 5. Marcar dónde se calcula cada cifra | Hoja, script o texto del modelo de lenguaje | Pendiente | El motor en Python genera las filas. Los importes se copian del CSV. La clave de mes se calcula. El resumen del chat (recuentos y filas amarillas) lo redacta el asistente: es el primer candidato a salir de código | Confirmarlo en el código | [LLC L65], [LLC L76], [LLC L87], [LLC L103] |
| 6. Listar los modos de fallo | Archivo ausente, columna renombrada, importes como texto… | En borrador | Cambios de estructura del libro, archivo abierto o modificado, sincronización de Drive, importes vacíos, categoría del banco engañosa, vínculos rotos, estilos que cambian | Cambios de formato del CSV de Chase; instrucciones escondidas en las descripciones | [LLC L32], [LLC L80], [LLC L105], [LLC L176–L182], [LLC L211], [LLC L214] |
| 7. Ejecutarla varias veces | Misma entrada en sesiones limpias; comparar cifra a cifra | Pendiente | El MD declara equivalencia sin diferencias en CC y ChK, una prueba de reglas sobre una muestra de ChK y un libro idéntico byte a byte de principio a fin | La evidencia de esa prueba. Mientras no se resuelva P-03, se usan datos sintéticos | [LLC L68] |

## 6. Registro de supuestos

| ID | Supuesto | Efecto si es falso | Fiabilidad | Quién lo propuso | Aprobación |
|---|---|---|---|---|---|
| S-01 | `rules/inflight.json` reproduce el MD, porque la equivalencia salió sin diferencias [LLC L68] | Este modelo deja de servir como borrador | Media | Natalia (modelado) | Pendiente |
| S-02 | Las pestañas CC y ChK del libro maestro tienen las mismas columnas que las del archivo de trabajo, que es una copia del maestro [LLC L116], [LLC L309] | Las dependencias de la sección 8 de 1-entendimiento no se cumplen | Media | Natalia | Pendiente |
| S-03 | Daniel copia valores, no fórmulas, y solo las filas nuevas | Duplicados o datos perdidos en el libro maestro | Baja | Natalia | Pendiente |
| S-04 | «Hoy» se mide en la hora de Miami [R 14:06–15:11] | Filas de un día no cerrado | Baja | Natalia | Pendiente |
| S-05 | La fecha de contabilización de un movimiento no cambia entre exportaciones [LLC L80] | Duplicados o huecos | Media | Natalia | Pendiente |
| S-06 | Los cargos en otra moneda llegan en dólares en el CSV | Importes mal interpretados | Baja | Natalia | Pendiente |
| S-07 | Una fila sin color está revisada [LLC L82] | Se dan por revisadas filas que no lo están | Media | Natalia | Pendiente |
| S-08 | El orden de la cascada es: reglas fijas, historial, palabras clave, categoría del banco y revisión | Cambian las categorías | Media | Natalia (revisión AS-1, punto 5) | Pendiente de Daniel |
| S-09 | Si hay varios CSV de una cuenta, el motor usa el más reciente | Filas omitidas | Baja | Natalia | Pendiente |
| S-10 | La protección por fecha de modificación basta para un archivo abierto en Excel | Se pierden ediciones, como en el incidente del 2026-10-01 | Baja | Natalia | Pendiente |
| S-11 | «Grande» se refiere a transferencias de la cuenta corriente | Preguntas de más o de menos | Baja | Natalia | Pendiente |
| S-12 | Los colores no se usan en el libro maestro | Se pierde el estado aguas abajo | Baja | Natalia | Pendiente |

## 7. Preguntas para Daniel

1. **P-T4-01.** ¿Cómo y cuándo copias los datos al libro maestro v9 (D-T4-01)?
   - ¿Copias valores, solo las filas nuevas o las pestañas completas?
   - ¿Incluyes los colores?
   - ¿Compruebas algo después de copiar?
2. **P-T4-02.** ¿Puedes compartir por un canal privado lo siguiente? (revisión AS-1, punto 2)
   - la carpeta del motor de categorización: `engine/` y `rules/inflight.json`;
   - `ds_vendors.json`;
   - la guía de categorización de Inflight;
   - la evidencia de la prueba de equivalencia.
3. **P-T4-03.** Si la guía de tareas y el JSON no coinciden, ¿cuál manda? ¿Quién cambia el JSON y cómo queda registrado el cambio? (D-T4-11, D-T4-20)
4. **P-T4-04.** Si hay dos cargos idénticos y legítimos el mismo día, ¿se importan los dos? ¿Desde qué importe se considera «grande» una transferencia? (D-T4-02)
5. **P-T4-05.** Cuando una fila no tiene base, ¿cómo la ves en el archivo? ¿Te serviría una marca o una columna «para revisión»? (D-T4-03)
6. **P-T4-06.** ¿Cómo llegan los cargos en otra moneda y sus comisiones, y cómo se categorizan? (D-T4-04)
7. **P-T4-07.** ¿Cómo se marca un gasto personal pagado con una tarjeta de la empresa? (D-T4-05)
8. **P-T4-08.** ¿Qué cuenta y qué tipo llevan las devoluciones y los abonos en la tarjeta? (D-T4-06)
9. **P-T4-09.** ¿De qué color marcas lo que no tiene recibo: rosa o morado? ¿Qué significa el morado claro? (D-T4-07)
10. **P-T4-10.** Cuando el ERP muestra un PO de proyecto en una fila marcada como «Internal», ¿cuál manda y quién lo cambia? (D-T4-08)
11. **P-T4-11.** En la cuenta corriente, ¿el PO ADM va en la columna O o en la P? (D-T4-09)
12. **P-T4-12.** ¿Las columnas auxiliares de las dos pestañas son hoy solo valores, sin ninguna fórmula? (D-T4-10)
13. **P-T4-13.** ¿Cada cuánto ejecutas la tarea? ¿Cuántos CSV dejas en cada ejecución? Si hay varios de una misma cuenta, ¿cuál se usa? (D-T4-12, D-T4-13)
14. **P-T4-14.** ¿Tienes el archivo abierto en Excel mientras corre la tarea? ¿El asistente comprueba si está abierto? (D-T4-16)
15. **P-T4-15.** ¿Qué significa el magenta? ¿Qué cuenta como «revisado»? ¿Te serviría un registro de revisión? (D-T4-17, [LLC L205])
16. **P-T4-16.** ¿Qué pasa si no respondes a una pregunta durante la ejecución? (D-T4-18)
17. **P-T4-17.** Si el historial dice una cosa y una regla fija dice otra, ¿cuál gana? ¿Y en la unidad de negocio? (D-T4-15, H-05)
18. **P-T4-18.** Una fila anterior al corte que no está en el archivo, ¿debe importarse? (D-T4-14)
19. **P-T4-19.** ¿Para qué más usas el saldo de la cuenta corriente? (D-T4-19)
20. **P-T4-20.** Los cargos de nómina, ¿los desglosa hoy la regla o los desglosas tú? ¿Cómo va la API del proveedor? (D-T4-21)
21. **P-T4-21.** ¿Quién llena las columnas Q, R, Y y Z de CC y la W de ChK, y con qué? (D-T4-22)
22. **P-T4-22.** Para la validación, ¿puedes traer un lote real con estos cinco casos? (revisión AS-1, punto 5)
    - un comercio con historial;
    - un comercio nuevo;
    - un cargo de Apple;
    - la cuota del préstamo de Intuit;
    - un caso excepcional, como otra moneda o una devolución.
