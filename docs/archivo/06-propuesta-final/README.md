---
estado: borrador
fecha: 2026-12-17
vigencia: respaldo
valida: Daniel (Project Manager de Finanzas)
aprueba: Miki
---

# Propuesta final: automatización de Finanzas con lo que ya funciona

**Estado:** borrador para la muestra del 2026-12-18. Lo valida Daniel y lo aprueba Miki. Cada afirmación lleva su fuente y su etiqueta (Explícito, Inferido o Por confirmar). No incluye cifras.

## 1. En una página

**Qué se resuelve.** El trabajo manual de Daniel en Finanzas. El primer objetivo es lo que él pidió primero: saber, vuelo por vuelo, si se registraron las millas, sin depender de su equipo ni de su cuenta. — Explícito ([V 14:49], [V 23:57], [V 26:34], reunión del 2026-12-16)

**Cómo.** Todo sigue la misma lógica, sin importar de dónde viene el dato:

> **leer → dejar los datos iguales → aplicar las reglas → una persona revisa → entregar**

- n8n trae lo que llega (correo, carpeta, horario).
- Un servicio propio hace el trabajo con reglas fijas.
- Un agente con un modelo de lenguaje planifica, explica y aprende.
- Ninguna cifra la calcula ni la escribe el modelo, y nada se registra sin que una persona lo apruebe. — Explícito (código en `laboratorio/finanzas/`, [bitácora del 2026-12-17](../../00-bitacora.md))

**Qué ya funciona** (probado el 2026-12-17):
- **Millas LifeMiles, con datos reales:** el sistema entra solo con un acceso guardado de forma cifrada, abre toda la actividad, la normaliza, la guarda sin duplicados, compara vuelo por vuelo y entrega CSV y Excel.
- **Movimientos bancarios, con datos de prueba:** copia de Excel con aprobación.
- **AAdvantage:** la persona entra y copia su actividad; el resto es automático. — Explícito (pruebas del laboratorio; bitácora)

**Qué se necesita para seguir:**

| Quién | Qué |
|---|---|
| Miki | Autorizar el uso de datos reales de la empresa (P-03) |
| Fabián | El acceso de solo lectura al ERP por su MCP (P-05) |
| Daniel | Confirmar si Inflight tiene AAdvantage Business y quién administra el portal |
| American | Su permiso escrito para leer AAdvantage con un programa |

## 2. Los procesos y en qué punto está cada uno

Son los 11 procesos de la propuesta enviada al líder técnico el 2026-12-14. «Funciona» quiere decir con programa y pruebas; ninguno se ha probado con datos reales de la empresa, y Daniel no ha validado ningún modelo. — Explícito

| Proceso | Estado | Cómo queda | Qué falta |
|---|---|---|---|
| **Millas LifeMiles** | **Funciona, con datos reales** de una cuenta personal | El sistema entra solo, abre toda la actividad, la normaliza, la recuerda sin duplicados y compara cada vuelo. Si piden un código, lo escribe la persona; ante un captcha o un rechazo, se detiene | Las cuentas de la empresa y su lista de vuelos |
| **Millas AAdvantage** | **Funciona con persona en el ciclo** | La persona entra y copia su actividad con un script guiado; el resto es automático | El permiso de American o los reportes de AAdvantage Business |
| **Movimientos bancarios** | **Funciona con datos de prueba** | Reglas fijas, copia de Excel comprobada, aprobación por correo y vuelta atrás si se rechaza | Datos reales (P-03); los cargos por el MCP del ERP |
| **Cancelaciones** | **En parte** | Registra el aviso del correo una sola vez y sin el cuerpo | Buscar el abono en los movimientos |
| Recibos y órdenes de compra | Espera acceso | Lectura del ERP por MCP, de solo lectura | El MCP (P-05, P-20) |
| Plan de caja | Por modelar | Depende de movimientos, gastos e ingresos | Ver la rutina de Daniel |
| Droneview | Por modelar | Archivo mensual desde una carpeta | Cómo llega el archivo |
| 36PP, libro mayor y movimientos | Por modelar | Archivos desde carpetas | Validar las reglas con Daniel |
| Seguros | No se automatiza todavía | Tiene criterio humano y pólizas escaneadas | Decidir qué parte se automatiza |
| Ventas semanales | Ya funciona en la cuenta de Daniel | Sin cambios | Que no dependa de su cuenta |
| Comparación con TI | Por confirmar | — | Saber si se sigue usando |

Fuentes: inventario y mapa de procesos ([inventario](../../02-entendimiento/inventario-de-tareas.md), [mapa](../../02-entendimiento/mapa-de-procesos.md)); [viabilidad por proceso](../04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md); bitácora del 2026-12-17.

## 3. Arquitectura

**El núcleo es el agente persistente** ([`cerebro/`](../../../laboratorio/finanzas/cerebro/README.md)):
- orquesta, vigila, explica y aprende con aprobación;
- n8n es su entrada;
- el servicio y el agente de login son sus manos.

Cómo se guardan las credenciales y qué opciones hay: [credenciales](credenciales.md). Detalle de la estructura completa en el [README del laboratorio](../../../laboratorio/finanzas/README.md#estructura). — Explícito

```mermaid
flowchart LR
    subgraph client ["Personas"]
        projectManager["Project Manager"]
    end
    subgraph gateway ["Entradas"]
        n8nEntradas["n8n: correo, carpeta, horario"]
    end
    subgraph service ["Trabajo"]
        agenteProfundo["Agente que planifica y explica"]
        servicioFinanzas["Servicio con reglas fijas"]
        navegadorMillas["Navegador para LifeMiles"]
    end
    subgraph datastore ["Datos"]
        memoriaMillas["Memoria de millas sin duplicados"]
        copiaExcel["Copia de Excel y CSV"]
        memoriaAgente["Lecciones aprobadas"]
    end
    subgraph external ["Sistemas externos"]
        modeloLenguaje["Modelo de lenguaje"]
        erpMcp["ERP por MCP (falta P-05)"]
        driveResultados["Drive, carpeta Resultados"]
    end
    projectManager <-->|"Pide, aprueba y recibe"| n8nEntradas
    n8nEntradas -->|"Entrega lo que llega"| servicioFinanzas
    n8nEntradas -->|"Avisa al agente"| agenteProfundo
    agenteProfundo -->|"Usa sus herramientas"| servicioFinanzas
    servicioFinanzas -->|"Abre la cuenta"| navegadorMillas
    navegadorMillas -->|"Guarda movimientos"| memoriaMillas
    servicioFinanzas -->|"Escribe lo aprobado"| copiaExcel
    agenteProfundo -->|"Propone lecciones"| memoriaAgente
    agenteProfundo -.->|"Piensa sin cifras"| modeloLenguaje
    servicioFinanzas -.->|"Lee gastos"| erpMcp
    servicioFinanzas -.->|"Sube archivos"| driveResultados
```

| Capa | Qué hace | Dónde está |
|---|---|---|
| **Entradas** | Lee el correo con su credencial, vigila la carpeta Entrada y dispara por horario. Reparte por proceso y avisa | n8n ([flujos](../../../laboratorio/finanzas/servicio/n8n)) |
| **Manos** | Lee, normaliza, aplica las reglas, escribe la copia, entra a LifeMiles y compara las millas. Siempre igual, sin modelo de lenguaje | [Servicio](../../../laboratorio/finanzas/servicio/README.md) y [puntos](../../../laboratorio/finanzas/puntos) |
| **Cerebro** | Planifica, decide qué herramienta usar, explica el resultado, pide permiso y propone lo que aprendió | [Agente](../../../laboratorio/finanzas/cerebro) |
| **Memoria** | Movimientos de millas sin duplicados; lecciones que una persona aprobó | En el equipo, fuera del repositorio |
| **Ver** | Panel con la conversación, el plan, cada paso, los permisos y las lecciones; también la terminal | Panel local del agente |

**Dónde corre.**
- Hoy todo corre en un Mac, y n8n en la nube llega al servicio por un túnel temporal con clave. — Explícito
- Para no depender del equipo de Daniel, lo que sale de archivos y del ERP va a un servidor que despliega el equipo de Tecnología ([V 27:15]). — Explícito
- LifeMiles necesita un equipo con navegador. Tiene que ser de Finanzas, no solo el de Daniel. — Por confirmar

### Cómo se sostiene la lógica

Las piezas forman un solo circuito, y cada una tiene un trabajo que no hace ninguna otra. — Explícito (código y prueba por el túnel, 2026-12-18)

1. **n8n trae y reparte.** Lee el correo y la carpeta, o dispara por horario, y le pide el trabajo al servicio por el túnel, con su clave.
2. **El servicio hace el trabajo, siempre igual.** Entra a LifeMiles, lee, normaliza, guarda sin duplicados y compara. Cuando termina, le avisa a n8n.
3. **n8n le pide al agente persistente que lo explique** (`/agente/explicar`). El servicio lo llama por dentro, así que el agente no queda expuesto. El agente lo explica en pocas líneas, dice qué hacer y propone una lección.
4. **n8n envía el correo:** primero la explicación del agente y después la tabla del servicio.
5. **El mismo agente atiende el panel, la terminal y la interfaz de chat.** Cada vuelta de n8n queda como una conversación del día, «n8n · millas · fecha», y sus lecciones esperan aprobación.

| Pieza | Qué guarda | Si se cae |
|---|---|---|
| n8n | Qué entradas ya vio y el historial de ejecuciones | No llega nada nuevo; lo demás se puede usar a mano |
| Servicio | Los trabajos, sus estados y la memoria de millas (SQLite en el equipo) | n8n avisa por correo que no hubo respuesta; nada se registra |
| Agente persistente | Las conversaciones y las lecciones aprobadas | El correo de n8n sale igual, sin explicación |

**Quién aprueba qué:** el Project Manager aprueba las copias y las lecciones. La persona aprueba que el agente entre a una cuenta y escribe el código si el sitio lo pide.

### El agente persistente: harness, memoria y vigilancia

**Harness.** El agente usa un arnés de agente profundo (deepagents, sobre LangGraph) que trae resuelto lo que el agente necesita para trabajar solo. — Explícito ([agente](../../../laboratorio/finanzas/cerebro/agente.py))
- Un plan paso a paso, visible en el chat.
- Un subagente para millas.
- Archivos de trabajo propios.
- Una pausa para que una persona dé el permiso antes de entrar a una cuenta.
- Un resumen del contexto cuando la conversación se alarga.

**Memoria.** — Explícito

| Memoria | Qué guarda | Dónde está hoy |
|---|---|---|
| Conversaciones | Cada conversación, con sus pasos; cada vuelta de n8n queda como «n8n · ruta · fecha» | Servidor local del agente, en modo de desarrollo |
| Lecciones | Lo que propone el agente y lo que una persona aprobó; el agente solo usa lo aprobado y no puede escribir ahí | Memoria de largo plazo del agente |
| Mapa del proceso | Los workflows, las rutas, los estados y qué hacer ante cada error | [Conocimiento](../../../laboratorio/finanzas/cerebro/conocimiento/proceso.md), en el repositorio |
| Millas | Cada movimiento, sin duplicados | SQLite del equipo |
| Trabajos y eventos | Cada trabajo con su estado y su resultado, y los errores que cuenta n8n | SQLite del servicio |

**Vigilancia.** El agente revisa que el proceso esté sano y responde al Project Manager. — Explícito (prueba del 2026-12-18)
- Mira si el servicio responde.
- Detecta trabajos colgados: una revisión de millas de más de 20 minutos, o una aprobación de más de 48 horas.
- Ve los errores que el workflow de errores de n8n le cuenta al servicio.
- Ve si la ventana del navegador está abierta.
- Cuando el Project Manager pregunta por un problema, responde con el trabajo, la hora, la causa probable y qué hacer.
- En el chat se ve cada herramienta que usó, con su hora: es el registro.

**Lo que falta.**
- Hoy el agente vigila solo cuando se le pregunta: el latido periódico queda para el servidor. — Explícito
- El modo de desarrollo guarda las conversaciones en el equipo; no es para operar. — Explícito

### En el servidor (propuesta)

Si el servidor es AWS, [agentcore.md](agentcore.md) explica cómo alojar el agente en Amazon Bedrock AgentCore: Runtime, Browser y Secrets Manager, qué cambia en el código y qué falta probar. — Propuesto

```mermaid
flowchart LR
    subgraph client ["Project Manager"]
        chatPm["Chat con el registro"]
        slackPm["Slack (falta Tecnología)"]
        correoPm["Correo de aprobación"]
    end
    subgraph gateway ["Entradas del servidor"]
        n8nServidor["n8n propio (falta P-03)"]
        apiAgente["API del agente con acceso"]
    end
    subgraph service ["Trabajo"]
        agentePersistente["Agente persistente"]
        servicioFinanzas["Servicio con reglas fijas"]
        trabajadorMillas["Equipo de Finanzas con navegador"]
    end
    subgraph datastore ["Datos"]
        postgresAgente["Postgres: conversaciones y memoria"]
        baseServicio["Trabajos y eventos"]
    end
    subgraph external ["Sistemas externos"]
        modeloLenguaje["Modelo de lenguaje"]
        erpMcp["ERP por MCP (falta P-05)"]
        gestorSecretos["Gestor de secretos (falta P-32)"]
        sitioLifemiles["Sitio de LifeMiles"]
    end
    chatPm <-->|"Pregunta y ve el registro"| apiAgente
    slackPm <-->|"Recibe avisos y pregunta"| apiAgente
    correoPm <-->|"Aprueba copias"| n8nServidor
    n8nServidor -->|"Entrega y pide trabajos"| servicioFinanzas
    n8nServidor -->|"Latido cada 15 minutos"| agentePersistente
    apiAgente -->|"Abre la conversación"| agentePersistente
    agentePersistente <-->|"Vigila y explica"| servicioFinanzas
    servicioFinanzas <-->|"Encarga y recibe millas"| trabajadorMillas
    agentePersistente -->|"Guarda memoria"| postgresAgente
    servicioFinanzas -->|"Guarda trabajos y eventos"| baseServicio
    agentePersistente -.->|"Piensa sin calcular cifras"| modeloLenguaje
    servicioFinanzas -.->|"Lee gastos"| erpMcp
    servicioFinanzas -.->|"Toma las claves"| gestorSecretos
    trabajadorMillas -.->|"Entra con permiso"| sitioLifemiles
```

- **Servidor de Tecnología:**
  - n8n propio, porque los datos reales no salen a la nube sin P-03;
  - el servicio;
  - el agente, en un servidor de LangGraph con Postgres para las conversaciones y la memoria;
  - los secretos, en un gestor;
  - sin túnel.

  — Por confirmar (Fabián)
- **LifeMiles no va en el servidor:** corre en un equipo de Finanzas con navegador, que se conecta saliendo hacia el servidor. — Explícito ([V 27:15], BIT:945); el equipo está por confirmar
- **Latido:** cada 15 minutos n8n le pide al agente que revise la salud, y el agente solo avisa si hay algo. — Propuesto
- **Slack:** es el canal oficial de trazabilidad. El agente avisa ahí y responde con el registro de lo que hizo. — Propuesto (Natalia, 2026-12-18); la aplicación de Slack la da Tecnología

## 4. Controles

| Control | Cómo se cumple |
|---|---|
| **Una persona aprueba** | Ninguna copia se registra sin aprobación. El agente pide permiso antes de entrar a una cuenta |
| **El modelo no calcula ni escribe cifras** | Las cifras salen de las herramientas tal cual, y los archivos se escriben sin pasar por el modelo. El modelo sí puede leer los datos de los vuelos para explicarlos. Que no pegue tablas es una instrucción, no un bloqueo |
| **Credenciales seguras** | El acceso de LifeMiles y la clave del modelo viven en el llavero cifrado del equipo. No van en archivos, en n8n, en el repositorio ni en los mensajes |
| **Sitios que lo prohíben** | American no permite leer AAdvantage con programas sin su permiso escrito: entra la persona. Si un sitio bloquea o pide captcha, se detiene y no insiste |
| **Aprende con aprobación** | El agente propone lecciones; solo usa las que una persona aprobó |
| **Trazabilidad** | Cada trabajo queda con su identificador, su estado y su resultado; cada movimiento de millas, con su huella |
| **Se puede apagar** | Apagar n8n y el servicio devuelve todo al proceso manual. El libro principal nunca se toca |

Fuente: código y pruebas en `laboratorio/finanzas/` (suite del laboratorio y pruebas del agente, 2026-12-17). — Explícito

## 5. Lo que falta y quién lo decide

| # | Decisión | Quién | Para qué |
|---|---|---|---|
| 1 | Qué datos de la empresa pueden pasar por un modelo externo y por un servidor (P-03) | Miki | Pasar de datos de prueba a datos reales |
| 2 | Usuario de solo lectura y dirección del MCP del ERP; versión del protocolo (P-05, P-20) | Fabián | Recibos, gastos y cargos sin bajar archivos |
| 3 | Si Inflight tiene AAdvantage Business y quién administra su portal | Daniel o Miki | Descargar los reportes de viajes y millas de la empresa en CSV |
| 4 | Permiso escrito de American | American | Leer AAdvantage sin que entre una persona |
| 5 | En qué equipo de Finanzas corre LifeMiles | Miki y Daniel | Que no dependa del equipo de Daniel |
| 6 | Servidor siempre encendido para n8n y el servicio | Fabián | Que funcione con el equipo apagado |

**AAdvantage Business.** Si Inflight está inscrita, su portal entrega reportes en CSV de:
- viajes reservados y completados;
- millas ganadas o transferidas;
- gasto;
- estados mensuales;
- créditos de viaje.

Con esos archivos la comparación de AAdvantage queda automática sin entrar al sitio. — Por confirmar (portal de AAdvantage Business; columnas sin verificar)

## 6. Próximos pasos

| Ola | Qué | Condición |
|---|---|---|
| **1. Ahora** | Millas LifeMiles con las cuentas de la empresa; AAdvantage con la persona en el ciclo; movimientos con datos de prueba | Lista de vuelos de la empresa; equipo de Finanzas |
| **2. Con autorización** | Movimientos y cancelaciones con datos reales; AAdvantage Business por reportes | Decisiones 1 y 3 |
| **3. Con el ERP** | Recibos y órdenes; cargos para millas y cancelaciones; plan de caja | Decisión 2 |
| **4. En servidor** | Todo lo que sale de archivos y del ERP corre sin el equipo de Daniel | Decisión 6 |

Cada proceso pasa por las fases de la [metodología](../../00-metodologia.md): un modelo validado por Daniel y un diseño aprobado antes de operar.

## 7. Revisión del 2026-12-21: lo construido frente al paso a paso de Finanzas

Después de la muestra, Natalia contrastó esta propuesta con la sesión del 2026-12-18 con Daniel y con su mapa del paso a paso de Finanzas. — Explícito (bitácora, 2026-12-21)

**Lo que dice esa sesión** — Explícito
- Todo gira alrededor de un cargo, que necesita su recibo, su categoría y su PO.
- El destino es el módulo de gastos del ERP: Finanzas quiere dejar el libro de Excel y dejar de descargar los movimientos del banco.
- El libro sigue vivo porque el estado «sin recibo» del módulo todavía no es fiable.
- Casi todo lo manual está en conseguir el recibo: suscripciones, nómina y viajes.

**Dónde queda cada pieza de esta propuesta**

| Pieza | Decisión | Por qué |
|---|---|---|
| Extractos del banco (CSV y PDF) hacia la copia del libro | En pausa, como respaldo | Mejora un camino que Finanzas quiere reemplazar. No se borra |
| Agente que entra a una cuenta con el acceso guardado | Se reutiliza | Es el mecanismo de «entrar a la cuenta y bajar el PDF» de los recibos que no llegan por correo |
| Comparación de comprobantes con el ERP | Se reutiliza | Es la base para contrastar el módulo con otra fuente |
| Núcleo, supervisor y n8n | Se conservan | n8n queda en pausa hasta tener una dirección fija para el servicio |
| Millas | Sin cambio | Sigue siendo un pedido propio, del 2026-12-16 |

**Por dónde sigue** — Explícito (decisión de Natalia, 2026-12-21)
- Primero el informe de transacciones sin recibo: es lo que Daniel propuso definir con Natalia, y muestra qué recibos faltan.
- Se respeta el orden del método: el modelo lo valida Daniel antes de construir. La lectura de extractos en PDF se construyó sin ese paso, y por eso queda en pausa.
- Una parte grande de ese informe ya la hace la automatización de Daniel. «Automatizar una parte» o «no automatizar» son resultados posibles. — Inferido

