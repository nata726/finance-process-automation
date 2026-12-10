# IFCORE-619 — Mapa de flujos, contexto y accesos

**Estado:** borrador · **Fecha:** 2026-12-10

Espacio visual del [levantamiento de IFCORE-619](IFCORE-619-levantamiento.md). Muestra tres cosas:

- cómo trabaja hoy el asistente de Daniel;
- de qué cuentas sale cada dato;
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

## 2. Cuent```mermaid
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
```re autorización"| T9
```

El detalle de cada cuenta está en la tabla «Cuentas y accesos que usa el proceso» del [levantamiento](IFCORE-619-levantamiento.md). Se documenta **sin contraseñas ni códigos**.

## 3. Qué cuenta revisar primero

Orden propuesto según el riesgo y el uso. Es Inferido, y se confirma con Daniel y Fabián.

| # | Cuenta | Por qué primero | Qué revisar | Con quién |
|---|---|---|---|---|
| 1 | **Expedia** | La usan T6 y T9, ya está automatizada con la sesión del navegador de Daniel, y sus condiciones de uso prohíben el acceso con robots o scrapers | Qué producto y qué cuenta usa la empresa; si existe una vía oficial (API de socios, informes, exportación) | Daniel, y Expedia por soporte ([investigación](../../investigacion/plataformas/acceso-reservas-expedia.md)) |
| 2 | **Bancos de los CSV** | Es la entrada de T4, la tarea de mayor frecuencia | Qué bancos son; si el módulo de gastos ya recibe esas transacciones por Plaid [R 40:24] y podría exportarlas (P-29) | Daniel y Fabián |
| 3 | **Ubicación del Excel** | Define cómo se puede actualizar sin depender de la sesión de una persona | Si está en el equipo de Daniel, en Drive u otro; quién es su dueño | Daniel |
| 4 | **American Airlines, cuenta empresarial** | Daniel ya es administrador, y el programa empresarial tiene un portal para gestores de viaje | Qué rol permite consultar la actividad por vuelo | Daniel ([investigación](../../investigacion/plataformas/acceso-programas-fidelidad.md)) |
| 5 | **Correo** | Es la fuente de las cancelaciones (T9) | Autorización de cada titular (P-11) | Miki y los titulares |

## 4. El inicio de sesión y los controles anti-bots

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

**Por confirmar:**

- qué producto usa la empresa en cada plataforma;
- si existen roles o APIs para estas cuentas concretas;
- qué condiciones de uso rigen cada cuenta.

Las preguntas ya están en [P-28](../01-contexto/preguntas-abiertas.md) y [P-29](../01-contexto/preguntas-abiertas.md).
