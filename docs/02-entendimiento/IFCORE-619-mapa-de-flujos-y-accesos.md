# IFCORE-619 — Mapa de flujos, contexto y accesos

**Estado:** borrador · **Fecha:** 2026-12-10

Espacio visual del [levantamiento de IFCORE-619](IFCORE-619-levantamiento.md). Muestra cuatro cosas:

- cómo trabaja hoy el asistente de Daniel;
- de qué cuentas sale cada dato;
- cómo se segmentan las cuentas y cuáles entran en el MVP;
- en qué orden conviene revisar los accesos.

Las líneas discontinuas son lo que está **por confirmar**. Se actualiza cada vez que llega una fuente nueva, como los archivos MD de Daniel, el Excel o el inventario de cuentas.

**Fuentes:** [S mm:ss] = [sesión de observación](sesiones/2026-12-09-observacion.md); [R mm:ss] = [reunión de arranque](../01-contexto/2026-12-09-reunion-arranque.md).

## 1. El contexto del asistente de Daniel

Daniel tiene un proyecto del asistente por tarea, cada uno con un «blueprint» general y un archivo MD por tarea [S 08:45–09:49]. Según Fabián, estos flujos dependen de archivos que se generan en una carpeta, y algunos informes se arman con otros informes (conversación del 2026-12-10).

```mermaid
flowchart LR
    subgraph Daniel["Daniel"]
        D1["Descarga los CSV del banco"]
        D2["Revisa lo nuevo (naranja)<br/>y marca dudas (amarillo)"]
        D3["Inicia sesión en Expedia<br/>en su navegador"]
    end
    subgraph Asistente["Proyectos de su asistente"]
        P1["Categorización<br/>blueprint + MD"]
        P2["Expedia<br/>blueprint + MD + código"]
        P3["Informe de recibos<br/>blueprint + MD"]
    end
    subgraph Datos["Archivos y sistemas"]
        C["Carpeta de CSV<br/>(marca de procesado)"]
        X["Excel financiero<br/>pestañas: cuenta corriente y tarjetas"]
        E["Expedia: viajes y recibos"]
        ERP["ERP: transacciones<br/>con y sin recibo"]
    end
    subgraph Informes["Informes que dependen del Excel"]
        I1["Pérdidas y ganancias"]
        I2["Panel"]
        I3["Previsión de caja"]
        I4["Informe"]
    end
    D1 --> C --> P1 --> X
    X --> D2
    D3 --> E --> P2
    P2 -.-> X
    ERP --> P3 --> X
    X --> I1
    X --> I2
    X --> I3
    X --> I4
    I1 -.-> I4
```

| Proyecto | Lee | Escribe | Fuente | Por confirmar |
|---|---|---|---|---|
| Categorización | CSV de la carpeta; historial del Excel | Pestañas del Excel, con marcas de color | [S 11:35–13:43] | Las instrucciones exactas (archivos MD) y la ruta del Excel |
| Expedia | Viajes y recibos, en el navegador de Daniel | Asociación cargo ↔ vuelo | [S 27:15–30:32], [S 36:39–37:07] | Si escribe en el Excel o solo informa |
| Informe de recibos | ERP, conectado al Excel | Listado de transacciones sin recibo | [S 03:29–04:38] | Cómo se conecta al ERP |
| Cadena de informes | Las pestañas del Excel | Pérdidas y ganancias, panel, previsión de caja, informe | [S 15:06–15:28] | Qué informe depende de cuál (duda E-13 del levantamiento) |

## 2. Cuentas y accesos por tarea

```mermaid
flowchart LR
    subgraph T4["T4 · Categorización"]
        B["Bancos: cuenta corriente y tarjetas"]
        PL["Plaid hacia el ERP<br/>(cuentas de EE. UU.)"]
        NO["Proveedor de nómina"]
        XL["Excel financiero"]
    end
    subgraph T6["T6 · Vuelos y puntos"]
        EX["Expedia"]
        AA["American Airlines<br/>cuenta empresarial"]
        AP["Cuentas personales<br/>de aerolíneas"]
        V["Verificación de vuelos y puntos"]
    end
    subgraph T9["T9 · Reembolsos"]
        CO["Correo: avisos de cancelación"]
        EX2["Expedia: itinerarios cancelados"]
        R["Conciliación cargo y abono"]
    end
    B -->|"Daniel descarga CSV"| XL
    PL -.->|"¿podría reemplazar la descarga?"| XL
    NO -.->|"API en gestión"| XL
    EX -->|"sesión de Daniel en su navegador"| V
    AA -->|"Daniel, administrador"| V
    AP -.->|"código al correo de cada titular"| V
    CO -.->|"requiere autorización"| R
    EX2 --> R
```

El detalle de cada cuenta está en la tabla «Cuentas y accesos que usa el proceso» del [levantamiento](IFCORE-619-levantamiento.md). Se documenta **sin contraseñas ni códigos**.

## 3. Cuentas por segmento y alcance del MVP

Todas las cuentas y plataformas que se mencionaron en la reunión de arranque [R] y en la sesión de observación [S], agrupadas en siete segmentos. La propuesta de MVP es **Inferido**: Daniel marca qué cuentas se pueden usar para arrancar, y el orden de las entidades lo fijó Miki: primero Inflight LLC [R 49:01–51:19] ([R6](../03-restricciones-y-riesgos/restricciones-y-criterios.md)).

```mermaid
flowchart LR
    subgraph S1["1 · Bancos y tarjetas"]
        B1["Inflight LLC, EE. UU.<br/>cuenta corriente y tarjetas"]
        B2["Tarjetas subordinadas"]
        B3["Cuentas de Colombia<br/>Bancolombia"]
    end
    subgraph S2["2 · Nómina"]
        N1["Proveedor de nómina"]
    end
    subgraph S3["3 · Reservas de viaje"]
        R1["Expedia"]
        R2["Booking"]
    end
    subgraph S4["4 · Aerolíneas y puntos"]
        A1["American Airlines<br/>cuenta empresarial"]
        A2["Avianca"]
        A3["Iberia"]
        A4["Cuentas personales<br/>de aerolíneas"]
    end
    subgraph S5["5 · Transporte y alojamiento"]
        U1["Uber"]
        U2["Lyft"]
        U3["Airbnb"]
    end
    subgraph S6["6 · Correos"]
        C1["Correos del equipo<br/>pagos y facturas"]
        C2["Correo de Alejandro<br/>cancelaciones"]
        C3["Correo de los extractos<br/>por confirmar"]
    end
    subgraph S7["7 · Destinos"]
        D1["Excel financiero"]
        D2["ERP, módulo de gastos"]
    end
    classDef mvp fill:#d4edda,stroke:#2e7d32
    classDef ola2 fill:#fff3cd,stroke:#b8860b
    classDef ola3 fill:#e3e8f0,stroke:#5a6b85
    classDef fuera fill:#f8d7da,stroke:#a94442,stroke-dasharray:4 3
    class B1,D1,D2 mvp
    class B2,N1,R1,A1,C2 ola2
    class R2,A2,A3,U1,U2,U3,C1 ola3
    class B3,A4 fuera
```

Verde: MVP. Amarillo: segunda ola. Gris: tercera ola. Rojo punteado: fuera por ahora. Sin color: por confirmar.

| Segmento | Cuenta o plataforma | Tarea | Cómo se obtiene hoy | Fuente | Propuesta |
|---|---|---|---|---|---|
| 1. Bancos y tarjetas | Inflight LLC, EE. UU.: cuenta corriente y tarjetas de crédito | T4 | Daniel descarga los CSV; las cuentas también llegan por Plaid al módulo de gastos | [S 11:55], [S 16:46], [R 40:24] | **MVP** |
| 1. Bancos y tarjetas | Tarjetas subordinadas | T4 | Solo la principal está conectada; Plaid no siempre dice qué subtarjeta se usó. Miki pidió comprobar antes de conectarlas | [R 25:07–28:01] | Segunda ola |
| 1. Bancos y tarjetas | Cuentas de Colombia, Bancolombia | T4 | Plaid no las conecta; los extractos de las personales pueden salir cada tres meses. Fabián revisa el open banking | [R 53:36–54:50] | Fuera por ahora |
| 2. Nómina | Proveedor de nómina | T4 | El extracto solo muestra el nombre del proveedor; Daniel categoriza por historial. Está en gestión un acceso para una API | [S 21:02–23:37] | Segunda ola. En el MVP, sus cargos se categorizan por historial |
| 3. Reservas de viaje | Expedia | T6, T9 | Sesión de Daniel en su navegador; sus condiciones prohíben robots | [S 26:22–30:32], [S 45:01] | Segunda ola, con una vía permitida (sección 5) |
| 3. Reservas de viaje | Booking | T7 | Mencionada como plataforma que se usa | [R 59:45] | Tercera ola |
| 4. Aerolíneas y puntos | American Airlines, cuenta empresarial | T6 | Daniel es administrador | [S 38:16] | Segunda ola: es el programa de Inflight LLC, que va primero ([R7](../03-restricciones-y-riesgos/restricciones-y-criterios.md)) |
| 4. Aerolíneas y puntos | Avianca | T6 | Vuelos de Alejandro; hay que pedir las credenciales | [S 41:46–43:23] | Tercera ola |
| 4. Aerolíneas y puntos | Iberia | T6 | Daniel entra a mano | [S 53:58] | Tercera ola |
| 4. Aerolíneas y puntos | Cuentas personales de aerolíneas | T6 | Cada titular; el código llega a su correo | [S 31:01–31:26] | Fuera por ahora |
| 5. Transporte y alojamiento | Uber, Lyft y Airbnb | T7 | Cada persona envía el recibo desde su cuenta. Miki propuso cuentas empresariales | [R 58:16–59:56] | Tercera ola |
| 6. Correos | Correos del equipo con avisos de pago y facturas | T7 | Vinculados a la cuenta de Gmail de cada persona | [R 57:32] | Tercera ola, con autorización (P-11) |
| 6. Correos | Correo de Alejandro con avisos de cancelación | T9 | Daniel lo revisa a mano | [S 45:01–46:56] | Segunda ola, con autorización (P-11) |
| 6. Correos | Correo al que llegan los extractos | T4 | No se habló en las grabaciones | — | Por confirmar con Daniel |
| 7. Destinos | Excel financiero | T4 | El asistente de Daniel escribe en sus pestañas | [S 11:55–15:28] | **MVP** |
| 7. Destinos | ERP, módulo de gastos | T4 | Recibe las cuentas de EE. UU. por Plaid; podría ser la fuente del MVP | [S 14:29–15:37] | **MVP**, por confirmar con Fabián (P-29) |

**Por qué este MVP** (Inferido):

- Inflight LLC es la primera entidad en el orden que fijó Miki.
- Daniel ya descarga esos CSV y las cuentas ya llegan al módulo de gastos: no hace falta entrar a plataformas de terceros ni manejar códigos de verificación.
- Es la entrada de la tarea más frecuente, la categorización.
- Lo que necesita la sesión o la autorización de otras personas entra después, cuando haya una vía permitida.

El orden de la sección 4 no es el del MVP. Expedia se revisa primero porque su acceso es el que más tarda en resolverse, aunque entra en la segunda ola. La tercera ola corresponde a T7, que hoy está fuera del ticket.

**Ficha de cada cuenta.** Para normalizar el inventario, cada cuenta se describe con los mismos campos:

- entidad y segmento;
- cuenta o plataforma, y si es de la empresa o personal;
- titular y quién entra;
- qué dato sale y cómo sale hoy: descarga, correo, Plaid o portal;
- a qué correo llegan los extractos, las facturas o los avisos;
- con qué frecuencia;
- a dónde llega el código de verificación;
- qué tarea alimenta y en qué ola entra.

## 4. Qué cuenta revisar primero

Orden propuesto según el riesgo y el uso. Es Inferido, y se confirma con Daniel y Fabián.

| # | Cuenta | Por qué primero | Qué revisar | Con quién |
|---|---|---|---|---|
| 1 | **Expedia** | La usan T6 y T9, ya está automatizada con la sesión del navegador de Daniel, y sus condiciones de uso prohíben el acceso con robots o scrapers | Qué producto y qué cuenta usa la empresa; si existe una vía oficial (API de socios, informes, exportación) | Daniel, y Expedia por soporte ([investigación](../../investigacion/plataformas/acceso-reservas-expedia.md)) |
| 2 | **Bancos de los CSV** | Es la entrada de T4, la tarea de mayor frecuencia | Qué bancos son; si el módulo de gastos ya recibe esas transacciones por Plaid [R 40:24] y podría exportarlas (P-29) | Daniel y Fabián |
| 3 | **Ubicación del Excel** | Define cómo se puede actualizar sin depender de la sesión de una persona | Si está en el equipo de Daniel, en Drive u otro; quién es su dueño | Daniel |
| 4 | **American Airlines, cuenta empresarial** | Daniel ya es administrador, y el programa empresarial tiene un portal para gestores de viaje | Qué rol permite consultar la actividad por vuelo | Daniel ([investigación](../../investigacion/plataformas/acceso-programas-fidelidad.md)) |
| 5 | **Correo** | Es la fuente de las cancelaciones (T9) | Autorización de cada titular (P-11) | Miki y los titulares |

## 5. El inicio de sesión y los controles anti-bots

**Principio (Explícito):** no se eluden CAPTCHA, controles anti-bots ni límites de las plataformas.

- Expedia prohíbe en sus condiciones el acceso con robots, scrapers u otros medios automatizados y eludir sus límites. Ser titular de la cuenta o supervisar la herramienta no es una excepción demostrada ([investigación](../../investigacion/plataformas/acceso-reservas-expedia.md)).
- Es además un riesgo ya registrado: [RG-08](../03-restricciones-y-riesgos/riesgos-iniciales.md) y [RG-13](../03-restricciones-y-riesgos/riesgos-iniciales.md).

**Orden de preferencia para obtener cada dato.** Es una hipótesis para la fase de diseño y se decide con Fabián:

1. **El dato ya llega por una integración**, por ejemplo Plaid hacia el módulo de gastos.
2. **Una API o una exportación oficial** del proveedor.
3. **Un rol oficial de la cuenta** que permita consultar sin usar la identidad de otra persona. Ejemplos: el portal de gestores de viaje de AAdvantage Business, los roles de Iberia On Business.
4. **Notificaciones autorizadas**, como los correos de cancelación, con el permiso de su titular.
5. **Una sesión supervisada.** Una persona inicia sesión y resuelve el código, y el proceso solo lee. Solo es posible si las condiciones de la plataforma lo permiten.
6. **Seguir de forma manual**, si ninguna de las anteriores es posible. «No automatizar» también es un resultado válido.

**Los códigos de verificación:**

- Llegan al titular de cada cuenta y no se reenvían de forma automática.
- Un gestor de contraseñas de la empresa ayuda a centralizar y revocar accesos, pero no da permiso para usar la identidad de otra persona.

### Hasta dónde llega el acceso

Para cada cuenta se define un nivel de acceso. Es una propuesta (Inferido) que se decide con Daniel y Miki, y con Fabián en lo que pase por el ERP ([P-30](../01-contexto/preguntas-abiertas.md)).

| Nivel | Qué tiene Natalia | Credenciales |
|---|---|---|
| A. Archivos | Daniel exporta y comparte los archivos; nadie entra a la cuenta desde fuera | Ninguna |
| B. Correo | Lectura del buzón donde llegan los extractos, facturas o avisos, o de un buzón al que se reenvían | Las del correo, con permiso del titular ([P-11](../01-contexto/preguntas-abiertas.md)) |
| C. Integración | El dato llega al módulo de gastos por Plaid o por una API, y se exporta desde ahí | Las maneja el equipo técnico |
| D. Usuario propio | Un usuario a su nombre, con un rol de consulta en la plataforma | Propias; el código le llega a ella |
| E. Sesión supervisada | El titular inicia sesión y el proceso solo lee | Ninguna compartida; solo si las condiciones de la plataforma lo permiten |

**Propuesta por segmento:**

| Segmento | Ahora | Hacia dónde | Por confirmar |
|---|---|---|---|
| Bancos y tarjetas de Inflight LLC (MVP) | A: los CSV que descarga Daniel | C: exportar desde el módulo de gastos ([P-29](../01-contexto/preguntas-abiertas.md)) | Si los bancos envían el extracto por correo con el archivo o solo un aviso |
| Bancolombia y cuentas personales | A, si hace falta | — | Fuera por ahora |
| Nómina | A: los cargos en el extracto | C: la API en gestión | — |
| Expedia | A: lo que Daniel exporte | D, si existe un rol o un informe para empresas | Qué producto usa la empresa. Sin sesión automatizada |
| American Airlines empresarial e Iberia | A | D: un rol de gestor de viajes | Qué roles ofrece cada programa |
| Avianca | A | D, si existe | — |
| Uber, Lyft, Airbnb y Booking | A: los recibos que envía cada persona | D con cuentas empresariales [R 58:16], o B | Si la empresa abrirá esas cuentas |
| Correos de cancelaciones y de facturas | — | B, con permiso del titular | P-11 |
| Excel financiero | A: una copia | Permiso de lectura o edición sobre el archivo | Dónde está guardado |

**Trabajar solo desde el correo** sirve si el extracto llega adjunto. Muchos bancos solo avisan que el extracto está disponible y piden entrar a su página; en ese caso el correo no basta y el nivel posible es A o C. — Inferido, por confirmar con Daniel.

**Las credenciales:**

- Cada acceso es un usuario propio o un permiso de lectura que se puede quitar al terminar.
- Si hay que compartir un acceso de la empresa, va en un gestor de contraseñas de la empresa, con la autorización de Miki. Está por confirmar si existe uno.
- Ninguna credencial va al repositorio, a documentos, a mensajes ni a herramientas de IA.
- Nunca se usan contraseñas de otra persona ni códigos reenviados, ni se entra a cuentas personales.

**Por confirmar:**

- qué producto usa la empresa en cada plataforma;
- si existen roles o APIs para estas cuentas concretas;
- qué condiciones de uso rigen cada cuenta.

Las preguntas ya están en [P-28](../01-contexto/preguntas-abiertas.md), [P-29](../01-contexto/preguntas-abiertas.md) y [P-30](../01-contexto/preguntas-abiertas.md).
