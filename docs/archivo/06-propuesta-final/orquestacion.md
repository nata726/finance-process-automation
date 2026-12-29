---
estado: borrador
fecha: 2026-12-18
vigencia: respaldo
---

# Orquestación de la automatización de Finanzas

**Estado:** borrador · **Fecha:** 2026-12-18 · **Ticket:** IFCORE-619 · **Valida:** Fabián (técnica) y Daniel (proceso)

Cómo se coordinan las piezas, de punta a punta. La propuesta completa está en el [README de esta carpeta](README.md), y el código en [`laboratorio/finanzas/`](../../../laboratorio/finanzas/README.md#estructura). Cada afirmación lleva su etiqueta: **Explícito** si sale del código o de una prueba, **Propuesto** si es diseño sin construir.

## 1. Las piezas y su papel

| Pieza | Papel | Dónde | Etiqueta |
|---|---|---|---|
| **Núcleo: agente persistente** | Orquesta, vigila, explica, responde al Project Manager y aprende con aprobación. Nunca calcula cifras ni aprueba | [`cerebro/`](../../../laboratorio/finanzas/cerebro/README.md) | Explícito |
| **n8n** | Entrada: lee el correo y la carpeta, dispara por horario, reparte por ruta y envía los correos | [`servicio/n8n/`](../../../laboratorio/finanzas/servicio/n8n) | Explícito |
| **Servicio de Finanzas** | Manos con reglas fijas: copia de Excel, aprobación, cancelaciones, millas y eventos | [`servicio/`](../../../laboratorio/finanzas/servicio/README.md) | Explícito |
| **Agente de login de millas** | Entra a LifeMiles con el acceso del Llavero, lee 12 meses, normaliza y compara | [`puntos/`](../../../laboratorio/finanzas/puntos/README.md) | Explícito |
| **Project Manager** | Aprueba copias y lecciones; pregunta al núcleo | Correo y chat | Explícito |

## 2. Arquitectura

![Orquestación de la automatización de Finanzas](orquestacion.svg)

El mismo diagrama, editable, está en [`orquestacion.excalidraw`](orquestacion.excalidraw): se abre en Obsidian con el complemento Excalidraw, o en excalidraw.com con «Abrir». Debajo, la versión en Mermaid.

```mermaid
flowchart LR
    subgraph client ["Project Manager"]
        correoPm["Correo: aprobar y avisos"]
        chatPm["Chat con el registro"]
    end
    subgraph gateway ["Entradas"]
        n8nFlujos["n8n: correo, carpeta, horario"]
        servidorGrafo["Servidor de LangGraph"]
    end
    subgraph service ["Núcleo y manos"]
        nucleo["Núcleo: agente persistente"]
        servicioFinanzas["Servicio con reglas fijas"]
        agenteLogin["Agente de login de millas"]
    end
    subgraph datastore ["Datos en el equipo"]
        memoriaNucleo["Conversaciones y lecciones"]
        trabajosEventos["Trabajos y eventos"]
        memoriaMillas["Memoria de millas"]
        copiaExcel["Copia de Excel"]
        llaveroMac["Llavero de macOS: contraseña genérica"]
    end
    subgraph external ["Externo"]
        modeloLenguaje["Modelo de lenguaje"]
        driveResultados["Drive, carpeta Resultados"]
        erpMcp["ERP por MCP (falta P-05)"]
    end
    correoPm <-->|"Aprueba y recibe resultados"| n8nFlujos
    chatPm <-->|"Pregunta y ve cada paso"| servidorGrafo
    n8nFlujos -->|"Pide trabajos y cuenta errores"| servicioFinanzas
    servidorGrafo -->|"Abre la conversación"| nucleo
    nucleo <-->|"Vigila, consulta y explica"| servicioFinanzas
    servicioFinanzas -->|"Encarga la revisión"| agenteLogin
    nucleo -->|"Recuerda y propone"| memoriaNucleo
    servicioFinanzas -->|"Guarda cada trabajo"| trabajosEventos
    servicioFinanzas -->|"Escribe lo aprobado"| copiaExcel
    agenteLogin -->|"Guarda sin duplicados"| memoriaMillas
    agenteLogin -->|"Lee el acceso al entrar"| llaveroMac
    nucleo -.->|"Piensa sin calcular cifras"| modeloLenguaje
    servicioFinanzas -.->|"Sube archivos"| driveResultados
    servicioFinanzas -.->|"Lee gastos"| erpMcp
```

## 3. Una ejecución de punta a punta: un extracto que llega por correo

Explícito (workflow «Finanzas · Flujo principal», `servicio/app.py`).

```mermaid
sequenceDiagram
    participant Correo
    participant n8n
    participant Servicio
    participant Drive
    participant ProjectManager
    participant Nucleo
    Correo->>n8n: Llega el extracto con la etiqueta
    n8n->>n8n: Filtra remitente y lo ya visto
    n8n->>Servicio: POST trabajos con el CSV o el PDF
    Servicio->>Servicio: Si es PDF, lee y controla los saldos
    Servicio->>Servicio: Aplica reglas y escribe la copia
    Servicio-->>n8n: esperando_aprobacion
    n8n->>Servicio: Baja la copia
    n8n->>Drive: Sube la copia a Resultados
    n8n->>ProjectManager: Correo para aprobar
    ProjectManager->>n8n: Aprueba o rechaza
    n8n->>Servicio: POST decision con la huella
    Servicio-->>n8n: aprobado o rechazado
    n8n->>ProjectManager: Avisa el resultado
    Nucleo->>Servicio: Consulta el trabajo cuando le preguntan
```

## 4. Millas: el trabajo largo, con espera y explicación

Explícito (`servicio/millas.py`, `servicio/explicar.py`; prueba real del 2026-12-18 por el túnel).

```mermaid
sequenceDiagram
    participant n8n
    participant Servicio
    participant AgenteLogin
    participant Llavero
    participant LifeMiles
    participant Persona
    participant Nucleo
    n8n->>Servicio: POST trabajos millas con aviso_url
    Servicio-->>n8n: en_proceso y el trabajo
    Servicio->>AgenteLogin: Abre la revisión
    AgenteLogin->>Llavero: Lee la contraseña genérica
    AgenteLogin->>LifeMiles: Entra con usuario y clave
    Servicio->>n8n: Aviso si LifeMiles pide un código
    n8n->>Persona: Correo con el botón Listo
    Persona->>LifeMiles: Escribe el código en Chrome
    Persona->>n8n: Pulsa Listo
    n8n->>Servicio: POST sesion-lista
    AgenteLogin->>LifeMiles: Lee los doce meses
    AgenteLogin->>Servicio: Movimientos normalizados y comparados
    Servicio->>n8n: Aviso completado con cada vuelo
    n8n->>Servicio: POST agente explicar
    Servicio->>Nucleo: Hilo del día y pedido
    Nucleo-->>Servicio: Explicación y lección propuesta
    Servicio-->>n8n: La explicación
    n8n->>Persona: Correo con explicación y vuelos
```

Si el núcleo no responde en 85 segundos, el correo sale igual, sin explicación. El túnel temporal corta a los 100 segundos. — Explícito

## 5. Vigilancia: algo falla y el Project Manager pregunta

Explícito (`servicio/eventos.py`, `cerebro/herramientas.py`, prueba del 2026-12-18). El aviso desde el workflow de errores depende de que esté aplicado en n8n. — Por confirmar

```mermaid
sequenceDiagram
    participant n8n
    participant FlujoErrores
    participant Servicio
    participant ProjectManager
    participant Chat
    participant Nucleo
    n8n->>FlujoErrores: Una ejecución falla
    FlujoErrores->>ProjectManager: Correo con el error
    FlujoErrores->>Servicio: POST eventos
    ProjectManager->>Chat: Pregunta qué pasó hoy
    Chat->>Nucleo: Abre la conversación
    Nucleo->>Servicio: revisar_salud
    Servicio-->>Nucleo: Alertas y trabajos colgados
    Nucleo->>Servicio: ver_eventos y ver_trabajo
    Nucleo-->>Chat: Causa probable y qué hacer
    Chat-->>ProjectManager: Respuesta con cada paso y su hora
    Nucleo->>Nucleo: Propone una lección
```

## 6. Estados de un trabajo

**Extracto (movimientos).** — Explícito (`servicio/agente.py`)

```mermaid
stateDiagram-v2
    [*] --> procesando
    procesando --> esperando_aprobacion: copia escrita
    procesando --> detenido: archivo no válido
    esperando_aprobacion --> aprobado: el Project Manager aprueba
    esperando_aprobacion --> rechazado: el Project Manager rechaza
    esperando_aprobacion --> copia_cambio: la copia cambió antes de decidir
    aprobado --> [*]
    rechazado --> [*]
    copia_cambio --> [*]
    detenido --> [*]
```

**Millas.** — Explícito (`servicio/millas.py`)

```mermaid
stateDiagram-v2
    [*] --> en_proceso
    en_proceso --> esperando_inicio_sesion: el sitio pide un código
    esperando_inicio_sesion --> en_proceso: la persona pulsa Listo
    esperando_inicio_sesion --> sin_sesion: tres intentos sin sesión
    en_proceso --> completado: vuelos comparados
    en_proceso --> bloqueado: captcha o rechazo
    en_proceso --> detenido: falla técnica
    completado --> [*]
    bloqueado --> [*]
    detenido --> [*]
    sin_sesion --> [*]
```

Una sola revisión de millas a la vez: un segundo pedido recibe `espera_turno`. — Explícito

## 7. Contratos entre piezas

| De → a | Llamada | Autenticación | Si falla |
|---|---|---|---|
| n8n → servicio | `POST /trabajos`, `GET /trabajos/{id}/copia`, `POST /trabajos/{id}/decision`, `POST /trabajos/{id}/sesion-lista` | `Authorization: Bearer` (credencial de n8n) | n8n no marca la entrada como vista y la reintenta en la siguiente vuelta |
| Servicio → n8n | `POST` a la `aviso_url` (`$execution.resumeUrl`) | Solo a los sitios de `AGENTE_AVISOS` | La espera de n8n vence a las 2 horas |
| n8n → servicio → núcleo | `POST /agente/explicar` → `POST /threads` y `POST /threads/{id}/runs/wait` | Bearer hacia el servicio; el núcleo solo escucha en el equipo | El correo sale sin explicación |
| Workflow Errores → servicio | `POST /eventos` | Bearer | El correo de error sale igual |
| Núcleo → servicio | `GET /salud`, `/estado`, `/trabajos`, `/trabajos/{id}`, `/eventos`; `POST /trabajos` (millas, con permiso) | Bearer, desde el mismo equipo | El núcleo responde que el servicio no contesta |
| Chat, panel o terminal → núcleo | API del servidor de LangGraph | Local; en el servidor, con inicio de sesión | — |

**Credenciales:** el acceso de LifeMiles es una contraseña genérica (`kSecClassGenericPassword`) del Llavero de macOS, guardada con `security add-generic-password` y leída por el agente de login solo al entrar. Nunca pasa por el modelo, por n8n ni por Git. Opciones para el servidor (1Password, passkeys) en [credenciales](credenciales.md). — Explícito

## 8. Quién decide qué

| Decisión | Quién | Cómo |
|---|---|---|
| Registrar una copia | Project Manager | Botón del correo de aprobación |
| Entrar a una cuenta | La persona | Permiso en el chat (`revisar_millas`) y código si el sitio lo pide |
| Usar una lección | Natalia o el Project Manager | Aprobarla en el panel |
| Datos reales de Finanzas en el modelo | Miki | P-03 |
| Servidor, Slack y ERP | Fabián | P-05, P-32 |

## 9. En el servidor

Hoy todo corre en un equipo, y n8n en la nube llega por un túnel temporal. — Explícito

La arquitectura objetivo, con n8n propio, el núcleo con Postgres, un latido cada 15 minutos y Slack como canal oficial, está en [En el servidor (propuesta)](README.md#en-el-servidor-propuesta). — Propuesto

## 10. El núcleo como orquestador, con un supervisor que no depende de n8n

**Vista en una página:** [`orquestador.svg`](orquestador.svg). La versión editable es [`orquestador.excalidraw`](orquestador.excalidraw), y se vuelve a armar con `python3 armar_orquestador.py --copiar`. Tiene cuatro paneles: cómo funciona el orquestador, cada proceso por familia, el Llavero con sus políticas y lo que falta para hacerlo real. — Explícito

El núcleo decide, ordena, supervisa y verifica; n8n es su herramienta para leer el correo y enviar avisos. — Explícito (código del 2026-12-18; decisión de Natalia)

```mermaid
flowchart LR
    subgraph client ["Project Manager"]
        chatPm["Chat con el registro"]
        correoPm["Correo: aprobar y avisos"]
    end
    subgraph gateway ["Entradas"]
        ordenesN8n["n8n: órdenes del agente"]
        flujoN8n["n8n: lee correo y avisa"]
    end
    subgraph service ["Núcleo y manos"]
        nucleo["Núcleo: orquesta y verifica"]
        supervisorCiclo["Supervisor cada 15 minutos"]
        servicioFinanzas["Servicio con reglas fijas"]
    end
    subgraph datastore ["Datos en el equipo"]
        actividadN8n["Entradas, avisos y ejecuciones"]
        memoriaOperativa["Ciclos del supervisor"]
        comprobantesPago["Comprobantes de pago"]
    end
    subgraph external ["Externo"]
        gmailEtiqueta["Gmail: ids de la etiqueta"]
        erpMcp["ERP por MCP (falta P-05)"]
    end
    chatPm <-->|"Pregunta cómo va todo"| nucleo
    correoPm <-->|"Aprueba y recibe avisos"| flujoN8n
    nucleo -->|"Ordena leer o avisar"| ordenesN8n
    ordenesN8n -->|"Dispara el flujo"| flujoN8n
    flujoN8n -->|"Entrega y cuenta cada paso"| servicioFinanzas
    servicioFinanzas -->|"Guarda la actividad"| actividadN8n
    servicioFinanzas -->|"Guarda y compara"| comprobantesPago
    supervisorCiclo -->|"Revisa y recupera"| servicioFinanzas
    supervisorCiclo -->|"Registra cada ciclo"| memoriaOperativa
    supervisorCiclo -->|"Pasa lo que no resuelve"| nucleo
    nucleo -->|"Lee el informe"| memoriaOperativa
    supervisorCiclo -.->|"Compara ids, sin abrir"| gmailEtiqueta
    servicioFinanzas -.->|"Lee gastos e ingresos"| erpMcp
```

**El ciclo del supervisor** (`cerebro/supervisor.py`), cada 15 minutos, sin modelo y sin depender de n8n:

```mermaid
flowchart TD
    inicio["Ciclo cada 15 minutos"] --> salud["Servicio y túnel responden"]
    salud --> correos["Correos de la etiqueta frente a procesados"]
    correos --> avisos["Avisos fallidos y errores de n8n"]
    avisos --> trabajos["Trabajos colgados"]
    trabajos --> todoBien{"¿Todo correcto?"}
    todoBien -->|"Sí"| registrar["Registrar el ciclo"]
    todoBien -->|"No"| seguro{"¿Recuperación segura?"}
    seguro -->|"Sí, con límite"| recuperar["Ordenar a n8n leer o reenviar"]
    recuperar --> registrar
    seguro -->|"No"| analizar["El núcleo analiza la causa"]
    analizar --> avisar["Avisar una vez por día"]
    avisar --> registrar
```

| Problema | Recupera solo | Límite | Si no se resuelve |
|---|---|---|---|
| Correo de la etiqueta sin procesar (más de 30 minutos) | Ordena a n8n leer el correo; no duplica (entradas-vistas y huella) | Una vez por hora | A las 2 horas avisa a la persona |
| Aviso que n8n no pudo enviar, con su trabajo | Lo reenvía | Una vez por aviso | — |
| Aviso fallido sin trabajo, error de n8n, trabajo colgado, túnel o servicio caídos | No | — | El núcleo analiza y se avisa por correo; si n8n no responde, con una notificación del Mac |
| Ingreso a LifeMiles, aprobación de copias, cualquier registro de dinero | **Nunca** | — | Siempre una persona |

**Lo que no se puede hoy y cómo se cubre:**
- **La API pública de n8n no está en el plan de prueba de n8n Cloud,** así que el núcleo no puede consultar las ejecuciones directamente. Por eso n8n le cuenta cada paso al servicio (`POST /eventos`): entrada, aviso, ejecución y error. Con un plan pago o n8n propio se agrega la API como evidencia extra. — Explícito ([n8n API](https://docs.n8n.io/api/))
- **Gmail:** el supervisor compara solo los ids de la etiqueta autorizada, en solo lectura y sin abrir los correos. Necesita que Natalia guarde el permiso con `uv run python supervisor.py autorizar-gmail CREDENCIAL.json`. Mientras tanto, informa «sin conectar». — Explícito
- **macOS no deja que una tarea programada (launchd) lea la carpeta Documentos** sin «Acceso total al disco». Por eso hoy el supervisor corre con `supervisor.py vigilar` desde la terminal. En el servidor de Tecnología irá en cron o systemd. — Explícito

## 11. Comprobantes de pago y lo que ya hay en el ERP

**Qué hay en el ERP** — Explícito (P-04, P-05; Slack con Fabián, 2026-12-14):
- el ERP tiene los flujos de gastos, ingresos e inventario, y un MCP para conectar un agente;
- la cuenta corriente y las tarjetas de Inflight LLC ya llegan por Plaid al módulo de gastos;
- los movimientos y reportes que Daniel lleva en Excel no están en el ERP;
- falta el acceso de Natalia: un usuario de solo lectura y el MCP (P-05), y la versión del protocolo (P-20).

**Cómo se usa** (`servicio/comprobantes.py`):
1. n8n detecta los correos de comprobantes de los remitentes configurados (Uber, Lyft, pagos y cobros).
2. El servicio extrae el proveedor, si es pago o cobro, la fecha, el importe y la referencia.
3. Lo compara con los gastos o ingresos del ERP por MCP de solo lectura.
4. Cada comprobante queda en uno de estos estados: `en_erp`, `falta_en_erp`, `por_revisar` o `sin_erp`.
5. El núcleo los ve sin importes (`ver_comprobantes`).

Hoy se prueba con correos simulados y un ERP ficticio. Pasar al ERP real es cambiar la conexión MCP cuando Tecnología dé el acceso. — Explícito

**Correos reales:** leer los comprobantes reales de un buzón requiere dos autorizaciones:
- la de la persona dueña del buzón (P-11);
- la de Miki para que pasen por n8n en la nube (P-03).

— Por confirmar

## 12. Extractos en PDF: el código lee y el control de saldos decide

Sale de una plantilla pública de n8n que lleva extractos en PDF a una hoja de cálculo con un modelo. Se tomaron su control de saldos y su lector de números. Se cambió quién hace cada parte: n8n solo trae el PDF, y leerlo y controlarlo le toca al servicio. — Explícito (`procesos/control_saldos.py`, `procesos/pdf_extracto.py`, `servicio/extractos_pdf.py`; decisión de Natalia, 2026-12-18)

```mermaid
flowchart LR
    pdfEntrada["PDF por correo o carpeta"] -->|"n8n lo envía"| bancoConocido{"¿Banco con reglas fijas?"}
    bancoConocido -->|"Sí"| lectorFijo["Lector fijo del banco"]
    bancoConocido -->|"No"| nucleoModelo["Núcleo lee con el modelo (falta P-03)"]
    lectorFijo -->|"Entrega los movimientos"| controlSaldos{"¿Cuadran los saldos?"}
    nucleoModelo -->|"Transcribe con permiso"| controlSaldos
    controlSaldos -->|"Sí"| copiaAprobacion["Copia de Excel y aprobación"]
    controlSaldos -->|"No"| pendienteMotivo["Pendiente con la fila y el motivo"]
```

| De la plantilla | En la propuesta |
|---|---|
| Un modelo gratuito lee todo el PDF | Primero lee el código, con reglas fijas por banco. El modelo de pago de la empresa entra solo si el banco no tiene reglas, y con permiso. En el plan gratuito, el proveedor usa lo enviado para mejorar sus productos y pide no enviar información confidencial. — Explícito ([términos de la API](https://ai.google.dev/gemini-api/terms)) |
| Control de saldos fila por fila y del total, y prueba del orden inverso | Igual, en Python y con pruebas. Un error en una fila no arrastra a las siguientes |
| Lector de números en varios formatos | Igual |
| Columna Control: OK, DIFERENCIA, SIN SALDO o ERROR | Igual por fila. El extracto solo avanza si queda en OK |
| Texto partido en trozos que repiten unas líneas | Igual, solo para el modelo. Al unir los trozos se quita lo repetido en el borde |
| Destino: una hoja de cálculo en la nube | SQLite y la copia de Excel, con la aprobación del Project Manager |
| Aviso por correo | El aviso de n8n con el estado y el motivo, sin importes |

**Qué falta** — Por confirmar:
- las reglas de cada banco real, con un PDF real mirado fuera del repositorio; antes, saber si hace falta el extracto del banco en archivo o basta lo que llega por Plaid (P-33);
- leer PDF escaneados, que necesitan reconocer el texto (OCR);
- otras monedas además del dólar en la copia;
- con datos reales, que el modelo lea un extracto requiere la autorización del Gerente (P-03). Hasta entonces, la herramienta queda apagada fuera del entorno de prueba.
