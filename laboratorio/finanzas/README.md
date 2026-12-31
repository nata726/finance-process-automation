---
tipo: laboratorio
estado: borrador
fecha: 2026-12-18
vigencia: vigente
---

# Finanzas en código

> **Vigencia (2026-12-28).** Integrado en la rama principal de trabajo. El [orden de trabajo](../../docs/00-inicio.md) cambió el 2026-12-22: T4 está en pausa, T9 no está en el orden y los puntos (T6) son el proceso 4. Este documento describe el paquete con lo construido hasta el 2026-12-18; qué existe hoy y cómo se coordina está en [qué tenemos hoy](../../docs/00-que-tenemos-hoy.md) y en la [orquestación](../../docs/05-orquestacion/README.md).

**Estado:** borrador · **Fecha:** 2026-12-18 · **Ticket:** IFCORE-619 · **Datos:** de prueba, salvo LifeMiles con la cuenta personal autorizada

Laboratorio de la automatización de Finanzas. **El núcleo es el agente persistente de [`cerebro/`](cerebro/README.md):**
- orquesta y vigila el proceso;
- explica los resultados y responde al Project Manager;
- aprende con aprobación.

Las demás piezas son sus entradas o sus manos:
- **El supervisor** (`cerebro/supervisor.py`) lleva el único horario.
- **n8n** conecta el correo, los códigos, los avisos y Drive.
- **El [servicio](servicio/README.md)** lo hace con reglas fijas.
- **[`puntos/`](puntos/README.md)** entra a LifeMiles.

Las reglas son una propuesta sin validar por el Project Manager.

## Estructura

```mermaid
flowchart LR
    subgraph gateway ["Entradas"]
        supervisorHorario["Supervisor: horario"]
        n8nFlujos["n8n: correo, códigos, Drive"]
    end
    subgraph service ["Núcleo y manos"]
        nucleo["Núcleo: agente persistente"]
        servicioFinanzas["Servicio con reglas fijas"]
        agenteLogin["Agente de login de millas"]
        procesosReglas["Procesos y reglas"]
    end
    subgraph datastore ["Datos en el equipo"]
        memoriaNucleo["Conversaciones y lecciones"]
        trabajosEventos["Trabajos y eventos"]
        memoriaMillas["Memoria de millas"]
    end
    supervisorHorario -->|"Pide a su hora y vigila"| servicioFinanzas
    n8nFlujos -->|"Entrega correos y errores"| servicioFinanzas
    nucleo <-->|"Vigila, consulta y explica"| servicioFinanzas
    servicioFinanzas -->|"Encarga la revisión"| agenteLogin
    servicioFinanzas -->|"Aplica las reglas"| procesosReglas
    nucleo -->|"Recuerda y aprende"| memoriaNucleo
    servicioFinanzas -->|"Guarda cada trabajo"| trabajosEventos
    agenteLogin -->|"Guarda sin duplicados"| memoriaMillas
```

| Carpeta | Papel | Qué tiene |
|---|---|---|
| [`cerebro/`](cerebro/README.md) | **Núcleo** | El agente persistente: plan, subagente de millas, herramientas sobre el servicio, vigilancia, mapa del proceso, memoria y panel |
| [`servicio/`](servicio/README.md) | Manos | API HTTP que llama n8n: trabajos, aprobación, millas, eventos y explicación. Incluye los workflows de n8n (`servicio/n8n/`) |
| [`puntos/`](puntos/README.md) | Manos | Agente de login de LifeMiles, lector de la actividad, memoria sin duplicados, normalizador y comprobador de puntos |
| `cuentas/` | Manos | Entra a la cuenta de un proveedor en una ventana propia, baja las facturas que faltan y las registra una sola vez |
| [`analitica/`](analitica/README.md) | Reportes | El archivo que lee Excel, sus consultas de Power Query y la prueba del reporte de recibos |
| `ocr/` | Apoyo | Lectura de facturas que llegan como imagen; lo leído así va siempre a revisión |
| `procesos/` | Reglas | Las reglas de cada proceso (T4, T6, T9), con su identificador del modelo, y la lectura de extractos en PDF con su control de saldos |
| `comun/` | Apoyo | Escritura y comparación del Excel, tablas de entrada y datos ficticios |
| `conectores/` | Apoyo | Lectura del ERP ficticio por MCP, fichas de acceso, Gmail y servidor de consulta del registro |
| [`portales/`](portales/ENLACES.md) | Apoyo | Inicio de sesión, sitios inventados para practicar y las condiciones de cada sitio real |
| `registro/` | Apoyo | Comprobador del historial y orden de los pendientes |
| `conductores/` | Anterior | El ciclo con política y Hermes como conductor ([resultados](conductores/HERMES.md)). Lo reemplaza el núcleo |
| `datos/` | Pruebas | Datos inventados, como los correos simulados de `datos/prueba-correo/` |
| `pruebas/` | Pruebas | Las pruebas del laboratorio (`uv run pytest`). Las del núcleo están en `cerebro/pruebas/` |
| `salidas/` | Local | Lo que producen las ejecuciones. No se versiona |

**Cómo se habla cada pieza:** n8n → servicio por HTTP con clave Bearer. El servicio → n8n con un aviso a la dirección de retorno, solo a los sitios de `AGENTE_AVISOS`. Núcleo → servicio por HTTP con la misma clave, desde el mismo equipo. Servicio → núcleo por la API del servidor de LangGraph, para explicar. [Detalle y arquitectura en el servidor](../../docs/archivo/06-propuesta-final/README.md#3-arquitectura).

**Calidad:**
- `uv run pytest` en esta carpeta y en `cerebro/`;
- `uvx ruff check .`;
- la CI corre lo mismo en cada pull request (`.github/workflows/pruebas.yml`);
- las variables de cada pieza están en su `.env.example`.

## Usarlo

```bash
./finanzas.sh demo            # todo el recorrido en un par de segundos
./finanzas.sh demo hermes     # lo mismo, conducido por Hermes
./finanzas.sh catalogo        # los seis reportes y lo que está en pausa: qué existe y qué falta
./finanzas.sh login           # iniciar sesión en un sitio inventado
```

## El agente para n8n

Un servicio que llama n8n: recibe el archivo de movimientos, escribe en una copia de Excel y espera la aprobación por correo. [Cómo se enciende y se conecta](servicio/README.md).

## Comprobar los puntos de los vuelos

Una página que se abre sin instalar nada y compara los vuelos con la actividad de LifeMiles y AAdvantage. [Cómo se usa y qué límites tiene](puntos/README.md).

## Prueba de concepto anterior: el ciclo con política

Antes del núcleo, este ciclo quedaba encendido y corría solo en el horario de su política. Se conserva como referencia; el agente persistente vigente es el de [`cerebro/`](cerebro/README.md). [Qué hace, cómo se conecta y qué demostró](../../docs/archivo/05-prueba-de-concepto/README.md).

```bash
./agente.sh ensayar              # el ensayo completo, con un corte a la mitad
./agente.sh preparar CARPETA     # un caso ficticio, con su política en modo sombra
./agente.sh iniciar CARPETA      # encender
./agente.sh estado CARPETA       # si está encendido y qué ha hecho
./agente.sh detener              # apagar
python3 registro/comprobar_registro.py CARPETA/salida/registro
```

Para consultar el registro desde un asistente hay un servidor MCP de solo lectura. El asistente lo abre con esta orden, con las dos rutas completas:

```bash
python conectores/servidor_consulta.py CARPETA/salida/registro
```

La persona cambia `politica-ciclo.json` (horario, modo, remitentes y límites) y `accesos.json` (qué fuentes se pueden usar) en la carpeta del caso. El agente los lee y no los puede ampliar.

## Instalado en el equipo, con las reglas de Inflight LLC

```bash
./instalar-local.sh              # crea ~/AgenteFinanzas, con un caso ficticio
~/AgenteFinanzas/finanzas ahora
```

Usa el formato supuesto de Chase, las pestañas CC y ChK y las reglas del modelo. [Guía completa](../../docs/archivo/05-prueba-de-concepto/5-instalar-y-usar.md).

## Decidir y repetir

Para registrar una decisión de una persona y volver a correr:

```bash
./finanzas.sh decidir t9 V-02 confirmar --referencia A-01 --quien Daniel --caso CARPETA
./finanzas.sh correr todo --caso CARPETA --hoy 2026-12-15
```

La primera vez, en otro equipo: `./instalar.sh` (reúne los pasos que se hicieron a mano; no se ha ejecutado de principio a fin).

## El paquete de procesos (T4, T6, T9)

```mermaid
flowchart TB
    subgraph conductores["Quién inicia (intercambiable)"]
        directo["Orden directa"]
        hermes["Hermes"]
        propio["LangGraph propio (futuro)"]
    end
    subgraph codigo["Código propio"]
        paquete["Paquete Finanzas"]
        categorizar["T4: categorizar y escribir la copia"]
        cancelados["T9: buscar el abono"]
        millas["T6: seguir los puntos"]
        informe["Informe escrito por código"]
    end
    daniel["Daniel: decide los pendientes"]
    directo --> paquete
    hermes --> paquete
    propio -.-> paquete
    paquete --> categorizar
    categorizar --> cancelados
    categorizar --> millas
    cancelados --> informe
    millas --> informe
    informe --> daniel
    daniel -->|"Anota su decisión"| paquete
```

| Carpeta | Qué tiene |
|---|---|
| `procesos/` | Las reglas de cada proceso, con su identificador del modelo, y la lectura de extractos en PDF con su control de saldos |
| `comun/` | Escritura y comparación del Excel, tablas de entrada y datos ficticios |
| `conductores/` | El ciclo del agente, su política, la orden directa y Hermes. Su [propuesta y resultados](conductores/HERMES.md) |
| `conectores/` | Lectura del ERP ficticio por MCP, fichas de acceso y servidor de consulta del registro |
| `registro/` | Comprobador del historial, que no necesita instalar nada, y orden de los pendientes |
| `portales/` | Inicio de sesión, descarga del extracto y sitios inventados. [Enlaces y condiciones reales](portales/ENLACES.md) |
| `catalogo.json` | La lista única de los seis reportes, con su pregunta, su guía y lo que falta, y de lo que está en pausa |

**Un conductor solo pide pasos.** No recibe rutas, reglas, importes, autorizaciones ni decisiones. Por eso se puede cambiar Hermes por LangGraph sin tocar las reglas. LangGraph se justifica cuando un mismo flujo necesite varias aprobaciones o esperas.

## Quién hace qué

| Rol | Responsabilidad |
|---|---|
| Daniel | Valida las reglas y decide los pendientes |
| Miki | Autoriza datos, accesos, plazos y autonomía |
| Fabián | Equipo donde corre, ERP y tecnología |
| El código | Reglas, cálculos, Excel, registro e informe |
| El conductor | Iniciar, abrir enlaces y mostrar el informe |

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

Para encenderla desde cero: `make configurar-practica MODELO=<proveedor:modelo>` una sola vez y después `make practica`. `make datos-practica CORTE=2` cambia la exportación inventada, y `make comparar` la compara con un reporte inventado del Project Manager. Con archivos propios: `make comparar EXPORTACION=… REPORTE=…`, siempre fuera del repositorio. Los pasos están en la [guía de la terminal](../../docs/05-orquestacion/operacion-desde-la-terminal.md).

Pedir uno que no tiene modelo no ejecuta nada: responde qué falta y quién lo resuelve.

## Resultados del 2026-12-16

- **285 pruebas pasan** con `uv run pytest`, contra resultados escritos a mano.
- **Hermes y la orden directa dejan el mismo libro y el mismo informe.** Hermes usó un modelo simulado.
- **Tiempo de la demostración completa, dos vueltas:** 1,5 segundos directa; 80 segundos con Hermes.
- Repetir no duplica. Un corte al escribir el libro se recupera.
- Un abono no cierra dos casos. Un importe distinto va a revisión. Solo una decisión anotada cierra un caso.

## Límites

- El libro se genera por código. Las nueve pruebas con un libro hecho en Excel siguen sin ejecutar, y falta comprobar el recálculo.
- T4 usa textos, cuentas e importes inventados. Los reales dependen de P-34. Las columnas de Chase y los encabezados del libro son un supuesto.
- T9 no declara «vencido» ni T6 «sin puntos» hasta que haya un plazo aprobado.
- T6 no entra a ninguna cuenta: muestra el enlace y una persona anota lo que vio. American Airlines exige permiso escrito para usar una herramienta de IA.
- `decisiones.csv` no comprueba quién la escribió. Con datos reales hará falta.
- El aislamiento de Hermes usa una función de macOS que Apple marca como obsoleta. No sirve para operar.
- Una revisión independiente de este código está pendiente.

## Con un modelo real

La persona crea `~/hermes-ensayo-t4/proveedor.env`, fuera del repositorio, y corre `conductores/conductor-hermes.sh CARPETA real`.

- **Local:** `PROVEEDOR=custom`, `MODELO=` y `URL=http://127.0.0.1:11434/v1`. Con Ollama, la ventana se fija en un `Modelfile` (`PARAMETER num_ctx 65536`).
- **En la nube:** `PROVEEDOR`, `MODELO`, `VARIABLE`, `CLAVE` y `SITIO`, el único destino permitido. Con una clave exclusiva y un tope de gasto.
