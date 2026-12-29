---
tipo: viabilidad
diseno: "Tecnología del agente persistente de Finanzas: dirección propuesta por Natalia el 2026-12-15 y diseños de la investigación (operación automática y agente persistente de T4)"
tareas:
  - T4
  - T6
  - T9
agentes:
  - asistente persistente
veredicto: viable-con-condiciones
fecha: "2026-12-15"
estado: borrador
vigencia: respaldo
---

# Viabilidad: tecnología del agente persistente

> **Vigencia (2026-12-23).** Queda de respaldo. Recomienda tecnología para un agente que empieza por T4, y T4 está en pausa; hoy manda el [orden del correo del Gerente](../../../00-inicio.md). El conductor y dónde corre siguen sin decidir ([alineación por proceso](../../../04-automatizacion/alineacion-por-proceso.md)).

**Diseño revisado:** la dirección técnica del 2026-12-15 y los diseños de la investigación ([OA](../../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/operacion-automatica.md), [APT4](../../../../investigacion/archivo/arquitectura/agente-persistente-t4.md)) · **Veredicto:** viable con condiciones para la opción (a), como recomendación técnica sujeta a la fase 3; la (b) queda como respaldo · **Estado:** borrador · **Redactado:** 2026-12-15, para la entrega del 2026-12-18

Se revisa con los [criterios de viabilidad](../../../04-automatizacion/criterios-de-viabilidad.md). Un diseño viable sigue siendo una hipótesis: ninguna tarea tiene su modelo validado por Daniel, y la tecnología se registra como decisión en la fase 3 ([MET](../../../00-metodologia.md)). Lo que sigue es una recomendación, no una elección.

## Resumen

- **La pregunta.** Natalia quiere un agente persistente y muy autónomo que aplique las reglas de Daniel y actualice su Excel contable. Preguntó si construirlo con LangGraph o con el Hermes Agent «con una API key». — Explícito (Natalia, 2026-12-15)
- **Decisiones del 2026-12-15 que este dictamen toma como punto de partida.** Están registradas en la bitácora de la rama `docs/IFCORE-619-accesos-reuniones`, que se integra antes que este cambio. — Explícito (Natalia, 2026-12-15)
  - **Autonomía.** La autonomía total es el destino. Se llega por los escalones de MET («Autonomía»), con evidencia y por tipo de caso: modo sombra, sugerencia, aprobación previa y ejecución con revisión. Miki fija los umbrales ([P-13](../../../01-contexto/preguntas-abiertas.md), [P-19](../../../01-contexto/preguntas-abiertas.md)).
  - **Rutas de T4.** Se unen la A y la C: el destino es el agente persistente, y su motor de reglas parte de lo que ya usa Daniel. La elección formal sigue siendo de Fabián y de Miki ([P-40](../../../01-contexto/preguntas-abiertas.md)).
  - **Para el 2026-12-18,** la decisión de tecnología, sin prototipo. Este dictamen la presenta como recomendación, porque la decisión se registra en la fase 3.
- **Recomendación: la opción (a).** — Inferido
  - **Qué es:** un núcleo determinista en Python con las reglas de Daniel, orquestado por LangGraph en local, con su estado en SQLite.
  - **Quién lo dispara:** `launchd`, en un equipo de la empresa y con usuarios de servicio: uno para el agente y otro para el publicador, que es el único que escribe.
  - **El modelo de lenguaje:** solo explicaría los casos ambiguos.
  - **Su ventaja:** es la única opción con una prueba propia que pasa, la de pausa y reanudación del PR #18.
- **Respaldo: la opción (b),** un script de Python programado y sin framework. Las reglas y la escritura no dependerían de LangGraph, para poder pasar a la (b) sin rehacerlas. — Inferido
- **Hermes, reevaluado: no se recomienda para el camino de escritura financiera.** — Inferido
  - **Por qué:** para cumplir los criterios habría que quitarle casi todo lo que aporta, y sumaría una plataforma con versiones casi diarias y catorce CVE en 2026.
  - **Cuándo se reconsideraría:** la sección «Hermes, reevaluado» da las condiciones.
- **«La API key» no es una decisión de framework.** Es elegir qué proveedor de modelo recibe qué datos, y eso es [P-03](../../../01-contexto/preguntas-abiertas.md), que decide Miki. Las opciones (a) y (b) pueden correr sin ningún modelo. — Inferido
  - Aun sin modelo, el piloto con datos reales depende de P-03: define el entorno restringido donde se prueba con datos reales (MET; VP, «Las decisiones que más desbloquean»). — Explícito
- **Lo que frena la velocidad no es la tecnología.** Falta que Daniel valide el modelo de T4, y faltan P-34, P-27, P-26, P-03, E-14, los umbrales y el aprobador suplente ([P-41](../../../01-contexto/preguntas-abiertas.md)). — Inferido

## Qué se revisó y cómo

| Clave | Documento |
|---|---|
| VP | [Dictamen de la propuesta por proceso](2026-12-14-propuesta-por-proceso.md), 2026-12-14 |
| CV | [Criterios de viabilidad](../../../04-automatizacion/criterios-de-viabilidad.md) |
| HPP | [Herramientas por proceso](../herramientas-por-proceso.md) |
| AM | [Arquitectura mínima](../arquitectura-minima.md) |
| VPA, VN | Revisiones de la [plantilla Persistent-Agent](2026-12-11-plantilla-persistent-agent.md) y de las [posibilidades del navegador](2026-12-11-navegador-posibilidades.md), 2026-12-11 |
| ACC | [Acceso del agente por cuenta](../../../05-orquestacion/acceso-del-agente.md), escrito junto con este dictamen |
| MET | [Metodología](../../../00-metodologia.md) |
| T4-M | [Modelo de T4](../../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md): reglas R-xxx, controles C-xx y K-xx, casos sintéticos V-xx |
| R1–R8, RG-xx | [Restricciones y criterios](../../../03-restricciones-y-riesgos/restricciones-y-criterios.md) y [riesgos iniciales](../../../03-restricciones-y-riesgos/riesgos-iniciales.md) |
| OA, APT4, SD | Investigación: [operación automática](../../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/operacion-automatica.md), [agente persistente de T4](../../../../investigacion/archivo/arquitectura/agente-persistente-t4.md) y [selección y descarte](../../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/seleccion-y-descarte.md). Son insumo, no decisiones |
| PR18 | Pruebas de viabilidad del PR #18, abierto a `dev` el 2026-12-15: rama `test/IFCORE-619-pruebas-de-viabilidad`, carpeta `laboratorio/viabilidad/`. Se cita como texto, porque la carpeta aún no existe en `dev` |
| P-xx, E-xx | [Preguntas abiertas](../../../01-contexto/preguntas-abiertas.md) y dudas del [levantamiento](../../../02-entendimiento/IFCORE-619-levantamiento.md) |
| `[S mm:ss]`, `[R mm:ss]` | [Sesión de observación](../../../02-entendimiento/sesiones/2026-12-09-observacion.md) y [reunión de arranque](../../../01-contexto/2026-12-09-reunion-arranque.md), del 2026-12-09 |

**Documentación externa, consultada el 2026-12-15.**
- **Versiones y fechas:** del índice de paquetes de Python (PyPI) o de las publicaciones del repositorio en GitHub.
- **Avisos de seguridad:** de la base de avisos de GitHub.
- **Capacidades:** de la documentación oficial, consultada por un servicio de documentación actualizada y en las páginas enlazadas.
- **`launchd.plist`:** su manual, leído en el propio equipo macOS.

| Clave | Fuente |
|---|---|
| D-LG | LangGraph: [guardado del estado](https://docs.langchain.com/oss/python/langgraph/checkpointers) (modos de durabilidad, cifrado) e [interrupciones](https://docs.langchain.com/oss/python/langgraph/interrupts) |
| D-DA | Deep Agents: [descripción general](https://docs.langchain.com/oss/python/deepagents/overview) y [personalización](https://docs.langchain.com/oss/python/deepagents/customization) |
| D-AS | Agent Server: [opciones de alojamiento](https://docs.langchain.com/langsmith/deploy-overview) y [autoalojado](https://docs.langchain.com/langsmith/deploy-to-self-hosted-overview) |
| D-MDA | [Managed Deep Agents](https://docs.langchain.com/langsmith/python/managed-deep-agents-overview), runtime gestionado de LangSmith |
| D-OAI | Agents SDK de OpenAI: [aprobación humana](https://openai.github.io/openai-agents-python/human_in_the_loop/), [trazas](https://openai.github.io/openai-agents-python/tracing/) y [modelos](https://openai.github.io/openai-agents-python/models/) |
| D-SAT | Documentación oficial del SDK del agente de terminal (opción e2), consultada el 2026-12-15; sin enlace en este documento |
| D-HER | Hermes Agent: [repositorio](https://github.com/NousResearch/hermes-agent), con su licencia, sus publicaciones y su documentación de memoria, *skills*, configuración, pasarela de mensajería, proveedores y uso en equipos de trabajo |
| D-GHSA | [Avisos del repositorio de Hermes](https://github.com/NousResearch/hermes-agent/security/advisories) y [base de avisos de GitHub](https://github.com/advisories) para los paquetes de Hermes y de LangGraph |
| D-LD | `man launchd.plist`, macOS |
| D-KR | [keyring](https://pypi.org/project/keyring/): acceso desde Python al llavero del sistema |

**Límites de esta revisión:**
- No se ejecutó ningún prototipo, como se decidió para el 2026-12-18.
- La única evidencia propia es la del PR #18, y su destino fue una tabla SQLite, no un Excel. La prueba de escritura en el Excel sigue sin ejecutarse sobre el libro ficticio (PR18, `laboratorio/viabilidad/README.md`).
- No se verificaron precios ni contratos.
- No se probó ninguna opción salvo LangGraph.

## Qué cambia respecto del dictamen del 2026-12-14

| Tema | Qué decía | Qué propone este dictamen | Qué queda abierto |
|---|---|---|---|
| Rutas de T4 | Ensayar primero la ruta A; la C, para después, si se justifica. Sin línea base, el costo de la C no tiene justificación medida (VP, «Las cuatro rutas») | La tecnología con que se construiría la unión de A y C que propuso Natalia. «Unir» significaría que el núcleo parte del motor y del archivo de reglas de Daniel | Si el motor se reutiliza o se reescribe como tablas de decisión depende de P-34. P-40 sigue en manos de Fabián y Miki. La ruta D y la línea base (P-09) siguen siendo condiciones válidas. HPP, «En dos minutos», se alinea en este cambio con la propuesta de Natalia |
| Aprobación de la escritura | Escribir siempre requiere la aprobación de una persona (HPP, principio 1 y «Qué no se automatiza»; AM, pieza 2) | En el último escalón, algunos tipos de caso se escribirían sin aprobación individual, bajo una política que aprueba Miki (sección «Cómo se aplica la autonomía»). Viene de OA y de la decisión de Natalia | Es una propuesta. Hasta que Miki apruebe los umbrales y la política (P-13, P-19), rige la aprobación de toda escritura. Al aprobarse, se alinean HPP y AM |
| Dónde se guarda el estado | SQLite para el ensayo; pasar a un servidor obliga a repetir las pruebas de estado (VP, «La orquestación») | SQLite también para el piloto local. La documentación lo admite para flujos locales (D-LG), y E-14 dice que lo local corre en el escritorio | PostgreSQL, si hace falta operar en un servidor (sección «Ruta de migración») |
| Dónde corre | AM recomendaba probar Deep Agents en un servidor propio; APT4 proponía evaluar el Agent Server | Un grafo propio en local. El Agent Server y Deep Agents quedan como ruta de migración | E-14: equipo y responsable |
| Escritura en el Excel | Guardar el libro con openpyxl no es viable. Quedan dos salidas: la edición localizada o entregar filas listas para pegar (VP, «La escritura en el Excel») | Se mantiene. OA proponía openpyxl «si el libro es compatible»: queda descartado por VP | Cuál de las dos salidas, tras la prueba con el libro ficticio |

— Explícito lo que dicen VP, HPP, AM, OA y APT4; Inferido lo que propone este dictamen

## La respuesta corta a «LangGraph o Hermes con una API key»

- **LangGraph** es una biblioteca para conducir un flujo con estado, pausas y reanudación. El código del proyecto decide qué se calcula y qué se escribe. — Explícito (D-LG)
- **Hermes** es un agente generalista que ya decide por sí mismo. Trae terminal, navegador, mensajería, tareas programadas, memoria y *skills* que crea y modifica él mismo. — Explícito (D-HER)
- **Para aplicar reglas contables y escribir en el libro,** los criterios 4, 5 y 7 piden lo primero: que las cifras salgan de código y que la autoridad no venga del modelo ([CV](../../../04-automatizacion/criterios-de-viabilidad.md)). — Inferido
- **«La API key».** — Inferido
  - Es la credencial del proveedor del modelo. Cualquiera de las dos opciones la necesita si usa un modelo de lenguaje, y ninguna la trae.
  - Elegirla es decidir a qué servicio externo van los datos (P-03).
  - Hermes, además, pide claves de otros proveedores para sus herramientas, como la búsqueda web o la voz, o una suscripción que las agrupa (D-HER). — Explícito

## Las opciones

| Opción | Qué es | Versión y licencia (2026-12-15) | Etiqueta y fuente |
|---|---|---|---|
| **(a) Núcleo determinista con LangGraph local** | Reglas en Python como tablas de decisión. LangGraph conduce el lote, pausa con `interrupt()` y guarda el estado con `SqliteSaver` | `langgraph` 1.3.3, `langgraph-checkpoint` 4.4.0 y `langgraph-checkpoint-sqlite` 3.2.0; licencia MIT | Explícito (PyPI) |
| **(b) Script de Python programado, sin framework** | El mismo núcleo, con un estado propio en SQLite: la pausa es una fila pendiente y la reanudación, una ejecución nueva que la lee | Biblioteca estándar de Python | Inferido |
| **(c) Hermes Agent, de Nous Research** | Agente generalista con terminal, navegador, pasarela de mensajería, tareas programadas, memoria persistente y *skills* que crea él mismo | v1.0.4 del 2026-12-14; v1.0.0 del 2026-12-08; versiones *canary* casi diarias. Licencia MIT. El paquete del mismo nombre en PyPI está en 0.19.0, de julio de 2026: el canal vigente es GitHub | Explícito (D-HER, PyPI) |
| **(d1) Deep Agents** | Arnés de agente de LangChain sobre LangGraph. Por defecto trae un sistema de archivos virtual, un subagente general y resumen del contexto | `deepagents` 0.7.53, MIT. En la 0.7 cambió lo que trae por defecto | Explícito (D-DA, PyPI) |
| **(d2) LangSmith Agent Server** | El servidor que ejecuta grafos de LangGraph con colas, programaciones y API | `langgraph-api` 0.20.4, licencia Elastic-2.0, que no es de código abierto. Autoalojado, exige el plan Enterprise; como servidor independiente, una licencia de LangSmith, PostgreSQL y Redis | Explícito (D-AS, PyPI) |
| **(d3) Managed Deep Agents** | El runtime gestionado de LangSmith, con despliegue desde la línea de comandos | Beta pública. Corre en la nube de LangSmith o en una nube propia gestionada por LangSmith | Explícito (D-MDA) |
| **(e1) Agents SDK de OpenAI** | Bucle de agente conducido por el modelo, con herramientas, aprobación por herramienta y estado serializable | `openai-agents` 0.27.0, MIT. Trazas activadas por defecto | Explícito (D-OAI, PyPI) |
| **(e2) SDK del agente de terminal de otro proveedor de modelos** | SDK que incrusta el agente de programación para terminal de un proveedor de modelos, con su intérprete de comandos y su edición de archivos | Paquete de Python en 0.2.194, del 2026-12-15, MIT. Incluye un binario del agente, cuyas condiciones no se revisaron | Explícito (D-SAT, PyPI); las condiciones del binario, Por confirmar |

**Versiones de la prueba.** El PR #18 usó las versiones fijadas del laboratorio de facturas: `langgraph` 1.3.1, `langgraph-checkpoint` 4.3.2 y `langgraph-checkpoint-sqlite` 3.1.3. Cuando se corrió, el 2026-12-15, ya habían salido versiones más nuevas: `langgraph` 1.3.2 y 1.3.3, del 2026-12-10 y el 2026-12-12; `langgraph-checkpoint` 4.4.0, del 2026-12-14; y `langgraph-checkpoint-sqlite` 3.2.0, del 2026-12-10. — Explícito (PR18; PyPI)

La evidencia vale para las versiones probadas. Hay dos salidas: fijar esas versiones, o adoptar las actuales y repetir las 24 comprobaciones. — Inferido

**Otros runtimes gestionados.** Otros proveedores de modelos ofrecen runtimes parecidos a la opción (d3). Les aplica lo mismo: datos y credenciales en una nube externa (P-03) y otra plataforma. — Inferido

## Los ocho criterios por opción

**Cómo se califica:**
- **C:** cumple en el diseño.
- **CC:** con condiciones.
- **NC\*:** no cumple tal como viene; con condiciones si se configura como se indica.
- **NCT:** no cumple todavía, por una condición externa a la tecnología.

Se usa la columna «No es viable si…» del CV. Lo que no se puede probar sin datos o accesos reales queda en CC, como pide el criterio 8.

— Inferido, salvo lo citado

| # | Criterio | (a) LangGraph local | (b) Script | (c) Hermes | (d) Deep Agents, Agent Server, Managed | (e1) SDK de OpenAI | (e2) SDK del agente de terminal |
|---|---|---|---|---|---|---|---|
| 1 | Acceso | CC | CC | CC | CC | CC | CC |
| 2 | Integración | CC | CC | CC | CC | CC | CC |
| 3 | Datos | CC | CC | CC | CC | CC | CC |
| 4 | Cálculo | C | C | NC\* | CC | CC | NC\* |
| 5 | Seguridad | CC | CC | NC\* | CC en local; NCT en (d3), atado a P-03 | NC\* | NC\* |
| 6 | Operación | NCT | NCT | NCT | NCT | NCT | NCT |
| 7 | Autonomía | CC | CC | NC\* | CC | CC | NC\* |
| 8 | Prueba mínima | CC: pausa probada | CC: sin prueba propia | CC: sin prueba propia | CC: (d1) comparte el runtime de (a) | CC: sin prueba propia | CC: sin prueba propia |
| — | Rapidez hasta el piloto | Alta para el ensayo; media para aprobar desde el teléfono | Alta para el ensayo; media para aprobar desde el teléfono | Baja para un piloto aceptable | Media en (d1); baja en (d2) y (d3) | Media | Media |

### Lo que no distingue entre opciones

- **Acceso, integración y datos** dependen de las cuentas, del módulo de gastos y de las reglas, no de la tecnología: P-05, P-30, P-31 y P-32; P-04, P-29 y P-40, por R8; P-26, P-27 y P-34. El detalle por cuenta está en [ACC](../../../05-orquestacion/acceso-del-agente.md). — Inferido
- **Operación no cumple todavía en ninguna opción,** por lo mismo que en VP. — Explícito el criterio (CV, criterio 6; VP, criterio 6); Inferido lo demás
  - Falta decidir en qué equipo corre y quién lo opera (E-14), y quién aprueba si Daniel no está (P-41).
  - El CV declara no viable lo que solo funciona en el equipo o en la sesión de una persona (RG-13).
  - **Condición para pasar a CC:** un equipo de la empresa, usuarios de servicio que no sean el de Daniel ni el de Natalia, un responsable con nombre y un suplente. Si el equipo es personal, no cumple.
- **Lo que sí distingue a las opciones en operación** es lo que cuesta mantenerlas (RG-12): cuántas piezas trae cada una, con qué ritmo cambian y su historial de avisos de seguridad (sección «Riesgos de la recomendación»). — Inferido

### (a) Núcleo determinista con LangGraph local

- **Cálculo, C.** Las cifras saldrían de tablas de decisión en Python, con pruebas, y el modelo no calcularía ni escribiría. Cumple en el diseño; las pruebas del núcleo están pendientes. — Inferido. La regla es el principio 1 de HPP. — Explícito
- **Seguridad, CC.** Tres medidas propuestas, ninguna probada con datos reales — Inferido:
  - las credenciales, en el gestor de secretos de la empresa o en el llavero de cada usuario de servicio, nunca en el modelo;
  - las trazas externas, apagadas, como en el PR #18, que desactiva el envío de trazas de las bibliotecas (PR18). — Explícito lo del PR #18
  - el estado de LangGraph, cifrado con `EncryptedSerializer`. Está documentado (D-LG), pero el PR #18 no lo usa. — Por confirmar
- **Avisos de seguridad de LangGraph.** En 2026 la base de avisos de GitHub registra seis avisos de severidad media en los paquetes que usaría (a). Todos se corrigieron en versiones anteriores a las del PR #18 (D-GHSA). — Explícito
  - Tres son de deserialización: dos al cargar el estado guardado y uno en la caché.
  - Dos afectan al guardado en SQLite y PostgreSQL.

  Por eso el archivo del estado solo lo puede escribir el usuario de servicio del agente: quien lo modifique podría inyectar código. — Inferido
- **Autonomía, CC.** — Inferido
  - `interrupt()` haría de compuerta mientras el nivel exija aprobación previa.
  - La política versionada decidiría cuándo no detener un caso, en el último escalón.
  - Faltan los umbrales (P-13, P-19).
- **Lo que pidió Daniel.** Prefiere seguir con su asistente y no abrir otra plataforma, porque lo ve más fácil de pasar después al ERP [S 49:47–50:10]. — Explícito
  - La opción (a) no tiene una interfaz propia: es un proceso en segundo plano que le avisaría por el canal que él elija.
  - Aun así, es un sistema fuera de su asistente. Que Daniel lo acepte es parte de validar la ruta con él (P-40).

  — Inferido
- **Prueba mínima, CC.** La pausa y reanudación pasa 24 de 24 comprobaciones, en dos corridas iguales (PR18, `pausa-y-reanudacion/README.md`). — Explícito
  - 7 de las 24 cortan el proceso con `SIGKILL`, cada paso en un proceso aparte.
  - El corte «durante la pausa» llega cuando la pausa ya está guardada.
  - El destino fue una tabla SQLite.
  - La escritura en el Excel sigue sin ejecutarse.

### (b) Script de Python programado, sin framework

- **Cálculo y seguridad:** igual que (a), con menos dependencias. — Inferido
- **Prueba mínima, CC.** No hay prueba propia. Las tres lecciones del PR #18 valen igual, pero las 24 comprobaciones tendrían que repetirse contra este código. — Explícito las lecciones (PR18); Inferido lo demás
  - El destino registra qué lote recibió.
  - Comprobar la aprobación y escribir van en el mismo paso.
  - Una respuesta solo se acepta si hay una pausa pendiente.
- **Por qué es el respaldo y no la recomendación.** — Inferido
  - La (a) ya tiene evidencia.
  - El modelo que explica los casos ambiguos y los seguimientos de T6 y T9 encajarían en el mismo grafo.
  - Fabián planteó una aplicación sencilla en el escritorio como una de las salidas posibles [R 01:04:14]; la (b) es la forma más simple de esa idea, y la (a) agrega la orquestación. — Explícito lo que dijo Fabián
  - **Cuándo pasar a la (b):** si mantener LangGraph cuesta más de lo que aporta, por ejemplo cambios de versión que rompan las pruebas.

### (c) Hermes Agent

- **Cálculo, NC\*.** Decide qué ejecutar en una terminal y puede escribir código para calcular (D-HER). Se cumpliría quitándole la terminal. — Explícito el hecho; Inferido el resultado
- **Seguridad, NC\*.** Se cumpliría con Docker o SSH, la memoria apagada y sin claves al alcance de la terminal. — Explícito los hechos; Inferido el resultado
  - Su memoria viaja en las instrucciones de cada sesión.
  - En modo local corre sin aislamiento.
  - Sus claves están en un archivo del mismo entorno.
- **Autonomía, NC\*.** Se cumpliría con las *skills* en solo lectura, la pasarela desactivada y las aprobaciones manuales. — Explícito los hechos; Inferido el resultado
  - Puede enviar mensajes por su pasarela, y sus aprobaciones son por comando peligroso, no por envío externo.
  - Sus *skills* cambian solas, y la metodología pide bajar un escalón ante cualquier cambio de *prompt* o herramienta (MET).
- **Rapidez: alta para una demostración y baja para un piloto aceptable.** Se instala con una orden y habla por WhatsApp, uno de los canales que mencionó Daniel [S 35:42–36:00]. Configurado para cumplir, queda como un script con una plataforma alrededor. — Inferido

### (d) Deep Agents, Agent Server y Managed Deep Agents

- **(d1) Deep Agents, en local.** Usa el mismo runtime de LangGraph, así que la prueba del PR #18 vale en parte. — Explícito el runtime (D-DA); Inferido lo demás
  - Por defecto agrega un sistema de archivos virtual y un subagente general, que T4 no necesita (D-DA). — Explícito lo que agrega; Inferido lo demás
  - La investigación ya había preferido `create_agent` para T4 (SD; HPP, «Diferencias entre las fuentes»). — Explícito
  - **Rapidez, media:** hay que quitarle piezas.
- **(d2) Agent Server.** Aporta colas, programaciones y API. — Explícito (D-AS)
  - Autoalojado, exige el plan Enterprise; como servidor independiente, una licencia de LangSmith, PostgreSQL y Redis. — Explícito (D-AS)
  - Hoy no hay plan, licencia ni servidor (E-14), así que es una ruta de migración, no un punto de partida. — Inferido
- **(d3) Managed Deep Agents.** Es lo más rápido para tener algo siempre encendido. — Inferido
  - Está en beta pública y corre en la nube de LangSmith (D-MDA). — Explícito
  - **Seguridad, no cumple todavía:** los datos, las trazas y las credenciales saldrían de la empresa. No se resuelve configurando: cumple solo si P-03 lo permite. La revisión del 2026-12-11 ya lo condicionó así (VPA, «Condiciones»). — Explícito
  - Daniel pidió que no fuera otra plataforma [S 49:47–50:10]. — Explícito
  - **Rapidez, baja:** depende de P-03 y de un plan de pago.

### (e) SDK de agentes de proveedores de modelos

- **Qué tienen en común.** El bucle lo conduce el modelo, que decide qué herramienta llamar. El flujo de T4 es fijo, así que el lote y la escritura igual se programarían fuera del SDK. — Inferido
- **El riesgo de elegirlos ahora:** atan la solución a un proveedor antes de que Miki responda P-03. — Inferido
- **(e1) Agents SDK de OpenAI.** — Explícito (D-OAI)
  - Pide aprobación por herramienta con `needs_approval`.
  - Su estado se guarda en JSON y se retoma en otro proceso.
  - Admite otros proveedores con un punto de acceso compatible.
  - **Seguridad, NC\*:** envía trazas a su proveedor por defecto. Se apagan con una variable de entorno o en el código.
- **(e2) SDK del agente de terminal.** — Explícito (D-SAT)
  - Trae el intérprete de comandos y la edición de archivos del agente.
  - Tiene modos de permiso: uno omite todas las aprobaciones, y otro deja que un clasificador basado en un modelo apruebe cada acción.
  - Se autentica con la clave de ese proveedor o por las nubes de terceros que lo revenden.
  - **Cálculo, seguridad y autonomía, NC\*:** se cumplirían con el modo que niega todo lo no listado y una lista cerrada de herramientas. — Inferido

## Rapidez para llegar al piloto

Un *piloto* es la primera ejecución con datos reales, en paralelo con el proceso manual ([propuesta agéntica](../propuesta-agentica.md), sección 7). — Explícito

| Paso hacia el piloto de T4 | Con (a) | De quién depende |
|---|---|---|
| Validar el modelo de T4 con Daniel | No depende de la tecnología | Daniel |
| Recibir las reglas, el libro y los CSV | No depende de la tecnología | Daniel (P-34, P-27, P-26) |
| Fijar el entorno restringido para datos reales | No depende de la tecnología | Miki (P-03) |
| Probar la escritura en el Excel ficticio | Las herramientas de la prueba están escritas, pero en una corrida preliminar la edición localizada se negó a escribir en una hoja con una tabla de Excel, y nada se ha abierto en Excel (PR18) | Natalia crea el libro ficticio |
| Programar el núcleo de reglas con sus pruebas | Se apoyaría en los 15 casos sintéticos de la sección 8.1 de T4-M | Fase 3: diseño aprobado |
| Flujo con pausa, reanudación y política | Reutiliza las lecciones del PR #18, no su código, que no está pensado para operar | Umbrales de Miki (P-13, P-19) |
| Disparo con `launchd` y usuarios de servicio | Sin servidor nuevo | Equipo y responsable (E-14) |
| Recibir la respuesta de Daniel | En el ensayo, en el propio equipo, como en el PR #18. Desde el teléfono hace falta algo más (sección «El ejecutor») | Canal por decidir (HPP) |
| Modelo para los casos ambiguos | Opcional: el piloto puede correr sin él | P-03 |

— Inferido. Ninguna opción acorta la fila de dependencias. La (a) solo evita agregar las suyas propias.

## La API key, las claves y el modelo de lenguaje

### Qué es «la API key»

- **Es la credencial de una cuenta de la empresa con un proveedor de modelos.** Con ella, el código envía texto al modelo y recibe su respuesta. — Inferido
- **Elegirla es elegir el proveedor:** qué datos le llegan, cuánto tiempo los retiene y en qué región. Eso es [P-03](../../../01-contexto/preguntas-abiertas.md), que decide Miki; Daniel informa con qué herramienta y plan trabaja hoy. — Explícito P-03; Inferido lo demás
- **Lo que hay que definir de esa cuenta** — Inferido:
  - de quién es: de la empresa, nunca personal;
  - sus límites de gasto y de uso;
  - cada cuánto se rota la clave y cómo se revoca.
- **Las alternativas que Miki puede elegir** — Inferido:
  - la API directa de un proveedor, con condiciones de retención por escrito;
  - el mismo modelo a través de una nube que la empresa ya contrate, si existe (Por confirmar);
  - ningún modelo en el piloto: lo ambiguo queda «sin clasificar» para Daniel.

  Un modelo local queda fuera del piloto por la decisión vigente sobre Ollama (HPP, principio 7). — Explícito
- **Las trazas son otro destino de datos** que P-03 también debe cubrir, por ejemplo LangSmith o las trazas del SDK de OpenAI. En el piloto irían apagadas. — Explícito que existen (D-LG, D-OAI); Inferido apagarlas

### Dónde se guardan las claves

| Clave | Dónde | Nunca en |
|---|---|---|
| La del proveedor del modelo | El gestor de secretos de la empresa, si existe. Si no, el llavero de macOS del usuario de servicio del agente, leído con `keyring` 25.7.0 (MIT) | El repositorio, las notas, los *prompts*, la memoria, el RAG, los mensajes ni los registros |
| La del cifrado del estado (`EncryptedSerializer`) | El mismo lugar; el código la lee y se la pasa al serializador | Junto a la base SQLite |
| La de la identidad escritora | Solo al alcance del publicador (sección «Cómo se aplica la autonomía») | Al alcance del lector, del navegador o del modelo |
| Las credenciales de portales, si Miki las autoriza | Gestor de secretos de la empresa. Las escribiría código de Playwright, sin pasar por el modelo (AM, «Dos modos de inicio de sesión») | El llavero o el navegador de Daniel |
| El acceso al módulo de gastos y al MCP | Lo entregaría el equipo técnico, para una identidad de servicio de solo lectura (P-05, ampliada al agente) | La sesión de Daniel |

**Fuentes y etiquetas:**
- Ninguna credencial va al repositorio, a documentos, a mensajes ni a herramientas de IA, y se usa un gestor de secretos ([mapa de flujos y accesos](../../../02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md), sección 5; [RG-06](../../../03-restricciones-y-riesgos/riesgos-iniciales.md)). — Explícito
- `keyring` usa el llavero de macOS. — Explícito (D-KR)
- Que el llavero sirva para un trabajo sin nadie delante está por probar: puede depender de que la sesión de ese usuario esté abierta y pedir permiso en pantalla. — Por confirmar
- Un archivo `.env` no se propone como alternativa: RG-06 pide un gestor de secretos. — Inferido
- El gestor de secretos de la empresa existe o no según [P-30](../../../01-contexto/preguntas-abiertas.md) y [P-32](../../../01-contexto/preguntas-abiertas.md). — Por confirmar
- **P-05** pregunta hoy por el acceso de Natalia. La identidad de servicio del agente habría que agregarla a esa pregunta. — Explícito P-05; Inferido lo demás

**Lo que el cifrado no cubre.** `EncryptedSerializer` cifra solo lo que guarda LangGraph (D-LG). — Explícito
- El diario de efectos, el registro de lotes y las copias de la base necesitan otra protección: permisos solo para el usuario de servicio que escribe cada uno, y el disco cifrado. — Inferido
- Esos archivos irían fuera de la bóveda y de cualquier carpeta que se sincronice o se respalde en un servicio externo: Obsidian, iCloud, Drive o copias en la nube. Esos servicios entran en P-03. — Inferido

### El papel acotado del modelo de lenguaje

| Haría | No haría |
|---|---|
| Explicar un caso ambiguo con la evidencia del movimiento y de las reglas | Calcular, sumar ni convertir monedas |
| Proponer una categoría como sugerencia. El código comprobaría que existe en el catálogo; si no existe, el caso queda «sin clasificar» | Decidir si se escribe: lo decide el control de política, que es código |
| Redactar el resumen para Daniel a partir de cifras que ya calculó el código | Escribir en el Excel, en el ERP ni en ningún correo |
| — | Ver credenciales, páginas con cifras ni archivos completos |

- **Fuentes:** HPP, principios 1 y 3; AM, «Reglas del navegador»; VP, criterio 4. — Explícito los principios; Inferido el reparto
- **Qué le llegaría.** Solo los campos del caso que hace falta explicar, sin el CSV completo. Cuáles son exactamente depende de P-03. — Por confirmar
- **Forma de llamarlo.** Una llamada al modelo con salida estructurada, o `create_agent` con una *skill* de solo lectura si necesita consultar evidencia (HPP, «Explicar los casos dudosos»). — Inferido

## El ejecutor y la recuperación tras un reinicio

### El disparo

- **Lo daría `launchd`,** con `StartCalendarInterval`, en un equipo de la empresa. — Inferido
- **Como servicio del sistema, no del usuario.** Un trabajo del sistema puede correr con un usuario propio, gracias a la clave `UserName` del manual. Uno del usuario, en cambio, solo corre dentro de su sesión. Se propone el del sistema, con un usuario de servicio, para no depender de la sesión de nadie (RG-13). — Explícito la clave `UserName` (D-LD); Inferido lo demás
- **Si el equipo estaba dormido** a la hora programada, `launchd` ejecuta el trabajo al despertar. Si pasaron varias horas programadas, las junta en una sola ejecución. — Explícito (D-LD)
- **Si el equipo está apagado,** no hay ejecución. Si eso no basta, está la ruta de migración. — Inferido
- **Los CSV nuevos.** El manual desaconseja vigilar carpetas con `WatchPaths`, porque puede perder cambios. Por eso se revisaría la carpeta en cada ejecución. — Explícito el aviso (D-LD); Inferido el diseño

### La recuperación

- **Cada ejecución sería un proceso nuevo.** Leería el estado de SQLite y, si llegó la respuesta, retomaría el mismo hilo. — Explícito la mecánica de retomar un hilo (PR18; D-LG); Inferido el uso con `launchd`
- **No crear un lote nuevo mientras otro espera respuesta** no se probó: el PR #18 usa un solo hilo con un nombre fijo. — Inferido
- **El modo de guardado sería `durability="sync"`,** que guarda cada paso antes de pasar al siguiente. La documentación advierte que el modo por defecto puede perder el último guardado si el proceso muere. — Explícito (D-LG; PR18)
- **Lo que el PR #18 demostró con datos ficticios y destino SQLite** — Explícito (PR18, `pausa-y-reanudacion/README.md`):
  - un corte durante la pausa no pierde el lote: otro proceso lo retoma y escribe las filas una sola vez;
  - un corte justo antes o justo después de confirmar la escritura no deja filas a medias ni duplicadas, porque el destino registra qué lote recibió y con qué huella;
  - un lote que cambia durante la pausa invalida la aprobación anterior.
- **Lo que no probó:** dos procesos a la vez, pausas de días, copias de seguridad ni otro almacenamiento. Tampoco filas repetidas entre lotes distintos: con otro identificador de lote, se escribirían otra vez. — Explícito (PR18)

### Lo que falta para el destino real

| Hueco | Por qué importa | Qué se propone |
|---|---|---|
| Dónde se registra qué lote recibió el Excel | En la prueba, el destino SQLite lo registraba en la misma transacción. Una hoja o columna oculta cambiaría el libro, y VP pide que solo cambien las partes esperadas | Un diario externo de efectos, más releer el archivo después de escribir, con las identidades de cuadre I-1 a I-3 de T4-M. — Por confirmar en la prueba de escritura |
| Filas repetidas entre lotes | Los CSV son acumulados desde el inicio del mes (P-26) | La deduplicación es una regla del núcleo: R-005 a R-007 y el control C-12 de T4-M. Se probaría con el caso sintético V-05; el V-06 cubre la pérdida de filas en el corte, que la misma regla puede causar. Ningún caso V-xx se ha probado todavía. — Explícito las reglas y los casos; Inferido el uso |
| Daniel abre o edita el libro mientras corre el agente | Ya está descrito como riesgo: K-03, C-10 y C-11 de T4-M, caso V-12 | Antes de escribir, comprobar el archivo de bloqueo y la fecha de modificación; si cambió, no se escribe y se avisa. — Inferido de T4-M |
| Dos ejecuciones a la vez | No se probó | Un candado de archivo. — Inferido |
| Copias de la base | No se probó restaurarlas | Una copia diaria. Cuánto se guardan lo deciden Natalia y Miki, como el plazo de borrado de las grabaciones (P-18). — Inferido |

### Cómo llega la respuesta de Daniel

Un trabajo de `launchd` por calendario no escucha mensajes. Hay tres maneras de que la respuesta llegue — Inferido:
1. **En el ensayo y al inicio del piloto,** se responde en el propio equipo, como en el PR #18.
2. **Desde el teléfono, sin servidor:** en cada ejecución, el agente consulta el canal con la credencial de su propio usuario de canal, guardada como las demás claves. Depende de qué canal se elija (HPP). Con WhatsApp probablemente no sirve, porque su API para empresas entrega los mensajes por *webhook*. — Por confirmar
3. **Desde el teléfono, al instante:** una entrada web pequeña que recibe las respuestas. Es el paso 3a de la ruta de migración.

Por eso la rapidez de (a) es alta para el ensayo y media para aprobar desde el teléfono.

### La vuelta al proceso manual

Basta con detener el trabajo de `launchd`. Daniel sigue como hoy, porque el proceso manual es el oficial hasta la fase 5. — Explícito la regla (MET, «Rapidez sin saltarse fases»); Inferido el mecanismo

## Cómo se aplica la autonomía

La metodología fija las reglas — Explícito (MET, «Autonomía»):
- cuatro etapas: obtener, analizar, decidir y ejecutar;
- cuatro escalones: modo sombra, sugerencia, aprobación previa y ejecución con revisión;
- se sube por tipo de caso, con umbrales fijados antes;
- se baja un escalón ante cualquier cambio de modelo, *prompt*, herramienta o fuente de datos, o ante cualquier incidente;
- pagos, envíos externos y crear programas de fidelidad, siempre con aprobación.

Lo que sigue es una propuesta para T4, a partir de OA y de VP. — Inferido

### Escalón por etapa

| Etapa | Escalón inicial | Cómo se mide para subir | Destino posible |
|---|---|---|---|
| Obtener | Modo sombra: lee los mismos CSV que Daniel, sin efecto | Que lea lo mismo que Daniel en cada ciclo | Ejecución con revisión |
| Analizar | Modo sombra: categoriza en paralelo y se compara con lo que Daniel hizo en su archivo | Coincidencia por tipo de caso, frente al umbral de Miki | Ejecución con revisión, por tipo de caso |
| Decidir | Sugerencia: propone y registra si Daniel la acepta tal cual, la edita o la rechaza | Proporción de aceptadas sin edición, por tipo de caso | Ejecución con revisión, por tipo de caso |
| Ejecutar | No escribe en el modo sombra; después, aprobación previa del lote con `interrupt()` | Escrituras sin incidente y errores sembrados detectados | Ejecución con revisión por excepción, solo para los tipos de caso que la política admita |

VP pedía empezar en modo sombra. — Explícito

### Los controles

| Control | Cómo se implementaría | Qué prueba lo demostraría |
|---|---|---|
| **Política versionada** | Un archivo versionado que fija, por tarea y tipo de caso, el escalón, las cuentas, el destino, los campos y las versiones admitidas de reglas, *prompt*, modelo, herramientas y formato de la fuente. Lo aprueba Miki y se revoca retirándolo | Con la política revocada, nada se escribe |
| **Comprobación antes de cada efecto** | El publicador lee la política justo antes de escribir; el modelo no la ve ni la puede cambiar | Un caso fuera de política no escribe y queda como excepción |
| **Identidad escritora separada** | Dos usuarios del sistema. El del agente corre el orquestador y el núcleo, lee con la identidad lectora y escribe solo el estado de LangGraph. El del publicador, un proceso aparte, es el único que puede leer la credencial escritora; escribe el archivo de trabajo y el diario de efectos. Con un solo proceso y un solo usuario, la separación sería solo de código | El proceso lector intenta escribir y falla por permisos |
| **Interruptor de parada** | Una marca que el publicador comprueba antes de cada efecto, más detener el trabajo de `launchd`. La parada definitiva es quitarle el permiso a la identidad escritora | Con la marca activa, el lote en curso se detiene antes de escribir |
| **Bajada automática** | La política guarda las huellas de las reglas, del *prompt*, del modelo, de las versiones y del formato de la fuente. Si alguna no coincide, o si hay un incidente, el tipo de caso afectado baja un escalón | Cambiar una regla, una columna del CSV o una versión baja el escalón |
| **Compuerta** | `interrupt()` pide la aprobación mientras el escalón sea aprobación previa. En el último escalón, solo se detienen los casos fuera de política; la decisión de no detener la toma el código | Las pruebas del PR #18, repetidas con la política |
| **Contra la aprobación por inercia** | Errores sembrados en las excepciones y en una muestra periódica de lo que se escribió sin aprobación individual; evidencia por fila; límite de aprobaciones | Daniel detecta los errores sembrados |

**Qué es un incidente.** Una verificación que falla después de escribir, un error que encuentra Daniel o un efecto incierto. — Inferido

**Una diferencia que decide Miki.** AM pide volver al modo sombra ante un cambio de reglas, *prompt* o modelo (prueba 6), que es más estricto que bajar un escalón (MET). Miki decide cuál aplica al fijar los umbrales (P-13). — Explícito las dos reglas

**Otras precisiones:**
- **La identidad escritora del archivo en Drive** depende de quién es el dueño del libro y de qué permisos concede (P-27, P-30). Nunca es la cuenta de Daniel. — Por confirmar
- **El canal de aprobación** lleva solo una referencia al lote, sin movimientos ni cifras (VP, «Riesgos que la propuesta no menciona»). — Explícito
- **Qué canal.** Daniel pidió poder escribirle desde el teléfono, y mencionó su asistente o un chat de WhatsApp [S 35:42–36:00]. El canal está por decidir (HPP). — Explícito

## Diagrama: la opción recomendada

Responde qué piezas tendría la opción (a) y dónde actúa cada control. Las piezas salen de este dictamen, de HPP y de AM. Muestra el último escalón; al inicio, Daniel aprueba cada lote. El dibujo es Inferido.

```mermaid
flowchart LR
    subgraph client ["Personas"]
        daniel["Daniel, aprueba según el escalón"]
    end
    subgraph gateway ["Entrada"]
        lanzador["launchd del sistema (falta E-14)"]
        canalAprobacion["Canal de aprobación por decidir"]
    end
    subgraph service ["Agente de Finanzas en local"]
        orquestador["Orquestador LangGraph"]
        nucleoReglas["Núcleo de reglas, identidad lectora"]
        explicador["Explicador de casos ambiguos"]
        controlPolitica["Control de política y parada"]
        publicador["Publicador, identidad escritora"]
    end
    subgraph datastore ["Datos locales"]
        carpetaCsv["Carpeta de CSV (falta P-26)"]
        tablaReglas["Tabla de reglas (falta P-34)"]
        politica["Política versionada (falta P-13)"]
        estadoSqlite["SQLite: estado del lote"]
        diarioEfectos["Diario de efectos"]
        llavero["Llavero del publicador"]
        archivoTrabajo["Archivo de trabajo (falta P-27)"]
    end
    subgraph external ["Servicios externos"]
        proveedorModelo["Proveedor del modelo (falta P-03)"]
    end
    daniel <-->|"Aprueba o revisa"| canalAprobacion
    lanzador -->|"Inicia por horario"| orquestador
    canalAprobacion -->|"Entrega la respuesta"| orquestador
    orquestador <-->|"Normaliza y categoriza"| nucleoReglas
    nucleoReglas -->|"Lee los movimientos"| carpetaCsv
    nucleoReglas -->|"Aplica las reglas"| tablaReglas
    orquestador <-->|"Pide explicar lo ambiguo"| explicador
    explicador -.->|"Envía solo el caso"| proveedorModelo
    orquestador -->|"Guarda el estado"| estadoSqlite
    orquestador -->|"Pide permiso de escribir"| controlPolitica
    controlPolitica -->|"Lee escalón y versiones"| politica
    controlPolitica -->|"Autoriza el efecto"| publicador
    publicador -->|"Lee su credencial"| llavero
    publicador -->|"Escribe lo permitido"| archivoTrabajo
    publicador -->|"Registra lo escrito"| diarioEfectos
```

## Ruta de migración si hace falta operar siempre encendido

**Cuándo haría falta** — Inferido:
- que Miki exija operar con el equipo apagado;
- que T6 y T9 necesiten seguimientos que no esperen a que se encienda el equipo;
- que aprueben varias personas desde distintos lugares, o que Daniel quiera respuestas al instante.

Hoy no hay una decisión así: según E-14, lo local corre en el escritorio. — Explícito

| Paso | Qué cambia | Qué no cambia | Condición |
|---|---|---|---|
| 1. Estado en PostgreSQL | `SqliteSaver` pasa a `PostgresSaver` (`langgraph-checkpoint-postgres` 3.3.0, MIT). La documentación recomienda PostgreSQL para producción | El grafo, el núcleo, la política y las pruebas | Repetir las pruebas del PR #18 sobre PostgreSQL (VP, «La orquestación») |
| 2. Servidor de la empresa | `launchd` pasa a ser el programador del servidor, y el llavero, el gestor de secretos de la empresa | El código del agente | E-14: servidor y responsable; P-30 y P-32 |
| 3a. Servicio propio | Una entrada web pequeña que recibe las respuestas del canal, y un trabajador que ejecuta los lotes | Todo lo anterior | Sin licencias nuevas; necesita el apoyo de Fabián |
| 3b. Agent Server | Colas, programaciones y API ya hechas | El grafo de LangGraph se despliega tal cual | Plan Enterprise o licencia de LangSmith (D-AS); en la nube de LangSmith, P-03 |
| 3c. Dentro del ERP | El agente se conecta por el MCP de la plataforma | Las reglas y la política, que viven fuera del código del ERP | P-29 y la capacidad del equipo de Fabián (R5) |

— Explícito las versiones y condiciones citadas (D-LG, D-AS, VP); Inferido la secuencia

## Hermes, reevaluado

**Lo que se decidió antes.** Hermes quedó fuera del piloto el 2026-12-11 por decisión de alcance, no por una revisión técnica (SD; HPP, principio 7). Natalia pidió reevaluarlo el 2026-12-15. — Explícito

**Lo que hace bien.** — Explícito (D-HER)
- Licencia MIT.
- Una pasarela de mensajería con más de veinte plataformas, entre ellas WhatsApp, Telegram y Slack.
- Tareas programadas, incluso sin modelo.
- Varios proveedores de modelos.
- Un modo de aprobaciones manual que niega lo que no se responde a tiempo.

**Por qué no se recomienda para el camino de escritura financiera:**

| Motivo | Hecho verificado el 2026-12-15 | Criterio que afecta |
|---|---|---|
| Sus reglas no son fijas | El agente crea, reescribe y borra sus propias *skills*, incluso en carpetas externas si tiene permiso de escritura. El control que revisa esas escrituras está apagado por defecto (D-HER) | 7: un cambio de *prompt* o de herramienta debe bajar un escalón (MET), y aquí el cambio es parte de su funcionamiento normal |
| Su memoria viaja en cada sesión | Sus dos archivos de memoria se inyectan en las instrucciones del sistema al empezar cada sesión (D-HER) | 5 y P-03: lo que recuerde de Finanzas llegaría al proveedor del modelo en cada sesión |
| En modo local no hay aislamiento | La terminal local corre sobre el equipo, sin aislamiento. Su propia guía recomienda Docker o SSH en equipos de trabajo, y dentro de Docker desactiva la revisión de comandos peligrosos (D-HER) | 4 y 5: decide qué ejecuta y puede escribir código para calcular |
| Avisos de seguridad | Al menos catorce CVE publicados en 2026, tres de severidad alta. El último aviso alto, del 2026-12-02, permitía a un usuario admitido en el chat ejecutar comandos en el equipo (D-GHSA). Para comparar: los paquetes de (a) tienen seis avisos de severidad media en 2026, todos corregidos en versiones anteriores a las del PR #18 | 5 y 6 (RG-12) |
| Ritmo de cambios | Pasó de la v1.0.0 a la v1.0.4 en seis días, con versiones *canary* casi diarias (D-HER). LangGraph también cambia a menudo: cuatro versiones entre el 2026-12-08 y el 2026-12-12 (PyPI) | 6 y 7: en las dos, cada actualización baja un escalón. Con Hermes, además, cambia el comportamiento del agente, no solo una biblioteca |
| Es otra plataforma | Agente generalista con su propio entorno, memoria, canales y claves | 6: Daniel pidió que no fuera una plataforma totalmente diferente [S 49:47–50:10] |

— Explícito los hechos; Inferido el efecto en cada criterio

**Conclusión.** Configurado para cumplir los criterios 4, 5 y 7, Hermes queda sin terminal, sin memoria, sin *skills* que cambien y sin pasarela. Es decir, como un script, pero con una plataforma más que mantener. — Inferido

**Condiciones en que se reconsideraría:**
1. **Para tareas abiertas y sin datos de la empresa,** como investigar documentación pública o preparar borradores. Natalia decide si se agrega, porque el proyecto no lo incorpora por iniciativa propia (HPP, principio 7).
2. **Para el camino de Finanzas,** todas estas señales a la vez:
   - una configuración que deje las *skills* inmutables y apague la memoria persistente, documentada por el proyecto;
   - un canal de versiones estable, con publicaciones espaciadas;
   - un periodo de varios meses sin avisos de severidad alta;
   - pasar en `laboratorio/` las mismas pruebas que la opción (a): pausa y reanudación, escritura en el Excel y las pruebas de credenciales de [ACC](../../../05-orquestacion/acceso-del-agente.md).
3. **En cualquier caso,** aislado en Docker o en otra máquina, sin variables del equipo dentro del contenedor y con aprobaciones manuales que nieguen lo que no se responde.
4. **Con P-03 resuelta** para cada proveedor que use, incluidos los de sus herramientas, y con la aprobación de Miki.

— Inferido; la condición 3 sigue la guía de uso en equipos de trabajo (D-HER)

## Los ocho criterios de la recomendación

Aplicados a la opción (a), con la (b) como respaldo.

| # | Criterio | Resultado | Evidencia | Condición o motivo |
|---|---|---|---|---|
| 1 | Acceso | Con condiciones | Una identidad de servicio por cuenta, nunca la sesión de Daniel ([ACC](../../../05-orquestacion/acceso-del-agente.md)); el ensayo no usa accesos reales | P-05 ampliada al agente, P-30, P-31 y P-32 |
| 2 | Integración | Con condiciones | Fabián dijo que T4 es local y sin despliegue (HPP, «Vía de cada proceso según Fabián»), y planteó una aplicación sencilla en el escritorio como una salida posible [R 01:04:14] | P-04, P-29 y P-40, por R8 |
| 3 | Datos | Con condiciones | Formato del CSV inferido; reglas vigentes sin recibir (VP, criterio 3) | P-26, P-27 y P-34 |
| 4 | Cálculo | Cumple en el diseño; pruebas pendientes | Las tablas de decisión irían en código; el modelo no calcula ni escribe | Pruebas del núcleo con los casos de T4-M, incluida la deduplicación entre lotes |
| 5 | Seguridad | Con condiciones | Claves fuera del modelo; trazas apagadas en el PR #18; lector y escritor como procesos y usuarios separados; avisos de LangGraph corregidos | P-03; probar el cifrado del estado y el llavero sin nadie delante; permisos de los archivos del estado y del diario; las pruebas previas de [ACC](../../../05-orquestacion/acceso-del-agente.md) |
| 6 | Operación | No cumple todavía | E-14 dice que lo local corre en el escritorio, pero no en qué equipo ni quién lo opera; no hay suplente | Equipo de la empresa con usuarios de servicio, responsable y suplente (E-14, P-41). Si el equipo es personal, no cumple (RG-13) |
| 7 | Autonomía | Con condiciones | Escalón inicial en modo sombra; compuerta `interrupt()`; política versionada; bajada automática; interruptor | Umbrales de Miki (P-13, P-19); aprobación de la política, que cambia la regla de aprobar toda escritura |
| 8 | Prueba mínima | Con condiciones | Pausa y reanudación: pasa, con destino SQLite (PR18). Escritura en el Excel: sin ejecutar | Ejecutar la prueba de escritura con el libro ficticio y abrir el resultado en Excel |

## Riesgos de la recomendación

| Riesgo | Control |
|---|---|
| El equipo apagado o sin el servicio activo detiene el trabajo | `launchd` cubre el reposo (D-LD), no el apagado; si no basta, la ruta de migración |
| LangGraph cambia de versión a menudo, y la prueba usó versiones ya superadas | Versiones fijadas; cada actualización repite las pruebas y baja un escalón |
| Avisos de deserialización en el estado guardado de LangGraph (D-GHSA) | Versiones corregidas; el archivo del estado, escribible solo por el usuario de servicio del agente |
| El estado y el destino no forman una sola transacción (PR18) | Diario de efectos y relectura del archivo; cómo se hace en el Excel está por confirmar |
| Filas repetidas entre lotes con CSV acumulados | Deduplicación en el núcleo (R-005 a R-007, C-12) |
| Daniel tiene el libro abierto o lo edita durante la ejecución | Comprobar bloqueo y fecha de modificación antes de escribir (K-03, C-10, C-11) |
| La identidad escritora termina siendo la cuenta de Daniel por comodidad | Prohibido por diseño; sin identidad propia no hay escritura (P-27, P-30) |
| El modelo recibe más datos de los que P-03 permita | Lista cerrada de campos por caso; prueba de que el modelo no recibe credenciales ([ACC](../../../05-orquestacion/acceso-del-agente.md)) |
| Mantener LangGraph cuesta más de lo que aporta (RG-12) | Pasar a la opción (b), con el mismo núcleo y el mismo publicador |

— Inferido, salvo las fuentes citadas

## Condiciones

| Condición | Pregunta | Responsable |
|---|---|---|
| Modelo de T4 validado, con reglas, libro y CSV | P-34, P-27, P-26, P-38 | Daniel |
| Línea base, y la ruta D como alternativa | P-09 | Daniel |
| Ruta de T4 | P-40 | Fabián y Miki |
| Entorno restringido para datos reales, proveedor del modelo y trazas | P-03 | Miki; Daniel informa su herramienta |
| Umbrales, política y aprobador suplente | P-13, P-19, P-41 | Miki |
| Equipo de la empresa, usuarios de servicio y responsable | E-14 | Fabián; Miki nombra |
| Identidades, gestor de secretos y cuentas autorizadas | P-30, P-32; P-05 ampliada al agente | Miki; Fabián para el ERP y los secretos |
| Canal de aprobación | Por decidir (HPP) | Miki y Daniel |
| Prueba de escritura en el Excel | — | Natalia crea el libro ficticio |
| Revisión técnica de este dictamen | — | Fabián |

## Qué cambia en la propuesta

**En este cambio:**
- **[Herramientas por proceso](../herramientas-por-proceso.md):**
  - «En dos minutos» recoge la propuesta de Natalia de unir las rutas A y C de T4, con P-40 todavía abierta;
  - la tabla de herramientas del primer ensayo recoge la recomendación, con `launchd` como disparo y la opción (b) como respaldo;
  - Hermes queda reevaluado;
  - la tecnología se agrega a lo que falta decidir.
- **[Acceso del agente por cuenta](../../../05-orquestacion/acceso-del-agente.md):** documento nuevo, con la vía, la identidad, el código de verificación y quién autoriza, cuenta por cuenta.

**Por alinear cuando se decida, fuera de este cambio:**
- HPP, principio 1 y «Qué no se automatiza», y AM, pieza 2, si Miki aprueba la política;
- AM, «Dónde puede vivir», y la sección 7 de la [propuesta agéntica](../propuesta-agentica.md);
- P-05, para incluir la identidad de servicio del agente.

La bitácora y las preguntas abiertas las actualiza otra sesión.

## Validación

Pendiente:
- Fabián revisa las opciones, la ruta de migración y el ejecutor.
- Miki decide P-03, los umbrales, la política y quién opera.
- Daniel revisa lo que cambia en su forma de trabajar: el canal y la revisión por excepción.
