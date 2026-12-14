---
tipo: modelo
estado: borrador
fecha: 2026-12-11
actualizado: 2026-12-14
tarea: T4
---

# T4 — Categorización de los movimientos bancarios de Inflight LLC: modelo

**Estado:** borrador, propuesta sin validar · **Fecha:** 2026-12-11 · **Revisión:** 2026-12-14

> **Aviso.**
> - Este es un **primer borrador hecho desde el MD** de Daniel [LLC L58–L220] y la sesión del 2026-12-09. Nada de este documento está validado por Daniel.
> - Desde el 2026-12-11, las reglas que mandan están en `rules/inflight.json`. Si el MD y la configuración no coinciden, manda la configuración [LLC L66]. Dentro del MD, el bloque de estado actual manda sobre el texto anterior [LLC L72]. Cada regla de este documento se confirma contra la configuración cuando llegue (P-34).
> - Ningún umbral lleva su valor aquí: los valores se quedan en `fuentes/`.
> - Lo marcado como **Método** es un aporte de la [metodología](../../00-metodologia.md): no es proceso actual y no cuenta para medir la fidelidad.
> - El entendimiento, las dudas D-T4-nn y los pasos numerados están en [1-entendimiento.md](1-entendimiento.md). Los casos y las preguntas para validar están en la sección 8.

## 1. Modelo de proceso (nivel analítico)

Dos diagramas del proceso **actual**: el camino normal (1.1) y los caminos de excepción y error (1.2). Entre los dos cubren los quince caminos de la tabla 1.3. Las decisiones de categoría no se dibujan en cascada: remiten a las tablas de la sección 3. Lo que no está escrito en las fuentes lleva `(falta P-xx)`.

### 1.1 Camino normal

Supone que hay CSV nuevos, que la verificación pasa y que el archivo no cambió en Drive durante la ejecución. El tramo «por cada cuenta» se repite para la tarjeta y la cuenta corriente.

```mermaid
flowchart TB
    subgraph daniel["Daniel"]
        inicio(["Inicio"])
        exportarCsv["Exportar CSV de las dos cuentas"]
        guardarCsv["Guardar CSV sin prefijo"]
        pedirEjecucion["Pedir la categorización en chat nuevo"]
        confirmarArchivo["Confirmar el archivo de trabajo"]
        responderPreguntas["Responder las preguntas"]
        revisarFilas["Revisar y corregir filas naranjas"]
        dividirPrestamo["Dividir la línea del préstamo"]
        ponerAdm["Cambiar Internal por PO ADM"]
        confirmarProveedor["Confirmar proveedor nuevo"]
        copiarPrincipal["Copiar al archivo principal (falta P-T4-01)"]
        fin(["Fin"])
    end
    subgraph asistente["Asistente de IA de Daniel"]
        preguntarArchivo["Preguntar qué archivo usar"]
        copiarVersion["Copiar versión viva y anotar fecha"]
        derivarEstructura["Derivar hojas, encabezados y estilos"]
        leerMarcas["Leer cortes y marcas existentes"]
        quedanCuentas{"¿Quedan cuentas por procesar?"}
        seleccionarFilas["Seleccionar filas nuevas (tabla 3.1)"]
        categorizarFilas["Categorizar filas (tablas 3.2)"]
        hayPreguntas{"¿Hay casos reservados a Daniel?"}
        preguntarDaniel["Preguntar con evidencia"]
        construirArchivo["Insertar filas y aplicar colores"]
        verificarArchivo["Verificar el archivo"]
        entregarChat["Entregar el archivo en el chat"]
        escribirDrive["Escribir en Drive con guardia de fecha"]
        renombrarCsv["Renombrar CSV como procesados"]
        informarResumen["Informar resumen y filas amarillas"]
        anadirProveedor["Añadir proveedor a la lista"]
    end
    subgraph datos["Drive y Excel"]
        archivoTrabajo[("Archivo de trabajo")]
        archivoPrincipal[("Archivo principal")]
        recalcularInformes["Recalcular resultados y flujo de caja"]
    end
    inicio --> exportarCsv --> guardarCsv --> pedirEjecucion --> preguntarArchivo
    preguntarArchivo --> confirmarArchivo --> copiarVersion
    archivoTrabajo -.->|"Versión viva"| copiarVersion
    copiarVersion --> derivarEstructura --> leerMarcas --> quedanCuentas
    quedanCuentas -->|"Sí"| seleccionarFilas --> categorizarFilas --> quedanCuentas
    quedanCuentas -->|"No"| hayPreguntas
    hayPreguntas -->|"Sí"| preguntarDaniel --> responderPreguntas --> construirArchivo
    hayPreguntas -->|"No"| construirArchivo
    construirArchivo --> verificarArchivo --> entregarChat --> escribirDrive
    escribirDrive -.->|"Escribe"| archivoTrabajo
    escribirDrive --> renombrarCsv --> informarResumen --> revisarFilas
    revisarFilas --> dividirPrestamo --> ponerAdm --> confirmarProveedor --> anadirProveedor
    anadirProveedor --> copiarPrincipal
    copiarPrincipal -.->|"Pega los datos"| archivoPrincipal
    copiarPrincipal --> recalcularInformes --> fin
```

**Cómo leerlo:**

- Cada nodo sale de un paso de la [sección 6 del entendimiento](1-entendimiento.md): exportar y guardar (pasos 2 a 4), pedir y confirmar el archivo (5 y 6), copiar, derivar y leer marcas (7 a 11), seleccionar y categorizar (12 a 19), preguntar y responder (20 y 21), construir, verificar, entregar, escribir, renombrar e informar (22 a 30), y los pasos de Daniel (31 a 36) — Explícito.
- El orden de los pasos de Daniel después del informe no está escrito; se dibuja en secuencia por simplicidad — Inferido.
- En qué ejecución entra en la lista un proveedor confirmado está Por confirmar [LLC L159].
- Que el archivo principal sea el libro maestro v9 es Inferido [LLC L32], [LLC L309].

### 1.2 Caminos de excepción y error

```mermaid
flowchart TB
    subgraph asistente["Asistente de IA de Daniel"]
        inicio(["Inicio de la ejecución"])
        confirmarFecha{"¿Fila superior con la fecha esperada?"}
        recuperarLote["Recuperar el lote con el CSV (C-12)"]
        hayCsv{"¿La cuenta tiene CSV sin procesar?"}
        saltarCuenta["Saltar archivo o cuenta (C-01, C-02)"]
        aplicarSeleccion{"¿Qué da la tabla 3.1?"}
        omitirFila["Omitir la fila (C-03, C-04, C-15)"]
        retenerDuplicado["Retener y anotar pregunta (C-05)"]
        categorizarFila["Categorizar la fila"]
        tieneBase{"¿Alguna regla da categoría?"}
        usarRespaldo["Respaldo con marca de revisión (C-06) (falta P-T4-05)"]
        esReservado{"¿Amarillo previo o Apple sin tabla?"}
        anotarPregunta["Anotar pregunta con evidencia (C-07)"]
        quedanFilas{"¿Quedan filas de la cuenta?"}
        quedanCuentas{"¿Quedan cuentas?"}
        hayPreguntas{"¿Hay preguntas abiertas?"}
        esperarRespuesta["Esperar sin finalizar (C-08) (falta P-T4-16)"]
        construirArchivo["Construir el archivo nuevo"]
        pasaVerificacion{"¿Pasa la verificación?"}
        noEntregar["No entregar el archivo (C-09) (falta P-T4-38)"]
        cambioDrive{"¿Cambió la fecha en Drive?"}
        rehacerCambios["Recargar, derivar y rehacer (C-10)"]
        escribirDrive["Escribir y renombrar los CSV"]
    end
    subgraph daniel["Daniel"]
        responderPreguntas["Responder las preguntas"]
        archivoAbierto["Archivo abierto en Excel (C-11) (falta P-T4-14)"]
        resumenOk{"¿Se actualizó el resumen?"}
        recalcularMano["Recalcular a mano (C-13)"]
        revisarCopiar["Revisar y copiar sin plazo (C-14) (falta P-T4-01)"]
        fin(["Fin"])
    end
    inicio --> confirmarFecha
    confirmarFecha -->|"No"| recuperarLote --> hayCsv
    confirmarFecha -->|"Sí"| hayCsv
    hayCsv -->|"No"| saltarCuenta --> quedanCuentas
    hayCsv -->|"Sí"| aplicarSeleccion
    aplicarSeleccion -->|"Omitir"| omitirFila --> quedanFilas
    aplicarSeleccion -->|"Preguntar"| retenerDuplicado --> quedanFilas
    aplicarSeleccion -->|"Importar"| categorizarFila --> tieneBase
    tieneBase -->|"No"| usarRespaldo --> esReservado
    tieneBase -->|"Sí"| esReservado
    esReservado -->|"Sí"| anotarPregunta --> quedanFilas
    esReservado -->|"No"| quedanFilas
    quedanFilas -->|"Sí"| aplicarSeleccion
    quedanFilas -->|"No"| quedanCuentas
    quedanCuentas -->|"Sí"| hayCsv
    quedanCuentas -->|"No"| hayPreguntas
    hayPreguntas -->|"Sí"| esperarRespuesta --> responderPreguntas --> construirArchivo
    hayPreguntas -->|"No"| construirArchivo
    construirArchivo --> pasaVerificacion
    pasaVerificacion -->|"No"| noEntregar --> fin
    pasaVerificacion -->|"Sí"| cambioDrive
    cambioDrive -->|"Sí"| rehacerCambios --> construirArchivo
    cambioDrive -->|"No"| escribirDrive --> resumenOk
    archivoAbierto -.->|"Sin control escrito en T4"| escribirDrive
    resumenOk -->|"No"| recalcularMano --> revisarCopiar
    resumenOk -->|"Sí"| revisarCopiar
    revisarCopiar --> fin
```

**Cómo leerlo:**

- Cada etiqueta lleva el identificador de su camino en la tabla 1.3.
- La línea punteada de C-11 indica un riesgo sin paso escrito en T4: no se dibuja ningún «cerrar el archivo» porque eso solo está escrito para otras tareas.
- C-06 no dibuja un estado «sin clasificar» porque hoy no existe: la fila queda con el naranja de toda fila nueva. El estado propio es una propuesta del método (R-199).

### 1.3 Caminos de excepción, esperas y plazos

| ID | Camino | Qué lo dispara | Qué se hace hoy | Fuente | Etiqueta |
|---|---|---|---|---|---|
| C-01 | CSV ya procesado | El nombre empieza por «Processed -» | Se salta | [LLC L117], [S 11:35] | Explícito |
| C-02 | No hay CSV nuevo para una cuenta | — | La cuenta no se toca. En 36PP también se renombran los CSV sin filas nuevas | [36PP L85] | Inferido para Inflight |
| C-03 | Importe vacío o no numérico | Cargo pendiente en el banco | Se omite; entra en una ejecución posterior si el CSV todavía lo trae | [LLC L80], [LLC L115] | Explícito; la recuperación a fin de mes está Por confirmar (P-T4-29) |
| C-04 | Fecha de hoy | El día no está cerrado | Se omite | [LLC L80] | Explícito; la zona horaria de «hoy» está Por confirmar (S-04) |
| C-05 | Transferencia grande duplicada | Dos transferencias grandes idénticas | Se pregunta antes de importar la segunda | [LLC L96] | Explícito |
| C-06 | Fila sin base | No aplica ninguna regla | Se marca para revisión; en CC, además, se usa la categoría del banco | [LLC L97], [LLC L137] | Explícito; cómo se ve la marca está Por confirmar (P-T4-05) |
| C-07 | Coincidencia con un amarillo, o cargo de Apple fuera de la tabla | — | Se pregunta | [LLC L86], [LLC L99] | Explícito |
| C-08 | Espera de la respuesta de Daniel | Pregunta abierta | No se finaliza hasta que responde | [LLC L86] | Explícito; el plazo y qué pasa si no responde están Por confirmar (P-T4-16) |
| C-09 | Falla la verificación | — | No se entrega | [LLC L171] | Inferido; qué se hace después está Por confirmar (P-T4-38) |
| C-10 | Archivo modificado durante la ejecución | Cambió la fecha de modificación | Se recarga, se vuelve a derivar la estructura y se rehacen los cambios; nunca se fuerza | [LLC L105] | Explícito |
| C-11 | Archivo abierto en Excel | Archivo de bloqueo «~$» | En la tarea del ERP, en la del flujo de caja y en 36PP: no se guarda y se pide a Daniel que lo cierre. En T4 no está escrito | [LLC L256], [LLC L615], [36PP L104] | Por confirmar para T4 (P-T4-14) |
| C-12 | Archivo revertido por la sincronización | La fila superior no tiene la fecha esperada | Se deduplica contra el archivo real; como el CSV es acumulado, el lote perdido vuelve a entrar | [LLC L182] | Explícito; si el lote cae fuera de la ventana del CSV, Por confirmar |
| C-13 | Resumen sin recalcular | Valores en caché | Recálculo al abrir; si no, recálculo manual | [LLC L170], [LLC L180] | Explícito |
| C-14 | Plazos entre la ejecución, la revisión y la copia | — | No hay plazo escrito | — | Por confirmar (P-T4-01, P-T4-13) |
| C-15 | Fila con fecha igual o anterior al corte que no está en el archivo | Llega en un CSV posterior con una fecha ya cubierta | Se omite sin aviso (R-004) | [LLC L78], [LLC L80] | Explícito la regla; choca con «importar toda línea» (H-01, P-T4-18) |

## 2. Modelo de datos

### 2.1 Fuentes

| Fuente | Responsable | Frecuencia | Formato | Cómo se obtiene | Campos | Validaciones existentes | Sensibilidad | Cita |
|---|---|---|---|---|---|---|---|---|
| CSV de tarjeta | Daniel | En cada ejecución | CSV de Chase, acumulado desde el inicio del mes. Nombre: `Chase<últimos dígitos>_Activity_AAAAMMDD.csv` | Exportación manual a `CSV Files/CC transactions/` | Card, Transaction Date, Post Date, Description, Category, Type, Amount, Memo (Inferido de 36PP; HD-01) | Prefijo «Processed -»; corte; firma; importe vacío; fecha de hoy | Alta: tarjetas, titulares, comercios y viajes | [LLC L80], [LLC L109], [LLC L115], [LLC L117], [36PP L81] |
| CSV de cuenta corriente | Daniel | En cada ejecución | CSV de Chase, acumulado | Exportación manual a `CSV Files/ChK Transactions/` | Details, Posting Date, Description, Amount, Type, Balance, Check or Slip # (Inferido de 36PP; HD-01) | Las mismas, más que el saldo cuadre | Alta: nómina, contratistas, clientes y préstamos | [LLC L78], [LLC L115], [36PP L80] |
| Pestaña CC (archivo de trabajo) | Escribe el asistente; Daniel revisa y edita; la tarea del ERP y la comparación con el LLM colorean y añaden PO | En cada ejecución | Hoja de Excel, columnas A–AB | Archivo en Drive | Ver 2.2 | Se vuelve a derivar la estructura; verificación; se conservan las marcas | Alta | [LLC L74], [LLC L126], [LLC L241], [LLC L283] |
| Pestaña ChK (archivo de trabajo) | Escribe el asistente; Daniel revisa y edita | En cada ejecución | Hoja de Excel, columnas A–W | Archivo en Drive | Ver 2.3 | Ídem | Alta | [LLC L74], [LLC L127] |
| Archivo principal (libro maestro v9, Inferido) | Daniel | Por confirmar | Excel en el Drive compartido | Daniel copia los datos | Pestañas que consumen: Weekly Cash Analysis, P&L, Dashboard, Transactions Summary y Others | El flujo de caja compara su saldo calculado con la columna H de ChK | Alta | [LLC L32], [LLC L129], [LLC L309], [LLC L448–L449], [LLC L458], [LLC L467] |
| Pestaña de PO (MPO#) del libro | Daniel | Cuando se crea un PO | Pestaña del libro | En el propio libro | PO de proyectos y de ADM, estos con nombre genérico | Las búsquedas de MPO, proyecto y ciudad resuelven los ADM como cualquier proyecto | Media: el significado real de cada ADM se queda en documentos de Finanzas | [LLC L40], [LLC L49] |
| Lista de Transactions Summary | Daniel | Por confirmar | Rango de una pestaña del libro | En el libro | Cuentas de gasto de tarjeta y texto del pago de tarjeta que lee el flujo de caja | — | Baja | [LLC L498] (historial de construcción) |
| Radiografía del libro | El asistente que cambia la estructura la mantiene al día | Cuando cambia el libro | MD | Carpeta de archivos del asistente | Pestañas, columnas de origen y auxiliares, lógica del P&L | Es la fuente de verdad de la estructura del libro | Media | [LLC L34], [LLC L432]. **Pendiente de recibir** (P-T4-02) |
| Hoja del LLM de TI | Daniel la descarga | Cuando hay una versión nueva | Excel, reemplazado en cada ejecución | Carpeta de comparación, dentro de la carpeta de archivos del asistente | Pestañas CC y ChK que reflejan las del archivo de trabajo | Cuadre previo de fechas, número de movimientos y total | Alta | [LLC L266], [LLC L267] |
| `ds_vendors.json` | El asistente lo actualiza cuando Daniel confirma | Cuando aparece un proveedor nuevo | JSON | Carpeta de archivos del asistente | Proveedores de suscripciones | Confirmación de Daniel | Media | [LLC L159] |
| `rules/inflight.json` | Por confirmar | Cuando cambia una regla | JSON | Carpeta del motor de categorización | Reglas de Inflight | Prueba de equivalencia | Media o alta: proveedores, personas e importes | [LLC L65–L68]. **Pendiente de recibir** (P-34) |
| Lista de supresión | La definió Daniel el 2026-12-07 | — | Lista de cuatro proveedores | En el MD; si también está en la configuración, Por confirmar | Adobe, Uber, El Bajareque y Portofino | — | Baja | [LLC L86] |
| Historial | Daniel (correcciones) y asistente (filas nuevas) | Crece en cada ejecución | Filas de CC y ChK | El propio archivo | Descripción normalizada, J, K y L | Se toma la moda. Las marcas internas siguen la regla y no el historial viejo | Alta | [LLC L137], [LLC L153] |
| Tabla de titulares y tarjetas | Daniel | Cambia cuando se da de alta una tarjeta | Tabla del MD | Contexto global del MD | Código del titular y su tarjeta | — | Alta: no se copia aquí | [LLC L21–L30] |
| Rango «Others» del libro maestro | Daniel | — | Rango de la pestaña Others | Se localiza por su contenido | Ocho cuentas de gastos generales | Se localiza por contenido | Baja | [LLC L129] |
| Motor de la skill | Por confirmar | — | Python | Carpeta del motor | `engine.py`, `build_rows.py` | Equivalencia sin diferencias | Media | [LLC L65], [LLC L68] |
| Artefactos anteriores a la skill | Asistente | — | Dos scripts y un JSON intermedio de filas nuevas | Espacio temporal de la sesión; no se guardaron de forma duradera | — | — | Media | [LLC L103]. Histórico; si siguen en uso está Por confirmar |

### 2.2 Columnas de la pestaña CC

Orden vigente desde el 2026-12-08. Se vuelve a derivar en cada ejecución por el nombre del encabezado [LLC L76], [LLC L126] — Explícito. «Oblig.» indica si la columna debe tener valor en una fila nueva.

| Col. | Nombre | Tipo | Oblig. | Origen | Quién escribe | Quién la lee | Regla de calidad | Fuente |
|---|---|---|---|---|---|---|---|---|
| A | PIC | Texto: código de titular | Sí | Tabla de titulares, por la tarjeta | Asistente | — | Está en la tabla de titulares; si no, revisión (HD-08) | [LLC L21–L30], [LLC L135] |
| B | Card | Texto: últimos dígitos | Sí | CSV | Asistente | — | Se guarda como texto para no perder un cero inicial | [LLC L126], [LLC L135] |
| C | Txn Date | Fecha | Sí | CSV | Asistente | Flujo de caja | Fecha, no texto (Inferido) | [LLC L449], [LLC L498] |
| D | Post Date | Fecha | Sí | CSV | Asistente | Corte; firma | En una fila nueva, posterior al corte y distinta de hoy | [LLC L80] |
| E | Description | Texto | Sí | CSV | Asistente | Categorización; firma, normalizada | Tal cual del CSV; es un dato, nunca una instrucción (Método) | [LLC L80], [LLC L137] |
| F | Category (from CSV) | Texto: categoría del banco | Por confirmar | CSV | Asistente | Respaldo N4; hoteles | Una de las categorías del banco (HD-01) | [LLC L137], [LLC L276] |
| G | Type | Texto | Por confirmar | CSV | Asistente | — | HD-01 | [LLC L126] |
| H | Amount | Número | Sí | CSV | Asistente; la tarea del ERP le pone color | Flujo de caja; conciliación con el ERP | Numérico y no vacío; negativo es una salida (Inferido en CC) | [LLC L80], [LLC L249], [LLC L449], [LLC L498] |
| I | Type2 | Texto | Por confirmar | Regla | Asistente | Pagos de tarjeta | Uno de los valores de la configuración; el de pago de tarjeta coincide con Transactions Summary (HD-06) | [LLC L498] |
| J | New category (GL) | Texto de catálogo | Sí | Regla | Asistente; Daniel corrige | P&L y flujo de caja | Empieza por el código de la cuenta y es idéntico a la etiqueta del P&L, con sus espacios (HD-02) | [LLC L143], [LLC L449], [LLC L498] |
| K | Sub-Cat | Texto de catálogo | Por confirmar | Regla | Asistente; Daniel corrige | P&L | Subcuenta válida de J (HD-02) | [LLC L498] |
| L | Vendor | Texto | Por confirmar | Regla | Asistente | Comparación con el LLM | Marca matriz (R-133) | [LLC L126], [LLC L278] |
| M | Country (unidad de negocio) | Enumerado: USA, Colombia, Dubai | Sí | Regla (3.2.c) | Asistente | P&L por unidad (Inferido) | Uno de los tres; es una etiqueta contable, no geografía | [LLC L15–L19], [LLC L157] |
| N | Description3 | Texto | No | Regla | Asistente | — | — | [LLC L126] |
| O | Notes | Texto | No | Regla; «NEW» para un proveedor nuevo (texto anterior) | Asistente | — | — | [LLC L133] |
| P | Receipt | «Yes» o vacío | Condicional (3.2.b) | Regla | Asistente | — | «Yes» solo en filas internas | [LLC L153] |
| Q | Asset Registry | Por confirmar | Por confirmar | Por confirmar | Por confirmar | — | HD-05 | [LLC L126] |
| R | ID PU Code | Por confirmar | Por confirmar | Por confirmar | Por confirmar | — | HD-05 | [LLC L126] |
| S | PO# | Texto: «Internal», PO de proyecto o ADM | Condicional (3.2.b) | Regla; Daniel pone el ADM; la tarea del ERP y la comparación copian o reemplazan el PO | Asistente, Daniel y otras tareas | Pestañas de proyecto; informes a pedido; ERP | Un ADM nunca se revierte ni se asigna solo | [LLC L50], [LLC L51], [LLC L52], [LLC L153], [LLC L251], [LLC L283] |
| T | Action | Vacío en filas nuevas | No | — | Quién la llena después, Por confirmar (HD-05) | — | Vacía al importar | [LLC L76] |
| U | Points & Rewards | Vacío en filas nuevas | No | — | Ídem | — | Vacía al importar | [LLC L76] |
| V–X | MPO#, PROJECT, City | Texto fijo: «Internal» o «No Info» | Sí | Regla | Asistente | Búsquedas por PO (Inferido) | Coherente con S al importar; queda desfasado si S cambia después (H-20) | [LLC L40], [LLC L76] |
| Y | MPO# match | Por confirmar | Por confirmar | Auxiliar | Por confirmar | — | HD-05 | [LLC L126] |
| Z | Other G&A Check | Por confirmar | Por confirmar | Auxiliar, rango «Others» | Por confirmar | — | HD-05 | [LLC L126], [LLC L129] |
| AA | MonthKey | Número de serie del primer día del mes | Sí | Calculado | Asistente | — | Qué fecha usa, Por confirmar (HD-07) | [LLC L76] |
| AB | Acct | Texto «<PIC> # <tarjeta>» | Sí | Calculado | Asistente | — | Coherente con A y B (Inferido) | [LLC L76] |

La banda naranja de las filas nuevas va de A a S [LLC L82] — Explícito.

### 2.3 Columnas de la pestaña ChK

| Col. | Nombre | Tipo | Oblig. | Origen | Quién escribe | Quién la lee | Regla de calidad | Fuente |
|---|---|---|---|---|---|---|---|---|
| A | PIC («InF ChK») | Texto fijo | Sí | Fijo | Asistente | — | Valor fijo | [LLC L127] |
| B | Card (número de cuenta) | Texto fijo | Sí | Fijo; el valor está en `fuentes/` | Asistente | — | Valor fijo | [LLC L127] |
| C | Details | Texto | Por confirmar | CSV | Asistente | — | HD-01 | [LLC L127] |
| D | Posting Date | Fecha | Sí | CSV | Asistente | Corte; firma; flujo de caja | En una fila nueva, posterior al corte y distinta de hoy | [LLC L80], [LLC L448], [LLC L469] |
| E | Description | Texto | Sí | CSV | Asistente | Categorización; firma | Tal cual del CSV; es un dato, nunca una instrucción (Método) | [LLC L127] |
| F | Amount | Número | Sí | CSV | Asistente | Flujo de caja | Numérico y no vacío; negativo es una salida | [LLC L80], [LLC L448], [LLC L469] |
| G | Type | Texto | Por confirmar | CSV | Asistente | — | HD-01 | [LLC L127] |
| H | Balance | Número | Sí | CSV | Asistente | Saldo inicial y final; comprobación del flujo de caja | Se encadena con F (identidad I-3) | [LLC L78], [LLC L448], [LLC L458] |
| I | Type2 | Texto | Por confirmar | Regla | Asistente | — | «Income» en los cobros | [LLC L149] |
| J | New category (GL) | Texto de catálogo | Sí | Regla | Asistente; Daniel corrige | Flujo de caja y P&L | Como en CC; «Sales Revenue» como texto literal | [LLC L275], [LLC L448], [LLC L469] |
| K | Sub-Cat | Texto de catálogo | Por confirmar | Regla | Asistente | Flujo de caja | Subcuenta válida de J (HD-02) | [LLC L469] |
| L | Vendor (contraparte) | Texto | Condicional (R-131, R-132) | Regla | Asistente | — | En blanco en préstamos, transferencias a Colombia y Dubái, pagos de tarjeta e ingresos | [LLC L141] |
| M | Description3 (programa o producto) | Texto | Condicional | Regla | Asistente | Flujo de caja | Solo una etiqueta de programa o producto | [LLC L141], [LLC L448] |
| N | Notes (contexto) | Texto | No | Regla | Asistente | — | Solo contexto: factura, tramo, «confirm source», destinatario de Zelle | [LLC L141] |
| O | Country/City (unidad de negocio) | Enumerado: USA, Colombia, Dubai | Sí | Regla (3.2.c) | Asistente | P&L por unidad (Inferido) | Uno de los tres | [LLC L157] |
| P | PO# («Internal») | Texto: «Internal», PO o ADM | Sí | Regla; ADM (columna Por confirmar, P-T4-11) | Asistente y Daniel | Pestañas de proyecto; informes a pedido | Un ADM nunca se revierte | [LLC L51], [LLC L52], [LLC L127], [LLC L155] |
| Q | «Others» | Por confirmar | Por confirmar | Auxiliar | Por confirmar | — | HD-05 | [LLC L127], [LLC L129] |
| R | MonthKey | Número de serie | Sí | Calculado | Asistente | — | HD-07 | [LLC L76] |
| S | Acct | Texto fijo de la cuenta; el valor está en `fuentes/` | Sí | Calculado | Asistente | — | Valor fijo | [LLC L76] |
| T–V | Auxiliares | Texto fijo «Internal» | Sí | Regla | Asistente | — | Valor fijo | [LLC L76] |
| W | MPO# match | Por confirmar | Por confirmar | Auxiliar | Por confirmar | — | HD-05 | [LLC L127] |

La banda naranja de las filas nuevas va de A a P [LLC L82] — Explícito.

### 2.4 Recorrido de los datos

1. CSV de Chase → motor de la skill, que lee `rules/inflight.json`, `ds_vendors.json` y el historial → pestañas CC y ChK del archivo de trabajo [LLC L65], [LLC L109], [LLC L137], [LLC L159] — Explícito.
2. Archivo de trabajo → revisión de Daniel → copia → archivo principal [LLC L309], [S 15:06] — Explícito; que el destino sea el libro maestro v9 es Inferido [LLC L32].
3. Libro maestro → SUMIFS → P&L, Dashboard y Weekly Cash Analysis [LLC L448–L449], [LLC L469], [LLC L498] — Explícito; esas fórmulas son del historial de construcción del flujo de caja y su vigencia está Por confirmar (P-27).
4. La pestaña CC del archivo de trabajo también la usan la conciliación con el ERP, que cambia los colores de H y el PO de S, y la comparación con el LLM de TI, que añade PO [LLC L226], [LLC L241–L253], [LLC L283] — Explícito.
5. Las correcciones de Daniel pasan a ser el historial de la ejecución siguiente [LLC L137] — Inferido.

### 2.5 Huecos de datos

| ID | Lo que no se sabe | Efecto | Pregunta |
|---|---|---|---|
| HD-01 | Las columnas reales de los dos CSV de Chase y sus valores posibles (categoría, tipo, formato del importe). Hoy se infieren de 36PP | No se puede comprobar la lectura ni el signo | P-T4-02 (global: [P-26](../../01-contexto/preguntas-abiertas.md)) |
| HD-02 | El catálogo de cuentas y subcuentas válidas para J y K, con su texto exacto | No se puede validar J ni K | P-T4-02 ([P-34](../../01-contexto/preguntas-abiertas.md)) |
| HD-03 | El mapa de palabras clave y la función que normaliza la descripción | R-130, R-140 y la firma no se pueden probar | P-T4-02 |
| HD-04 | Las columnas de CC y ChK en el libro maestro | No se sabe si la copia conserva el orden | P-T4-01 ([P-27](../../01-contexto/preguntas-abiertas.md)) |
| HD-05 | Quién llena y con qué: en CC, Q, R, Y y Z, y después T y U; en ChK, Q y W | Columnas sin regla | P-T4-21 |
| HD-06 | Los valores posibles de I en CC, salvo el del pago de tarjeta | El flujo de caja depende de I | P-T4-02 |
| HD-07 | Qué fecha usa la clave de mes (AA de CC, R de ChK) | Mes equivocado en una fila de fin de mes | P-T4-02 |
| HD-08 | Qué pasa con una tarjeta que no está en la tabla de titulares | Fila sin titular ni marcas | P-T4-21 |
| HD-09 | El contenido de `ds_vendors.json` | R-207 no se puede probar | P-T4-02 |
| HD-10 | En qué zona horaria se mide «hoy» | Filas de un día no cerrado | P-T4-29 |

## 3. Modelo de reglas

**Cómo leer las tablas:**

- **Bloque**, de dónde sale cada regla:
  - **Actual:** bloque de estado actual de la guía [LLC L70–L105], que manda sobre el texto anterior [LLC L72].
  - **Antigua:** texto anterior de la guía [LLC L107–L218]. Vale mientras no choque con el bloque actual ni con la configuración.
  - **Comparación:** criterio fijado en la comparación con el LLM de TI [LLC L274–L280]. Que el motor de T4 lo aplique es Inferido (S-14).
  - **Grabación:** dicho en la sesión o en la reunión de arranque.
  - **Método:** aporte de la metodología. No es proceso actual y no cuenta para medir la fidelidad.
- **P-34:** todas las reglas se confirman contra `rules/inflight.json` [LLC L66]. La columna dice «Sí» cuando la regla no se puede completar sin ese archivo: texto exacto, patrón, lista, umbral u orden.
- Cada tabla declara su **política de resolución** y su **regla por defecto**. Las reglas «b» son el «si no» de la regla del mismo número.

### 3.1 Selección de filas: importar, omitir o preguntar

**Entradas**

| Entrada | Tipo | Valores posibles | Fuente |
|---|---|---|---|
| E1 Marca del CSV | Texto (nombre del archivo) | Sin prefijo; «Processed -» | [LLC L117] |
| E2 Importe | Número o texto | Numérico; vacío; no numérico | [LLC L80] |
| E3 Fecha de contabilización respecto del corte | Fecha | Posterior; igual o anterior | [LLC L80] |
| E4 ¿La fecha de contabilización es hoy? | Booleano | Sí; no | [LLC L80] (que se use la fecha de contabilización es Inferido) |
| E5 ¿La firma ya está en el archivo? | Booleano | Sí; no | [LLC L80] |
| E6 ¿Es una transferencia grande con otra idéntica? | Booleano, con el umbral «grande» | Sí; no | [LLC L89], [LLC L96] (umbral no documentado) |
| E7 ¿Hay otra fila idéntica en el mismo lote? | Booleano | Sí; no | — (la guía no lo dice; H-02) |

**Política de resolución: Prioridad.**

- Gana la regla de prioridad más alta; 1 es la más alta.
- Omitir gana sobre Preguntar, y Preguntar gana sobre Importar. Motivo: importar una fila dos veces descuadra el saldo. Las omisiones de R-002 y R-003 se recuperan en la ejecución siguiente solo si el CSV todavía cubre esa fecha (no siempre a fin de mes, H-18); las de R-004 no se recuperan, porque el corte solo avanza (H-01) — Inferido.

| ID | Prioridad | Condición | Salida | Ejemplo sintético | Fuente | Bloque | P-34 | Etiqueta |
|---|---|---|---|---|---|---|---|---|
| R-001 | 1 | E1 = «Processed -» | Omitir el archivo | Un CSV de tarjeta cuyo nombre empieza por «Processed -» no se abre | [LLC L117], [S 11:35] | Antigua y sesión | — | Explícito |
| R-002 | 2 | E2 = vacío o no numérico | Omitir la fila; entra en otra ejecución si el CSV todavía la trae | Un cargo de hotel aún pendiente llega sin importe y no se importa todavía | [LLC L80], [LLC L115] | Actual | — | Explícito; la recuperación depende de la ventana del CSV (H-18) |
| R-003 | 3 | E4 = sí | Omitir la fila: el día no está cerrado | Un cargo de supermercado de esta mañana espera a la ejecución siguiente | [LLC L80] | Actual | — | Explícito; la zona horaria, Por confirmar (S-04) |
| R-004 | 4 | E3 = igual o anterior | Omitir la fila, sin aviso | Una comida del día del corte, ya cargada antes, no se repite. Otra del mismo día que el banco publica después tampoco entra | [LLC L80] | Actual | — | Explícito. Choca con «importar toda línea» si la fila falta en el archivo (H-01). La sesión habla de la «última fecha» [S 12:13]; coincide con la fila superior si se mantiene el orden (D-T4-14) |
| R-005 | 5 | E3 = posterior y E5 = sí | Omitir la fila | Una fila posterior al corte que ya está en el archivo no se duplica | [LLC L80] | Actual | Sí: normalización de la firma | Explícito. También omite sin preguntar una segunda transferencia idéntica si la primera ya entró en un lote anterior (H-19) |
| R-006 | 6 | E3 = posterior, E5 = no y E6 = sí | Preguntar a Daniel antes de importar la segunda | Dos abonos internacionales iguales del mismo cliente y el mismo día: se pregunta por el segundo | [LLC L96] | Actual | Sí: umbral | Explícito; que la primera se importe sin preguntar es Inferido |
| R-007 | 7 | E3 = posterior, E5 = no y E6 = no | Importar. Toda línea real entra, aunque después haya que dividirla | Entra un taxi de ayer; entra también la cuota del préstamo, con su nota de división | [LLC L78], [LLC L80] | Actual | — | Explícito. Si E7 = sí (dos cafés idénticos el mismo día), no está escrito si entran los dos (H-02) |
| R-099 | Mínima | No aplica ninguna regla: fecha ilegible, cuenta sin identificar o columnas inesperadas | SIN CLASIFICAR → revisión manual | Un CSV con una columna renombrada por el banco | [Metodología](../../00-metodologia.md) | Método | — | Inferido; la guía no lo define |

### 3.2 Categorización

**Entradas**

| Entrada | Tipo | Valores posibles | Fuente |
|---|---|---|---|
| E1 Cuenta | Enumerado | CC; ChK | [LLC L122] |
| E2 Patrón de la descripción | Enumerado | PT-01 a PT-28 (tabla 3.2-A); ninguno | [LLC L89–L101], [LLC L141–L151] |
| E3 Sentido del importe | Enumerado | Cargo (negativo); abono (positivo) | [LLC L194], [LLC L469] |
| E4 Importe frente a su umbral | Enumerado | Habitual; no habitual; en la tabla; fuera de la tabla; pequeño; mínimo (ver 3.4) | [LLC L78], [LLC L99], [LLC L101] |
| E5 Originador de nómina | Enumerado | Impuestos y neto; comisión de la plataforma (identificadores en `fuentes/`) | [LLC L143] |
| E6 Historial de la descripción | Enumerado | Moda única de J, K y L; empate; sin historial | [LLC L137] |
| E7 Mapa de palabras clave | Booleano | Coincide; no coincide | [LLC L137] |
| E8 Categoría del CSV (solo CC) | Enumerado | Food & Drink; Gas; Travel; Entertainment; Office; Bills & Utilities; alojamiento; otra | [LLC L137], [LLC L276] |
| E9 Día del cobro frente al día de corte (solo Apple) | Enumerado | Hasta el día de corte; después | [LLC L99] |

**Salidas:** nivel de la cascada; I (tipo); J (cuenta); K (subcuenta); L (proveedor); M o N (etiqueta y notas); acción (ninguna, preguntar o revisión).

**Política de resolución: Prioridad, por nivel.**

- Orden: N1 regla fija > N2 historial > N3 palabra clave > N4 categoría del banco con marca de revisión > N5 regla por defecto.
- **Fuentes del orden:**
  - lo aprobó Natalia el 2026-12-11 (revisión AS-1, punto 5) como hipótesis de modelado;
  - el texto anterior dice «primero el historial» [LLC L137];
  - el bloque actual, que manda [LLC L72], añade reglas fijas por proveedor y una corrección forzada para American Airlines que se aplica sobre lo que dé la cascada [LLC L101];
  - «seguir la regla, no el historial viejo» [LLC L153] vale solo para las marcas internas (3.2.b).
- **Etiqueta:** el orden entre N1 y N2 es Inferido (H-04, P-T4-17).
- **Dentro de N1:**
  - los patrones no se solapan por construcción, porque cada uno exige un texto o un beneficiario distinto;
  - los cuatro que empiezan por «Intuit» se separan por lo que sigue a esa palabra (PT-08, PT-12, PT-14 y PT-15);
  - una regla por importe gana a la general del mismo patrón (R-109b sobre R-109, R-119 sobre R-107, R-120b sobre R-120);
  - hoteles: R-127 y R-127b > R-126 > R-125, porque la categoría del banco es el criterio con el que la comparación juzga el archivo de T4 [LLC L274], [LLC L276].

  Todo esto es Inferido; los textos exactos están en el JSON (P-34).
- **Nombres de cuentas:** se citan por su nombre. El texto exacto, con su código, está en `rules/inflight.json`.

**Tabla 3.2-A. Catálogo de patrones de la descripción.** Las reglas sobre texto libre necesitan casos de prueba propios; cada patrón lleva uno que debe coincidir y otro que no. Los textos exactos están en la configuración (P-34).

| ID | Cuenta | Patrón | Debe coincidir | No debe coincidir | Fuente |
|---|---|---|---|---|---|
| PT-01 | ChK | Proveedor de nómina con el originador de impuestos y neto | Cargo de nómina con ese originador | Comisión de la misma plataforma | [LLC L143] |
| PT-02 | ChK | Proveedor de nómina con el originador de comisión | Comisión mensual de la plataforma | Cargo de nómina de un grupo | [LLC L143] |
| PT-03 | ChK | Transferencia nacional al contratista A | Transferencia quincenal con el nombre de su sociedad | Transferencia a otro consultor individual | [LLC L144] |
| PT-04 | ChK | Transferencia desde otro banco al contratista B | Transferencia de fin de mes con su nombre | Transferencia al contratista A | [LLC L144] |
| PT-05 | ChK | Transferencia internacional a Bancolombia | Transferencia internacional con ese banco | Transferencia nacional | [LLC L145] |
| PT-06 | ChK | WIO Bank, Abu Dhabi o «Collaboration Fee Tranche» | Transferencia con «Collaboration Fee Tranche» | Transferencia a Bancolombia | [LLC L146] |
| PT-07 | ChK | Proveedor con nombre de TI (con «Invoice»), legal o seguros | Transferencia al proveedor de TI con número de factura | Transferencia a un proveedor sin ficha | [LLC L90], [LLC L95], [LLC L147] |
| PT-08 | ChK | Suscripción contable «INTUIT *» | Cargo de la suscripción contable | «INTUIT» seguido de dígitos | [LLC L95], [LLC L147] |
| PT-09 | ChK | Telefonía con nombre | Cargo mensual del operador | Cargo de internet satelital | [LLC L95] |
| PT-10 | ChK | Abono de cliente: DEPOSIT ID, FEDWIRE o CHIPS, REMOTE ONLINE DEPOSIT, BOOK TRANSFER CREDIT, Bill.com o cliente con nombre | Depósito remoto de un cheque de cliente | Transferencia desde otra cuenta propia | [LLC L91], [LLC L148–L149] |
| PT-11 | ChK | «Payment to Chase card» | Pago semanal de la tarjeta | Pago a otra tarjeta | [LLC L150] |
| PT-12 | ChK | «Intuit Financing» o «QBC_PMTS» | Cuota del préstamo | Disposición de la línea de crédito | [LLC L78], [LLC L150] |
| PT-13 | ChK | SBA EIDL | Cargo mensual del préstamo SBA | Cuota del préstamo de Intuit | [LLC L150] |
| PT-14 | ChK | WebBank o Intuit GPWEB | Abono por disposición de la línea | Cuota del préstamo | [LLC L95] |
| PT-15 | ChK | Intuit Payment Solutions o «INTUIT» seguido de dígitos | Par de abono y comisión de cobros con tarjeta | Suscripción «INTUIT *» | [LLC L94] |
| PT-16 | ChK | Zelle a una persona | Zelle con nombre y apellido | Zelle a un restaurante (P-T4-37) | [LLC L151] |
| PT-17 | ChK | Transferencia de consultoría a un grupo consultor o a un banco de México | Transferencia al grupo consultor | Transferencia al consultor individual | [LLC L93], [LLC L95] |
| PT-18 | ChK | Transferencia en línea a otra cuenta corriente propia | Transferencia interna en línea | Transferencia a un tercero | [LLC L95], [LLC L190], [LLC L277] |
| PT-19 | ChK | Transferencia nacional a un consultor individual | Transferencia con su nombre | Transferencia al contratista A | [LLC L92] |
| PT-20 | CC | American Airlines | Cargo de la aerolínea | Cargo de una agencia de viajes | [LLC L101] |
| PT-21 | CC | Apple.com/Bill | Cargo de suscripción de Apple | Compra en una tienda física de la marca | [LLC L99] |
| PT-22 | CC | Proveedor de tarjeta con nombre: despacho legal, Runpod o Metropolis Parking | Cargo de estacionamiento de ese proveedor | Otro estacionamiento | [LLC L97] |
| PT-23 | CC | Proveedor que el banco clasifica como «Bills & Utilities» y no lo es: Google Workspace, permisos, Starlink, hoteles, alquiler de carros, estacionamientos | Permiso municipal con esa categoría | Internet de oficina con esa categoría | [LLC L214] |
| PT-24 | CC | Hotel | Cargo de un hotel | Cargo de una aerolínea | [LLC L276] |
| PT-25 | CC | Dos proveedores de hotel con nombre | Reserva por el programa de fidelidad de hoteles | Otro hotel | [LLC L215] |
| PT-26 | CC | Visado | Tasa de visado | Tasa de pasaporte (Por confirmar) | [LLC L216], [LLC L277] |
| PT-27 | CC | Correcciones puntuales: micromovilidad, aerolínea regional, almacenamiento en la nube, mensajería | Viaje en patinete eléctrico | Taxi | [LLC L212], [LLC L216] |
| PT-28 | ChK | Abono mínimo de verificación de un cliente | Abono mínimo antes de un pago grande del mismo cliente | Abono normal del cliente | [LLC L214] |

**Tabla 3.2-B. Reglas fijas de la cuenta corriente (N1; E1 = ChK).**

| ID | E2 Patrón | E3 Sentido | E4 Importe | Salida | Ejemplo sintético | Fuente | Bloque | P-34 | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|
| R-101 | PT-01 | Cargo | Habitual del grupo | J = salarios o impuestos de nómina, según el importe habitual de cada grupo; L = grupo de nómina A o B | Cargo de nómina por el importe habitual de impuestos del grupo A → impuestos de nómina; L = grupo de nómina A | [LLC L143] | Antigua | Sí: identificadores e importes | Explícito. La sesión lo describe como manual y por historial [S 21:02], [S 23:37–24:17] (D-T4-21) |
| R-101b | PT-01 | Cargo | No habitual | No está escrito. Propuesta: revisión con pregunta | Cargo de nómina que no coincide con ningún grupo → revisión | — | Método | Sí | Por confirmar (P-T4-36) |
| R-102 | PT-02 | Cargo | — | J = «Legal & Professional  Services» (con doble espacio); K = comisiones de procesamiento de nómina; L = plataforma de nómina | Comisión de la plataforma → servicios profesionales, subcuenta de nómina | [LLC L143] | Antigua | Sí: texto exacto | Explícito |
| R-103 | PT-03 o PT-04 | Cargo | Habitual del contratista | J = contratistas; L = contratista | Transferencia quincenal al contratista A por su importe habitual → contratistas | [LLC L144] | Antigua | Sí: beneficiarios e importes | Explícito |
| R-103b | PT-03 o PT-04 | Cargo | No habitual | No está escrito. Propuesta: revisión | Transferencia al contratista B por un importe fuera de lo habitual → revisión | — | Método | Sí | Por confirmar (P-T4-36) |
| R-104 | PT-05 | Cargo | — | J = honorarios de servicios de Colombia; L en blanco; unidad por R-172 | Transferencia de fin de mes a Bancolombia → honorarios de Colombia | [LLC L141], [LLC L145] | Antigua | — | Explícito |
| R-105 | PT-06 | Cargo | — | J = fotografía y video; M = «Droneview Photography»; N = «Collaboration fee - Tranche N»; L en blanco; unidad por R-171 | Transferencia con «Collaboration Fee Tranche» → fotografía y video | [LLC L141], [LLC L146] | Antigua | — | Explícito |
| R-106 | PT-07 | Cargo | — | Su cuenta y su subcuenta; L = proveedor; N = número de factura o contexto | Transferencia al proveedor de TI con «Invoice» → TI y nube, con la factura en N | [LLC L90], [LLC L95], [LLC L147] | Actual y antigua | Sí: lista de proveedores | Explícito |
| R-117 | PT-08 | Cargo | — | J = suscripciones SaaS; L = Quickbooks; M = «QuickBooks Online» | Cargo mensual de la suscripción contable → SaaS | [LLC L95], [LLC L147] | Actual y antigua | — | Explícito; que llegue por la cuenta corriente y no por la tarjeta está Por confirmar (P-T4-23) |
| R-118 | PT-09 | Cargo | — | J = internet; L = operador | Cargo mensual del operador de telefonía → internet | [LLC L95] | Actual | — | Explícito; la cuenta de pago, Por confirmar (P-T4-23) |
| R-119 | PT-10 | Abono | Mínimo | J = otros gastos misceláneos | Abono mínimo de verificación de un cliente nuevo → otros gastos misceláneos | [LLC L214] | Antigua | Sí: umbral (U-10) | Explícito; el umbral, Por confirmar |
| R-107 | PT-10 | Abono | Cualquier otro | J = «Sales Revenue», como texto literal; I = «Income»; N = «…confirm source»; L en blanco | Un depósito remoto de un cliente → ventas, con N pidiendo confirmar el origen | [LLC L91], [LLC L141], [LLC L148–L149], [LLC L275] | Actual, antigua y comparación | — | Explícito; que exija abono es Inferido del incidente de [LLC L194] |
| R-107b | PT-10 | Cargo | — | No está escrito. Propuesta: revisión; nunca ventas | Un movimiento con texto de abono de cliente pero con signo de cargo → revisión | [LLC L194] | Método | — | Inferido |
| R-108 | PT-11 | Cargo | — | J = «Credit card payment»; L en blanco | El pago semanal de la tarjeta → pago de tarjeta | [LLC L141], [LLC L150] | Antigua | — | Explícito |
| R-109 | PT-12 | Cargo | Habitual | J = préstamo a plazo de QuickBooks; M = etiqueta del préstamo; N = nota para dividir a mano (préstamo, línea de crédito e intereses); L en blanco; naranja; se menciona en el resumen | La cuota mensual → préstamo, con la nota de división | [LLC L78], [LLC L141], [LLC L150] | Actual | — | Explícito |
| R-109b | PT-12 | Cargo | No habitual | Lo mismo que R-109, y además se avisa a Daniel | Una cuota mucho mayor que la habitual, por ejemplo por cancelación → préstamo, nota y aviso | [LLC L78] | Actual | Sí: umbral (U-01) | Explícito |
| R-110 | PT-13 | Cargo | — | J = intereses; K = SBA; M = etiqueta del préstamo SBA; L en blanco | El cargo mensual del préstamo SBA → intereses SBA | [LLC L141], [LLC L150] | Antigua | — | Explícito |
| R-111 | PT-14 | Abono | — | J = línea de crédito de QuickBooks; L en blanco | Un abono por disposición de la línea → línea de crédito | [LLC L95], [LLC L141] | Actual | — | Explícito; L en blanco es Inferido de la regla de préstamos |
| R-112 | PT-15 | — | — | J = «Ask My Accountant»; N = «Intuit QB Payments settlement - confirm» | Un par de abono y comisión que se anulan → «Ask My Accountant» | [LLC L94] | Actual | — | Explícito |
| R-113 | PT-16 | Cargo | — | J = «Ask My Accountant»; N = «Zelle to <nombre> - confirm payee». No se adivina a quién se paga | Un Zelle a una persona sin ficha → «Ask My Accountant» | [LLC L151], [LLC L188] | Antigua | — | Explícito; cómo se distingue una persona de un negocio está Por confirmar (P-T4-37) |
| R-114 | PT-17 | Cargo | — | J = «Ask My Accountant»; queda como asunto abierto | Transferencia de consultoría sin cuenta definida → «Ask My Accountant» | [LLC L93], [LLC L95] | Actual | — | Explícito; la cuenta definitiva, Por confirmar |
| R-115 | PT-18 | Cargo | Importe concreto | J = comisión de ventas | Transferencia interna por su importe concreto → comisión de ventas | [LLC L95], [LLC L277] | Actual y comparación | Sí: importe (U-08) | Explícito |
| R-115b | PT-18 | Cargo | Otro importe | No está escrito; el historial la reparte entre comisión de ventas y honorarios de consultoría. Propuesta: revisión | Transferencia interna por otro importe → revisión | [LLC L190] | Método | Sí | Por confirmar (P-T4-36) |
| R-116 | PT-19 | Cargo | — | J = otros honorarios de consultoría; L = consultor | Transferencia nacional al consultor individual → otros honorarios | [LLC L92] | Actual | — | Explícito |

**Tabla 3.2-C. Reglas fijas de la tarjeta (N1; E1 = CC).**

| ID | E2 Patrón | E4 Importe | E8 Categoría del banco | Salida | Ejemplo sintético | Fuente | Bloque | P-34 | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|
| R-120 | PT-20 | De pasaje | — | J = viajes; K = pasajes aéreos. Nunca transporte terrestre: el script corrige cualquier fila que caiga ahí | Un cargo de la aerolínea con importe de pasaje que el historial ponía como transporte terrestre → pasajes aéreos | [LLC L101] | Actual | — | Explícito |
| R-120b | PT-20 | Pequeño | — | J = servicios de viaje | Un cargo pequeño de la aerolínea sin vuelo que le corresponda → servicios de viaje | [LLC L101], [S 16:30], [S 37:23] | Actual y grabación | Sí: umbral (U-09) | Explícito que «puede» ir ahí y que Daniel lo juzga por el importe; el umbral, Por confirmar (P-T4-33) |
| R-121 | PT-21 | En la tabla | — | J = suscripciones; K = aplicaciones; L = proveedor según la tabla | Un cargo de Apple con un importe de la tabla → el proveedor de la tabla | [LLC L99] | Actual | Sí: tabla (U-02) | Explícito |
| R-122 | PT-21 | Importe compartido | — | Con E9 = hasta el día de corte, L = Google Photos; con E9 = después, L = iCloud+. El día está en `fuentes/` | El importe compartido cobrado después del día de corte → iCloud+ | [LLC L99] | Actual | Sí: importe y día (U-03) | Explícito; qué fecha cuenta, Por confirmar (P-T4-39) |
| R-123 | PT-21 | Fuera de la tabla | — | Preguntar. Con el visto bueno, L = «Apple.com/Bill» y amarillo | Un importe de Apple nunca visto → pregunta y fila amarilla | [LLC L99] | Actual | Sí (U-02) | Explícito |
| R-124 | PT-22 | — | — | Su cuenta: legal; TI y nube; gastos de vehículo | Un cargo del estacionamiento con nombre → gastos de vehículo | [LLC L97] | Actual | — | Explícito. La suscripción contable y la telefonía, que antes estaban aquí, son reglas de cuenta corriente (R-117, R-118) |
| R-127 | PT-24 | — | Food & Drink | J = comidas | Consumo de restaurante en un hotel → comidas | [LLC L276] | Comparación | — | Explícito como criterio de la comparación |
| R-127b | PT-24 | — | Alojamiento | J = servicios de viaje | Noche de hotel → servicios de viaje | [LLC L276] | Comparación | — | Ídem |
| R-126 | PT-25 | — | — | J = servicios de viaje | Reserva por el programa de fidelidad de hoteles → servicios de viaje | [LLC L215] | Antigua | — | Explícito |
| R-125 | PT-23 | — | Bills & Utilities | La cuenta propia de cada uno, no la del banco | Un permiso municipal que el banco clasifica como servicios → su cuenta propia | [LLC L214] | Antigua | Sí: cuentas | Explícito; para hoteles, ver la política (P-T4-25) |
| R-128 | PT-26 | — | — | J = servicios de viaje | Tasa de visado → servicios de viaje | [LLC L216], [LLC L277] | Antigua y comparación | — | Explícito |
| R-129 | PT-27 | — | — | Micromovilidad → transporte terrestre; aerolínea regional → pasajes; almacenamiento en la nube → suscripciones SaaS; mensajería y otras correcciones → su cuenta en la configuración | Un viaje en patinete eléctrico → transporte terrestre | [LLC L212], [LLC L216] | Antigua | Sí: lista y cuentas | Explícito |

**Tabla 3.2-D. Respaldo: historial, palabras clave y categoría del banco (N2 a N5).**

| ID | Nivel | Condición | Salida | Ejemplo sintético | Fuente | Bloque | P-34 | Etiqueta |
|---|---|---|---|---|---|---|---|---|
| R-130 | N2 | Ninguna regla N1; E6 = moda única | J, K y L = moda del historial | Una cafetería que siempre fue comidas → comidas | [LLC L137], [S 12:34–12:49] | Antigua y sesión | Sí: normalización | Explícito; si el historial incluye filas sin revisar y cuántas filas bastan, Por confirmar (P-T4-24) |
| R-130b | N2 | Ninguna N1; E6 = empate | No está escrito. Propuesta: revisión | Un comercio con tantas filas en comidas como en entretenimiento → revisión | — | Método | Sí | Por confirmar (P-T4-24) |
| R-140 | N3 | Sin N1 ni N2; E7 = coincide | La cuenta del mapa | Un comercio nuevo con «parking» en la descripción → estacionamiento | [LLC L137] | Antigua | Sí: mapa | Explícito |
| R-151 | N4 | CC; sin N1, N2 ni N3; E8 = Food & Drink | Comidas, con marca de revisión | Un restaurante nuevo → comidas, para revisar | [LLC L97], [LLC L137] | Actual y antigua | Sí | Explícito. Probable origen de los errores de [S 16:17–16:46] (Inferido) |
| R-152 | N4 | Ídem; E8 = Gas | Gastos de vehículo (subcuenta en la configuración), con marca de revisión | Una gasolinera nueva → gastos de vehículo | [LLC L129], [LLC L137] | Antigua | Sí | Explícito la cuenta; el nombre de la subcuenta, Por confirmar |
| R-153 | N4 | Ídem; E8 = Travel | Viajes: transporte terrestre, pasajes o servicios de viaje, con marca de revisión | Una empresa de traslados nueva → viajes | [LLC L137] | Antigua | Sí | Explícito; cómo se elige entre las tres, Por confirmar (H-27) |
| R-154 | N4 | Ídem; E8 = Entertainment | La cuenta de la configuración, con marca de revisión | Un cine → esa cuenta | [LLC L137] | Antigua | Sí | Explícito el código; el nombre de la cuenta, Por confirmar |
| R-155 | N4 | Ídem; E8 = Office | Suscripciones SaaS, con marca de revisión | Una tienda de software nueva → SaaS | [LLC L95], [LLC L137] | Antigua | Sí | Explícito |
| R-156 | N4 | Ídem; E8 = Bills & Utilities | Internet, con marca de revisión | Un proveedor de servicios nuevo → internet | [LLC L95], [LLC L137] | Antigua | Sí | Explícito |
| R-157 | N4 | Ídem; E8 = otra | No está escrito: la guía termina la lista con «etc.». Cae en R-199 | Un comercio nuevo con una categoría del banco que no está en la lista → R-199 | [LLC L137] | Método | Sí | Por confirmar (H-27) |
| R-199 | N5 (mínima) | No aplica ninguna regla | Hoy: la fila queda marcada para revisión, con el naranja de toda fila nueva. Propuesta: SIN CLASIFICAR → revisión manual | Una transferencia de un ordenante desconocido en ChK | [LLC L137], [metodología](../../00-metodologia.md) | Método | — | Explícito que no se adivina; el estado propio es aporte del método (P-T4-05) |

**Tabla 3.2-E. Proveedor y textos de L, M y N.** Política: Prioridad (1 es la más alta).

| ID | Prioridad | Condición | Salida | Ejemplo sintético | Fuente | Bloque | P-34 | Etiqueta |
|---|---|---|---|---|---|---|---|---|
| R-131 | 1 | ChK; préstamo, transferencia a Colombia o a Dubái, pago de tarjeta o ingreso | L en blanco; el nombre, si lo hay, va en M o en N | Un pago de tarjeta → L vacío | [LLC L141] | Antigua | — | Explícito |
| R-132 | 2 | ChK; contraparte con nombre: proveedor, contratista o grupo de nómina | L = nombre. M solo para una etiqueta de programa o producto; N solo para contexto: factura, tramo, «confirm source» o destinatario de Zelle | Transferencia al contratista A → L = contratista A | [LLC L141] | Antigua | — | Explícito |
| R-133 | 2 | Proveedor con variantes de nombre (sucursales o locales) | L = marca matriz | Dos locales de la misma cadena de restaurantes → la misma marca en L | [LLC L278] | Comparación | — | Explícito como criterio de la comparación |
| R-134 | 3 | El banco muestra el nombre legal o el del terminal de pago, y el recibo muestra el nombre comercial | Gana el nombre comercial del recibo | Un cargo que el banco muestra con el nombre del terminal de pago y cuyo recibo es de una gasolinera → la gasolinera | [R 19:53] | Grabación (Daniel, sobre el módulo de gastos) | — | Explícito lo dicho; en T4 no hay recibos a mano, por lo que su aplicación está Por confirmar (P-T4-35) |
| R-139 | Mínima | Sin nombre identificable | L en blanco y revisión | Un cargo con descripción ilegible | [Metodología](../../00-metodologia.md) | Método | — | Inferido |

**Tabla 3.2-F. Reglas dichas en la reunión de arranque para el módulo de gastos.** Política: Recolectar. Son señales: devuelven todas las que se disparan y no cambian J por sí solas. La guía de T4 no las recoge (D-T4-30); se modelan para que Daniel diga si aplican.

| ID | Condición | Salida | Ejemplo sintético | Fuente | Bloque | Etiqueta |
|---|---|---|---|---|---|---|
| R-185 | Gasto sin PO, que no es de equipo ni de vehículo de la empresa y no encaja con ningún gasto común | Preguntar si es personal. Lo personal no está prohibido, pero se identifica para descontarlo del salario; la marca debe poder recibirse y editarse desde Finanzas | Un cargo de una tienda de ropa en la tarjeta de un titular → pregunta «¿personal?» | [R 08:42–10:53] | Grabación (Miki) | Explícito lo dicho; en T4 no existe (D-T4-05, P-T4-07) |
| R-186 | Pago recurrente a un proveedor con el que hay un contrato | Registrarlo como contrato, no como suscripción, para que se encuentre como tal | Un pago mensual a un proveedor de soporte de equipos → contrato con TI | [R 42:50] | Grabación (Miki) | Explícito lo dicho; si el catálogo de T4 tiene una cuenta o una marca de contrato está Por confirmar (P-T4-34) |
| R-189 | Ninguna | Sin señal | — | [Metodología](../../00-metodologia.md) | Método | — |

### 3.2.b Marcas internas

Política: Prioridad (1 es la más alta). Estas marcas siguen la regla, no el historial viejo [LLC L153] — Explícito.

| ID | Prioridad | Condición | Salida | Ejemplo sintético | Fuente | Bloque | P-34 | Etiqueta |
|---|---|---|---|---|---|---|---|---|
| R-160 | 1 | La celda del PO ya tiene un PO que empieza por «ADM» | Se conserva; nunca se cambia por «Internal» y nunca se asigna un ADM de forma automática | Una fila que Daniel pasó a ADM se desplaza intacta | [LLC L50], [LLC L155] | Contexto global y antigua | — | Explícito; en ChK, la columna (O o P) está Por confirmar (P-T4-11) |
| R-161 | 2 | CC; titular A o titular B | P = «Yes»; S = «Internal»; V–X = «Internal» | Una comida pagada con la tarjeta del titular A → interna | [LLC L50], [LLC L76], [LLC L153] | Actual y antigua | — | Explícito |
| R-162 | 2 | CC; J = suscripciones o servicios (Utilities) | P = «Yes»; S = «Internal»; V–X = «Internal» | Una suscripción de software en cualquier tarjeta → interna | [LLC L50], [LLC L153] | Contexto global y antigua | — | Explícito |
| R-163 | 3 | CC; ninguna de las anteriores | V–X = «No Info»; P y S, Por confirmar | Un taxi en la tarjeta de otro titular → «No Info» | [LLC L76] | Actual | — | Explícito para V–X |
| R-164 | 2 | ChK; fila nueva | P = «Internal»; T–V = «Internal» | Cualquier movimiento nuevo de la cuenta corriente | [LLC L76], [LLC L127] | Actual y antigua | — | Explícito; que se aplique a toda fila está Por confirmar |
| R-169 | Mínima | Ninguna de las anteriores | SIN CLASIFICAR → revisión manual | Una tarjeta nueva sin titular en la tabla | [Metodología](../../00-metodologia.md) | Método | — | Inferido |

### 3.2.c Unidad de negocio

Política: Prioridad (1 es la más alta). Es una etiqueta contable de unidad de negocio, no de geografía: un cargo en el exterior con la tarjeta del titular A sigue siendo USA salvo que una regla diga otra cosa [LLC L157] — Explícito.

| ID | Prioridad | Condición | Salida | Ejemplo sintético | Fuente | Bloque | P-34 | Etiqueta |
|---|---|---|---|---|---|---|---|---|
| R-170 | 1 | CC; K contiene «Colombia» | M = Colombia | Una subcuenta de TI de Colombia → Colombia | [LLC L157] | Antigua | — | Explícito; que tenga la prioridad más alta es Inferido (H-05) |
| R-174 | 2 | CC; titular A; J = TI, desarrollo | M = Colombia | Herramienta de desarrollo del titular A → Colombia | [LLC L157] | Antigua | — | Explícito |
| R-175 | 2 | CC; titular A; J = suscripciones; proveedor en una lista corta de software (en `fuentes/`) | M = Colombia | Software de video de la lista → Colombia | [LLC L157] | Antigua | Sí: lista | Explícito |
| R-175b | 2 | CC; titular A; J = suscripciones; proveedor fuera de la lista | M = USA | Una suscripción de diseño fuera de la lista → USA | [LLC L157] | Antigua | Sí: lista | Explícito |
| R-176 | 2 | CC; titular A; J = TI, nube | M = USA, salvo un proveedor de IA concreto (en `fuentes/`) | Alojamiento en la nube → USA | [LLC L157] | Antigua | — | Explícito; que ese proveedor vaya a Colombia es Inferido |
| R-178 | 3 | CC; titular A; cualquier otra cuenta | M = USA | Un taxi en el exterior con la tarjeta del titular A → USA | [LLC L157] | Antigua | — | Explícito: la guía pone ese ejemplo (P-T4-28 para confirmarlo) |
| R-177 | 3 | CC; resto de titulares | M = USA. En un grupo de titulares, «manual» | Comida de otro titular → USA | [LLC L157] | Antigua | — | Explícito; qué significa «manual» está Por confirmar |
| R-171 | 2 | ChK; J = fotografía y video | O = Dubai | Transferencia de colaboración → Dubái | [LLC L157] | Antigua | — | Explícito |
| R-172 | 2 | ChK; J = honorarios de servicios de Colombia | O = Colombia | Transferencia a Bancolombia → Colombia | [LLC L157] | Antigua | — | Explícito |
| R-173 | 3 | ChK; cualquier otro caso | O = USA | Pago de seguro → USA | [LLC L157] | Antigua | — | Explícito |
| R-179 | Mínima | Ninguna de las anteriores | SIN CLASIFICAR → revisión manual | Una tarjeta nueva sin titular en la tabla | [Metodología](../../00-metodologia.md) | Método | — | Inferido |

### 3.3 Marcas y estados (colores) de Inflight

**Política: Prioridad.** Conservar lo existente > amarillo confirmado > azul > naranja > regla por defecto. Las marcas cambian de una entidad a otra; esa es la corrección de RC-4.

| ID | Prioridad | Situación | Color y rango | Significado | Quién la pone y quién la quita | Ejemplo sintético | Fuente | Bloque | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|
| R-201 | 1 | Celda con un PO ADM | Se conservan el valor y el color | Revisión con los socios | Daniel | Fila ADM desplazada intacta | [LLC L155] | Antigua | Explícito |
| R-202 | 1 | Fila existente con relleno amarillo, rosa o magenta | Se conserva igual, byte a byte | Marca de Daniel o de otra tarea | T4 no la toca | Una fila amarilla de la semana anterior baja de posición sin cambios | [LLC L85] | Actual | Explícito; el significado del magenta está Por confirmar (P-T4-15) |
| R-203 | 1 | Fila existente con un naranja que Daniel no ha quitado | Se conserva | Pendiente de revisión | La pone T4; la quita Daniel | Fila del lote anterior aún naranja | [LLC L82] | Actual | Explícito |
| R-204 | 1 | H o S con un color de otra tarea (tabla siguiente) | Se conserva | Ver la tabla siguiente | Tarea del ERP, comparación con el LLM o Daniel | Importe rosa de un cargo sin recibo | [LLC L85], [LLC L249–L253], [LLC L283–L286] | Actual | Explícito el rosa; los demás colores, Inferido por la copia byte a byte |
| R-205 | 2 | Fila nueva cuyo proveedor tiene una fila amarilla, no está en la lista de supresión y Daniel lo confirma | Amarillo en lugar de naranja | Alerta de Daniel | T4, después de confirmar | Un cargo nuevo de un proveedor marcado antes → amarillo | [LLC L86] | Actual | Explícito; si cuenta un amarillo que solo está en la celda del PO, Por confirmar (P-T4-27) |
| R-206 | 2 | Fila nueva de Apple.com/Bill fuera de la tabla, con el visto bueno de Daniel | Amarillo; L = «Apple.com/Bill» | Daniel la termina de clasificar | T4 | Importe de Apple sin tabla → amarillo | [LLC L99] | Actual | Explícito |
| R-207 | 3 | Fila nueva con un proveedor nuevo de suscripciones | Azul claro #BDD7EE y «NEW» en la columna O de CC | Proveedor por confirmar | T4 | Software nuevo → azul y «NEW» | [LLC L133], [LLC L159] | Antigua | Explícito en el texto anterior; si sigue en uso con la banda naranja completa, Por confirmar (P-T4-26); que reemplace al naranja es Inferido |
| R-208 | 4 | Cualquier otra fila nueva, incluidos los proveedores de la lista de supresión | Naranja #FFC000 en toda la banda: CC A–S y ChK A–P, también las celdas vacías. Las columnas auxiliares quedan sin color | Nueva, pendiente de revisión | La pone T4; la quita Daniel al revisar | Un viaje en Uber nuevo → naranja sin preguntar | [LLC L82], [LLC L86] | Actual | Explícito |
| R-209 | 5 | Fila sin relleno | — | Revisada | Daniel, al quitar el naranja | Fila corregida y limpia | [LLC L82], [LLC L205] | Actual y antigua | Inferido |
| R-299 | Mínima | Relleno que no se reconoce | Se conserva y se informa | SIN CLASIFICAR → revisión manual | — | Un color que no está en la tabla | [Metodología](../../00-metodologia.md) | Método | Inferido |

**Colores que ponen otras tareas en la misma pestaña CC.** T4 no los pone, solo los conserva — Explícito:

| Color | Celda | Quién | Significado | Fuente |
|---|---|---|---|---|
| Rosa (del tema) | H | Tarea del ERP | El ERP indica que falta el recibo | [LLC L249] |
| Verde #92D050 | H | Tarea del ERP | Estaba en rosa y ahora el recibo está en el ERP | [LLC L250] |
| Rosa #FFC0CB | S | Tarea del ERP y comparación con el LLM | PO copiado en una celda vacía, desde el ERP o desde la hoja del LLM | [LLC L251], [LLC L283] |
| Morado claro #E4DFEC | S | Tarea del ERP | PO reemplazado con la aprobación de Daniel | [LLC L253] |
| Amarillo | S | Comparación con el LLM | PO en conflicto con la hoja del LLM | [LLC L284] |
| Naranja solo en la celda | S | Daniel | PO que no estaba en el chat de grupo, y que por eso el LLM no puede conocer | [LLC L285] |
| Azul | S | Daniel | PO que tiene el archivo de trabajo y falta en la hoja del LLM | [LLC L286] |

**Choques de significado** — Explícito: el amarillo de la celda del PO (conflicto) no es el amarillo de fila de Daniel (alerta); el azul de la celda del PO no es el azul de fila de proveedor nuevo; y la banda naranja de T4 ya dejó una celda del PO en naranja, que la tarea del ERP conservó [LLC L84–L86], [LLC L133], [LLC L283–L286], [LLC L300]. Qué hace la pregunta de amarillos con estos colores está Por confirmar (P-T4-27).

**Variantes por entidad.** Corrección aprobada de RC-4:

| Entidad | Fila nueva | Por revisar | Amarillo | Fuente |
|---|---|---|---|---|
| Inflight | Naranja #FFC000 en toda la banda | El mismo naranja, más las preguntas en el chat | Alerta de Daniel | [LLC L82], [LLC L84], [S 13:06] |
| Droneview | Naranja claro #FCE4D6 en R:V | Naranja #FFC000 con «Confirm» | — | [DV L158–L161] |
| 36PP | Naranja #FFC000, que significa «necesita revisión» | — | Amarillo #FFFF00 = revisado, se conserva | [36PP L84] |

### 3.4 Reglas por importe

Cada umbral es una entrada documentada; su valor está en `fuentes/` o falta. Ningún día ni importe se publica aquí.

| ID | Regla | Umbral | Valor | Si se cumple | Si no se cumple | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| U-01 | Cuota del préstamo de Intuit | Importe habitual de la cuota | `fuentes/` | Préstamo a plazo, con la nota de división (R-109) | Además, se avisa a Daniel; por ejemplo, si se canceló el préstamo (R-109b) | [LLC L78] | Explícito |
| U-02 | Apple.com/Bill | Tabla que asigna un proveedor a cada importe | `fuentes/` | El proveedor de la tabla (R-121) | Se pregunta y la fila va en amarillo (R-123) | [LLC L99] | Explícito |
| U-03 | Apple.com/Bill con un importe compartido | Importe concreto y día de corte del mes | `fuentes/` | Hasta el día de corte, un proveedor; después, el otro (R-122) | — | [LLC L99] | Explícito; qué fecha cuenta, Por confirmar (P-T4-39) |
| U-04 | Nómina por grupo | Importe habitual por grupo y por concepto | `fuentes/` | Grupo A o B, salarios o impuestos (R-101) | No está escrito. Propuesta: revisión (R-101b, Método) | [LLC L143] | Explícito; el caso contrario, Por confirmar (P-T4-36) |
| U-05 | Contratistas | Importe habitual y periodicidad | `fuentes/` | Contratistas, con su nombre en L (R-103) | No está escrito. Propuesta: revisión (R-103b, Método) | [LLC L144] | Explícito; el caso contrario, Por confirmar (P-T4-36) |
| U-06 | Transferencias grandes idénticas | «Grande» | No documentado | Se pregunta antes de importar la segunda (R-006) | Se importan las dos (Inferido) | [LLC L96] | Por confirmar el umbral (P-T4-04) |
| U-07 | Consultoría de un grupo consultor | Rango habitual | `fuentes/` | «Ask My Accountant», asunto abierto (R-114) | — | [LLC L93] | Explícito |
| U-08 | Transferencia a otra cuenta propia | Importe concreto | `fuentes/` | Comisión de ventas (R-115) | No está escrito. Propuesta: revisión (R-115b, Método) | [LLC L95] | Explícito; el caso contrario, Por confirmar (P-T4-36) |
| U-09 | Cargo pequeño de American Airlines | «Pequeño» | No documentado | Puede ir a servicios de viaje (R-120b) | Pasajes aéreos (R-120) | [LLC L101], [S 16:30], [S 37:23] | Explícito que Daniel juzga por el importe; el umbral, Por confirmar (P-T4-33) |
| U-10 | Abono mínimo de verificación de un cliente | «Mínimo» | No documentado | Otros gastos misceláneos (R-119) | Ventas (R-107) | [LLC L214] | Explícito; el umbral, Por confirmar |

### 3.5 Conciliación de las reglas candidatas

| RC | Regla de la sesión o de la reunión | Lo que dice el MD | Estado | Regla del modelo | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| RC-1 | Solo se procesa el CSV sin marca de procesado | Después de usarlo se renombra con «Processed -». La deduplicación se hace contra el archivo, no contra el nombre | Precisada | R-001 | [S 11:35], [LLC L115], [LLC L117] | Explícito |
| RC-2 | Solo entran las filas posteriores a la última fecha de contabilización de cada pestaña | Estrictamente posteriores a la fila superior, y además: firma, sin la fecha de hoy y sin importes vacíos | Precisada | R-002 a R-007 | [S 12:13], [LLC L80] | Explícito |
| RC-3 | El historial repite la categoría y la subcategoría | El historial va primero dentro de una cascada (moda de J, K y L) en el texto anterior; el bloque actual añade reglas fijas por proveedor y una corrección forzada | Precisada | R-130 (N2) | [S 12:34–12:49], [LLC L72], [LLC L101], [LLC L137] | Explícito; el orden, Inferido (H-04) |
| RC-4 | Naranja para lo nuevo; amarillo para lo que Daniel quiere revisar | Naranja en toda la banda; amarillo de Daniel y amarillo confirmado; azul para un proveedor nuevo (texto anterior). Los colores dependen de la entidad | Corregida | R-201 a R-209 | [S 13:06–13:27], [LLC L82], [LLC L84–L86], [LLC L133], [DV L158–L161], [36PP L84] | Explícito |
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
| RC-15 | — | Un proveedor nuevo de suscripciones va en azul con «NEW» y entra en la lista cuando Daniel lo confirma | Nueva (texto anterior) | R-207 | [LLC L133], [LLC L159] | Explícito |
| RC-16 | Un cargo pequeño de aerolínea no es un pasaje sino un cargo de servicio: Daniel lo decide por el importe | Un cargo pequeño de la aerolínea puede ir a servicios de viaje | Coincide en parte; falta el umbral | R-120b | [S 16:30], [S 37:23], [LLC L101] | Explícito |
| RC-17 | Un gasto sin PO que no encaja con ningún gasto común se pregunta si es personal (Miki) | No aparece | No aparece | R-185 | [R 08:42–10:53] | Explícito |
| RC-18 | Un contrato con un proveedor no se llama suscripción (Miki) | No aparece | No aparece | R-186 | [R 42:50] | Explícito |
| RC-19 | Gana el nombre comercial del recibo sobre el nombre legal que trae el banco (Daniel) | La comparación agrupa el proveedor por marca matriz | Coincide en parte | R-133, R-134 | [R 19:53], [LLC L278] | Explícito |

### 3.6 Huecos y solapes

| ID | Tipo | Descripción | Efecto | Fuente | Se resuelve con |
|---|---|---|---|---|---|
| H-01 | Hueco | Una fila igual o anterior al corte que no está en el archivo se omite sin aviso | Choca con RC-12: el saldo puede no cuadrar | [LLC L78], [LLC L80] | P-T4-18; control K-05 |
| H-02 | Hueco | Duplicados legítimos: no está escrito si dos filas idénticas del mismo lote entran las dos, ni si la firma se compara dentro del lote; la descripción es opcional en la firma | Riesgo de perder un cargo legítimo o de importarlo dos veces | [LLC L80], [LLC L96] | P-T4-04 |
| H-03 | Hueco | Varios CSV pendientes de una misma cuenta | No está definido cuál se usa | [LLC L115], [S 09:49] | P-T4-13 |
| H-04 | Solape | Regla fija frente a historial: «primero el historial» en el texto anterior frente a las reglas por proveedor y la corrección forzada del bloque actual | El orden de la cascada no está escrito | [LLC L72], [LLC L101], [LLC L137] | P-T4-17 |
| H-05 | Solape | Unidad de negocio: no está escrito si «K contiene Colombia» va antes o después de las reglas por titular | Unidad distinta según el orden | [LLC L157] | JSON; P-T4-17 |
| H-06 | Solape | Una misma fila nueva podría merecer azul y amarillo a la vez | Color ambiguo | [LLC L86], [LLC L133] | JSON; P-T4-26 |
| H-07 | Hueco | La marca de revisión de N4 y N5 no tiene un estado visible propio | Lo que no tiene base no se distingue del resto de filas naranjas | [LLC L97], [LLC L137] | P-T4-05 |
| H-08 | Hueco | Moneda extranjera y sus comisiones | Sin regla | [LLC L193], [DV L8] | P-T4-06 |
| H-09 | Hueco | Gastos personales en tarjetas de la empresa | Sin regla en T4 (R-185 es una propuesta de la reunión) | [R 08:42–10:53] | P-T4-07 |
| H-10 | Hueco | Devoluciones y abonos en tarjeta | Sin regla de tipo ni de cuenta | [LLC L244], [DV L90] | P-T4-08 |
| H-11 | Hueco | Empate en el historial (sin moda única) | No está definido (R-130b) | [LLC L137] | JSON; P-T4-24 |
| H-12 | Solape | ADM en la columna O o en la P de ChK | Se podría pisar la unidad de negocio | [LLC L127], [LLC L155] | P-T4-11 |
| H-13 | Solape | «Internal» por regla frente al PO de proyecto del ERP | Las dos tareas dan valores distintos a la misma celda | [LLC L153], [LLC L258] | P-T4-10 |
| H-14 | Hueco | Qué pasa si Daniel no responde a una pregunta | La ejecución queda abierta | [LLC L86] | P-T4-16 |
| H-15 | Hueco | Columnas sin regla: en CC, Q, R, Y y Z, y quién llena después T y U; en ChK, Q y W | No se sabe quién las llena | [LLC L76], [LLC L126–L127] | P-T4-21 |
| H-16 | Hueco | Los valores de I en CC (tipo), salvo el de los pagos | El flujo de caja depende de I | [LLC L149], [LLC L498] | JSON; P-27 |
| H-17 | Hueco | Revisar el signo de cada transferencia es un control, pero no está escrito como regla | Riesgo de tomar un ingreso por un gasto (R-107b lo propone) | [LLC L194] | JSON |
| H-18 | Hueco | Fin de mes: una fila omitida por importe vacío o por ser de hoy el último día del mes puede no venir en el CSV del mes siguiente | Fila perdida sin aviso | [LLC L80], [LLC L115] | P-T4-29; control K-06 |
| H-19 | Hueco | Una segunda transferencia idéntica que llega en un lote posterior coincide con la firma de la primera y se omite sin preguntar (R-005) | Ingreso o pago perdido | [LLC L80], [LLC L96] | P-T4-04 |
| H-20 | Hueco | V–X son valores fijos: si cambia S después de importar, quedan desfasadas | Búsquedas por PO con datos viejos | [LLC L40], [LLC L76], [LLC L253] | P-T4-30 |
| H-21 | Solape | Cuatro patrones empiezan por «Intuit» (R-109, R-111, R-112, R-117) | Una fila podría caer en la regla equivocada | [LLC L94], [LLC L95], [LLC L147], [LLC L150] | Resuelto en provisional por especificidad (política 3.2); JSON |
| H-22 | Solape | Hoteles: R-125, R-126 y R-127 dan cuentas distintas para un mismo cargo | Comidas o servicios de viaje según la regla | [LLC L214], [LLC L215], [LLC L276] | Resuelto en provisional (política 3.2); P-T4-25 |
| H-23 | Solape | Transferencias a personas (R-103, R-113, R-114, R-116): solo las separa el beneficiario | Una transferencia a un beneficiario nuevo no cae en ninguna | [LLC L92], [LLC L93], [LLC L144], [LLC L151] | Resuelto: decide el beneficiario; sin beneficiario conocido, R-199. JSON |
| H-24 | Solape | Colores de otras tareas en la celda del PO (amarillo, azul y naranja) frente a los de fila de T4 | La pregunta de amarillos podría dispararse de más o de menos | [LLC L283–L286], [LLC L300] | P-T4-27 |
| H-25 | Hueco | Qué fecha cuenta para el día de corte de Apple: la de la transacción o la de contabilización | Proveedor equivocado cerca del día de corte | [LLC L99] | P-T4-39 |
| H-26 | Hueco | Importes fuera de lo habitual en nómina, contratistas y transferencias propias no tienen «si no» | La fila cae en el historial o en la regla por defecto sin aviso | [LLC L95], [LLC L143], [LLC L144] | P-T4-36 |
| H-27 | Hueco | «Travel» tiene tres salidas sin criterio, y las categorías del banco que no están en la lista no tienen salida | Subcuenta al azar o sin categoría | [LLC L137] | JSON |

## 4. Modelo de control

### 4.1 Autonomía actual por etapa

| Etapa | Qué incluye | Quién lo hace | Escalón actual | Aprobación | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Obtener | Exportar los CSV (Daniel); leer los CSV y el archivo vivo (asistente) | Daniel y asistente | Exportación manual; lectura automática | Ninguna para leer | [LLC L105], [LLC L109] | Explícito |
| Analizar | Corte, firma, cascada y coincidencias con amarillos | Asistente | Ejecución | Ninguna | [LLC L80], [LLC L86], [LLC L137] | Explícito |
| Decidir | Categoría de las filas con base; casos reservados | El asistente decide las filas con base; Daniel, los casos reservados | Ejecución con revisión posterior en lo rutinario; aprobación previa en los casos reservados | Daniel, antes de finalizar (amarillos, Apple, duplicados) y después (revisión de las naranjas) | [LLC L82], [LLC L86], [LLC L96], [LLC L99] | Explícito |
| Ejecutar | Escribir el archivo de trabajo y renombrar los CSV (asistente); copiar al archivo principal (Daniel) | Asistente y Daniel | El asistente ejecuta con revisión posterior sobre una copia; el libro maestro lo toca solo Daniel | No hay aprobación antes de escribir. La copia manual funciona como compuerta | [LLC L105], [LLC L116], [LLC L309] | Explícito; lo de la compuerta es Inferido |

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
| Copia al archivo principal | Después | A mano | [LLC L309], [S 15:06] | Explícito |

### 4.3 Matriz de riesgos y controles

«Estado» dice si el control existe hoy en T4, si existe solo en otra tarea, si es una recomendación que el asistente dejó escrita en la guía o si es una propuesta del método. Ningún control propuesto está aprobado.

| ID | Riesgo | Control | Estado | Evidencia que deja | Responsable | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| K-01 | Archivo dañado al guardar | Edición quirúrgica del XML y verificación antes de entregar | Existe | Resultado de la verificación; si queda escrito, Por confirmar | Asistente | [LLC L163], [LLC L171] | Explícito |
| K-02 | Ediciones de Daniel perdidas durante la ejecución | Guardia por fecha de modificación; rehacer, nunca forzar | Existe | Por confirmar | Asistente | [LLC L105] | Explícito |
| K-03 | Archivo abierto en Excel que guarda encima de lo escrito | En T4, ninguno escrito. Propuesta: comprobar el archivo de bloqueo y pedir a Daniel que cierre el archivo, como hacen la tarea del ERP y la del flujo de caja | Existe en otras tareas | Pregunta en el chat y respuesta de Daniel | El asistente pide; Daniel cierra | [LLC L256], [LLC L615] | Por confirmar (P-T4-14) |
| K-04 | Lote perdido por la sincronización de Drive | Deduplicar contra el archivo real y confirmar la fecha de la fila superior | Existe | Fecha de la fila superior en el resumen, Por confirmar | Asistente | [LLC L182] | Explícito |
| K-05 | Fila con fecha del corte o anterior que falta en el archivo (H-01) | Ninguno. Propuesta: identidad I-1, con las filas omitidas por R-004 listadas | Propuesta (Método) | Tabla de cuadre en el resumen | El asistente calcula; Daniel revisa | [LLC L80], [metodología](../../00-metodologia.md) | Inferido |
| K-06 | Fin de mes: filas pendientes o del último día que el CSV siguiente ya no trae (H-18) | Ninguno. Propuesta: en la primera ejecución del mes, exportar desde el último día del mes anterior y cerrar el mes con I-1 e I-3 | Propuesta (Método) | Saldo encadenado al cierre del mes | Daniel exporta; el asistente comprueba | [LLC L80], [LLC L115] | Inferido (P-T4-29) |
| K-07 | Saldo que no cuadra porque falta o sobra una línea | Importar toda línea; el flujo de caja compara su saldo calculado con H. Propuesta: identidad I-3 en cada lote | Existe en parte | Comprobación del flujo de caja igual a cero | Asistente; libro maestro | [LLC L78], [LLC L458], [LLC L467] | Explícito; I-3 es propuesta |
| K-08 | Duplicado legítimo perdido o importado dos veces | Firma; pregunta por transferencias grandes idénticas | Existe | Pregunta en el chat | El asistente pregunta; Daniel decide | [LLC L80], [LLC L96] | Explícito; el umbral y H-02, H-19, Por confirmar |
| K-09 | Dos tareas escribiendo el mismo archivo (T4, la conciliación con el ERP y la comparación con el LLM) | Cada una rehace sobre la versión nueva y nunca fuerza. No hay coordinación escrita entre ellas. Propuesta: no lanzarlas a la vez y anotar cada ejecución | Existe en parte | Ninguna | Daniel, que lanza las tres | [LLC L105], [LLC L241], [LLC L256], [LLC L292] | Explícito; la propuesta es Método |
| K-10 | Archivo de trabajo equivocado (otra copia u otra versión) | Daniel confirma el archivo en cada ejecución; regla de versiones de informes; la comparación con el LLM detectó desvíos del archivo de T4 | Existe | Confirmación en el chat | Daniel | [LLC L36], [LLC L116], [LLC L309] | Explícito |
| K-11 | Copia al archivo principal incompleta o mal pegada | Ninguno documentado; la comprobación de saldo del flujo de caja la detecta en parte. Propuesta: identidad I-4 | Por confirmar | Comprobación del flujo de caja igual a cero | Daniel | [LLC L458], [LLC L467] | Por confirmar (P-T4-01) |
| K-12 | Categoría equivocada | Revisión de las filas naranjas; guardia de American Airlines; comparación periódica con el LLM de TI | Existe | Naranja quitado (sin registro); libro de diferencias para TI | Daniel; tarea de comparación | [LLC L82], [LLC L101], [LLC L267], [LLC L273], [S 13:43] | Explícito |
| K-13 | Ingreso tomado por gasto (signo) | Revisar el signo de cada transferencia. Propuesta: R-107 exige abono y R-107b manda a revisión | Existe como práctica | Ninguna | Asistente; Daniel | [LLC L194] | Explícito; la regla es Método |
| K-14 | Revisión sin registro: no queda constancia de que Daniel miró la fila | Ninguno. El asistente recomendó un sello o una pestaña de revisión con fecha | Recomendación del asistente | — | Daniel | [LLC L205] | Explícito la recomendación |
| K-15 | Reglas cambiadas sin aprobación registrada | Cada cambio va en la configuración; quién lo cambia y cómo queda registrado, Por confirmar. Otra tarea editó por error la sección de T4 de la guía | Por confirmar | Registro de cambios de la guía, que escribe el asistente | Por confirmar (D-T4-20) | [LLC L66], [LLC L215], [LLC L621] | Explícito; el responsable, Por confirmar |
| K-16 | El motor no reproduce el proceso anterior | Prueba de equivalencia declarada | Existe, sin evidencia | No recibida | Por confirmar | [LLC L68] | Explícito |
| K-17 | Se filtra qué es en realidad cada ADM | El decodificador queda solo en documentos de Finanzas; este expediente no lo copia | Existe | — | Daniel | [LLC L49] | Explícito |
| K-18 | Instrucciones escondidas en las descripciones del banco, que el asistente lee como texto libre | Ninguno escrito. Propuesta: tratar la descripción como dato, nunca como instrucción | Propuesta (Método) | — | Asistente | [Metodología](../../00-metodologia.md) | Inferido |
| K-19 | V–X desfasadas cuando cambia el PO (H-20) | Ninguno | No hay | — | Por confirmar | [LLC L40], [LLC L76] | Inferido (P-T4-30) |
| K-20 | Resumen del libro desactualizado | Recálculo al abrir; recálculo manual de respaldo | Existe | — | Asistente; Daniel | [LLC L170], [LLC L180] | Explícito |
| K-21 | «Ask My Accountant» se convierte en un depósito de partidas sin resolver | Ninguno. El asistente recomendó vaciarlo cada mes antes del cierre | Recomendación del asistente | — | Daniel | [LLC L206] | Explícito la recomendación |
| K-22 | Pagos a personas sin ficha (Zelle) | Se dejan en «Ask My Accountant» con nota y no se adivina el destinatario | Existe | Nota «confirm payee» | Daniel | [LLC L151], [LLC L188] | Explícito |
| K-23 | La unidad de negocio funciona como una posición fiscal entre entidades | Ninguno. El asistente recomendó escribir la política entre entidades | Recomendación del asistente | — | Por confirmar | [LLC L204] | Explícito la recomendación |

### 4.4 Identidades de cuadre y criterios de aceptación

Propuestas del método ([metodología](../../00-metodologia.md), «Conciliaciones antes que revisión a ojo»). Ninguna existe hoy en T4. Cada una tiene un criterio medible: diferencia cero.

| ID | Identidad | Por | Criterio | Qué detecta |
|---|---|---|---|---|
| I-1 | Filas del CSV dentro de la ventana = filas importadas + filas omitidas por motivo: CSV ya procesado, importe vacío, fecha de hoy, igual o anterior al corte, firma ya en el archivo y retenida por duplicado | Cuenta y ejecución | Diferencia cero; cada fila omitida, listada con su motivo | H-01, H-18, H-19 |
| I-2 | Suma de importes del CSV dentro de la ventana = suma importada + suma omitida por motivo | Cuenta y ejecución | Diferencia cero | Lo mismo, en importe |
| I-3 | Encadenado del saldo de ChK: saldo al cierre del día anterior + suma de F del día = saldo al cierre del día. Se comprueba por día y no por fila, porque el orden de las filas de un mismo día ya descuadró la comprobación fila a fila [LLC L474]. El saldo de la fila superior debe ser el del banco a esa fecha | Día y lote | Diferencia cero | Línea que falta o sobra; división del préstamo que no conserva el saldo (P-T4-32) |
| I-4 | Número de filas y suma de importes por cuenta y mes iguales en el archivo de trabajo y en el archivo principal; comprobación de saldo del flujo de caja igual a cero [LLC L458], [LLC L467] | Cuenta y mes | Diferencia cero | Copia incompleta o duplicada (K-11) |

**Fidelidad y conjunto de referencia.**

- Se mide la fidelidad: el porcentaje de filas en que J, K, L, la unidad de negocio y las marcas coinciden con lo que Daniel dejó después de revisar.
- Los umbrales los fija Miki ([P-19](../../01-contexto/preguntas-abiertas.md)) y se anotan en la bitácora antes de medir.
- El conjunto de referencia tiene un periodo de desarrollo y un periodo reservado, y vive fuera del repositorio.
- Depende de P-T4-22 y de [P-03](../../01-contexto/preguntas-abiertas.md). Las reglas marcadas «Método» no cuentan para la fidelidad.

### 4.5 Fragilidad del estado guardado en colores

- **El estado de cada fila solo vive en el relleno de las celdas** [LLC L82], [LLC L84–L86], [LLC L133], [LLC L249–L253], [LLC L283–L286] — Explícito. Que no exista una columna de estado es Inferido (E-4 del levantamiento). Los estados que se codifican así:
  - pendiente de revisión;
  - alerta;
  - proveedor nuevo;
  - recibo que falta;
  - PO copiado, reemplazado, en conflicto o puesto por Daniel.
- **Varias tareas pintan las mismas celdas.** La banda naranja de T4 en CC va de A a S, e incluye H y S, que también colorean la conciliación con el ERP y la comparación con el LLM [LLC L82], [LLC L249–L253], [LLC L283–L286]. El choque ya ocurrió: la celda del PO de filas nuevas se quedó con el naranja de la banda [LLC L300] — Explícito.
- **Los índices de estilo cambian entre ejecuciones**, y los estilos se clonan cada vez [LLC L82], [LLC L181] — Explícito.
- **Pasar el libro entre Sheets y Excel lo remodela** [LLC L32] — Explícito; el efecto sobre los rellenos está Por confirmar.
- **Antecedente en 36PP.** Una comprobación no reconoció el naranja al recargar el archivo, y al reordenar se borraron las marcas [36PP L113] — Explícito.
- **El mismo color significa cosas distintas según la entidad y según la celda.** El amarillo es una alerta en Inflight y significa «revisado» en 36PP; en la celda del PO, significa conflicto [S 13:06], [LLC L84], [LLC L284], [36PP L84] — Explícito.
- **«Revisado» solo significa que la fila ya no tiene naranja.** No queda registro de quién revisó ni de cuándo [LLC L82], [LLC L205] — Explícito.
- **Si la copia al archivo principal no lleva los colores, el estado se pierde aguas abajo** — Por confirmar (D-T4-01).

### 4.6 Gobierno de las reglas

- **Cada tarea mantiene su propia sección del manual.** Cada chat edita solo la suya y la actualiza el mismo día en que aprende algo o corrige un error [LLC L5] — Explícito. En la práctica, el asistente reescribe su propio documento de reglas: el registro de cambios dice que el chat redactó la sección [LLC L215] — Explícito. Aun así, otra tarea insertó por error un bloque dentro de la sección de T4 [LLC L621] — Explícito.
- **Qué fuente manda.**
  - El MD manda sobre las notas del chat [LLC L7] — Explícito.
  - Las guías de tareas escritas por personas son la fuente de verdad de las reglas [LLC L38] — Explícito.
  - Desde el 2026-12-11, manda la configuración [LLC L66] — Explícito.
  - Dentro del MD, el bloque de estado actual manda sobre el texto anterior [LLC L72] — Explícito.
  - La jerarquía entre la guía de tareas y la configuración está Por confirmar (D-T4-11).
- **Muchas reglas nacen de un comentario de Daniel con fecha.** No hay un registro de aprobación aparte del registro de cambios [LLC L86], [LLC L99], [LLC L101] — Explícito; que falte ese registro es Inferido.
- **Tensión con el criterio 2 de IFCORE-619.** Ese criterio pide que Finanzas revise y valide las reglas como fuente de verdad, y que queden versionadas, no solo en un chat ([levantamiento](../../02-entendimiento/IFCORE-619-levantamiento.md)). Hoy los cambios los escribe el asistente y la aprobación de Daniel queda implícita. Además, no se sabe quién cambia `rules/inflight.json` ni cómo queda registrado — Inferido; Por confirmar (D-T4-20).

### 4.7 Incidentes

| Fecha | Incidente | Efecto | Corrección | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Sin fecha | Guardado completo con una librería | Archivo dañado | Edición quirúrgica del XML | [LLC L176] | Explícito |
| Sin fecha | Resumen sin recalcular | Informes desactualizados | Recálculo al abrir | [LLC L180] | Explícito |
| 2026-10-01 | Se perdió un lote. Causa más probable, según la guía: la sincronización de Drive con el archivo abierto | Faltaba una semana de movimientos | Se reimportó gracias a que los CSV son acumulados | [LLC L182], [LLC L215] | Explícito el incidente; la causa, Inferida |
| 2026-10-12 | Un ingreso se clasificó como gasto | P&L y caja distorsionados | Corregido a ventas | [LLC L194], [LLC L214] | Explícito |
| 2026-10-19 a 2026-11-02 | Regla de descartar la línea del préstamo | El saldo no cuadraba | Regla revertida | [LLC L78], [LLC L212] | Explícito |
| 2026-10-26 | Vínculos externos al libro maestro en las columnas auxiliares | Riesgo de errores de referencia | Daniel rompió los vínculos | [LLC L211], [LLC L309] | Explícito |
| Sin fecha | La comparación con el LLM encontró filas en que el archivo de T4 se apartaba del historial | Categorías equivocadas en el archivo de T4 | Daniel las revisó y se corrigieron | [LLC L309] | Explícito |
| Hacia el 2026-12-08 | Cargos de American Airlines puestos como transporte terrestre | Error de cuenta | Guardia forzada | [LLC L101] | Inferido que el error ocurrió |
| 2026-12-09 | Comida confundida con gasolina; pasaje confundido con servicios de vuelo | Correcciones manuales | Daniel corrige | [S 16:17–16:46] | Explícito |
| Sin fecha | Otra tarea insertó por error un bloque dentro de la sección de T4 de la guía | Reglas de T4 mezcladas con las de otra tarea | Se movió; regla: editar solo la propia sección | [LLC L621] | Explícito |

### 4.8 Cómo se vuelve al proceso manual

- **No hay un procedimiento escrito para apagar la skill** — Por confirmar.
- **El asistente no escribe en el libro maestro: la copia la hace Daniel** [LLC L116], [LLC L309] — Explícito. Por eso el libro maestro sigue siendo manual aunque la skill falle — Inferido.
- **Antes, Daniel hacía todo a mano:** descargaba, copiaba y pegaba, y describía cada transacción [R 30:27] — Explícito.
- **Recálculo manual de respaldo** [LLC L180] — Explícito.
- **Antes de la skill**, un chat nuevo reconstruía los scripts a partir de la sección del MD [LLC L103] — Explícito (histórico).
- **No se sabe cómo se deshace una escritura en Drive.** Se supone que con el historial de versiones de Drive o con copias fechadas, como recomienda [LLC L203] — Inferido; Por confirmar.

## 5. Auditoría de la skill

Los siete pasos son los de la [metodología](../../00-metodologia.md). Los pasos 1, 2, 5 y 7 están **pendientes**, porque la skill todavía no se ha recibido; los pasos 3, 4 y 6 están **en borrador** desde el MD.

| Paso | Qué pide | Estado | Lo que ya se sabe | Lo que falta | Fuente |
|---|---|---|---|---|---|
| 1. Congelarla | Copia intacta con su huella, herramienta y modelo, y de 3 a 5 ejecuciones reales | Pendiente | El MD llegó el 2026-12-11 y se guarda en `fuentes/` con su huella. La skill vive en la carpeta del motor (`engine/engine.py`, `engine/build_rows.py` y `rules/inflight.json`) y se invoca desde un chat nuevo | La carpeta del motor, `ds_vendors.json`, la herramienta y el plan (P-03) y las ejecuciones con sus entradas y salidas | [LLC L62], [LLC L65] |
| 2. Revisar la seguridad | Llamadas de red, accesos a archivos y operaciones ajenas a su propósito | Pendiente | Lee los CSV y el archivo de Drive, escribe el archivo, renombra los CSV y entrega archivos en el chat. La tarea hermana del ERP usa el navegador con la sesión de Daniel | Revisar el código del motor | [LLC L105], [LLC L244] |
| 3. Convertir instrucciones en reglas | Reglas con identificador y tipo | En borrador desde el MD | Tablas 3.1 a 3.4 de este documento | Contrastarlas con `rules/inflight.json` | [LLC L66] |
| 4. Hacer explícitos los supuestos | Corte, tipo de cambio, signos, duplicados, redondeo y fuente que manda | En borrador | Corte: estrictamente posterior y sin la fecha de hoy. Signos: negativo es una salida, y se revisa el signo de cada transferencia. Duplicados: por la firma. La fuente que manda es la configuración, y dentro del MD el bloque actual. El tipo de cambio y el redondeo no están documentados | La zona horaria de «hoy»; la moneda extranjera | [LLC L38], [LLC L66], [LLC L72], [LLC L80], [LLC L194], [LLC L469] |
| 5. Marcar dónde se calcula cada cifra | Hoja, script o texto del modelo de lenguaje | Pendiente | El motor en Python genera las filas. Los importes se copian del CSV. La clave de mes se calcula. El resumen del chat (recuentos y filas amarillas) lo redacta el asistente: es el primer candidato a salir de código | Confirmarlo en el código | [LLC L65], [LLC L76], [LLC L87], [LLC L103] |
| 6. Listar los modos de fallo | Archivo ausente, columna renombrada, importes como texto… | En borrador | Cambios de estructura del libro, archivo abierto o modificado, sincronización de Drive, importes vacíos, categoría del banco engañosa, vínculos rotos, estilos que cambian | Cambios de formato del CSV de Chase; instrucciones escondidas en las descripciones (K-18) | [LLC L32], [LLC L80], [LLC L105], [LLC L176–L182], [LLC L211], [LLC L214] |
| 7. Ejecutarla varias veces | Misma entrada en sesiones limpias; comparar cifra a cifra | Pendiente | El MD declara equivalencia sin diferencias en CC y ChK, una prueba de reglas sobre una muestra de ChK y un libro idéntico byte a byte de principio a fin | La evidencia de esa prueba. Mientras no se resuelva P-03, se usan datos sintéticos | [LLC L68] |

## 6. Registro de supuestos

| ID | Supuesto | Efecto si es falso | Fiabilidad | Quién lo propuso | Aprobación |
|---|---|---|---|---|---|
| S-01 | `rules/inflight.json` recoge las mismas reglas que el texto de la guía. La prueba de equivalencia compara la salida de la skill con la salida anterior a la skill, no el JSON con el texto [LLC L68]; por eso esto es un supuesto | Este modelo deja de servir como borrador | Media | Natalia (modelado) | Pendiente |
| S-02 | Las pestañas CC y ChK del libro maestro tienen las mismas columnas que las del archivo de trabajo, que es una copia del maestro [LLC L116], [LLC L309] | Las dependencias de la sección 8 de 1-entendimiento no se cumplen | Media | Natalia | Pendiente |
| S-03 | Daniel copia valores, no fórmulas, y solo las filas nuevas | Duplicados o datos perdidos en el libro maestro | Baja | Natalia | Pendiente |
| S-04 | «Hoy» se mide en la hora de Miami [R 14:06–15:11] | Filas de un día no cerrado | Baja | Natalia | Pendiente |
| S-05 | La fecha de contabilización de un movimiento no cambia entre exportaciones [LLC L80] | Duplicados o huecos | Media | Natalia | Pendiente |
| S-06 | Los cargos en otra moneda llegan en dólares en el CSV | Importes mal interpretados | Baja | Natalia | Pendiente |
| S-07 | Una fila sin color está revisada [LLC L82] | Se dan por revisadas filas que no lo están | Media | Natalia | Pendiente |
| S-08 | El orden de la cascada es: reglas fijas, historial, palabras clave, categoría del banco y revisión | Cambian las categorías | Media | Natalia (revisión AS-1, punto 5) | Pendiente de Daniel |
| S-09 | Si hay varios CSV de una cuenta, el motor usa el más reciente | Filas omitidas | Baja | Natalia | Pendiente |
| S-10 | La protección por fecha de modificación basta para un archivo abierto en Excel | Se pierden ediciones, como en el incidente del 2026-10-01 | Baja | Natalia | Pendiente |
| S-11 | «Grande» se refiere a transferencias de la cuenta corriente: la regla está en la lista de cuenta corriente salvo indicación [LLC L89], [LLC L96] | Preguntas de más o de menos | Alta | Natalia | Pendiente |
| S-12 | Los colores no se usan en el libro maestro | Se pierde el estado aguas abajo | Baja | Natalia | Pendiente |
| S-13 | El archivo principal al que Daniel copia es el libro maestro v9 [LLC L32], [LLC L309], [S 15:06] | Las dependencias de la sección 8 de 1-entendimiento apuntan a otro libro | Media | Natalia | Pendiente |
| S-14 | El motor de T4 aplica también los criterios fijados en la comparación con el LLM de TI: hoteles, visados, ventas como texto literal y marca matriz [LLC L274–L280] | R-107, R-127, R-128 y R-133 no describen lo que hace hoy el motor | Media | Natalia | Pendiente |

## 7. Preguntas para Daniel

Catálogo completo, con el detalle de cada pregunta. El orden para enviarlas está en las tandas de la sección 8.

1. **P-T4-01.** ¿Cómo y cuándo copias los datos al archivo principal? ¿Es el libro maestro v9? (D-T4-01; global: P-38)
   - ¿Copias valores, solo las filas nuevas o las pestañas completas?
   - ¿Incluyes los colores y las columnas auxiliares?
   - ¿Compruebas algo después de copiar?
2. **P-T4-02.** ¿Puedes compartir por un canal privado lo siguiente? (revisión AS-1, punto 2; global: P-34)
   - la carpeta del motor de categorización: `engine/` y `rules/inflight.json`;
   - `ds_vendors.json`;
   - la guía de categorización de Inflight y la radiografía del libro;
   - la evidencia de la prueba de equivalencia;
   - las cabeceras de los dos CSV y de las pestañas CC y ChK, en el archivo de trabajo y en el libro maestro.
3. **P-T4-03.** Si la guía de tareas y el JSON no coinciden, ¿cuál manda? ¿Quién cambia el JSON y cómo queda registrado el cambio? (D-T4-11, D-T4-20)
4. **P-T4-04.** Si hay dos cargos idénticos y legítimos el mismo día, ¿se importan los dos? ¿Y si la segunda transferencia idéntica llega en un lote posterior? ¿Desde qué importe se considera «grande» una transferencia? (D-T4-02, H-19)
5. **P-T4-05.** Cuando una fila no tiene base, ¿cómo la ves en el archivo? ¿Te serviría una marca o una columna «para revisión»? (D-T4-03)
6. **P-T4-06.** ¿Cómo llegan los cargos en otra moneda y sus comisiones, y cómo se categorizan? (D-T4-04)
7. **P-T4-07.** ¿Cómo se marca hoy un gasto personal pagado con una tarjeta de la empresa? En la reunión de arranque, Miki pidió que se pregunte y se marque [R 08:42–10:53]. (D-T4-05, R-185)
8. **P-T4-08.** ¿Qué cuenta y qué tipo llevan las devoluciones y los abonos en la tarjeta? (D-T4-06)
9. **P-T4-09.** ¿De qué color marcas lo que no tiene recibo: rosa o morado? ¿Qué significa el morado claro? (D-T4-07)
10. **P-T4-10.** Cuando el ERP muestra un PO de proyecto en una fila marcada como «Internal», ¿cuál manda y quién lo cambia? (D-T4-08)
11. **P-T4-11.** En la cuenta corriente, ¿el PO ADM va en la columna O o en la P? (D-T4-09)
12. **P-T4-12.** Resuelta por la guía: las columnas auxiliares son valores, sin fórmulas [LLC L72], [LLC L76]. Ya no se pregunta. (D-T4-10)
13. **P-T4-13.** ¿Cada cuánto ejecutas la tarea? ¿Cuántos CSV dejas en cada ejecución? Si hay varios de una misma cuenta, ¿cuál se usa? (D-T4-12, D-T4-13)
14. **P-T4-14.** ¿Tienes el archivo abierto en Excel mientras corre la tarea? ¿El asistente comprueba si está abierto? (D-T4-16)
15. **P-T4-15.** ¿Qué significa el magenta? ¿Qué cuenta como «revisado»? ¿Te serviría un registro de revisión? (D-T4-17, [LLC L205])
16. **P-T4-16.** ¿Qué pasa si no respondes a una pregunta durante la ejecución? (D-T4-18)
17. **P-T4-17.** Si el historial dice una cosa y una regla fija dice otra, ¿cuál gana? ¿Y en la unidad de negocio? (D-T4-15, H-05)
18. **P-T4-18.** Una fila con fecha igual o anterior al corte que no está en el archivo, ¿debe importarse? (D-T4-14, H-01)
19. **P-T4-19.** ¿Para qué más usas el saldo de la cuenta corriente? (D-T4-19)
20. **P-T4-20.** Los cargos de nómina, ¿los desglosa hoy la regla o los desglosas tú? ¿Cómo va la API del proveedor? (D-T4-21)
21. **P-T4-21.** ¿Quién llena las columnas Q, R, Y y Z de CC y las Q y W de ChK, y con qué? ¿Quién llena después T y U de CC? ¿Qué pasa con una tarjeta que no está en la tabla de titulares? (D-T4-22, HD-05, HD-08)
22. **P-T4-22.** Para la validación, ¿puedes traer un lote real con estos cinco casos? Se recorre fuera del repositorio. (revisión AS-1, punto 5)
    - un comercio con historial;
    - un comercio nuevo;
    - un cargo de Apple;
    - la cuota del préstamo de Intuit;
    - un caso excepcional, como otra moneda o una devolución.
23. **P-T4-23.** La suscripción contable y la telefonía, ¿se pagan con tarjeta o desde la cuenta corriente? (D-T4-26, R-117, R-118)
24. **P-T4-24.** ¿El historial que usa el asistente incluye filas naranjas sin revisar? ¿Con cuántas filas basta? ¿Qué pasa si hay empate? (R-130, H-11)
25. **P-T4-25.** Hoteles: ¿vale la regla por categoría del banco, comida a comidas y alojamiento a servicios de viaje, o mandan las excepciones por proveedor? (D-T4-23, H-22)
26. **P-T4-26.** ¿Sigue en uso el azul de proveedor nuevo ahora que la banda naranja es completa? (D-T4-24, R-207)
27. **P-T4-27.** Un amarillo, azul o naranja que está solo en la celda del PO, ¿cuenta para la pregunta de amarillos? (D-T4-25, R-205)
28. **P-T4-28.** Un cargo del titular A en una cuenta que no es de TI ni de suscripciones, ¿va siempre a USA? (R-178)
29. **P-T4-29.** ¿Qué rango de fechas eliges al exportar? ¿Qué pasa con un cargo pendiente o del día de hoy el último día del mes? ¿Con qué hora cuenta «hoy»? (D-T4-27, H-18, HD-10)
30. **P-T4-30.** Cuando cambia el PO de una fila después de importarla, ¿quién actualiza V–X? (D-T4-28, H-20)
31. **P-T4-31.** ¿La tarea de categorización produce un correo para TI? ¿Sigue activa la comparación con el LLM y, si no coinciden, cuál de los dos archivos manda? (D-T4-29)
32. **P-T4-32.** Cuando divides la línea del préstamo en tres, ¿las tres líneas conservan el saldo de la columna H? (R-109, I-3)
33. **P-T4-33.** ¿Desde qué importe tratas un cargo de aerolínea como pasaje y no como cargo de servicio? (D-T4-31, R-120b)
34. **P-T4-34.** ¿Qué cuenta o marca usas para que un contrato con un proveedor no se confunda con una suscripción? (D-T4-30, R-186)
35. **P-T4-35.** En la columna L, ¿quieres el nombre comercial del recibo o el que trae el banco? ¿Se agrupa siempre por marca matriz? (D-T4-30, R-133, R-134)
36. **P-T4-36.** Si un cargo de nómina, de un contratista o una transferencia propia llega por un importe fuera de lo habitual, ¿qué hace hoy el asistente? (H-26)
37. **P-T4-37.** ¿Cómo distingue el asistente un Zelle a una persona de uno a un negocio? (R-113)
38. **P-T4-38.** ¿Qué hace el asistente si la verificación del archivo falla? (C-09)
39. **P-T4-39.** En los cargos de Apple, ¿el día de corte se mira en la fecha de la transacción o en la de contabilización? (R-122, H-25)

## 8. Cuaderno de validación

**Cómo se usa:**

1. Se recorren los casos con Daniel. En cada uno, Daniel dice qué haría él y por qué; se anota si coincide, si corrige el modelo o si el caso es ambiguo ([metodología](../../00-metodologia.md)).
2. Los casos son sintéticos e ilustran la regla. Las pruebas con datos reales se hacen fuera del repositorio, y aquí solo se anota el resultado (P-T4-22).
3. El resultado va al registro de validación de [1-entendimiento.md](1-entendimiento.md) (sección 12) y a la bitácora, con fecha y quién validó.
4. Las preguntas se envían por tandas cortas, en el orden de abajo. Cada respuesta se anota con su id.

### 8.1 Casos sintéticos

Sin cifras: «importe habitual» y «fuera de lo habitual» se refieren al umbral de cada regla, que está en `fuentes/`.

| ID | Caso sintético | Reglas o caminos | Qué da el modelo | Qué confirma Daniel |
|---|---|---|---|---|
| V-01 | Dos cargos de American Airlines: uno con importe de pasaje que el historial ponía como transporte terrestre, y otro pequeño sin vuelo que le corresponda | R-120, R-120b, R-130 | El primero va a pasajes aéreos por encima del historial; el segundo, a servicios de viaje | El orden regla fija frente a historial y desde qué importe es «pequeño» (P-T4-17, P-T4-33) |
| V-02 | Un comercio nuevo que el banco clasifica como «Travel» y otro con una categoría del banco que no está en la lista | R-153, R-157, R-199 | El primero va a viajes, sin criterio para la subcuenta; el segundo queda sin categoría, con el naranja de toda fila nueva | Cómo elige la subcuenta de viajes y cómo ve hoy una fila sin base (P-T4-05) |
| V-03 | Tres cargos de Apple: uno con un importe de la tabla, el importe compartido cobrado el día de corte y al día siguiente, y un importe nunca visto | R-121, R-122, R-123 | Proveedor de la tabla; proveedor de fotos y proveedor de almacenamiento según el día; pregunta y amarillo | Qué fecha cuenta para el día de corte (P-T4-39) |
| V-04 | La cuota mensual del préstamo con su importe habitual y, otro mes, con un importe fuera de lo habitual | R-109, R-109b, I-3 | Préstamo con nota de división; en el segundo caso, además, aviso | Si las tres líneas divididas conservan el saldo (P-T4-32) |
| V-05 | Dos abonos internacionales iguales del mismo cliente en el mismo CSV; el mismo par cuando el primero ya se importó en el lote anterior; dos cafés idénticos el mismo día | R-005, R-006, R-007 | Pregunta por el segundo abono; en el lote posterior, lo omite sin preguntar; los cafés, sin regla escrita | Si quiere ver el segundo abono y qué pasa con los cafés (P-T4-04) |
| V-06 | Un cargo pendiente el último día del mes que el CSV del mes siguiente ya no trae, y una fila con la fecha del corte que el banco publica después | R-002, R-004, C-15, I-1 | Las dos se pierden sin aviso | Cómo exporta a fin de mes y si esas filas deben entrar (P-T4-29, P-T4-18) |
| V-07 | Cargo de nómina con el importe habitual del grupo A; otro fuera de lo habitual; la comisión de la plataforma | R-101, R-101b, R-102 | Impuestos de nómina del grupo A; revisión (propuesta); servicios profesionales con doble espacio | Si la regla desglosa hoy o lo hace él, y qué pasa con el importe raro (P-T4-20, P-T4-36) |
| V-08 | Un abono de cliente por transferencia; el mismo texto con signo de cargo; un abono mínimo de verificación de un cliente nuevo | R-107, R-107b, R-119 | Ventas con «confirm source»; revisión (propuesta); otros gastos misceláneos | Si el signo se comprueba así y desde qué importe es «mínimo» |
| V-09 | Un Zelle a una persona sin ficha y un Zelle a un restaurante | R-113, R-199 | El primero va a «Ask My Accountant» con nota; el segundo no tiene regla clara | Cómo se distingue una persona de un negocio (P-T4-37) |
| V-10 | Cargo nuevo de un proveedor con una fila amarilla; otro de un proveedor de la lista de supresión; un proveedor nuevo de suscripciones que también tiene un amarillo en la celda del PO | R-205, R-208, R-207, H-06, H-24 | Pregunta y amarillo si confirma; naranja sin preguntar; color ambiguo | Si sigue el azul y qué amarillos cuentan (P-T4-26, P-T4-27) |
| V-11 | Una fila con ADM puesta por Daniel que baja de posición, en CC y en ChK | R-160, R-201 | Se conserva; en ChK no se sabe la columna | En qué columna va el ADM en ChK (P-T4-11) |
| V-12 | Daniel edita el archivo durante la ejecución; otro día, lo tiene abierto en Excel; otro día, la fila superior tiene una fecha anterior a la esperada | C-10, C-11, C-12 | Rehacer; sin control escrito; recuperar el lote con el CSV acumulado | Si el asistente comprueba hoy el archivo abierto (P-T4-14) |
| V-13 | Un hotel en el exterior cobrado en otra moneda, con un consumo de restaurante aparte; una devolución en la tarjeta | R-127, R-127b, R-126, H-08, H-10 | Alojamiento a servicios de viaje, restaurante a comidas; moneda y devolución sin regla | Cómo trata la moneda, la devolución y los hoteles (P-T4-06, P-T4-08, P-T4-25) |
| V-14 | Un cargo con una tarjeta que no está en la tabla de titulares; un CSV en el que el banco renombró una columna | R-169, R-179, R-099 | Sin titular, marcas ni unidad; el CSV no se lee | Qué hace hoy el asistente en esos casos (P-T4-21) |
| V-15 | Después de copiar al archivo principal, se comprueba una fila del P&L y que la comprobación de saldo del flujo de caja dé cero | K-11, I-4 | No hay comprobación escrita; la del flujo de caja detecta parte de los errores | Cómo copia y qué comprueba después (P-T4-01) |

### 8.2 Tandas de preguntas

Ordenadas de mayor a menor impacto. Cada tanda cabe en un mensaje corto.

**Tanda 1 — Lo que define el proceso y sus datos**
- P-T4-01: ¿Cómo y cuándo copias al archivo principal, y qué compruebas después?
- P-T4-02: ¿Puedes compartir el motor, `rules/inflight.json`, `ds_vendors.json`, la guía, la radiografía y la prueba de equivalencia?
- P-T4-03: Si la guía y el JSON no coinciden, ¿cuál manda, y quién cambia el JSON?
- P-T4-22: ¿Podemos recorrer un lote real con cinco casos, fuera del repositorio?

**Tanda 2 — Filas que no deben perderse**
- P-T4-29: ¿Qué rango exportas y qué pasa a fin de mes?
- P-T4-18: ¿Una fila con fecha del corte que falta debe entrar?
- P-T4-04: ¿Dos cargos idénticos entran los dos? ¿Qué es «grande»?
- P-T4-32: ¿El préstamo dividido conserva el saldo?
- P-T4-14: ¿El archivo está abierto mientras corre la tarea?

**Tanda 3 — Orden de las reglas**
- P-T4-17: ¿Gana la regla fija o el historial?
- P-T4-24: ¿El historial incluye filas sin revisar? ¿Qué pasa con un empate?
- P-T4-25: ¿Hoteles por categoría del banco o por proveedor?
- P-T4-23: ¿La suscripción contable y la telefonía se pagan con tarjeta o con la cuenta corriente?
- P-T4-36: ¿Qué pasa con un importe fuera de lo habitual en nómina o contratistas?

**Tanda 4 — Colores y marcas**
- P-T4-05: ¿Cómo ves una fila sin base?
- P-T4-26: ¿Sigue el azul de proveedor nuevo?
- P-T4-27: ¿Un color solo en la celda del PO dispara la pregunta de amarillos?
- P-T4-11: ¿El ADM de la cuenta corriente va en O o en P?
- P-T4-10: ¿Manda «Internal» o el PO del ERP?
- P-T4-30: ¿Quién actualiza V–X cuando cambia el PO?

**Tanda 5 — Casos especiales**
- P-T4-33: ¿Desde qué importe un cargo de aerolínea es un pasaje?
- P-T4-06: ¿Cómo se tratan los cargos en otra moneda?
- P-T4-08: ¿Cómo se tratan las devoluciones en la tarjeta?
- P-T4-07: ¿Cómo se marca hoy un gasto personal?
- P-T4-37: ¿Cómo se distingue un Zelle a una persona de uno a un negocio?
- P-T4-39: En Apple, ¿qué fecha cuenta para el día de corte?

**Tanda 6 — Nombres, catálogo y otras salidas**
- P-T4-34: ¿Cómo se distingue un contrato de una suscripción?
- P-T4-35: ¿Nombre comercial o nombre del banco en L?
- P-T4-31: ¿Hay un correo para TI? ¿Sigue la comparación con el LLM?
- P-T4-20: ¿La nómina la desglosa la regla o tú?
- P-T4-21: ¿Quién llena las columnas sin regla y qué pasa con una tarjeta nueva?
- P-T4-28: ¿El titular A va siempre a USA fuera de TI y suscripciones?

**Tanda 7 — Ritmo y registro**
- P-T4-13: ¿Cada cuánto ejecutas y cuántos CSV dejas?
- P-T4-38: ¿Qué hace el asistente si falla la verificación?
- P-T4-16: ¿Qué pasa si no respondes a una pregunta?
- P-T4-15: ¿Qué es el magenta y qué cuenta como «revisado»?
- P-T4-09: ¿Rosa o morado para lo que no tiene recibo?
- P-T4-19: ¿Para qué más usas el saldo de la cuenta corriente?

P-T4-12 ya no se pregunta: la guía la resuelve.
