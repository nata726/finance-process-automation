---
tipo: diagnostico
estado: borrador
fecha: 2026-12-29
vigencia: vigente
---

# Auditoría integral y hoja de ruta de los procesos 1 a 4

**Estado:** borrador · **Fecha:** 2026-12-29 · **Validación:** pendiente del Project Manager, de Tecnología y de la Gerencia

Qué hay de verdad en cada uno de los cuatro procesos prioritarios, qué se puede avanzar sin esperar al Project Manager y qué depende estrictamente de alguien. Lo pidió la responsable del proyecto el 2026-12-29, al incorporar una investigación complementaria que se conserva fuera del repositorio.

No reemplaza a la [plataforma de datos](plataforma-de-datos/README.md) ni a los modelos de cada proceso: los contrasta con el código y dice qué les falta.

## Cómo se lee

| Etiqueta | Significa |
|---|---|
| **Confirmado** | Dicho o mostrado por Finanzas o Tecnología y registrado en la [bitácora](../00-bitacora.md), o leído en una fuente oficial con fecha |
| **Implementado** | Existe en el código de `laboratorio/` |
| **Probado (ficticio)** | Tiene pruebas automáticas con datos inventados |
| **Probado (real)** | Se ejecutó con datos o cuentas reales y quedó registrado |
| **Propuesto** | Está escrito como diseño, sin código |
| **Pendiente de validación** | Nadie de Finanzas, Tecnología o la Gerencia lo ha validado |

- **Cómo se hizo:** lectura del código y de los documentos, comparación por huella entre la investigación complementaria y el repositorio, y ejecución de las pruebas del laboratorio. El detalle, con archivo y línea, queda en informes locales fuera del repositorio.
- **Límite general:** ningún modelo está validado por el Project Manager. Todo lo que sigue es anterior a esa validación.
- **Lo que no se leyó:** los originales de `fuentes/` y las capturas. Las citas con marca de tiempo son las de los documentos de cada proceso.
- **Orden de los hechos:** la auditoría se hizo antes de conocer la [respuesta del Project Manager](#respuesta-del-project-manager) del mismo día. Esa sección dice qué cambia.

## Conclusión

1. **La investigación complementaria no trae lógica ni contenido de proceso que el repositorio no tenga.** Aporta tres consultas de Power Query, los ensayos del proceso 1, un estudio de mercado y un mapa del código. Lo demás es copia o está reemplazado. — Comprobado por huella, 2026-12-29
2. **El laboratorio pasa sus pruebas:** 614 aprobadas y 107 omitidas en el servicio, contando las ocho nuevas del proceso 1, y 120 en el agente. Las omitidas necesitan un navegador. — Probado (ficticio), 2026-12-29
3. **Hay trabajo que no depende de nadie** en los cuatro procesos y en las piezas compartidas. Está en [qué se puede avanzar ya](#qué-se-puede-avanzar-ya).
4. **Lo que frena la operación no cambia:** una exportación real del módulo de gastos y la validación del Project Manager. Su respuesta del 29 de diciembre entrega insumos, pero no valida ningún modelo.
5. **Un hallazgo cambia una expectativa:** la autorización de la API de QuickBooks para las seis compañías no resuelve el reporte de los lunes. Ver el [proceso 2](#proceso-2-quickbooks-sin-categorizar).

## Respuesta del Project Manager

El 2026-12-29 el Project Manager respondió el pedido de insumos. Para esta auditoría cambia lo siguiente:

| Qué entregó o dijo | Qué cambia | Qué sigue faltando |
|---|---|---|
| Instrucciones de tres skills: categorización, compras de activos y conciliación de la agencia de viajes | Cubre en parte PM-1.2 y PM-3.2. Las de compras de activos responden varias dudas del proceso 3 (abajo). Las otras dos están por contrastar | Los programas, las reglas y los archivos de estado que esas instrucciones nombran |
| Un libro de prueba con las pestañas de tarjetas y de cuenta corriente | Permite contrastar los encabezados reales de esas dos pestañas. Se trata como confidencial | Las pestañas de compras de activos, compras del comercio y programas de puntos; las fórmulas y los colores del libro vigente |
| QuickBooks: pide una sesión conjunta para crear la aplicación y la autorización | Antes de esa sesión conviene dejar claro que la autorización no lee los pendientes | La definición de la Gerencia (G-2.1) |
| Plataformas: empezar por Adobe y por una cuenta de un programa de millas | Confirma el orden de las pruebas de acceso. Toca la [decisión abierta](../00-decisiones.md#abiertas) sobre el ingreso automático con una cuenta personal | La relación de las demás cuentas |
| Licencias de Microsoft: primero se define el camino | P-70 sigue abierta | Qué licencias hay hoy |

**El detalle está en la [entrega del Project Manager](../02-entendimiento/sesiones/2026-12-29-entrega-del-project-manager.md):** las tres skills, el libro de prueba y qué cambia en cada proceso. Para esta auditoría importan tres cosas de la [skill de compras de activos](../02-entendimiento/sesiones/2026-12-29-entrega-del-project-manager.md#skill-2-compras-de-activos):

- **La llave no usa el número de fila,** sino el contenido del cargo y un número de repetición. Coincide con la huella de la [sincronización](plataforma-de-datos/2-sincronizacion.md).
- **Un pedido puede cobrarse en varios cargos,** y las unidades están en la lista de artículos, con su cantidad.
- **Lo que no cuadra se señala y no se corrige,** y nada se escribe sin la aprobación del Project Manager.

Con esto, tres de las piezas que faltaban al modelo de datos tienen fuente: el pedido, el envío y los artículos con cantidad. Siguen sin fuente el catálogo de ubicaciones y el historial de estados.

### Qué permite avanzar la entrega, cruzada con la auditoría

| Proceso | Qué se puede hacer ahora | Por qué ahora | Qué lo cierra |
|---|---|---|---|
| 1. Recibos | Contar los pendientes por titular y por mes **desde el libro**, leyendo el color del importe junto con `PIC`, `Card` y la fecha de asiento | Según la guía del Project Manager, el rosado del importe es su registro de recibos faltantes frente al ERP [LLC L249]. La pestaña de tarjetas trae titular en todas sus filas. — Explícito. Es lo que el Project Manager mira hoy; el recuento construido mide el módulo de gastos | El libro de categorización vigente, con sus colores: el libro de prueba no los trae. El significado de cada color (PM-1.3) |
| 1. Recibos | Comparar ese recuento con el del módulo, cargo por cargo | Es la propiedad 8, que no tenía con qué compararse | Una exportación del módulo del mismo día (TI-1.1) |
| 1. Recibos | Guardar las decisiones con el principio de la skill de activos: estado de la última vez, lado que cambió y rechazos que no se vuelven a preguntar | Es la propiedad 4, y ahora tiene un patrón escrito por el Project Manager | Nada para construirlo con datos inventados |
| 3. Inventario | Escribir los casos de prueba del modelo con las reglas de la skill: llave, pedido en varios cargos, estado por pedido | Antes no tenían fuente | La decisión sobre el laboratorio antes de validar; el libro de categorización con sus dos pestañas de compras |
| 4. Puntos | Usar el número de itinerario como puente entre el cargo y el viaje | La skill de la agencia de viajes lo escribe en el código de compra; ese puente faltaba | Los programas de puntos y la regla de acreditación; la vía de lectura sigue abierta (P-31) |
| 2. QuickBooks | Preparar la sesión que pidió el Project Manager: qué permite la autorización y qué no | La entrega no trae nada sobre los pendientes | La definición de la Gerencia (G-2.1) |

**Lo que cambia en la ruta del proceso 1.** La [etapa 1](plataforma-de-datos/README.md#etapas) depende hoy de una exportación real del módulo de gastos, que espera a Tecnología y una decisión por reabrir. El recuento desde el libro no depende de ninguna de las dos, pero sí del libro de categorización con sus colores, que el Project Manager no ha entregado. Las dos vías no se excluyen; juntas dan la comparación. — Propuesto; lo decide la responsable del proyecto

**Corrección del mismo día.** Una primera versión de esta nota proponía contar con la columna `Receipt`. No sirve para eso: según la guía, su «Yes» marca gastos internos y no dice si falta el recibo [LLC L126, L153]. Qué significan «No» y la celda vacía sigue abierto (P-71). — Explícito

**Ajuste pendiente en el laboratorio.** El lector del libro espera los nombres del blueprint. En el libro de prueba cambian el nombre de las dos pestañas y dos encabezados en cada una. — Explícito ([`libro_llc.py`](../../laboratorio/finanzas/comun/libro_llc.py), comparado con el libro de prueba)

**Distancia con el objetivo de autonomía.** Las tres skills las inicia una persona y se detienen a preguntar. Lo que el proyecto añade es la agenda, el registro de cada decisión y un solo escritor a la vez sobre el libro. — Inferido

### El flujo que muestra la entrega y el que se propone seguir

**Cómo funciona hoy, según las tres skills.** El libro de categorización es el centro: todo entra ahí y los reportes salen de sus columnas. — Explícito lo que cada skill escribe en el libro; Inferido que cada reporte salga de esas columnas

```mermaid
flowchart LR
    csvBanco["CSV del banco por compañía"]
    conciliaRecibos["Conciliación de recibos (falta PM-1.2)"]
    facturasPedidos["Facturas de pedidos"]
    agenciaViajes["Viajes de la agencia"]
    libroTrabajo["Libro de categorización"]
    libroMaestro["Libro maestro"]
    reporteRecibos["Reporte 1: recibos por titular"]
    reporteInventario["Reporte 3: inventario"]
    reportePuntos["Reporte 4: puntos (falta PM-4.2)"]
    pendientesBanco["Pendientes en QuickBooks (falta P-51)"]
    reporteQuickbooks["Reporte 2: QuickBooks"]
    cajaResultados["Caja y resultados"]
    csvBanco -->|"Categoriza con pausas"| libroTrabajo
    conciliaRecibos -->|"Colorea el importe"| libroTrabajo
    facturasPedidos -->|"Desglosa artículos"| libroTrabajo
    agenciaViajes -->|"Llena ruta y viajeros"| libroTrabajo
    libroTrabajo -->|"Titular y color del importe"| reporteRecibos
    libroTrabajo -->|"Estado por pedido"| reporteInventario
    libroTrabajo -->|"Itinerario y puntos"| reportePuntos
    libroTrabajo -->|"Se copia (falta P-38)"| libroMaestro
    libroMaestro -->|"Suma por mes y semana"| cajaResultados
    pendientesBanco -->|"Conteo por cuenta"| reporteQuickbooks
```

- **Tres de los cuatro reportes cuelgan del mismo libro.** QuickBooks va aparte: su dato no pasa por el libro.
- **Todo lo inicia una persona.** Cada skill se lanza a mano, se detiene a preguntar y escribe en el libro solo con aprobación.
- **Las tres skills escriben en el mismo archivo** y ninguna sabe de las otras.

**El flujo que se propone seguir.** Primero leer y reportar; después, hacerse cargo de lo que alimenta el libro. — Propuesto; lo decide la responsable del proyecto

| Paso | Qué se hace | Qué se necesita | Estado |
|---|---|---|---|
| 1 | Guardar la entrega fuera del repositorio y registrarla como fuente | Nada | La entrega está excluida de git; falta moverla |
| 2 | Leer el libro sin modificarlo, con sus encabezados reales | Ajustar el lector del laboratorio | Por hacer, con un libro inventado |
| 3 | Reporte 1: pendientes por titular y por mes desde el libro, en modo sombra | El libro de categorización vigente, con sus colores, y el significado de cada color (PM-1.3) | El recuento por color se puede probar con un libro inventado; con datos reales, espera al Project Manager |
| 4 | Comparar con el reporte del Project Manager de la misma fecha | Un corte completo | Espera al Project Manager |
| 5 | Reporte 3: compras de activos y estado por pedido | El libro de categorización con sus dos pestañas de compras | Espera al Project Manager |
| 6 | Reporte 4: viajes, itinerarios y puntos | La pestaña de puntos y la regla de acreditación | Espera al Project Manager |
| 7 | Reporte 2: sesión de QuickBooks y definición de «sin categorizar» | G-2.1 y la sesión conjunta | Espera a la Gerencia |
| 8 | Agenda y entrega: que los reportes salgan solos cuando el libro cambie | Pasos 3 a 6 validados | Después |
| 9 | Hacerse cargo de lo que alimenta el libro: categorización, compras y viajes, con un solo escritor a la vez | Los programas y las reglas de las skills; cómo llegan los CSV del banco | Después; los bancos son un frente posterior |

**Por qué en ese orden.** Los pasos 2 a 7 solo leen, así que no ponen en riesgo el libro ni la contabilidad. Dan los reportes que pidió la Gerencia sin cambiar la forma de trabajar del Project Manager. La autonomía completa llega en el paso 9, porque mientras una persona tenga que lanzar la categorización, el libro solo está al día cuando ella lo hace.

### Propuesta de modelación

Cómo se modela el recorrido de punta a punta: de las fuentes de hoy a los cuatro reportes. Reúne en un solo dibujo lo que ya está escrito en la [plataforma de datos](plataforma-de-datos/README.md) y lo que añade la entrega. — Propuesto

```mermaid
flowchart LR
    subgraph client ["Personas"]
        projectManager["Project Manager"]
        gerencia["Gerencia"]
    end
    subgraph gateway ["Entrada y salida"]
        agenda["Agenda: un solo disparador"]
        entrega["Entrega y revisión en Excel"]
    end
    subgraph service ["Programa propio"]
        lectores["Lectores de solo lectura"]
        normalizar["Normalizar e identificar"]
        reglas["Reglas de cada proceso"]
        publicar["Publicar el corte"]
    end
    subgraph datastore ["Datos"]
        originales["Originales por corte"]
        modeloComun["Modelo común (falta P-69)"]
        decisiones["Decisiones de personas"]
        vistas["Vistas de los cuatro reportes"]
    end
    subgraph external ["Fuentes de hoy"]
        libroCategorizacion["Libro de categorización (falta PM-1.3)"]
        moduloGastos["Módulo de gastos (falta TI-1.1)"]
        quickbooks["QuickBooks (falta P-51)"]
        cuentasProveedor["Cuentas de proveedores y millas"]
    end
    projectManager <-->|"Revisa y decide"| entrega
    gerencia <-->|"Recibe los reportes"| entrega
    agenda -->|"Inicia cada lectura"| lectores
    entrega -->|"Lleva las decisiones"| reglas
    entrega <-->|"Pide el corte publicado"| publicar
    lectores -.->|"Lee titular y color"| libroCategorizacion
    lectores -.->|"Lee la exportación"| moduloGastos
    lectores -.->|"Lee lo asentado"| quickbooks
    lectores -.->|"Baja facturas y actividad"| cuentasProveedor
    lectores -->|"Guarda el original"| originales
    lectores -->|"Entrega las filas"| normalizar
    normalizar -->|"Escribe con huella"| modeloComun
    normalizar -->|"Pasa los cargos"| reglas
    reglas -->|"Guarda cada decisión"| decisiones
    reglas -->|"Propone el resultado"| publicar
    publicar -->|"Publica si está completo"| vistas
```

| Pieza | Qué se modela ahí | Dónde está escrito |
|---|---|---|
| Fuentes de hoy | Qué columnas y qué estados trae cada una, y qué no se puede leer | [Entrega del Project Manager](../02-entendimiento/sesiones/2026-12-29-entrega-del-project-manager.md) y el modelo de cada proceso |
| Lectores | Una lectura por fuente, sin escribir en ella | [Sincronización](plataforma-de-datos/2-sincronizacion.md) |
| Normalizar e identificar | La huella de cada cargo, con número de repetición; fechas, monedas y signos | [Sincronización](plataforma-de-datos/2-sincronizacion.md) |
| Modelo común | Cuentas, cargos, facturas, compras, equipos, vuelos y sus relaciones | [Modelo de datos](plataforma-de-datos/1-modelo-de-datos.md) |
| Reglas de cada proceso | Una tabla de decisión por proceso; lo dudoso va a una persona | El modelo de cada proceso |
| Decisiones de personas | Quién decidió qué y sobre qué versión; sobrevive al siguiente corte | [Sincronización](plataforma-de-datos/2-sincronizacion.md#correcciones-de-una-persona) |
| Publicar el corte | Un corte incompleto no reemplaza al anterior | [Sincronización](plataforma-de-datos/2-sincronizacion.md) |
| Vistas y entrega | Una vista por reporte; Excel revisa, no calcula | [Excel y Power Query](plataforma-de-datos/3-excel-y-power-query.md) |

## Estado de los cuatro procesos

| | 1. Recibos | 2. QuickBooks | 3. Inventario | 4. Puntos |
|---|---|---|---|---|
| **Confirmado** | El paso a paso de hoy y el blueprint del Project Manager | Qué cuenta el reporte y que es manual | El paso a paso, visto en pantalla | El paso a paso y la selección de tiquetes del 21 de diciembre |
| **Implementado** | Lector de la exportación, recuento por titular y mes, Excel y cruce con facturas | Un lote de categorías, que es otro producto. El reporte, no | Nada propio | Dos motores: uno por cargo y otro por vuelo |
| **Probado (ficticio)** | Sí | Sí, el lote | — | Sí, en parte |
| **Probado (real)** | No: falta la exportación real | No | No | Una lectura con una cuenta personal, el 17 de diciembre |
| **Propuesto** | [Modelo automatizado](../procesos/1-recibos-pendientes/modelo-automatizado.md) | [Modelo automatizado](../procesos/2-quickbooks-sin-categorizar/modelo-automatizado.md) | [Modelo automatizado](../procesos/3-inventario/modelo-automatizado.md) | [Modelo automatizado](../procesos/4-puntos-de-fidelidad/modelo-automatizado.md) |
| **Pendiente de validación** | El modelo, la tabla D, los colores y las notas | Qué cuenta como «sin categorizar» y la vía | El modelo; las instrucciones se recibieron el 29 de diciembre y falta contrastarlas | El modelo, de quién es cada cuenta y los plazos |

### Proceso 1: recibos pendientes

El pedido de sincronización tiene ocho propiedades. Así está cada una en el código. Las que dicen «probado» tienen su caso con dos cortes inventados en [`test_gastos_dos_cortes.py`](../../laboratorio/finanzas/pruebas/test_gastos_dos_cortes.py), del 2026-12-29.

| # | Propiedad | Estado |
|---|---|---|
| 1 | Una nueva extracción no duplica | A medias: el segundo corte conserva los identificadores del primero y solo agrega lo nuevo (probado); no hay almacén, solo se lee el archivo más nuevo |
| 2 | Los identificadores no cambian al reordenar | Cumple (probado) |
| 3 | Dos compras iguales se conservan | Cumple, también cuando llega una tercera (probado). Límite: entre dos compras idénticas no se sabe cuál recibió el recibo |
| 4 | Las decisiones manuales no se pierden | Cumple desde el 2026-12-31: la decisión sobrevive a los cortes siguientes si el cargo no cambia ([probado](../../laboratorio/finanzas/pruebas/test_recibos_modelo.py)) |
| 5 | Un recibo que llega después actualiza el estado | Cumple al recalcular: cambia el estado y no el identificador (probado) |
| 6 | Una extracción incompleta no sustituye lo válido | Cumple desde el 2026-12-30: el corte incompleto detiene el reporte y vale el anterior ([probado](../../laboratorio/finanzas/pruebas/test_corridas.py)) |
| 7 | El reporte sale con Excel cerrado | Cumple |
| 8 | Se puede comparar con el reporte del Project Manager en un mismo corte | Cumple desde el 2026-12-31 con un reporte inventado ([probado](../../laboratorio/finanzas/pruebas/test_comparar_reporte.py)). Falta el real |

- Las tres que no cumplían (4, 6 y 8) ya están construidas y probadas con datos inventados. — Explícito (pruebas)
- **Riesgo que solo despeja el archivo real:** si la exportación trae los encabezados de pantalla, sin columna de persona, todo lo pendiente queda sin titular. — Probado (ficticio) sobre [`gastos_csv.py`](../../laboratorio/finanzas/procesos/gastos_csv.py); qué trae el archivo real se pregunta en TI-1.1
- De las reglas observadas del proceso manual, ninguna está en código; sí lo están las propuestas. Lo mostrado el 21 de diciembre se aparta del blueprint en seis puntos, que el [modelo](../procesos/1-recibos-pendientes/2-modelo.md) debe recoger. — Por confirmar con el Project Manager

### Proceso 2: QuickBooks sin categorizar

- **El reporte de los lunes cuenta los movimientos pendientes del banco**, cuenta por cuenta, en seis compañías. No cuenta lo ya asentado sin categoría. — Confirmado ([modelo](../procesos/2-quickbooks-sin-categorizar/2-modelo.md))
- **No hay vía soportada para leer esos pendientes.** El soporte de desarrolladores del proveedor lo describe como una restricción de la plataforma, no como un vacío de la documentación ([Intuit](https://help.developer.intuit.com/s/question/0D5TR00001X6Pmh0AF/supported-api-for-existing-pending-bankfeed-transactions), releído el 2026-12-29). — Confirmado; es la pregunta P-51
- **La autorización de las seis compañías sirve para leer lo asentado,** no los pendientes ni los avisos de conexión. Conviene que el Project Manager lo sepa antes de gestionarla.
- **La primera dependencia es de la Gerencia:** qué cuenta como «sin categorizar» (G-2.1). Esa definición decide la vía.
- **El lote construido tiene dos defectos** que se corrigen cuando se retome: compara el importe sin su signo y descarta la pareja cuando las tarjetas difieren, lo que deja sin par el caso de una tarjeta reemplazada ([`sincronizar_categorias.py`](../../laboratorio/finanzas/procesos/sincronizar_categorias.py)). — Implementado
- **A corregir en lo pedido a Tecnología:** TI-2.1 dice «solo lectura» y ese permiso no existe en la API. — Confirmado en la bitácora

### Proceso 3: inventario

- **No hay módulo de activos.** Dos piezas del laboratorio se le parecen y no lo son: un lector de paquetes de hoja de cálculo y un dato simulado del ERP ficticio. — Implementado
- **Al [modelo de datos](plataforma-de-datos/1-modelo-de-datos.md) le faltan piezas para este proceso:** el pedido del proveedor como entidad, el envío, las líneas de factura y su enlace con la línea de compra, el catálogo de ubicaciones y el historial de estados. — Propuesto
- **El riesgo «una factura contada como un activo»** está tratado cuando el pedido tiene líneas. No lo está cuando la compra llega sin línea. — Propuesto
- **Del recorrido de Adobe se reutiliza el patrón, no la descarga:** las condiciones del comercio prohíben los robots ([Amazon Business](https://www.amazon.com/gp/help/customer/display.html?nodeId=202119380), releído el 2026-12-29). — Confirmado. **Desde el 2026-12-30 también se usa la descarga:** la responsable del proyecto lo decidió y aceptó ese riesgo ([decisiones](../00-decisiones.md))
- **Ningún gestor de activos revisado importa las órdenes del comercio** y las convierte en una fila por unidad: ese puente hay que hacerlo en cualquier caso. Lo que se decide es dónde vive el registro, y primero se pregunta por el ERP (TI-3.2). — Propuesto

### Proceso 4: puntos de fidelidad

- **Hay dos motores sin código común,** y ninguno incorpora la selección de tiquetes mostrada el 21 de diciembre. — Implementado
- **La lectura fallida sí se distingue de «sin movimientos»** en los dos motores. — Probado (ficticio)
- **Tres defectos ya anotados siguen sin corregir:** la memoria no guarda la cuenta, la actividad de un programa se toma siempre como del viajero y el comprobador concluye «No registrado» con plazos que nadie aprobó. Los dos primeros se corrigen con datos inventados; el tercero espera el margen (P-T6-M03).
- **A corregir en documentos:** el README del módulo dice que la cuenta real está sin probar, y la bitácora registra una lectura real el 17 de diciembre.
- **Las vías oficiales cambian el diseño:** un programa declara una descarga de transacciones para empresas y otro exige permiso escrito para cualquier herramienta de terceros. Respalda la recomendación vigente: la persona entra y el programa lee. — Confirmado en las condiciones de cada programa, releídas el 2026-12-29; por confirmar si la cuenta de la empresa es de ese tipo (P-45)

## Piezas compartidas

Las tres operaciones de datos son distintas y están en estados distintos:

| Operación | Estado |
|---|---|
| Actualizar los datos centrales | Probado (real) solo para Adobe y solo en local. No existe una base central |
| Refrescar Power Query | Nunca ejecutado. Las consultas están escritas y coinciden con las columnas del exportador |
| Generar un Excel automáticamente | Propuesto |

- **Del recorrido de Adobe se reutiliza todo lo posterior a obtener el documento:** extraer, calcular la huella, escribir de forma atómica y publicar. Lo específico son los selectores, el lector de su factura y el proveedor fijo dentro de la identidad. — Implementado
- **Dos riesgos al llevarlo a otras cuentas:** la identidad de la cuenta se apoya en texto visible de la página, y la llave del registro no incluye cuenta ni compañía. — Implementado
- **No existe un inventario unificado de cuentas.** Faltan del todo el identificador interno estable y la empresa de cada cuenta. — Propuesto
- **Agente y n8n:** no hace falta una herramienta nueva para el piloto. Hay dos relojes para la descarga diaria de facturas y ninguna clave de solicitud que impida el doble ingreso a una cuenta. La descarga que un reinicio deja detenida no se retoma. — Implementado; la corrección, propuesta
- **Ingeniería inversa:** hasta el 29 de diciembre no había ningún libro de Excel del Project Manager en el proyecto; ese día llegó uno de prueba, con dos pestañas, que falta contrastar. Las únicas fórmulas explícitas son las que dejó escritas. No existe un identificador por movimiento: su propia skill usa una llave compuesta. — Confirmado

### Excel, Power Query y Microsoft: lo verificado

Leído en la documentación oficial el 2026-12-29. Nada de esto se probó en un equipo.

- **En Excel para Mac, Power Query importa** CSV, libros de Excel, XML, JSON, OData y listas de SharePoint. No trae PostgreSQL, ODBC ni páginas web ([orígenes por versión](https://support.microsoft.com/en-us/office/power-query-data-sources-in-excel-versions-e9332067-8e49-46fc-97ff-f2e1bfa0cb16)). Sobre SQL Server, las dos páginas oficiales no coinciden. — Confirmado; resuelve las tres versiones que había en los documentos y respalda que la prueba de Excel use CSV
- **Excel para la web no actualiza un libro guardado en una nube de terceros** (misma página). Un libro que se actualice sin abrir el escritorio exige OneDrive o SharePoint, y las entregas de hoy están en Drive. — Confirmado
- **Power Automate no refresca Power Query:** el paso responde que terminó sin haber actualizado. — Confirmado; ya estaba en la [plataforma de datos](plataforma-de-datos/README.md)
- **Microsoft Graph no edita celdas sin un usuario,** pero sí permite subir o reemplazar el archivo completo con permisos de aplicación. Encaja con generar el libro en el programa y subirlo. — Confirmado
- **No existe un conector de QuickBooks Online en Power Automate.** — Confirmado
- **API de QuickBooks:** no tiene permiso de solo lectura; lo ya asentado en una cuenta se lee con el reporte del libro mayor filtrado por cuenta ([referencia](https://developer.intuit.com/app/developer/qbo/docs/api/accounting/report-entities/generalledger)); los tokens tienen un tope de cinco años y exigen prever la reconexión. — Confirmado
- **Automatizar la pantalla de QuickBooks:** el proveedor no respondió esa pregunta, y sus términos para desarrolladores prohíben los medios automatizados no autorizados. — Por confirmar
- **Se resuelve solo con una prueba:** Excel para Mac contra Azure SQL, y si las bibliotecas que generan el libro conservan las consultas de Power Query.

## Qué se puede avanzar ya

Nada de esto necesita respuesta de nadie. Todo usa datos inventados y no toca cuentas reales.

| # | Qué | Proceso | Tipo |
|---|---|---|---|
| A1 | Pruebas de las ocho propiedades con dos cortes sucesivos | 1 | Pruebas |
| A2 | Registro del último corte válido y control de cobertura | 1 | Código |
| A3 | Almacén de decisiones por movimiento | 1 | Código |
| A4 | Comparador contra un reporte inventado con la forma del real | 1 | Código |
| A5 | Las [correcciones ya anotadas](plataforma-de-datos/README.md#qué-falta-para-operar) | 1 y cruce | Código |
| A6 | Comprobación automática del contrato de columnas entre el exportador y Power Query | Compartido | Pruebas |
| A7 | Un solo disparador por tarea y cuenta | Compartido | Código; espera una [decisión abierta](../00-decisiones.md#abiertas) |
| A8 | Cuenta en la llave de la memoria y una sola tabla de decisión | 4 | Código |
| A9 | Completar el modelo de datos con las entidades que faltan | 3 y 4 | Documento |
| A10 | Cuadro de cobertura por compañía y cuenta, y forma del reporte | 2 | Documento |
| A11 | Completar la trazabilidad de columnas de los libros | Todos | Documento |
| A12 | Inventario lógico de cuentas, con filas inventadas | Compartido | Documento |
| A13 | Prueba guiada en Excel | Compartido | Necesita a una persona frente al equipo |

**Límite del método.** Los procesos 2 y 3 están en la fase 1. Su trabajo aquí es de documentos. Un laboratorio con código antes de validar el modelo necesita una decisión expresa de la responsable del proyecto, como la del proceso 1 del 22 de diciembre.

## Qué depende de cada quien

```mermaid
flowchart LR
    pruebasRecibos["Ocho propiedades con datos inventados"]
    piezasComunes["Cortes, cobertura y decisiones"]
    contratoColumnas["Contrato de columnas"]
    exportacionReal["Exportación real y reporte (falta TI-1.1)"]
    modoSombra["Recibos en modo sombra"]
    cruceFacturas["Cruce con facturas (falta P-19)"]
    baseComun["Fuente común (falta P-69)"]
    pruebaExcel["Prueba en Excel (falta P-70)"]
    definicionGerente["Definición de sin categorizar (falta G-2.1)"]
    reporteQuickbooks["Reporte de QuickBooks (falta P-51)"]
    modeloInventario["Modelo de inventario completo"]
    registroActivos["Registro de activos (falta TI-3.2)"]
    tablaPuntos["Tabla de decisión de puntos"]
    comparadorPuntos["Comparador de puntos (falta P-45)"]
    pruebasRecibos -->|"Prepara"| modoSombra
    piezasComunes -->|"Sostiene"| modoSombra
    exportacionReal -->|"Alimenta"| modoSombra
    modoSombra -->|"Habilita"| cruceFacturas
    modoSombra -->|"Informa"| baseComun
    contratoColumnas -->|"Prepara"| pruebaExcel
    definicionGerente -->|"Decide la vía"| reporteQuickbooks
    baseComun -->|"Recibe"| reporteQuickbooks
    modeloInventario -->|"Define"| registroActivos
    baseComun -->|"Recibe"| registroActivos
    tablaPuntos -->|"Define"| comparadorPuntos
    baseComun -->|"Recibe"| comparadorPuntos
```

| De quién | Qué | Código |
|---|---|---|
| Project Manager | Validar cada modelo con tres a cinco casos reales | PM-1.1, PM-2.1, PM-3.1, PM-4.1 |
| Project Manager | Una exportación real y su reporte del mismo día | R10 |
| Project Manager | Significado de colores y notas; completar la tabla D | PM-1.3, P-54 |
| Project Manager | Los libros del mismo día, con fórmulas y colores | Pedido del 2026-12-29 |
| Project Manager | Los programas y las reglas que nombran sus skills; cómo se arma la pestaña de puntos | PM-3.2 (recibida en parte), PM-4.2 |
| Project Manager | De quién es cada cuenta de millas | P-45, P-46 |
| Project Manager | Licencias, equipos y dónde se guardan los archivos | P-70 |
| Tecnología | Diccionario de la exportación e identificador estable | TI-1.1, P-47 |
| Tecnología | Cuándo sale el reporte propio del ERP | TI-1.2 |
| Tecnología | Qué expone el MCP y en qué versión | P-05, P-20 |
| Tecnología | Si el ERP será la fuente común y si asume el inventario | P-69, TI-3.2 |
| Gerencia | Qué cuenta como «sin categorizar» | G-2.1 |
| Gerencia | Datos de la empresa en servicios externos | P-03 |
| Gerencia | Umbrales de aceptación | P-19 |

Los códigos están en [qué necesitamos de cada reporte](../02-entendimiento/requisitos-por-reporte.md) y en las [preguntas abiertas](../01-contexto/preguntas-abiertas.md).

**Sobre el pedido del 29 de diciembre al Project Manager.** No hace falta un pedido nuevo: ese pedido cubre los archivos, y la respuesta llegó en parte. Quedan fuera siete definiciones que no son archivos, casi todas ya codificadas (PM-1.3, PM-3.3, PM-4.3), y ocho precisiones sobre licencias que completan la P-70.

## Hoja de ruta

Las etapas de operación siguen siendo las de la [plataforma de datos](plataforma-de-datos/README.md#etapas): la primera que llega a operación es el recuento de recibos con una exportación real. Lo que sigue es el trabajo que se hace mientras tanto.

| Orden | Tarea | Depende de | Entregable | Se da por hecha cuando |
|---|---|---|---|---|
| 1 | Pruebas de las ocho propiedades del proceso 1 | Nada | Pruebas en la suite | Cada propiedad tiene una prueba que pasa o un fallo registrado. **Hecho el 2026-12-29** para las cinco que el código permite probar; la 4 y la 8 esperan las tareas 2 y 3 |
| 2 | Cortes, cobertura y decisiones | Nada | Código y pruebas | Un corte incompleto no reemplaza al anterior, y una decisión sobrevive a dos cortes. **Hecho el 2026-12-31** |
| 3 | Comparador con el reporte del Project Manager | Nada para construirlo | Código y pruebas | Explica cada diferencia, fila por fila, con datos inventados. **Hecho el 2026-12-31** |
| 4 | Contrato de columnas | Nada | Prueba en la suite | La prueba falla si la consulta y el exportador difieren |
| 5 | Modelos de los procesos 2, 3 y 4, puestos al día | Nada para el borrador | Documentos | Cada contradicción de esta auditoría queda resuelta o registrada |
| 6 | Un solo disparador | Decisión sobre el calendario | Código y pruebas | Dos pedidos con la misma clave devuelven el mismo trabajo |
| 7 | Recibos en modo sombra | Exportación real y reporte del mismo día | Comparación por movimiento | Coincide con el reporte del Project Manager, o cada diferencia queda explicada |
| 8 | QuickBooks, inventario y puntos | Su fuente resuelta y su modelo validado | Un reporte por proceso | Cumple el umbral que fije la Gerencia (P-19) |

## Diagramas

| Diagrama | Dónde está |
|---|---|
| Arquitectura general | [Orquestación](../05-orquestacion/README.md#2-arquitectura) |
| Los cuatro procesos prioritarios | El modelo automatizado de cada proceso |
| Entidad-relación | [Modelo de datos](plataforma-de-datos/1-modelo-de-datos.md). Faltan las entidades del proceso 3 |
| Descarga de una cuenta | [Orquestación](../05-orquestacion/README.md) y [registro de credenciales](../05-orquestacion/registro-de-credenciales.md) |
| Integración entre n8n, el agente y el servicio | [Orquestación](../05-orquestacion/README.md). Falta reflejar el disparador único |
| Sincronización | [Sincronización](plataforma-de-datos/2-sincronizacion.md). Falta el tramo de Power Query y Excel |
| Errores y recuperación | Por hacer |
| Dependencias | [En esta nota](#qué-depende-de-cada-quien) |

## Qué falta

- [ ] Responsable del proyecto: decidir si los procesos 2 y 3 admiten laboratorio antes de validar el modelo.
- [ ] Responsable del proyecto: aclarar cuál de las dos decisiones del 21 de diciembre se reabre para la exportación real.
- [ ] Responsable del proyecto: registrar en la bitácora, con fecha y texto, el pedido de la Gerencia sobre autonomía y herramientas del mercado.
- [ ] Gerencia: responder G-2.1.
- [ ] Project Manager: completar la entrega del 2026-12-29: el libro de categorización que usan las skills, sus programas y reglas, y las pestañas de compras y de puntos.
- [ ] Tecnología: responder TI-1.1 y P-69.
- [ ] Probar en un equipo lo que la documentación no resuelve: Excel para Mac contra Azure SQL y las consultas de Power Query en un libro generado.
