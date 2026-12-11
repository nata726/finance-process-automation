# Bitácora

Registro cronológico de sesiones de trabajo, decisiones y pendientes.
Las entradas más recientes van al final.

---

## 2026-12-09 — Sesión de arranque

**Participantes:** Natalia

**Objetivo planteado:** automatizar funciones del rol de Project Manager en
InflightLLC, con un enfoque de ingeniería responsable y documentación completa de
todo el proceso, priorizando el rigor sobre la rapidez.

**Alcance acordado para empezar:** solo las tareas que en la reunión de arranque
se relacionan con Daniel y Natalia. El resto de temas de la reunión queda fuera
por ahora.

**Decisiones:**

- La documentación es, por ahora, de uso interno de Natalia y Daniel. Por eso
  se escribe en español, como notas de trabajo en Markdown dentro de esta
  carpeta. Si más adelante la leen otras personas de la empresa, se revisarán
  el idioma, el formato y el lugar de publicación.

**Propuestas (pendientes de confirmar):**

- Estructura de carpetas descrita en el `README.md`.
- Método por fases: contexto → proceso actual → requisitos → diseño → riesgos y
  controles → implementación → validación.

**Pendientes:**

- [x] Incorporar la reunión de arranque como fuente (`docs/01-contexto/`). Ver
      la entrada siguiente.
- [x] Extraer de la reunión las tareas de Natalia y Daniel, separando lo dicho
      explícitamente de lo inferido. Ver la entrada siguiente.
- [x] Definir quién más leerá esta documentación → solo Natalia y Daniel por
      ahora.

---

## 2026-12-09 — Análisis de la reunión de arranque y método de trabajo

**Participantes:** Natalia

**Qué se hizo:**

- Se analizó la transcripción completa de la reunión del 2026-12-09, de 12:15 a
  13:26: 25 páginas con el acta automática y la transcripción.
- Se crearon estos documentos:
  - [ficha de la reunión](01-contexto/2026-12-09-reunion-arranque.md);
  - [actores](01-contexto/actores.md);
  - [glosario](01-contexto/glosario.md);
  - [preguntas abiertas](01-contexto/preguntas-abiertas.md);
  - [inventario de tareas](02-entendimiento/inventario-de-tareas.md);
  - [guía de observación](02-entendimiento/guia-observacion-daniel.md);
  - [restricciones y criterios](03-restricciones-y-riesgos/restricciones-y-criterios.md);
  - [riesgos iniciales](03-restricciones-y-riesgos/riesgos-iniciales.md);
  - [metodología](00-metodologia.md).

**Decisiones:**

- **«Funciones de PM» = el trabajo de Daniel en Finanzas** (lo confirmó
  Natalia). El desarrollo de *project management* del equipo técnico queda
  fuera.
- **Se adopta el método por fases** con modelado explícito (proceso, datos,
  reglas y control), una condición de salida por fase y una ficha de producto
  para cada entrega. Natalia lo pidió así: entendimiento profundo, ingeniería
  de modelado y productos sólidos que pueda explicar, sin renunciar a la
  rapidez.
- **La documentación se organiza en un expediente por tarea**
  (`docs/tareas/Tn-nombre/`) más unos documentos comunes.
- **La transcripción original no se copia a esta carpeta.** Es la opción más
  conservadora hasta que se decida dónde guardarla (P-01).
- Convenciones:
  - marca de tiempo en cada afirmación;
  - etiquetas *Explícito*, *Inferido* y *Por confirmar*;
  - ninguna cifra financiera;
  - diagramas en Mermaid.

**Pendientes:**

- [x] P-01: decidir dónde se guarda la transcripción original → copia local
      en `fuentes/`, que nunca se versiona (ver la entrada siguiente).
- [x] P-02: confirmar la hora de la sesión de observación con Daniel → hoy,
      2026-12-09, a las 15:00 (ver la última entrada).
- [ ] Hacer la sesión de observación con la
      [guía](02-entendimiento/guia-observacion-daniel.md).
- [ ] Daniel valida el inventario de tareas después de la sesión (condición
      para salir de la fase 1).
- [ ] Natalia revisa la metodología y la ficha de la reunión.
- [ ] P-04: acordar con Fabián qué parte de T4 y T5 cubre el módulo de gastos.

---

## 2026-12-09 — Ubicación de las fuentes originales

**Participantes:** Natalia

**Decisión (P-01):** las fuentes originales se guardan en una copia local
dentro del proyecto, en `fuentes/`. Esa carpeta nunca se versiona.

- Se copió la transcripción de la reunión de arranque a
  `fuentes/2026-12-09-reunion-arranque-transcripcion-notta.pdf`. Es idéntica al
  original, que sigue en Descargas.
- `fuentes/` está en `.gitignore`. Así queda fuera de cualquier repositorio en
  cuanto la carpeta se convierta en uno.
- Permisos restringidos: solo la usuaria del equipo puede abrir la carpeta y el
  archivo.
- Se comprobó que la carpeta Documentos no se sincroniza con iCloud, así que la
  copia no sale del equipo.
- La documentación sigue sin contener cifras. Cita la fuente por marca de
  tiempo.

---

## 2026-12-09 — Control de versiones y preparación de la sesión con Daniel

**Participantes:** Natalia

**Decisiones:**

- **Control de versiones con git**, en la rama `main`.
  - `fuentes/` y los archivos del sistema quedan excluidos en `.gitignore`.
  - La configuración local de herramientas queda fuera del repositorio.
- **La sesión de observación con Daniel se adelanta a hoy, 2026-12-09, a las
  15:00.** En la reunión de arranque se había planteado para el 2026-12-10.
- **La sesión se graba**, si Daniel da su consentimiento al empezar.
  - La grabación y su transcripción se tratan como fuente confidencial.
  - Solo se guardan en `fuentes/`.
  - A la documentación pasa solo la descripción del proceso, sin cifras y
    citada por marca de tiempo.
  - Ver la [guía de observación](02-entendimiento/guia-observacion-daniel.md).

**Pendientes:**

- [x] Hacer la sesión grabada con Daniel (se hizo el 2026-12-09, 15:24–16:34).
- [x] Guardar la transcripción en `fuentes/` y analizarla (2026-12-10).

---

## 2026-12-09 — Investigación de métodos y ajustes a la metodología

**Participantes:** Natalia

**Qué se hizo:**

- Se investigaron métodos con fuentes primarias (estándares, artículos
  revisados por pares y documentación oficial) en cuatro frentes:
  - observación y modelado de procesos;
  - modelado de reglas y cálculos;
  - qué automatizar y con qué controles;
  - *skills* y MCP.
- El informe completo se guarda localmente, fuera del repositorio, porque cita
  documentación de proveedores. Las fuentes principales están en
  [Fundamentos](00-metodologia.md#fundamentos).

**Decisiones (Natalia aprobó incorporar las recomendaciones):**

- [Metodología](00-metodologia.md):
  - «Reproduce casos reales» pasa a significar acertar en un periodo histórico
    reservado, con umbrales fijados antes, y se distingue fidelidad de
    precisión.
  - Cada tabla de decisión declara su política de resolución y tiene una regla
    por defecto «SIN CLASIFICAR → revisión manual».
  - Se adopta el principio «el lenguaje orquesta y explica; el código calcula».
    La consistencia de la capa de lenguaje se mide con `pass^k`.
  - En la fase 4, quien acepta es distinto de quien construye: Daniel ejecuta
    los casos de aceptación y Fabián revisa el código.
  - Se añaden la autonomía por etapa y por escalones, la línea base
    triangulada, los dos entornos de datos y la auditoría de la *skill* en
    siete pasos.
  - Se mantiene Mermaid, limitado al subconjunto básico de BPMN y revisado con
    las 7PMG.
- [Guía de observación](02-entendimiento/guia-observacion-daniel.md):
  - Los tiempos de la sesión de hoy no son línea base.
  - Se añade un sondeo final sobre decisiones concretas.
  - El consentimiento se confirma también por escrito.
  - Se congela la *skill* el mismo día que llegue.
  - La transcripción se analiza en un plazo de 48 horas.
  - T1 y T2 se observan en vivo el lunes 14 y el martes 15.

**Pendientes:**

- [ ] P-18: plazo de borrado de las grabaciones.
- [ ] P-19: umbrales de fidelidad, de aceptación y de validación en paralelo
      (Miki).
- [ ] P-20: versión del protocolo MCP del servidor del ERP (Fabián).
- [ ] Observar en vivo T1 (lunes 2026-12-14) y T2 (martes 2026-12-15).

---

## 2026-12-10 — Flujo de git y colaboración en GitHub

**Participantes:** Natalia

**Fuentes:**

- Anuncio de Fabián sobre el flujo de git del equipo (2026-12-10).
- Guía [Development workflow](https://inflightllc-team.atlassian.net/wiki/x/AQCH), versión 2.
- Documentos del equipo sobre ramas, commits y pull requests, entregados por Natalia.
- Plantilla de pull request del repositorio de infraestructura, en su versión limpia.

**Decisiones:**

- **Los commits se hacen solo cuando hace falta** y siempre con la
  autorización explícita de Natalia, cada vez. Lo decidió Natalia el
  2026-12-09.
- **El repositorio adopta el flujo del equipo técnico**, según
  [CONTRIBUTING.md](../CONTRIBUTING.md):
  - nunca un commit en `main`;
  - una rama por cambio;
  - pull requests pequeños con dos revisores, de los que al menos uno aprueba;
  - un cambio está terminado solo después del merge.
  - Lo validó Natalia el 2026-12-10.
- **Adaptaciones para documentación:**
  - mensajes en Conventional Commits, con el tipo en inglés y la descripción
    en español, en infinitivo;
  - sin ticket de Jira por ahora;
  - squash and merge;
  - la evidencia del PR es la verificación de documentos y el registro de
    validación, nunca capturas con datos.
- **Revisores:** Fabián (líder técnico, convenciones) y Daniel (contenido).
  Daniel aprueba de forma obligatoria cuando un PR cierra la validación de
  un modelo.
- **El repositorio en GitHub es propio y lo administra Natalia.** Se llama
  `finance-process-automation`, es privado y está en su cuenta. Se creó el
  2026-12-10 y queda vacío hasta la primera subida, que hace ella. Lo decidió
  Natalia el 2026-12-10.
- **`automations` no cambia.** Ya tiene versionado el flujo del equipo, así que
  ahí no se instala nada. Lo decidió Natalia el 2026-12-10.
- **Controles locales, no versionados:**
  - impiden commits en `main`;
  - revisan el formato de los mensajes y que no lleven cifras ni líneas de
    coautoría;
  - ejecutan la verificación de documentos antes de cada commit.

**Qué se hizo:**

- Se revisaron las fuentes del equipo. Hay contradicciones (por ejemplo,
  prefijos de rama y método de merge) y huecos. Se aplican reglas
  provisionales y las dudas se recogieron en P-21.
- Se crearon [CONTRIBUTING.md](../CONTRIBUTING.md) y la plantilla de pull
  request en `.github/`.
- La verificación de documentos ahora muestra solo `archivo:línea`, nunca el
  texto encontrado, para poder usarla como evidencia en un PR.
- En [actores](01-contexto/actores.md) se anotó que Fabián es el líder del
  equipo técnico (lo confirmó Natalia el 2026-12-10).

**Pendientes:**

- [ ] P-21: dudas del flujo de git (Fabián).
- [x] P-22: ticket o épica de Jira para este trabajo. Hay ticket: IFCORE-619 (2026-12-10).
- [ ] P-23: usuarios de GitHub de Fabián y Daniel, y su acceso al repositorio.
- [ ] P-24: avisar a Fabián del problema de la plantilla de PR del
      repositorio de infraestructura.
- [x] Crear el repositorio en GitHub (2026-12-10).
- [ ] Hacer la primera subida (Natalia).

---

## 2026-12-10 — Tarea IFCORE-619 en Jira

**Participantes:** Natalia

**Fuente:** Jira, ticket
[IFCORE-619](https://inflightllc-team.atlassian.net/browse/IFCORE-619), creado
por Fabián el 2026-12-10. Está dentro de la épica
[IFCORE-618 «Finanzas y automatización»](https://inflightllc-team.atlassian.net/browse/IFCORE-618).

**Qué es:**

- Fabián creó la tarea y se la asignó a Natalia. Está en curso, en el sprint
  que termina el 2026-12-18.
- **Objetivo:** convertir en un flujo agéntico la actualización manual de
  gastos en el módulo de finanzas y en los Excel de Finanzas. Daniel lo hace
  hoy cargando archivos de vuelos y de retornos de dinero en su asistente de
  IA, con reglas de negocio que tiene en el contexto de ese asistente.
- **Criterios de aceptación de esta etapa: solo el levantamiento.**
  - Documentar las reglas, los archivos de entrada, los Excel y cada paso
    manual.
  - Validar las reglas con Finanzas como fuente de verdad versionada.
  - Coincide con la fase 1 de la [metodología](00-metodologia.md).

**Decisiones:**

- **Se registra el ticket en el proyecto.** Lo decidió Natalia el 2026-12-10.
- **Se cierra P-22.** Las ramas y los PR llevan la clave `IFCORE-619`, según
  [CONTRIBUTING.md](../CONTRIBUTING.md).

**Qué se hizo:**

- Se actualizaron [CONTRIBUTING.md](../CONTRIBUTING.md), las
  [preguntas abiertas](01-contexto/preguntas-abiertas.md) y el
  [inventario de tareas](02-entendimiento/inventario-de-tareas.md).

**Pendientes:**

- [ ] Confirmar con Daniel si el proceso del ticket es una tarea nueva (T9) o
      una ampliación de T4.
- [ ] Auditar la skill de Daniel. Es la principal fuente de las reglas que
      pide el primer criterio de aceptación.
- [ ] Validar las reglas documentadas con Finanzas (segundo criterio).

---

## 2026-12-10 — Análisis de la sesión de observación y relectura para IFCORE-619

**Participantes:** Natalia

**Fuentes:**

- Transcripción de la sesión de observación con Daniel (2026-12-09,
  15:24–16:34). Natalia confirmó que la sesión se hizo y se grabó.
- Relectura completa de la reunión de arranque. Es el mismo archivo que se
  analizó el 2026-12-09, ahora leído con el enfoque del ticket IFCORE-619.

**Qué se hizo:**

- La transcripción de la sesión se guardó en `fuentes/`, con permisos
  restringidos y la misma huella que el original.
  - Contiene importes y un código de verificación dictado durante una
    llamada; nada de eso pasó a los documentos.
  - El resumen automático de la herramienta no se usa como fuente.
- Se escribió la [nota de la sesión](02-entendimiento/sesiones/2026-12-09-observacion.md):
  - tareas observadas paso a paso;
  - once reglas candidatas;
  - inventario de datos, controles y excepciones;
  - lo que Daniel quiere de la solución;
  - hipótesis separadas.
- Se escribió el [levantamiento de IFCORE-619](02-entendimiento/IFCORE-619-levantamiento.md)
  con lo que ya cubre el criterio 1 y lo que falta. Incluye las reglas del
  módulo de gastos que se mencionaron en la reunión, que el 2026-12-09
  quedaron fuera de alcance.
- [Inventario](02-entendimiento/inventario-de-tareas.md):
  - T4 y T6 tienen ahora lo observado;
  - se añadieron las candidatas T9 (vuelos cancelados y reembolsos), T10
    (transacciones sin recibo), T11 (PO y reembolso de viajes) y T12 (alerta
    de facturas).
- [Preguntas abiertas](01-contexto/preguntas-abiertas.md): se añadieron
  P-25 a P-29.
- [Riesgos](03-restricciones-y-riesgos/riesgos-iniciales.md): se amplió RG-06
  y se añadió RG-13.

**Hallazgos principales:**

- Según lo observado, el ticket cubre T4 (CSV de los bancos y Excel
  financiero), T6 («vuelos») y T9 («retornos de dinero»). — Inferido; lo
  confirman Daniel y Fabián (P-25)
- Parte del trabajo ya lo hacen proyectos del asistente de IA de Daniel, con
  sus reglas en archivos MD que todavía no tenemos. Son la fuente principal del
  criterio 1. — Explícito [S 08:45–09:49], [S 50:29]
- Lo que más pide Daniel: exportar del ERP al Excel las transacciones ya
  categorizadas, y que la solución funcione aunque él no esté. — Explícito
  [S 14:48], [S 52:38]

**Acuerdos de la sesión** (Daniel y Natalia, 2026-12-09):

- **AS-1:** Daniel envía los archivos MD y los «blueprints» de sus tareas como
  material de partida. Natalia estudia el proceso y la arquitectura con los
  accesos que se puedan facilitar. [S 50:29–52:13]
- **AS-2:** Daniel avisa cuando el correo diario de prioridades de Miki traiga
  tareas manuales automatizables. Siguen en contacto, sin hora fija.
  [S 56:58–57:41]

**Pendientes:**

- [ ] Recibir de Daniel los archivos MD y los «blueprints» (AS-1), y
      congelarlos con hash al recibirlos.
- [ ] Estar atenta al aviso de Daniel sobre el correo diario de Miki (AS-2).
- [ ] Pedir a Daniel la plantilla del Excel sin datos (P-27) y un CSV de
      ejemplo sintético por banco (P-26).
- [ ] Enviar a Daniel el consentimiento por escrito: en la transcripción no se
      oye el consentimiento al inicio.
- [ ] Confirmar el alcance del ticket con Daniel y Fabián (P-25) y preguntar a
      Fabián por la exportación del ERP (P-29).
- [ ] Reunión de validación con Finanzas antes del cierre del sprint
      (2026-12-18).

---

## 2026-12-10 — Repositorio único, rama de integración y primeras revisiones

**Participantes:** Natalia

**Decisiones** (todas de Natalia, 2026-12-10):

- **Dos ramas largas:**
  - `dev` es la rama de integración; `main` es la versión estable.
  - Todo cambio entra por pull request a `dev`.
  - De `dev` a `main` se pasa con un pull request al cerrar un hito.
  - Ver [CONTRIBUTING.md](../CONTRIBUTING.md).
- **Un solo repositorio** para la documentación, la investigación de apoyo y el
  laboratorio, que además es la bóveda de Obsidian del proyecto:
  - [`investigacion/`](../investigacion/README.md): plataformas, hipótesis
    técnicas, fuentes externas, pedidos y borradores de modelos;
  - [`laboratorio/facturas/`](../laboratorio/facturas/README.md): la
    exploración técnica de T7 con datos ficticios;
  - lo que se valida pasa a `docs/` por pull request;
  - la investigación no duplica `docs/`: lo que deba cambiar allí se anota en
    [pendientes para la documentación](../investigacion/pendientes-para-documentacion.md).
- **Historia limpia.**
  - Una copia de trabajo paralela subió por error contenido a `main` y abrió
    ramas propias.
  - Se restableció `main` al commit inicial y se borraron esas ramas.
  - Su contenido entró ordenado por el pull request de investigación, con un
    respaldo local de lo original.
- **Configuración del repositorio en GitHub:**
  - rama por defecto `dev`;
  - solo squash and merge;
  - borrado automático de la rama al integrar.
- **Las subidas las ejecuta Natalia** en su terminal; cada commit y cada pull
  request llevan su autorización.

**Qué se hizo:**

- Se abrieron cuatro pull requests apilados en orden cronológico, sin
  revisores todavía (P-23):
  - #2 metodología y guía;
  - #3 flujo de trabajo;
  - #4 sesión y levantamiento;
  - #5 investigación y laboratorio.
- El verificador de documentos ahora revisa también `investigacion/`.

**Pendientes:**

- [ ] P-23: usuarios de GitHub de Fabián y Daniel, invitarlos al repositorio y
      pedirles la revisión.
- [ ] Integrar los pull requests en orden (#2, #3, #4, #5), cada uno con la
      aprobación formal de un revisor.
- [ ] Decidir qué hacer con el pull request #1, cerrado, de la copia paralela:
      sigue visible en GitHub, y solo el soporte de GitHub puede eliminarlo.
- [ ] Revisar con Natalia los
      [pendientes para la documentación](../investigacion/pendientes-para-documentacion.md),
      entre ellos qué es «Conceptos de Abad».

---

## 2026-12-10 — Datos reales para validar, cuentas de acceso y conversación con Fabián

**Participantes:** Natalia; Fabián, por Slack (12:39–12:44)

**Decisiones:**

- **Para validar el modelo se piden los datos reales:** el Excel financiero
  actual y los CSV de los bancos del último periodo.
  - Se comparten solo con Natalia por un canal privado.
  - Se guardan solo en `fuentes/`.
  - No van al repositorio ni a servicios externos; en la documentación queda
    la estructura, sin cifras.
  - Corrige lo anotado antes («plantilla sin datos»). Lo decidió Natalia el
    2026-12-10.

**Aclaración del alcance:**

- Los «retornos de dinero» del ticket son los reembolsos de vuelos cancelados
  (T9). Lo dijo Daniel en la sesión del 2026-12-09; lo recordó Natalia el
  2026-12-10. La expresión no aparece en la grabación, pero el tema sí
  [S 45:01–47:31]. — Explícito
  - P-25 queda respondida en parte: siguen abiertos los «vuelos» (T6) y
    T10–T12.
  - Se quitó la pregunta del mensaje para Daniel.

**Qué dijo Fabián:**

- Daniel trabaja con flujos basados en archivos MD que dependen de otros
  archivos generados en una carpeta. Hay procesos encadenados: algunos
  informes se arman con otros informes ya generados. — Explícito
- Fabián revisará esos flujos para ver qué le falta al MCP. — Explícito
- Si un flujo solo lo necesita Daniel, puede ejecutarse en local. Hay que ver
  qué partes deben ir dentro del ERP y si hace falta una base de datos o basta
  con el agente. Son criterios para la fase de diseño. — Explícito
- Natalia le explicó que, por ahora, sería un flujo externo, con posibilidad
  de conectarlo después, y que primero necesita trazar el proceso para
  modelarlo bien. — Explícito
- Fabián ofreció ayuda para entender los flujos financieros. — Explícito

**Qué se hizo:**

- El [levantamiento de IFCORE-619](02-entendimiento/IFCORE-619-levantamiento.md)
  incorpora tres secciones nuevas:
  - el inventario de cuentas y accesos, sin contraseñas;
  - el contexto del asistente de Daniel que hace falta para la ingeniería
    inversa;
  - un espacio para mejorar el entendimiento: dudas E-1 a E-14, registro de
    aprendizajes y preparación de la reunión de validación.
- Se actualizaron P-26 y P-27.

**Pendientes:**

- [ ] Recibir de Daniel el contexto de cada proyecto de su asistente, el Excel,
      los CSV y el inventario de cuentas.
- [ ] Revisar con Fabián el mapa de dependencias entre flujos e informes (E-13).

## 2026-12-11 — Segmentación de cuentas, propuesta agéntica y navegación en Obsidian

**Participantes:** Natalia

**Decisiones de Natalia:**

- **La propuesta agéntica es una hipótesis por validar.** Las doce tareas siguen en la fase 1, y la metodología solo permite diseñar con el modelo validado. Se presenta a Daniel y a Fabián como enfoque candidato.
- **Alcance de la propuesta:** de T1 a T12.
- **Una nota por cuenta y una por agente,** con propiedades que se pueden consultar en Obsidian.
- **Obsidian: capa de navegación.** No se mueve ningún archivo versionado mientras haya pull requests abiertos.

**Qué se hizo:**

- 19 notas de cuenta en `02-entendimiento/cuentas/`, con segmento, ola, nivel de acceso y fuentes. La tabla de la sección 3 del [mapa de flujos y accesos](02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) enlaza a cada una.
- La [propuesta agéntica](04-propuesta-agentica/propuesta-agentica.md), con 10 notas de agente y un canvas. Cada idea lleva la marca de la reunión o de la sesión donde se propuso.
- El [inicio](00-inicio.md), el [tablero](00-tablero.base) de cuentas y agentes, y las plantillas de cuenta y de agente.
- Pregunta nueva: P-31, la vía para Expedia.

**Pendientes:**

- [ ] Presentar la propuesta a Daniel y a Fabián como hipótesis y anotar sus observaciones.
- [ ] Crear los expedientes por tarea cuando se integren los pull requests abiertos.

**Revisión de la plantilla Persistent-Agent:**

- Natalia pidió evaluar si un «agente persistente», siempre activo y con memoria y programaciones, sirve para el asistente de Daniel. Pidió apertura y una mirada crítica.
- Se revisó la plantilla [Persistent-Agent](https://github.com/langchain-samples/Persistent-Agent) con los [criterios de viabilidad](04-propuesta-agentica/criterios-de-viabilidad.md).
  - Veredicto: viable con condiciones, como catálogo de patrones y no como base de código. Su pieza central es un SDK cerrado, en beta y en la nube ([revisión](04-propuesta-agentica/viabilidad/2026-12-11-plantilla-persistent-agent.md)).
- Se propuso una [arquitectura mínima](04-propuesta-agentica/arquitectura-minima.md): un asistente, herramientas de código, un registro de accesos, un runtime 24/7 y un canal. Es una hipótesis; la elección del lugar donde corre depende de P-03.

**Decisión de Natalia: el agente entra a las páginas para sacar los extractos.**

- Se agrega a la arquitectura mínima un **navegador supervisado** (nivel E), basado en el patrón de «Browser use in Managed Deep Agents» (LangChain, 2026-10-29).
- **Inicio de sesión:** por defecto, el titular inicia sesión y devuelve el navegador al agente. El inicio de sesión automático, con la credencial en un gestor de secretos y escrita por código, solo se usa en cuentas de la empresa autorizadas por Miki.
- **Reglas:**
  - solo navega y descarga;
  - lista blanca de dominios;
  - recorridos grabados que se repiten sin modelo;
  - el modelo no lee las páginas con cifras;
  - nunca se eluden CAPTCHA ni se reenvían códigos.
- Pregunta nueva: P-32, sobre las condiciones de uso de cada banco y el inicio de sesión automático.
- La revisión de la plantilla pasa el navegador de «no se adopta» a «se adopta con condiciones».
- **Análisis de posibilidades del navegador** ([viabilidad](04-propuesta-agentica/viabilidad/2026-12-11-navegador-posibilidades.md)): se evaluaron cuatro escenarios (gestionado, propio, tercero y sin navegador). La recomendación es combinar la vía sin navegador donde exista con un navegador propio que repite recorridos grabados, con el titular iniciando sesión. Pregunta nueva: P-33, sobre si hace falta el extracto oficial en archivo.

