---
tipo: modelo
estado: borrador
fecha: 2026-12-29
tarea: T17
vigencia: vigente
---

# T17 — Categorías al día en QuickBooks: modelo del proceso actual

**Estado:** borrador — modelo del proceso actual, sin validar · **Creado:** 2026-12-23 · **Integraciones, trazabilidad y línea base:** 2026-12-29

Propuesta de los cuatro modelos del **proceso actual** para la fase 2 de la [metodología](../../00-metodologia.md): el reporte de los lunes con las transacciones sin categorizar en QuickBooks, por compañía, tal como lo hizo el Project Manager el 2026-12-21. No es un diseño ni propone una solución. Se apoya en el [entendimiento](1-entendimiento.md), que el Project Manager todavía no ha validado: hasta entonces todo es provisional. Las fuentes y las etiquetas se leen igual que allí.

**Alcance (Natalia, 2026-12-29):** este proceso es solo el reporte, de lectura. El lote semanal que proponía el expediente queda para después y se conserva en la sección 3 del entendimiento. Falta que el Gerente defina qué se cuenta (G-2.1).

## 1. Modelo de proceso

El paso a paso, con su carril y sus fuentes, está en la sección 1.1 del [entendimiento](1-entendimiento.md). Aquí va el nivel analítico: las repeticiones por compañía y por cuenta, y las decisiones que remiten a las tablas de la sección 3.

- **Disparador:** el pedido del Gerente, cada lunes [V 23:43]. — Explícito
- **Responsable:** el Project Manager. — Explícito
- **Duración:** sin medir. La demostración del 21 iba comentada (supuesto AS-1).

| Etapa | Pasos | Qué se hace | Quién | Con qué | Fuente |
|---|---|---|---|---|---|
| A · Acceso | 1 | Entrar con una sola cuenta de usuario que ve las seis compañías | Project Manager | QuickBooks Online | [V 03:46]; mensaje del 2026-12-22 |
| B · Recorrido | 2 a 5 | Por cada compañía: elegirla y leer sus avisos de conexión. Por cada cuenta: contar lo pendiente y anotarlo | Project Manager | QuickBooks Online; Excel del reporte | [V 08:40] a [V 22:00]; [H 6] a [H 21] |
| C · Categoría | 6a a 7 | Buscar la categoría de cada pendiente en la fuente de su compañía y anotarla | Project Manager | Módulo de gastos, Excel 36PP o memoria; Excel del reporte | [V 05:35] a [V 08:39] y [V ≈14:00] a [V 22:45]; [H 2] a [H 6], [H 9], [H 10], [H 12], [H 17], [H 21], [H 22] |
| D · Cierre | 8 | Pasar a la compañía siguiente y, al final, guardar el libro, cerrar la sesión y entregarlo | Project Manager; lo recibe el Gerente | Excel del reporte | [V 12:56] a [V 23:46]; [H 11], [H 13], [H 14], [H 16], [H 18], [H 20], [H 22] |

**Fuera del recorrido** — Explícito:
- Categorizar y publicar en QuickBooks es del contador externo, con una cadencia que no se conoce [V 07:21], [V 11:06].
- Reconectar un banco es del Gerente, que tiene la cuenta maestra del banco [V 20:02].

```mermaid
flowchart TB
    subgraph gerente ["Gerente"]
        pedido(["Pide el reporte, cada lunes"])
        recibe(["Recibe el Excel"])
    end
    subgraph projectManager ["Project Manager"]
        entrar["Entrar con su cuenta de usuario"]
        porCompania["Por cada compañía: elegirla"]
        avisoDecision{"¿Hay aviso de conexión? Tabla A"}
        porCuenta["Por cada cuenta: leer Pending"]
        pendientesDecision{"¿Hay pendientes? Tabla B"}
        fuenteDecision{"¿De dónde sale la categoría? Tabla C"}
        senales["Revisar las señales, tabla D"]
        cuentasDecision{"¿Quedan cuentas?"}
        companiasDecision{"¿Quedan compañías?"}
        guardar["Guardar en Descargas y enviar"]
    end
    subgraph fuentes ["Fuentes de la categoría"]
        modulo["Módulo de gastos"]
        excel36["Excel 36PP"]
        memoria["Memoria del Project Manager"]
    end
    subgraph reporte ["Excel del reporte"]
        nota["Nota para que el Gerente reconecte"]
        fila["Fila con cuenta, mes y recuento"]
        categoria["Nota con comercio y categoría"]
    end
    pedido --> entrar
    entrar --> porCompania
    porCompania --> avisoDecision
    avisoDecision -->|"Sí"| nota
    avisoDecision -->|"No"| porCuenta
    nota --> porCuenta
    porCuenta --> pendientesDecision
    pendientesDecision -->|"Sí"| fila
    pendientesDecision -->|"No: «clear», a veces"| cuentasDecision
    fila --> fuenteDecision
    fuenteDecision -->|"La principal"| modulo
    fuenteDecision -->|"Propiedades"| excel36
    fuenteDecision -->|"Grupo Somos"| memoria
    modulo --> senales
    excel36 --> senales
    memoria --> categoria
    senales --> categoria
    categoria --> cuentasDecision
    cuentasDecision -->|"Sí"| porCuenta
    cuentasDecision -->|"No"| companiasDecision
    companiasDecision -->|"Sí"| porCompania
    companiasDecision -->|"No"| guardar
    guardar --> recibe
```

**Esperas y excepciones**
- Una cuenta con aviso deja el recuento incompleto hasta que el Gerente la reconecte [V ≈16:00], [V 20:02]. — Explícito. No se vio plazo ni seguimiento de esa reconexión. — Inferido
- QuickBooks puede traer una categoría sugerida o una coincidencia en Match. El Project Manager anota la de su fuente [H 4], [H 12], [H 17]. — Explícito (pantalla)
- La tarjeta de la pendiente puede no estar en el módulo: se deja una nota [V 08:39], [H 9]. — Explícito
- La categoría del módulo puede ser genérica: se corrige en el módulo antes de anotarla [V 12:56], [H 10]. — Explícito
- La fila del Excel 36PP puede estar marcada para revisión: se anotó igual [H 17]. — Explícito (pantalla)
- El libro del reporte se abre en blanco al empezar y no se guarda hasta el final [V 08:40], [V 23:46], [H 8]. — Explícito

## 2. Modelo de datos

Solo nombres de archivos, pestañas, columnas, compañías y tipos de cuenta. Ningún valor.

### 2.1 Fuentes

| Fuente | Qué da al reporte | Responsable | Frecuencia | Formato | Cómo se obtiene hoy | Validaciones que ya existen | Sensibilidad |
|---|---|---|---|---|---|---|---|
| QuickBooks Online, Bank transactions de cada compañía | Cuentas, pendientes por cuenta y mes, avisos de conexión y sugerencias de categoría | Contador externo, lo que categoriza; Gerente, las conexiones del banco | Descarga del banco cada noche, según la documentación del proveedor; se lee los lunes | Pantalla | El Project Manager entra con su sesión y mira cuenta por cuenta [V 08:40] | Ninguna. El recuento de la lista coincide con Pending, salvo en las cuentas con aviso [H 6], [H 7] | Alta: movimientos del banco |
| Módulo de gastos, organización Inflight LLC | Categoría con código de los gastos de la principal | Equipo de TI, la plataforma. La categoría la propone el agente del módulo y la confirma una persona [H 3] | Continua: los cargos llegan por Plaid | Pantalla en Finance / Inbox; tiene exportación CSV [H 21] | Búsqueda por una palabra del comercio [H 3] | El módulo empareja recibo y cargo («Matched»). No se ve una marca de categoría revisada [H 9]. — Por confirmar (P-05) | Alta |
| Excel 36PP, «36PP FINANCIAL REPORT – Final V.4» | Categoría, en texto, de las cuatro de propiedades | Project Manager con su asistente | Cada mes [36PP L76] | .xlsx; pestaña de transacciones bancarias, una tabla con filtros | Se abre en el equipo; si está en Drive, por confirmar | Notas «REVIEW» y filas en naranja [H 17] | Alta |
| Excel de Grupo Somos | Categoría de Grupo Somos | Project Manager | Por confirmar | Por confirmar | No se abrió el 21 [V 21:58] | Por confirmar | Alta |
| Memoria del Project Manager | Categoría de Grupo Somos, el 21 | Project Manager | — | — | De memoria [V 20:02] | Ninguna | — |
| Libro de categorización de la principal | Categoría de la principal cuando el módulo no basta | Project Manager con su asistente | Más o menos cada semana [LLC L118] | .xlsx | No se abrió el 21 para este reporte; el 18 se pidió partir de él [01:10:59] | Colores por estado [LLC L82–L86] | Alta |
| Excel del reporte (salida) | El reporte | Project Manager | Cada lunes | .xlsx: libro nuevo, una hoja | Se escribe a mano durante el recorrido [V 08:40] | Ninguna: sin total ni fecha de corte [H 22] | Media: recuentos, comercios y categorías, sin importes |

### 2.2 Compañías

| Compañía en QuickBooks | En el reporte | En el módulo de gastos | Fuente de la categoría hoy | Cuentas en Bank transactions | Rótulos de la pantalla |
|---|---|---|---|---|---|
| Inflight Solutions LLC | Inflight | Inflight LLC | Módulo de gastos | Una corriente y al menos nueve tarjetas [H 2], [H 6], [H 8] | Edición de Estados Unidos: Categorize, vendor |
| 36Land Consulting LLC | 36Land | No está | Excel 36PP | Una conectada, de efectivo [H 12] | Otra edición: Categorise, supplier [H 12] |
| IFS International Properties Inc | IFS | No está | Excel 36PP | Efectivo y dos tarjetas [H 15] | Otra edición — Inferido |
| Palduro Group LLC | Palduro | No está | Excel 36PP | Una, de efectivo [H 17] | Otra edición — Inferido |
| Raskin WW LLC | Raskin, con una letra de más | No está | Excel 36PP, según la guía [36PP L16, L70] | Una, de efectivo [H 19] | Otra edición — Inferido |
| Grupo Somos LLC; en QuickBooks, con coma | Grupo Somos | Grupo Somos LLC, sin gastos [H 21] | Su Excel; el 21, la memoria | Corriente y tarjeta [H 21] | Edición de Estados Unidos |

- El módulo tiene además Inflight SAS, que no es ninguna de las seis [H 21], y el Project Manager habló de siete compañías [V 1:33:16]. — Por confirmar (P-52)
- La principal sale dos veces en el selector: anclada arriba y en la lista [H 11]. — Explícito (pantalla)
- Ninguna de las cuatro de propiedades está en el módulo [H 21]. — Explícito (pantalla)

### 2.3 Entidades y campos

**Cuenta**, en la lista de Bank transactions [H 2], [H 6], [H 7], [H 15] — Explícito (pantalla)

| Campo | Qué es | Uso hoy |
|---|---|---|
| Nombre | Tipo, últimos dígitos y titular; el formato cambia entre compañías y frente al módulo | Identificar la cuenta; en el reporte solo van el tipo y los últimos dígitos |
| Recuento de transacciones | Lo que la lista dice que tiene cada cuenta | Da el recuento sin abrir la cuenta, salvo si tiene aviso |
| Última actualización | Hace cuánto se descargó; con aviso, una fecha en rojo | La fecha de la nota de desconexión |
| Marca en el carrusel | Verde sin pendientes, oscura con el número, triángulo con aviso. El verde puede convivir con el aviso | Sola no es fiable |
| Pestaña Pending | Pendientes de la cuenta abierta, agrupados por mes | El recuento y el mes |

**Aviso de conexión** [H 2], [H 12], [H 15], [H 19], [H 21] — Explícito (pantalla); el significado de cada código, Explícito (documentación del proveedor)

| Campo | Qué se vio |
|---|---|
| Código | 324: QuickBooks ya no encuentra la cuenta en el banco y se arregla entrando con la clave del banco. 105: problema temporal de conexión, sin acción pedida |
| Cuentas afectadas | Una o varias por compañía; el aviso las enumera |
| Fecha de la última descarga | En rojo, junto a cada cuenta afectada |
| Acciones que ofrece | «disconnect» y «fix now» con el 324; ninguna con el 105 |

**Transacción pendiente** [H 2], [H 4], [H 7], [H 12], [H 17], [H 21] — Explícito (pantalla)

| Campo | Uso hoy |
|---|---|
| Fecha | El mes del reporte; buscarla en la fuente |
| Descripción bancaria | Buscar el comercio; no siempre es el nombre comercial |
| Cuenta | La fila del reporte |
| Proveedor y categoría | En blanco. A veces QuickBooks sugiere una categoría por la descripción |
| Match | Coincidencia con algo ya registrado; en el ejemplo no había |
| Adjuntos | Vacíos: en QuickBooks no hay recibo |

**Gasto del módulo** [H 3], [H 7], [H 9], [H 10], [H 21], [H 22] — Explícito (pantalla)

| Campo | Uso hoy |
|---|---|
| Organization | Elegir la compañía: Inflight LLC es Inflight Solutions LLC en QuickBooks |
| DATE | Encontrar el gasto; puede diferir un día de QuickBooks |
| ACCOUNT | Tarjeta y titular; puede no ser la tarjeta de QuickBooks |
| CATEGORY | Código y nombre de la cuenta: la categoría que se anota |
| PO | Contexto; sin PO, el gasto va a gastos generales |
| BANK y STATUS | «Matched» quiere decir recibo y cargo cruzados, no categoría revisada |

**Fila del Excel 36PP** [H 17] — Explícito (pantalla)

- Columnas: Account, Details, Transaction Date, Posting Date, Month, Year, Description, Amount, Debit, Type2, Category, Acc PIC, Vendor, Note, NOTE2 y MonthKey.
- Category es texto, sin código de cuenta. Acc PIC dice a qué compañía se imputa el movimiento y puede valer para todas las propiedades.
- Marcas: «REVIEW» en las notas y filas en naranja. Hay filas sin categoría.

**Excel del reporte** [H 8], [H 10], [H 19], [H 22] — Explícito (pantalla)

| Columna o zona | Contenido |
|---|---|
| Filas 1 a 3 y columna A | Vacías: sin título, fecha de corte ni encabezados |
| B | El nombre corto de la compañía y, debajo, cada cuenta por su tipo y sus últimos dígitos. La nota de desconexión, en amarillo |
| C | El mes junto a la compañía; el recuento o «clear» junto a cada cuenta |
| D | Una nota que empieza con «>>»: comercio y categoría, o la nota de la tarjeta en desuso |

Un bloque por compañía, en el orden del recorrido, separados por una fila vacía. No calcula el total. Las convenciones no son parejas: «clear» y «Clear», «Chk» y «ChK», el mes en blanco en IFS y Raskin, y la categoría con código, con «Categorization:» o solo con el nombre, según el bloque [H 22].

### 2.4 Claves de cruce de hoy

| Cruce | Cómo se hace hoy | Qué falla | Etiqueta |
|---|---|---|---|
| Pendiente de QuickBooks y gasto del módulo | Búsqueda por una palabra del comercio | La tarjeta puede no coincidir [H 2], [H 3]; la fecha puede cambiar en un día [H 7], [H 9] | Explícito (pantalla) |
| Pendiente y fila del Excel 36PP | Descripción bancaria, que trae la fecha, e importe igual [H 17] | El mismo comercio aparece en otras filas con otra categoría: hacen falta la cuenta, la fecha y el importe | Explícito el cruce; lo que falla, Inferido de [H 17] |
| Cuenta de QuickBooks y fila del reporte | Tipo y últimos dígitos | El nombre en QuickBooks trae titular y código; el reporte, no [H 8] | Explícito (pantalla) |
| Compañía entre sistemas | Por el nombre | Se escribe distinto en cada sistema [H 20], [H 21] | Explícito (pantalla) |
| Categoría del módulo y cuenta de QuickBooks | Por el código | Que coincidan se dijo solo para la principal [01:10:23]; el 21, el cursor quedó en otra subcuenta [H 3], [H 5] | Por confirmar |
| Categoría del Excel 36PP y cuenta de QuickBooks | No hay tabla | La categoría es texto; falta la equivalencia | Explícito que es texto; la tabla, Por confirmar |

**Huecos**
- Qué periodo cubre el reporte: todo lo pendiente o un corte. A la pregunta respondió que en general sí, sin fijarlo [V 10:54]. — Explícito
- Qué cuenta como «sin categorizar»: lo que está en Pending, que es lo que se cuenta hoy, o lo ya asentado en cuentas sin categorizar (G-2.1). — Por confirmar
- Qué cuenta como «aprobada» en el Excel 36PP. — Por confirmar

## 3. Modelo de reglas

Las reglas describen lo que se hace hoy, no lo que debería hacerse. Donde la conducta del 21 no fue pareja, la tabla lo muestra en vez de elegir. Siguen la forma de la metodología: identificador por regla, política de resolución y regla por defecto. Los ejemplos son los casos del 21, por compañía.

### Tabla A — Cuenta con aviso de conexión

**Entradas:** aviso en la cuenta (ninguno, 324 o 105) y recuento visible en Pending (cero, o uno o más). **Política:** prioridad. Las reglas no se solapan: las separan el aviso y el recuento.

| Regla | Aviso | Recuento visible | Nota en el reporte | Recuento que se anota | A quién se avisa | Ejemplo del 21 | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|---|
| R-A1 | Ninguno | Cualquiera | Ninguna | El de Pending (tabla B) | — | Palduro | [H 17] | Explícito (pantalla) |
| R-A2 | 324 o 105 | Cero | Desconectada desde la última sincronización | «clear», o nada | Gerente, para que reconecte | IFS, con «clear» en dos filas; Raskin, solo la nota | [V ≈16:00], [V 20:02]; [H 15], [H 19] | Explícito la nota y el aviso; el recuento, Explícito (pantalla) |
| R-A3 | 324 o 105 | Uno o más | La misma nota | El número visible | Gerente | Grupo Somos | [V 20:02]; [H 21], [H 22] | Explícito (pantalla) |
| Por defecto | Otro caso | — | SIN CLASIFICAR: revisión manual | — | — | — | — | Convención de la metodología |

**Fuera de la regla dicha:** en la principal, con el 324 en una tarjeta, y en 36Land, con el 324 en su única cuenta conectada, el aviso no se comentó ni se anotó [H 2], [H 10], [H 12]. 36Land y Raskin tenían la misma entrada, una sola cuenta con aviso, y el resultado fue distinto. — Explícito (pantalla). La regla de hoy no está escrita; la completa el Project Manager.

**Notas:** la nota no distingue el 324 del 105 [H 19]. En Grupo Somos se copió la de Raskin, con su fecha [H 21]. — Explícito (pantalla)

### Tabla B — Cuenta sin pendientes

**Entradas:** pendientes de la cuenta en Pending (cero, o uno o más) y compañía. **Política:** prioridad.

| Regla | Pending | Compañía | Qué se anota | Ejemplo del 21 | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| R-B1 | Uno o más | Cualquiera | Fila con la cuenta, el mes y cuántas | Las dos tarjetas de la principal; la cuenta de efectivo de 36Land y de Palduro | [V 08:40]; [H 8], [H 10], [H 12], [H 22] | Explícito |
| R-B2 | Cero | La principal | Nada: la cuenta no aparece en el reporte | Las demás cuentas de la principal | [H 8], [H 10] | Explícito (pantalla) |
| R-B3 | Cero | IFS y Grupo Somos | «clear» en la fila de la cuenta | Las dos filas de IFS; una de Grupo Somos | [H 19], [H 21], [H 22] | Explícito (pantalla) |
| Por defecto | Otro caso | — | SIN CLASIFICAR: revisión manual | — | — | Convención de la metodología |

**Solapes y huecos**
- R-B2 y R-B3 dan resultados distintos para la misma entrada en compañías distintas, y no hay criterio dicho. — Explícito (pantalla)
- En IFS los «clear» llegan con un aviso: valen menos que un cero real (tabla A). — Explícito (pantalla)
- En Grupo Somos el reporte invierte las cuentas: pone las pendientes en la corriente y «Clear» en la tarjeta, y la pantalla muestra lo contrario [H 21], [H 22]. — Explícito (pantalla). Lo aclara el Project Manager.
- El número de Pending es de la cuenta abierta, no de la compañía [H 7], [H 9]. No consta que se abrieran todas las cuentas de la principal, entre ellas la del aviso [H 8]. — Por confirmar

### Tabla C — Origen de la categoría

**Entradas:** compañía y si el módulo de gastos tiene sus gastos (sí o no). **Política:** prioridad: primero el módulo con datos; después, el Excel de la compañía. La regla dicha: sin módulo, del Excel; con módulo, del módulo [V 22:45]. — Explícito para Grupo Somos; que valga para las seis, Inferido de lo dicho sobre 36Land y Palduro [V ≈14:00], [V ≈17:00].

| Regla | Compañía | ¿Módulo con datos? | Fuente | Cómo se busca hoy | Ejemplo del 21 | Fuente de la regla | Etiqueta |
|---|---|---|---|---|---|---|---|
| R-C1 | Inflight Solutions LLC | Sí | Módulo de gastos, organización Inflight LLC | Por una palabra del comercio; se lee la categoría con su código | Comercios A y B | [V 05:35]; [H 3], [H 9] | Explícito |
| R-C2 | 36Land, IFS, Palduro y Raskin | No | Excel 36PP, columna Category | La fila por descripción bancaria, fecha e importe | Palduro: se abrió y se leyó. 36Land: no se abrió, y se anotó la categoría que sugería QuickBooks | [V ≈14:00], [V ≈18:00]; [H 12], [H 17] | Explícito; Raskin, por la guía [36PP L16, L70] |
| R-C3 | Grupo Somos LLC | No: la organización existe sin gastos | Su Excel, según lo dicho | El 21 no se abrió: la categoría se puso de memoria | Comercios E y F | [V 20:02], [V 21:58], [V 22:05]; [H 21] | Explícito lo dicho y lo hecho, que no coinciden |
| Por defecto | Compañía sin fuente escrita | — | SIN CLASIFICAR: revisión manual | — | — | — | Convención de la metodología; hoy se usa la memoria |

**Solapes y huecos**
- Para la principal, el 18 se pidió partir del Excel hasta que el módulo sea fiable [01:10:59]; el 21 se usó el módulo. — Explícito los dos; cuál manda, Por confirmar
- El Excel de Grupo Somos existe, pero no se sabe dónde está ni cómo se lee. — Por confirmar (PM-2.2)
- Las fuentes no van al ritmo del lunes: el Excel 36PP se actualiza cada mes [36PP L76]. Una pendiente puede no tener todavía fila. — Inferido

### Tabla D — Señales sobre la categoría encontrada

**Política:** recolectar: se tienen en cuenta todas las que se disparan.

| Regla | Señal | Qué se hace hoy | Ejemplo del 21 | Fuente | Etiqueta |
|---|---|---|---|---|---|
| R-D1 | La categoría del módulo es genérica | Se corrige en el módulo y se anota la corregida | Comercio B: de «Other Miscellaneous Expense» a «Office Equipment & Furniture» | [V 12:56]; [H 9], [H 10] | Explícito; qué es genérica, Por confirmar |
| R-D2 | La tarjeta de la pendiente no está en el módulo | Nota en lugar de la categoría: la tarjeta ya no se usa y la transacción es de otra | Comercio A | [V 08:39], [V 11:06]; [H 8], [H 9] | Explícito |
| R-D3 | QuickBooks sugiere una categoría distinta de la fuente | Se anota la de la fuente | Palduro | [H 17] | Explícito (pantalla) |
| R-D4 | QuickBooks sugiere la misma categoría que la fuente | Se anota esa | 36Land | [V ≈14:00]; [H 12] | Explícito (pantalla) |
| R-D5 | La fila del Excel 36PP tiene marca de revisión | Se anota igual | Palduro | [H 17] | Explícito (pantalla); qué cuenta como «aprobada», Por confirmar |
| Por defecto | Ninguna señal | Se anota la categoría de la fuente | — | — | — |

### Lo mostrado y no hecho: categorizar y publicar

Es trabajo del contador externo. El 21 se mostró con la primera pendiente y se cerró sin guardar [V 07:21]. — Explícito

| Paso en QuickBooks | Lo que se vio | Lo que se dijo | Fuente | Etiqueta |
|---|---|---|---|---|
| Abrir la pendiente y pasar a Categorize | El panel abre en Match; no había coincidencia | — | [H 4] | Explícito (pantalla) |
| Proveedor | Se eligió uno parecido; no se usó «Add new» | Si no existe, hay que crearlo, sin decir quién | [V 05:35]; [H 4], [H 5] | Explícito; no coinciden |
| Cuenta contable | Se busca por unas letras; el cursor quedó en una subcuenta distinta de la del módulo | Elegir la categoría específica | [V 07:21]; [H 5] | Explícito |
| Publicar | No se publicó | Lo hace el contador externo | [V 07:21]; [H 5] | Explícito |

## 4. Modelo de control

| Punto | Quién decide hoy | Cuándo | Qué queda como evidencia | Qué no se hace hoy |
|---|---|---|---|---|
| Qué compañías y cuentas se miran | Project Manager | Cada lunes, en el recorrido | Nada: las cuentas en cero no siempre se anotan [H 8] | Dejar constancia de lo que se miró |
| Si un aviso de conexión entra al reporte | Project Manager | Al entrar a cada compañía | La nota en amarillo, cuando la hay [H 22] | Distinguir el 324 del 105 |
| Reconectar el banco | Gerente [V 20:02] | Cuando ve la nota; sin plazo conocido | — | El Project Manager no reconecta |
| Corregir una categoría genérica | Project Manager, en el módulo [H 10] | Durante el recorrido | El cambio queda en el módulo | Llevarla a QuickBooks |
| Categoría anotada para cada pendiente | Project Manager | Durante el recorrido | La nota «>>» del reporte | Publicarla en QuickBooks |
| Categorizar y publicar en QuickBooks | Contador externo [V 07:21] | Por confirmar | El historial de QuickBooks. — Inferido | — |
| Revisar el reporte antes de enviarlo | No se vio otra revisión que la de quien lo arma. — Inferido | — | — | — |
| Entregar | Project Manager, al Gerente | Los lunes; hora y canal por confirmar (P-55) | El libro, guardado en Descargas y no en Drive [V 23:46] | Guardarlo con fecha o versión |

**Autonomía por etapa hoy**

| Etapa | Hoy |
|---|---|
| Obtener | Manual: el Project Manager lee la pantalla de cada compañía y cada cuenta |
| Analizar | Manual: cuenta las pendientes y busca la categoría |
| Decidir | Manual: qué se anota, qué categoría y si un aviso entra al reporte |
| Ejecutar | El contador externo categoriza y publica en QuickBooks; el recorrido no escribe nada ahí |

**Evidencia que queda hoy:** el Excel del reporte, sin fecha de corte ni total, en Descargas [V 23:46], [H 22]. Nada cambia en QuickBooks: al cerrar la sesión, las pendientes seguían ahí [H 22]. — Explícito (pantalla)

**Riesgos que ya se ven**
- Depende de la sesión de una persona: una cuenta de usuario entra a las seis compañías [V 03:46]. — Explícito
- Un aviso de conexión da un cero falso o un recuento incompleto, y dos de los cinco avisos no se anotaron [H 2], [H 12]. — Explícito (pantalla)
- Hay categorías que salen de memoria [V 20:02]. — Explícito
- No queda registro de qué cuentas se miraron ni a qué hora se cortó. — Inferido de [H 22]
- La corrección hecha en el módulo no se vio llegar a QuickBooks [H 10]. — Explícito (pantalla)

## 5. Supuestos

| # | Supuesto | Efecto si no se cumple | Cómo se confirma |
|---|---|---|---|
| AS-1 | La demostración del 21 representa un lunes normal. Iba comentada y duró entre 16 y 18 minutos | Cambian la línea base y la frecuencia de los casos raros | Una grabación o un registro de un lunes normal, sin explicaciones |
| AS-2 | La regla de la fuente vale para las seis compañías | Cambia la tabla C | Project Manager |
| AS-3 | El Excel 36PP cubre las cuatro de propiedades, también Raskin | Raskin quedaría sin fuente escrita | Project Manager [36PP L16, L70] |
| AS-4 | «Sin categorizar» es lo que está en Pending | Cambia qué se cuenta | Gerente (G-2.1) |
| AS-5 | El reporte cubre todo lo pendiente, sin corte por mes | Cambia el periodo | Gerente (G-2.1) |
| AS-6 | Los códigos del módulo existen en QuickBooks en cada compañía | La categoría del módulo no serviría para todas | Project Manager y contador externo |
| AS-7 | La fecha de la nota de desconexión es la última descarga que muestra QuickBooks | Fechas equivocadas en el reporte, como la nota copiada en Grupo Somos | Project Manager |

## 6. Qué falta para validar este modelo

- [ ] El Project Manager valida el [entendimiento](1-entendimiento.md) y este modelo (PM-2.1). Lo hace recorriendo de 3 a 5 casos reales, con al menos uno excepcional, en la [sesión de validación](guia-sesion-validacion.md).
- [ ] El Project Manager completa las tablas A y B: cuándo anota un aviso y cuándo «clear».
- [ ] El Project Manager aclara los casos abiertos del 21:
  - tres cuentas o dos en IFS;
  - tarjeta o corriente en Grupo Somos;
  - si la principal tiene más cuentas;
  - dónde está el Excel de Grupo Somos (PM-2.2);
  - la lista de tarjetas en desuso (PM-2.3);
  - qué categorías son genéricas.
- [ ] El Gerente decide qué cuenta como «sin categorizar», el periodo, la hora y el formato (G-2.1). El alcance ya está decidido: solo el reporte.
- [ ] El contador externo da la equivalencia entre las categorías del Excel 36PP y las cuentas de QuickBooks.
- [ ] Se audita la skill de categorización del Project Manager ([P-34](../../01-contexto/preguntas-abiertas.md)), primer paso de la fase 2.
- [ ] Se arma el conjunto de referencia, fuera del repositorio, con un periodo reservado y umbrales anotados antes en la bitácora ([sección 9](#9-línea-base-y-criterios-de-aceptación)) ([P-19](../../01-contexto/preguntas-abiertas.md)).

**Validación:** pendiente. La hace el Project Manager y queda en la bitácora.

## 7. Integraciones del proceso actual

Siete puntos donde un sistema o una persona entrega datos a otro. Describen lo que se sabe hoy, no un diseño. Lo que falta va como «Por confirmar», con su responsable.

### I-1 · Banco → QuickBooks

| Campo | Valor |
|---|---|
| Origen | Banco de cada compañía |
| Destino | QuickBooks Online, Bank transactions |
| Dueño | El Gerente, que tiene la cuenta maestra del banco [V 20:02]. — Explícito |
| Disparador y frecuencia | Descarga automática cada noche. — Explícito (documentación del proveedor) |
| Medio | Conexión bancaria de QuickBooks |
| Campos y clave | Fecha, descripción bancaria, importe y cuenta [H 2], [H 7]. Identificador único: Por confirmar |
| Estados | Pendiente (Pending), asentada o excluida [H 2]. — Explícito (pantalla) |
| Repetido | Por confirmar (contador externo) |
| Tarde o incompleto | Con un aviso faltan los movimientos posteriores a la última descarga. — Inferido de [H 21] |
| Falla | Error 324 o 105. La cuenta puede marcar cero y verse al día [H 7], [H 15]. — Explícito (pantalla) |
| Permisos | Reconectar pide la clave del banco. — Explícito (documentación del proveedor) |
| Comprobación | La fecha de la última actualización de cada cuenta [H 2]. — Explícito (pantalla) |
| Fuente | [V ≈16:00], [V 20:02]; [H 2], [H 7], [H 12], [H 15], [H 19], [H 21] |
| Qué falta | Quién tiene la clave de cada banco y si varias compañías comparten una. — Por confirmar (Gerente) |

### I-2 · QuickBooks → Excel del reporte

| Campo | Valor |
|---|---|
| Origen | QuickBooks Online, pestaña Pending de cada cuenta |
| Destino | Excel del reporte, columnas B y C |
| Dueño | Project Manager |
| Disparador y frecuencia | Manual, cada lunes [V 23:43]. — Explícito |
| Medio | Lectura de pantalla y escritura a mano [V 08:40]. — Explícito |
| Campos y clave | Compañía, tipo de cuenta con sus últimos dígitos, mes y recuento [H 8], [H 22]. — Explícito (pantalla) |
| Estados | Con pendientes, «clear» o sin anotar (tablas A y B) |
| Repetido | El libro es nuevo cada vez [H 8]. Si se compara con el del lunes anterior: Por confirmar (Project Manager) |
| Tarde o incompleto | No queda la hora del corte ni la lista de cuentas miradas [H 22]. — Inferido |
| Falla | Una cuenta con aviso se anotó como «clear», con el número visible o no se anotó (tabla A). — Explícito (pantalla) |
| Permisos | La cuenta de usuario del Project Manager, que ve las seis compañías [V 03:46]. — Explícito |
| Comprobación | Ninguna: el libro no lleva total [H 22]. — Explícito (pantalla) |
| Fuente | [V 03:46], [V 08:40], [V 23:43]; [H 8], [H 22] |
| Qué falta | Una vía para leer Pending y los avisos: la API pública no los entrega (P-51). — Por confirmar (Gerente y Tecnología) |

### I-3 · Módulo de gastos → Excel del reporte

| Campo | Valor |
|---|---|
| Origen | Módulo de gastos, organización Inflight LLC |
| Destino | Excel del reporte, columna D |
| Dueño | Tecnología, la plataforma; el Project Manager, la búsqueda |
| Disparador y frecuencia | Manual, por cada pendiente de la principal [V 05:35]. — Explícito |
| Medio | Búsqueda en pantalla por una palabra del comercio [H 3]. — Explícito (pantalla) |
| Campos y clave | Se lee el código y el nombre de la categoría. No hay clave común: la tarjeta puede no coincidir y la fecha puede variar un día ([sección 2.4](#24-claves-de-cruce-de-hoy)) |
| Estados | «Matched» indica recibo y cargo cruzados, no categoría revisada [H 3], [H 9]. — Inferido |
| Repetido | Si salen varios gastos del mismo comercio, cómo se elige: Por confirmar (Project Manager) |
| Tarde o incompleto | Si el gasto no aparece en el módulo, qué se anota: Por confirmar (Project Manager) |
| Falla | Tarjeta que no está en el módulo o categoría genérica (tabla D, R-D1 y R-D2). — Explícito |
| Permisos | Hoy, la sesión del Project Manager. Un usuario de solo lectura: Por confirmar (Tecnología, TI-2.2) |
| Comprobación | El Project Manager revisa la categoría a ojo [V 12:56]. — Explícito |
| Fuente | [V 05:35], [V 08:39], [V 12:56]; [H 3], [H 9], [H 10] |
| Qué falta | Qué categorías son genéricas (Project Manager); si el módulo pone una tarjeta por defecto (Tecnología). — Por confirmar |

### I-4 · Excel 36PP → Excel del reporte

| Campo | Valor |
|---|---|
| Origen | Excel 36PP, pestaña de transacciones bancarias |
| Destino | Excel del reporte, columna D |
| Dueño | Project Manager |
| Disparador y frecuencia | Manual, por cada pendiente de propiedades. El libro se actualiza cada mes [36PP L76]. — Explícito |
| Medio | Se abre el archivo y se busca la fila [H 17]. — Explícito (pantalla) |
| Campos y clave | Se busca por descripción bancaria, fecha e importe, y se lee Category, que es texto [H 17]. — Explícito (pantalla) |
| Estados | Fila con categoría, sin categoría o marcada para revisar [H 17]. — Explícito (pantalla) |
| Repetido | El mismo comercio aparece con categorías distintas: el nombre solo no basta [H 17]. — Inferido |
| Tarde o incompleto | Una pendiente reciente puede no tener fila todavía. — Inferido de [36PP L76] |
| Falla | El 21, en 36Land no se abrió y se anotó la misma categoría que sugería QuickBooks [H 12]. — Explícito (pantalla) |
| Permisos | Dónde está guardado y quién puede leerlo: Por confirmar (PM-2.2) |
| Comprobación | Ninguna vista. Una fila marcada para revisar se anotó igual [H 17]. — Explícito (pantalla) |
| Fuente | [V ≈14:00], [V ≈18:00]; [H 12], [H 17]; [36PP L16, L70, L76] |
| Qué falta | Qué cuenta como «aprobada» (Project Manager); la equivalencia con las cuentas de QuickBooks (contador externo). — Por confirmar |

### I-5 · Fuente de Grupo Somos → Excel del reporte

| Campo | Valor |
|---|---|
| Origen | Su Excel, según lo dicho; el 21, la memoria del Project Manager [V 20:02], [V 22:05]. — Explícito |
| Destino | Excel del reporte, columna D |
| Dueño | Project Manager |
| Disparador y frecuencia | Manual, por cada pendiente [V 20:02]. — Explícito |
| Medio | De memoria [V 20:02]. — Explícito |
| Campos y clave | Los del Excel: Por confirmar, no se ha visto |
| Estados | Por confirmar |
| Repetido | Por confirmar |
| Tarde o incompleto | Sin fuente escrita no se puede comprobar. — Inferido |
| Falla | Si falta el Project Manager, no hay de dónde sacar la categoría. — Inferido |
| Permisos | Por confirmar (PM-2.2) |
| Comprobación | Ninguna vista |
| Fuente | [V 20:02], [V 21:58], [V 22:05], [V 22:45]; [H 21] |
| Qué falta | Dónde está el Excel (Project Manager); cuándo tendrá datos el módulo de Grupo Somos (Tecnología). — Por confirmar |

### I-6 · Reporte y avisos → Gerente

| Campo | Valor |
|---|---|
| Origen | Excel del reporte, con las notas de desconexión |
| Destino | Gerente |
| Dueño | Project Manager |
| Disparador y frecuencia | Cada lunes [V 23:43]. — Explícito. La hora: Por confirmar (G-2.1) |
| Medio | Por confirmar (P-55) |
| Campos y clave | Un bloque por compañía: cuenta, mes, recuento, categoría y nota de conexión [H 22]. — Explícito (pantalla) |
| Estados | Guardado en Descargas [V 23:46]. — Explícito. Enviado o recibido: no se vio |
| Repetido | No lleva fecha ni versión: dos reportes no se distinguen por su contenido [H 22]. — Inferido |
| Tarde o incompleto | Qué pasa si no llega el lunes: Por confirmar (Gerente) |
| Falla | Dos de los cinco avisos del 21 no llegaron al reporte [H 2], [H 12]. — Explícito (pantalla) |
| Permisos | Quién más debe recibirlo: Por confirmar (P-55) |
| Comprobación | No se vio seguimiento de la reconexión. — Inferido |
| Fuente | [V 20:02], [V 22:45], [V 23:43], [V 23:46]; [H 2], [H 12], [H 22] |
| Qué falta | Hora, medio, formato y qué hace el Gerente con cada nota. — Por confirmar (Gerente) |

### I-7 · Categoría → QuickBooks (fuera del recorrido)

| Campo | Valor |
|---|---|
| Origen | El contador externo, que categoriza y publica [V 07:21]. — Explícito. Si el módulo también envía gastos a QuickBooks: Por confirmar (Tecnología) |
| Destino | QuickBooks Online |
| Dueño | Contador externo |
| Disparador y frecuencia | Por confirmar (contador externo) |
| Medio | Panel Match o Categorize, y Post [H 4], [H 5]. — Explícito (pantalla) |
| Campos y clave | Proveedor y cuenta contable [H 4], [H 5]. — Explícito (pantalla) |
| Estados | Al publicarse, sale de Pending. — Inferido |
| Repetido | Riesgo si dos vías registran el mismo gasto. — Inferido |
| Tarde o incompleto | Mientras no se publica, sigue contando como pendiente. — Inferido |
| Falla | La corrección hecha en el módulo no se vio llegar a QuickBooks [H 10]. — Explícito (pantalla) |
| Permisos | El Project Manager no publica [V 07:21]. — Explícito |
| Comprobación | El historial de QuickBooks. — Inferido |
| Fuente | [V 07:21], [V 11:06]; [H 4], [H 5], [H 10] |
| Qué falta | Si hay sincronización de gastos, qué lleva y cada cuánto (Tecnología); reglas automáticas y cadencia (contador externo). — Por confirmar |

## 8. Trazabilidad: paso → regla → dolor → pedido

Usa la numeración del [entendimiento](1-entendimiento.md#11-paso-a-paso-de-hoy). Todavía no hay columna de requisito ni de prueba: se añaden en la fase 3, con el diseño.

| Paso | Qué pasa | Regla o integración | Dolor | Pedido o pregunta |
|---|---|---|---|---|
| Inicio | El Gerente pide el reporte | — | — | G-2.1 |
| 1 | Entrar con una cuenta que ve las seis compañías | I-2 | — | TI-2.1, P-49 |
| 2 | Elegir la compañía | Sección 2.2 | D7 | P-52 |
| 3 | Leer los avisos de conexión | Tabla A, I-1 | D1 | P-51 |
| 3a | Dejar la nota para reconectar | Tabla A, I-6 | D1 | PM-2.1 |
| 4 | Abrir cada cuenta en Pending | I-2 | D1, D7 | G-2.1, P-51 |
| 4a | Anotar «clear», no siempre | Tabla B | D6 | PM-2.1 |
| 5 | Anotar cuenta, mes y recuento | Tabla B (R-B1), I-2 | D6, D7 | PM-2.4 |
| 6a | Buscar la categoría en el Excel 36PP | Tablas C (R-C2) y D (R-D3 a R-D5), I-4 | — | PM-2.2 |
| 6b | Buscar la categoría en el módulo | Tablas C (R-C1) y D (R-D1, R-D2), I-3 | D2, D3 | TI-2.2, PM-2.3 |
| 6c | Poner la categoría de memoria | Tabla C (R-C3), I-5 | D5 | PM-2.2 |
| — | El contador externo categoriza y publica | «Lo mostrado y no hecho», I-7 | D2, D4 | P-49 |
| 7 | Anotar la categoría | Tablas C y D | D6 | PM-2.4 |
| 8 | Guardar el libro y cerrar la sesión | I-6 | D6 | PM-2.4 |
| Fin | El Gerente recibe el reporte | I-6 | — | G-2.1, P-55 |

**Huecos**
- **Paso 3a:** no hay regla escrita de cuándo se anota un aviso, ni seguimiento de la reconexión.
- **Paso 4:** no queda constancia de qué cuentas se miraron.
- **Paso 4a:** la misma entrada da resultados distintos según la compañía.
- **Paso 6c:** no hay fuente escrita.
- **Contador externo:** no se sabe cada cuánto categoriza ni si otra vía registra gastos.

## 9. Línea base y criterios de aceptación

### Qué se mide depende de G-2.1

| Definición posible | ¿Es lo que se cuenta hoy? | ¿La entrega la API pública? |
|---|---|---|
| Movimientos del banco en Pending | Sí | No |
| Gastos ya asentados en cuentas sin categorizar | No | Sí |

Son medidas distintas y no tienen por qué coincidir. Si el Gerente elige la segunda, el reporte de hoy no sirve como referencia y hay que armar otra. — Explícito lo que entrega la API (documentación del proveedor); la consecuencia, Inferido

### Línea base: cómo está hoy

Se mide antes de automatizar. La demostración del 21 no sirve, porque el Project Manager explicaba mientras trabajaba ([metodología](../../00-metodologia.md#línea-base)).

| Medida | Cómo se obtiene | Valor de hoy |
|---|---|---|
| Tiempo de trabajo por reporte, separado del de espera | Registro breve del Project Manager en lunes normales | Por confirmar |
| Lunes entregados y hora de entrega | Reportes y mensajes guardados | Por confirmar |
| Cuentas con aviso que no llegan al reporte | Comparar la pantalla con el reporte, el mismo día | Por confirmar |
| Tiempo que una cuenta sigue desconectada | Fecha de la última descarga y fecha de reconexión | Por confirmar |
| Categorías sin fuente escrita | Recuento en cada reporte | Por confirmar |
| Correcciones después de entregar | Historial de reportes y mensajes | Por confirmar |

Se anotan la mediana, el rango, el número de lunes, la procedencia y la confianza. Los valores se guardan fuera del repositorio.

### Aceptación del recuento

| Medida | Cómo se calcula | Umbral |
|---|---|---|
| Coincidencia por cuenta | Cuentas sin aviso con el mismo recuento / cuentas sin aviso, con el mismo corte | Por confirmar (P-19) |
| Cobertura | Cuentas que aparecen en el reporte / cuentas que muestra QuickBooks, en las seis compañías | Todas — Propuesto |
| Ceros falsos | Cuentas con aviso que salen en cero o como «clear» | Ninguno — Propuesto |
| Diferencias explicadas | Diferencias con causa identificada / total de diferencias | Todas — Propuesto |
| Solo lectura | Cambios hechos en QuickBooks, el módulo o los Excel de origen | Ninguno — Propuesto |

**Quién fija los umbrales.** El Gerente ([P-19](../../01-contexto/preguntas-abiertas.md)). Quedan en la bitácora **antes** de medir.

**Conjunto de referencia.** Reportes de lunes reales, cada uno con lo que mostraba QuickBooks en el mismo corte, separados en un periodo de desarrollo y uno reservado. Un reporte viejo sin ese corte no se puede comprobar, porque las pendientes cambian. Se guarda fuera del repositorio. — Por confirmar (P-03, autorización del Gerente)

**Qué se decide con esto.** Si el recuento es fiel. Pasar a operación exige además la validación en paralelo de la fase 5.
