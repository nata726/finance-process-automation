# Núcleo: aquí se llama al agente

**Estado:** borrador · **Fecha:** 2026-12-18 · **Ticket:** IFCORE-619

**La entrada es [`agente.py`](agente.py):** la función `construir()` arma el agente y la variable `graph` es la que carga el servidor de LangGraph, según [`langgraph.json`](langgraph.json). El mapa completo está en [`agente/`](../README.md).

El agente persistente:
- **orquesta** el trabajo, con n8n como herramienta: le ordena leer el correo o avisar, y verifica que lo haya hecho;
- vigila que las ejecuciones salgan bien;
- explica los resultados;
- responde al Project Manager;
- aprende con aprobación.

Las demás piezas son sus entradas y sus manos:
- **n8n** trae el trabajo: correo, carpeta y horario.
- **El [servicio de Finanzas](../servicio/README.md)** lo hace con reglas fijas.
- **[`integraciones/puntos/`](../integraciones/puntos/README.md)** entra a LifeMiles.

El núcleo **nunca calcula ni escribe cifras, nunca aprueba y nunca cambia reglas.**

## Cómo encaja

```mermaid
flowchart LR
    subgraph client ["Project Manager"]
        chatPm["Chat, panel o terminal"]
    end
    subgraph gateway ["Entradas"]
        n8nFlujos["n8n: correo, carpeta, horario"]
        servidorGrafo["Servidor de LangGraph"]
    end
    subgraph service ["Núcleo y manos"]
        nucleo["Núcleo: agente persistente"]
        subagenteMillas["Subagente de millas"]
        servicioFinanzas["Servicio con reglas fijas"]
    end
    subgraph datastore ["Memoria"]
        memoriaNucleo["Conversaciones y lecciones"]
        mapaProceso["Mapa del proceso"]
    end
    subgraph external ["Externo"]
        modeloLenguaje["Modelo de lenguaje"]
    end
    chatPm <-->|"Pregunta y ve el registro"| servidorGrafo
    n8nFlujos -->|"Pide trabajos y avisa errores"| servicioFinanzas
    servidorGrafo -->|"Abre la conversación"| nucleo
    nucleo -->|"Delega millas"| subagenteMillas
    subagenteMillas -->|"Lanza y espera"| servicioFinanzas
    nucleo <-->|"Vigila, consulta y explica"| servicioFinanzas
    nucleo -->|"Guarda y propone lecciones"| memoriaNucleo
    nucleo -->|"Lee siempre"| mapaProceso
    nucleo -.->|"Piensa sin calcular cifras"| modeloLenguaje
```

El circuito completo con n8n está en [Cómo se sostiene la lógica](../../docs/archivo/06-propuesta-final/README.md#cómo-se-sostiene-la-lógica). Cuando un trabajo de millas termina, el servicio le pide al núcleo que lo explique (`POST /agente/explicar`), y n8n manda esa explicación en el correo.

## Módulos

| Archivo | Responsabilidad |
|---|---|
| `agente.py` | Arma el agente con el harness de agente profundo (deepagents sobre LangGraph): instrucciones, herramientas, subagente `millas`, plan (`write_todos`), memoria `/memories/`, permisos y pausas antes de decidir o publicar. Con cada mensaje de la persona le da la bitácora: lo pendiente y las últimas novedades. Va pegada a ese mensaje y nunca cambia lo anterior, porque el modelo rechaza una conversación modificada. Exporta `graph` para el servidor |
| `../herramientas/` | Las herramientas, un archivo por tema: `reportes`, `cuentas`, `cruces`, `gastos`, `millas`, `quickbooks`, `extractos`, `n8n` y `vigilancia`. Todas salen por `conexion.py`, que llama al servicio y da las órdenes a n8n. Sin lógica de negocio |
| `supervisor.py` | El supervisor: cada 15 minutos, sin n8n y sin modelo, revisa servicio, túnel, correos de la etiqueta frente a los procesados, avisos, errores y trabajos colgados. Recupera solo lo seguro, con límites, y avisa una vez por problema. Guarda cada ciclo (memoria operativa). `vigilar` lo repite |
| `supervisar.sh` e `instalar-supervisor.sh` | Un ciclo y su instalación como tarea del Mac (launchd). Ver la nota sobre la carpeta Documentos |
| `permisos.py` | Qué corre directo cuando lo pide una persona y qué espera un sí |
| `traza.py` | La traza de cada sesión: un `.md` y un `.jsonl` con lo pedido, cada paso, los permisos y lo que quedó pendiente. La escribe el código, no el modelo |
| `exportar.py` | CSV y Excel normalizados desde la memoria de millas, de forma determinista, sin pasar por el modelo. Abre Finder y sube a Drive por n8n |
| `../instrucciones/agente.md` | Cómo trabaja el agente y lo que nunca hace |
| `../instrucciones/proceso.md` | El mapa del proceso: workflows de n8n, franjas y estados de cada trabajo. Se carga siempre junto a las instrucciones |
| `panel.py` y `panel.html` | Panel local en el puerto 8791: conversaciones, plan, pasos, permisos y lecciones. `/salud` dice si el servidor del agente contesta |
| `conversar.py` | La misma conversación desde la terminal |
| `habilidades.py` | Los borradores de habilidades que propone el agente: los muestra, dice qué les falta y los copia para revisarlos. No activa ninguno. Se usa con `make habilidades` |
| `configuracion/` | `practica/` (puerto 2025, datos inventados) y `real/` (puerto 2024, cuentas reales). Cada una tiene su `langgraph.json` y su archivo de variables, que no se versiona |
| `../modelos/` | Qué modelo se usa, el de transcribir extractos y de dónde sale la clave |
| `raiz.py` | Deja a la mano las carpetas de `agente/` y lee las instrucciones |
| `../pruebas/nucleo/` | Pruebas con un modelo falso que sigue un guion. No llaman a ningún modelo ni a ninguna cuenta |

## Herramientas y su contrato

Todas llaman al servicio en `SERVICIO_URL` con `Authorization: Bearer <AGENTE_CLAVE>` y devuelven JSON en texto.

| Herramienta | Llama a | Devuelve | Permiso |
|---|---|---|---|
| `informe_operativo` | Memoria del supervisor y `GET /eventos` | «¿Cómo va todo hoy?»: último ciclo, correos, entradas, avisos enviados o fallidos, ejecuciones, errores y lo que se recuperó | No |
| `revisar_salud` | Un ciclo del supervisor, solo mirando | `estado`, `hallazgos[]`, `correos`, `chrome` | No |
| `verificar_correos` | Gmail (ids de la etiqueta, solo lectura) y `GET /eventos?tipo=entrada` | En la etiqueta, procesados y pendientes; o «sin_conectar» | No |
| `ver_actividad_n8n` | `GET /eventos?tipo=&desde=` | Entradas, avisos, ejecuciones y errores que contó n8n | No |
| `ordenar_a_n8n` | Webhook `N8N_ORDENES_URL` | `leer_correo`, `notificar` o `reenviar` | **Sí**, pausa |
| `ver_comprobantes` | `GET /comprobantes?estado=` | Comprobantes de pago o cobro y si están en el ERP, **sin importes** | No |
| `ver_eventos` | `GET /eventos?desde=` | Igual que `ver_actividad_n8n`; se mantiene por compatibilidad | No |
| `ver_reportes` | `procesos/catalogo.json` y `GET /fuentes` | Cómo va cada reporte: si tiene datos, qué falta y quién lo resuelve | No |
| `ver_quickbooks` | `GET /quickbooks` | Lo que lee la API de QuickBooks en la compañía de prueba, **sin importes**. No es el reporte de los lunes | No |
| `ver_pedidos_amazon` | `GET /pedidos` y `POST /pedidos/exportar` | Pedidos de Amazon ya bajados, con qué cargo se unen y cuántas filas de inventario proponen, **sin importes**. El Excel queda en el equipo | No |
| `estado_finanzas` | `GET /estado` | Comprobaciones de la copia y trabajos | No |
| `listar_trabajos` | `GET /trabajos?estado=` | `trabajos[]` (movimientos), `millas[]` y `extractos_pdf[]` | No |
| `ver_trabajo` | `GET /trabajos/{id}` | Un trabajo; los de millas empiezan con `m-` y los extractos en PDF, con `p-` | No |
| `leer_extracto_con_modelo` | `GET /trabajos/{p-id}/texto`, el modelo y `POST /trabajos/{p-id}/movimientos` | Un PDF de un banco sin reglas fijas: el modelo transcribe trozo por trozo, con salida estructurada, y el servicio aplica el control de saldos. Devuelve el estado del control y su motivo, **sin importes**. Apagada salvo `MODELO_LEE_EXTRACTOS=1` (P-03) | **Sí**, pausa |
| `revisar_millas` | `POST /trabajos` (`ruta=millas`) y espera | Resultado vuelo por vuelo, o qué falta: por ejemplo, el código | Directo si lo pide una persona |
| `avisar_sesion_lista` | `POST /trabajos/{id}/sesion-lista` | Lo mismo, después del código | Lo da la persona |
| `movimientos_millas` | Memoria de millas (SQLite, solo lectura) | Movimientos para dar contexto | No |
| `subir_millas_a_drive` | Memoria de millas, servicio y n8n | La carpeta y el enlace de cada archivo | Directo si lo pide una persona |
| `exportar_millas` | Memoria de millas y servicio | Rutas del CSV y el Excel, y el enlace de Drive | No: escribe en una carpeta del equipo |
| `revisar_aadvantage` | `POST /trabajos` con el archivo que copió la persona | Resultado por vuelo; el texto crudo no vuelve al modelo | No |

## Memoria y persistencia

| Memoria | Qué guarda | Dónde | Quién escribe |
|---|---|---|---|
| Conversaciones | Cada hilo con sus pasos. Las vueltas de n8n quedan como «n8n · ruta · fecha» | Servidor de LangGraph. Hoy, `langgraph dev` en `.langgraph_api/`, que no se versiona | El servidor |
| Sesiones | Una hoja por conversación, con todo lo que hizo el agente | `SESIONES_AGENTE`: la práctica y lo real van a carpetas distintas. No se versiona | `traza.py`, sola |
| Lecciones | `/memories/propuestas/` (propone el agente) y `/memories/aprobadas/lecciones.md` (lo que se usa) | Store del servidor de LangGraph | Propone el agente, aprueba una persona. El agente no puede escribir en `aprobadas/` |
| Borradores de habilidades | `/memories/habilidades/`. No están en uso | Store del servidor de LangGraph | El agente. Una persona los pasa a `instrucciones/skills/` |
| Mapa del proceso | `instrucciones/proceso.md` | El repositorio | Una persona, con revisión |
| Millas | Movimientos sin duplicados | SQLite del equipo, `MEMORIA_MILLAS` | El agente de login |
| Memoria operativa | Cada ciclo del supervisor: hallazgos, recuperaciones, avisos y correos | `SUPERVISION_DB` (SQLite, no se versiona) | El supervisor |

## Controles

- **Permiso:** lo que una persona pide sobre las cuentas corre directo; decidir, publicar o mandar algo espera su sí. Lo que pide el supervisor, n8n u otro programa siempre espera. La regla está en `permisos.py`.
- **Cifras:** salen de las herramientas tal cual. Los archivos los escribe `exportar.py` sin pasar por el modelo. Que el modelo no pegue tablas es una instrucción, no un bloqueo.
- **Lecciones:** solo se usan las aprobadas.
- **AAdvantage:** nunca abre el sitio de American, porque sus condiciones exigen un permiso escrito. La persona entra, copia su actividad y corre `../integraciones/puntos/aadvantage_paso_a_paso.sh`.
- **Secretos:**
  - la clave del modelo está en el Llavero del Mac (`finanzas-modelo`);
  - la clave del servicio está en `servicio/.env`;
  - ninguna se versiona.
- **Datos reales de Finanzas:** solo con la autorización de la Gerencia (P-03).

## Encenderlo

1. **`.env`:** se copia de `.env.example` y se completa. No se versiona.
2. **La clave del modelo, en el Llavero:** `security add-generic-password -U -s finanzas-modelo -a agente -w`. Con `-w` al final, la clave se pide sin que se vea.
3. **El servicio de Finanzas** tiene que estar encendido (8780).
4. **`./encender.sh`:** levanta el servidor de LangGraph (127.0.0.1:2024) y el panel (http://127.0.0.1:8791).
5. **Desde la terminal:** `make conversar`, en `agente/`.

## Pruebas y calidad

```bash
uv run pytest          # modelo falso; sin red, sin cuentas
uvx ruff check .       # estilo y errores comunes
```

Las pruebas comprueban que:
- las herramientas funcionan contra un servicio falso;
- el agente tiene su plan, vigila (`revisar_salud`, `ver_eventos`) y conoce el proceso;
- no escribe en lo aprobado y lee las lecciones aprobadas;
- exporta las mismas cifras de la memoria;
- el texto copiado de AAdvantage no vuelve al modelo;
- el panel responde a `/salud`.

## Supervisión

```bash
make ciclo                                                      # desde agente/: un ciclo en seco
uv run python supervisor.py ciclo --en-seco --env configuracion/practica/.env.prueba   # lo mismo, a mano
uv run python supervisor.py ciclo --env configuracion/practica/.env.prueba     # un ciclo ahora, de verdad
uv run python supervisor.py vigilar --env configuracion/practica/.env.prueba   # cada 15 minutos
uv run python supervisor.py informe --env configuracion/practica/.env.prueba   # lo del día
uv run python supervisor.py autorizar-gmail CREDENCIAL.json    # permiso de solo lectura de Gmail, al Llavero
```

**En seco** el ciclo solo consulta el servicio local y devuelve en `haria` lo que un ciclo de verdad habría hecho: no ordena nada a n8n, no pide descargas ni lotes, no avisa, no consulta Gmail ni el túnel, no usa el modelo y no deja registro. Es la forma de probar la supervisión.

El archivo `configuracion/practica/.env.prueba` **no es un modo aislado**: define la agenda de facturas, la etiqueta de Gmail y la dirección de n8n. Un ciclo de verdad con ese archivo puede pedir descargas reales y enviar avisos; por eso `make` solo ofrece el ciclo en seco.

La política de recuperación y el ciclo están en la [orquestación](../../docs/archivo/06-propuesta-final/orquestacion.md#10-el-núcleo-como-orquestador-con-un-supervisor-que-no-depende-de-n8n).

## Decisiones de diseño

| Decisión | Por qué |
|---|---|
| El núcleo no hace el trabajo; lo hace el servicio | Las cifras y las reglas quedan en código que se prueba y se repite siempre igual. Si el agente cae, el proceso sigue y el correo sale sin explicación |
| Harness de agente profundo y no un bucle propio | Plan, subagentes, archivos, permisos y resumen de contexto ya vienen resueltos y probados |
| n8n le cuenta los errores al servicio, no al agente | El servidor del agente no se expone a internet. El servicio ya tiene clave y túnel |
| Las lecciones pasan por aprobación | Lo que aprende el agente no cambia su comportamiento sin que una persona lo vea |
| El supervisor no usa el modelo ni depende de n8n | Detecta aunque n8n se caiga, cuesta casi nada por ciclo y es predecible. El modelo solo entra para analizar lo que no se resolvió |
| n8n es una herramienta del núcleo, no otro agente | Una sola inteligencia que decide; n8n ejecuta integraciones (correo, Drive) y cuenta cada paso |
| El mapa del proceso está en el repositorio | Es conocimiento revisable y versionado, no memoria que el agente pueda cambiar solo |
| `uv.lock` no se versiona en esta carpeta | Nombra al proveedor del modelo. Las versiones clave están fijadas en `pyproject.toml` |

## Hacia el servidor

En el servidor de Tecnología:
- `langgraph dev` se cambia por un servidor de LangGraph con Postgres para las conversaciones y la memoria;
- los secretos se pasan a un gestor;
- n8n pide un latido cada 15 minutos (`revisar_salud`);
- el Project Manager conversa por el chat con registro y recibe avisos en Slack.

LifeMiles sigue en un equipo de Finanzas con navegador. Ver la [propuesta](../../docs/archivo/06-propuesta-final/README.md#en-el-servidor-propuesta).
