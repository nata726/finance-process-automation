---
estado: borrador
fecha: 2026-12-21
vigencia: respaldo
---

# Amazon Bedrock AgentCore: cómo llevar el agente de Finanzas a AWS

**Estado:** borrador · **Fecha:** 2026-12-21 · **Ticket:** IFCORE-619 · **Para:** Fabián (Tecnología) · **Decide:** Fabián y Miki (P-03)

Este documento resume la guía oficial de AgentCore en lo que sirve al agente de Finanzas, que hoy corre en un Mac:

- el agente persistente;
- el ingreso a las cuentas de proveedores;
- la descarga de facturas;
- la agenda diaria.

No crea nada en AWS ni contiene claves, cuentas ni cifras.

**Fuente:** *Amazon Bedrock AgentCore – Developer Guide*, versión en PDF con novedades hasta diciembre de 2026. Cada dato cita su página como `[p. N]`. Las etiquetas significan:

- **Explícito:** lo dice la guía.
- **Inferido:** deducción a partir de la guía.
- **Por confirmar:** no aparece en la guía o hay que probarlo.

## 1. En una página

- AgentCore es la plataforma de AWS para desplegar y operar agentes sin administrar servidores. Funciona con cualquier marco, LangGraph incluido, y con cualquier modelo [p. 50]. — Explícito
- **Sirve para lo que necesitamos.** Runtime aloja el agente [p. 51] — Explícito. Browser le da un Chrome en la nube que se maneja con Playwright [p. 53] — Explícito. Las claves pueden ir en Secrets Manager con permiso solo para el agente [p. 1626]. — Explícito
- **El cambio de código es acotado.** El agente ya se conecta al navegador por CDP, que es la misma vía que usa AgentCore Browser [p. 2206]. — Inferido
- **Tres cosas hay que probar antes de decidir:**
  1. que el portal acepte la sesión guardada sin pedir código;
  2. que la descarga del PDF funcione en el navegador remoto;
  3. dónde vive el registro de facturas, porque el disco de cada sesión se borra.

  Ver la sección 7.
- **Lo que AgentCore no trae:** una agenda diaria propia. Se arma con EventBridge Scheduler (sección 3). — Inferido; la guía solo menciona EventBridge para otros usos [p. 217]

## 2. Los servicios de AgentCore y cuáles usamos

| Servicio | Qué hace | ¿Lo usamos? |
|---|---|---|
| **Runtime** | Aloja el código del agente, con sesiones aisladas y tareas largas [p. 51–52] | **Sí:** aquí corre el agente |
| **Browser** | Navegador en la nube, compatible con Playwright [p. 53] | **Sí:** reemplaza la ventana de Chrome del Mac |
| **Identity** | Identidad del agente; guarda tokens OAuth y claves de API [p. 53, 1601] | **En parte:** da la identidad del agente; las claves de los portales van mejor en Secrets Manager (sección 4) |
| **Observability** | Trazas, registros y métricas en CloudWatch [p. 54, 2338] | **Sí:** viene incluida con Runtime [p. 2336] |
| **Memory** | Memoria de corto y largo plazo [p. 52, 739] | **Por decidir:** el agente ya tiene su propia memoria |
| Harness | Bucle de agente definido solo por configuración [p. 51] | No: no admite un agente ya escrito en LangGraph [p. 218, 220] |
| Gateway | Convierte API y funciones en herramientas MCP [p. 52] | No por ahora; sí, cuando haya API del módulo de gastos |
| Code Interpreter | Ejecuta código en un entorno aislado [p. 53] | No |
| Payments | Pagos y cobros hechos por agentes [p. 54] | No |
| Evaluations y Optimization | Evalúan la calidad y hacen pruebas A/B [p. 55] | No por ahora |
| Policy | Reglas fijas sobre las herramientas que usa un agente [p. 56] | Más adelante, si el agente gana herramientas que escriben |
| Registry | Catálogo de agentes y herramientas [p. 56] | No |

Todo lo de esta tabla es Explícito en la guía; la columna «¿Lo usamos?» es la recomendación de este documento.

## 3. Cómo encaja el agente actual

| Hoy, en el Mac | En AWS | Qué cambia |
|---|---|---|
| Núcleo en LangGraph (`laboratorio/finanzas/cerebro/agente.py`) con `langgraph dev` | **Runtime.** El grafo se envuelve con `BedrockAgentCoreApp` y `@app.entrypoint` [p. 217, 448] | Un punto de entrada nuevo. El agente no se reescribe. — Explícito (hay un ejemplo de LangGraph [p. 448]) |
| Trabajo largo de facturas: el servicio responde enseguida y sigue en un hilo (`servicio/facturas.py`) | **Tareas asíncronas** de Runtime: `add_async_task` y `complete_async_task`; `/ping` responde «HealthyBusy» mientras trabaja [p. 596–600] | Se marca el inicio y el fin del trabajo. — Explícito |
| Ventana de Chrome propia por cuenta, con su perfil (`laboratorio/finanzas/cuentas/correr.py`, `connect_over_cdp`) | **Browser**: `browser_session()` y `generate_ws_headers()`, y Playwright se conecta con `connect_over_cdp(ws_url, headers)` [p. 2206, 2222] | Cambia la función que abre la ventana. El resto del agente de cuentas queda igual. — Inferido |
| Perfil guardado de Chrome que evita el código de verificación | **Perfiles de navegador**: guardan cookies y `localStorage`; se guardan a mano al final de cada corrida con `SaveBrowserSessionProfile` [p. 2250–2261] | Un perfil por cuenta de Adobe; caben hasta 100 por cuenta de AWS [p. 4532]. — Explícito; si el portal los acepta sin pedir código está **Por confirmar** |
| Clave en el Llavero (`acceso_guardado` en `laboratorio/finanzas/puntos/agente.py`) | **Secrets Manager**, leído por el rol del agente (sección 4) | Solo cambia la función que lee la clave. — Inferido |
| Agenda diaria del supervisor (`cerebro/supervisor.py`, `FACTURAS_AGENDA`) | **EventBridge Scheduler**, que llama a `InvokeAgentRuntime` todos los días | Runtime no tiene agenda propia: **No encontrado** en la guía. — Inferido |
| Registro de facturas en SQLite y PDF en una carpeta del Mac | Disco montado (EFS o S3 Files) o S3; los PDF siguen subiendo a Drive | El disco de cada sesión se borra al terminar [p. 521]. Para guardar algo entre sesiones hay que montar almacenamiento [p. 543–544]. — Explícito |
| Memoria del agente (lecciones aprobadas, conversaciones) | Se conserva la propia o se pasa a AgentCore Memory | Por decidir |
| El modelo, con su clave en el Llavero | El modelo actual servido por Amazon Bedrock, con permiso `bedrock:InvokeModel` en el rol [p. 303–306] | Sin clave de API que guardar. Sigue siendo un servicio externo: P-03. — Inferido |

```mermaid
flowchart LR
    subgraph gateway ["Entrada"]
        agendaDiaria["EventBridge Scheduler"]
    end
    subgraph service ["Agente de Finanzas"]
        runtimeAgente["Agente en AgentCore Runtime"]
        navegadorNube["AgentCore Browser"]
    end
    subgraph datastore ["Datos"]
        perfilesCuenta["Perfil de sesión por cuenta"]
        registroFacturas["Registro y PDF (EFS o S3)"]
    end
    subgraph external ["Externos"]
        secretos["Secrets Manager"]
        modeloBedrock["Modelo en Amazon Bedrock (falta P-03)"]
        portalProveedor["Portal del proveedor"]
        driveFacturas["Carpeta Facturas en Drive"]
    end
    agendaDiaria -->|"Invoca cada mañana"| runtimeAgente
    runtimeAgente -->|"Abre sesión y la maneja"| navegadorNube
    navegadorNube -->|"Carga y guarda la sesión"| perfilesCuenta
    runtimeAgente -->|"Anota y guarda el PDF"| registroFacturas
    runtimeAgente -.->|"Lee la clave al entrar"| secretos
    runtimeAgente -.->|"Razona y explica"| modeloBedrock
    navegadorNube -.->|"Entra y baja facturas"| portalProveedor
    runtimeAgente -.->|"Sube cada factura"| driveFacturas
```

## 4. Dónde van las claves

- **AgentCore Identity no tiene un tipo de credencial para usuario y clave de un sitio web.**
  - Sus tipos son: OAuth2 de proveedores conocidos, OAuth2 personalizado, clave de API y pagos [p. 1601, 1678–1681]. — Explícito
  - Un proveedor de «usuario y clave»: No encontrado.
- **La guía recomienda** «Use AWS Secrets Manager or AgentCore Identity credential providers for sensitive information» [p. 1626]. — Explícito
- **Recomendación:** un secreto en Secrets Manager por cuenta del portal (por ejemplo, `finanzas/adobe/teamadmin`), con usuario y clave, cifrado con KMS. — Inferido
  - Solo el rol del agente puede leerlo (`secretsmanager:GetSecretValue` sobre esos ARN), y lo lee en el momento de entrar.
  - Así funciona hoy con el Llavero ([credenciales.md](credenciales.md)).
- **Alternativa:** un proveedor de «clave de API» de Identity que apunte a ese mismo secreto (ARN más `jsonKey`), para usar el decorador `@requires_api_key` [p. 1646, 1680–1681, 1719]. — Explícito que existe; usarlo para usuario y clave es Inferido
- **Por qué el rol del agente debe tener lo mínimo:** cualquier código que corra dentro de la sesión puede leer las credenciales del rol [p. 701, 706]. — Explícito
- **El perfil de navegador contiene las cookies de la sesión iniciada:** es tan delicado como la clave y se restringe por IAM [p. 2261]. — Explícito
- **Registro de accesos:** la guía recomienda vigilar con CloudTrail [p. 1652, 709–710]. — Explícito. Que cada lectura de un secreto quede en CloudTrail es Inferido (es el comportamiento normal de Secrets Manager).

## 5. Seguridad y permisos

- **Aislamiento:** cada sesión del agente y del navegador corre en su propia microVM. Al terminar, la microVM se destruye y su memoria se borra [p. 222, 228, 2213]. — Explícito
- **Rol de ejecución del agente** [p. 303–307] — Explícito
  - Permisos: ECR, CloudWatch Logs, X-Ray, `GetWorkloadAccessToken*` y `bedrock:InvokeModel`.
  - Condiciones `aws:SourceAccount` y `aws:SourceArn` en la política de confianza.
- **Permisos del navegador** [p. 2209–2211, 2251] — Explícito
  - Sesiones: `StartBrowserSession`, `StopBrowserSession`, `ConnectBrowserAutomationStream` y `ConnectBrowserLiveViewStream`.
  - Perfiles: `CreateBrowserProfile` y `SaveBrowserSessionProfile`.
- **Quien dispara al agente** necesita `bedrock-agentcore:InvokeAgentRuntime` [p. 625]. En nuestro caso es la agenda. — Explícito
- **Buenas prácticas** [p. 701–710] — Explícito
  - acotar los permisos a ARN concretos;
  - revisar los roles que crea la CLI antes de producción;
  - validar lo que recibe el agente;
  - usar subredes privadas con NAT si se usa VPC;
  - activar CloudTrail.
- **Captcha:** la guía propone que una persona tome el control por la vista en vivo [p. 2313]. — Explícito. Las reglas del proyecto se mantienen: el agente se detiene, no elude el captcha y no reintenta una clave rechazada.

## 6. Ver lo que hace el agente

- **Vista en vivo:** en la consola, Browser, se abre la sesión y se elige «View live session». Permite tomar y soltar el control [p. 2200, 2204]. — Explícito
  - Una persona puede escribir ahí el código de verificación cuando el portal lo pida. — Inferido
  - `UpdateBrowserStream` pausa la automatización mientras una persona escribe datos sensibles [p. 2231]. — Explícito
- **Grabación de sesiones:** solo con un navegador propio, en un bucket S3 [p. 2234, 2239]. — Explícito
  - Guarda el DOM, la red y los formularios, así que capturaría la clave y los datos de las facturas. **No activarla**, o hacerlo solo en pruebas con datos ficticios. — Inferido
- **Trazas y costo:** Runtime se instrumenta solo [p. 2336]. Hay una vista de costo estimado por agente y por sesión, en vista previa [p. 2444–2450]. — Explícito

## 7. Límites y lo que hay que probar

| Tema | Qué dice la guía | Qué hacer |
|---|---|---|
| **El portal no pide código** | Los perfiles mantienen la sesión «sin volver a autenticarse», guardando el perfil al final de cada corrida [p. 2261]. Las IP de salida de AWS rotan; para portales que validan por IP recomienda un proxy con IP fija [p. 2261, 2273] | **Probar** con una cuenta de Adobe: entrar, guardar el perfil y repetir otro día |
| **Descarga del PDF** | Cómo llega una descarga al agente por CDP remoto: No encontrado. Se pueden montar S3 Files o EFS en el navegador [p. 2298–2310] | **Probar** `expect_download` en el navegador remoto. Si falla, bajar el PDF desde la página o usar el montaje |
| **Registro de facturas** | El disco de la sesión se borra [p. 521]. El almacenamiento de sesión está en vista previa y se borra al actualizar la versión o tras 14 días sin uso [p. 543, 551] | Usar EFS o S3 montado. SQLite sobre un disco de red tiene riesgos de bloqueo: evaluar S3 o una base administrada. — Inferido |
| **Duración** | Por defecto la sesión del navegador dura 15 minutos y puede llegar a 8 horas [p. 2195, 2212]. La del agente se cierra tras 15 minutos sin actividad (configurable) y dura como máximo 8 horas [p. 4513] | Con las 10 cuentas de Adobe sobra. Fijar la inactividad en unos 30 minutos para el lote [p. 537] |
| **Arquitectura** | Por defecto ARM64; x86_64 solo en la versión V2 y en algunas regiones [p. 230] | Si se usa Browser no importa, porque el navegador no corre dentro del agente. — Inferido |
| **Recursos por sesión** | El agente tiene 2 vCPU y 8 GB por defecto; el navegador, 1 vCPU y 4 GB, fijos [p. 4504, 4530] | Suficiente para este trabajo. — Inferido |
| **Región** | Hay una región en Sudamérica, São Paulo, con Runtime, Browser, Identity y Memory [p. 58–60] | La elige Tecnología |

## 8. Costo

- Se paga por uso, sin compromiso ni cuota mínima [p. 57]. — Explícito
- **Qué se mide** [p. 2427–2450, 4562] — Explícito
  - **Runtime:** CPU y memoria de la sesión. En la versión V2 solo cuenta el uso activo.
  - **Browser:** CPU y memoria de cada sesión.
  - **Memory:** escrituras y consultas.
  - **El modelo:** se cobra aparte, por tokens. Suele ser la parte mayor.
- Capa gratuita: No encontrado.
- Los montos están en la [página de precios de AgentCore](https://aws.amazon.com/bedrock/agentcore/pricing/) y en la de Secrets Manager. No se copian aquí.

## 9. La herramienta de línea de comandos

La guía en español que circula tradujo también los comandos, y así no funcionan. Los reales son estos [p. 61–71]:

| Comando | Qué hace | ¿Toca la cuenta de AWS? |
|---|---|---|
| `npm install -g @aws/agentcore` | Instala la CLI. Pide Node.js 20.12 o más reciente, Python 3.10 o más reciente, uv y credenciales de AWS | No |
| `agentcore create --name <Proyecto> --template <plantilla>` | Crea un proyecto. No hay plantilla de LangGraph: el agente propio se registra con `agentcore add runtime` [p. 63–66, 69] | No |
| `agentcore dev` / `agentcore dev --mode browser` | Corre el agente en el equipo, con el Agent Inspector [p. 67–68] | No |
| `agentcore build` | Valida el proyecto y arma los artefactos [p. 68] | No |
| `agentcore deploy` | **Crea recursos reales**: un stack de CloudFormation con CDK, el endpoint, roles IAM y registros. Tiene costo [p. 68, 74, 77, 2431] | **Sí** |
| `agentcore status` / `agentcore invoke` | Muestra el estado del despliegue y llama al agente desplegado [p. 68] | Lee y ejecuta |
| `agentcore logs runtime` / `agentcore traces runtime list` | Registros y trazas [p. 70–71] | Lee |
| `agentcore remove all --yes` y después `agentcore deploy --yes` | Borra todo lo desplegado [p. 71] | **Sí** |

Las claves que la CLI necesita quedan en `agentcore/.env.local`, que **no se versiona** [p. 65, 67, 1678–1679]. — Explícito

## 10. Para decidir con Tecnología

| Pregunta | Quién |
|---|---|
| ¿En qué cuenta y región de AWS va el agente, y quién crea los recursos y revisa los roles? | Fabián |
| ¿Se aprueba Runtime con Browser, o un servidor EC2 con el mismo código que hoy corre en el Mac? | Fabián |
| ¿Quién guarda y cambia las claves de las cuentas en Secrets Manager? | Fabián y el dueño de cada cuenta |
| ¿Puede el modelo procesar estos datos dentro de AWS? | Miki (P-03) |
| ¿Se autoriza entrar a las cuentas de Adobe con nombre de persona, y leer los buzones para el código de verificación? | Gerente y cada dueño (P-11) |
| ¿Dónde vive el registro de facturas: EFS, S3 o una base administrada? | Fabián |

## Fuentes

- *Amazon Bedrock AgentCore – Developer Guide* (PDF, con novedades hasta diciembre de 2026). Secciones revisadas:
  - visión general y regiones (p. 50–60);
  - primeros pasos y CLI (p. 61–78);
  - Runtime (p. 217–326, 447–454, 519–560, 596–653, 700–713);
  - Browser (p. 2195–2320);
  - Identity (p. 1598–1720);
  - Memory (p. 738–760);
  - observabilidad (p. 2333–2344, 2427–2450);
  - cuotas (p. 4503–4534);
  - novedades (p. 4561–4567).
- Documentación web: [qué es AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) y [primeros pasos con la CLI](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-get-started-cli.html).
- Relacionado: [credenciales.md](credenciales.md) y [orquestacion.md](orquestacion.md).
