---
tipo: modelo
estado: borrador — propuesta sin validar
fecha: 2026-12-14
tarea: T6
---

# T6 — Revisión de millas y puntos de los vuelos: modelo

**Estado:** borrador — propuesta sin validar · **Fecha:** 2026-12-14

> **Aviso.**
> - **Desviación del método, registrada:** T6 sigue en la fase 1. Este modelo se redacta antes de cerrarla para validar el entendimiento y el modelo en la misma ronda de mensajes con Daniel (plan de validación, decisión de Natalia del 2026-12-11). La desviación queda pendiente de anotar en la [bitácora](../../00-bitacora.md).
> - Modela el **proceso actual** con lo observado el 2026-12-09. Lo que Daniel le pediría a un agente (capa B) y las hipótesis de la investigación (capa C) solo entran como huecos o supuestos, y van marcados.
> - El entendimiento, las dudas D-T6-xx y las preguntas P-T6-xx están en [1-entendimiento.md](1-entendimiento.md).
> - No hay cifras ni identificadores reales. Los ejemplos son sintéticos: VF-nn es un vuelo ficticio; «miembro B», un miembro del equipo ficticio.

**Fuentes y etiquetas:** las mismas del [entendimiento](1-entendimiento.md): `[S mm:ss]` para la sesión del 2026-12-09, `[R mm:ss]` para la reunión de arranque y `[LLC Lnn]` para la guía de la LLC, que no se versiona. Etiquetas: **Explícito**, **Inferido** y **Por confirmar**.

## 1. Modelo de proceso (proceso actual)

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

### 3.4 Huecos, solapes y umbrales declarados

| ID | Tipo | Descripción | Tabla | Fuente | Pregunta |
|---|---|---|---|---|---|
| H-T6-11 | Hueco | Titular de la tarjeta y viajero distintos | 3.2 | [S 30:32], [S 41:18] | P-T6-05 |
| H-T6-12 | Hueco | Aerolíneas asociadas al programa principal frente a «la empresa solo tiene cuenta en American Airlines» | 3.2 | [R 48:08], [S 41:46–42:11] | P-T6-09 |
| H-T6-13 | Hueco | Vuelo del socio que no aparece en su cuenta personal: ¿se revisa la de empresa? («dos chequeos») | 3.2 | [S 40:58] | P-T6-05 |
| H-T6-14 | Hueco | Vuelo que acumula a la vez en la cuenta de empresa y en la personal (capa C) | 3.2 y 3.3 | [Investigación](../../../investigacion/plataformas/acceso-programas-fidelidad.md) | P-T6-05 |
| H-T6-15 | Hueco | Vuelo que aparece sin puntos visibles: criterio de «confirmado» | 3.3 | [S 39:26] | P-T6-03 |
| H-T6-16 | Hueco | Cómo se revisan las compras directas a la aerolínea | 3.1 | [R 48:08] | P-T6-07 |
| H-T6-17 | Hueco | Vuelo cambiado, no cancelado; vuelo pagado con un crédito de viaje | 3.1 | D-T9-11 | P-T6-15 |
| H-T6-18 | Umbral | Margen de espera: entrada documentada, sin valor | 3.3 | [R 45:22] | P-T6-M03 |
| H-T6-19 | Solape | Vuelo con reserva y cancelado: lo cumplen R-T6-01 y R-T6-04 | 3.1 | — | Resuelto por prioridad: gana R-T6-01 |
| H-T6-20 | Hueco | El número de viajero frecuente de la reserva podría decidir la cuenta mejor que la tarjeta | 3.2 | — | P-T6-06 |
| H-T6-21 | Conjunto de referencia | No hay historial de verificaciones porque el resultado no se anota. Las tablas no se pueden contrastar con casos pasados; habrá que juntar casos nuevos | Todas | [S 39:26] | P-T6-04; línea base |

## 4. Modelo de control

### 4.1 Autonomía actual por etapa

| Etapa | Qué incluye | Quién lo hace | Escalón actual | Aprobación | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| Obtener | Leer los viajes y recibos de Expedia; leer las cuentas de las aerolíneas | El asistente en Expedia, con la sesión de Daniel; Daniel en las aerolíneas | Lectura automática en Expedia; manual en las aerolíneas | Daniel inicia la sesión | [S 27:15–28:27], [S 53:58–54:17] | Explícito |
| Analizar | Cruzar reservas y cargos | El asistente informa; Daniel decide | Sugerencia | — | [S 36:39–37:23] | Explícito |
| Decidir | Qué entra, qué cuenta se mira y si el vuelo tiene puntos | Daniel | Manual | — | [S 30:32], [S 37:23], [S 39:26] | Explícito |
| Ejecutar | Anotar el resultado, reclamar millas, crear programas | Nadie, hoy | No existe | — | [S 39:26] | Explícito que no se anota. Reclamos y altas: Por confirmar (P-T6-03) |

### 4.2 Matriz de riesgos y controles

| ID | Riesgo | Control | Estado | Evidencia | Responsable | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|
| C-T6-01 | Credenciales expuestas al asistente o en documentos | Daniel inicia la sesión; el asistente no recibe credenciales; no se anotan credenciales en ninguna parte (RG-06) | Existe como práctica | Ninguna hoy. Propuesta: anotar en el autorregistro quién inició la sesión | Daniel | [S 28:27] | Explícito el control. La evidencia: propuesta |
| C-T6-02 | El registro de usuarios se usa como base de acceso del agente | No pedir ni copiar el registro, solo su estructura; decidir antes la vía de acceso (P-28) | Propuesto | Decisión escrita de Miki | Miki; Daniel | [S 42:34], [S 54:17] | Explícito el riesgo. El control: propuesto |
| C-T6-03 | Entrar a una cuenta personal sin autorización del titular | Autorización del titular antes de entrar | Mencionado, no observado | Ninguna hoy. Propuesta: autorización escrita | Titular de la cuenta; Daniel | [S 38:32] | Explícito como necesidad |
| C-T6-04 | Un código de acceso se reenvía o se anota | El código lo usa solo quien lo recibe; nunca se reenvía ni se anota | Propuesto | Ninguna | Titular de la cuenta | RG-06 | Inferido |
| C-T6-05 | El vuelo se atribuye a la cuenta equivocada | Contrastar el recibo (viajero y recorrido) y confirmar en la cuenta del programa | Existe | Recibo de Expedia y línea de actividad; hoy no se guardan | Daniel | [S 29:57–30:15], [S 39:26] | Explícito |
| C-T6-06 | Un cargo se toma por vuelo sin serlo | Buscar la reserva; descartar si no la hay (R-T6-02) | Existe | Resumen del asistente | Daniel | [S 37:07–37:23] | Explícito |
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

### 4.3 Puntos de aprobación

| Acción | Quién aprueba | Cuándo | Fuente | Etiqueta |
|---|---|---|---|---|
| Entrar a una cuenta personal | El titular de la cuenta | Antes | [S 38:32] | Explícito como necesidad |
| Crear un programa de fidelidad | Miki | Antes | [R 45:22], [metodología](../../00-metodologia.md) | Explícito |
| Reclamar millas a una aerolínea | Daniel, con los umbrales de Miki | Antes | [Metodología](../../00-metodologia.md), «Autonomía» | Inferido |
| Cambiar las tablas 3.1 a 3.3 | Daniel propone; Miki aprueba el modelo futuro | Antes de usarlas | [Metodología](../../00-metodologia.md), «Papeles» | Explícito |
| Incluir cuentas personales u hoteles | Miki | Antes de ampliar el alcance | D4; P-T6-M02 | Explícito |

### 4.4 Qué nunca se sobrescribe

- **La actividad y el saldo del proveedor.** Son la fuente de verdad; un acumulado interno no los corrige [R 47:50]. — Explícito
- **Lo que escribe T4 en el Excel.** T6 no cambia categorías, colores ni columnas que llena T4 [LLC L76]. — Inferido
- **Lo que Daniel anote en «Action» o «Points & Rewards», si lo hace.** — Inferido (H-T6-03)
- **Las credenciales y el registro de usuarios.** No se copian ni se guardan (RG-06). — Explícito
- **El proceso manual.** Sigue siendo el oficial hasta que termine la fase 5 ([metodología](../../00-metodologia.md), «Rapidez sin saltarse fases»). — Explícito

### 4.5 Cómo se vuelve al proceso manual

- Hoy solo la lectura de Expedia la hace el asistente; las aerolíneas son manuales [S 53:58–54:17]. — Explícito
- Si el asistente falla, Daniel puede revisar los viajes de Expedia a mano. — Inferido; Por confirmar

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
