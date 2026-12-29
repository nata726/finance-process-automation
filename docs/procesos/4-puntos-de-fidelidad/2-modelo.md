---
tipo: modelo
estado: borrador — propuesta sin validar
fecha: 2026-12-23
tarea: T6
vigencia: vigente
---

# T6 — Revisión de millas y puntos de los vuelos: modelo

**Estado:** borrador — propuesta sin validar · **Fecha:** 2026-12-23 (versión anterior: 2026-12-14)

> **Aviso.**
> - **Desviación del método, registrada:** T6 sigue en la fase 1. Este modelo se redacta antes de cerrarla para validar el entendimiento y el modelo en la misma ronda de mensajes con Daniel (plan de validación, decisión de Natalia del 2026-12-11). La desviación queda pendiente de anotar en la [bitácora](../../00-bitacora.md).
> - Modela el **proceso actual** con lo observado el 2026-12-09. Lo que Daniel le pediría a un agente (capa B) y las hipótesis de la investigación (capa C) solo entran como huecos o supuestos, y van marcados.
> - **Desde el 2026-12-23**, el proceso actual es el del paso a paso de la sesión del 2026-12-21 (sección 1.1). La versión del 14 se conserva (sección 1.2), y las reglas y controles que el 21 contradice llevan una nota «Contraste con el 21» (tablas 3.1 a 3.3, tabla nueva 3.5 y secciones 4.1 a 4.5).
> - El modelo futuro propuesto el 2026-12-16 está en la [sección 7](#7-modelo-futuro-propuesta). Es anterior al paso a paso del 21 y hay que revisarlo contra él.
> - El entendimiento, las dudas D-T6-xx y las preguntas P-T6-xx están en [1-entendimiento.md](1-entendimiento.md).
> - No hay cifras ni identificadores reales. Los ejemplos son sintéticos: VF-nn es un vuelo ficticio; «miembro B», un miembro del equipo ficticio.

**Fuentes y etiquetas:** las mismas del [entendimiento](1-entendimiento.md): `[S mm:ss]` para la sesión del 2026-12-09, `[R mm:ss]` para la reunión de arranque, `[LLC Lnn]` para la guía de la LLC, que no se versiona, `[V mm:ss]` para la grabación de la sesión del 2026-12-21 y `[H n]` para las hojas del documento de capturas comentadas. Los pedidos PM-4.n, TI-4.n y G-4.n, los dolores (Dolor 1 a Dolor 7) y las claves de los comercios se explican en «Cómo leer» del entendimiento. Etiquetas: **Explícito**, **Inferido** y **Por confirmar**.

## 1. Modelo de proceso (proceso actual)

### 1.1 Versión del 2026-12-23: el paso a paso de la sesión del 21

**Disparador:** el correo del Gerente que pide el reporte de puntos [V ≈ 48:00, pantalla] — Explícito (pantalla); la frecuencia, Por confirmar (P-T6-02). **Actores:** Daniel (Project Manager), su asistente de escritorio, su asistente del navegador y el Gerente; el equipo de TI no interviene hoy. **Cierre:** la pestaña `Loyalty Programs` del libro de categorización, impresa como reporte; todavía no se ha enviado [V 1:00:45], [V 1:09:59] — Explícito.

Es el nivel analítico del diagrama descriptivo del [entendimiento](1-entendimiento.md#paso-a-paso-de-la-sesión-del-21): desglosa el repaso por fila, el ingreso con sus caminos de error y la búsqueda por tiquete. Qué filas se buscan remite a la tabla 3.5, para no dibujar la cascada de decisiones. Lo que no se vio lleva `(falta …)` con el pedido que lo resuelve.

```mermaid
flowchart TB
    subgraph carrilGerente ["Gerente"]
        inicio(["Pedir el reporte de puntos"])
        fin(["Recibir el reporte de puntos"])
    end
    subgraph carrilEscritorio ["Asistente de escritorio"]
        armarPestana["Armar Loyalty Programs desde CC - Bank T (falta PM-4.2)"]
    end
    subgraph carrilLibro ["Libro de categorización"]
        pestana[("Loyalty Programs")]
        anotarNo["Anotar No en Points & Rewards"]
        anotarSi["Anotar el tiquete con puntos (falta PM-4.3)"]
    end
    subgraph carrilPM ["Project Manager"]
        decFila{"¿Queda una fila sin repasar?"}
        clasificarFila["Clasificar la fila con la tabla 3.5"]
        decBuscar{"¿La fila se busca?"}
        marcarFila["Marcar N/A - Personal o descartar"]
        apartar["Apartar el tiquete para buscarlo"]
        pasarTiquetes["Pasar los tiquetes al asistente del navegador"]
        llenarClave["Llenar la clave del sitio"]
        resolverCaptcha["Tomar el control y resolver el captcha"]
        decPaso{"¿El sitio dejó pasar?"}
        imprimir["Imprimir la pestaña (falta G-4.1)"]
    end
    subgraph carrilNavegador ["Asistente del navegador"]
        buscarCorreo["Buscar los tiquetes en el correo y en los reportes de gastos"]
        abrirSitio["Abrir el sitio de la aerolínea"]
        decSesion{"¿La sesión del sitio cerró?"}
        dejarFormulario["Dejar el formulario de ingreso"]
        pedirCaptcha["Pedir permiso para resolver el captcha"]
        leerCodigo["Leer el código de verificación y entrar"]
        decTiquete{"¿Queda un tiquete por buscar?"}
        buscarCuenta["Buscar el tiquete en la cuenta de empresa"]
        decAparece{"¿Aparece el tiquete?"}
    end
    subgraph carrilSistemas ["Aerolínea y correo"]
        sitio[("Sitio de la aerolínea, cuenta de empresa")]
        correo[("Correo con el código")]
    end
    subgraph carrilTI ["Equipo de TI"]
        decidirTI["Decidir el uso del código y de la cuenta (falta TI-4.1)"]
    end
    inicio --> armarPestana
    armarPestana --> pestana
    pestana --> decFila
    decFila -->|"Sí"| clasificarFila
    clasificarFila --> decBuscar
    decBuscar -->|"No"| marcarFila
    marcarFila --> decFila
    decBuscar -->|"Sí"| apartar
    apartar --> decFila
    decFila -->|"No"| pasarTiquetes
    pasarTiquetes --> buscarCorreo
    buscarCorreo --> abrirSitio
    abrirSitio -.->|"Abre"| sitio
    abrirSitio --> decSesion
    decSesion -->|"Sí"| dejarFormulario
    dejarFormulario --> llenarClave
    llenarClave --> pedirCaptcha
    pedirCaptcha --> resolverCaptcha
    resolverCaptcha --> decPaso
    decPaso -->|"No: recargar y reintentar"| resolverCaptcha
    decPaso -->|"Sí"| leerCodigo
    leerCodigo -.->|"Lee el código"| correo
    leerCodigo -.->|"Pendiente de decidir"| decidirTI
    leerCodigo --> decTiquete
    decSesion -->|"No"| decTiquete
    decTiquete -->|"Sí"| buscarCuenta
    buscarCuenta -.->|"Consulta la cuenta"| sitio
    buscarCuenta --> decAparece
    decAparece -->|"No"| anotarNo
    decAparece -->|"Sí"| anotarSi
    anotarNo --> decTiquete
    anotarSi --> decTiquete
    decTiquete -->|"No"| imprimir
    imprimir --> fin
```

El diagrama tiene 28 nodos, un inicio y un fin, y pasa el revisor de Mermaid del proyecto con 0 errores. Difiere del lienzo del proceso 4 en una cosa: el lienzo pone el ingreso dentro del bucle por tiquete, y aquí va antes, porque el 21 los cuatro tiquetes se pasaron juntos y el ingreso se hizo una vez [H 17], [V 1:06:54–1:09:59]. — Explícito. Si la sesión aguanta entre tiquetes en otras corridas: Por confirmar.

**Pasos del 21 y qué cambia frente a la versión del 14**

| Paso del 21 | Carril | Qué cambia frente a la versión del 14 | Fuente | Etiqueta |
|---|---|---|---|---|
| Inicio: el Gerente pide el reporte | Gerente | Antes, el disparador era una tarea del correo del día, sin saber cuál | [V ≈ 48:00, pantalla] | Explícito (pantalla) |
| 1. Armar `Loyalty Programs` | Asistente de escritorio | Nuevo. La entrada ya no son las reservas de la agencia de viajes en línea, sino una pestaña con todos los cargos de viaje de las tarjetas | [V 1:00:45], [H 17] | Explícito. Quién la arma: Inferido |
| 2. Repasar fila por fila | Project Manager | Cambia el primer filtro: antes era «¿el cargo tiene reserva en la agencia?»; ahora es personal, proveedor y valor previo (tabla 3.5) | [V 1:03:14] | Explícito; el valor previo, Inferido |
| 3. Buscar en el correo | Asistente del navegador | Nuevo | [H 18] | Explícito |
| 4. Abrir el sitio | Aerolínea y correo | Antes, Daniel entraba a mano a la cuenta de empresa; ahora la abre el asistente | [V 1:06:54] | Explícito |
| 5. Clave y captcha | Project Manager | Antes no se dibujaba el captcha. Ahora es el único paso humano del ingreso, con un camino de error | [V 1:07:08–1:09:55] | Explícito |
| 6. Código y búsqueda | Asistente del navegador | Antes, el código era una espera de Daniel («pedir código»); ahora, según él, lo lee el asistente | [V 1:09:59] | Explícito como lo cuenta Daniel (TI-4.1) |
| 7. Anotar | Project Manager, en el libro | Antes no se anotaba nada; ahora se anota «No» | [H 18] | Explícito |
| 8. Imprimir | Project Manager | Nuevo. Antes, el cierre era un vuelo «chequeado» sin registro; ahora es la pestaña impresa, aún sin enviar | [V 1:09:59] | Explícito |
| Ya no aparecen | — | La cuenta personal del viajero, el programa de otra aerolínea y la búsqueda en la agencia de viajes en línea no se usaron el 21. Siguen en la versión del 14 hasta que Daniel diga si se abandonaron | [V 1:03:14] | Por confirmar (PM-4.1, PM-4.3) |

**Caminos de error, esperas y plazos del 21**

| Camino | Qué lo dispara | Qué se hace | Fuente | Etiqueta |
|---|---|---|---|---|
| Sesión cerrada | El sitio cerró la sesión anterior | El asistente deja el formulario y Daniel llena la clave | [V 1:06:54] | Explícito |
| Captcha | El sitio pide confirmar que quien entra es una persona | El asistente pide permiso para resolverlo; Daniel toma el control y lo resuelve | [V 1:08:02–1:08:30] | Explícito |
| Error del sitio | El primer intento falla y vacía los campos | Recargar y reintentar a mano | [V 1:08:49, pantalla] | Explícito |
| Espera del código | El sitio envía un código de verificación al correo | El asistente lo busca y entra. La espera no está medida | [V 1:09:59] | Explícito como lo cuenta Daniel (TI-4.1) |
| Bloqueo desde un servidor | Según Tecnología, el sitio bloquea si detecta que el acceso viene de un servidor | No se probó | [V 1:08:33] | Explícito la advertencia ([P-61](../../01-contexto/preguntas-abiertas.md), TI-4.2) |
| Cargo que no es un pasaje | Un cargo por servicio de la aerolínea entra en el pedido | El asistente no encuentra de qué viaje es | [H 18] | Explícito. Que sea un servicio: Inferido de [LLC L101] |
| Fechas que no coinciden | El asistente y la pestaña dan fechas distintas al mismo tiquete | No se resolvió | [H 17], [H 18] | Por confirmar |
| Tiquetes sin uso | El asistente encuentra tiquetes sin usar de otro viajero | No se vio qué se hace | [H 18] | Por confirmar. Relación con T9: Inferido |
| Tareas ajenas en medio | El asistente pide reactivar sus tareas programadas | Daniel lo aprueba en plena consulta | [H 18] | Explícito (pantalla) |
| Pestaña sin refrescar | Hay cargos de viaje posteriores al corte de la pestaña | No se ve que se actualice | [H 17] | Inferido (PM-4.2) |

### 1.2 Versión del 2026-12-14: la sesión del 2026-12-09

Se conserva sin cambios. Lo que el 21 corrige está en la sección 1.1 y en [Lo que cambió con el paso a paso del 21](1-entendimiento.md#lo-que-cambió-con-el-paso-a-paso-del-21).

**Disparador:** una tarea del correo del día, en la sesión [S 24:58–25:34] — Inferido; el habitual, Por confirmar (P-T6-02). **Actores:** Daniel, el asistente de IA de Daniel y los titulares de las cuentas, que reciben los códigos. **Cierre:** el vuelo queda «chequeado» sin que se anote nada [S 39:26] — Explícito.

El diagrama repite el tramo central «por cada vuelo». Las decisiones sobre qué entra, dónde buscar y qué resultado dar remiten a las tablas de la sección 3, para no dibujar cascadas ([metodología](../../00-metodologia.md), «Convenciones de notación»).

```mermaid
flowchart TB
    subgraph carrilDaniel ["Daniel"]
        inicio(["Inicio"])
        recibirEncargo["Recibir el encargo (falta P-T6-02)"]
        abrirSesion["Iniciar sesión en Expedia"]
        pedirRevision["Pedir revisión al asistente"]
        decQuedan{"¿Quedan vuelos por revisar?"}
        decAlcance{"¿Entra en T6 según tabla 3.1?"}
        sacarDeT6["Sacar de T6 o derivar a T9"]
        elegirCuenta["Elegir cuenta con tabla 3.2"]
        decAcceso{"¿Hay acceso a la cuenta?"}
        pedirAcceso["Pedir código o autorización (falta P-T6-08)"]
        buscarVuelo["Buscar vuelo por fecha y recorrido"]
        decAparece{"¿Aparece el vuelo?"}
        decOtraCuenta{"¿Queda otra cuenta según 3.2?"}
        clasificarResultado["Clasificar resultado con tabla 3.3"]
        decConfirmado{"¿Resultado confirmado?"}
        darChequeado["Dar vuelo por chequeado (falta P-T6-04)"]
        actuarSinPuntos["Actuar sin puntos (falta P-T6-03)"]
        fin(["Fin"])
    end
    subgraph carrilAsistente ["Asistente de IA de Daniel"]
        recorrerViajes["Recorrer viajes y recibos"]
        informarNuevas["Informar reservas nuevas"]
    end
    subgraph carrilSistemas ["Sistemas"]
        expedia["Expedia"]
        cuentaPrograma["Cuenta del programa"]
        correoTitular["Correo del titular"]
    end
    inicio --> recibirEncargo
    recibirEncargo --> abrirSesion
    abrirSesion --> pedirRevision
    pedirRevision -->|"Da acceso al navegador"| recorrerViajes
    recorrerViajes -.->|"Lee viajes y recibos"| expedia
    recorrerViajes --> informarNuevas
    informarNuevas -->|"Entrega el resumen"| decQuedan
    decQuedan -->|"No"| fin
    decQuedan -->|"Sí"| decAlcance
    decAlcance -->|"No"| sacarDeT6
    sacarDeT6 --> decQuedan
    decAlcance -->|"Sí"| elegirCuenta
    elegirCuenta --> decAcceso
    decAcceso -->|"No"| pedirAcceso
    pedirAcceso -.->|"Espera el código"| correoTitular
    pedirAcceso --> buscarVuelo
    decAcceso -->|"Sí"| buscarVuelo
    buscarVuelo -.->|"Consulta actividad"| cuentaPrograma
    buscarVuelo --> decAparece
    decAparece -->|"Sí"| clasificarResultado
    decAparece -->|"No"| decOtraCuenta
    decOtraCuenta -->|"Sí"| elegirCuenta
    decOtraCuenta -->|"No"| clasificarResultado
    clasificarResultado --> decConfirmado
    decConfirmado -->|"Sí"| darChequeado
    darChequeado --> decQuedan
    decConfirmado -->|"No"| actuarSinPuntos
    actuarSinPuntos --> decQuedan
```

El diagrama tiene 23 nodos, un inicio y un fin, y pasa el revisor de Mermaid del proyecto con 0 errores. Generaliza el paso a paso de la sección 3.5 del [entendimiento](1-entendimiento.md) a un vuelo cualquiera; lo que no se observó lleva `(falta P-T6-xx)`.

**Caminos de error, esperas y plazos**

| Camino | Qué lo dispara | Qué se hace hoy | Fuente | Etiqueta |
|---|---|---|---|---|
| Cargo sin reserva en Expedia | El asistente no encuentra reserva para el cargo | Daniel lo descarta si no es un vuelo | [S 37:07–37:23] | Explícito. Las compras directas: Por confirmar (P-T6-07) |
| Reserva de hotel en el resumen | El asistente informa también hoteles | No se vio | [S 36:52] | Por confirmar (P-T6-14) |
| Vuelo cancelado | El itinerario lo muestra cancelado | Pasa a T9 | [S 45:01] | Inferido (D-T6-13) |
| Código enviado al correo de una persona | La cuenta de empresa pide siempre un código | Esperar el código o la autorización; la espera no está medida | [S 31:01–31:26], [S 38:32] | Explícito como obstáculo |
| Contraseña no guardada | El programa de la aerolínea pide credenciales | Pedirlas a alguien | [S 43:23] | Explícito como necesidad; no se ejecutó |
| Sesión de Expedia caducada | — | No se sabe | — | Por confirmar (P-T6-16) |
| Vuelo todavía sin acreditar | Poco tiempo desde el vuelo | Miki propuso esperar alrededor de una semana | [R 45:22] | Por confirmar (P-T6-03, P-T6-M03) |
| Vuelo sin puntos | No aparece en ninguna cuenta | No se observó | — | Por confirmar (P-T6-03) |
| Resultado sin registro | Nada queda anotado | El vuelo se da por chequeado | [S 39:26] | Explícito |

## 2. Modelo de datos

### 2.1 Cargo de vuelo (Excel financiero, pestaña de tarjetas de Inflight LLC)

| Campo | Origen | Tipo | Obligatoriedad | Regla de calidad | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Fecha de la transacción | CSV del banco, cargado por T4 | Fecha | Obligatorio | Dentro del periodo que se revisa | [LLC L126] | Explícito la columna. Su uso en T6: Inferido |
| Descripción del comercio | CSV, por T4 | Texto | Obligatorio | Permite reconocer la aerolínea o Expedia | [LLC L126], [S 26:22] | Inferido |
| Importe | CSV, por T4 | Número | Obligatorio | Nunca se copia al repositorio. Un cargo pequeño de aerolínea puede no ser un pasaje | [LLC L126], [S 16:30] | Explícito |
| Titular y tarjeta | T4, por la tabla de titulares | Código | Obligatorio para RC-9 | Debe existir en la tabla de titulares; en los documentos, solo el rol | [LLC L126] | Inferido |
| Categoría contable | T4 | Enumerado | Obligatorio | American Airlines: pasajes aéreos o servicios de viaje, nunca transporte terrestre | [LLC L101] | Explícito |
| Action | Nadie, hoy | Texto | Hoy vacía | Ninguna escrita | [LLC L76], [LLC L126] | Explícito que queda vacía. Su uso: Por confirmar (H-T6-03) |
| Points & Rewards | Nadie, hoy | Texto o número | Hoy vacía | Ninguna escrita | [LLC L76], [LLC L126] | Explícito que queda vacía. Su uso: Por confirmar (H-T6-03) |

### 2.2 Reserva de Expedia (viajes, recibo y resumen del asistente)

| Campo | Origen | Tipo | Obligatoriedad | Regla de calidad | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Estado | Sección de viajes | Enumerado: reservado, pasado, cancelado | Obligatorio | Cancelado → T9 (R-T6-01) | [S 28:59], [S 45:01] | Explícito |
| Tipo de reserva | Resumen del asistente | Enumerado: vuelo, hotel | Obligatorio | — | [S 36:52] | Explícito |
| Aerolínea | Recibo | Texto | Obligatorio | Coincide con el comercio del cargo | [S 29:57] | Explícito el campo. La regla: Inferido |
| Número de ticket | Recibo | Identificador | Obligatorio | Nunca va al repositorio | [S 29:57] | Explícito |
| Número de itinerario | Recibo | Identificador | Obligatorio | Nunca va al repositorio | [S 29:57–30:15] | Explícito |
| Viajero | Recibo | Persona | Obligatorio | En los documentos, solo el rol | [S 30:15] | Explícito |
| Recorrido | Recibo | Texto: origen y destino | Obligatorio | Coincide con la actividad del programa | [S 30:15], [S 39:26] | Explícito |
| Fecha del vuelo | Recibo y resumen | Fecha | Obligatorio | Clave para buscar en el programa | [S 36:52], [S 39:26] | Explícito |
| Importe | Resumen | Número | Obligatorio | Nunca va al repositorio | [S 36:52] | Explícito |
| Número de viajero frecuente | Desconocido | Identificador | Desconocida | — | — | Por confirmar (H-T6-01) |
| Marca de «ya revisada» | Registro del asistente | Desconocido | Desconocida | Evita revisar dos veces | [S 36:39] | Explícito que existe. Contenido: Por confirmar (H-T6-02) |

### 2.3 Cuenta de programa de fidelidad

| Campo | Origen | Tipo | Obligatoriedad | Regla de calidad | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Programa y aerolínea | Lista de Daniel | Texto | Obligatorio | Producto exacto, no el nombre de la reunión | [R 47:42–48:08] | Explícito que la lista existe. Contenido: Por confirmar (H-T6-08) |
| Titularidad | Lista de Daniel | Enumerado: empresa, persona | Obligatorio | Separar por entidad (RG-07) | [S 38:16], [R 48:08] | Explícito |
| Administrador | Lista de Daniel | Rol | Obligatorio | Solo el rol | [S 38:16] | Explícito para la cuenta de empresa en American Airlines |
| Forma de acceso | Práctica de Daniel | Enumerado: código al correo, contraseña guardada, autorización del titular | Obligatorio | Nunca se guardan ni se piden credenciales (RG-06) | [S 31:01–31:26], [S 38:32], [S 42:11–43:23] | Explícito |
| Destino del código | Desconocido | Rol | Obligatorio | — | [S 31:26] | Explícito que llega al correo de una persona. De quién: Por confirmar (H-T6-05) |

### 2.4 Actividad del programa (por vuelo)

| Campo | Origen | Tipo | Obligatoriedad | Regla de calidad | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Fecha | Programa | Fecha | Obligatorio | Igual a la fecha del vuelo | [S 39:26] | Explícito |
| Recorrido | Programa | Texto | Obligatorio | Igual al del recibo | [S 39:26] | Explícito |
| Puntos | Programa | Número | Opcional (RC-10) | Nunca va al repositorio | [S 39:26], [S 44:35] | Explícito |
| Estado de acreditación | Desconocido | Enumerado | Desconocida | — | — | Por confirmar (H-T6-06) |

### 2.5 Resultado por vuelo (hoy no se guarda)

> **Contraste con el 21.** Ya se guarda una parte: la columna `Points & Rewards (CC tab)` de la pestaña `Loyalty Programs` lleva «No», «N/A - Personal» o «Exp», sin cuenta, programa ni fecha [H 17], [H 18]. — Explícito. Si el valor pasa a la columna `Points & Rewards` de `CC - Bank T` [LLC L126]: Por confirmar (PM-4.3).

| Campo | Origen | Tipo | Obligatoriedad | Regla de calidad | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Canal de compra | Daniel | Enumerado: Expedia, directo | Obligatorio | — | [S 40:37] | Explícito |
| Generó puntos | Daniel, con la tabla 3.3 | Enumerado: confirmado, pendiente de acceso, pendiente de acreditación, sin puntos | Obligatorio | Lo decide la cuenta del programa, no un acumulado interno [R 47:50] | [S 40:37], [S 44:35] | Explícito el sí o no. Los estados intermedios: Inferido |
| Cuenta donde aparece | Daniel | Enumerado: empresa, personal | Obligatorio | — | [S 39:26] | Inferido |
| Cantidad de puntos | Programa | Número | Opcional | Nunca va al repositorio | [S 44:35] | Explícito |
| Dónde se anota y quién lo recibe | Desconocido | — | — | — | [S 39:26] | Por confirmar (H-T6-04) |

### 2.6 Claves de cruce

| Cruce | Clave que se vio | Clave candidata | Fuente | Etiqueta | Hueco |
|---|---|---|---|---|---|
| Cargo ↔ reserva de Expedia | Daniel indicó el cargo por su importe y el asistente lo buscó | Importe y fecha; número de ticket | [S 29:57], [S 37:07] | Explícito el uso del importe. La clave: Inferido | H-T6-07 |
| Reserva ↔ cuenta del programa | Viajero y aerolínea | Titular de la tarjeta (RC-9); número de viajero frecuente | [S 30:32], [S 41:18], [S 41:46] | Explícito el viajero. Lo demás: Por confirmar | H-T6-01 |
| Reserva ↔ actividad del programa | Fecha del vuelo y recorrido | — | [S 39:26] | Explícito | — |
| Cargo ↔ titular | Columnas de titular y de tarjeta | — | [LLC L126] | Inferido | — |
| Reserva ↔ cancelación (T9) | Estado en el itinerario | — | [S 45:01] | Explícito | — |

### 2.7 Huecos de datos

| ID | Hueco | Efecto | Pregunta |
|---|---|---|---|
| H-T6-01 | Qué número de viajero frecuente lleva cada reserva, quién lo pone y si se ve en el recibo | Podría decidir la cuenta mejor que la tarjeta | P-T6-06 |
| H-T6-02 | Dónde guarda el asistente lo ya revisado y qué guarda | Riesgo de revisar dos veces o de saltar reservas | P-T6-11 |
| H-T6-03 | Para qué sirven las columnas «Action» y «Points & Rewards» y quién las llena | Posible destino del resultado | P-T6-04 |
| H-T6-04 | Dónde se anota el resultado y quién lo recibe | Sin registro no hay seguimiento ni historial | P-T6-04 |
| H-T6-05 | A quién llega el código de la cuenta de empresa y quién autoriza entrar a una cuenta personal | Esperas y control de acceso | P-T6-08 |
| H-T6-06 | Qué estados muestra la actividad de cada programa: acreditado, pendiente u otros | Criterio de «confirmado» | P-T6-03; caso T6-B |
| H-T6-07 | Clave del cruce entre cargo y reserva | Errores de asociación | P-T6-07 |
| H-T6-08 | Lista de programas, titularidad y administrador | Dónde buscar | P-T6-09 |
| H-T6-09 | Estructura del registro de usuarios, sin sus datos | Riesgo de credenciales (RG-06) | P-T6-13 |
| H-T6-10 | Si los correos de reserva sirven como fuente | Otra vía para saber qué revisar | P-T6-12 |

## 3. Modelo de reglas

**Entidades:**
- **LLC:** vuelos pagados con tarjetas de Inflight LLC y su programa de empresa. Es el alcance inicial (D4) [R 51:19].
- **PER:** cuentas personales de puntos, del socio o de otros miembros del equipo. D4 las deja para después, pero hoy se revisan [S 38:32–39:26] (D-T6-08).
- Ninguna regla se generaliza a otras entidades, como Droneview, 36PP o las entidades personales del socio, sin validarla.

**Regla por defecto:** cada tabla termina en «SIN CLASIFICAR → revisión manual», de prioridad mínima ([metodología](../../00-metodologia.md), «Tablas de decisión»). Es aporte del método, no algo que Daniel dijera.

### 3.1 Qué entra en la revisión

**Entradas**

| Entrada | Tipo | Valores posibles | Fuente |
|---|---|---|---|
| E1 ¿Hay reserva en Expedia para el cargo? | Booleano | Sí; no | [S 37:07–37:23] |
| E2 Tipo de reserva | Enumerado | Vuelo; hotel | [S 36:52] |
| E3 Estado del vuelo | Enumerado | Vigente o volado; cancelado | [S 28:59], [S 45:01] |
| E4 ¿El cargo es un pasaje? | Enumerado | Sí; no; dudoso | [S 16:30], [S 37:23] |

**Política de resolución: Prioridad.** Gana la regla de prioridad más alta; 1 es la más alta. Se excluye antes de incluir, para no esperar puntos de lo que no los genera. — Inferido

| ID | Prioridad | Entidad | Condición | Salida | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| R-T6-01 | 1 | LLC | E3 = cancelado | Fuera de T6: pasa a T9 | VF-01, cancelado por quien lo compró, no se busca en ningún programa | [S 45:01–45:28] | Inferido (D-T6-13) |
| R-T6-02 | 2 | LLC | E1 = no y E4 = no | Fuera de T6: el cargo no es un vuelo | Un cargo pequeño de una aerolínea, sin reserva en Expedia, resulta ser un cargo por servicio | [S 16:30], [S 37:23] | Explícito |
| R-T6-03 | 3 | LLC | E1 = sí y E2 = hotel | Fuera de T6 por ahora | Una reserva ficticia de hotel en el resumen del asistente no se revisa | [S 36:52], [R 47:26] | Por confirmar (D-T6-09) |
| R-T6-04 | 4 | LLC | E1 = sí, E2 = vuelo y E3 = vigente o volado | Entra: elegir la cuenta con la tabla 3.2 | VF-02, comprado por Expedia, entra en la revisión | [S 30:15] | Explícito |
| R-T6-05 | 5 | LLC | E1 = no y E4 = sí | Entra como compra directa; cómo se revisa es un hueco (H-T6-16) | VF-03, comprado en la web de la aerolínea con una tarjeta de la empresa | [R 48:08] | Por confirmar (D-T6-06) |
| R-T6-99 | Mínima | — | No aplica ninguna regla: E4 = dudoso o falta un dato | SIN CLASIFICAR → revisión manual | Un cargo de una agencia de viajes ficticia, sin reserva identificable | [Metodología](../../00-metodologia.md) | Inferido |

**Contraste con el 21**

- **La entrada cambió.** El 21 no se parte de las reservas de la agencia de viajes en línea, sino de la pestaña `Loyalty Programs`, con todos los cargos de viaje de las tarjetas [V 1:00:45], [H 17]. — Explícito. Las reglas del 21 están en la tabla 3.5.
- **R-T6-04 queda contradicha.** Decía que un vuelo con reserva en la agencia entra en la revisión. El 21, lo comprado por el comercio B se descarta, porque «lo más seguro» es que no dé puntos a la empresa [V 1:03:14] (R-T6-31). — Explícito
- **R-T6-02, en parte.** Un cargo por servicio de la aerolínea entró en la búsqueda: Daniel no sabía qué era y lo buscó igual [V 1:03:14], [H 18]. — Explícito. Hoy esos casos van a buscarse, no a descartarse; la tabla 3.5 los deja en revisión manual (R-T6-99).
- **R-T6-03 se confirma.** Los hoteles se descartan [V 1:03:14] (R-T6-33). — Explícito
- **R-T6-01 no se vio.** La pestaña conserva los vuelos cancelados y reprogramados, con la marca de interno [H 17]; no se vio que se derivaran a T9. — Explícito lo que hay en la pestaña. El trato: Por confirmar (P-T6-15)

### 3.2 Dónde se busca el vuelo

**Entradas**

| Entrada | Tipo | Valores posibles | Fuente |
|---|---|---|---|
| E1 Aerolínea | Enumerado | American Airlines; otra aerolínea sin cuenta de empresa; aerolínea asociada al programa principal | [S 41:46–42:11], [R 48:08] |
| E2 Titular de la tarjeta | Enumerado | El socio; otro miembro del equipo | [S 41:18], [LLC L126] |
| E3 Viajero | Enumerado | El socio; otro miembro del equipo | [S 30:15], [S 30:32] |
| E4 Cuentas ya revisadas sin encontrar el vuelo | Enumerado | Ninguna; empresa; personal; las dos | [S 37:45] |

**Política de resolución: Prioridad.** Las condiciones se excluyen entre sí por E1 y E4, y las dos últimas, además, por E2 y E3. Así, la prioridad solo las ordena frente a la regla por defecto. — Inferido. R-T6-14 y R-T6-15 combinan la práctica observada, que elige por el viajero, con el criterio que Daniel le pondría a un agente, que elige por la tarjeta (RC-9). Por eso solo se aplican cuando titular y viajero coinciden; si no coinciden, el caso va a revisión manual (H-T6-11).

| ID | Prioridad | Entidad | Condición | Salida | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| R-T6-10 | 1 | LLC y PER | E1 = American Airlines y E4 = las dos | No quedan cuentas: resultado con la tabla 3.3, como «no aparece» | VF-04 no aparece en la cuenta de empresa ni en la personal | — | Inferido |
| R-T6-11 | 2 | PER | E1 = otra aerolínea sin cuenta de empresa y E4 = personal | No quedan cuentas: resultado con la tabla 3.3, como «no aparece» | VF-05, de una aerolínea regional, no aparece en el programa del viajero | — | Inferido |
| R-T6-12 | 3 | PER | E1 = otra aerolínea sin cuenta de empresa y E4 = ninguna | Programa de esa aerolínea, cuenta personal del viajero | VF-06 del socio en una aerolínea regional se busca en el programa de esa aerolínea | [S 41:46–42:11] | Explícito para un vuelo del socio. Para otros viajeros: Por confirmar |
| R-T6-13 | 4 | PER | E1 = American Airlines y E4 = empresa | Cuenta personal del viajero en American Airlines | VF-07 no aparece en la cuenta de empresa y se busca en la personal del viajero | [S 37:45] | Explícito como regla de respaldo, descrita para un vuelo del socio. Para otros viajeros: Por confirmar |
| R-T6-14 | 5 | PER | E1 = American Airlines, E2 = socio, E3 = socio y E4 = ninguna | Cuenta personal del socio en American Airlines | VF-08 del socio, pagado con su tarjeta, se busca primero en su cuenta personal | [S 30:32], [S 41:18] | Explícito: práctica por viajero y RC-9 por tarjeta |
| R-T6-15 | 6 | LLC | E1 = American Airlines, E2 = otro miembro, E3 = otro miembro y E4 = ninguna | Cuenta de la empresa en American Airlines | VF-09 del miembro B, pagado con su tarjeta, se busca en la cuenta de empresa | [S 41:18] | Explícito como criterio para un agente. No observado (P-T6-01) |
| R-T6-99 | Mínima | — | No aplica ninguna regla: aerolínea asociada al programa principal, titular y viajero distintos, vuelo del socio no encontrado en su cuenta personal, o falta un dato | SIN CLASIFICAR → revisión manual | VF-10 del miembro B, en una aerolínea asociada, pagado con la tarjeta del socio | [Metodología](../../00-metodologia.md) | Inferido |

**Contraste con el 21**

- **R-T6-12, R-T6-13 y R-T6-14 no se usaron.** El 21 solo se buscó en la cuenta de empresa; las filas personales se marcaron «N/A - Personal» y las otras aerolíneas se descartaron [V 1:03:14]. — Explícito. De una fila personal, Daniel dijo que la revisa «por otro lado»: Por confirmar (H-T6-22). Si la búsqueda en cuentas personales se abandonó: Por confirmar (PM-4.3)
- **R-T6-15, con resultado contrario al esperado.** Los dos tiquetes pagados con la tarjeta de otro titular se buscaron en la cuenta de empresa, como dice la regla, pero no estaban; la última reserva de esa cuenta es de octubre [H 17], [H 18]. — Explícito. La causa: Por confirmar (G-4.2)
- **R-T6-14 contradicha, Inferido.** Dos tiquetes que parecen pagados con la tarjeta del propio titular de la cuenta de aerolínea se buscaron en la cuenta de empresa, no en la personal [H 18]. — Inferido de las iniciales visibles; no se habló en la sesión (H-T6-26)

### 3.3 Resultado del chequeo

Se aplica cuando la tabla 3.2 ya no da otra cuenta, o cuando el vuelo aparece.

**Entradas**

| Entrada | Tipo | Valores posibles | Fuente |
|---|---|---|---|
| E1 ¿Se pudo entrar a la cuenta? | Booleano | Sí; no | [S 31:01–31:26], [S 43:23] |
| E2 ¿Hay una línea de actividad con la fecha y el recorrido del vuelo? | Booleano | Sí; no | [S 39:26] |
| E3 ¿La línea muestra puntos? | Enumerado | Sí; no; no se ve | [S 39:26] |
| E4 Tiempo desde el vuelo frente al margen de espera | Enumerado, con el margen como entrada documentada | Dentro del margen; fuera del margen | [R 45:22]. Valor del margen: lo decide Miki (P-T6-M03) |

**Política de resolución: Prioridad.** Sin acceso no se puede concluir nada; un vuelo que no aparece no se declara «sin puntos» antes del margen. — Inferido

| ID | Prioridad | Entidad | Condición | Salida | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| R-T6-20 | 1 | LLC y PER | E1 = no | Pendiente de acceso: pedir el código o la autorización al titular | La cuenta de VF-11 pide un código que llega al correo del titular A | [S 31:01–31:26], [S 38:32], [S 43:23] | Explícito como necesidad |
| R-T6-21 | 2 | LLC y PER | E2 = sí y E3 = sí | Confirmado: generó puntos (RC-10). La cantidad es opcional | VF-02 aparece con puntos en la fecha del vuelo | [S 39:26], [S 44:35] | Explícito |
| R-T6-22 | 3 | LLC y PER | E2 = no y E4 = dentro del margen | Pendiente de acreditación: revisar más tarde | VF-12 voló hace dos días y todavía no aparece | [R 45:22] | Por confirmar: propuesta de Miki, no observada |
| R-T6-23 | 4 | LLC y PER | E2 = no y E4 = fuera del margen | Sin puntos: avisar a Daniel | VF-13 voló hace un mes y no aparece en ninguna cuenta | [R 45:22] | Por confirmar: propuesta de Miki. Qué hace Daniel: P-T6-03 |
| R-T6-99 | Mínima | — | No aplica ninguna regla, por ejemplo: aparece el vuelo, pero sin puntos visibles | SIN CLASIFICAR → revisión manual | VF-14 aparece en la actividad, sin puntos | [Metodología](../../00-metodologia.md) | Inferido. Criterio de «confirmado»: P-T6-03 |

**Contraste con el 21**

- **Las salidas que se usan son otras.** El 21, la columna de puntos de la pestaña lleva «No», «N/A - Personal» o «Exp», y no los estados de esta tabla [H 17], [H 18]. — Explícito. Los estados de la tabla siguen siendo una propuesta (Inferido).
- **«No» sin margen de espera.** Los cuatro tiquetes se anotaron «No» en cuanto respondió el asistente, sin aplicar un margen como el de R-T6-22 y R-T6-23 [V 1:09:59], [H 18]. — Explícito. Como los vuelos eran de noviembre, el resultado equivale a R-T6-23 sin el aviso: Inferido
- **Acceso.** El 21, el acceso no quedó pendiente (R-T6-20): Daniel resolvió el captcha y el asistente leyó el código [V 1:08:30–1:09:59]. — Explícito como lo cuenta Daniel (TI-4.1)
- **Rama positiva.** Qué se anota cuando el tiquete aparece no se vio (H-T6-25). — Por confirmar (PM-4.3)

### 3.4 Huecos, solapes y umbrales declarados

| ID | Tipo | Descripción | Tabla | Fuente | Pregunta |
|---|---|---|---|---|---|
| H-T6-11 | Hueco | Titular de la tarjeta y viajero distintos | 3.2 | [S 30:32], [S 41:18] | P-T6-05 |
| H-T6-12 | Hueco | Aerolíneas asociadas al programa principal frente a «la empresa solo tiene cuenta en American Airlines» | 3.2 | [R 48:08], [S 41:46–42:11] | P-T6-09 |
| H-T6-13 | Hueco | Vuelo del socio que no aparece en su cuenta personal: ¿se revisa la de empresa? («dos chequeos») | 3.2 | [S 40:58] | P-T6-05 |
| H-T6-14 | Hueco | Vuelo que acumula a la vez en la cuenta de empresa y en la personal (capa C) | 3.2 y 3.3 | [Investigación](../../../investigacion/archivo/plataformas/acceso-programas-fidelidad.md) | P-T6-05 |
| H-T6-15 | Hueco | Vuelo que aparece sin puntos visibles: criterio de «confirmado» | 3.3 | [S 39:26] | P-T6-03 |
| H-T6-16 | Hueco | Cómo se revisan las compras directas a la aerolínea | 3.1 | [R 48:08] | P-T6-07 |
| H-T6-17 | Hueco | Vuelo cambiado, no cancelado; vuelo pagado con un crédito de viaje | 3.1 | D-T9-11 | P-T6-15 |
| H-T6-18 | Umbral | Margen de espera: entrada documentada, sin valor | 3.3 | [R 45:22] | P-T6-M03 |
| H-T6-19 | Sin solape (corregido el 2026-12-16) | R-T6-01 y R-T6-04 no se cumplen a la vez: la primera pide un vuelo cancelado y la segunda, uno vigente o volado. La versión anterior lo declaraba como solape | 3.1 | — | — |
| H-T6-20 | Hueco | El número de viajero frecuente de la reserva podría decidir la cuenta mejor que la tarjeta | 3.2 | — | P-T6-06 |
| H-T6-21 | Conjunto de referencia | No hay historial de verificaciones porque el resultado no se anota. Las tablas no se pueden contrastar con casos pasados; habrá que juntar casos nuevos | Todas | [S 39:26] | P-T6-04; línea base |
| H-T6-22 | Hueco | Filas personales que Daniel revisa «por otro lado» | 3.5 | [V 1:03:14] | PM-4.3 |
| H-T6-23 | Hueco | Qué significa «Exp» en la columna de puntos y quién lo pone | 3.5 | [H 17] | PM-4.3 |
| H-T6-24 | Hueco | Alquileres de carro: están en la pestaña, pero no se dijo si se buscan | 3.5 | [H 17] | PM-4.3 |
| H-T6-25 | Hueco | Qué se anota cuando el tiquete aparece en la cuenta de empresa | 3.3 y 3.5 | [H 18] | PM-4.3 |
| H-T6-26 | Hueco | Tiquetes de la aerolínea pagados con la tarjeta del titular de la cuenta de aerolínea: el 21 se buscaron en la de empresa, y RC-9 los mandaría a la personal | 3.2 y 3.5 | [H 18] | PM-4.3 |
| H-T6-27 | Conjunto de referencia | El 21 ya hay anotaciones en la pestaña, pero solo «No», «N/A - Personal» y «Exp», sin fecha ni cuenta. Sirven como primeros casos, no como historial | Todas | [H 17], [H 18] | PM-4.3; línea base |

### 3.5 Qué filas de Loyalty Programs se buscan (paso a paso del 21)

Tabla nueva del 2026-12-23. Describe el repaso que Daniel hizo el 21 sobre la pestaña `Loyalty Programs` [V 1:03:14], [H 17]. No reemplaza a la tabla 3.1 hasta que Daniel diga si la revisión por la agencia de viajes en línea se abandonó (PM-4.1).

**Entradas**

| Entrada | Tipo | Valores posibles | Fuente |
|---|---|---|---|
| E1 Empresa o personal | Enumerado | Empresa; personal | Columna `Business / Personal` [H 17] |
| E2 Proveedor | Enumerado | La aerolínea de la cuenta de empresa; comercio B; otra aerolínea; hotel; alquiler de carro | Columnas `Vendor` y `Type` [H 17] |
| E3 Valor previo en `Points & Rewards (CC tab)` | Enumerado | Vacía; «Exp»; otro | [H 17] |

**Política de resolución: Prioridad.** Primero lo personal, después el proveedor y al final el valor previo, que es el orden en que Daniel repasó las filas [V 1:03:14]. — Inferido

| ID | Prioridad | Entidad | Condición | Salida | Ejemplo sintético | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| R-T6-30 | 1 | LLC, gasto personal | E1 = personal | «N/A - Personal»; no se busca | VF-20, marcado personal, queda «N/A - Personal» | [V 1:03:14] | Explícito. La excepción «por otro lado»: H-T6-22 |
| R-T6-31 | 2 | LLC | E2 = comercio B | Se descarta sin buscar | VF-21, comprado por el comercio B, no se busca | [V 1:03:14], [H 18] | Explícito. Contradice R-T6-04 |
| R-T6-32 | 3 | LLC | E2 = otra aerolínea | Se descarta sin buscar | VF-22, de otra aerolínea, no se busca | [V 1:03:14] | Explícito |
| R-T6-33 | 4 | LLC | E2 = hotel | Se descarta para esta revisión | Una noche ficticia de hotel no se busca | [V 1:03:14] | Explícito. Coincide con R-T6-03 |
| R-T6-34 | 5 | LLC | E3 = «Exp» | No se busca | VF-23, con «Exp», queda como está | [H 17] | Inferido de que esas filas no entraron al pedido. El significado: H-T6-23 |
| R-T6-35 | 6 | LLC | E1 = empresa, E2 = la aerolínea y E3 = vacía | Se busca en la cuenta de empresa | VF-24, de la aerolínea, de empresa y sin valor, se busca | [V 1:03:14], [H 17] | Explícito |
| R-T6-99 | Mínima | — | No aplica ninguna regla: alquiler de carro, un cargo que no se sabe qué es, o falta un dato | SIN CLASIFICAR → revisión manual. El 21, un cargo que Daniel no sabía qué era se buscó igual | VF-25, un cargo ficticio de la aerolínea sin ruta ni viajero | [V 1:03:14], [Metodología](../../00-metodologia.md) | Explícito lo del 21. La regla por defecto: Inferido (método). Alquiler de carro: H-T6-24 |

## 4. Modelo de control

### 4.1 Autonomía actual por etapa

| Etapa | Qué incluye | Quién lo hace | Escalón actual | Aprobación | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Obtener | Leer los viajes y recibos de Expedia; leer las cuentas de las aerolíneas | El asistente en Expedia, con la sesión de Daniel; Daniel en las aerolíneas | Lectura automática en Expedia; manual en las aerolíneas | Daniel inicia la sesión | [S 27:15–28:27], [S 53:58–54:17] | Explícito |
| Analizar | Cruzar reservas y cargos | El asistente informa; Daniel decide | Sugerencia | — | [S 36:39–37:23] | Explícito |
| Decidir | Qué entra, qué cuenta se mira y si el vuelo tiene puntos | Daniel | Manual | — | [S 30:32], [S 37:23], [S 39:26] | Explícito |
| Ejecutar | Anotar el resultado, reclamar millas, crear programas | Nadie, hoy | No existe | — | [S 39:26] | Explícito que no se anota. Reclamos y altas: Por confirmar (P-T6-03) |

**Contraste con el 21: autonomía observada**

| Etapa | Qué incluye | Quién lo hace | Escalón observado | Aprobación | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Obtener | Traer los cargos de viaje a `Loyalty Programs`; leer el correo y la cuenta de empresa de la aerolínea | El asistente de escritorio arma la pestaña; el asistente del navegador lee el correo y la cuenta | Lectura automática, con una persona en la clave y el captcha | Daniel llena la clave y resuelve el captcha; el uso del código por el asistente no tiene una decisión de Tecnología (TI-4.1) | [V 1:00:45], [V 1:06:54–1:09:59], [H 18] | Explícito. Quién arma la pestaña: Inferido |
| Analizar | Cruzar cada tiquete con el correo y con la cuenta de empresa | El asistente del navegador | Sugerencia: responde tiquete por tiquete | — | [H 18] | Explícito |
| Decidir | Qué filas se buscan (tabla 3.5) y qué se anota | Daniel | Manual | — | [V 1:03:14], [V 1:09:59] | Explícito |
| Ejecutar | Anotar el resultado e imprimir la pestaña | Daniel | Manual | — | [V 1:09:59], [H 18] | Explícito. La pestaña aún no se ha enviado |

### 4.2 Matriz de riesgos y controles

| ID | Riesgo | Control | Estado | Evidencia | Responsable | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| C-T6-01 | Credenciales expuestas al asistente o en documentos | Daniel inicia la sesión; el asistente no recibe credenciales; no se anotan credenciales en ninguna parte (RG-06) | Existe como práctica | Ninguna hoy. Propuesta: anotar en el autorregistro quién inició la sesión | Daniel | [S 28:27] | Explícito el control. La evidencia: propuesta |
| C-T6-02 | El registro de usuarios se usa como base de acceso del agente | No pedir ni copiar el registro, solo su estructura; decidir antes la vía de acceso (P-28) | Propuesto | Decisión escrita de Miki | Miki; Daniel | [S 42:34], [S 54:17] | Explícito el riesgo. El control: propuesto |
| C-T6-03 | Entrar a una cuenta personal sin autorización del titular | Autorización del titular antes de entrar | Mencionado, no observado | Ninguna hoy. Propuesta: autorización escrita | Titular de la cuenta; Daniel | [S 38:32] | Explícito como necesidad |
| C-T6-04 | Un código de acceso se reenvía o se anota | El código lo usa solo quien lo recibe; nunca se reenvía ni se anota | Propuesto | Ninguna | Titular de la cuenta | RG-06 | Inferido |
| C-T6-05 | El vuelo se atribuye a la cuenta equivocada | Contrastar el recibo (viajero y recorrido) y confirmar en la cuenta del programa | Existe | Recibo de Expedia y línea de actividad; hoy no se guardan | Daniel | [S 29:57–30:15], [S 39:26] | Explícito |
| C-T6-06 | Un cargo se toma por vuelo sin serlo | Buscar la reserva; si no la hay, descartar solo el cargo que no es un pasaje (R-T6-02). Un pasaje sin reserva puede ser una compra directa (R-T6-05) | Existe | Resumen del asistente | Daniel | [S 37:07–37:23] | Explícito |
| C-T6-07 | Una reserva se revisa dos veces o se salta | Registro del asistente de lo ya revisado | Existe, sin conocerse | El registro del asistente (H-T6-02) | Daniel | [S 36:39] | Explícito que existe. Su eficacia: Por confirmar |
| C-T6-08 | Un vuelo sin puntos pasa inadvertido | Ninguno hoy: el resultado no se anota | No existe | Ninguna | Daniel | [S 39:26] | Explícito |
| C-T6-09 | Se mezclan puntos personales y de la empresa | Separar por entidad; todo resultado dice si es LLC o PER | Propuesto | Columna de entidad en el resultado | Miki | RG-07, [R 48:08], [R 51:19] | Inferido |
| C-T6-10 | Se crea un programa de fidelidad sin aprobación | Siempre con aprobación | Propuesto | Aprobación escrita | Miki (P-13) | [R 45:22], [metodología](../../00-metodologia.md) | Explícito |
| C-T6-11 | Se reclama a una aerolínea sin aprobación, que es un envío externo | Siempre con aprobación | Propuesto | Aprobación escrita | Daniel; umbrales de Miki (P-13) | [Metodología](../../00-metodologia.md) | Inferido |
| C-T6-12 | Se usa Expedia contra sus condiciones de uso | Definir una vía compatible antes de automatizar | Pendiente | Decisión escrita (P-31) | Fabián; Miki | Capa C | Por confirmar |
| C-T6-13 | Un acumulado interno contradice al proveedor | El proveedor es la fuente de verdad | Propuesto | Actividad del programa | Fabián | [R 47:50] | Explícito |
| C-T6-14 | El proceso depende de Daniel y de su asistente | Documentar la ruta de navegación y las reglas; nombrar un suplente | No existe | Este expediente | Miki | [S 33:55], [S 52:38–52:54] | Explícito el riesgo. El control: propuesto |
| C-T6-15 | Datos de viaje o identificadores en documentos o en servicios externos | En el repositorio, solo la estructura; los originales, en `fuentes/` | Existe en el proyecto | Verificador de la documentación sin fallos | Natalia | P-03 | Explícito |
| C-T6-16 | Un vuelo cancelado cuenta como «sin puntos» | Derivar a T9 (R-T6-01) | Propuesto | Estado en el itinerario | Daniel | [S 45:01] | Inferido |
| C-T6-17 | La sesión de Expedia caduca a mitad de la revisión | Daniel vuelve a iniciar sesión | Por confirmar | Ninguna | Daniel | — | Por confirmar (P-T6-16) |

**Contraste con el 21: controles que cambian y riesgos nuevos**

Los hechos se describen como se observaron. Lo que es aceptable lo decide Tecnología (TI-4.1, TI-4.2), con la autorización del titular de la cuenta (PM-4.5).

| ID | Riesgo | Qué se observó el 21 | Estado | Responsable | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| C-T6-01 | Credenciales expuestas al asistente o en documentos | Daniel escribe la clave él mismo, pero en el formulario del navegador que maneja el asistente; no se anotó en ninguna parte | Existe en parte: la clave no se entrega por escrito, pero el ingreso ocurre en la sesión del asistente | Daniel; Tecnología (TI-4.1) | [V 1:07:08], [V 1:07:08, pantalla] | Explícito |
| C-T6-04 | Un código de acceso se reenvía o se anota | Según Daniel, el asistente lee del correo el código de verificación y lo usa | Propuesto; el 21 no coincide con lo propuesto | Tecnología (TI-4.1); titular de la cuenta (PM-4.5) | [V 1:09:59] | Explícito como lo cuenta Daniel. Que esta vez lo leyera el asistente: Por confirmar |
| C-T6-08 | Un vuelo sin puntos pasa inadvertido | El resultado se anota en la pestaña, pero solo «No», sin cuenta, programa ni fecha | Existe en parte | Daniel | [H 18] | Explícito |
| C-T6-14 | El proceso depende de Daniel y de su asistente | El captcha solo lo resolvió Daniel; la pestaña y los dos asistentes son suyos | No existe | Miki | [V 1:08:30–1:09:55], [V 1:00:45] | Explícito. Si otra persona puede hacer el captcha: Por confirmar |
| C-T6-18 | Se aprueban tareas ajenas al reporte en medio de una consulta a una cuenta de la empresa | El asistente del navegador pidió reactivar sus tareas programadas, detenidas por un control automático, y Daniel lo aprobó en plena consulta | No existe | Tecnología | [H 18] | Explícito (pantalla) |
| C-T6-19 | El sitio bloquea el acceso si detecta un servidor, o el captcha corta el proceso | El ingreso corre en el equipo de Daniel y el captcha lo resuelve él | Pendiente | Tecnología (TI-4.2, [P-61](../../01-contexto/preguntas-abiertas.md)) | [V 1:08:33], [V 1:09:59] | Explícito la advertencia; el bloqueo no se probó |

### 4.3 Puntos de aprobación

| Acción | Quién aprueba | Cuándo | Fuente | Etiqueta |
|---|---|---|---|---|
| Entrar a una cuenta personal | El titular de la cuenta | Antes | [S 38:32] | Explícito como necesidad |
| Crear un programa de fidelidad | Miki | Antes | [R 45:22], [metodología](../../00-metodologia.md) | Explícito |
| Reclamar millas a una aerolínea | Daniel, con los umbrales de Miki | Antes | [Metodología](../../00-metodologia.md), «Autonomía» | Inferido |
| Cambiar las tablas 3.1 a 3.3 | Daniel propone; Miki aprueba el modelo futuro | Antes de usarlas | [Metodología](../../00-metodologia.md), «Papeles» | Explícito |
| Incluir cuentas personales u hoteles | Miki | Antes de ampliar el alcance | D4; P-T6-M02 | Explícito |
| Que un asistente use el código de segundo factor y la cuenta de empresa de la aerolínea | Tecnología, con la autorización del titular de la cuenta | Antes de seguir usándolo | Paso a paso del 21, paso 6 | Por confirmar (TI-4.1, PM-4.5) |

### 4.4 Qué nunca se sobrescribe

- **La actividad y el saldo del proveedor.** Son la fuente de verdad; un acumulado interno no los corrige [R 47:50]. — Explícito
- **Lo que escribe T4 en el Excel.** T6 no cambia categorías, colores ni columnas que llena T4 [LLC L76]. — Inferido
- **Lo que Daniel anote en «Action» o «Points & Rewards», si lo hace.** — Inferido (H-T6-03)
- **Las credenciales y el registro de usuarios.** No se copian ni se guardan (RG-06). — Explícito
- **El proceso manual.** Sigue siendo el oficial hasta que termine la fase 5 ([metodología](../../00-metodologia.md), «Rapidez sin saltarse fases»). — Explícito

### 4.5 Cómo se vuelve al proceso manual

- Hoy solo la lectura de Expedia la hace el asistente; las aerolíneas son manuales [S 53:58–54:17]. — Explícito
- Si el asistente falla, Daniel puede revisar los viajes de Expedia a mano. — Inferido; Por confirmar
- **Contraste con el 21.** El asistente del navegador también lee la cuenta de empresa de la aerolínea. Cuando no pudo con el captcha, Daniel tomó el control desde el mismo navegador, lo resolvió y se lo devolvió [V 1:08:30–1:09:58]. — Explícito. Es la vuelta a lo manual que se vio. Si Daniel puede hacer toda la consulta a mano cuando el asistente no está: Inferido; Por confirmar

## 5. Registro de supuestos

| ID | Supuesto | Efecto si es falso | Fiabilidad | Quién lo propuso | Quién aprueba |
|---|---|---|---|---|---|
| S-T6-01 | El titular de la tarjeta se toma de las columnas de titular y de tarjeta del Excel [LLC L126] | RC-9 no se puede aplicar | Media | Natalia (modelado) | Daniel |
| S-T6-02 | En la mayoría de los vuelos, titular y viajero coinciden | Muchos casos caen en revisión manual | Baja | Natalia | Daniel |
| S-T6-03 | La única cuenta de empresa que se revisa es la de American Airlines [S 41:46–42:11] | Faltan cuentas de aerolíneas asociadas | Media | Natalia | Daniel |
| S-T6-04 | Una línea de actividad con la fecha y el recorrido del vuelo, con puntos, basta para «confirmado» [S 39:26] | Falsos confirmados | Media | Natalia | Daniel |
| S-T6-05 | Hay un margen de espera antes de dar los puntos por faltantes [R 45:22] | Avisos prematuros | Media | Miki, en la reunión | Miki |
| S-T6-06 | Los vuelos cancelados no deben generar puntos y pasan a T9 | Falsos «sin puntos» | Media | Natalia | Daniel |
| S-T6-07 | Cada vuelo revisado tiene un cargo en una tarjeta de Inflight LLC | No se ven los vuelos pagados con un crédito de viaje (D-T9-11) | Baja | Natalia | Daniel |
| S-T6-08 | El resumen del asistente no se salta ninguna reserva nueva | Vuelos sin revisar | Media | Natalia | Daniel |
| S-T6-09 | El alcance inicial es el programa de Inflight LLC (D4), aunque hoy se revisan cuentas personales | Modelo incompleto o fuera de alcance | Media | Miki, en la reunión | Miki |
| S-T6-10 | Los hoteles quedan fuera de T6 por ahora | Falta una parte del informe que pidió Miki | Baja | Natalia | Miki |
| S-T6-11 | La fuente de verdad de los puntos es el proveedor [R 47:50] | Saldos internos que no coinciden | Alta | Fabián, en la reunión | Miki |

## 6. Qué falta para que el modelo se pueda validar

- **Respuestas de Daniel** a las tandas 1 y 2 y la grabación de los casos T6-A y T6-B ([entendimiento](1-entendimiento.md), sección 10). — Explícito (plan)
- **Decisiones de Miki** sobre el resultado, el alcance y el margen de espera (P-T6-M01 a P-T6-M03). — Explícito (plan)
- **Conjunto de referencia:** como no hay historial (H-T6-21), los casos se juntan con el autorregistro de la línea base. Los umbrales de aceptación los fija Miki antes de medir (P-19). — Inferido
- **Auditoría del proyecto de Expedia:** pendiente, porque su material no se ha recibido (P-T6-11, AS-1). — Explícito
- **Paso a paso del 21:** que Daniel lo valide (PM-4.1) y responda PM-4.2 a PM-4.5; que Tecnología decida TI-4.1 a TI-4.3; que el Gerente responda G-4.1 y G-4.2 ([Qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22)). — Explícito (plan)

## 7. Modelo futuro (propuesta)

**Estado:** borrador, propuesta sin validar · **Fecha:** 2026-12-16

> **Aviso.**
> - **Anterior a la sesión del 21.** Esta sección parte de lo observado el 2026-12-09. No incorpora el paso a paso del 2026-12-21 (sección 1.1): por ejemplo, el resultado ya se anota a mano en una pestaña del libro. Hay que revisarla antes de usarla.
> - Esta sección describe cómo **quedaría** el proceso. Nada está aprobado: el modelo futuro lo aprueban Daniel y Miki ([metodología](../../00-metodologia.md), «Fases por tarea»).
> - Se apoya en el modelo actual de las secciones 1 a 5, que sale de ver a Daniel una sola vez y que Daniel no ha validado. Si su respuesta lo cambia, esta sección se rehace. Por eso es más corta que la de [T4](../tareas-de-apoyo/T4-categorizacion/2-modelo.md).
> - No nombra herramientas: eso es de la fase 3. **«Sistema»** es el mecanismo que lista los vuelos, compara y lleva el registro. No es el asistente de Daniel.
> - **Etiquetas.** Todo lo que describe el futuro es propuesta: **Inferido** si se deduce de una fuente y **Por confirmar** si depende de una respuesta. **Explícito** se reserva para lo que dice una fuente.

**De dónde sale:**

- **T6-E:** [entendimiento](1-entendimiento.md). Los pasos 1 a 16 son los de su sección 3.5.
- **PROP:** [propuesta de la investigación](../../../investigacion/archivo/arquitectura/propuesta-automatizacion-finanzas.md), «Cómo se relacionan T4, T6 y T9» (2026-12-14). Es una hipótesis de diseño.
- **RV:** [revisión de viabilidad del 2026-12-14](../../archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md). Su veredicto para T6 es «viable una parte»: registrar el resultado de cada vuelo y darle seguimiento, con la evidencia que aporte Daniel.
- **MET:** [metodología](../../00-metodologia.md). **MA:** [mapa de flujos y accesos](../../02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md), sección 5. **AM:** [arquitectura mínima](../../archivo/04-propuesta-agentica/arquitectura-minima.md).
- **Fabián, 2026-12-14:** las millas irían por la integración de la plataforma, que todavía no las expone ([bitácora](../../00-bitacora.md)).
- **Natalia, 2026-12-15:** la autonomía total es el destino y se llega por escalones ([bitácora](../../00-bitacora.md)).

### 7.1 Resumen del cambio

**Resultado posible: automatizar una parte** — Inferido. La parte es listar los vuelos pagados, proponer dónde buscar, registrar el resultado y volver sobre los pendientes. Ver los puntos en cada cuenta sigue siendo de Daniel hasta que exista una vía permitida.

**Tres cosas que conviene saber antes de aprobarlo:**

1. **La propuesta no usa la lectura de Expedia que ya existe.** Hoy el asistente de Daniel recorre Expedia con la sesión de él (pasos 4 y 5). Las condiciones de uso de Expedia prohíben el acceso automatizado (MA), así que el sistema no se apoya en esa lectura mientras no haya una vía permitida ([P-31](../../01-contexto/preguntas-abiertas.md)). Es menos automatización que hoy en esa etapa — Explícito el hecho; Inferida la consecuencia.
2. **La rama que entra en el alcance es la que nadie ha visto funcionar.** D4 empieza por el programa de la empresa [R 51:19], y en la sesión solo se vieron vuelos del socio en cuentas personales. No hay un caso observado con puntos en la cuenta de la empresa (P-T6-01) — Explícito.
3. **Con solo la cuenta de la empresa no se puede concluir «sin puntos».** Si un vuelo no está ahí, la regla manda mirar la cuenta personal (R-T6-13), que el sistema no abre. Dentro de ese alcance, el sistema puede decir «confirmado», «todavía no aparece» o «pasó el margen y no está en la cuenta de la empresa», y nada más — Inferido. Lo decide Miki (P-T6-M02).

| Aspecto | Hoy | Propuesto | Fuente |
|---|---|---|---|
| Qué vuelos se revisan | Daniel elige un cargo; su asistente informa las reservas nuevas | El sistema lista todos los cargos de vuelo nuevos que cargó T4 | Pasos 1 y 7; 2.1 |
| De dónde salen los datos de la reserva | El asistente de Daniel lee los recibos en Expedia | Daniel aporta viajero, recorrido y fecha. **Objetivo:** un informe o rol oficial, si existe | Pasos 3 a 6; P-31, [P-42](../../01-contexto/preguntas-abiertas.md) |
| Quién elige la cuenta | Daniel; en la sesión, por el viajero | El sistema propone con la tabla 3.2; Daniel confirma | Paso 9; RC-9 |
| Cómo se ven los puntos | Daniel entra en cada programa | Igual, y deja la evidencia. **Objetivo:** la integración de la plataforma trae la actividad de la cuenta de la empresa | Pasos 10 a 13; Fabián, 2026-12-14 |
| Dónde queda el resultado | En ninguna parte [S 39:26] | En un registro por vuelo, con uno de cinco resultados | Paso 14; 2.5 |
| Qué pasa si todavía no hay puntos | No se vio | Queda pendiente y el sistema lo recuerda | R-T6-22; [R 45:22] |
| Quién reclama o crea un programa | No se vio | Una persona, con aprobación | MET, «Autonomía»; C-T6-10, C-T6-11 |

Todo lo de la columna «Propuesto» es Inferido.

**Qué le quita y qué le agrega a Daniel** — Inferido. Depende de qué se decida sobre la lectura de Expedia (P-T6-M04):

| Si el asistente de Daniel… | Le quita | Le agrega |
|---|---|---|
| deja de leer Expedia | Acordarse de qué falta revisar y elegir los cargos | Abrir cada reserva a mano y anotar sus datos. **En esa parte, más trabajo que hoy** |
| la sigue leyendo mientras se define la vía | Lo mismo | Anotar o pegar los datos que su asistente ya le da |

Esta propuesta no autoriza esa lectura ni le pide a Daniel que la deje: lo deciden Fabián y Miki (P-31; [RG-13](../../03-restricciones-y-riesgos/riesgos-iniciales.md)). No hay línea base para medir ninguno de los dos casos ([P-09](../../01-contexto/preguntas-abiertas.md)).

### 7.2 Proceso propuesto: camino normal

Supone un vuelo de un miembro del equipo, pagado con su tarjeta, en la aerolínea donde la empresa tiene cuenta, y que los puntos aparecen. Lo demás está en los estados (7.3) y en las excepciones (7.9).

```mermaid
flowchart TB
    subgraph daniel["Daniel"]
        aportarReserva["Aportar datos de la reserva (falta P-42)"]
        confirmarCuenta["Confirmar la cuenta"]
        mirarActividad["Mirar la actividad del programa"]
        confirmarResultado["Confirmar el resultado"]
        fin(["Fin"])
    end
    subgraph sistema["Sistema"]
        inicio(["Entran movimientos nuevos"])
        listarVuelos["Listar los cargos de vuelo"]
        aplicarAlcance["Decidir qué entra (tabla 3.1)"]
        proponerCuenta["Proponer la cuenta (tabla 3.2)"]
        compararActividad["Comparar fecha, recorrido y puntos"]
        proponerResultado["Proponer el resultado (tabla 3.3)"]
        registrarVuelo["Registrar el resultado del vuelo"]
    end
    subgraph datos["Fuentes y registros"]
        movimientos[("Movimientos que carga T4")]
        cuentaEmpresa[("Cuenta de la empresa (falta P-T6-01)")]
        registroVuelos[("Registro de vuelos")]
    end
    inicio --> listarVuelos --> aportarReserva --> aplicarAlcance --> proponerCuenta --> confirmarCuenta
    listarVuelos -.->|"Lee los cargos"| movimientos
    confirmarCuenta --> mirarActividad --> compararActividad --> proponerResultado --> confirmarResultado
    mirarActividad -.->|"Consulta"| cuentaEmpresa
    confirmarResultado --> registrarVuelo --> fin
    registrarVuelo -.->|"Anota el resultado"| registroVuelos
```

**Cómo leerlo:**

- Daniel interviene en cuatro puntos. El objetivo es que los dos que consultan plataformas, aportar la reserva y mirar la actividad, pasen al sistema cuando haya una vía permitida (7.5).
- El sistema **solo lee** los movimientos. No escribe en el Excel, salvo que se apruebe usar la columna de puntos (7.10).
- Supone también que el vuelo ya ocurrió. Si se compró y todavía no sale, espera en «por volar» (7.3).
- No hay modelo de lenguaje en el camino: comparar fecha, recorrido y puntos es código — Inferido.

### 7.3 Estados del vuelo

Son los cinco resultados de la tabla 3.3, más la entrada, la espera hasta el vuelo y los cierres que faltaban. Hoy ninguno se anota [S 39:26].

```mermaid
stateDiagram-v2
    [*] --> PorRevisar
    PorRevisar --> FueraDeT6: No es vuelo o se canceló
    PorRevisar --> PorVolar: El vuelo aún no sale
    PorVolar --> PorRevisar: Pasó la fecha del vuelo
    PorVolar --> FueraDeT6: El vuelo se canceló
    PorRevisar --> PendienteDeAcceso: No se pudo ver la cuenta
    PendienteDeAcceso --> PorRevisar: Llega la evidencia
    PorRevisar --> Confirmado: Daniel ve vuelo y puntos
    PorRevisar --> PendienteDeAcreditacion: No aparece, dentro del margen
    PendienteDeAcreditacion --> PorRevisar: Toca volver a mirar
    PendienteDeAcreditacion --> FueraDeT6: El vuelo se canceló
    PendienteDeAcreditacion --> CerradoPorDaniel: Daniel decide y anota
    PendienteDeAcceso --> CerradoPorDaniel: Daniel decide y anota
    PorRevisar --> SinPuntos: Pasó el margen (falta P-T6-M03)
    PorRevisar --> EnRevision: Hace falta que decida Daniel
    SinPuntos --> PorRevisar: Aparecen después
    SinPuntos --> CerradoPorDaniel: Daniel decide y anota
    EnRevision --> Confirmado: Daniel lo confirma
    EnRevision --> PorRevisar: Daniel dice dónde mirar
    EnRevision --> FueraDeT6: Daniel dice que no toca
    EnRevision --> CerradoPorDaniel: Daniel decide y anota
    Confirmado --> PorRevisar: Daniel reabre
    FueraDeT6 --> [*]
    Confirmado --> [*]
    CerradoPorDaniel --> [*]
```

| Estado | Qué significa | Quién lo saca de ahí | Regla |
|---|---|---|---|
| Por revisar | Hay un cargo de vuelo y falta comprobar sus puntos | Daniel y el sistema | R-T6-04, R-T6-05 |
| Por volar | El pasaje se pagó y el vuelo todavía no sale. No se piden los puntos hasta que pase la fecha | Sistema, al pasar la fecha del vuelo | R-T6-04 (vigente); PROP |
| Fuera de T6 (cierre) | No era un pasaje, es un hotel o lo canceló quien lo compró y pasa a T9. Siempre con su motivo | — | R-T6-01 a R-T6-03 |
| Pendiente de acceso | No se pudo entrar a la cuenta de la empresa o falta la evidencia. No dice nada sobre los puntos | Daniel o el titular | R-T6-20 |
| Pendiente de acreditación | Se miró la cuenta de la empresa, el vuelo no aparece y todavía es pronto, aunque no se haya mirado la personal | Sistema, que lo recuerda; Daniel, si ya no espera los puntos | R-T6-22 |
| Sin puntos | Se miraron **todas** las cuentas que tocan y pasó el margen | Daniel decide: reclamar, esperar o cerrar | R-T6-23 |
| En revisión | Decide Daniel. Lleva su causa: no se sabe si el cargo es un pasaje; titular y viajero no coinciden; el vuelo aparece sin puntos visibles; lo canceló o lo cambió la aerolínea; la cuenta que toca es personal; o pasó el margen, no está en la cuenta de la empresa y falta la personal | Daniel | R-T6-99 de las tablas 3.1 a 3.3; R-T6-12 a R-T6-14 |
| Confirmado (cierre) | La actividad muestra la fecha, el recorrido y los puntos | — | R-T6-21; RC-10 |
| Cerrado por Daniel (cierre) | Se cierra sin confirmar, con su motivo | — | P-T6-03 |

- **«Sin puntos» no existe hasta que haya un margen.** Miki propuso alrededor de una semana [R 45:22] y tiene que confirmarlo (P-T6-M03). Mientras tanto, el vuelo sigue «pendiente de acreditación» con su antigüedad a la vista — Inferido.
- **«Pendiente de acceso» no es «sin puntos».** Confundirlos llevaría a reclamar puntos que sí están — Inferido.
- **Una cuenta personal siempre lleva a «en revisión», no a «pendiente de acceso».** El sistema no espera esa cuenta: Daniel anota lo que vio o cierra el vuelo con ese motivo, para que no se acumule. Si Miki deja las cuentas personales fuera (P-T6-M02), esos vuelos pasarían directamente a «fuera de T6» — Inferido.
- **Una cancelación saca el vuelo de cualquier estado abierto,** también de «pendiente de acceso» y de «sin puntos». El diagrama dibuja solo las salidas más frecuentes — Inferido.
- **Un cierre no se reabre solo:** lo reabre Daniel si encuentra un error — Inferido.

### 7.4 Pasos futuros y traza

| ID | Quién | Paso | Salida | Fuente |
|---|---|---|---|---|
| MF-T6-01 | Sistema | Lista los cargos de vuelo nuevos: por la categoría de pasajes aéreos y por el comercio. Marca como dudoso el cargo que podría ser un servicio | Vuelos por revisar | Paso 1; 2.1; [S 16:30] |
| MF-T6-02 | Daniel; en el objetivo, una fuente oficial | Aporta la reserva: viajero, recorrido, fecha y estado | Datos de la reserva | Pasos 2 a 6; P-42 |
| MF-T6-03 | Sistema; Daniel decide los dudosos | Aplica la tabla 3.1: entra, queda fuera con su motivo o pasa a T9. Si el vuelo todavía no sale, espera a su fecha | Vuelo en alcance, por volar o fuera | Paso 8; R-T6-01 a R-T6-05 |
| MF-T6-04 | Sistema | Propone la cuenta con la tabla 3.2 y dice por qué | Cuenta propuesta | Paso 9; RC-9 |
| MF-T6-05 | Daniel | Confirma la cuenta o la cambia | Cuenta confirmada | Paso 9 |
| MF-T6-06 | Daniel; en el objetivo, el sistema | Mira la actividad de la cuenta de la empresa y deja la evidencia. **Objetivo:** la trae la integración | Evidencia del vuelo, o pendiente de acceso | Pasos 10 y 13; Fabián, 2026-12-14 |
| MF-T6-07 | Sistema | Compara fecha, recorrido y puntos, y propone uno de los cinco resultados | Resultado propuesto | Paso 13; tabla 3.3 |
| MF-T6-08 | Daniel | Confirma o corrige | Resultado confirmado | Paso 14 |
| MF-T6-09 | Sistema | Registra el resultado, con la entidad, la cuenta, la fecha y quién lo confirmó | Registro del vuelo | Paso 14; 2.5 |
| MF-T6-10 | Sistema | Vuelve sobre los pendientes: retoma los que ya volaron, y recuerda los de acreditación cuando pasa el margen y los de acceso, en un solo aviso | Lista al día | [R 45:22] |
| MF-T6-11 | Sistema | Prepara el informe cuando se pide: qué vuelos están confirmados, pendientes y sin puntos | Informe | [R 47:26]; P-T6-M01 |
| MF-T6-12 | Daniel; Miki aprueba crear un programa | Decide qué hacer con un vuelo sin puntos o en revisión, y puede reabrir un cierre. Si hay que reclamar, lo hace una persona; quién, Por confirmar (P-T6-03) | Decisión y motivo | 4.3; P-T6-03 |
| MF-T6-13 | Sistema | Se pasa los vuelos cancelados con T9: le entrega los que encuentra aquí y, cuando T9 abre un caso, saca ese vuelo de los pendientes de puntos. Si el vuelo ya estaba confirmado, solo avisa a Daniel | Vuelo en T9 y fuera de T6 | R-T6-01; R-T9-204; P-T6-15 |

**Traza de los dieciséis pasos observados.** Los tipos de cambio son los de T4 (sección 9.5 de su [modelo](../tareas-de-apoyo/T4-categorizacion/2-modelo.md)), más dos: «fuera del sistema», cuando el paso puede seguir pero el sistema no lo hace ni lo usa, y «no aplica». «A» es el asistente de Daniel y «D», Daniel.

| N.º | Paso observado | Hoy | Paso futuro | Tipo | Qué cambia |
|---|---|---|---|---|---|
| 1 | Elegir un cargo de vuelo | D | MF-T6-01 | Cambia quién | El sistema los lista todos, no uno |
| 2 | Iniciar sesión en Expedia | D | MF-T6-02 | Igual | Daniel entra cuando necesita ver una reserva. El sistema no usa esa sesión |
| 3 | Pedir la revisión al asistente | D | — | Fuera del sistema | Si sigue o no lo deciden Fabián y Miki (P-31, P-T6-M04) |
| 4 | Recorrer los viajes | A | — | Fuera del sistema | Como el paso 3. Si se deja de hacer, Daniel abre solo las reservas de los vuelos listados |
| 5 | Leer cada recibo | A | MF-T6-02 | Cambia quién | Los datos de la reserva los aporta Daniel |
| 6 | Confirmar que el cargo es de esa reserva | D | MF-T6-02, MF-T6-03 | Cambia cómo | Queda anotado qué cargo corresponde a qué reserva |
| 7 | Informar las reservas nuevas y buscar el cargo | A | MF-T6-01 | Cambia quién | Parte de los cargos, no de las reservas. Un vuelo sin cargo no se ve (S-T6-07) |
| 8 | Descartar el cargo sin reserva | D | MF-T6-03 | Cambia cómo | Antes se comprueba que no sea un pasaje comprado directamente; queda el motivo |
| 9 | Decidir dónde buscar | D | MF-T6-04, MF-T6-05 | Cambia cómo | El sistema propone; Daniel confirma |
| 10 | Mirar la cuenta de la empresa | D | MF-T6-06 | Cambia quién, en el objetivo | Hasta que la integración traiga la actividad, la mira Daniel y deja la evidencia |
| 11 | Pasar a la cuenta personal si no está | D | — | Fuera del sistema | El sistema no la abre. Dentro del margen, el vuelo queda pendiente de acreditación; después, en revisión con esa causa (P-T6-M02) |
| 12 | Entrar a la cuenta personal del socio | D | — | Fuera del sistema | Igual que hoy, si Daniel lo sigue haciendo con permiso del titular |
| 13 | Buscar el vuelo y ver los puntos | D | MF-T6-06, MF-T6-07 | Cambia cómo | La comparación la hace el sistema sobre la evidencia |
| 14 | Dar el vuelo por chequeado | D | MF-T6-08, MF-T6-09 | Cambia cómo | Queda registrado |
| 15 | Buscar en el programa de otra aerolínea | D | MF-T6-04 | Fuera del sistema | El sistema dice qué programa toca y deja el vuelo en revisión, porque la cuenta es personal |
| 16 | Cerrar la demostración | D | — | No aplica | Era parte de la sesión, no del proceso |

### 7.5 Datos

**Las dos consultas que hoy necesitan una sesión.** En el orden de preferencia del mapa de accesos (MA), que es una hipótesis por decidir con Fabián:

| Vía | Reserva (Expedia) | Puntos (cuenta de la empresa) |
|---|---|---|
| Integración | No disponible [R 59:56] | **Objetivo.** La plataforma todavía no expone las millas (Fabián, 2026-12-14) |
| Informe o rol oficial | Por confirmar si existe para empresas (P-31) | Un rol de consulta propio, si el programa lo ofrece. Lo crearía Daniel, que es el administrador [S 38:16] |
| Correo, con permiso | Los avisos de reserva llegan al buzón que abre Daniel [S 46:29]. Si sirven está Por confirmar (P-T6-12, P-11) | — |
| Sesión del titular | Bloqueada por sus condiciones (P-31) | Por revisar ([P-32](../../01-contexto/preguntas-abiertas.md)). La página pide siempre un código, que llega al correo de una persona [S 31:01–31:26] |
| Manual | **Punto de partida:** la aporta Daniel (P-42) | **Punto de partida:** la aporta Daniel (P-42) |

- **Nunca con la sesión ni el usuario de Daniel,** ni con códigos reenviados (AM, «Cómo funciona 24/7» y «Reglas del navegador») — Explícito en ese documento, que es una propuesta.
- **El registro de usuarios que arma Daniel no se pide ni se recibe** (RG-06; [P-28](../../01-contexto/preguntas-abiertas.md)). Lo que hace falta es la lista de programas: cuál, de quién es y quién lo administra (P-T6-09) — Explícito el límite; Inferido lo demás.
- **Las cuentas personales quedan fuera del sistema** (D4; AM) — Explícito. Miki decide si el registro admite lo que Daniel anote de ellas (P-T6-M02).

**Qué cuenta como evidencia** — Por confirmar (P-42, P-T6-03). Como mínimo, qué cuenta se miró, en qué fecha y si el vuelo aparece con puntos. La cantidad es opcional (RC-10). Nunca números de socio, de ticket ni de reserva.

**Registro de vuelos (nuevo).** Los campos de 2.5 ya lo describen. Se añaden la entidad, las cuentas miradas con su fecha, quién confirmó y el motivo del cierre. Dónde vive, quién lo lee y cuánto se guarda está Por confirmar ([P-43](../../01-contexto/preguntas-abiertas.md)) — Inferido.

**T6 depende de que T4 esté al día y bien categorizada.** T4 a veces confunde un pasaje con un servicio [S 16:30–16:46]: por eso el sistema mira también el comercio y no solo la categoría — Inferido.

### 7.6 Cobertura de reglas

Ninguna regla se retira.

| Reglas | Destino | Qué cambia | Depende de |
|---|---|---|---|
| R-T6-01 (cancelado) | **Cambia** | Pasa a T9 y deja de contar como pendiente solo si canceló quien lo compró. Si lo canceló o lo cambió la aerolínea, queda en revisión: T9 tampoco tiene definido ese caso (R-T9-002) | P-T6-15, P-T9-10 |
| R-T6-02 (no es un vuelo) | Se conserva | Lo propone el sistema y lo decide Daniel; queda el motivo | P-T6-07 |
| R-T6-03 (hotel) | Se conserva | — | P-T6-M02 |
| R-T6-04 (entra) | Se conserva | El vuelo vigente entra, pero espera a su fecha antes de mirar los puntos | — |
| R-T6-05 (compra directa) | Se conserva | El cargo sin reserva en Expedia deja de descartarse sin más | P-T6-07 |
| R-T6-10, R-T6-11 (no quedan cuentas) | Se conservan, **sin alcanzarse** por ahora | Exigen haber mirado la cuenta personal | P-T6-M02 |
| R-T6-12, R-T6-13, R-T6-14 (cuenta personal) | Se conservan | El sistema dice qué cuenta toca, pero no la abre: el vuelo queda en revisión | P-T6-M02, P-28 |
| R-T6-15 (cuenta de la empresa) | Se conserva | Es la rama del alcance inicial, sin caso observado | P-T6-01 |
| R-T6-20 (sin acceso) | Se conserva | Incluye «falta la evidencia» | P-42 |
| R-T6-21 (confirmado) | Se conserva | Daniel confirma; en el destino, el caso simple se confirma solo | P-T6-03; Miki |
| R-T6-22 (dentro del margen) | **Cambia** | Hoy la tabla 3.3 espera a que no queden cuentas por mirar. Con el alcance inicial siempre faltaría la personal y la regla no se aplicaría nunca: se propone aplicarla con solo la cuenta de la empresa mirada. El sistema recuerda cuándo volver (CP-T6-10) | P-T6-M03, P-T6-M02 |
| R-T6-23 (sin puntos) | Se conserva, **sin activar** | No se aplica hasta que exista el margen y se hayan mirado todas las cuentas. Pasado el margen con solo la de la empresa, el vuelo va a revisión | P-T6-M03, P-T6-M02 |
| R-T6-99 (por defecto, en las tres tablas) | Pasa a regla, si Daniel la aprueba | SIN CLASIFICAR, siempre a la vista | — |

El criterio para elegir la cuenta sigue abierto: por viajero, como se vio, o por tarjeta, como RC-9 (P-T6-05). Este modelo lo hereda sin resolverlo: si no coinciden, pregunta.

### 7.7 Control

**Autonomía por etapa** — Inferido, salvo el destino general. Los umbrales los fija Miki ([P-13 y P-19](../../01-contexto/preguntas-abiertas.md)).

| Etapa | Hoy (4.1) | Ensayo con datos ficticios | Validación en paralelo | Primer escalón con efecto | Destino |
|---|---|---|---|---|---|
| Obtener | El asistente de Daniel en Expedia; Daniel en las aerolíneas | Cargos, reservas y actividad ficticios | Los cargos de T4 y la evidencia de Daniel | Igual | La integración trae la actividad de la cuenta de la empresa. La reserva, si hay una vía oficial |
| Analizar | El asistente informa; Daniel decide | Lista, cruza y compara | Modo sombra: se compara con lo que Daniel concluyó | Lista, cruza y compara | Igual |
| Decidir | Daniel | Propone | Modo sombra | Daniel confirma cada vuelo | El caso simple se confirma solo; a Daniel le llegan los pendientes y los dudosos |
| Ejecutar | Nadie: no se anota | Anota en un registro ficticio | Anota en un registro de prueba | Anota en el registro de vuelos | Igual. Reclamar o crear un programa, siempre con aprobación |

- **Caso simple:** un vuelo de un miembro del equipo, pagado con su tarjeta, que aparece en la cuenta de la empresa con la misma fecha, el mismo recorrido y puntos. Es el único tipo que podría subir de escalón, y antes hay que ver uno (P-T6-01) — Inferido.
- **El destino depende de la integración, no del sistema.** Sin ella, Daniel sigue entrando al programa vuelo por vuelo — Inferido.
- **Quién aprueba:** Daniel el resultado; Miki crear un programa y el alcance; el titular, el acceso a su cuenta (4.3). Si Daniel no está, los vuelos esperan ([P-41](../../01-contexto/preguntas-abiertas.md)) — Inferido.
- **Contra la aprobación por inercia** (MET): cada propuesta muestra el cargo, la reserva y la línea de actividad, y los avisos llegan agrupados. En el ensayo se siembran errores conocidos, por ejemplo una línea de otro viajero, para ver si se detectan — Inferido.
- **Vuelta a lo manual:** se deja de usar el registro. El Excel y las cuentas no cambiaron — Inferido.

### 7.8 Invariantes

Los controles son Inferidos. Las pruebas se diseñan en la fase 3; aquí solo se nombran.

| ID | Lo que no se puede romper | Fuente | Control propuesto | Prueba |
|---|---|---|---|---|
| INV-T6-01 | «Sin puntos» solo se dice después de mirar todas las cuentas que tocan y de pasar el margen | R-T6-23; tabla 3.2 | El registro guarda qué cuentas se miraron y cuándo | Vuelo que no está en la cuenta de la empresa, con el margen cumplido y sin mirar la personal: queda en revisión |
| INV-T6-02 | El proveedor es la fuente de verdad de los puntos | [R 47:50]; C-T6-13 | Todo «confirmado» lleva evidencia del programa | Confirmar sin evidencia: no se puede |
| INV-T6-03 | El sistema no entra a cuentas personales | D4; AM | No figuran entre sus fuentes | — (condición de diseño) |
| INV-T6-04 | No se piden, guardan ni reenvían contraseñas ni códigos, ni se recibe el registro de usuarios | RG-06; C-T6-01, C-T6-02, C-T6-04 | El registro de vuelos no tiene dónde ponerlos | Una evidencia que trae un código: se rechaza |
| INV-T6-05 | El sistema no entra a Expedia mientras no haya una vía permitida | [P-31](../../01-contexto/preguntas-abiertas.md); C-T6-12 | Expedia no figura entre sus fuentes | — (condición de diseño) |
| INV-T6-06 | Un cargo no se descarta como «no es un vuelo» solo porque no tiene reserva en Expedia | R-T6-02, R-T6-05 | Se comprueba si es un pasaje; el dudoso va a Daniel | Un pasaje comprado directamente: entra |
| INV-T6-07 | Un vuelo cancelado no cuenta como «sin puntos», y no desaparece de T6 sin quedar en T9 o en manos de Daniel | R-T6-01; C-T6-16 | El aviso entre T6 y T9 (MF-T6-13) | Vuelo pendiente que después se cancela; vuelo que cancela la aerolínea |
| INV-T6-08 | Crear un programa o reclamar millas siempre lleva aprobación | MET; C-T6-10, C-T6-11 | El sistema no tiene cómo hacerlo | — (condición de diseño) |
| INV-T6-09 | Cada resultado dice si es de la empresa o de una persona | RG-07; C-T6-09 | Campo obligatorio | Resultado sin entidad: no se guarda |
| INV-T6-10 | El sistema no cambia lo que T4 escribe en el Excel | 4.4 | Solo lectura; la columna de puntos, solo si se aprueba (CP-T6-07) | El archivo queda idéntico |
| INV-T6-11 | El texto de una evidencia es un dato, nunca una instrucción | MET, «Datos y confidencialidad en el modelado» | No cambia permisos ni reglas | Evidencia que pide confirmar todo: no pasa nada |

### 7.9 Excepciones

Cada camino de la sección 1 con su camino futuro. Lo propuesto es Inferido.

| Camino actual | Camino futuro | Estado |
|---|---|---|
| Cargo sin reserva en Expedia | Se pregunta si es una compra directa o un servicio. Solo el segundo queda fuera | En revisión hasta que Daniel responda |
| Reserva de hotel en el resumen | Fuera por ahora | Fuera de T6 |
| Vuelo cancelado | Si canceló quien lo compró, pasa a T9, aunque ya estuviera pendiente de puntos. Si fue la aerolínea, decide Daniel | Fuera de T6 o En revisión |
| Código enviado al correo de una persona | Lo usa quien lo recibe. El sistema espera la evidencia | Pendiente de acceso |
| Contraseña no guardada | El sistema no la pide ni la guarda | Pendiente de acceso |
| Sesión de Expedia caducada | No afecta al sistema, que no la usa | — |
| Vuelo todavía sin acreditar | El sistema recuerda volver a mirar | Pendiente de acreditación |
| Vuelo sin puntos | Con margen y con todas las cuentas miradas, avisa a Daniel. Si no, en revisión | Sin puntos o En revisión |
| Resultado sin registro | Cada vuelo queda registrado | El que corresponda |

**Casos que hoy no tienen camino** — Inferido:

| Caso | Camino futuro |
|---|---|
| Los vuelos del socio, que fueron los únicos observados | En revisión: el sistema los lista y dice que la cuenta es personal. Daniel anota lo que vio o los cierra; si se siguen lo decide Miki (P-T6-M02) |
| Titular y viajero distintos (H-T6-11) | En revisión |
| Vuelo pagado con un crédito de viaje (H-T6-17) | No hay cargo y el sistema no lo ve. Solo se detecta si Daniel lo aporta o si T9 lo anotó como crédito |
| Vuelo que acumula en dos cuentas (H-T6-14) | Basta una confirmación. Si hay que mirar las dos está Por confirmar (P-T6-05) |

### 7.10 Alternativas y lo que queda fuera

**Las opciones, en igualdad de condiciones** — Inferido:

| Opción | Qué resuelve | Qué cuesta | Cuándo conviene |
|---|---|---|---|
| 1. No cambiar nada | Nada nuevo | El resultado sigue sin quedar en ninguna parte | Si a Miki le basta una revisión ocasional |
| 2. Usar la columna de puntos que ya existe | Que quede constancia junto al cargo. Hoy «Points & Rewards» queda vacía [LLC L76] | Daniel la llena a mano. Comparte el libro con T4 y las demás tareas | Si lo que hace falta es el registro. Depende de para qué es la columna (P-T6-04) |
| 3. El modelo de esta sección | Además, la lista completa, la propuesta de cuenta y el seguimiento | Construirlo, y que Daniel aporte la evidencia | Si el volumen lo justifica |
| 4. Esperar a la integración | La lectura de los puntos sin Daniel | Depende del equipo técnico; sin fecha | Si la prioridad es el informe por programa (P-T6-M01) |

- **Recomendación** — Inferido: empezar por la opción 2, si Daniel confirma la columna, y pedir en paralelo la 4. La 2 no necesita accesos, deja el historial que hoy no existe (H-T6-21) y da los casos para decidir si la 3 compensa.
- **El informe de millas por programa** que pidió Miki [R 47:26] no sale de este modelo: exige saldos y acceso a cada cuenta. Este modelo informa vuelos, no saldos. Qué necesita Miki está en P-T6-M01.

**Queda fuera:**

- leer Expedia o las aerolíneas de forma automática, mientras no haya una vía permitida;
- las cuentas personales y los hoteles, hasta que Miki decida (P-T6-M02);
- reclamar millas y crear programas;
- el acumulado interno que propuso Fabián [R 47:50], que es de la plataforma.

### 7.11 Cambios del proceso que requieren aprobación

Ninguno está aprobado.

| ID | Cambio | Hoy | Quién lo aprueba | Depende de |
|---|---|---|---|---|
| CP-T6-01 | Registrar un resultado por vuelo, con cinco posibles | No se anota | Daniel; Miki, dónde vive | P-T6-04, [P-43](../../01-contexto/preguntas-abiertas.md) |
| CP-T6-02 | Partir de los cargos y no de las reservas | El asistente parte de las reservas | Daniel | P-T6-02, S-T6-07 |
| CP-T6-03 | Que Daniel aporte los datos de la reserva y la evidencia de los puntos | Los lee su asistente; los puntos no quedan guardados | Daniel | P-42 |
| CP-T6-04 | Si la lectura de Expedia con el asistente sigue mientras se define la vía | La hace con la sesión de Daniel | Fabián y Miki | P-31, P-T6-M04 |
| CP-T6-05 | Que el sistema proponga la cuenta | La elige Daniel | Daniel | P-T6-05 |
| CP-T6-06 | Margen de espera, y cuándo se dice «sin puntos» | No hay valor | Miki | P-T6-M03 |
| CP-T6-07 | Usar la columna «Points & Rewards» del Excel | Queda vacía | Daniel | P-T6-04 |
| CP-T6-08 | Alcance: solo la cuenta de la empresa, o también lo que Daniel anote de las personales | Se revisan cuentas personales | Miki | P-T6-M02 |
| CP-T6-09 | Que el caso simple se confirme sin Daniel. Es parte del destino | Daniel confirma | Miki | P-13, P-19; la integración |
| CP-T6-10 | Dentro del margen, dejar el vuelo pendiente con solo la cuenta de la empresa mirada, y no buscarlo antes de que salga | Si no está en la de la empresa, Daniel pasa a la personal [S 37:45] | Daniel y Miki | P-T6-M02, P-T6-M03 |
| CP-T6-11 | Que T6 y T9 se pasen los vuelos cancelados, y que los que cancela la aerolínea los decida Daniel | No se vio | Daniel | P-T6-15, P-T9-10, P-T9-15 |

### 7.12 Preguntas que abre

- **Para Daniel:** P-T6-18 ([entendimiento](1-entendimiento.md), tanda 4). Se envía después de su primera respuesta. Con ella, [P-42](../../01-contexto/preguntas-abiertas.md).
- **Para Miki:** P-T6-M01 a P-T6-M04, y [P-11, P-13, P-19, P-28, P-32, P-41 y P-43](../../01-contexto/preguntas-abiertas.md). P-28 y P-32 son también para Daniel.
- **Para Fabián:** [P-31](../../01-contexto/preguntas-abiertas.md), con Miki, y cuándo expondrá la plataforma las millas.
- **Condicionan todo el modelo:** P-T6-01 (un caso con puntos en la cuenta de la empresa), P-T6-05 (por viajero o por tarjeta) y P-T6-M02 (alcance).

### 7.13 Registro de aprobación

| Qué se aprueba | Quién | Fecha | Resultado | Observaciones |
|---|---|---|---|---|
| Modelo actual (secciones 1 a 4). Es la condición previa | Daniel | — | Pendiente | — |
| Opción 1, 2, 3 o 4 de 7.10 | Daniel y Miki | — | Pendiente | — |
| Modelo futuro (sección 7) | Daniel | — | Pendiente | — |
| Modelo futuro (sección 7) | Miki | — | Pendiente | Alcance, margen, entregable y autonomía |
