---
tipo: diseno
estado: borrador
fecha: 2026-12-31
vigencia: vigente
---

# 1. Cómo funciona la conexión

**Estado:** borrador · **Fecha:** 2026-12-31 · [Volver a la portada](README.md)

Un administrador autoriza una compañía una sola vez, en su navegador. Después el programa consulta solo, sin contraseña.

## Las piezas

```mermaid
flowchart LR
    subgraph client ["Personas"]
        administrador["Administrador de la compañía"]
        persona["Persona en el chat"]
    end
    subgraph gateway ["Entrada"]
        asistente["Asistente de Finanzas"]
    end
    subgraph service ["Automatización"]
        servicio["Servicio de Finanzas"]
        conector["Conector de QuickBooks"]
    end
    subgraph datastore ["En el equipo"]
        configuracion["Datos de la aplicación"]
        llavero["Llavero de macOS"]
    end
    subgraph external ["Proveedor"]
        quickbooks["API de QuickBooks"]
    end
    persona -->|"Pregunta"| asistente
    administrador -->|"Autoriza una vez"| conector
    asistente -->|"Pide la lectura"| servicio
    servicio -->|"Consulta"| conector
    conector -->|"Lee"| configuracion
    conector <-->|"Lee y guarda la clave"| llavero
    conector -.->|"Solo lectura"| quickbooks
```

## Autorizar una compañía: una sola vez

```mermaid
sequenceDiagram
    participant Administrador
    participant Automatizacion
    participant QuickBooks
    participant Llavero
    Automatizacion->>Administrador: Abre la página de autorización
    Administrador->>QuickBooks: Entra, elige la compañía y pulsa Connect
    QuickBooks-->>Automatizacion: Devuelve un código a la dirección registrada
    Automatizacion->>QuickBooks: Cambia el código por el acceso
    QuickBooks-->>Automatizacion: Acceso y clave de renovación
    Automatizacion->>Llavero: Guarda la clave de renovación
    Automatizacion->>QuickBooks: Lee el nombre de la compañía
```

La contraseña se escribe en la página del proveedor: el programa no la ve. La compañía se anota como conectada solo después de guardar la clave y leer su nombre. — Explícito (código)

## Consultar: cada vez

```mermaid
sequenceDiagram
    participant Automatizacion
    participant Llavero
    participant ClavesQuickBooks
    participant ApiQuickBooks
    Automatizacion->>Llavero: Pide la última clave de renovación
    Llavero-->>Automatizacion: La entrega
    Automatizacion->>ClavesQuickBooks: Pide un acceso nuevo
    ClavesQuickBooks-->>Automatizacion: Acceso de una hora y clave vigente
    Automatizacion->>Llavero: Guarda la clave si cambió
    Automatizacion->>ApiQuickBooks: Consulta, solo lectura
    ApiQuickBooks-->>Automatizacion: Compañía, cuentas y movimientos
```

**Cuánto dura cada cosa** — Explícito ([documentación del proveedor](https://developer.intuit.com/app/developer/qbo/docs/develop/authentication-and-authorization/faq), consultada el 2026-12-30):

- el acceso, una hora; se renueva al vencer, no en cada consulta;
- la clave de renovación cambia cada 24 horas;
- vence a los 100 días sin uso y, en todo caso, a los cinco años. Entonces hay que volver a autorizar.

## Dónde queda cada clave

| Dato | Dónde | Quién lo pone |
|---|---|---|
| Client ID y Client secret de la aplicación | `laboratorio/finanzas/conectores/.env`, que git ignora. En un servidor, variables de entorno | Una persona, una vez |
| Clave de renovación de cada compañía | Llavero de macOS | El programa; nadie la copia a mano |
| Acceso de una hora | Solo en memoria | El programa |
| Nombre e identificador de cada compañía conectada | Un registro en el equipo, fuera del repositorio | El programa |

El modelo de lenguaje no recibe claves ni el identificador de la compañía: solo nombres y recuentos. — Explícito (código)

## Los límites de seguridad

| Límite | Cómo se cumple |
|---|---|
| Solo lectura | El permiso del proveedor no tiene esa versión. La pone el código: una lista cerrada de tres lecturas (compañía, consulta de cuentas e informe de movimientos) |
| Prueba y producción no se mezclan | Usan datos con nombres distintos. Lo real exige escribir `--produccion` |
| Una respuesta ajena no conecta | Cada autorización lleva una marca única que se comprueba al volver |
| La clave no viaja a otro sitio | No se siguen redirecciones |
| Un fallo no se lee como cero | Si QuickBooks no responde o responde incompleto, dice «sin dato» |

**Límites conocidos:**

- **No hay una orden para desconectar.** Cómo se corta el acceso está en [pasar a las compañías reales](4-pasar-a-companias-reales.md#cómo-se-detiene).
- **El Llavero solo existe en macOS.** Para un servidor hay que cambiar dónde se guarda la clave.

## Lo que recomendó Tecnología y cómo se aplicó

Fuente: [sesión del 30 de diciembre](../../../02-entendimiento/sesiones/2026-12-30-suscripciones-y-quickbooks.md). — Explícito

| Recomendación | Cómo se aplicó |
|---|---|
| Una aplicación aparte, para no invalidar la clave de la que ya funciona [07:27, 09:15] | Solo se usa la aplicación nueva |
| Solo el permiso de contabilidad [08:02] | Es el único que se pide |
| Guardar siempre la última clave de renovación [08:29, 09:15] | Se guarda antes de consultar, y dos procesos del mismo equipo nunca la renuevan a la vez |
| Si se pierde, se genera otra [08:41] | El programa avisa y pide volver a conectar |
| Probar primero en desarrollo [08:41] | Es el modo normal |
