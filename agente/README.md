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

`uv run python principal.py` hace lo mismo con palabras: `encender`, `conversar`, `salud`, `apagar`, `demo` y `cuentas`. Esta última trabaja con una cuenta sin pasar por el agente.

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
        herramientasAgente["Herramientas: herramientas"]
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

## Carpetas

Cada carpeta tiene una sola responsabilidad: agregar una herramienta, cambiar de modelo o ajustar una instrucción no obliga a tocar lo demás. La última columna es el nombre que suele tener esa pieza en un proyecto de agentes.

| Carpeta | Qué tiene | Equivale a |
|---|---|---|
| `principal.py` | La entrada, sin lógica: llama a las órdenes que ya existen | `main.py` |
| [`nucleo/`](nucleo/README.md) | **El agente:** cómo se arma, sus permisos, su traza, el supervisor, la terminal y el panel | `agent/` |
| `herramientas/` | Lo que el agente puede pedir, un archivo por tema | `tools/` |
| `modelos/` | Qué modelo se usa y de dónde sale su clave | `models/` |
| `instrucciones/` | Cómo trabaja, qué sabe del proceso y una guía por reporte | `prompts/` |
| [`servicio/`](servicio/README.md) | Las reglas fijas, por HTTP: trabajos, aprobaciones, cruces y reportes. También el contenedor | `api/` |
| `comun/` | Lo que usan varias piezas: el Excel, los datos ficticios y la preparación de la práctica | `utils/` |
| `pruebas/` | Todas las pruebas. Las del agente están en `pruebas/nucleo/` | `tests/` |
| `datos/` | Datos inventados | `data/` |
| `salidas/` | Lo que producen las ejecuciones. No se versiona | `logs/` |
| `integraciones/` | Lo que se conecta con el mundo de afuera | propio |
| `procesos/` | Las reglas de cada reporte | propio |

**Dentro de `integraciones/`:**

| Carpeta | Qué tiene |
|---|---|
| `cuentas/` | Entra a la cuenta de un proveedor en su propia ventana, baja lo que falta, lo registra una vez y lo entrega en Drive |
| [`puntos/`](integraciones/puntos/README.md) | Millas: entrar a LifeMiles, leer la actividad y guardarla sin duplicados |
| `conectores/` | `quickbooks_api.py`, `gmail.py` y `mcp_lectura.py` (ERP) solo leen. Lo demás son fichas de acceso y conexiones inventadas para practicar |
| [`n8n/`](integraciones/n8n/README.md) | La copia de los flujos de n8n |
| [`ocr/`](integraciones/ocr/README.md) | Lectura de facturas que llegan como imagen; lo leído así va a revisión |
| [`portales/`](integraciones/portales/ENLACES.md) | Sitios inventados para practicar y las condiciones de los sitios reales |

**Dentro de `procesos/`:** las reglas y la lectura de documentos; `catalogo.json`, la lista de reportes; [`analitica/`](procesos/analitica/README.md), el archivo que lee Excel y sus consultas de Power Query; y `demo/`, que corre los procesos sin el agente.

**Tres diferencias a propósito con la estructura de referencia:**

- **Sin `src/`.** `agente/` ya cumple ese papel.
- **Dos instalaciones de dependencias**, `pyproject.toml` y `nucleo/pyproject.toml`: el servicio y el agente usan versiones distintas de LangGraph.
- **Las claves no están juntas en un archivo.** Siguen en el Llavero y en los `.env` locales de cada pieza, que no se versionan.

## Si quieres cambiar algo, abre esto

| Qué | Dónde |
|---|---|
| Cómo se comporta el agente | [`instrucciones/agente.md`](instrucciones/agente.md) |
| Qué sabe del proceso | [`instrucciones/proceso.md`](instrucciones/proceso.md) |
| Cómo trabaja cada reporte | [`instrucciones/skills/`](instrucciones/skills/README.md), una guía por proceso |
| Sus herramientas | [`herramientas/`](herramientas/), un archivo por tema |
| El modelo | `AGENTE_MODELO`, en el archivo de variables; se lee en [`modelos/`](modelos/) |
| Qué corre directo y qué pide permiso | [`nucleo/permisos.py`](nucleo/permisos.py) y `PERMISOS`, en [`nucleo/agente.py`](nucleo/agente.py) |
| Qué queda escrito de cada sesión | [`nucleo/traza.py`](nucleo/traza.py) |
| El horario y la vigilancia | [`nucleo/supervisor.py`](nucleo/supervisor.py). El horario está apagado |
| Práctica o cuentas reales | [`nucleo/configuracion/`](nucleo/configuracion/), una carpeta para cada una |
| Entrar a Adobe o Amazon y bajar facturas | [`integraciones/cuentas/`](integraciones/cuentas/) |
| Una regla de un proceso | [`procesos/`](procesos/) |
| Un flujo de n8n | [`integraciones/n8n/`](integraciones/n8n/README.md) |

Si cambia una herramienta o un permiso, se actualiza también la [orquestación del agente](../docs/05-orquestacion/orquestacion-del-agente.md): una prueba los compara. Si cambia una carpeta, `pruebas/test_estructura.py` avisa.

**`integraciones/puntos/agente_millas.py` no es el agente.** Son las órdenes para entrar a LifeMiles.

**Calidad:** `make pruebas` y `make lint`. La integración continua corre lo mismo en cada pull request, y las variables de cada pieza están en su `.env.example`.

## Los seis reportes

La lista vive en `procesos/catalogo.json`; el asistente la lee con la herramienta `ver_reportes`, que además dice si hoy hay una fuente real. Ningún modelo está validado.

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
./procesos/demo/finanzas.sh demo            # todo el recorrido en un par de segundos
./procesos/demo/finanzas.sh catalogo        # los seis reportes y lo que está en pausa: qué existe y qué falta
./procesos/demo/finanzas.sh login           # iniciar sesión en un sitio inventado
./procesos/demo/finanzas.sh decidir t9 V-02 confirmar --referencia A-01 --quien Daniel --caso CARPETA
./procesos/demo/finanzas.sh correr todo --caso CARPETA --hoy 2026-12-15
```

La primera vez, en otro equipo: `../laboratorio/ciclo-anterior/instalar.sh`. Reúne los pasos que se hicieron a mano; no se ha ejecutado de principio a fin.

## Límites

- El libro se genera por código. Las nueve pruebas con un libro hecho en Excel siguen sin ejecutar, y falta comprobar el recálculo.
- T4 usa textos, cuentas e importes inventados. Los reales dependen de P-34. Las columnas de Chase y los encabezados del libro son un supuesto.
- T9 no declara «vencido» ni T6 «sin puntos» hasta que haya un plazo aprobado.
- T6 no entra a ninguna cuenta: muestra el enlace y una persona anota lo que vio. American Airlines exige permiso escrito para usar una herramienta de IA.
- `decisiones.csv` no comprueba quién la escribió. Con datos reales hará falta.
