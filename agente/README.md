---
tipo: guia
estado: borrador
fecha: 2026-12-31
vigencia: vigente
---

# El agente de Finanzas

**Estado:** borrador · **Fecha:** 2026-12-31 · **Ticket:** IFCORE-619

Aquí está todo lo del agente: el agente, su orquestación, sus herramientas, las conexiones y las pruebas. Las pruebas de concepto viven aparte, en [`laboratorio/`](../laboratorio/README.md).

**El agente se llama desde [`nucleo/agente.py`](nucleo/agente.py).** `make real` y `make practica` encienden un servidor de LangGraph, que lee [`langgraph.json`](nucleo/langgraph.json) y carga de ahí la variable `graph`.

Las reglas son una propuesta: falta que el Project Manager las valide.

## Órdenes

Se corren desde esta carpeta. `make`, sin nada más, muestra la lista completa.

```bash
make preparar      # la primera vez: instala las dependencias
make real          # enciende el agente con las cuentas reales; lo corre una persona autorizada
make conversar     # habla con él, desde la terminal
make salud-real    # comprueba que todo responda
make apagar-real   # lo apaga
make pruebas       # corre las pruebas automáticas del código
```

**El uso normal es con las cuentas reales.** Los datos inventados quedan solo para revisar el código, aquí y en GitHub: `make practica`, `make conversar PRACTICA=1` y `make apagar`. La práctica necesita una configuración que se crea una sola vez: `make configurar-practica MODELO=<proveedor:modelo>`. El paso a paso está en la [guía de la terminal](../docs/05-orquestacion/operacion-desde-la-terminal.md).

## Qué llama a qué

```mermaid
flowchart LR
    subgraph client ["Personas"]
        personaChat["Chat o terminal"]
    end
    subgraph gateway ["Entradas"]
        servidorAgente["Servidor de LangGraph"]
        supervisorHorario["Supervisor: horario"]
    end
    subgraph service ["Agente y sus manos"]
        nucleoAgente["Agente: nucleo/agente.py"]
        herramientasAgente["Herramientas: nucleo/herramientas"]
        servicioReglas["Servicio de reglas: servicio"]
        cuentasPortales["Acceso a portales: cuentas y puntos"]
    end
    subgraph datastore ["En el equipo"]
        sesionesAgente["Sesiones y memoria"]
        registroFacturas["Registro de facturas"]
    end
    subgraph external ["Fuera del equipo"]
        n8nFlujos["n8n: correo, códigos y Drive"]
    end
    personaChat -->|"Pide y aprueba"| servidorAgente
    servidorAgente -->|"Abre la conversación"| nucleoAgente
    supervisorHorario -->|"Vigila y pide a su hora"| servicioReglas
    nucleoAgente -->|"Elige qué usar"| herramientasAgente
    nucleoAgente -->|"Anota cada paso"| sesionesAgente
    herramientasAgente -->|"Encarga el trabajo"| servicioReglas
    servicioReglas -->|"Manda a entrar"| cuentasPortales
    cuentasPortales -->|"Guarda sin repetir"| registroFacturas
    servicioReglas -.->|"Entrega y pide códigos"| n8nFlujos
```

**Cómo se habla cada pieza:** n8n → servicio por HTTP con clave Bearer. El servicio → n8n con un aviso a la dirección de retorno, solo a los sitios de `AGENTE_AVISOS`. Núcleo → servicio por HTTP con la misma clave, desde el mismo equipo. Servicio → núcleo por la API del servidor de LangGraph, para explicar. [Detalle y arquitectura en el servidor](../docs/archivo/06-propuesta-final/README.md#3-arquitectura).

## Si quieres cambiar algo, abre esto

| Qué | Dónde |
|---|---|
| Cómo se comporta el agente | [`nucleo/instrucciones.md`](nucleo/instrucciones.md) |
| Qué sabe del proceso | [`nucleo/conocimiento/proceso.md`](nucleo/conocimiento/proceso.md) |
| Cómo trabaja cada reporte | [`nucleo/skills/`](nucleo/skills/README.md), una guía por proceso |
| Sus herramientas | [`nucleo/herramientas/`](nucleo/herramientas/), un archivo por tema |
| Qué corre directo y qué pide permiso | [`nucleo/permisos.py`](nucleo/permisos.py) y `PERMISOS`, en [`nucleo/agente.py`](nucleo/agente.py) |
| Qué queda escrito de cada sesión | [`nucleo/traza.py`](nucleo/traza.py) |
| El horario y la vigilancia | [`nucleo/supervisor.py`](nucleo/supervisor.py). El horario está apagado |
| Práctica o cuentas reales | [`nucleo/configuracion/`](nucleo/configuracion/), una carpeta para cada una |
| Entrar a Adobe o Amazon y bajar facturas | [`cuentas/`](cuentas/) |
| Una regla de un proceso | [`procesos/`](procesos/) |
| Un flujo de n8n | [`servicio/n8n/`](servicio/n8n/README.md) |

Si cambia una herramienta o un permiso, se actualiza también la [orquestación del agente](../docs/05-orquestacion/orquestacion-del-agente.md): una prueba los compara.

## Carpetas

| Carpeta | Qué tiene |
|---|---|
| [`nucleo/`](nucleo/README.md) | **El agente:** entrada, instrucciones, guías, herramientas, traza y supervisor |
| [`servicio/`](servicio/README.md) | Las reglas fijas, por HTTP: trabajos, aprobaciones, cruces y reportes. También los flujos de n8n y el contenedor |
| `cuentas/` | Entra a la cuenta de un proveedor en su propia ventana, baja lo que falta, lo registra una vez y lo entrega en Drive |
| [`puntos/`](puntos/README.md) | Millas: entrar a LifeMiles, leer la actividad y guardarla sin duplicados |
| `conectores/` | Las conexiones: `quickbooks_api.py`, `gmail.py` y `mcp_lectura.py` (ERP) solo leen. Lo demás son fichas de acceso y conexiones inventadas para practicar |
| `procesos/` | Las reglas de cada proceso y la lectura de documentos |
| `comun/` | Escritura y comparación del Excel, y datos ficticios |
| [`analitica/`](analitica/README.md) | El archivo que lee Excel y sus consultas de Power Query |
| `ocr/` | Lectura de facturas que llegan como imagen; lo leído así va a revisión |
| [`portales/`](portales/ENLACES.md) | Sitios inventados para practicar y las condiciones de los sitios reales |
| `datos/` | Datos inventados |
| `pruebas/` | Pruebas de todo menos el agente. Las del agente están en `nucleo/pruebas/` |
| `salidas/` | Lo que producen las ejecuciones. No se versiona |

**Archivos sueltos:** `catalogo.json` es la lista de reportes; `practica.py` prepara la práctica; `finanzas.py`, `finanzas.sh` y `directo.py` corren los procesos sin el agente, como en `make demo`; `instalar.sh` prepara los navegadores.

**`puntos/agente.py` no es el agente.** Son las órdenes para entrar a LifeMiles. Conserva ese nombre porque la copia instalada en el equipo lo busca así.

**Calidad:** `make pruebas` y `make lint`. La integración continua corre lo mismo en cada pull request, y las variables de cada pieza están en su `.env.example`.

## Los seis reportes

La lista vive en `catalogo.json`; el asistente la lee con la herramienta `ver_reportes`, que además dice si hoy hay una fuente real. Ningún modelo está validado.

| # | Reporte | Pregunta | Estado | Falta | Lo resuelve |
|---|---|---|---|---|---|
| 1 | Recibos pendientes | ¿Cuántos recibos faltan por titular, a hoy? | construido, por validar | Leer el módulo sin exportar a mano; la regla del falso pendiente; frecuencia, columnas y meses del reporte; comparar con el reporte del Project Manager del mismo día; validar los controles de la preparación | Tecnología, Project Manager y Gerente |
| 2 | QuickBooks sin categorizar | ¿Cuántas transacciones sin categorizar tiene cada compañía, a hoy? | falta la fuente | Qué cuenta como «sin categorizar»; una vía para leer la bandeja de pendientes, que la API contable no entrega; el archivo de categorías de cada compañía | Gerente, Tecnología y Project Manager |
| 3 | Inventario | ¿Qué equipos hay, cuánto costaron, dónde están y quién los usa? | construido en parte, por validar | Saber si el ERP llevará el inventario; una copia vigente del registro; formato y frecuencia del reporte; el usuario con que el agente entra a Amazon y la primera corrida real; las compras de otros comercios | Tecnología, Project Manager y Gerente |
| 4 | Puntos de fidelidad | ¿Qué vuelos de la empresa generaron puntos y cuáles no? | construido en parte, por validar | Saber si el reporte es vuelo por vuelo o de saldos; una vía permitida para cada programa; el margen de espera antes de decir «sin puntos» | Gerente y Project Manager |
| 5 | Gastos de TI | ¿Cuánto se paga en nube, servicios de IA, licencias y suscripciones? | espera al reporte de recibos | Validar primero el reporte de recibos; confirmar el alcance y los datos que identifican cada gasto | Gerente y Project Manager |
| 6 | Caja semanal | ¿Habrá caja suficiente para los gastos de las próximas semanas? | espera al reporte de recibos | Validar primero el reporte de recibos; confirmar el día y la vigencia del reporte; demostrar que da lo mismo que el Excel | Gerente y Project Manager |

**En pausa o fuera de los seis:**

| Tarea | Estado | Falta | Lo resuelve |
|---|---|---|---|
| Categorización del banco | funciona con datos ficticios | Las reglas reales y el Excel del Project Manager; validar el modelo; elegir la ruta | Project Manager; Tecnología y Gerente |
| Lote de categorías para QuickBooks | funciona con datos ficticios | Validar antes el reporte de sin categorizar; los accesos al módulo y a QuickBooks | Gerente y Tecnología |
| Vuelos cancelados | funciona con datos ficticios | Saber si hay casos suficientes; plazo y tolerancia; permiso para leer los avisos | Project Manager y Gerente |
| Comparación con TI | quizá no haga falta | Saber si todavía se usa | Tecnología |
| Registro de seguros | falta decidir el alcance | Saber si entra y qué documentos se pueden procesar | Gerente |
| Movimientos de Droneview | falta decidir el alcance | Saber si entra; tiene reglas propias | Gerente |
| Gastos de 36PP | falta decidir el alcance | Saber si entra; una cuenta se registra dos veces | Gerente y Project Manager |
| Libro mayor de 36PP | falta decidir el alcance | Saber si entra | Gerente |
| Resumen semanal de ventas | ya funciona fuera de este paquete | Nada: no se propone cambiarla | — |

**Práctica y datos reales.** Sin una fuente real, el servicio responde `sin_fuente`. Los datos inventados se usan solo con `AGENTE_PRACTICA=1`, que `make practica` enciende, y cada respuesta lo dice.

Para encenderla desde cero: `make configurar-practica MODELO=<proveedor:modelo>` una sola vez y después `make practica`. `make datos-practica CORTE=2` cambia la exportación inventada, y `make comparar` la compara con un reporte inventado del Project Manager. Con archivos propios: `make comparar EXPORTACION=… REPORTE=…`, siempre fuera del repositorio. Los pasos están en la [guía de la terminal](../docs/05-orquestacion/operacion-desde-la-terminal.md).

Pedir uno que no tiene modelo no ejecuta nada: responde qué falta y quién lo resuelve.

## Sin el agente

Los procesos también corren solos, con datos ficticios:

```bash
./finanzas.sh demo            # todo el recorrido en un par de segundos
./finanzas.sh catalogo        # los seis reportes y lo que está en pausa: qué existe y qué falta
./finanzas.sh login           # iniciar sesión en un sitio inventado
./finanzas.sh decidir t9 V-02 confirmar --referencia A-01 --quien Daniel --caso CARPETA
./finanzas.sh correr todo --caso CARPETA --hoy 2026-12-15
```

La primera vez, en otro equipo: `./instalar.sh`. Reúne los pasos que se hicieron a mano; no se ha ejecutado de principio a fin.

## Límites

- El libro se genera por código. Las nueve pruebas con un libro hecho en Excel siguen sin ejecutar, y falta comprobar el recálculo.
- T4 usa textos, cuentas e importes inventados. Los reales dependen de P-34. Las columnas de Chase y los encabezados del libro son un supuesto.
- T9 no declara «vencido» ni T6 «sin puntos» hasta que haya un plazo aprobado.
- T6 no entra a ninguna cuenta: muestra el enlace y una persona anota lo que vio. American Airlines exige permiso escrito para usar una herramienta de IA.
- `decisiones.csv` no comprueba quién la escribió. Con datos reales hará falta.
