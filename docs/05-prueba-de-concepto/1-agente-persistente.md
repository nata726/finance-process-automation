---
tipo: prueba-de-concepto
estado: borrador
fecha: 2026-12-16
vigencia: respaldo
---

# El agente persistente

**Estado:** borrador · **Fecha:** 2026-12-16 · **Datos:** ficticios

## Qué significa «persistente»

- **Queda encendido.** Hermes permanece en el equipo y su programador despierta el ciclo. Nadie da una orden cada vez.
- **Recuerda.** Sabe qué correos ya procesó, qué quedó pendiente y qué hizo en cada ciclo.
- **Se recupera.** Si se corta a la mitad, el ciclo siguiente lo nota, vuelve a mirar todo y no duplica.

**Lo que falta para que sea persistente de verdad:**

- **Encenderse solo.** Hace falta instalarlo como servicio que arranque al iniciar sesión. No se ha hecho: es una decisión para la operación.
- **No dormirse.** Si el equipo se duerme o está apagado, el ciclo no corre a su hora. Para la prueba basta con cambiar el ajuste de reposo y dejarlo conectado; para operar conviene un equipo dedicado. No se ha ensayado qué hace el programador al despertar.

## Hasta dónde llega solo

Propuesta de niveles, para subir uno a la vez. — Por confirmar

| Nivel | Qué hace solo | Estado |
|---|---|---|
| 1. Con una orden | Corre una vez, cuando alguien lo pide | Funciona con datos ficticios |
| 2. Programado, en sombra | Despierta, propone e informa. No escribe | Funciona con datos ficticios |
| 3. Programado, con copia | Además escribe la copia y la comprueba | Funciona con datos ficticios |
| 4. Escribir en el libro maestro | — | Fuera de esta propuesta |

**No usa un modelo de lenguaje en el ciclo.** Las reglas, los cálculos y el informe son código. En un ensayo anterior, un modelo local hizo bien el libro, pero contó cosas falsas en dos de tres corridas. Por eso el informe no lo redacta un modelo.

## El ciclo diario

```mermaid
flowchart TB
    disparo["Llega la hora fijada"] --> politica{"¿La política está completa?"}
    politica -->|"No"| noEnciende["No trabaja y dice qué falta"]
    politica -->|"Sí"| accesos["Revisa qué fuentes están autorizadas"]
    accesos --> entradas["Lee correo y portal"]
    entradas --> novedades{"¿Cambió algo?"}
    novedades -->|"No"| registrar["Registra el ciclo"]
    novedades -->|"Sí"| procesar["Categoriza, busca abonos y sigue millas"]
    procesar --> modo{"¿En qué modo está?"}
    modo -->|"Sombra"| propone["Propone, sin tocar la copia"]
    modo -->|"Copia"| escribe["Escribe la copia y la comprueba"]
    propone --> contrasta["Contrasta con el ERP"]
    escribe --> contrasta
    contrasta --> registrar
```

## Cómo termina un ciclo

```mermaid
stateDiagram-v2
    [*] --> Trabajando
    Trabajando --> Completo: todo resuelto
    Trabajando --> ConPendientes: hay algo por decidir
    Trabajando --> SinNovedades: nada cambió
    Trabajando --> NecesitaPersona: el portal pide clave o código
    Trabajando --> Fallido: error o tiempo agotado
    Completo --> [*]
    ConPendientes --> [*]
    SinNovedades --> [*]
    NecesitaPersona --> [*]
    Fallido --> [*]
```

Si llega la hora y otro ciclo sigue corriendo, el nuevo no empieza.

## El registro, cada 24 horas

Daniel tiene un proyecto de registro donde consulta el historial. Ese proyecto **lee**; no ejecuta, no decide y no cambia el libro.

```mermaid
sequenceDiagram
    participant Programador
    participant Ciclo
    participant Registro
    participant ServidorMCP
    participant ProyectoDeRegistro
    participant Daniel
    Programador->>Ciclo: Despierta a la hora fijada
    Ciclo->>Registro: Guarda informe, recorrido y cierre
    ProyectoDeRegistro->>ServidorMCP: Pide lo nuevo
    ServidorMCP->>Registro: Lee y comprueba que nadie lo cambió
    ServidorMCP-->>ProyectoDeRegistro: Entrega ciclos y pendientes en orden
    ProyectoDeRegistro-->>Daniel: Muestra qué pasó y qué espera su decisión
    Daniel->>Ciclo: Anota su decisión para el próximo ciclo
```

Cada ciclo deja cuatro archivos: el informe, el recorrido con la hora de cada paso, el detalle de cada movimiento y un cierre con la huella del ciclo anterior. Si alguien edita o quita un ciclo viejo, la comprobación lo muestra.

**Límite:** quien pueda escribir en la carpeta podría rehacer toda la cadena. Para notarlo, el proyecto de registro guarda aparte la última huella que leyó.

### Cómo consulta el proyecto de registro

Por un servidor MCP local, de solo lectura, que el propio asistente abre en el equipo. El agente guarda y el asistente pregunta: no se encontró una forma documentada de que un programa local escriba por su cuenta en una conversación. — Explícito

| Consulta | Qué entrega |
|---|---|
| `resumen_del_dia` | Ciclos, cómo terminaron, cuánto se escribió y hace cuánto corrió el último |
| `ver_pendientes` | Casos abiertos, en orden, con su motivo y quién decide |
| `leer_ciclo` | Todo lo de un ciclo |
| `buscar_movimiento` | En qué ciclos aparece un movimiento y qué pasó |
| `comprobar_historial` | Si alguien cambió o quitó un ciclo |

Ninguna consulta recibe rutas, escribe ni aprueba.

- **Por confirmar:** que una tarea programada del asistente pueda usar un servidor local cada 24 horas. Si no puede, Daniel pregunta a mano o se lee la carpeta.
- **Salida de datos:** lo que el asistente lee sale del equipo hacia su servicio. Con datos reales depende de P-03.

## La política: lo que fija una persona

El agente la lee y no la puede ampliar. Si falta un campo o pide más permisos, no enciende.

| Campo | Valor de la prueba | Quién lo decidiría |
|---|---|---|
| Horario | Todos los días a las 7:00, hora de Bogotá | Daniel |
| Modo | Sombra: propone y no escribe | Daniel y Miki |
| Procesos | Categorización, vuelos cancelados y millas | Miki |
| Remitentes permitidos | Uno, inventado | Daniel |
| Límites | 10 minutos por ciclo y un reintento | Fabián |
| Tiempo que se guarda el registro | Sin definir | Miki |

## Seguridad

| Riesgo | Control | Probado |
|---|---|---|
| Que cambie el libro maestro | Solo escribe en una copia. El maestro lo actualiza Daniel | Sí |
| Que escriba algo sin revisar | Modo sombra hasta que una persona lo cambie | Sí |
| Un correo falso | Lista de remitentes y autenticación del servidor propio; si falla, se aparta | Sí |
| Instrucciones escondidas en un correo | El texto no se interpreta y los enlaces no se abren | Sí |
| Que use una fuente sin permiso | Cada fuente tiene ficha con titular, autorización, alcance y vencimiento | Sí |
| Que escriba en el ERP | El conector solo conoce tres consultas de lectura | Sí |
| Que se quede trabado | Límite de tiempo, un reintento y un solo ciclo a la vez | Sí |
| Que salga a internet | Hermes corre aislado, sin red externa | Sí, en macOS |
| Robo de credenciales | No usa ninguna. Las reales irían en un gestor de secretos | No aplica todavía |

El aislamiento usa una función de macOS que Apple marca como obsoleta. Sirve para ensayar; para operar hace falta otro.
