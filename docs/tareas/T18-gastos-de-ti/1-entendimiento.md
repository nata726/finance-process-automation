---
tipo: entendimiento
estado: borrador
fecha: 2026-12-23
tarea: T18
vigencia: vigente
---

# T18 — Reporte de gastos de TI: entendimiento

**Estado:** borrador · **Creado:** 2026-12-23 · **Base:** la [sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md) y las hojas 1 a 7 de su documento de capturas

Expediente de la fase 1 de la [metodología](../../00-metodologia.md) para la tarea T18 del [inventario de tareas](../../02-entendimiento/inventario-de-tareas.md), dentro del ticket [IFCORE-619](../../02-entendimiento/IFCORE-619-levantamiento.md). Es el reporte 5 de la lista del Gerente, «IT Expenses?» ([qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#5-gastos-de-ti)), y el tramo [R5] de la nota de la sesión. Lo valida el Project Manager. Los cuatro modelos del proceso actual están en [2-modelo.md](2-modelo.md).

## Para validar

1. **Qué es.** Un reporte de «todo lo relacionado a IT» para el Gerente: el costo de la nube por categoría y servicio, el gasto de la API de modelos por llave, los planes por asiento del asistente de IA y las demás suscripciones con su asignación, y las cuentas de Adobe [V 1:15:50], [V 1:19:26]. — Explícito lo que dijo el Project Manager; que ese sea el alcance que quiere el Gerente, Por confirmar (G-5.1)
2. **Quién lo pide y quién lo hace.** Lo pide el Gerente con una viñeta de su correo, «IT Expenses?» [V ≈48:00] (pantalla). Lo arma el Project Manager [V 1:19:26]. El 21 no estaba armado; dijo que lo enviaría al día siguiente [V 1:15:50]. — Explícito. Si se envió: Por confirmar
3. **Cómo se hace hoy.** Trece pasos sobre dos tableros de Grafana, una hoja de licencias y una pestaña del libro de reporte. Los pasos 1 a 9 son lo que mostró; el 10 y el 12, lo que dijo que le falta hacer; el 11 y el 13, lo que dijo que hará ([sección 3](#3-el-proceso-de-hoy)). — Explícito
4. **Lo que pide el Project Manager.** Dos cosas: la cifra completa en dólares, sin «K», y saber qué agente es cada API key, qué hace y de qué área es, sin renombrar la llave ([sección 2](#2-lo-que-pide-el-project-manager)). El segundo es el pedido prioritario; la prioridad la marca Natalia. — Explícito
5. **Dónde está el trabajo manual.** Entrar a los tableros y poner el mes a mano, leer las llaves por su nombre técnico sin saber qué agente es cada una, arrastrar las fórmulas de la pestaña de suscripciones, completar su lista maestra y, cuando lo haga, desglosar por departamento [V 1:13:36], [V 1:17:52], [V 1:19:26]. — Explícito
6. **Lo que no está escrito.** Ningún archivo MD del Project Manager describe este reporte: la sección de reportes del blueprint está vacía, y ninguno nombra Grafana, la hoja de licencias ni los departamentos [LLC L316–L317]. Sí están escritas las reglas de las cuentas 6140 y 6170 [LLC L95–L99], [LLC L147], [LLC L157], [LLC L159]. — Explícito
7. **Lo que falta para tener reglas.** El grupo de los servicios que hoy están en «Otros», qué agente es cada llave, la lista de departamentos y cómo se reparte un plan con asientos de varias áreas, la cuenta contable de la nube y de la API, y el periodo y el formato del reporte ([sección 7](#7-qué-está-resuelto-y-qué-no)). — Por confirmar
8. **El Project Manager confirma:** las preguntas de la [sección 10](#10-preguntas).

## Cómo leer este documento

- **Fuentes:**
  - `[V mm:ss]` y `[V h:mm:ss]`: minuto de la grabación de la [sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md). Sumando unas 15 h 37 min se obtiene la hora del reloj que usa la nota de la sesión: [V 1:13:36] ≈ 16:51. Varias frases comparten la marca de inicio de su tramo. Lo que solo consta en la transcripción con hora del reloj se convierte y lleva «≈»: [V ≈1:19:00] ≈ 16:56;
  - la sesión tiene tres versiones: la copia enmascarada por minutos, el PDF de Notta (con las palabras que el enmascarado se llevó y su resumen) y la transcripción con hora del reloj y sus líneas de pantalla. Cuando difieren, se dice;
  - «(pantalla)»: la descripción automática de lo que se compartía. Puede tener errores; cuando choca con una captura, vale la captura;
  - `[H n]`: hoja n del documento de capturas comentadas de los procesos 5 y 6, que preparó Natalia con la pantalla que el Project Manager compartió el 21. Gastos de TI ocupa las hojas 1 a 7; una «captura 5.3» se cita [H 5]. Sus notas escritas se citan por su número («la nota 5.2») o por su hoja. Las hojas 8 a 10 son un resumen automático y solo sirven para contrastar. El documento no se versiona;
  - `[R mm:ss]`: [reunión de arranque del 2026-12-09](../../01-contexto/2026-12-09-reunion-arranque.md); «sesión del 18 [mm:ss]»: la [sesión del 2026-12-18](../../02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md);
  - `[LLC Lnn]`: línea del blueprint del Project Manager (siglas en el [mapa de procesos](../../02-entendimiento/mapa-de-procesos.md)). Aquí solo sirve para contrastar: no sostiene ningún paso. No se versiona;
  - F01 a F17: fichas de la lectura guiada del documento de capturas, en el modelo local v2 del proceso. No se versionan; la [sección 11](#11-trazabilidad) dice dónde quedó cada una. Cuando las fuentes no coinciden, manda la verificación v2 de ese modelo;
  - P-xx: [preguntas abiertas](../../01-contexto/preguntas-abiertas.md). PM-5.n, TI-5.n y G-5.n: pedidos de este proceso ([sección 8](#8-lo-que-se-necesita-de-cada-rol)).
- **Regla de esta versión:** cada paso sale de lo que dijo el Project Manager o de lo que mostró en pantalla. Lo inferido va como pregunta, nunca como paso.
- **Nombres:**
  - «el tablero de costos de la API de modelos» es el segundo tablero de Grafana; «los planes por asiento del asistente de IA» son las suscripciones por asiento. La marca del asistente no se escribe;
  - «el desarrollador que hizo los tableros» es la persona del equipo técnico que los construyó; «la persona de la oficina de Colombia» es la que el Project Manager nombra con el Líder técnico;
  - «el Líder técnico» es a quien nombró el Project Manager; en el diagrama, «Líder técnico, equipo de TI»;
  - «el libro v11» es `Inflight Finacial Report & Forecast FY 2026 Final (v11).xlsx`. «Finacial» es la errata del nombre real del archivo y se escribe así [H 7];
  - «el archivo de trabajo» es el que el Project Manager llama «Expenses» [V 1:19:26]. Que sea el libro de categorización de los otros expedientes: Inferido;
  - las llaves de API se nombran solo por su patrón técnico; las que llevan nombre de persona, sin decir cuáles.
- **Etiquetas:** **Explícito** (se dijo, se vio o está escrito), **Inferido** (se deduce; se dice de qué) y **Por confirmar**.
- **Datos:** sin importes, porcentajes ni monedas con cifra, y sin nombres de personas. La moneda se dice («en dólares»), nunca el número. No se transcribe ninguna clave, usuario ni correo de la hoja de licencias. Sí se nombran archivos, pestañas, columnas, tableros, compañías y cuentas contables.

## 1. Propósito y alcance

- **La pregunta.** El correo del Gerente solo dice «IT Expenses?», en la tercera viñeta de su cuerpo [V ≈48:00] (pantalla); el título de la nota del documento es «5. It Expenses?» [H 1]. No dice alcance, periodo, formato ni frecuencia. — Explícito (pantalla); lo que falta, Por confirmar (G-5.1)
- **El alcance, según el Project Manager.** «Todo lo relacionado a IT» es su lectura: el Gerente quiere ver todo lo que es de TI [V 1:15:50], y al cerrar lo resume como lo que «en el macro es IT» [V 1:19:26]. — Explícito que lo dice el Project Manager; que sea lo que quiere el Gerente, Por confirmar (G-5.1)
- **Qué entra, según lo que mostró y dijo.** La nube (AWS), la API de modelos, los planes por asiento del asistente de IA, Kling AI y Nomachine, las cuentas de Adobe y las suscripciones de la pestaña `D&S` [V 1:14:32], [V 1:15:50], [V 1:19:26]; [H 1]–[H 7]. — Explícito
- **Lo que no se sabe si entra.** El «contrato con IT» que el Gerente nombró el 9 y que no quiere llamar suscripción [R 42:50], y los equipos. — Por confirmar (G-5.2)
- **Forma de la cifra.** En dólares, sin abreviar con «K» [V 1:13:36]. — Explícito
- **Periodo.** El 21 se tomó noviembre «como ejemplo» [V 1:13:36]. — Explícito; el periodo del reporte, Por confirmar (PM-5.5)
- **Frecuencia.** No se dijo. El primero lo enviaría al día siguiente [V 1:15:50]; de todos los entregables de ese día dijo que tenía que entregarlos la semana siguiente [V 1:30:56]. — Por confirmar
- **Para qué.** No se dijo qué decide el Gerente con este reporte. — Por confirmar (G-5.1)
- **Relación con otras tareas:**
  - **T4, categorización.** `D&S` suma la cuenta 6140 desde las pestañas del banco del libro v11 [V ≈1:21:00] (pantalla). Esas pestañas se llenan con lo categorizado: el 18 dijo que las copia y pega desde su archivo de trabajo (sesión del 18 [01:16:01]). — Explícito lo que se vio y lo que dijo el 18; que el 21 siga igual, Inferido
  - **T7 y T10, recibos.** La nota 5.8 relaciona las cuentas de Adobe con la descarga de sus facturas, que ya se había trabajado [H 6]. — Explícito en la nota; qué papel tiene en este reporte, Por confirmar
  - **T2, caja semanal.** El libro v11 también tiene la pestaña `Weekly Cash Analysis v3` [H 7]. — Explícito (pantalla)

## 2. Lo que pide el Project Manager

Dos pedidos, dichos por él en la sesión. El segundo es el prioritario; la prioridad la marca Natalia (2026-12-23).

### 2.1 La cifra completa, en dólares, sin «K»

| Minuto | Quién | Qué se dijo | Etiqueta |
|---|---|---|---|
| [V 1:13:36] | Project Manager | Rechaza la abreviatura tres veces seguidas: no quiere la «K» y pide la cifra en dólares, «Quiero [importe] dólares, no [importe] K». La palabra «dólares» solo está en el PDF de Notta: la copia enmascarada y la del reloj la perdieron al tapar el importe | Explícito |
| [V 1:14:31] | Natalia | Lo repite: en dólares | Explícito |
| [V 1:14:32] | Project Manager | Lo confirma, «Exacto», y sigue con la pregunta de en qué se gastó | Explícito |

- **Lo que se ve.** En «AWS costs», «Costo AWS del periodo» y «Mes anterior completo» abrevian con «K», y el cursor tiene seleccionada la «K» del primero [H 2]. La nota de la hoja 2 lo recoge: el Project Manager insiste en que no se hable de «K» sino de dólares. — Explícito
- **«Completa»** es palabra del resumen automático de Notta, no del Project Manager. Lo que él opone es la cifra en dólares frente a la abreviada con «K». — Explícito
- **Lo que falta:**
  - si lleva centavos: la transcripción la escribe entera (PM-5.2). — Por confirmar
  - si vale también para el «Gasto del periodo» del tablero de la API de modelos, que abrevia con «K» en la vista de tres meses [H 5]: lo dijo sobre AWS. — Inferido; pregunta al Project Manager

### 2.2 Qué agente es cada API key, qué hace y de qué área es, sin renombrar la llave

**Pedido prioritario.** Lo dicho, de [V 1:15:50] a [V 1:19:26]:

| Minuto | Quién | Qué se dijo | Etiqueta |
|---|---|---|---|
| [V 1:15:50] | Project Manager | La tercera suscripción del asistente es la de la API, «donde están localizados todos los agentes», y tiene su propio tablero, también del desarrollador que hizo los tableros | Explícito |
| [V 1:15:50] | Project Manager | En ese tablero ya ve el gasto del mes y «qué agente se lo gastaron»; cree que en esa cuenta solo están los agentes | Explícito |
| [V 1:17:52] | Project Manager | Lee en voz alta la primera llave de la leyenda («Producción, "automatization", "reconciliation"») y dice que ya le había pedido al desarrollador un mejor nombre: «Eso sí se lo pedí» | Explícito |
| [V 1:17:52] | Project Manager | El nombre técnico no le interesa, «pero sí quiero saber actualmente qué agente es este». Lo compara con EC2 o Transfer Family en el tablero de AWS, y da un ejemplo: un agente de «"finance", categorización» que toma los datos de la herramienta | Explícito |
| [V 1:18:21] | Natalia | Para que la llave tenga otro nombre habría que revocarla y crear otra | Explícito |
| [V ≈1:19:00] | Project Manager | «No, ni siquiera». Solo está en la transcripción con hora del reloj | Explícito |
| [V 1:18:45] | Project Manager | «El nombre puede permanecer como está»: como en AWS, donde EC2 sigue llamándose EC2 y el tablero dice que es de desarrollo. El otro nombre vive «internamente en este reporte» | Explícito |
| [V 1:19:20] | Project Manager | Sería lo mismo para las llaves | Explícito |
| [V 1:19:22]–[V 1:19:26] | Natalia; Project Manager | Natalia lo resume como una subcategorización para entender «dónde y para qué funciona»; él responde «Correcto» | Explícito |
| [V 1:19:26] | Project Manager | El gasto de la API es lo que «se gastó en estos agentes» | Explícito |

**Qué pide, en tres datos por llave:**

- **qué agente es:** «sí quiero saber actualmente qué agente es este» [V 1:17:52];
- **qué hace:** su ejemplo, el agente que toma los datos de la herramienta [V 1:17:52]; «para qué funciona», aceptado con «Correcto» [V 1:19:26];
- **de qué área es:** su ejemplo, «finance» [V 1:17:52]; «dónde», aceptado con «Correcto» [V 1:19:26].

**Sin renombrar la llave.** La llave conserva su nombre técnico; el otro nombre va dentro del reporte, como EC2 → Desarrollo en «AWS costs» [V 1:18:45]. — Explícito

**Lo que se ve.** La leyenda de «Gasto por automatización» de noviembre trae seis llaves con nombre técnico de agente —entre ellas `…-reconciliation` y `…-agents-expense`, esta con los prefijos `prod-` y `dev-`—, más «Otras» y «Sin API key» [H 5]. En la vista de tres meses, tres de las cuatro llaves con más gasto llevan nombre de persona [H 5]. Debajo hay una sección «Detalle por API key y modelo» [V ≈1:19:00] (pantalla). — Explícito (pantalla)

**La prioridad.**

- La marcó Natalia el 2026-12-23. — Explícito
- El Project Manager no usa la palabra «prioridad» en la sesión. Su única palabra de prioridad es «primordial», sobre el módulo de Expenses, en el tramo del proceso 6 [V 1:24:05]. — Explícito
- Lo que sí dice es el énfasis («No, yo quiero saber», «No, ni siquiera») y que es un pedido anterior a la sesión [V 1:17:52], [V ≈1:19:00]. La leyenda sigue mostrando los nombres técnicos [H 5]. — Explícito
- No aparece en las otras reuniones: arranque y observación del 9, sesiones del 16 y del 18. — Explícito

**Lo que dice el documento de capturas.**

- La nota 5.7 lo escribe como algo por hacer («lo ideal es visualizar»), y él ya ve el gasto por llave [V 1:15:50]; [H 6]. Lo que falta es saber qué agente es cada una. — Explícito
- La nota de la hora 1:18 pone entre comillas una frase con «para expenses», que no se dijo [H 6]. Puede venir de la llave `…-agents-expense`, donde estaba el cursor [H 5]. — Inferido
- La misma nota amplía el pedido a «cada agente» y «cada área»; lo dicho es un solo ejemplo, con área y función [V 1:17:52]. — Explícito

**Lo que falta:** qué agente es el del ejemplo; si «"finance", categorización» son dos datos o un solo nombre (Notta los separa con coma y el reloj no); qué hay en «Otras» y en «Sin API key»; y si una llave es un solo agente ([sección 10](#10-preguntas)). — Por confirmar

## 3. El proceso de hoy

Los pasos son los del lienzo del modelo del proceso (versión 2, 2026-12-23), en el mismo orden y con la misma numeración. El 21 el reporte no estaba armado: los pasos 1 a 9 son lo que el Project Manager mostró; el 10 y el 12, lo que dijo que le falta hacer («me toca…»); el 11 y el 13, lo que dijo que hará. «Antes», el pedido y el pendiente no llevan número. Las fichas de cada paso están en la [sección 11](#11-trazabilidad).

| N.º | Quién (cargo) | Qué hace | Con qué (archivo, pestaña o sistema) | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Inicio | Gerente | Pregunta «IT Expenses?» en una viñeta de su correo | Correo | [V 1:09:59] (final del tramo); [V ≈48:00] y [V ≈1:14:00] (pantalla); [H 1] | Explícito |
| Antes | Líder técnico, a pedido del Project Manager | Conectar el tablero al módulo de Expenses del ERP. El Project Manager no quiere tener que entrar a Grafana: lo quiere ver todo en ese módulo | ERP, módulo de Expenses | [V 1:13:36]; [H 1] | Explícito el pedido; su estado, Por confirmar (TI-5.5) |
| 1 | Project Manager | Abre en Grafana la carpeta «Inflight» y el tablero «AWS costs», que le hizo el desarrollador que hizo los tableros y que dejó conectado a AWS | Grafana › Dashboards › Inflight › «AWS costs» | [V 1:13:26], [V 1:13:36]; [H 1] | Explícito |
| 2 | Project Manager | Cambia el periodo de «Last 3 months» (UTC) al rango absoluto del mes y lo aplica con «Apply time range». Noviembre fue el ejemplo | Selector de periodo del tablero | [V 1:13:36]; [H 1], [H 2]; nota 5.1 | Explícito; el periodo del reporte, Por confirmar (PM-5.5) |
| 3 | Project Manager | Lee «Costo AWS del periodo», que el tablero abrevia con «K», y lo dice en dólares, sin «K» | «AWS costs»: tarjetas del periodo | [V 1:13:36], [V 1:14:31]–[V 1:14:32]; [H 2]; nota 5.2 | Explícito |
| 4 | Project Manager | Lee «Costo por categoría» (Desarrollo, Almacenamiento, Soporte y Otros) y despliega «Detalle por categoría y servicio» › «Categoría · servicio». La agrupación la hizo el desarrollador «más o menos» | «AWS costs» | [V 1:14:32]; [H 2]–[H 4]; nota 5.3 | Explícito |
| Pendiente | Líder técnico y la persona de la oficina de Colombia, con el Project Manager | Dar grupo a Transfer Family, CloudWatch y Lightsail, que hoy están en «Otros» | «AWS costs» | [V 1:14:32], [V 1:15:50]; [H 3], [H 4]; nota 5.4 | Explícito; quién lo retoma, Por confirmar (TI-5.4) |
| 5 | Project Manager | Abre el tablero de costos de la API de modelos, la cuenta «donde están localizados todos los agentes», con el mismo rango | Grafana › Inflight › tablero de costos de la API de modelos | [V 1:15:50]; [H 4], [H 5] | Explícito |
| 6 | Project Manager | Lee «Gasto por automatización» (Name / Total): el gasto del mes por API key, con su nombre técnico | Tablero de costos de la API de modelos | [V 1:15:50], [V 1:17:52]; [H 5]; nota 5.7 | Explícito |
| Pedido | Project Manager | Pide saber, por cada API key, qué agente es, qué hace y su área, sin renombrar la llave ([sección 2.2](#22-qué-agente-es-cada-api-key-qué-hace-y-de-qué-área-es-sin-renombrar-la-llave)) | — | [V 1:17:52]–[V 1:19:26]; [H 5], [H 6] | Explícito |
| 7 | Project Manager | Abre la hoja «EDITION LOGINS», pestaña «IMAGE EDITING AND LICENCES»: las cuentas de Adobe y a quién están asignadas | Google Sheets | [V 1:19:26]; [V ≈1:20:00] (pantalla); [H 6]; nota 5.8 | Explícito |
| 8 | Project Manager | Detalla las suscripciones por asignación: la API de modelos, los planes por asiento de desarrollo («Development») y de administración y PM («Admin and PM»), y Kling AI y Nomachine, asignados al equipo de edición | No tiene pantalla propia; Kling AI y Nomachine figuran en la lista maestra de `D&S` | [V 1:15:50], [V 1:19:26]; [H 4], [H 7] | Explícito |
| 9 | Project Manager | En `D&S` ve las suscripciones por proveedor y mes, ya formuladas: una suma condicional (SUMIFS) de la cuenta 6140 Dues & subscriptions desde `CC - Bank T` y `ChK - Bank Transactions` | Libro v11, pestaña `D&S` | [V 1:19:26]; [V ≈1:21:00] (pantalla); [H 7] | Explícito; la cuenta y las pestañas, solo pantalla |
| 10 | Project Manager | Arrastra las fórmulas de `D&S` a los meses que faltan; «Nov» estaba vacía | `D&S` | [V 1:19:26]; [H 7] | Explícito, dicho como pendiente |
| 11 | Project Manager | Desglosa por departamento: un plan dicho el 21 | `D&S` como base | [V 1:19:26] | Explícito como plan; los departamentos, Por confirmar (PM-5.3) |
| 12 | Project Manager | Agrega a «1 · 2026 Subscriptions – Master List» las suscripciones que «no están aquí» | `D&S` | [V 1:19:26]; [V ≈1:22:00] (pantalla); [H 7] | Explícito, dicho como pendiente; cuáles, Por confirmar (PM-5.4) |
| 13 | Project Manager | Envía «el reporte de IT» al Gerente. El 21 no estaba armado | Medio no dicho | [V 1:15:50], [V 1:19:26] | Explícito que lo enviará; el medio, Por confirmar |
| Fin | Gerente | Recibe «todo lo que es relacionado a IT» | — | [V 1:15:50], [V 1:19:26] | Explícito lo que dice el Project Manager; Por confirmar (G-5.1) |

**El pedido y el pendiente.** Quedan en el carril de quien los tiene en su mano y el flujo no sigue desde ahí: después del pendiente, el Project Manager sigue en Grafana; después del pedido, sigue con la hoja de licencias [V 1:15:50], [V 1:19:26]. — Explícito

```mermaid
flowchart TB
    subgraph gerente ["Gerente"]
        inicio(["Pregunta IT Expenses? en su correo"])
        fin(["Recibe todo lo relacionado a IT"])
    end
    subgraph pm ["Project Manager"]
        pedido["Pedido: qué agente es cada API key, qué hace y su área"]
        detallar["8 Detallar las suscripciones por asignación"]
        desglosar["11 Desglosar por departamento (plan)"]
        enviar["13 Enviar el reporte de IT (no estaba armado)"]
    end
    subgraph grafana ["Grafana, carpeta Inflight"]
        abrirAws["1 Abrir el tablero AWS costs"]
        rango["2 Poner el rango del mes"]
        leerTotal["3 Leer el costo del periodo y darlo en dólares sin K"]
        leerCategorias["4 Leer el costo por categoría y por servicio"]
        abrirApi["5 Abrir el tablero de costos de la API de modelos"]
        leerLlaves["6 Leer el gasto por API key"]
    end
    subgraph licencias ["Hoja EDITION LOGINS"]
        abrirHoja["7 Ver las cuentas de Adobe y su asignación"]
    end
    subgraph libro ["Libro v11, pestaña D&S"]
        leerDys["9 Leer la suma de la cuenta 6140 por proveedor y mes"]
        arrastrar["10 Arrastrar las fórmulas a los meses que faltan"]
        agregar["12 Agregar las suscripciones que faltan"]
    end
    subgraph lider ["Líder técnico, equipo de TI"]
        antes["Antes: conectar el tablero al módulo de gastos del ERP"]
        pendiente["Pendiente: dar grupo a los servicios en Otros"]
    end
    inicio --> abrirAws
    antes -.->|"Pedido anterior"| abrirAws
    abrirAws --> rango
    rango --> leerTotal
    leerTotal --> leerCategorias
    leerCategorias -.->|"Queda pendiente"| pendiente
    leerCategorias --> abrirApi
    abrirApi --> leerLlaves
    leerLlaves -.->|"Pide"| pedido
    leerLlaves --> abrirHoja
    abrirHoja --> detallar
    detallar --> leerDys
    leerDys --> arrastrar
    arrastrar --> desglosar
    desglosar --> agregar
    agregar --> enviar
    enviar --> fin
```

Las flechas punteadas marcan lo que no es flujo: el pedido anterior a la sesión, el pendiente y el pedido por agente.

**Decisiones y ciclos**

Nadie dijo una decisión ni una repetición en este tramo: el lienzo v2 no tiene rombos ni vueltas. La versión 1 dibujaba un rombo «¿Falta una suscripción en la lista maestra?» con su vuelta; salió porque lo dicho es un pendiente puntual del 21 [V 1:19:26]. — Explícito

Lo que sí se vio son situaciones sin regla dicha. Quedan como preguntas, no como pasos:

| # | Situación | Qué se vio o se dijo | Fuente | Etiqueta |
|---|---|---|---|---|
| 1 | Un servicio de AWS no tiene grupo | El tablero lo pone en «Otros»; el Project Manager lo deja pendiente con el Líder técnico y la persona de la oficina de Colombia | [V 1:14:32]; [H 3], [H 4] | Explícito lo que se ve; la regla, Por confirmar (TI-5.3) |
| 2 | Una llave no dice qué agente es | El tablero solo da el nombre técnico; el Project Manager quiere saber qué agente es y ya lo había pedido | [V 1:17:52]; [H 5] | Explícito; hoy no hay regla (TI-5.1) |
| 3 | Una suscripción no está en la lista maestra | La agrega a mano | [V 1:19:26]; [H 7] | Explícito como pendiente; con qué la compara y cada cuánto, Por confirmar (PM-5.4) |
| 4 | Un mes no tiene fórmula en `D&S` | Arrastra las fórmulas | [V 1:19:26]; [H 7] | Explícito |
| 5 | Un plan tiene asientos de personas de varias áreas | No se dijo cómo se reparte | [V 1:15:50] | Por confirmar (PM-5.3) |
| 6 | Qué periodo se reporta | Se elige a mano; noviembre fue el ejemplo | [V 1:13:36] | Por confirmar (PM-5.5) |

## 4. Dónde duele

| Dolor | Qué pasa | Paso | Fuente | Etiqueta |
|---|---|---|---|---|
| D1 · Fuera del ERP | Los dos tableros están en Grafana, y el Project Manager no quiere tener que entrar ahí: lo quiere ver todo en el módulo de Expenses. Ya lo pidió | 1 | [V 1:13:36] | Explícito; en qué va, Por confirmar |
| D2 · La «K» | «Costo AWS del periodo» abrevia con «K», y él la rechaza | 3 | [V 1:13:36]; [H 2] | Explícito |
| D3 · «Otros» sin explicar | Es la segunda categoría por costo, y él no sabe qué contiene: «en lo que sea que sea esto» | Pendiente | [V 1:15:50], [V 1:14:32]; [H 2] | Explícito |
| D4 · Llaves sin agente | El gasto se ve por el nombre técnico de la llave, no por agente. Lo había pedido antes y sigue igual | 6 | [V 1:17:52]; [H 5] | Explícito |
| D5 · Tableros sin responsable | El 21 no estaba definido quién se hace cargo de los tableros. Natalia entendía que los tomaría otra persona del equipo técnico; el Project Manager le pidió preguntarlo al Líder técnico | Pendiente | [V 1:15:39], [V 1:15:50] | Explícito ([P-53](../../01-contexto/preguntas-abiertas.md)) |
| D6 · Fórmulas a mano | Las fórmulas de `D&S` se arrastran a mano, mes a mes | 10 | [V 1:19:26]; [H 7] | Explícito |
| D7 · Lista incompleta | Faltan suscripciones en la lista maestra; él señala varias en pantalla | 12 | [V 1:19:26]; [H 7] | Explícito |
| D8 · Sin departamento | `D&S` desglosa por proveedor, por cuenta y por tarjeta; el reporte que quiere va por departamento | 11 | [H 7]; [V 1:19:26] | Explícito |

**Puntos que salieron del lienzo por no estar dichos.** Se ven en pantalla o salen del blueprint, pero nadie los planteó como dolor. Quedan como preguntas ([sección 10](#10-preguntas)):

- **Dos fechas de corte.** «Datos al» no es la misma en los dos tableros [H 2], [H 5]. — Explícito (pantalla)
- **Credenciales en la hoja de licencias.** Según la pantalla, la hoja tiene columnas con claves vigentes [V ≈1:20:00] (pantalla). — Explícito (pantalla) ([P-58](../../01-contexto/preguntas-abiertas.md))
- **La cuenta de la nube y de la API.** `D&S` solo suma 6140 [V ≈1:21:00] (pantalla); 6170 solo aparece en el blueprint [LLC L147], [LLC L157]. — Por confirmar
- **Llaves de personas y de agentes juntas.** En el mismo tablero hay llaves con nombre de persona y llaves de agentes [H 5]. — Explícito (pantalla); qué significa para el reporte, Por confirmar
- **«Este mes» frente al periodo elegido.** Las tarjetas «Este mes» y «vs. mismo día del mes anterior» pueden no seguir el rango elegido [H 2], [H 5]. — Por confirmar

## 5. Ficha SIPOC

| Proveedores | Entradas | Proceso | Salidas | Clientes |
|---|---|---|---|---|
| «AWS costs» y el tablero de costos de la API de modelos (Grafana › Inflight), del desarrollador que hizo los tableros; la hoja «EDITION LOGINS»; la pestaña `D&S` del libro v11 | El costo del mes de AWS por categoría y servicio; el gasto del mes por API key; los asientos asignados de cada plan; las cuentas de Adobe y su asignación; las suscripciones por proveedor y mes (cuenta 6140, solo en pantalla) | Pasos 1 a 13, más el pedido por agente y el pendiente de «Otros». Sin decisiones dichas | «El reporte de IT», en dólares, sin «K», desglosado por departamento (plan). El 21 no estaba armado | El Gerente |

- **Disparador:** la viñeta del correo del Gerente [V ≈48:00] (pantalla). — Explícito
- **Frecuencia:** no se dijo. El primero, al día siguiente [V 1:15:50]; todos los entregables, la semana siguiente [V 1:30:56]. — Por confirmar
- **Responsable hoy:** el Project Manager, que dice tener «un trabajo avanzado» [V 1:19:26]. — Explícito

## 6. Línea base

Nada está medido. Los tiempos de la sesión del 21 no son línea base, porque el Project Manager explicaba mientras trabajaba ([metodología](../../00-metodologia.md#línea-base)), y el reporte aún no existía. Las métricas se miden en el entorno restringido ([P-03](../../01-contexto/preguntas-abiertas.md)) y aquí solo se anotan agregados.

| Métrica | Qué se mide | De dónde saldría | Estado |
|---|---|---|---|
| Tiempo de armado | Del correo del Gerente al envío del reporte, con la revisión del Project Manager | Autorregistro | Sin medir |
| Tiempo de lectura de los tableros | Por mes: poner el rango, leer los totales y pasarlos a dólares completos | Observación silenciosa | Sin medir |
| Costo sin grupo | Parte del costo de AWS que queda en «Otros» | El propio tablero, como agregado | Sin medir |
| Llaves sin identificar | Llaves del tablero de la API sin agente, función ni área conocidos | El propio tablero | Sin medir |
| Meses sin fórmula | Meses de `D&S` sin arrastrar el día del armado | Versiones del libro | Sin medir |
| Suscripciones fuera de la lista | Proveedores que faltan en la lista maestra el día del armado | Columnas de control de `D&S` | Sin medir |
| Retrabajo | Correcciones pedidas por el Gerente después del envío | Correos | Sin medir |
| Frescura | Días entre «Datos al» de cada tablero y el envío | Tableros y fecha del envío | Sin medir |

## 7. Qué está resuelto y qué no

| Parte | Estado hoy | Fuente | Etiqueta |
|---|---|---|---|
| Traer el costo de AWS | Lo hace el tablero, que muestra «Conectado» y la fecha de su última actualización; el rango se pone a mano | [H 1], [H 2] | Explícito (pantalla) |
| Agrupar AWS por categoría | Hecho «más o menos»; quedan servicios en «Otros» | [V 1:14:32]; [H 3], [H 4] | Explícito |
| Dar la cifra en dólares, sin «K» | El tablero abrevia; él la quiere completa | [V 1:13:36]; [H 2] | Explícito |
| Traer el gasto por API key | Lo hace el tablero, por nombre técnico | [H 5] | Explícito (pantalla) |
| Saber qué agente es cada llave | No está; pedido antes de la sesión | [V 1:17:52] | Explícito |
| Ver los tableros en el módulo de Expenses | Pedido al Líder técnico | [V 1:13:36] | Explícito; en qué va, Por confirmar |
| Responsable de los tableros | Sin definir el 21 | [V 1:15:39], [V 1:15:50] | Explícito |
| Cuentas de Adobe y su asignación | En la hoja de licencias | [V 1:19:26]; [H 6] | Explícito; si trae costo, Por confirmar |
| Suscripciones por proveedor y mes | En `D&S`, con fórmulas | [V 1:19:26]; [H 7] | Explícito |
| Meses al día en `D&S` | No: «Nov» vacía | [H 7] | Explícito |
| Lista maestra completa | No | [V 1:19:26] | Explícito |
| Desglose por departamento | No existe; es un plan | [V 1:19:26] | Explícito |
| Armar y enviar el reporte | El 21 no estaba armado | [V 1:15:50] | Explícito |

**Lo que el Project Manager quiere a futuro**, dicho por él:

- Verlo todo en el módulo de Expenses del ERP, sin entrar a Grafana [V 1:13:36], [V 1:15:50]. — Explícito
- Saber qué agente es cada llave, dentro del reporte y sin cambiar su nombre técnico [V 1:17:52], [V 1:18:45]. — Explícito
- Desglosar las suscripciones por departamento [V 1:19:26]. — Explícito

**Lectura.** Los costos de la nube y de la API ya llegan solos a los tableros. Lo que queda a mano es leer, traducir a dólares completos, saber qué es cada llave, completar `D&S` y desglosar. La [investigación transversal](../../../investigacion/automatizacion-por-proceso/transversal.md) inventaría fuentes por API para la fase 3; es insumo, no decisión. «Automatizar una parte» o «no automatizar» son resultados posibles. — Inferido

## 8. Lo que se necesita de cada rol

Los códigos son los de los [pedidos del modelo de cada proceso](../../02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22), en su [apartado del proceso 5](../../02-entendimiento/requisitos-por-reporte.md#5-gastos-de-ti-2026-12-23). Salen del modelo local v2 (2026-12-23). TI-5.1 va primero, porque es el pedido prioritario. «Equipo de TI» es el Líder técnico.

| Código | De quién | Qué se necesita | Para qué | Relacionada |
|---|---|---|---|---|
| **TI-5.1** | Equipo de TI | **Prioritario.** Por cada API key de «Gasto por automatización»: qué agente es, qué hace y a qué área pertenece, sin renombrar la llave. El otro nombre va dentro del reporte, como EC2 → Desarrollo en «AWS costs». Incluye las llaves de agentes (`…-reconciliation`, `…-agents-expense` con `prod-` y `dev-`, y las demás), «Otras» y «Sin API key» | Es el pedido del Project Manager | [Sección 2.2](#22-qué-agente-es-cada-api-key-qué-hace-y-de-qué-área-es-sin-renombrar-la-llave); D4 |
| PM-5.1 | Project Manager | Validar este modelo y los tres datos por llave (agente, función y área), con su ejemplo de «"finance", categorización» | Cerrar la fase 1 | [Sección 10](#10-preguntas) |
| TI-5.2 | Equipo de TI | «Costo AWS del periodo» y «Mes anterior completo» en dólares, sin «K» | El formato que pide | [Sección 2.1](#21-la-cifra-completa-en-dólares-sin-k); D2 |
| TI-5.3 | Equipo de TI | El grupo de Transfer Family, CloudWatch y Lightsail, que hoy están en «Otros» | Que «Otros» no esconda costo | D3 |
| TI-5.4 | Equipo de TI | Quién se hace cargo de los tableros | Que tengan responsable | D5; [P-53](../../01-contexto/preguntas-abiertas.md) |
| TI-5.5 | Equipo de TI | Que los tableros aparezcan en el módulo de Expenses del ERP | No entrar a Grafana | D1 |
| PM-5.2 | Project Manager | Si la cifra en dólares lleva centavos | Fijar el formato | [Sección 2.1](#21-la-cifra-completa-en-dólares-sin-k) |
| PM-5.3 | Project Manager | La lista de departamentos del desglose | Hacer el desglose | D8 |
| PM-5.4 | Project Manager | Las suscripciones que faltan en «1 · 2026 Subscriptions – Master List» | Completar la lista | D7 |
| PM-5.5 | Project Manager | El periodo del reporte: noviembre se tomó como ejemplo | Saber qué meses se leen | — |
| G-5.1 | Gerente | Confirmar el alcance que entiende el Project Manager: «todo lo que es relacionado a IT» | Saber qué entra | [Sección 1](#1-propósito-y-alcance) |
| G-5.2 | Gerente | Si el «contrato con IT» que nombró el 9 entra en este reporte | Saber si falta una parte | [R 42:50] |

Siguen vigentes los pedidos de la [sección 5 de qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#5-gastos-de-ti), en particular la hoja de licencias sin las columnas de claves ([P-58](../../01-contexto/preguntas-abiertas.md)).

## 9. Diferencias con lo que ya decía el repositorio

No se borra lo anterior: queda aquí, con su fuente, hasta que el Project Manager o el responsable de cada punto lo resuelva.

| Tema | Lo que decía el repositorio | Lo que muestra la sesión del 21 | Fuente | Cómo queda |
|---|---|---|---|---|
| Qué hay | «Ya hay: nada como proceso» ([requisitos, sección 5](../../02-entendimiento/requisitos-por-reporte.md#5-gastos-de-ti)) | Como proceso, es cierto. Pero ya hay piezas: dos tableros que se actualizan solos, la pestaña `D&S` con fórmulas y la hoja de licencias | [H 1]–[H 7] | Corregido en parte; la corrección ya figura en esa sección |
| Por departamento | «Qué es»: el gasto por concepto y por departamento (requisitos, sección 5) | El departamento es un plan, dicho en futuro | [V 1:19:26] | Corregido: hoy no hay desglose por departamento |
| Licencias | «Relacionado: las facturas descargadas de un proveedor de licencias» (requisitos, sección 5) | La nota 5.8 suma al reporte las cuentas de Adobe de «EDITION LOGINS». Lo del código al iniciar sesión viene de la sesión del 18 | [H 6]; sesión del 18 [12:58] | Completado |
| Tableros | Tecnología: quién retoma los tableros, que no tienen responsable (requisitos, sección 5; P-53) | Además, ya está pedido que los tableros pasen al módulo de Expenses | [V 1:13:36] | Completado (TI-5.5) |
| Nombre de cada llave | Tecnología: «el nombre de negocio de cada llave o agente» (requisitos, sección 5) | «Nombre de negocio» es del resumen automático [H 9]. Él pide saber qué agente es, qué hace y su área, sin renombrar | [V 1:17:52], [V 1:18:45] | Precisado (TI-5.1) |
| Lo que falta del Gerente | Formato y frecuencia (requisitos, sección 5) | También el alcance y el periodo; noviembre fue un ejemplo | [V 1:13:36], [V 1:15:50] | Completado (G-5.1, PM-5.5) |
| Qué quiere el Gerente | «Todo lo relacionado con TI», como Explícito ([R5]) | Lo dijo el Project Manager; es su lectura. El correo solo pregunta «IT Expenses?» | [V ≈48:00] (pantalla); [V 1:15:50] | Se conserva como lectura del Project Manager; Por confirmar (G-5.1) |
| Grupos de la nube | El tablero agrupa en desarrollo, almacenamiento y soporte ([R5]) | Hay un cuarto grupo, «Otros», el segundo por costo, y la agrupación es «más o menos» | [H 2]–[H 4]; [V 1:14:32] | Corregido |
| Servicios sin grupo | «Clasificar algunos servicios, con ayuda de Tecnología» ([R5]) | Nombró tres servicios y a dos personas: el Líder técnico y la persona de la oficina de Colombia. En pantalla hay cinco servicios en «Otros» | [V 1:14:32]; [H 3], [H 4] | Precisado |
| Valor completo | «Prefiere ver el valor completo, sin abreviar» ([R5]) | Lo dicho es «en dólares», sin «K»; «completo» es del resumen automático | [V 1:13:36] | Precisado |
| Tablero de la API | «Otro tablero, por agente» ([R5]) | El tablero va por API key («Automatización»), con «Otras», «Sin API key» y llaves con nombre de persona. Falta saber qué agente es cada llave | [H 5]; [V 1:17:52] | Corregido |
| Gasto de la API en noviembre | Salió «casi todo» del agente de conciliación, como Explícito (pantalla) ([R5]) | La línea de pantalla dice que la llave de conciliación encabeza la leyenda. «Casi todo» es del resumen automático | [V ≈1:18:00] (pantalla); [H 5], [H 9] | Corregido: es la primera; que sea casi todo no consta |
| Quién hizo los tableros | «Una persona de Tecnología que ya no está» ([R5]) | Que ya no está lo dijo Natalia, no el Project Manager; él solo dice quién los hizo | [V 1:13:26], [V 1:13:32] | Atribución corregida |
| Pestaña de suscripciones | «Una pestaña con fórmulas en el libro del reporte» ([R5]) | Solo suma 6140; «Nov» sin arrastrar; faltan proveedores. El libro es la v11 | [H 7]; [V ≈1:21:00] (pantalla) | Completado |
| Periodo | La nota de la sesión no lo dice ([R5]) | Noviembre se eligió «como ejemplo» | [V 1:13:36] | Completado (PM-5.5) |
| Fuentes y frecuencia | T18: cruce con los «tableros de costos y módulo de gastos»; frecuencia por confirmar ([inventario de tareas](../../02-entendimiento/inventario-de-tareas.md)) | Faltan como fuentes la hoja de licencias y `D&S`. La frecuencia no se dijo | [H 6], [H 7]; [V 1:30:56] | Completado; la frecuencia sigue Por confirmar |
| Nota del proceso (modelo v1) | Hasta el 2026-12-23, la [nota del proceso 5](../../procesos/5-gastos-de-ti.md) decía que el Project Manager sabe a qué agente corresponde cada llave, que faltaba «juntar las cuatro fuentes», y usaba los códigos del modelo v1 (G-5.1 a G-5.3, PM-5.1 a PM-5.6, TI-5.1 a TI-5.3) | Él quiere saber qué agente es cada llave; lo de las cuatro fuentes no se dijo; el modelo v2 renumera los pedidos (TI-5.1 es el consumo por agente, PM-5.2 los centavos, PM-5.3 los departamentos) | [V 1:17:52]; modelo local v2 | Corregido en la nota el mismo día. Valen los códigos de la [sección 8](#8-lo-que-se-necesita-de-cada-rol); lo del archivo único queda como pregunta |
| Fuentes por API | «Proceso 5, sin modelar»: fuentes de tres nubes, de proveedores de modelos y de licencias SaaS ([investigación transversal](../../../investigacion/automatizacion-por-proceso/transversal.md), apartado e) | La sesión solo mostró AWS a través de Grafana, la API de modelos, las cuentas de Adobe y `D&S`. No aparecieron otras nubes ni licencias de oficina. El tablero de AWS ya está conectado | [H 1], [H 5]; [V 1:13:36] | Insumo para la fase 3; no cambia el modelo |

**Diferencias dentro de las fuentes del 21.** Las corrigió la verificación v2 del modelo local:

| Tema | Una fuente dice | Lo que se sostiene | Fuente |
|---|---|---|---|
| El alcance | La nota 5.4: el reporte es todo lo relacionado con AWS | «Todo lo que es relacionado a IT»; AWS es una parte | [V 1:15:50]; [H 4] |
| Para qué es el reporte | La hoja 6: para ver todo «de forma métrica» | Lo que «en el macro es IT» | [V 1:19:26]; [H 6] |
| El desglose | La hoja 7 lo pone en presente | Es un plan: «se lo voy a desglosar» | [V 1:19:26]; [H 7] |
| Ya formulado | La hoja 7: el archivo de reporte ya está formulado | Él dice que tiene un trabajo avanzado, que le falta arrastrar y agregar proveedores | [V 1:19:26]; [H 7] |
| El periodo | La nota 5.1: se consulta noviembre | Noviembre fue un ejemplo | [V 1:13:36]; [H 1] |
| La cifra del total | La nota 5.2 copia la cifra de la transcripción, con «k» | La transcripción tenía un error frente al panel; la nota siguiente trae la correcta. Aquí no se copia ninguna | [H 2] |
| La agrupación | La nota 5.3: el desarrollador agrupó en tres categorías, con énfasis | «Más o menos», sin palabra de énfasis, y con un cuarto grupo, «Otros» | [V 1:14:32]; [H 2] |
| Servicios pendientes | La nota 5.4 nombra uno | Él nombró tres; en pantalla hay cinco en «Otros» | [V 1:14:32]; [H 3], [H 4] |
| Los planes del asistente | La hoja 4: uno para administración, «Project Manager» y pilotos | Es el área, «project management», no el cargo | [V 1:15:50]; [H 4] |
| El código de Adobe | La nota 5.8: algunas cuentas piden código al iniciar sesión | No se dijo el 21; viene de la sesión del 18 | Sesión del 18 [12:58]; [H 6] |
| Las cuentas de Adobe | La nota 5.8: las cuentas a las que se tiene acceso | Las cuentas y a quién están asignadas | [V 1:19:26]; [H 6] |
| «Dólares» | La copia enmascarada y el reloj no lo traen | Está en el PDF de Notta, en boca del Project Manager | [V 1:13:36] |
| «Lo que se consume» | El reloj: «lo que se construye» | Vale Notta, por el contexto | [V 1:14:32] |
| Kling AI | El reloj: equipo de desarrollo y de edición; Notta: de edición | Por confirmar | [V 1:19:26] |
| Las que faltan | Notta: «me falta este» seis veces; el reloj, cinco | La columna de control tiene seis ceros; que sean esos, Inferido | [V 1:19:26]; [H 7] |

**Con el blueprint del Project Manager**, solo como contraste:

| Tema | Blueprint | Documento o grabación | Fuente | Cómo queda |
|---|---|---|---|---|
| Versión del libro | La v9 es la activa | En la sesión se usa la v11 | [LLC L32]; [H 7] | Discrepancia; vale la v11 |
| Eje del reparto | Los cargos del asistente se reparten por tarjeta y unidad de negocio | La grabación los reparte por asignación, y el reporte irá por departamento | [LLC L157]; [V 1:15:50], [V 1:19:26] | Explícito los dos lados; cómo se cruzan, Por confirmar |
| Cuenta del asistente | Un cargo del asistente puede ir a 6140 o a 6170 según la tarjeta | `D&S` solo suma 6140 | [LLC L157]; [V ≈1:21:00] (pantalla) | Por confirmar |
| Lista de proveedores | Una lista maestra de proveedores de suscripciones, `ds_vendors.json` | La pestaña tiene sus propias listas, y aun así faltan proveedores | [LLC L159]; [H 7]; [V 1:19:26] | Cuál manda, Por confirmar |
| El reporte | La sección de reportes está vacía; Grafana no se nombra | El reporte se arma con Grafana, la hoja de licencias y `D&S` | [LLC L316–L317] | Explícito |
| Cuenta de AWS | Clasifica TI con 6170 y sus subcuentas; no nombra AWS | AWS no tiene cuenta escrita | [LLC L97], [LLC L147] | Por confirmar |

## 10. Preguntas

**Al Project Manager**

| Pregunta | Para qué | Relacionada |
|---|---|---|
| ¿Qué agente es el de «"finance", categorización»? Lo dijiste leyendo la llave de conciliación | Resolver el ejemplo del pedido | TI-5.1, PM-5.1 |
| ¿«"finance", categorización» son dos datos, el área y la función, o un solo nombre? | Fijar los tres datos por llave | PM-5.1 |
| ¿También debe ir sin «K» el «Gasto del periodo» del tablero de la API de modelos? | Extender o no el formato | TI-5.2 |
| ¿Qué corte usa el reporte, si «Datos al» no coincide entre los dos tableros? | Fijar la fecha de corte | PM-5.5 |
| ¿En qué cuenta caen AWS y la API de modelos, 6140 o 6170? | Saber si `D&S` las incluye | — |
| ¿El reporte usa el consumo que muestran los tableros o lo cobrado en la tarjeta? | Fijar la base de la cifra | — |
| ¿«Acá» es la columna «2026 Subscriptions on DB»? ¿Los ceros de la columna de control son proveedores que faltan o el mismo proveedor con otro nombre? ¿Qué significan los colores y la marca «New»? | Entender la lista maestra | PM-5.4 |
| ¿Se puede trabajar con «EDITION LOGINS» sin las columnas de credenciales? | No recibir claves | [P-58](../../01-contexto/preguntas-abiertas.md) |
| ¿Qué tiene que ver con este reporte el inicio de sesión con código en las cuentas de Adobe? | Ubicar la nota 5.8 | — |
| ¿El reporte de TI se arma en un solo archivo? ¿En cuál? | Saber dónde vive la salida | — |
| ¿Cómo se reparte un plan con asientos de personas de varias áreas? | Escribir la regla del desglose | PM-5.3 |
| ¿`D&S` lee las pestañas del banco que copias desde el archivo de trabajo? El 18 lo dijiste en general (sesión del 18 [01:16:01]) | Confirmar de dónde sale la suma | — |
| ¿La persona de la oficina de Colombia es del equipo técnico? | Saber a quién pedir los grupos | TI-5.3 |
| ¿Quién ocupa cada asiento de los planes y qué tarjeta paga cada plan? | Asignar cada plan | PM-5.3 |
| ¿Cada cuánto se repite el reporte? ¿Se envió el del 22? | Fijar la frecuencia | G-5.1 |
| ¿Me recorres de tres a cinco meses o reportes reales, uno de ellos raro (un servicio nuevo en «Otros», una llave nueva o una suscripción que no está en la lista)? | Condición de validación de la fase 1 | PM-5.1 |

**Al Gerente**

| Pregunta | Para qué | Relacionada |
|---|---|---|
| ¿Qué periodo, formato, frecuencia y medio de envío quiere para «IT Expenses?»? ¿Qué decide con él? | Fijar la salida | G-5.1 |
| ¿Entra el «contrato con IT», con ese nombre y separado de las suscripciones? | Saber si falta una parte | G-5.2 |
| ¿«Todo lo relacionado a IT» incluye los equipos? | Cerrar el alcance | G-5.1 |
| ¿Acepta una línea «Otros» en el reporte? | Saber si hay que agrupar todo | TI-5.3 |

**Al Líder técnico**

| Pregunta | Para qué | Relacionada |
|---|---|---|
| ¿En qué va el pedido de llevar los tableros al módulo de Expenses del ERP? | Saber si la lectura llegará del ERP | TI-5.5 |
| ¿Qué hay en «Otras» y en «Sin API key»? | Completar el gasto por llave | TI-5.1 |
| ¿Las llaves con nombre de persona son de la misma cuenta de API que las de los agentes? | Separar personas y agentes | TI-5.1 |
| ¿Qué distingue `prod-` de `dev-` en el filtro «Entorno»? ¿Una API key corresponde a un solo agente? | Leer bien cada llave | TI-5.1 |
| ¿«Este mes» y «vs. mismo día del mes anterior» siguen el periodo elegido? | No mezclar fechas | — |
| ¿A qué grupo van Amazon EC2 Container Registry (ECR) y AWS Key Management Service, que también están en «Otros»? | Completar los grupos | TI-5.3 |
| ¿Dónde vive la regla servicio → grupo y quién la mantiene? | Saber de dónde sale la tabla A del [modelo de reglas](2-modelo.md#3-modelo-de-reglas) | TI-5.3, TI-5.4 |
| ¿Hay un acceso de solo lectura, con exportación, a los dos tableros? | Leer sin entrar a mano | [P-53](../../01-contexto/preguntas-abiertas.md) |
| ¿Qué muestran «Conciliación y estado de los datos» y los dos «Informe de costos…»? ¿Cuál vale, el tablero de costos o el informe? | Saber qué fuente usar | — |
| ¿«Costo AWS del periodo» es costo de uso o lo facturado? ¿Incluye impuestos o créditos? ¿El corte en UTC coincide con la factura? | Saber qué mide el total | — |
| ¿Quién administra los usuarios de Grafana? | Saber de quién depende el acceso | TI-5.4 |

## 11. Trazabilidad

Cada ficha de la lectura guiada (F01 a F17) y dónde quedó. «Paso» remite a la tabla de la [sección 3](#3-el-proceso-de-hoy).

| Ficha | Tema | Paso o sección donde quedó |
|---|---|---|
| F01 | El quinto reporte del correo: «IT Expenses?» | Inicio, paso 13 y Fin; sección 1 (la pregunta y el alcance); G-5.1 |
| F02 | El tablero de Grafana que se pidió conectar al ERP | Antes y paso 1; D1; TI-5.5; sección 9 (tableros) |
| F03 | Elegir el mes en el selector de periodo | Paso 2; decisión 6; PM-5.5 |
| F04 | Leer el total de AWS del mes | Paso 3; D2; sección 9 (la cifra del total) |
| F05 | La cifra en dólares, sin «K» | Paso 3; sección 2.1; D2; TI-5.2 y PM-5.2 |
| F06 | La agrupación por categoría y a quién preguntar | Paso 4 y Pendiente; D3 y D5; TI-5.3 y TI-5.4 |
| F07 | El costo por servicio en el detalle | Paso 4; [modelo de datos](2-modelo.md#2-modelo-de-datos) («buckets») |
| F08 | Lo pendiente de categorizar en «Otros» | Pendiente y Fin; D3; TI-5.3; sección 9 (el alcance) |
| F09 | Las tres suscripciones del asistente de IA | Pasos 5 y 8; decisión 5; sección 9 (los planes del asistente) |
| F10 | Volver a la lista de tableros | Paso 5; D1 |
| F11 | El tablero de costos de la API de modelos en noviembre | Pasos 5 y 6; D4; sección 2.2 (lo que se ve) |
| F12 | Ver qué API key gastó | Paso 6 y Pedido; sección 2.2; D4 |
| F13 | Qué agente es cada API key, qué hace y su área, sin renombrar | Pedido; sección 2.2; TI-5.1 y PM-5.1 |
| F14 | Las cuentas de Adobe de «EDITION LOGINS» | Paso 7; sección 9 (licencias; el código de Adobe); P-58 |
| F15 | Las suscripciones con su asignación | Pasos 8 y 9, y Fin; sección 9 (para qué es el reporte) |
| F16 | La pestaña `D&S`, ya formulada | Pasos 9, 10 y 12; D6 y D7; PM-5.4; sección 9 (ya formulado) |
| F17 | Desglosar por departamento: plan | Pasos 11 y 13; D8; PM-5.3; sección 9 (por departamento) |

## 12. Registro de validación

| Fecha | Quién | Qué se validó | Observaciones |
|---|---|---|---|
| — | — | Pendiente; lo valida el Project Manager | — |
