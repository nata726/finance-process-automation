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
- **n8n** trae el trabajo: correo, carpeta y horario.
- **El [servicio](servicio/README.md)** lo hace con reglas fijas.
- **[`puntos/`](puntos/README.md)** entra a LifeMiles.

Las reglas son una propuesta sin validar por el Project Manager.

## Estructura

```mermaid
flowchart LR
    subgraph gateway ["Entradas"]
        n8nFlujos["n8n: correo, carpeta, horario"]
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
    n8nFlujos -->|"Pide trabajos y avisa errores"| servicioFinanzas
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
./finanzas.sh catalogo        # los once procesos: qué existe y qué falta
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
| `catalogo.json` | Los once procesos |

**Un conductor solo pide pasos.** No recibe rutas, reglas, importes, autorizaciones ni decisiones. Por eso se puede cambiar Hermes por LangGraph sin tocar las reglas. LangGraph se justifica cuando un mismo flujo necesite varias aprobaciones o esperas.

## Quién hace qué

| Rol | Responsabilidad |
|---|---|
| Daniel | Valida las reglas y decide los pendientes |
| Miki | Autoriza datos, accesos, plazos y autonomía |
| Fabián | Equipo donde corre, ERP y tecnología |
| El código | Reglas, cálculos, Excel, registro e informe |
| El conductor | Iniciar, abrir enlaces y mostrar el informe |

## Los once procesos

| Proceso | Nombre | Estado | Existe | Falta | Lo resuelve | Preguntas |
|---|---|---|---|---|---|---|
| PR-01 | Categorización del banco | funciona con datos ficticios | Modelo, reglas de selección, escritura en una copia, registro e informe | Las reglas reales y el Excel de Daniel; validar el modelo; elegir la ruta | Daniel; Fabián y Miki | P-34, P-27, P-26, P-40 |
| T9 | Vuelos cancelados | funciona con datos ficticios | Modelo, búsqueda del abono y lista de casos | Saber si hay casos suficientes; plazo y tolerancia; permiso para leer los avisos | Daniel y Miki | P-T9-01, P-T9-05, P-11 |
| T6 | Millas y puntos | funciona con datos ficticios | Modelo, lista de vuelos, enlace de cada cuenta y seguimiento | Una vía permitida para ver los puntos; el margen de espera; un caso real de la cuenta de la empresa | Miki y Fabián; Daniel | P-31, P-T6-M03, P-T6-01 |
| PR-02 | Recibos y órdenes de compra | falta el modelo | La ficha del proceso actual | Qué cubre el módulo de gastos y cómo leer el ERP sin la sesión de Daniel | Fabián | P-04, P-05 |
| PR-03 | Comparación con TI | quizá no haga falta | La ficha del proceso actual | Saber si todavía se usa | Fabián | P-36 |
| PR-04 | Flujo de caja semanal | falta el modelo | Cómo se construyó la hoja | Observar la rutina semanal y la copia al archivo principal | Daniel | P-38, P-10, P-15 |
| PR-05 | Registro de seguros | falta decidir el alcance | La ficha del proceso actual | Saber si entra y qué documentos se pueden procesar | Miki | P-39, P-03 |
| PR-06 | Movimientos de Droneview | falta decidir el alcance | La guía de Daniel | Saber si entra; tiene reglas propias | Miki | P-39 |
| PR-07 | Gastos de 36PP | falta decidir el alcance | La guía de Daniel | Saber si entra; una cuenta se registra dos veces | Miki y Daniel | P-39, P-37 |
| PR-08 | Libro mayor de 36PP | falta decidir el alcance | La guía de Daniel | Saber si entra | Miki | P-39 |
| PR-09 | Resumen semanal de ventas | ya funciona fuera de este paquete | La automatización que usa Daniel | Nada: no se propone cambiarla | — | — |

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
