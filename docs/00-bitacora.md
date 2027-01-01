---
tipo: bitacora
estado: documento vivo
vigencia: vigente
---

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
- No todo necesita Docker: según el caso, se pueden generar empaquetados para que ellos lo usen (12:39). — Explícito
- Fabián ofreció ayuda para entender los flujos financieros. — Explícito
- Natalia le preguntó cuánto tiempo tiene para la entrega total de la tarea (12:51). Respuesta: hasta el viernes 2026-12-18, fin del sprint, adelantando lo más posible (lo informó Natalia el 2026-12-11). — Explícito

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

---

## 2026-12-11 — Segmentación de cuentas, propuesta agéntica y navegación en Obsidian

**Participantes:** Natalia

**Decisiones de Natalia:**

- **La propuesta agéntica es una hipótesis por validar.** Las doce tareas siguen en la fase 1, y la metodología solo permite diseñar con el modelo validado. Se presenta a Daniel y a Fabián como enfoque candidato.
- **Alcance de la propuesta:** de T1 a T12.
- **Una nota por cuenta y una por agente,** con propiedades que se pueden consultar en Obsidian.
- **Obsidian: capa de navegación.** No se mueve ningún archivo versionado mientras haya pull requests abiertos.

**Qué se hizo:**

- 19 notas de cuenta en `02-entendimiento/cuentas/`, con segmento, ola, nivel de acceso y fuentes. La tabla de la sección 3 del [mapa de flujos y accesos](02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) enlaza a cada una.
- La [propuesta agéntica](archivo/04-propuesta-agentica/propuesta-agentica.md), con 10 notas de agente y un canvas. Cada idea lleva la marca de la reunión o de la sesión donde se propuso.
- El [inicio](00-inicio.md), el [tablero](00-tablero.base) de cuentas y agentes, y las plantillas de cuenta y de agente.
- Pregunta nueva: P-31, la vía para Expedia.

**Pendientes:**

- [ ] Presentar la propuesta a Daniel y a Fabián como hipótesis y anotar sus observaciones.
- [ ] Crear los expedientes por tarea cuando se integren los pull requests abiertos.

**Revisión de la plantilla Persistent-Agent:**

- Natalia pidió evaluar si un «agente persistente», siempre activo y con memoria y programaciones, sirve para el asistente de Daniel. Pidió apertura y una mirada crítica.
- Se revisó la plantilla [Persistent-Agent](https://github.com/langchain-samples/Persistent-Agent) con los [criterios de viabilidad](04-automatizacion/criterios-de-viabilidad.md).
  - Veredicto: viable con condiciones, como catálogo de patrones y no como base de código. Su pieza central es un SDK cerrado, en beta y en la nube ([revisión](archivo/04-propuesta-agentica/viabilidad/2026-12-11-plantilla-persistent-agent.md)).
- Se propuso una [arquitectura mínima](archivo/04-propuesta-agentica/arquitectura-minima.md): un asistente, herramientas de código, un registro de accesos, un runtime 24/7 y un canal. Es una hipótesis; la elección del lugar donde corre depende de P-03.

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
- **Análisis de posibilidades del navegador** ([viabilidad](archivo/04-propuesta-agentica/viabilidad/2026-12-11-navegador-posibilidades.md)): se evaluaron cuatro escenarios (gestionado, propio, tercero y sin navegador). La recomendación es combinar la vía sin navegador donde exista con un navegador propio que repite recorridos grabados, con el titular iniciando sesión. Pregunta nueva: P-33, sobre si hace falta el extracto oficial en archivo.
- **Hallazgo al releer la reunión de arranque:** para Inflight LLC en EE. UU., la información ya está en el módulo de gastos. La cuenta corriente y las tarjetas llegan por Plaid [R 40:24] y el ERP ya tiene un MCP para conectar un agente [R 01:00:40]. El bloqueo del MVP no es entrar a los bancos: es el acceso de Natalia al módulo y al MCP ([P-05](01-contexto/preguntas-abiertas.md)). El navegador se mantiene para Colombia y para las plataformas. Se le pide a Fabián ese acceso, y a Daniel los correos diarios de Miki [R 01:01:00] y las hojas de 2025 y 2026 [R 32:15].
- **Revisión del diseño del agente persistente de Finanzas** ([viabilidad](archivo/04-propuesta-agentica/viabilidad/2026-12-11-diseno-agente-finanzas.md)): viable con condiciones. Refina la arquitectura mínima con un harness acotado, un control de publicación que revalida antes de escribir y la conciliación de efectos inciertos. Se pidieron cinco ajustes: usar el módulo y el MCP como entrada del MVP, una vista corta del primer ensayo, sacar de `investigacion/` el ZIP que copia toda la investigación, reemplazar una fuente local y usar el SVG en lugar del PNG.

---

## 2026-12-11 — Archivos de Daniel, pedido de Fabián e ingeniería de procesos

**Participantes:** Natalia; Fabián, en una reunión del 2026-12-11 (lo informó Natalia)

**Material recibido de Daniel (AS-1):**

- Cuatro archivos MD, descargados el 2026-12-11. Copia intacta en `fuentes/2026-12-11-daniel-md-finanzas/`, que no se versiona y tiene permisos restringidos. Los originales siguen en Descargas.
- Siglas para citarlos, con la línea: LLC, DV, 36PP y Sales.

| Sigla | Archivo | Huella SHA-256 |
|---|---|---|
| LLC | `LLC Finance Workspace - Blue Print.md` | `04da7e426f9ffa9e4026441448ba36f4cf69d7104af81a565720c38a1fc9d9d4` |
| DV | `Droneview_Transaction_Categorization_Task_Guide.md` | `4e4939bce861c4d292da0b871d67ab242755759f0c99164838b690cbd93a2c3f` |
| 36PP | `36PP -  Financial Department BLUEPRINT.md` | `6ed8ce6aca27c39e244bcd8f938c149b7a1ab560743b5e969e2bb3061d1ff391` |
| Sales | `InFlight_Sales_Blueprint.md` | `cd492fd095af71c7a6bd073f0b4147cc9af914a5e4753f0124c38e29db3dbad1` |

**Qué pidió Fabián:** es indispensable tener claridad de los procesos; hace falta una ingeniería detallada sobre ellos, lo antes posible. — Explícito (Natalia, 2026-12-11)

**Revisión de los archivos, punto por punto (decisiones de Natalia del 2026-12-11):**

1. **Un blueprint por espacio de trabajo o por entidad, no un proyecto por tarea** [LLC L3–L7], [36PP L1–L4], [DV L1–L10], [Sales L11–L18]. — Explícito. Corrige lo anotado en el levantamiento a partir de [S 08:45–09:49]. Aprobado.
2. **Las reglas de T4 que mandan están en una *skill*:** un motor común y un archivo de reglas de Inflight, `rules/inflight.json`, que no llegaron. Si el MD y ese archivo no coinciden, manda el archivo [LLC L60–L68]. — Explícito. Aprobado: se le piden a Daniel.
3. **Ningún archivo trae el procedimiento de T6 ni el de T9.** — Explícito. Decisión: pedir el material y, si no está escrito, una sesión corta solo de T6 y T9, grabada.
4. **T4 en Inflight hoy:** Daniel exporta cada pocos días los CSV de dos cuentas, una tarjeta y una cuenta corriente [LLC L109]; se incorporan en un archivo de trabajo separado, que es una copia del libro maestro [LLC L74, L116]; después, Daniel copia los datos al archivo de trabajo principal [LLC L309], que es el libro maestro [LLC L32]. — Explícito. Aprobado.
   - Cómo y cuándo hace esa copia: Por confirmar con Daniel.
5. **El algoritmo de T4, según el MD:** firma, corte, exclusión del día en curso y de lo pendiente, y toda línea del banco se importa; la categoría sale en cascada: reglas fijas, historial, palabras clave, categoría del banco y, si nada aplica, revisión [LLC L72–L80, L96, L137, L153]. — Explícito en el MD; su vigencia se confirma contra el archivo de reglas. Aprobado.
6. **Las reglas candidatas RC-1 a RC-11 frente a los archivos:** se presentó el contraste; falta registrar la decisión.

**Decisiones de Natalia sobre la ingeniería de procesos:**

- **Alcance:** un mapa de los nueve procesos que describen los archivos y la ingeniería completa de T4 de Inflight; T6 y T9, con lo observado.
- **Dónde:** en `docs/`, según la [metodología](00-metodologia.md), y en FigJam, para presentárselo a Fabián.
- **Plazo:** lo antes posible.

**Qué se hizo:**

- Expedientes de la fase 1 de [T6](procesos/4-puntos-de-fidelidad/1-entendimiento.md) y de [T9](procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md), en borrador: paso a paso observado, reglas RC-9 a RC-11, huecos marcados «sin material de Daniel», dudas y el guion de la sesión corta. Sin cifras, con los diagramas revisados y las citas contrastadas con la transcripción.
- [Mapa de procesos de Finanzas](02-entendimiento/mapa-de-procesos.md) y expediente de T4 ([entendimiento](procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) y [modelo](procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md)), en borrador. Revisión antes de integrarlos:
  - sin cifras, correos ni menciones a herramientas de IA; las personas que no son Daniel, Miki, Fabián o Natalia van por su rol, y los titulares de las tarjetas, como «titular A», «titular B»;
  - todas las líneas citadas existen en su archivo, y las marcas de tiempo, en la sesión o en la reunión;
  - contrastadas con el texto: las 20 citas que los borradores marcaron para verificar, 8 filas al azar del paso a paso y 4 marcas de la reunión. Se sostienen todas. Un matiz corregido: en la reunión se propuso, no se acordó, que el agente pregunte si un gasto es personal [R 08:42–10:53];
  - diagramas revisados, sin errores; enlaces comprobados.
- Mensaje para Daniel, listo para que lo envíe Natalia: la carpeta del motor de categorización con el archivo de reglas, la guía de categorización, el X-Ray, `ds_vendors.json` y el material de T6 y T9, o la sesión corta.
- La entrega de diseño del agente de Finanzas vuelve a `investigacion/diseno/2026-12-11-agente-finanzas/`; había quedado solo dentro de una copia comprimida, fuera de lo versionado. Trae aplicados los cinco ajustes de la [revisión de viabilidad](archivo/04-propuesta-agentica/viabilidad/2026-12-11-diseno-agente-finanzas.md).
- El verificador de documentos revisa ahora solo lo versionable: lo ignorado por git (`fuentes/` y las cachés) queda fuera. Las copias de la caché daban falsos positivos de cifras y enlaces rotos que bloqueaban los commits. Se comprobó que sigue detectando una cifra y un enlace roto en un archivo de prueba.
- La investigación entregó una lectura de los cuatro archivos y borradores de los modelos de T4 ([lectura](../investigacion/archivo/referencias/lectura-finanzas-daniel.md)). Las huellas que registra coinciden con las copias de `fuentes/`. Se contrastan con los archivos antes de integrarlos.
- Se actualizaron, con lo que traen los archivos, el mapa y los expedientes:
  - el [levantamiento](02-entendimiento/IFCORE-619-levantamiento.md): fuentes, alcance, tabla del criterio 1, cuentas y accesos, contexto del asistente corregido (decisión 1), dudas E-1 a E-13, registro de aprendizajes, preparación de la validación y plan hasta el 2026-12-18, que se adelanta;
  - las [preguntas abiertas](01-contexto/preguntas-abiertas.md): P-03, P-05, P-10, P-25, P-26 y P-27, y seis nuevas, P-34 a P-39;
  - el [inventario de tareas](02-entendimiento/inventario-de-tareas.md): lo que dicen los archivos de T2, T4, T6, T9, T10, T11 y T12; las candidatas T13 a T16 y las variantes de T4, por confirmar.
- Las citas nuevas se contrastaron con los archivos de Daniel.
- **Revisión de la capa de Obsidian:**
  - los cuatro lienzos son válidos y no apuntan a archivos inexistentes;
  - los tableros, las propiedades y los enlaces son correctos;
  - la configuración de Obsidian sigue fuera de git.
  - El [tablero](00-tablero.base) tiene una vista nueva, «Expedientes y mapa de procesos», y el [inicio](00-inicio.md), una tabla viva de expedientes por tarea y el enlace al tablero de la investigación.
  - Dos ajustes de la configuración local, para Natalia: el complemento Sync está activado, aunque sin una bóveda remota configurada, y `fuentes/` no está excluida, así que sus originales aparecen en las búsquedas.

**Pendientes:**

- [ ] Enviar el mensaje a Daniel (Natalia).
- [x] Revisar e integrar el mapa de procesos y el expediente de T4 (2026-12-11).
- [ ] Revisión de Natalia del mapa y de los expedientes; después, validación de Daniel.
- [ ] Registrar la decisión del punto 6 e integrar los puntos 7 a 14 de la revisión.
- [x] Actualizar el levantamiento, las preguntas abiertas y el inventario de tareas (2026-12-11).
- [ ] Confirmar con Natalia el plan ajustado hasta el 2026-12-18 (sesión corta de T6 y T9, presentación del mapa a Fabián).
- [ ] Actualizar las notas de cuenta que cambian con los archivos: cuenta corriente y tarjetas de Inflight LLC, Excel financiero y ERP.
- [ ] En Obsidian (Natalia): desactivar el complemento Sync mientras P-03 siga abierta, y añadir `fuentes/` a los archivos excluidos.
- [ ] Decidir si los borradores de T4 de la investigación pasan a «usado», ahora que el modelo de T4 está en `docs/`.
- [x] Llevar a FigJam la cadena de procesos y T4 por roles: secciones 7 y 8 del [tablero](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=10-455) (2026-12-11).
- [ ] Contrastar la lectura de la investigación con los archivos de Daniel.

---

## 2026-12-11 — Organización del repositorio con una sola responsable

**Participantes:** Natalia

**Decisión de Natalia:** por ahora solo ella maneja el repositorio. Fabián y Daniel todavía no tienen acceso en GitHub (P-23), así que nadie más puede revisar ni aprobar los PR.

**Lo que esto cambia** (detalle en [CONTRIBUTING.md](../CONTRIBUTING.md), «Modo actual: una sola responsable»):

- Natalia revisa cada PR antes de integrarlo; GitHub no permite aprobar un PR propio.
- Daniel y Miki validan el contenido fuera de GitHub, y su validación se registra en esta bitácora.
- No se apilan PR: cada rama sale de `dev` actualizada y su PR se integra antes de abrir el siguiente.
- Se integra con merge commit, que conserva cada commit en `dev`. Con PR apilados, el squash obliga a reconciliar cada PR de la cadena.

**Situación de partida:**

- `dev` y `main` siguen en el commit inicial.
- Siete PR abiertos y apilados (#2 a #8), más los tres commits de la ingeniería de procesos. La cadena es lineal: cada rama contiene a la anterior.
- El repositorio es privado, en el plan gratuito: GitHub no permite proteger ramas, y solo está activado el squash.
- Se guardaron dos respaldos locales, fuera del repositorio: el de la fusión del 2026-12-10, que estaba en una carpeta temporal, y uno completo de todas las ramas antes de integrar.

**Revisión antes de integrar:**

- **Historial:** en los 17 commits de la cadena no entró ningún archivo local ni binario con datos, y ninguna línea agregada trae cifras reales, claves ni menciones no permitidas. La única coincidencia es un importe de prueba del portal ficticio del laboratorio.
- **PR #2 a #8:** sus descripciones están limpias, cubren todos sus commits y se podían integrar sin conflictos.
- **Estado final:** el verificador de documentos sin fallos y los diagramas sin errores.

**Qué se hizo** (autorizado por Natalia):

- En la configuración del repositorio se activó el merge commit y se desactivó el squash.
- Se abrió el PR #9 con la ingeniería de procesos, y se integraron en orden los PR #2 a #9 con merge commit. GitHub cambió sola la base de cada PR a `dev`, y no hubo conflictos.
- `dev` queda con 18 commits de contenido y 8 merges. No quedan PR abiertos, y en GitHub solo existen `dev` y `main`.
- Se borraron las ramas locales integradas y el stash del 2026-12-10, que queda en el respaldo.
- Este PR pone al día el [README](../README.md), el índice que se ve en GitHub: el mapa de procesos, los expedientes, las candidatas T13 a T16 y el modo de una sola responsable.

**Pendientes:**

- [x] Activar el merge commit en la configuración del repositorio (2026-12-11).
- [x] Abrir el PR de la ingeniería de procesos e integrar la cadena en orden: #2 a #9 (2026-12-11).
- [x] Borrar las ramas locales ya integradas y el stash del 2026-12-10, que quedó en el respaldo (2026-12-11).
- [ ] Llevar `dev` a `main` cuando Natalia lo pida; por ejemplo, al cerrar el sprint el 2026-12-18.

---

## 2026-12-11 — Guía de lectura de la investigación y uso de los archivos de Daniel

**Participantes:** Natalia

**Decisión de Natalia:** confirma que autorizó que la investigación, hecha con una herramienta de IA externa, leyera los cuatro archivos MD de Daniel (AS-1). De esa lectura salen las notas de la investigación que citan esos archivos, como la [lectura de Finanzas](../investigacion/archivo/referencias/lectura-finanzas-daniel.md) y la [lectura operativa de T4](../investigacion/archivo/modelos/t4-lectura-operativa.md).

- La autorización cubre este caso. La pregunta general sigue abierta en [P-03](01-contexto/preguntas-abiertas.md): qué datos de la empresa se pueden procesar con herramientas externas, con cuáles y en qué entorno.

**Revisión de la guía de lectura** que la investigación agregó a su [índice](../investigacion/README.md):

- Solo cambió ese archivo: nada en `docs/`, en el README del repositorio ni en las ramas.
- Sin cifras ni menciones no permitidas; las rutas que enlaza existen.
- Las citas se sostienen frente a la sesión de observación, la duda E-6 del levantamiento y el archivo de la LLC.
- Se corrigió una etiqueta: la consecuencia que se deduce de la regla del corte es Inferido, no Explícito.
- El tablero de FigJam de la investigación que enlaza la guía no tiene importes, números de cuenta, correos ni nombres de personas. Es distinto del tablero preparado para presentar a Fabián.

**Pendientes:**

- [x] Decidir qué tablero de FigJam se enlaza para Fabián (Natalia, 2026-12-11):
  - el de la documentación, que se enlaza desde el [inicio](00-inicio.md), el [mapa de procesos](02-entendimiento/mapa-de-procesos.md) y el [expediente de T4](procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md);
  - el de la investigación queda como material de trabajo, enlazado solo desde su índice.
- [ ] Compartir con Fabián el tablero de FigJam de la documentación, que está en el espacio personal de Natalia (Natalia).

---

## 2026-12-14 — Categorización, millas y vuelos cancelados listos para validar

**Participantes:** Natalia

**Pedido de Natalia:** tener hoy cada proceso claro y listo para validar antes de automatizar, con las herramientas que se usarían y el material para compartir. También pidió el panorama de todos los procesos, cómo se unen y cómo se incorporarían, para seguir el pedido de Fabián del 2026-12-11: claridad e ingeniería detallada de los procesos, con cuidado. — Explícito (Natalia, 2026-12-14)

**Decisiones de Natalia:**

- **Formato:** expedientes en `docs/`, diagramas en el [tablero de FigJam](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=10-455) y un PDF corto por proceso, que no se versiona.
- **Herramientas:** como propuesta por validar, por proceso. Se deciden en la fase 3, cuando Daniel valide cada proceso ([metodología](00-metodologia.md)).
- **Validación:** Daniel valida por mensajes, en tandas cortas, con dos casos grabados por tarea. Ya no hay sesión corta.

**Desviación del método, registrada:** T6 y T9 siguen en la fase 1, pero su modelo se redacta antes de cerrarla, para validar entendimiento y modelo en la misma ronda de mensajes. Cada modelo lleva «borrador: propuesta sin validar».

**Qué quedó listo:**

- **T4:** [entendimiento](procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) y [modelo](procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) revisados contra la guía de la LLC:
  - citas corregidas;
  - precedencia de la guía: el archivo de reglas, después el bloque de estado actual y, al final, el texto anterior;
  - dos diagramas que cubren los caminos del texto;
  - datos con tipo, obligatoriedad y regla de calidad;
  - tablas de decisión con un ejemplo sintético por regla;
  - matriz de riesgo, control, evidencia y responsable;
  - un cuaderno de validación de 15 casos sintéticos con preguntas en tandas.

  El orden entre regla fija e historial no está escrito: lo confirma Daniel (P-T4-17).
- **T6:** [entendimiento](procesos/4-puntos-de-fidelidad/1-entendimiento.md) en tres capas (lo observado, lo que Daniel pediría a un agente y la hipótesis de la investigación) y [modelo](procesos/4-puntos-de-fidelidad/2-modelo.md) nuevo.
- **T9:** [entendimiento](procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) en tres capas y [modelo](procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md) nuevo. Lo observado apunta a un control ocasional, por evento, más que a una rutina; es lo primero que confirma Daniel.
- **Herramientas:** [herramientas por proceso](archivo/04-propuesta-agentica/herramientas-por-proceso.md), como propuesta: qué se automatiza, qué se asiste, qué queda manual y qué todavía no, con su condición.
- **FigJam:** secciones 9 (T6), 10 (T9), 11 (herramientas), 12 (panorama de los procesos) y 13 (incorporación por olas), y la portada al día.
- **Panorama:** sección «Panorama en una página» del [mapa de procesos](02-entendimiento/mapa-de-procesos.md), con:
  - 11 procesos con material (9 documentados por Daniel y 2 observados) y 6 tareas sin material;
  - una línea por proceso;
  - cómo se unen;
  - la correspondencia con las 12 fichas del tablero de la investigación.
- **Informe único para Fabián y la dirección** (pedido de Natalia): [informe de procesos](archivo/02-entendimiento/IFCORE-619-informe-de-procesos.md). Reúne:
  - el panorama;
  - qué aporta el material de Daniel, archivo por archivo y bloque por bloque, con sus límites;
  - los tres procesos del ticket;
  - las herramientas propuestas y las olas;
  - los riesgos transversales y las decisiones pendientes.

  Se entrega también en PDF, que no se versiona.
- **Incorporación por olas,** en la [propuesta agéntica](archivo/04-propuesta-agentica/propuesta-agentica.md), sección 7: un solo asistente, que reutiliza lo que deja T4. Droneview y 36PP entran como variantes del mismo motor. Es una propuesta: el orden lo confirma Miki.

**Correcciones que cambian el entendimiento,** comprobadas en la transcripción:

- En T9, los avisos de cancelación los envía el socio a Finanzas, solo algunas veces. No hace falta leer el buzón del socio, pero sí autorizar la lectura del buzón que los recibe, porque también trae reservas de otros viajeros (P-11, P-30).
- En T6, la rama de la cuenta de la empresa no se observó con un caso positivo, y anotar los puntos no se ha implementado.
- Daniel pidió aprobar desde un chat en el teléfono; el canal, Slack o WhatsApp, está por decidir.

**Comprobaciones:**

- El verificador de documentos corre sin fallos y el revisor de diagramas no da errores en lo nuevo.
- Se contrastó una muestra de citas: unas 10 por tarea, con la grabación y con la guía de la LLC.
- En el inventario, el nombre del socio se reemplazó por su rol en las líneas de T6 y T9.
- En los PDF no hay cifras, cuentas, correos, nombres de terceros ni menciones a herramientas de IA.

**Pendientes:**

- [ ] Enviar a Daniel los tres PDF y el mensaje de validación (Natalia).
- [ ] Enviar a Miki las decisiones que le tocan: qué espera de la revisión de millas, alcance, datos externos (P-03) y autonomía (P-13) (Natalia).
- [ ] Registrar las respuestas de Daniel en el registro de validación de cada expediente.
- [ ] Resolver el resto de los hallazgos de la auditoría del 2026-12-11 que no cambian el entendimiento (bloques 2, 6 y 8).

---

## 2026-12-14 — Propuesta de automatización de la investigación

**Participantes:** Natalia

**Qué entregó la investigación** (2026-12-14):
- una presentación de 14 páginas, «Automatización de Finanzas por proceso», que no se versiona;
- una nota nueva, `investigacion/arquitectura/propuesta-automatizacion-finanzas.md`, que todavía no se versiona;
- doce secciones nuevas, de la 14 a la 25, en el [tablero de FigJam](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=43-1867) de la documentación. Son una ficha por proceso, con su flujo propuesto.

La propuesta parte del [informe de procesos](archivo/02-entendimiento/IFCORE-619-informe-de-procesos.md) y cita sus páginas.

**Revisión:**
- **Coherencia:** coincide con el informe, los expedientes de [T4](procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md), [T6](procesos/4-puntos-de-fidelidad/1-entendimiento.md) y [T9](procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) y las [herramientas por proceso](archivo/04-propuesta-agentica/herramientas-por-proceso.md). Cada página separa lo explícito, lo inferido y lo que falta confirmar.
- **Citas:** se contrastó una muestra con los archivos de Daniel y se sostienen.
- **Confidencialidad:** no tiene cifras, nombres de terceros ni menciones a herramientas de IA.
- **Aportes útiles:**
  - poder reanudar un lote sin perder ni duplicar movimientos;
  - turnos de edición entre PR-07 y PR-08, que escriben en el mismo libro;
  - que ningún paso autorice pagos ni renovaciones.
- **Es una hipótesis de diseño:** propone flujos para los once procesos, pero solo T4, T6 y T9 están entendidos a fondo y ninguno está validado.

**Decisión de Natalia:** las secciones 14 a 25 se quedan en el tablero de la documentación, marcadas como «Propuesta de la investigación · hipótesis de diseño, por validar» y listadas en la portada del tablero. Es una excepción a la separación de tableros del 2026-12-11.

**Detalles que debe corregir la investigación, en su zona:**
- en T9, decir que parece un control ocasional, que es la primera pregunta para Daniel;
- alinear con el [mapa de procesos](02-entendimiento/mapa-de-procesos.md) los nombres de PR-06 y PR-07;
- no citar la bóveda de notas como fuente;
- citar la sección de conversión de la guía de Droneview.

**Pendientes:**

- [ ] Revisar, antes de versionarlos, la nota nueva de la investigación y sus cambios en el índice y en los pendientes para la documentación.
- [ ] Acordar con la investigación que no agregue contenido al tablero de la documentación sin una decisión previa.

---

## 2026-12-14 — Viabilidad de la propuesta por proceso

**Participantes:** Natalia

**Pedido de Natalia:** explicar a Fabián y a Finanzas la viabilidad de la propuesta de automatización, trazar cada proceso y pasar a modelar la propuesta. — Explícito (Natalia, 2026-12-14)

**Decisiones de Natalia:**

- **Rutas para T4.** Se presentan cuatro: reforzar la habilidad que Daniel ya usa, usar el módulo de gastos con exportación, construir el asistente nuevo o no automatizar más. Se recomienda ensayar la primera y pedir en paralelo las respuestas de la segunda. La elección es de Fabián y de Miki ([P-40](01-contexto/preguntas-abiertas.md)).
- **Dos pruebas de viabilidad con datos ficticios:** la escritura en el Excel, y la pausa con reanudación. Son pruebas del criterio 8 de los [criterios de viabilidad](04-automatizacion/criterios-de-viabilidad.md): comprueban un riesgo técnico y no construyen el producto.
- **Modelo propuesto.** El de T4, T6 y T9 se redacta en el `2-modelo.md` de cada tarea, sin nombrar herramientas, como pide la [metodología](00-metodologia.md).

**Qué se hizo:**

- Se revisó la [propuesta por proceso](../investigacion/archivo/arquitectura/propuesta-automatizacion-finanzas.md) de la investigación, en sus tres formas, desde cinco ángulos:
  - página por página;
  - la traza del proceso actual al propuesto;
  - la viabilidad técnica, contra la documentación oficial de las herramientas;
  - el riesgo y las autorizaciones;
  - lo que pidió el negocio.
- [Revisión de viabilidad](archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md): viable con condiciones, solo para el ensayo de T4 con datos ficticios. Trae el veredicto de cada uno de los once procesos, las cuatro rutas de T4, los ocho criterios y los ajustes pedidos a la propuesta.
- Documentos ajustados con la revisión:
  - [herramientas por proceso](archivo/04-propuesta-agentica/herramientas-por-proceso.md): la escritura del Excel ya no nombra una biblioteca;
  - [propuesta agéntica](archivo/04-propuesta-agentica/propuesta-agentica.md), sección 7: las rutas, la segunda ola y el significado de ensayo, piloto y MVP;
  - notas de agente de T6 y T9: empiezan en modo sombra;
  - [mapa de procesos](02-entendimiento/mapa-de-procesos.md): el orden entre reglas fijas e historial es Inferido;
  - [informe de procesos](archivo/02-entendimiento/IFCORE-619-informe-de-procesos.md): enlaza la revisión;
  - preguntas nuevas: P-40, P-41 y P-42.

**Hallazgos que cambian la propuesta:**

- **T4 ya tiene dos soluciones.** La ejecuta la habilidad del asistente de Daniel, y el agente del módulo de gastos también categoriza [S 10:08–10:24]. La propuesta agregaba una tercera sin compararlas.
- **Guardar el libro completo con una biblioteca no es viable.** Ya lo dañó una vez [LLC L176], y la documentación de la biblioteca confirma que no conserva todos los elementos. Quedan la edición localizada que se usa hoy o entregar las filas para pegar.
- **«El trabajo continúa sin Daniel» es continuidad del estado, no del proceso.** El lote se prepara y espera; no hay quien apruebe en su ausencia (P-41).
- **Las fichas de PR-02 a PR-09 describen el proceso actual,** no un diseño: esos procesos no tienen expediente ni modelo.
- **Reforzar la habilidad actual no resuelve la operación:** sigue en el equipo y en la cuenta de Daniel (RG-13). Sirve para cerrar pronto los riesgos de hoy, no como destino.

**Comprobaciones:**

- Las afirmaciones técnicas se comprobaron en la documentación oficial el 2026-12-14; los enlaces están en la revisión.
- Las citas de la revisión se contrastaron con los expedientes de T4, T6 y T9, el mapa de procesos y la nota de la sesión.
- El verificador de documentos corre sin fallos.

**Por decidir:** la validación de T6 y T9 prevé dos casos grabados por tarea, y la metodología pide recorrer de tres a cinco, con al menos uno excepcional. Natalia decide si se piden más casos o se registra como desviación.

**Pendientes:**

- [ ] Enviar los mensajes a Daniel, a Miki y a Fabián (Natalia).
- [ ] Que Miki deje por escrito qué se puede procesar con herramientas externas, incluido lo que ya se hizo (P-03).
- [ ] Ejecutar las dos pruebas con datos ficticios y anotar el resultado en la revisión.
- [ ] Redactar el modelo propuesto de T4, T6 y T9.
- [ ] Pedir a la investigación los ajustes de la propuesta.
- [ ] Pasar a modo sombra las otras cinco notas de agente que empiezan en sugerencia.

---

## 2026-12-14 — Fabián: qué corre en local y qué irá por el MCP

**Participantes:** Natalia y Fabián, por Slack (13:52–13:58).

**Contexto:** Natalia le pidió a Fabián aclarar qué acceso a la información tendrá la automatización y qué falta para implementarla. — Explícito (Natalia, 2026-12-14)

**Qué dijo Fabián:**

- Del MCP, algunos temas ya están y otros no. — Explícito
- Si se usa Python con SQLite, no hace falta desplegar: puede correr en el escritorio. — Explícito
- Las millas y el inventario tendrían que llegar por el MCP. — Explícito
- Lo que Daniel necesita de los CSV locales se trabaja en local, sin desplegar. — Explícito
- Los cargos de la tarjeta ya entran como fuente, pero falta exponerlos por el MCP. — Explícito
- Propone empezar por los procesos locales que no dependen del ERP; los que dependen, el equipo técnico los irá habilitando. — Explícito
- Mucho de lo que hace Daniel, como los movimientos y los reportes, está en Excel y no en el ERP. — Explícito
- Hoy el ERP tiene tres flujos: gastos, ingresos e inventario. — Explícito

**Qué cambia:**

- Se confirma el orden de la [revisión de viabilidad](archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md): primero el ensayo local de T4; T9 puede seguir en local; T6 espera a que el MCP exponga las millas. — Inferido
- [P-04 y P-05](01-contexto/preguntas-abiertas.md) quedan respondidas en parte, y también E-14 del [levantamiento](02-entendimiento/IFCORE-619-levantamiento.md). — Explícito
- Lo que depende del ERP no se arma por fuera: espera al MCP, para no duplicar el trabajo del equipo técnico ([RG-02](03-restricciones-y-riesgos/riesgos-iniciales.md)). — Inferido

**Documentos actualizados:**

- las preguntas abiertas (P-04 y P-05);
- el levantamiento (E-14 y la tabla de conversaciones);
- [herramientas por proceso](archivo/04-propuesta-agentica/herramientas-por-proceso.md), con la vía de cada proceso;
- la [nota del ERP](02-entendimiento/cuentas/erp-modulo-de-gastos.md).

**Pendientes:**

- [ ] Espacio técnico con Fabián: qué temas del MCP están, cuándo se exponen la tarjeta, las millas y el inventario, en qué equipo corre lo local y quién lo opera, el acceso de Natalia (P-05) y la versión del MCP (P-20). (Natalia)
- [ ] Actualizar en la revisión de viabilidad los criterios 2 y 6 con lo que dijo Fabián.

---

## 2026-12-15 — Autonomía del agente, rutas de T4 y el inicio de sesión en las cuentas

**Participantes:** Natalia

**Pedido de Natalia:** un agente persistente muy autónomo que aplique las reglas de negocio de Daniel y actúe por su cuenta; Daniel recibiría el resultado de la actualización contable de su Excel. Además pidió:
- analizar los procesos uno por uno, del más fácil al más completo, como pidió Fabián, con el estado del arte de cada uno;
- decidir rápido la tecnología, incluida la opción del Hermes Agent;
- detallar la ingeniería de cada acción: herramienta, objetivo y respuesta esperada;
- tener claridad sobre el acceso del agente a las cuentas de administración de donde salen los gastos, los puntos y las millas.

— Explícito (Natalia, 2026-12-15)

**Decisiones de Natalia:**

- **Autonomía.** La autonomía total es el destino. Se llega por los escalones de la [metodología](00-metodologia.md): modo sombra, sugerencia, aprobación previa y ejecución con revisión. Cada escalón se gana con evidencia y por tipo de caso, y los umbrales los fija Miki ([P-13 y P-19](01-contexto/preguntas-abiertas.md)).
- **Rutas de T4.** Se unen la primera y la tercera de la [revisión de viabilidad](archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md): el destino es el agente persistente, y su motor de reglas parte de lo que ya usa Daniel. Esto cambia la recomendación del 2026-12-14. La elección formal sigue siendo de Fabián y de Miki ([P-40](01-contexto/preguntas-abiertas.md)).
- **Entregables para el 2026-12-18:**
  - la aplicabilidad de los once procesos, ordenados del más fácil al más completo;
  - la decisión de tecnología, con la reevaluación de Hermes, que se había dejado fuera del piloto el 2026-12-11;
  - el acceso del agente, cuenta por cuenta;
  - la ingeniería de T4.

  No incluye prototipo: construir sigue sujeto a que Daniel valide el modelo (fase 2) y a que se apruebe el diseño (fase 3).

**Qué se hizo:** se releyeron completas las dos transcripciones del 9 de diciembre en lo que toca al inicio de sesión y a las cuentas, y se corrigieron los documentos donde la cita no coincidía con lo dicho.

**Hallazgos sobre el inicio de sesión:**

- Daniel y Miki quieren que el agente entre solo — Explícito:
  - Daniel, para que funcione en otros equipos y aunque él no esté [S 33:15–34:33];
  - Miki, para conciliar el transporte y el alojamiento con cuentas empresariales [R 58:16] y para buscar las facturas en los buzones [R 57:32–58:14].
- Lo único que se acordó con un asistente dentro de una cuenta fue Expedia: el asistente abre el navegador y una persona presente le indica qué hacer [R 01:00:07–01:00:29]. — Explícito. Sus condiciones de uso lo impiden ([P-31](01-contexto/preguntas-abiertas.md)).
- En las reuniones no se autorizó ningún acceso concreto para el agente. — Explícito. Cada cuenta necesita su alcance y su responsable por escrito ([P-30 y P-32](01-contexto/preguntas-abiertas.md)).
- Daniel prefiere seguir con su asistente y no abrir otra plataforma, porque lo ve más fácil de pasar después al ERP [S 49:47–50:10]. — Explícito
- Fabián planteó que lo más fácil puede ser una habilidad, adaptar el MCP o una aplicación sencilla en el escritorio, según el tiempo y el beneficio de cada caso [R 01:04:14]. — Explícito
- Daniel arma un Excel con los usuarios de los programas de puntos para revisarlo con Natalia [S 42:34], [S 54:17]. — Explícito. Ese archivo no se recibe ([RG-06](03-restricciones-y-riesgos/riesgos-iniciales.md)), y hay que decírselo.

**Documentos corregidos:**

- **Cuenta empresarial de American Airlines:** siempre pide un código que llega al correo de una persona [S 31:01–31:26]. En el levantamiento y en las cuentas personales se atribuía a estas últimas.
- **Cuentas personales de aerolíneas:** autorización del titular y contraseñas guardadas [S 38:16–38:32], [S 42:11–43:23].
- **Iberia:** Daniel dijo que va dentro del programa principal de la empresa [R 48:08].
- **Uber y Booking:**
  - Uber permite integración con la suscripción de empresa [R 59:16];
  - Fabián dijo que Expedia y Booking «son las que tenemos» [R 59:52].
- **Lyft y Airbnb:** se revisa una a una qué plataformas permiten integración [R 59:16].
- **Proveedor de nómina:** el acceso para crear la API, y que el código sale de una app autenticadora [S 21:28–22:38].
- **Subtarjetas:** para conectarlas, el desarrollador le pregunta a Miki [R 27:11].
- **Módulo de gastos:** las entidades personales entrarían como organizaciones, con sus cuentas por Plaid [R 01:05:08–01:05:35].
- **Expedia:** el titular, por confirmar [R 58:16].
- **Excel financiero:** su ubicación según los archivos de Daniel.
- **[RG-06](03-restricciones-y-riesgos/riesgos-iniciales.md):** lo acordado en [R 01:00:21] es una persona que le indica qué hacer al asistente, no que inicia la sesión.
- **[Arquitectura mínima](archivo/04-propuesta-agentica/arquitectura-minima.md):** Daniel pidió escribirle desde el teléfono, dentro de su asistente o por WhatsApp [S 35:42–36:00]; Slack es una propuesta.
- **[Inventario de tareas](02-entendimiento/inventario-de-tareas.md):** la misma precisión sobre el código.

**Pendientes:**

- [ ] Escribir la aplicabilidad por proceso, la decisión de tecnología, el acceso del agente y la ingeniería de T4.
- [ ] Pedirle a Daniel que no envíe el Excel de usuarios y que mande, sin contraseñas, el inventario de cuentas: titular, rol y a dónde llega el código. (Natalia)
- [ ] Que Miki deje por escrito qué cuentas puede usar el agente, con qué identidad y en cuáles se permite el inicio automático ([P-30 y P-32](01-contexto/preguntas-abiertas.md)).

---

## 2026-12-15 — Pruebas de viabilidad con datos ficticios

**Participantes:** Natalia

**Pedido de Natalia:** ejecutar las dos pruebas con datos ficticios previstas en la [revisión de viabilidad](archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md). — Explícito (Natalia, 2026-12-14)

**Qué son:** pruebas del criterio 8 de los [criterios de viabilidad](04-automatizacion/criterios-de-viabilidad.md). Comprueban un riesgo técnico y no construyen el producto: nada de [`laboratorio/viabilidad/`](../laboratorio/viabilidad/README.md) está pensado para operar. Usan solo datos ficticios y no envían nada a servicios externos.

**Resultado:**

- **Pausa y reanudación: pasa,** con límites. Sus 24 comprobaciones pasan en dos corridas con el mismo resultado. Un lote queda en pausa hasta que se aprueba, sobrevive a un corte del proceso, no se escribe si se rechaza, no se duplica si la aprobación se repite, y la aprobación deja de valer si el lote cambia. — Explícito (prueba del 2026-12-15)
- **Escritura en el Excel: sin ejecutar.** Falta el libro ficticio, que tiene que crearse a mano en Excel. Están las herramientas de la prueba, con 130 comprobaciones propias que no son evidencia, y una corrida preliminar sobre un libro de muestra público que no trae lo que pide la prueba. — Explícito (2026-12-15)

**Hallazgos para el diseño** — Inferido:

- **El destino tiene que registrar qué lote recibió.** El estado guardado y el destino no forman una sola transacción; después de un corte, el estado no sabe si se escribió.
- **Comprobar la aprobación y escribir van en el mismo paso,** y una respuesta solo se acepta si hay una pausa que la espera.
- **La edición localizada solo es segura si se niega ante lo que no conoce.** La de la prueba escribe únicamente cuando reconoce todo lo que hay en la hoja; ante una tabla, un dibujo o una fórmula se niega y no crea ningún archivo.

**Revisión independiente:** la primera versión de las herramientas se revisó antes de tomar resultados. La revisión encontró tres fallos graves, que se corrigieron, cada uno con una comprobación que primero fallaba:

- el comparador de la escritura daba por bueno un libro dañado;
- la edición localizada escribía en casos que no sabía manejar;
- en la pausa, un rechazo podía terminar en una escritura si antes había fallado un paso.

**Comprobaciones:**

- La suite completa se ejecutó dos veces, con el mismo resultado prueba por prueba: 154 comprobaciones pasan y 9 se saltan. Las que se saltan son las de aceptación de la escritura, porque falta el libro.
- El verificador de documentos corre sin fallos.

**Desviación:** el plan daba un día para las dos pruebas. La de escritura no cupo, porque depende del libro hecho en Excel; la revisión de viabilidad la registra como «sin ejecutar».

**Validación:** pendiente. Nadie más ha revisado estas pruebas.

**Pendientes:**

- [ ] Crear el libro ficticio en Excel, con las instrucciones de la [nota de la prueba](../laboratorio/viabilidad/escritura-excel/README.md) (Natalia).
- [ ] Ejecutar la prueba de escritura sobre ese libro y abrir el resultado en Excel.
- [ ] Anotar ese resultado en la revisión de viabilidad.

---

## 2026-12-16 — Modelos futuros de T4, T9 y T6, en borrador

**Participantes:** Natalia

**Pedido de Natalia:** centrar el trabajo en la propuesta que se va a modelar (2026-12-15) y dejar lista la modelación (2026-12-16). — Explícito

**Decisiones de Natalia que recogen los modelos** — Explícito:

- **Obtención:** lo ideal es traer el extracto del correo o de las páginas con inicio de sesión (2026-12-15). Confirma su decisión del 2026-12-11, recogida en la [arquitectura mínima](archivo/04-propuesta-agentica/arquitectura-minima.md).
- **Autonomía:** la autonomía total es el destino, por escalones (2026-12-15).
- **Ruta de T4:** las rutas A y C se unen; [P-40](01-contexto/preguntas-abiertas.md) sigue siendo de Fabián y de Miki (2026-12-15).

**Qué se hizo:**

- El `2-modelo.md` de cada tarea tiene ahora su «Modelo futuro (propuesta)»: [T4](procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), sección 9; [T9](procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md), sección 7; [T6](procesos/4-puntos-de-fidelidad/2-modelo.md), sección 7.
- Los tres traen el proceso propuesto, los estados, la traza de cada paso actual, la cobertura de las reglas, el control, las excepciones, las alternativas, los cambios que requieren aprobación y el registro de aprobación, vacío. No nombran herramientas. T9 y T6 son más cortos, porque hay menos evidencia.

**Qué propone cada uno** — Inferido; nada está aprobado:

- **T4, categorización.** El cambio de fondo es el orden: hoy se escribe y después se revisa; la propuesta revisa y después escribe. El lote tiene estados, cierres y registros que hoy no existen. Solo cambian de persona la obtención del extracto y, en el destino, el inicio del lote. Necesita la aprobación de diecinueve cambios. Mientras una fuente nueva no traiga la categoría del banco, la tarjeta y el saldo, el CSV sigue siendo la fuente.
- **T9, vuelos cancelados.** El sistema busca el abono en todos los movimientos, compara los importes y lleva la lista de casos pendientes; Daniel confirma. Se recomienda empezar por una lista con fechas, sin construir nada, hasta saber cuántos casos hay.
- **T6, millas y puntos.** El sistema lista los vuelos pagados, propone dónde buscar, registra uno de cinco resultados y recuerda los pendientes; los puntos los sigue viendo Daniel. Un vuelo que todavía no sale espera a su fecha, y los cancelados se pasan entre T6 y T9. Se recomienda usar primero la columna de puntos que ya existe en el Excel y pedir en paralelo la integración.

**Lo que conviene saber de T6 antes de aprobarlo:**

- No usa la lectura de Expedia que hoy hace el asistente de Daniel, porque las condiciones de uso la prohíben ([P-31](01-contexto/preguntas-abiertas.md)). En esa parte Daniel puede tener más trabajo que hoy.
- La rama que entra en el alcance, la cuenta de la empresa, no se ha visto funcionar con un caso positivo.
- Con solo esa cuenta no se puede concluir que un vuelo no dio puntos.

**Correcciones al modelo actual:**

- T6: el solape entre R-T6-01 y R-T6-04 que declaraba H-T6-19 no existe; C-T6-06 contempla que un pasaje sin reserva puede ser una compra directa.
- T9: R-T9-103 solo da «diferencia» si hay algún abono.
- Los avisos iniciales de T6 y T9 ya no dicen que falta registrar la desviación del método.

**Preguntas nuevas:**

- para Daniel: P-T4-40 a P-T4-43, P-T9-18 y P-T6-18. Se envían después de su primera respuesta sobre el modelo actual;
- para Miki: [P-43](01-contexto/preguntas-abiertas.md), dónde se guardan los registros de las tres tareas, quién los lee y cuánto tiempo se conservan; y P-T6-M04, si sigue la lectura de Expedia mientras no haya una vía permitida;
- para Fabián: [P-44](01-contexto/preguntas-abiertas.md), si lo que llega al módulo de gastos trae la categoría del banco, la tarjeta y el saldo.

**Desviación:** el método pide hacer el modelo futuro después de validar el actual. Se redacta antes, como borrador, para tener la propuesta lista. Si la validación de Daniel cambia el modelo actual, la sección que dependa de ese cambio se rehace.

**Comprobaciones:**

- Todas las reglas y todos los pasos actuales tienen destino en el modelo futuro, y cada identificador citado existe.
- Una revisión independiente contrastó los tres modelos con sus fuentes y dejó 25 hallazgos, tres de ellos graves: un vuelo cancelado sin abono no se podía cerrar, un vuelo reciente caía en dos estados y el paso de un vuelo cancelado entre T6 y T9 no estaba cerrado. Cada hallazgo se comprobó contra el texto. Se corrigieron 23; los otros dos se resuelven con esta entrada y al integrar las pruebas. Las correcciones no pasaron por una segunda revisión independiente.
- Todos los estados de los tres modelos se alcanzan y tienen una salida hasta un cierre.
- El revisor de diagramas no da errores y el verificador de documentos corre sin fallos.

**Validación:** pendiente. Los modelos futuros los aprueban Daniel y Miki.

**Pendientes:**

- [ ] Enviar a Daniel las preguntas nuevas después de su primera respuesta (Natalia).
- [ ] Enlazar la nota de la prueba de pausa desde la sección 9 de T4, cuando esté en `dev`.
- [ ] Enlazar el acceso por cuenta desde los tres modelos, cuando esté en `dev`.

---

## 2026-12-16 — Revisión de la propuesta: la prioridad son los puntos

**Participantes:** Daniel, Fabián, Natalia

**Fuente:** transcripción automática de la reunión del 2026-12-16 (Notta), recibida el 2026-12-17 y leída completa. No se versiona. Las marcas `[V mm:ss]` remiten a ella. Reemplaza la primera versión de esta entrada, que salía de un resumen automático.

**Qué dijo Daniel:**

- Lo que más necesita ahora es comprobar si cada vuelo registró sus puntos [V 14:49], [V 26:34]. — Explícito
- Si corre en su equipo y está apagado, no corre. Sus automatizaciones están en su cuenta, y Miki no puede usarlas cuando él no está. Deben servir a todo el equipo de Finanzas [V 23:57]. — Explícito
- El módulo del ERP debe reemplazar las hojas de cálculo. Un agente hecho solo para las hojas se perdería ese día [V 23:57]. — Explícito
- Nombró American Airlines, Iberia y British Airways entre los programas de la empresa. LifeMiles no aparece en esa lista [V 23:57]. — Explícito. Que LifeMiles sea personal es Inferido ([P-45](01-contexto/preguntas-abiertas.md))
- No entrega credenciales a su asistente: trabaja con el navegador ya abierto [V 37:44]. — Explícito
- Le preocupa que las herramientas pasen a tener costo [V 48:06]. — Explícito

**Qué dijo Fabián:**

- Lo que usa hojas, sin usuario ni contraseña, se puede desplegar, y su equipo lo hará en la nube [V 27:15]. — Explícito
- LifeMiles y Expedia no se pueden desplegar: no hay API y pueden bloquear la dirección del servidor. Eso va en local [V 27:15]. — Explícito
- Las contraseñas y la conexión con Gmail también van en local [V 27:15]. Después planteó leer el correo con una tarea programada y el MCP [V 47:50]. — Explícito; cuál de las dos vías, Por confirmar
- La lectura no debe depender de una fuente: cambiar de Sheets al ERP no debe cambiar el agente [V 27:15]. — Explícito
- Procesos pequeños, no un solo agente que haga todo [V 27:15]. — Explícito
- Pidió ordenar la lista enviada el 2026-12-14 según dependa o no del área de tecnología. Considera que muchas tareas sí dependen [V 37:58], [V 39:35]. — Explícito
- Los documentos confidenciales deben estar en una cuenta con correo de Inflight [V 46:35]. — Explícito

**Qué quedó sin resolver:**

- Los puntos van en local, pero no deben depender del equipo de Daniel. Nadie propuso dónde.
- Cómo se guardan las credenciales: se mencionaron el llavero del equipo, una bóveda y las llaves de acceso [V 36:07–37:58].
- Qué herramienta se usa. No se aprobó ninguna.

**Acuerdo:** reunión el lunes a las 9:30 [V 52:13]; por calendario, el 2026-12-21. — Explícito

**Pedido de Daniel para esa reunión:** un planteamiento más aterrizado para LifeMiles y AAdvantage, con cualquier credencial, que muestre si logra capturar la información, cómo, qué captura y qué límites tiene [V 51:01]. — Explícito

**Pedidos a Natalia:** enviar el enlace de la reunión [V 52:13] y la lista por dependencia [V 37:58].

**Decisión de Natalia (2026-12-16):** construir un [comprobador de puntos](../agente/integraciones/puntos/README.md) como demostración con datos ficticios. La persona entra a la cuenta y copia su actividad; la página compara. — Explícito (Natalia, aprobación del plan)

**Desviación del método, registrada:** T6 sigue en la fase 1 y su modelo no está validado. La demostración sirve para validarlo con Daniel; no es el producto.

**Hallazgos:** — Explícito (páginas públicas, 2026-12-16)

- American Airlines prohíbe usar herramientas de IA sin autorización escrita para administrar una cuenta AAdvantage, y extraer contenido sin acuerdo ([enlaces y condiciones](../agente/integraciones/portales/ENLACES.md)).
- Los plazos para reclamar puntos son públicos. Dan un valor de partida al margen de espera de T6, que sigue por decidir (P-T6-M03).

**Comprobaciones:** 341 pruebas pasan en el laboratorio, 56 de ellas nuevas. No se usó ninguna cuenta real.

**Pendientes:**

- [x] Conseguir la transcripción completa y corregir esta entrada. Hecho el 2026-12-17.
- [ ] Enviar a Fabián la lista de los once procesos por dependencia (Natalia).
- [ ] Definir en qué equipo corre la lectura de los puntos (Fabián, Miki y Daniel).
- [ ] Pasar los documentos a una cuenta de Inflight (Natalia y Fabián).
- [ ] Probar la lectura con una actividad real de LifeMiles, fuera del repositorio (Natalia).
- [ ] Preguntar de quién es la cuenta de LifeMiles y ver el formato de AAdvantage, sin datos (Daniel; [P-45 y P-46](01-contexto/preguntas-abiertas.md)).
- [ ] Definir qué pasa con el ticket, que vence el 2026-12-18, antes de la revisión (Fabián).

---

## 2026-12-17 — Agente de movimientos para n8n

**Participantes:** Natalia

**Contexto:** el diagrama vigente, «De la extracción al registro en Excel», pone n8n como disparador y un agente en un servidor que hace el procesamiento y el registro. Natalia decidió avanzar con lo que ya existe: n8n en su instancia en la nube, Gmail configurado por ella en n8n, el MCP del ERP pendiente, y el archivo procesado solo, sin subirlo a mano. — Explícito (Natalia, 2026-12-17)

**Hecho:**

- Servicio web del agente en `laboratorio/finanzas/servicio/`. Recibe el archivo de movimientos, aplica las reglas de `procesos/t4.py`, escribe y comprueba la copia, y espera la aprobación con una pausa de LangGraph guardada en SQLite. Al rechazar, la copia vuelve a como estaba. — Explícito (código y pruebas)
- Las rutas del ERP, las millas y las cancelaciones responden «por habilitar» y dicen qué falta. — Explícito
- Workflow de n8n para importar, sin credenciales: Drive detecta el archivo, el agente lo procesa, la copia se sube a Resultados y la aprobación llega por correo. — Explícito
- Contenedor de Docker, con un túnel temporal opcional para que n8n en la nube llegue al agente. — Explícito
- Correo en el workflow principal, tras el análisis del código de n8n. Natalia pidió que fuera coherente con su diagrama: **un solo disparador cada 15 minutos**, que lee el correo y la carpeta Entrada. Millas, ERP y archivos corren una vez al día, y el login para el registro de puntos será diario (Natalia, 2026-12-17). Incluye una Data Table para no repetir lo ya leído, un nodo de código que separa extractos, avisos de cancelación y lo que hay que revisar, y un Switch con las cinco rutas del diagrama. El nodo MCP Client del ERP queda apagado. — Explícito
- Los avisos de cancelación se registran una sola vez y sin el cuerpo del correo. La búsqueda del abono queda pendiente. — Explícito
- Asistente de consulta en Slack: el «Financial agent» de n8n consulta al servicio con un workflow de solo lectura. No lanza el flujo: Natalia decidió dejar fuera esa entrada. Nunca aprueba, escribe ni da importes, porque usa un modelo de IA (Natalia, 2026-12-17). — Explícito

**Comprobaciones:**

- 16 pruebas nuevas del servicio. Una de ellas encontró un fallo, que se corrigió: después de un corte justo al escribir, el trabajo quedaba como «sin cambios».
- La suite completa del laboratorio pasa.
- Prueba de humo en el equipo, con datos de prueba: recibe, escribe, entrega la copia, aprueba y la verificación cuadra.

**Sin comprobar:**

- La imagen de Docker y el túnel: Docker Desktop estaba apagado.
- El workflow importado en n8n.
- El correo de aprobación de punta a punta.

**Decisión pendiente:** el túnel expone el agente a internet mientras está abierto. Se usa solo con datos de prueba y con su clave, y Natalia lo autoriza cada vez. Los datos reales necesitan la autorización de Miki (P-03).

**Agente que hace el login de millas (2026-12-17, noche):**
- Se unió la rama del comprobador de puntos y se agregó al servicio la ruta de millas. Es un grafo de LangGraph: abre la cuenta con Playwright, espera a que la persona inicie sesión (hasta 3 veces), lee y compara vuelo por vuelo, y avisa a n8n cuando hace falta la persona y cuando termina. Si el sitio bloquea, no insiste. — Explícito (código y pruebas)
- AAdvantage no se lee con programas: responde «por habilitar». — Explícito
- 10 pruebas nuevas. Una recorre la cuenta de práctica con Chrome: «2 de 6 vuelos tienen sus puntos registrados», sin que aparezcan el usuario, la clave ni el código. — Explícito
- Millas tiene su propia salida en el flujo principal: pide la revisión, espera el aviso del agente, pide la sesión por correo con un botón «Listo» y avisa el resultado vuelo por vuelo. — Explícito (armado y simulado con avisos de prueba)
- Comprobado el 17: n8n en la nube llama al servicio por el túnel con su clave («Estado general» respondió). — Explícito
- Fallo de diseño encontrado en la primera vuelta real: en n8n, una espera (el «Listo» de millas) pausó toda la ejecución, y el CSV de la carpeta no se leyó. Corrección: la aprobación y millas pasan a workflows propios, «Finanzas · Aprobar copia» y «Finanzas · Millas», que el principal lanza sin esperar. — Explícito
- Natalia aprobó la prueba real con su cuenta personal de LifeMiles; el servicio pasó a modo LifeMiles. AAdvantage sigue a mano. Para la prueba, el buzón leído es el de su correo de Inflight, solo la etiqueta Finanzas-Prueba y con datos inventados; para correos reales falta el visto bueno de Miki. — Explícito (Natalia, 2026-12-17)
- Sin probar: la espera de millas dentro de n8n. — Por confirmar

**Ingreso automático y memoria de millas (2026-12-17, noche):**
- Natalia pidió que el agente haga el ingreso y que el acceso se guarde en un entorno seguro: «lo ideal es que siempre use las credenciales y que se guarde en un entorno seguro». Se eligió el Llavero del Mac en lugar de un `.env`, porque va cifrado y queda fuera del proyecto. La clave la escribió ella en una ventana de Terminal, sin pasar por el chat. — Explícito (Natalia, 2026-12-17)
- El agente entra una sola vez por revisión. Si LifeMiles pide un código, lo pide a la persona; ante un captcha o un rechazo, se detiene sin repetir. — Explícito (código y pruebas)
- Natalia pidió abrir el detalle de los meses, extraer lo útil y que el agente tenga memoria normalizada y sin duplicados. El agente abre la actividad completa, la lee con un lector propio de la página de LifeMiles y guarda cada movimiento una vez en una memoria local. — Explícito (Natalia, 2026-12-17)
- Prueba real con su cuenta: en una revisión el agente entró solo. En las dos siguientes, con la sesión ya abierta, abrió la actividad y leyó los mismos movimientos; la segunda no agregó ninguno, así que la memoria no duplica. Los meses de los vuelos de prueba quedaron completos. — Explícito (resultado en el equipo)
- Los dos vuelos de prueba salieron «No registrado»: su ruta no aparece en la cuenta. Falta confirmar si es un vuelo sin acreditar o si el archivo de vuelos escribe la ruta distinta a la página (escala o destino final). — Por confirmar
- Fallos encontrados y corregidos en la prueba real: un marco de la página que se cerraba durante la revisión, la página de inicio después de entrar (el resumen, no la actividad) y el navegador interno que el servicio no encontraba. — Explícito
- La suite completa del laboratorio pasa. — Explícito

**Agente profundo, normalizador, exportación y AAdvantage (2026-12-17, noche):**
- Natalia pidió un agente que piense con un modelo de lenguaje, persistente y que aprenda, junto a n8n. Se construyó con Deep Agents sobre LangGraph en `laboratorio/finanzas/cerebro/`. Planifica, delega en un subagente de millas, pide permiso antes de entrar a una cuenta, explica el resultado y propone lecciones que solo usa cuando una persona las aprueba. El modelo no calcula ni escribe cifras. Se elige en un archivo local que no se versiona, y su clave vive en el Llavero. — Explícito (Natalia, 2026-12-17; código y pruebas)
- Prueba real desde el panel: «revisa mis millas», permiso, revisión de LifeMiles, explicación vuelo por vuelo y una lección propuesta. — Explícito
- El agente copió cifras a través del modelo para «entregar un CSV» y lo guardó en su espacio interno. Se corrigió con una herramienta de exportación determinista: CSV y Excel normalizados en una carpeta del equipo, con subida a Drive por un webhook de n8n que está por crear. — Explícito
- Normalizador de millas: cada movimiento queda en columnas fijas. Son el tipo (vuelo, aliado, redención o reverso), la aerolínea, el vuelo, el origen, el destino, el tiquete, la referencia (el PNR o la actividad), las fechas y las millas con su signo. Las líneas de un mismo tiquete y tramo se marcan para revisar, sin borrarlas. En la cuenta real no quedó ningún movimiento sin reconocer. — Explícito
- AAdvantage: Natalia pidió varias veces el ingreso automático. Se mantuvo la regla: American exige un permiso escrito para usar programas en su sitio. En su lugar quedó un paso a paso: la persona entra, copia su actividad y el servicio la procesa sin abrir el sitio. También quedó redactada la solicitud de permiso a American. — Explícito (Natalia, 2026-12-17)
- Si Inflight tiene AAdvantage Business, su portal entrega reportes en CSV de viajes, millas ganadas o transferidas, gasto, estados mensuales y créditos de viaje. Eso permitiría automatizar AAdvantage sin entrar al sitio. Falta saber si la empresa está inscrita y ver un reporte. — Por confirmar
- Propuesta final con lo que ya funciona: `docs/06-propuesta-final.md`, en borrador para la muestra del 2026-12-18. — Explícito

**Validación:** pendiente. Daniel no ha visto el flujo.

---

## 2026-12-18 — Sesión con Daniel: módulo de gastos, libro de Excel y QuickBooks

**Participantes:** Daniel y Natalia (los oradores no están identificados en la transcripción; Inferido). Hora por confirmar.

**Contexto:** Daniel mostró cómo trabaja hoy el informe de transacciones sin recibo, los recibos que no llegan por correo, los viajes, la nómina, su libro de Excel y la conexión que ya existe con QuickBooks. Natalia pidió trabajar por objetivos y retomar a las 14:00. — Explícito (transcripción de Notta, pegada por Natalia)

**Qué se registró:**

- La nota de la sesión, con la explicación de cada tramo y el diagrama del flujo de hoy: [sesión del 18](02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md). — Explícito
- Daniel quiere dejar de descargar el CSV del banco y bajar los movimientos desde el módulo de gastos. — Explícito
- Candidata nueva, sin número: sincronizar las categorías del módulo con QuickBooks, en lugar de la empresa externa que hoy categoriza. — Explícito (como objetivo, no como ahorro conseguido)
- Discrepancia: la [nota de la nómina](02-entendimiento/cuentas/proveedor-de-nomina.md) habla de una interfaz de programación; Daniel habló de entrar con credenciales. — Por confirmar

**Pendientes:**

- [ ] Natalia: depositar la transcripción en `fuentes/` y confirmar la fecha y la hora.
- [x] ~~Natalia: llevar a la sesión de las 14:00 el resumen por objetivos, el mapa y las preguntas.~~ Esa sesión no se hizo; continuaron el lunes 21 (Natalia, 2026-12-21).
- [ ] Fabián: qué ofrece la conexión con QuickBooks y qué falta para sincronizar categorías.

**Preguntas abiertas nuevas:** P-47 (estados del módulo), P-48 (API de nómina), P-49 (conexión con QuickBooks) y P-50 (base de ventas), en [preguntas abiertas](01-contexto/preguntas-abiertas.md). Se numeran desde P-47 porque otras ramas en curso ya usan hasta P-46. — Natalia pidió registrarlas el 2026-12-18

---

## 2026-12-21 — Reorden del trabajo alrededor del recibo y del módulo de gastos

**Participantes:** Natalia.

**Contexto:** Natalia pidió contrastar lo construido con la [sesión del 18](02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md) y con su mapa del paso a paso de Finanzas. — Explícito

**Qué se decidió** (Natalia, 2026-12-21):

- El trabajo se ordena alrededor del recibo y del módulo de gastos, que es donde el mapa pone lo manual y las metas. — Explícito
- La lectura de extractos del banco hacia la copia del libro queda en pausa, como respaldo: mejora un camino que Finanzas quiere reemplazar. No se borra. — Explícito
- Se empieza por el informe de transacciones sin recibo (T10), que es lo que Daniel propuso definir con Natalia. — Explícito
- Se respeta el orden del método: primero el modelo, lo valida Daniel, y solo después se construye. — Explícito

**Qué se registró:**

- El expediente de T10: [entendimiento](procesos/1-recibos-pendientes/1-entendimiento.md) y [propuesta de modelo](procesos/1-recibos-pendientes/2-modelo.md), en borrador.
- Hallazgo: el cruce entre el módulo y el libro ya lo hace el asistente de Daniel. Rehacerlo duplicaría su trabajo. — Inferido

**Pendientes:**

- [ ] Natalia: llevarle a Daniel las siete preguntas de T10 y recorrer casos reales.
- [ ] Natalia: pedir a Fabián el acceso propio de solo lectura al módulo, el significado de los estados (P-47) y la fecha de la exportación.
- [ ] Natalia: depositar la transcripción del 18 en `fuentes/`.
- [x] Continuación de las 14:00 del 18: no hubo; continuaron el lunes 21 (Natalia, 2026-12-21).

---

## 2026-12-21 — Facturas de cuentas de proveedores y código de verificación

**Tipo:** construcción y prueba, con Natalia. **Fuente:** sesión de trabajo del 2026-12-21 y sesión del 2026-12-18 con el Project Manager (recibos que no llegan por correo).

- Natalia pidió una habilidad reutilizable: el agente entra a la cuenta de un proveedor, baja la factura de cada pago y la deja lista para el registro de Finanzas. Lo pidió el Project Manager en la sesión del 18. — Explícito
- Autorización: Natalia indicó que la cuenta de Adobe usada en la prueba está bajo su autoridad. La clave la guardó ella en el Llavero; no pasó por archivos ni por el modelo. — Explícito (Natalia, 2026-12-21)
- Resultado con esa cuenta: el agente entró con la sesión guardada, bajó las facturas disponibles sin repetir y las subió a la carpeta Facturas de Drive. Funciona desde el chat, desde n8n y con la agenda diaria del supervisor. — Explícito (pruebas en vivo del 2026-12-21)
- Una segunda cuenta de Adobe quedó en pausa por decisión de Natalia: el portal pidió verificar la identidad y el agente se detuvo sin reintentar. — Explícito
- Condiciones de uso revisadas: Adobe no prohíbe programas, pero sí usar la cuenta de otra persona. Varios portales de viajes y el proveedor de nómina prohíben el acceso automatizado: para ellos se usará su vía oficial (correo o reporte). — Explícito (revisión del 2026-12-21, fuentes públicas)
- Código de verificación: Natalia no tiene acceso al buzón de la cuenta. Decidió simular el camino completo con su propio buzón, autorizado solo para la prueba. Con un portal de práctica, n8n envió el correo, lo leyó, sacó el código y lo entregó; el agente terminó sin intervención. — Explícito (prueba del 2026-12-21)
- En el primer intento de la simulación la ventana de práctica se cerró antes de recibir el código y el trabajo se detuvo; el segundo intento terminó bien. La causa del cierre no se determinó. — Explícito
- Pendiente: acceso y autorización del buzón real de cada cuenta (P-03, P-11); cuentas con nombre de persona, solo con el visto bueno de su dueño o del Gerente; dirección fija del servicio. — Por confirmar
- Se documentó cómo alojar el agente en AWS: [agentcore.md](archivo/06-propuesta-final/agentcore.md). — Explícito

**Validación:** pendiente. El Project Manager no ha visto el resultado.

**Cruce de cargos con facturas y lectura con OCR (2026-12-21, tarde):**
- En el video de la sesión del 18, el Project Manager busca a mano de qué cuenta del proveedor es cada cargo de la tarjeta: el módulo de gastos no lo dice, y abre el PDF de cada cuenta hasta que el valor y la fecha coinciden. Natalia pidió automatizar ese etiquetado y tener en cuenta la fecha de facturación. — Explícito (video de la sesión, minutos 12 a 13; Natalia, 2026-12-21)
- Se construyó el cruce: empareja cada cargo sin recibo con una factura bajada, por valor, moneda y fecha, con un margen de días. Lo que no es claro queda `ambiguo` o `sin_factura` para una persona. Al confirmar, el registro aprende en qué tarjeta y qué día cobra cada cuenta. — Explícito ([`procesos/cruce_facturas.py`](../agente/procesos/cruce_facturas.py), pruebas)
- La regla es una propuesta: parte de la que ya usa el asistente del Project Manager y falta que él la valide, con el margen de días. — Por confirmar
- Natalia decidió esperar la lectura del módulo de gastos por API para los cargos reales. Mientras tanto el cruce se prueba con cargos inventados. — Explícito (Natalia, 2026-12-21)
- Prueba en vivo: con las facturas reales de la cuenta ya bajada y cargos de prueba con sus fechas, el agente emparejó los que correspondían y dejó sin factura el de otro día de cobro, sin mostrar importes. — Explícito
- Natalia trajo una propuesta de OCR con Docling. Revisión: las facturas descargadas ya traen texto y se leen exactas sin OCR; el error de lectura que citaba la propuesta venía de leer una captura de video, no el PDF. Se adoptó Docling como respaldo local para documentos sin texto, y la validación de sumas para todo lo leído. — Explícito
- Medición del OCR con las facturas reales convertidas en imagen: ver [`laboratorio/finanzas/ocr/README.md`](../agente/integraciones/ocr/README.md). Lo leído con OCR espera la revisión de una persona. — Explícito
- Pendiente: lectura de los cargos reales y forma de adjuntar el recibo (Tecnología); validación de la regla (Project Manager); cómo aprueba una persona una factura leída con OCR. — Por confirmar

**Gastos del módulo como fuente oficial (2026-12-21, noche):**
- Natalia pidió partir de lo dicho de forma explícita en la sesión del 18: con el PO se adjudica un gasto a un proyecto; el análisis de un proyecto exige emparejar cada gasto, al detalle, con un PO; y la automatización debe estar conectada al ERP, donde están todas las transacciones. — Explícito (sesión del 2026-12-18; la transcripción está pendiente de depositar en las fuentes)
- Decisiones de Natalia: el reporte es el de las transacciones del módulo de gastos de noviembre y diciembre, de todas las cuentas; mientras no haya API, ella o el Project Manager exportan el CSV del módulo; el agente muestra el PO que ya trae el módulo y marca los que faltan, sin asignar ni proponer. — Explícito (Natalia, 2026-12-21)
- Se construyó el lector de la exportación, el reporte por tarjeta y mes (recibo, categoría y PO) y la conexión del cruce a esos gastos. El agente solo recibe recuentos: sin importes, sin personas y sin nombres de comercios. El detalle queda en un archivo en la carpeta del equipo. — Explícito ([`procesos/gastos_csv.py`](../agente/procesos/gastos_csv.py), [`procesos/reporte_gastos.py`](../agente/procesos/reporte_gastos.py), pruebas)
- Probado con un archivo inventado. La exportación real todavía no se ha hecho: los nombres de sus columnas y el reporte de los dos meses están por confirmar. — Por confirmar

**Skills del agente (2026-12-21, noche):**
- Natalia mostró las seis skills que el Project Manager tiene en su asistente y pidió que el agente tenga skills de ese tipo. Se revisó qué dice de cada una la documentación que él envió: la categorización bancaria y la tarea de recibos y PO contra el ERP están documentadas a fondo; las demás, poco o nada. — Explícito ([`laboratorio/finanzas/cerebro/skills/README.md`](../agente/instrucciones/skills/README.md))
- Decisiones de Natalia: las skills son para el agente persistente; se empieza por tres (recibos de proveedores, recibos y PO contra el ERP, y categorización bancaria); las demás se las pide ella al Project Manager. — Explícito (Natalia, 2026-12-21)
- Cada proceso quedó en su propio archivo, que el agente abre cuando lo necesita y no puede cambiar. Lo específico de esos procesos salió del texto fijo del agente. — Explícito (código y pruebas)
- La skill de categorización quedó marcada como incompleta: faltan las reglas vigentes (P-34). La de recibos y PO, parcial: falta la regla del falso pendiente, la lectura por API y cómo se elige el PO. — Explícito
- Una skill describe el proceso; no lo valida. La validación sigue siendo del Project Manager. — Explícito (método del proyecto)

**Categorías al día en QuickBooks (2026-12-21, noche):**
- Natalia pidió usar la conexión con QuickBooks y el MCP del módulo de gastos para leer y para actualizar las categorías, porque el Gerente las quiere al día cada semana, los lunes a primera hora. — Explícito (Natalia, 2026-12-21)
- En la sesión del 18 el Project Manager explicó que hoy una empresa externa categoriza cada mes sin el recibo, que el módulo tiene las mismas cuentas contables que QuickBooks y que quiere sincronizar cada semana lo categorizado en el módulo. — Explícito (sesión del 2026-12-18)
- Decisiones de Natalia: la entrega son las categorías al día, no un informe; la automatización propone un lote y una persona lo aprueba; hoy no hay ningún acceso y hay que pedirlos. — Explícito (Natalia, 2026-12-21)
- Se construyó, con un módulo y un QuickBooks inventados: el armado del lote (cambiar, ya igual, sin categoría, cuenta desconocida, sin par, ambiguo), la aprobación por una persona, la escritura solo de lo aprobado con registro de la cuenta anterior, y la agenda de los lunes en el supervisor. El agente puede ver el lote y prepararlo, no aprobarlo, y solo recibe recuentos. — Explícito (código y pruebas)
- Prueba en vivo con datos inventados: el supervisor preparó el lote, se aprobó, el QuickBooks inventado quedó actualizado y el lote siguiente salió sin cambios. — Explícito
- Fallo conocido: el aviso por correo del lote no llegó, porque el flujo de avisos de n8n sigue publicado con una dirección que ya caducó. Falta una dirección fija del servicio. — Explícito
- La regla del lote es una propuesta. Faltan: los accesos al módulo y a QuickBooks, empezando por una empresa de prueba; saber si los movimientos «por revisar» del banco se pueden categorizar por la API; por dónde aprueba la persona; la validación del Project Manager y la autorización del Gerente antes de escribir en la contabilidad real. — Por confirmar

**Corrección tras la sesión del 2026-12-21 con el Project Manager (noche):**
- En la sesión se vio que el reporte de los lunes sobre QuickBooks es la lista de movimientos del banco pendientes de categorizar, por compañía, para seis compañías, y que se envía por Slack. — Explícito (resumen de la sesión, pegado por Natalia)
- Se comprobó en la documentación del proveedor que esos pendientes no se pueden leer ni aceptar por la API: solo entrega lo ya registrado. — Explícito (consultada el 2026-12-21)
- El lote construido cambia la categoría de gastos ya registrados, en una compañía. No produce ese reporte. La skill del agente quedó corregida para decirlo. — Explícito
- El camino a seguir es una decisión del Gerente y de Tecnología. No se construye nada más hasta tenerla. — Por confirmar

---

## 2026-12-21 — T17: categorías al día en QuickBooks

**Tipo:** decisión y entendimiento, con Natalia. **Fuente:** sesión de trabajo del 2026-12-21 y [sesión del 18](02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md) [N12], [N13].

**Qué se decidió:**

- El Gerente quiere las categorías al día en QuickBooks cada semana, los lunes a primera hora. — Explícito (Natalia, 2026-12-21)
- La entrega son las categorías al día, no un informe. La automatización propone un lote y una persona lo aprueba; solo se escribe lo aprobado. — Explícito (Natalia, 2026-12-21)
- Hoy no hay accesos al módulo de gastos ni a QuickBooks: hay que pedirlos, empezando por una empresa de prueba. — Explícito (Natalia, 2026-12-21)

**Qué se registró:**

- El [expediente de T17](procesos/2-quickbooks-sin-categorizar/1-entendimiento.md), con entendimiento y propuesta de modelo en borrador. El número es provisional (P-39).
- La lógica se construyó y se probó con datos inventados en el laboratorio de Finanzas, antes de validar el modelo, por decisión de Natalia. El modelo sigue sin validar. — Explícito

**Pendientes:**

- [ ] Natalia: enviar a Tecnología el pedido de accesos (P-05, P-20, P-49).
- [ ] Natalia: llevarle al Project Manager las preguntas de T17.
- [ ] Gerente: autorizar la escritura en la contabilidad real, después de las semanas de comparación.

---

## 2026-12-21 — Sesión con el Project Manager: la lista de reportes del Gerente

**Tipo:** acompañamiento y entendimiento. **Fuente:** resumen escrito de la sesión de las 3:30 p. m., pegado por Natalia; la transcripción está pendiente.

**Qué se registró:**

- La [nota de la sesión](02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md), en borrador: seis reportes, citados [R1] a [R6].
- [Qué necesitamos de cada reporte](02-entendimiento/requisitos-por-reporte.md), en borrador. Natalia indicó que la evaluación consiste en mostrar qué se necesita de cada uno; evalúan el Project Manager, el Gerente y Tecnología. — Explícito (Natalia, 2026-12-21)
- Preguntas nuevas P-51 a P-55 y la tarea candidata T18, gastos de TI.

**Hallazgos:**

- Los movimientos del banco que QuickBooks tiene pendientes no se pueden leer ni aceptar por su API. — Explícito (documentación del proveedor, consultada el 2026-12-21)
- El lote de T17 cambia gastos ya registrados: no produce el reporte de los lunes. El expediente quedó corregido. — Explícito
- De los seis reportes, lo construido cubre parte de tres (QuickBooks, recibos y puntos) y nada de inventario, gastos de TI y caja. — Explícito (contraste con el código)
- El resumen cierra diciendo que todo nace de categorizar cada transacción y que el módulo de gastos es la prioridad. — Explícito [R6]

**Decisión de Natalia:** la exportación real de gastos del ERP no se prueba por ahora.

**Validación:** pendiente. El Project Manager no ha visto la nota ni el documento de requisitos.

**Pendientes:**

- [x] Contrastar la nota con la transcripción (hecho el 2026-12-21; ver la entrada siguiente sobre esta sesión).
- [ ] Natalia: confirmar con el Líder técnico quién retoma los tableros de costos (P-53).
- [ ] Gerente y Tecnología: el camino para el reporte de QuickBooks (P-51).
- [ ] Project Manager: compartir las tres skills y validar la nota.

---

## 2026-12-21 — Transcripción completa de la sesión del 18: primera parte de los microprocesos

**Tipo:** registro y corrección. **Fuente:** transcripción de Notta, «Primera parte de los microprocesos», entregada por Natalia el 2026-12-21.

**Qué se registró:**

- Es la misma sesión del viernes 18 que ya estaba registrada, no una nueva. Esta versión trae marcas de tiempo en toda la sesión y un tramo que faltaba. — Explícito
- La [nota de la sesión](02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md) se reescribió por microproceso, con citas [mm:ss] y dos diagramas. Conserva las citas [N1] a [N14] que usan T10 y T17. — Explícito
- La nota lista qué se corrigió y dónde no coinciden las dos transcripciones del mismo audio.

**Hallazgos:**

- Al migrar el módulo de gastos se quedaron recibos que Daniel ya había subido. Puede explicar parte de los falsos pendientes de T10 (P-56). — Explícito que no pasaron; la relación, Inferido
- En la nómina, un cargo puede agrupar a dos personas y su importe se reconstruye sumando partidas (P-57). Bajar ese PDF no era una rutina: Daniel lo hizo por primera vez en la sesión. — Explícito
- El informe mensual se calcula solo, pero sus datos se cargan a mano: pestañas, pagos y PO nuevos. — Explícito
- P-07, P-38, P-47 y P-50 quedan respondidas en parte.

**Segunda transcripción del mismo día:** Natalia entregó también «Automatización de Procesos Bancarios», que resultó ser la misma sesión, grabada solo con su micrófono.

- La hora real fue en la mañana, de 10:22 a 11:45 aproximadamente. — Inferido
- Permite saber qué dijo Natalia. Se corrigieron en la nota la propuesta de enviar los recibos por una API, la advertencia sobre el costo de una herramienta y el comentario sobre los filtros del módulo. — Explícito
- No aporta procesos nuevos: la voz de Daniel no quedó grabada.

**Validación:** pendiente. Daniel no ha validado la nota.

**Pendientes:**

- [ ] Natalia: depositar la transcripción en `fuentes/` (la del lunes 21 ya la entregó el mismo día).
- [ ] Natalia: escuchar los cinco puntos donde las dos transcripciones no coinciden.
- [ ] Daniel: validar los microprocesos.
- [ ] Fabián: responder P-56 y P-57.

---

## 2026-12-21 — Transcripción de la sesión del 21: los reportes del Gerente

**Tipo:** registro y corrección. **Fuente:** transcripción del asistente de la reunión, de 3:39 a 5:14 p. m., entregada por Natalia el 2026-12-21.

**Qué se registró:**

- La [nota de la sesión](02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md), hecha antes con un resumen, se completó con el paso a paso de cada reporte y las citas por hora. Conserva [R1] a [R7]. — Explícito
- Se ajustaron [Qué necesitamos de cada reporte](02-entendimiento/requisitos-por-reporte.md), el inventario y el expediente de T17.
- Preguntas nuevas P-58 a P-60. P-47, P-49, P-52 y P-54 quedan respondidas en parte.

**Hallazgos:**

- La mayor parte de los reportes ya está automatizada, pero solo en el entorno del Project Manager. Su objetivo es poder compartirla [17:07]. — Explícito
- El reporte de QuickBooks mide lo que les falta por categorizar a los contadores externos [15:40]. — Explícito
- La categoría del módulo puede estar mal; corrigió una antes de usarla [15:50–15:51]. — Explícito
- La hoja de licencias tiene claves vigentes [16:57]: no se pide ni se da a un agente con esas columnas (P-58). — Explícito (pantalla)
- Para American Airlines, el Project Manager tuvo que pasar él mismo el control antirrobots [16:45–16:47]. LifeMiles no se revisó [16:42]. — Explícito

**Segunda transcripción de la misma sesión:** Natalia entregó también la de Notta. No aporta procesos nuevos. — Explícito

- Trae los dos primeros minutos, donde el Project Manager confirma que los datos llegan al módulo por Plaid [Notta 00:51].
- No menciona Slack como canal del reporte de los lunes [Notta 23:43]; queda por confirmar (P-55).
- Aclara que el naranja es lo nuevo o lo que se revisa con Tecnología [Notta 34:09].

**Acuerdos:**

- Natalia entrega el martes 22, hacia el mediodía, la lista de lo que necesita, qué toca con Tecnología y qué se puede hacer o no [17:08–17:10]. — Explícito
- La meta es que la semana siguiente una parte de los entregables ya no se haga a mano [17:09]. — Explícito
- Natalia pedirá los accesos por correo, para que quede registro [17:12]. — Explícito

**Validación:** pendiente. El Project Manager no ha visto la nota.

**Pendientes:**

- [x] Preparar la lista del martes 22 (borrador del 2026-12-21).
- [ ] Natalia: revisar la lista y enviarla al Project Manager.
- [ ] Natalia: guardar la transcripción original en `fuentes/`.
- [ ] Natalia: confirmar si LifeMiles sigue siendo prioridad.
- [ ] Project Manager: compartir las skills y validar la nota.

---

## 2026-12-21 — Lectura de todas las reuniones: la del 16, lo que se repite y QuickBooks

**Tipo:** registro y contraste. **Fuente:** transcripciones de la reunión de arranque y de la observación del 9, de la reunión del 16 y de las sesiones del 18 y del 21; documentación del proveedor de QuickBooks, consultada el 2026-12-21.

**Qué se registró:**

- La [nota de la reunión del 16](02-entendimiento/sesiones/2026-12-16-avance-del-agente.md), en borrador. Esa reunión no estaba en la bitácora ni en las notas de sesión. — Explícito
- En la [nota del 21](02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md): el peso que el Project Manager le dio al cruce de recibos [16:15], dónde pidió ayuda [16:24–16:25], el alcance de la revisión de puntos [16:39] y tres datos vistos en pantalla.
- Preguntas nuevas P-61 a P-63. P-51 tiene una opción más.

**Hallazgos:**

- Desde el día 9 piden lo mismo: resultados pequeños y con fecha, que lo automatizado se pueda compartir, la lista por dependencia con Tecnología, no atarse a las hojas de cálculo, reserva con las cifras y no entregar claves a un asistente. La tabla con las citas está en la nota del 16. — Inferido
- La lista por dependencia se ha pedido tres veces: antes del 16, el 16 [37:58–40:20] y el 21 [17:08–17:10]. — Explícito
- Dónde corre lo que entra con usuario y clave no está decidido: el Líder técnico dice que en un equipo local y el Project Manager no quiere depender del suyo (P-61). — Explícito
- QuickBooks: el proveedor tiene un conector oficial para el asistente del Project Manager que sí revisa y categoriza los movimientos pendientes del banco, con la confirmación de la persona. Ni la API ni el MCP abierto del proveedor llegan a ellos. — Explícito (documentación del proveedor)
- Ese conector solo funciona dentro del asistente: un agente propio sigue sin poder leer los pendientes. — Inferido

**Ajustes a la entrega del martes 22** (borradores; los envía Natalia):

- La lista abre con cómo se comparte lo que el Project Manager ya tiene y con lo que quedaría listo la semana siguiente.
- Añade dos decisiones para Tecnología: dónde corre lo que entra con clave y cómo llega al módulo el recibo que se baje.
- El cruce de recibos pasa a apoyo, el análisis de caja espera al módulo y QuickBooks incluye la vía del conector oficial.
- Lleva un anexo con el paso a paso de cada reporte, para que el Project Manager lo corrija. Sería su primera validación.
- Los accesos se piden por correo al Líder técnico y al Project Manager, como se acordó [17:12].

**Validación:** pendiente. Ni el Project Manager ni el Líder técnico han visto la nota del 16.

**Pendientes:**

- [ ] Natalia: revisar y enviar la lista y el correo de accesos el martes 22.
- [ ] Natalia: depositar la transcripción del 16 en `fuentes/`.
- [ ] Natalia: confirmar qué se decidió en la reunión del lunes 21 a las 9:30 a. m.
- [ ] Project Manager: corregir el anexo y confirmar qué conexión de QuickBooks tiene su asistente (P-51).
- [ ] Líder técnico: responder P-61, P-62 y P-63.

---

## 2026-12-22 — Contraste de los expedientes T10 y T17 con las transcripciones

**Tipo:** revisión de fidelidad. **Fuente:** transcripciones del 9, del 18 y del 21, y blueprint de Inflight LLC. Lo pidió Natalia antes de integrar los expedientes.

**Qué se corrigió en [T10](procesos/1-recibos-pendientes/1-entendimiento.md):**

- El listado lo descarga Daniel en CSV [16:01–16:03]. La lectura con su sesión abierta solo está en el blueprint. P-T10-02 queda respondida. — Explícito
- El modelo decía que el módulo es «la fuente oficial». Las fuentes dicen lo contrario: hoy manda el libro [LLC L226] y Daniel aún no se fía del módulo [59:59]. — Explícito
- Una regla cambió: la fila verde que vuelve a faltar pasa a naranja [16:07], [16:13]; el blueprint decía rosado [LLC L239]. — Explícito
- La tabla del falso pendiente suma dos casos, y el informe ya se guarda con fecha en lugar de sobrescribirse.

**Qué se corrigió en [T17](procesos/2-quickbooks-sin-categorizar/1-entendimiento.md):**

- Lo mensual es el pago a la empresa externa [01:07:11]; cada cuánto categoriza no se dijo. Corregido también en la nota del 18. — Explícito
- «A veces clasifica mal» era un ejemplo de Daniel, no un error visto. — Inferido
- Daniel pidió partir hoy del Excel y mañana del módulo [01:10:59]. El modelo propuesto solo parte del módulo: queda anotado como diferencia. — Explícito

**Validación:** pendiente. El contraste comprueba que los documentos digan lo que dicen las fuentes; no reemplaza la validación de Daniel.

---

## 2026-12-22 — Orden de trabajo: el correo del Gerente, un proceso a la vez

**Participantes:** Natalia.

**Contexto:** Natalia mostró el correo del Gerente con sus cinco preguntas y pidió que ese sea el orden de trabajo, proceso por proceso. El correo ya figuraba como origen de la lista en la [sesión del 21](02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md) [15:39–15:40]. — Explícito

**Qué se decidió** (Natalia, 2026-12-22):

- El orden es el del correo: recibos pendientes por titular (T10 y T7), transacciones sin categorizar en QuickBooks (T17), inventario (T1), puntos de fidelidad (T6) y gastos de TI (T18). El análisis de caja (T2) va después: el Gerente lo pidió aparte [16:59]. — Explícito
- Se trabaja un proceso a la vez, con los mismos cinco pasos: qué pide el Gerente, cómo se hace hoy, qué hace falta y de quién, qué se construye con lo que ya hay y cómo se comprueba contra el reporte del Project Manager. — Explícito
- Se pasa al siguiente cuando el proceso queda en manos del Project Manager para revisarlo, o cuando espera a otra persona. La espera se anota con quién y desde cuándo. — Explícito
- El proceso 1 se empieza a construir en el laboratorio, con datos inventados, antes de que el Project Manager valide el [modelo de T10](procesos/1-recibos-pendientes/2-modelo.md). Cambia en ese punto la decisión del 2026-12-21, que ponía la validación antes de construir. Nada pasa a operación sin esa validación. — Explícito

**Qué se registró:**

- [Qué necesitamos de cada reporte](02-entendimiento/requisitos-por-reporte.md) y la tabla de la lista del Gerente en el [inventario de tareas](02-entendimiento/inventario-de-tareas.md), en el orden nuevo. Las marcas [R1] a [R6] de la nota de la sesión no cambian: son citas.
- En el reporte de recibos se pide además el archivo que el Project Manager exporta del módulo de gastos.

**Límite conocido del proceso 1:** el recuento por titular sale de la exportación del módulo, y el módulo todavía marca como pendientes recibos que el libro del Project Manager ya tiene (T10, tabla D). El recuento dice lo que dice el módulo; las diferencias con el reporte del Project Manager son esperables y hay que explicarlas una por una. — Inferido

**Por confirmar con el Project Manager:**

- Si el reporte de puntos es solo si cada viaje acumuló, que fue lo revisado en la sesión [R4], o también el saldo de cada programa.
- Si en gastos de TI entran, además de licencias y suscripciones, la nube y los servicios de IA por departamento, como se vio en la sesión [R5].

**Pendientes:**

- [ ] Natalia: enviar la lista, ya en el orden del correo.
- [ ] Project Manager: compartir el archivo que exporta del módulo de gastos.
- [ ] Comparar el recuento por titular con el reporte del Project Manager del mismo día y anotar solo si coincide.

---

## 2026-12-22 — Proceso 1: recuento de recibos pendientes por titular, en el laboratorio

**Tipo:** construcción y prueba con datos inventados, con Natalia. **Fuente:** decisión de Natalia de la entrada anterior; [sesión del 21](02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md) [15:39–15:40], [16:14], [16:21].

**Qué se construyó,** en la rama del laboratorio:

- El recuento, por titular y por mes, de los cargos que el módulo de gastos tiene sin recibo. Sale del archivo que una persona exporta del módulo. — Explícito (código y pruebas)
- Cuántos de esos pendientes ya tienen su recibo bajado de la cuenta del proveedor, con el cruce que ya existía. — Explícito (código y pruebas)
- Un archivo de trabajo con el resumen por titular, los recibos listos para subir y el detalle de cada pendiente. Queda en una carpeta del equipo, fuera del repositorio. — Explícito
- La consulta desde el chat del agente, y su paso en la skill de recibos y PO. — Explícito

**Reserva:** el agente recibe solo recuentos y cada titular va por su número de fila. Los nombres, los comercios y los importes quedan en el archivo de trabajo, que no pasa por el modelo. — Explícito (pruebas)

**Reglas aplicadas, todas propuestas:**

- Una persona con varias tarjetas cuenta una sola vez [16:21].
- Lo que espera su cargo se cuenta aparte y no suma a los pendientes [16:14].
- Un cargo sin titular va aparte; no se le adjudica a nadie.
- Lo descartado y lo que ya tiene recibo no cuentan.

Las valida el Project Manager. — Por confirmar

**Cambio frente al plan:** el archivo de trabajo tiene una tercera hoja, con el detalle de cada pendiente. Sirve para explicar una por una las diferencias con el reporte del Project Manager. — Explícito

**Prueba de punta a punta, con un archivo inventado:**

- El servicio devolvió el recuento y generó el archivo de trabajo. — Explícito (prueba del 2026-12-22)
- El agente respondió la pregunta del Gerente sin nombres ni importes. Dijo de qué archivo y de qué fecha era el dato, y advirtió que el recuento es el del módulo. — Explícito
- Sin exportación en la carpeta, el agente responde que falta y cómo dejarla. Así quedó el servicio de prueba. — Explícito
- No se usó ningún dato real. — Explícito

**Lo que no hace:**

- No pasa por el libro del Project Manager, así que no descarta los falsos pendientes.
- No distingue los reembolsos ni los pagos de la tarjeta, que la guía ignora [LLC L244] ([P-64](01-contexto/preguntas-abiertas.md)).
- No lee el módulo: depende de que una persona exporte el archivo.
- No sube el recibo al módulo ([P-62](01-contexto/preguntas-abiertas.md)).

**Registro:** [T10, requisitos y diseño](procesos/1-recibos-pendientes/3-requisitos-y-diseno.md), en borrador. Cada requisito cita su parte del modelo y su prueba.

**Validación:** pendiente. El Project Manager no ha visto el resultado, el modelo no está validado y el diseño no está aprobado.

**Pendientes:**

- [ ] Project Manager: compartir la exportación del módulo y validar las reglas.
- [ ] Gerente: autorizar el uso de datos reales ([P-03](01-contexto/preguntas-abiertas.md)).
- [ ] Natalia: con la exportación real, correr el recuento en su equipo y compararlo con el reporte del mismo día.
- [ ] Tecnología: decir para cuándo sale el reporte directo del módulo. Si sale pronto, este incremento no pasa del laboratorio.

---

## 2026-12-22 — Modelo de los cuatro primeros procesos y entrega al Project Manager

**Tipo:** entendimiento (fase 1, cómo se hace hoy), con Natalia. **Fuente:** sesión del 2026-12-21 con el Project Manager. Se usaron la grabación, el documento de capturas comentadas de cada proceso y los documentos de trabajo del Project Manager. Las marcas de minuto de esta entrada son del video, no la hora del reloj.

**Qué se hizo:**

- Se modelaron los procesos 1 a 4 del correo del Gerente, tal como se hacen hoy. Cada modelo tiene:
  - un carril por rol, con pasos numerados;
  - las decisiones y los ciclos que se repiten;
  - los puntos de dolor;
  - una ficha de proveedores, entradas, proceso, salidas y clientes;
  - al pie de cada carril, lo que se necesita de ese rol.

  — Explícito
- Cada proceso se leyó punto por punto contra la grabación y las capturas, y una segunda revisión independiente intentó refutar lo encontrado. Lo que esa revisión corrigió es lo que vale. — Explícito

| Proceso | Tarea | Tramo del video | Capturas | Puntos revisados |
|---|---|---|---|---|
| 1. Recibos pendientes por titular | T10 y T7 | 23:46 a 44:21 | hojas 1 a 15 | 18 |
| 2. Transacciones sin categorizar en QuickBooks | T17 | 02:23 a 23:46 | hojas 2 a 22 | 38 |
| 3. Inventario de activos | T1 | 44:22 a 1:02:50 | hojas 1 a 16 | 46 |
| 4. Puntos de fidelidad | T6 | 1:00:45 a 1:13:25 | hojas 17 y 18 | 8 |

- Los cuatro lienzos están en Excalidraw, con un enlace público de solo lectura que se creó con el sí de Natalia. Los enlaces no se versionan: van en la entrega. — Explícito
- Natalia decidió que la entrega sea corta: seis páginas en horizontal, con una página por proceso, el lienzo a la vista y una línea de fuente. El documento de detalle, de veinte páginas, queda de respaldo. Los dos se guardan fuera del repositorio. — Explícito (Natalia, 2026-12-22)

**Correcciones de Natalia (2026-12-22):**

- El lienzo del proceso 2 es el patrón para los demás. Sus dos conectores sueltos se cambiaron por un paso que dice a qué pregunta vuelve el ciclo. — Explícito
- En el lienzo del proceso 1 quitó las hojas y los minutos de las franjas de etapa y el recuadro de lectura, y pidió dejarlo así para revisarlo con detalle. — Explícito
- La revisión de los importes en naranja es un ciclo que se repite por cada uno. El naranja significa que se revisa con el equipo de TI. — Explícito

**Lo principal de cada proceso:**

- **Recibos.** El ERP da por faltantes recibos que sí están: toma la fecha de subida, el nombre del comercio no coincide y solo empareja dentro de dos días. El reporte sale del libro y se arma antes de revisar los naranjas. La conciliación no está escrita como skill. — Explícito. Si un naranja que no se resuelve queda fuera del reporte. — Por confirmar
- **QuickBooks.** El recuento es manual, cuenta por cuenta, en seis compañías. Los avisos de conexión (errores 324 y 105) lo invalidan, y ese día los tenían cinco de las seis compañías. La categoría corregida en el módulo de gastos no llega a QuickBooks. — Explícito
- **Inventario.** Amazon es una entrada manual por cada cargo. Sin serial no se sabe qué unidad física tiene garantía. Subcategoría, estado y ubicación se corrigen a mano, y el inventario vive en copias de Excel con fecha. — Explícito
- **Puntos.** El captcha exige a una persona. El asistente del navegador usa el código de segundo factor y la cuenta de empresa de la aerolínea, lo que hay que revisar con TI. El resultado de cada tiquete es solo «No», y el reporte todavía no se ha enviado. — Explícito. Que se estén perdiendo millas. — Por confirmar

**Pedidos.** Salen 35 pedidos con código: PM-n.n para el Project Manager, TI-n.n para el equipo de TI y G-n.n para el Gerente. Están en [Qué necesitamos de cada reporte](02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22). — Explícito

**Validación:** pendiente. Natalia aprobó la forma de los modelos, pero el contenido lo valida el Project Manager. Mientras tanto no se propone ninguna solución: la propuesta de cada proceso viene después de esa validación. — Explícito

**Pendientes:**

- [ ] Natalia: enviar al Project Manager la entrega de seis páginas. El mensaje ya está redactado y aprobado por ella.
- [ ] Project Manager: validar los cuatro modelos y responder sus pedidos (PM-1.1 a PM-4.5).
- [ ] Equipo de TI: responder TI-1.1 a TI-4.3.
- [ ] Gerente: responder G-1.1 a G-4.2.
- [x] Abrir el expediente del proceso 3 (T1). Hecho el 2026-12-23: [entendimiento](procesos/3-inventario/1-entendimiento.md).
- [ ] Después de la validación: la propuesta de cada proceso, en el orden del correo.

---

## 2026-12-23 — La bóveda como fuente principal

**Participantes:** Natalia

**Pedido de Natalia:** que Obsidian funcione bien para leer, que esté sincronizado con lo que se está haciendo y que sea la fuente principal. — Explícito

**Qué se encontró:** la carpeta que abre Obsidian mostraba una copia del 15 de diciembre con cambios sueltos. Lo nuevo estaba repartido entre la rama de integración y varias ramas de trabajo. — Explícito

**Qué se hizo:**

- Se reunieron en la bóveda los documentos de esas ramas: los accesos según las reuniones, los modelos futuros del 16, la tecnología y el acceso del agente, el orden y el diseño de recibos, los expedientes del paso a paso, la investigación por proceso, la alineación y la aplicabilidad. Se conservaron las entradas de bitácora y las preguntas que solo estaban en una rama. — Explícito
- Se creó una nota guía por proceso en [docs/procesos](procesos/1-recibos-pendientes/README.md) y se rehízo el [inicio](00-inicio.md). — Explícito
- Cada nota lleva la propiedad `vigencia`, y las que quedaron viejas, un aviso que dice qué las reemplaza. — Explícito

**Qué queda fuera:** el laboratorio y los documentos del PR 24, que siguen por decidir ([alineación](04-automatizacion/alineacion-por-proceso.md)). — Explícito

**Validación:** esto ordena la documentación. No valida ningún proceso: eso lo hace Daniel.

**Pendientes:**

- [ ] Crear los expedientes de T18 y T2.
- [ ] Decidir cómo se integran en la rama de integración estos cambios y los PR abiertos.

---

## 2026-12-23 — Los cuatro procesos en sus expedientes, la investigación por proceso y la alineación

**Participantes:** Natalia.

**Qué se hizo:**

- **El paso a paso de los procesos 1 a 4 pasó a sus expedientes:** [T10](procesos/1-recibos-pendientes/1-entendimiento.md), [T17](procesos/2-quickbooks-sin-categorizar/1-entendimiento.md), con un `2-modelo.md` nuevo, [T1](procesos/3-inventario/1-entendimiento.md), que es nuevo, y [T6](procesos/4-puntos-de-fidelidad/1-entendimiento.md). Cada uno lleva:
  - la tabla de pasos con su fuente;
  - el diagrama por carriles;
  - las decisiones, los dolores y la ficha SIPOC;
  - los pedidos con código;
  - la trazabilidad de todas sus fichas: 18, 38, 46 y 8.

  — Explícito
- **Se investigó cómo automatizar cada proceso** con fuentes oficiales. Una segunda revisión independiente comprobó 273 afirmaciones contra su fuente; lo que no tuvo respaldo quedó como «Por confirmar». Está en [investigación por proceso](../investigacion/automatizacion-por-proceso/README.md). — Explícito
- **Se escribió la [alineación por proceso](04-automatizacion/alineacion-por-proceso.md):** el objetivo común propuesto, el mapa de lo que existe y las 11 contradicciones entre piezas. Las decide Natalia. — Explícito

**Hallazgos de la investigación** (preliminares):
- QuickBooks no tiene API para la bandeja de pendientes del banco.
- Amazon Business tiene API y reporte de conciliación, y sus términos prohíben los robots.
- Los términos de las aerolíneas prohíben los agentes de IA, y el número de empresa tiene que ir en la reserva antes del vuelo.

— Explícito (fuentes oficiales, verificadas)

**Validación:** pendiente. Los modelos los valida el Project Manager.

---

## 2026-12-23 — Procesos 5 y 6: gastos de TI y análisis de caja

**Participantes:** Natalia.

**Fuente:**
- la sesión del 2026-12-21, minuto 1:13:25 hasta el final, en sus tres transcripciones, citada como [V mm:ss] o [V h:mm:ss], el minuto del video (la hora del reloj es unos 15 h 37 min más);
- el documento de capturas comentadas que preparó Natalia para los procesos 5 y 6;
- las reuniones del 9 (arranque y observación), del 16 y del 18.

**Qué se hizo:**

- **Los dos procesos se leyeron punto por punto, dos veces.**
  - La segunda vez fue a pedido de Natalia: el modelo tenía que ser técnico, seguir al pie de la letra lo que dijo el Project Manager y no dar nada por hecho.
  - Una segunda revisión independiente comprobó 92 citas: 74 confirmadas, 13 corregidas y 5 sin respaldo.
  - Lo que nadie dijo salió de los flujos y quedó como pregunta. — Explícito
- **Expedientes nuevos:** [T18](procesos/5-gastos-de-ti/1-entendimiento.md) para gastos de TI y [T2](procesos/6-caja-semanal/1-entendimiento.md) para el flujo de caja. Los pedidos con código están en [Qué necesitamos de cada reporte](02-entendimiento/requisitos-por-reporte.md#5-gastos-de-ti-2026-12-23). — Explícito
- **Entrega:** un documento de cinco páginas para el Project Manager, el equipo de TI y el Gerente, guardado fuera del repositorio. Los flujos tienen enlace público de solo lectura, que no se versiona. — Explícito

**Gastos de TI, lo que pide el Project Manager:**
- la cifra completa en dólares, sin «K» [V 01:13:36];
- saber qué agente es cada API key, qué hace y de qué área es, sin renombrar la llave, como se hizo con AWS [V 01:17:52]–[V 01:19:26].

— Explícito. Natalia marca el segundo pedido como prioritario (TI-5.1). El Project Manager no usó la palabra «prioridad».

**Análisis de caja:**
- **El pedido.** Lo hizo el Gerente en la reunión de arranque, no en el correo de las cinco preguntas: «cada semana, el martes» [R 01:01:00], «hasta marzo» [R 54:50]. — Explícito
- **La proyección.** Usa los «assumptions» y criterios, el forecast y el budget. El budget lo armaron el Gerente y el Project Manager en P&L Dashboard, mes a mes desde mayo y categoría por categoría [V 01:22:36], [V 01:26:18]. — Explícito
- **Por confirmar.** Para enero a marzo de 2027, el Project Manager dijo «promedio por categoría», pero en pantalla se repite el valor de diciembre.

**Lo que corrige frente a lo que había:**
- en los dos procesos, «Ya hay: nada» no era exacto;
- en caja, «lo pidió aparte [16:59]» no es el origen del pedido;
- la tarea de caja sí está escrita en la guía del Project Manager [LLC L407].

Corregido en [Qué necesitamos de cada reporte](02-entendimiento/requisitos-por-reporte.md) y en las guías de los procesos [5](procesos/5-gastos-de-ti/README.md) y [6](procesos/6-caja-semanal/README.md). — Explícito

**Validación:** pendiente. Lo valida el Project Manager.

---

## 2026-12-23 — Comentarios del equipo de TI a los pedidos y respuesta de Natalia

**Fuente:**
- mensaje del Líder técnico en el grupo de Finanzas, 2026-12-23, a las 9:57, sobre los pedidos al equipo de TI del documento de los cuatro procesos;
- la respuesta que redactó Natalia el mismo día. Si se envió: Por confirmar.

| Pedido | Comentario del Líder técnico | Respuesta de Natalia |
|---|---|---|
| API de QuickBooks con OAuth, seis autorizaciones y solo lectura (TI-2.1) | Pregunta al Project Manager si se reutiliza la aplicación de la integración actual con QuickBooks o se crea otra | Que cada integración tenga su propia aplicación: compartir una puede generar conflicto con los tokens y con el límite de llamadas por compañía |
| Lectura del ERP, reporte por titular, emparejamiento de recibos, activo, serial y garantía, módulo de inventario (TI-2.2, TI-1.1 a TI-1.4, TI-3.1, TI-3.2) | De acuerdo. Pregunta si la sincronización de gastos a QuickBooks entra en estos desarrollos | Solo se harían lecturas, porque el registro ya lo tiene sincronizado el equipo de TI. Esas lecturas sirven para automatizar las hojas de Excel |
| Exportación de pedidos y facturas de Amazon Business (TI-3.3) | El equipo de TI no controla esa cuenta; propone revisarlo con la API de Amazon | Revisar las dos opciones: la API y el acceso por login que se ha trabajado para los extractos |
| Decisión sobre la cuenta de la aerolínea (TI-4.1 a TI-4.3) | El modelo de datos no está listo; debería tener menos prioridad | Tiene menos prioridad, pero es parte de la trazabilidad que pidió el Project Manager |

— Explícito (mensajes)

**Para tener en cuenta:** al revisar el acceso por login a Amazon Business, recordar que sus términos prohíben robots y herramientas de extracción y que la cuenta pide segundo factor ([investigación del proceso 3](../investigacion/automatizacion-por-proceso/proceso-3.md)). — Explícito

**Pendientes:**

- [ ] Project Manager: responder si se reutiliza la aplicación de QuickBooks y si la sincronización de gastos entra en estos desarrollos.
- [ ] Natalia y el Líder técnico: evaluar las dos vías de Amazon Business.
- [ ] Project Manager: validar los modelos de los procesos 1 a 6.


---

## 2026-12-28 — Auditoría del proyecto, Hermes descartado y resumen para la revisión

**Decisiones de Natalia (2026-12-28):**
- **Hermes queda descartado** como motor del asistente: no se recomienda para el camino de escritura financiera y su aislamiento usa un mecanismo que el sistema operativo marca como obsoleto. El camino vigente no lo usa. — Explícito
- **Se sigue con la interfaz de chat que ya se probó**, conectada al asistente, al servicio de reglas y al acceso a las cuentas. — Explícito

**Auditoría de todo el proyecto, en solo lectura, para la revisión.** Resultado depurado en [Qué tenemos hoy](00-que-tenemos-hoy.md). Lo principal:
- Los seis procesos están en la fase 1, con el modelo en borrador y ninguno validado por el Project Manager.
- Existe un prototipo técnico con datos ficticios —interfaz de chat, asistente, servicio de reglas, acceso a una plataforma con permiso humano, y conexión con correo y Drive— respaldado por un conjunto amplio de pruebas.
- La interfaz de chat y el asistente son piezas separadas que se conectan por configuración; cuando el asistente no está encendido, el chat no responde.
- Se corrigió el `README.md`, que decía «procesos 1 a 4» y traía una lista de expedientes vieja; ahora refleja los seis procesos y los expedientes al día.

**Pendientes:**

- [ ] Project Manager: validar los modelos de los procesos 1 a 6.
- [ ] Gerente: definir qué cuenta como «sin categorizar» (proc. 2), el formato del reporte de puntos (proc. 4) y el alcance de los gastos de TI (proc. 5).
- [ ] Gerencia: autorización para trabajar con datos reales y para leer los códigos del correo de cada cuenta.
- [ ] Tecnología: un servidor, para que el prototipo no dependa de un equipo encendido.

— Explícito (decisiones); la auditoría es insumo de trabajo

---

## 2026-12-28 — Orquestación del asistente, prueba de acceso a cuentas y práctica local

**Decisiones de Natalia (2026-12-28):** — Explícito
- **Excel, por reporte y por etapas:** recibos, QuickBooks, inventario y puntos se entregan sin abrir Excel; gastos de TI, después; la caja sigue en Excel hasta demostrar equivalencia.
- **Las facturas descargadas van al Drive compartido de Finanzas,** no a una carpeta personal. Falta conectarlo.
- **Los informes al Project Manager van con copia a la contraparte técnica y a la Gerencia,** a pedido del Project Manager.
- **La documentación de orquestación vive en la rama principal** ([orquestación](05-orquestacion/README.md)), sin esperar a que se integre el pull request 24.

**Prueba de acceso a cuentas reales de un proveedor.** La hizo Natalia, cuenta por cuenta, desde la terminal: registró cada credencial en el llavero y estuvo en la ventana en cada ingreso. De diez cuentas distintas, siete entran y descargan las facturas; dos esperan la contraseña correcta, que se pidió al Project Manager; una no es viable porque inicia sesión con la cuenta de un tercero y pide un segundo factor en el teléfono del dueño. — Explícito (corrida del 2026-12-28)
- La autorización de la Gerencia para este uso la declaró Natalia el mismo día; su registro formal queda pendiente ([P-32](01-contexto/preguntas-abiertas.md)). — Por confirmar
- Recomendación: que todas las cuentas del proveedor usen contraseña propia. — Inferido

**Revisión de la orquestación,** en solo lectura y con verificación independiente: resultado en [orquestación](05-orquestacion/README.md). Lo principal: hoy ningún reloj despierta al asistente; el modo de práctica no es global y el ciclo del supervisor puede actuar sobre cuentas y buzones reales; lo más completo sigue sin integrar.

**Corrida de práctica local,** sin modelo, sin red externa y sin cuentas: la demostración completa termina bien y las pruebas automáticas pasan. Guía en [operación desde la terminal](05-orquestacion/operacion-desde-la-terminal.md). El ciclo del supervisor no se corrió.

**Pendientes:**

- [ ] Project Manager: las dos contraseñas que faltan y la contraseña propia de la cuenta que hoy entra con un tercero.
- [ ] Gerencia: registrar la autorización para entrar a cuentas reales y para leer los códigos del buzón; definir qué datos puede recibir el modelo de lenguaje (P-03).
- [ ] Tecnología: un servidor y un gestor de secretos.
- [ ] Natalia: decidir sobre el pull request 24, con la lista de la sección 8 de la orquestación.

---

## 2026-12-28 — Flujos registrados y proceso de credenciales documentado

**Pedido de Natalia:** que todos los flujos existentes queden en el repositorio y que el registro de contraseñas quede documentado con lo que se hizo. — Explícito

**Hecho:**
- **Flujos:** los ocho que hay en n8n tienen copia limpia y un [índice](../agente/integraciones/n8n/README.md), con una prueba que rechaza copias con correos, direcciones o claves. n8n no se modificó.
- **Hallazgo:** el Flujo principal del repositorio y el de n8n son versiones distintas. El del repositorio es un rediseño que separa la aprobación y las millas. Se conservan los dos, rotulados. — Explícito
- **Credenciales:** el [registro](05-orquestacion/registro-de-credenciales.md) reúne el paso a paso, el resultado de las diez cuentas, sin nombres, y la lista para una cuenta nueva.

**Pendientes:**

- [ ] Natalia: decidir si el rediseño reemplaza al Flujo principal que hay en n8n.
- [ ] Natalia: cambiar la clave del servicio.

---

## 2026-12-28 — El laboratorio de Finanzas entra a la rama de trabajo

**Pedido de Natalia:** que todo lo que ya funciona esté en la carpeta principal, con el flujo principal y la lectura de los correos. — Explícito

**Qué entra** con el pull request 24, integrado con la autorización de Natalia:
- el asistente, el servicio y el acceso a cuentas;
- el Flujo principal de n8n, que lee el correo y la carpeta Entrada, y los otros siete flujos, con su [índice](../agente/integraciones/n8n/README.md);
- la lectura del correo de solo lectura (`laboratorio/finanzas/conectores/gmail.py`);
- el recuento de recibos por titular, corregido: lee bien el estado, no cambia al reordenar el archivo y no cuenta dos veces una fila repetida.

**Qué significa.** El prototipo funciona en pruebas. Integrarlo no lo pone en operación ni enciende flujos en n8n. La validación de los modelos sigue pendiente.

**Por confirmar:**

- [ ] Natalia: si la exportación de millas se sube a Drive sin pedir permiso cada vez.
- [ ] Natalia: si el lote se detiene cuando el extracto no llega hasta la fecha del corte. En ese caso, hoy el saldo no se compara con el libro. Un extracto en PDF cuyos saldos no cuadran ya no se escribe.
- [ ] Natalia: si se usa el ingreso automático con una cuenta personal de millas (contradicción 6 de la [alineación](04-automatizacion/alineacion-por-proceso.md)).

## Adobe · corte de descargas del 28 de diciembre de 2026

[Adobe · verificación de facturas y conciliación pendiente](procesos/5-gastos-de-ti/adobe-conciliacion.md). Se verificaron los PDF de siete cuentas. Pendiente contrastar con Expenses y comprobar Drive.

## 2026-12-28 — Reorganización de carpetas y archivo

**Decisión de Natalia:** una carpeta por proceso, archivo sin borrar nada. — Explícito

**Qué cambió:**

- **Procesos:** cada uno pasó de un archivo suelto (`docs/procesos/N-nombre.md`) a una carpeta con su expediente (`docs/procesos/N-nombre/README.md`, con entendimiento, modelo y lo que siga). T4 y T9 quedaron en `docs/procesos/tareas-de-apoyo/`. Se eliminó `docs/tareas/`.
- **Automatización:** cuatro notas vigentes de la propuesta agéntica (alineación, aplicabilidad, conceptos y criterios) pasaron a `docs/04-automatizacion/`.
- **Orquestación:** `docs/06-orquestacion/` pasó a `docs/05-orquestacion/`; se le sumó `acceso-del-agente.md` (describe el modelo de credenciales que el código del laboratorio sigue usando).
- **Archivo:** las notas de respaldo de la propuesta agéntica (con sus agentes y revisiones de viabilidad), la prueba de concepto, la propuesta final y el informe de procesos pasaron a `docs/archivo/`. En `investigacion/`, las notas con vigencia de respaldo o histórico y los canvas pasaron a `investigacion/archivo/`, con la misma subcarpeta.
- **Rutas:** se recalcularon todos los enlaces relativos (3060 revisados, 0 rotos), las rutas en los canvas, los `.base` y los comentarios del laboratorio.

**Lo que no cambió:** el texto de las notas, salvo los enlaces. No se borraron archivos. Los conteos pasan de 107 a 108 en `docs/` y de 81 a 82 en `investigacion/` (un índice de archivo cada uno).

**Verificación:** `verificar-docs.sh` correcto (0 cifras, 0 menciones de IA, 0 enlaces rotos). Pruebas del laboratorio: 570 + 120 pasan (las 36 de la analítica de Adobe no van en este commit).

## 2026-12-28 — Continuidad de Adobe: normalización y CSV controlado

**Pedido de la responsable del proyecto:** reconstruir contexto y ampliar los ensayos existentes hasta Power Query y Excel, usando localmente la información de Adobe ya descargada sin modificar originales (apartados 6, 15 y 25 del pedido adjunto). — Explícito

**Probado:** auditoría de los PDF con lectores existentes, con los mismos recuentos del corte anterior; reproducción de los ensayos de normalización y del agente con servicios simulados. La [vista nueva](../agente/procesos/analitica/README.md) publica el CSV fuera del repositorio y una segunda ejecución no duplica ni reescribe el mismo corte. La huella del SQLite original se conservó durante la repetición. Pasan las pruebas nuevas y la regresión seleccionada; no se afirma que sea toda la suite. — Explícito, ejecución local del 2026-12-28

**Documentado:** [diagnóstico e inventario](../investigacion/arquitectura/continuidad-datos-2026-12-28.md), [matriz documental de campos](../investigacion/arquitectura/trazabilidad-excel-2026-12-28.csv), [matriz de pruebas](../investigacion/arquitectura/matriz-pruebas-adobe-2026-12-28.md) y [modelo candidato para la siguiente etapa](../investigacion/arquitectura/postgresql-siguiente-etapa-2026-12-28.md). Se conciliaron las rutas reorganizadas durante esta sesión sin revertir cambios ajenos. — Explícito

**Pendiente:** Excel instalado en versión 16.118.1, pero la herramienta de control no tiene permisos para inspeccionarlo. Las consultas M están preparadas, sin ejecutar; libro, dashboard y actualización efectiva pendientes. PostgreSQL es un diseño propuesto: no se desplegó ni migró. Gastos sigue sin exportación real, y la validación con Finanzas continúa abierta. — Explícito / Por confirmar según componente

No se abrieron cuentas ni buzones, no se modificó n8n o el servicio productivo y no se ejecutó Git. La revisión automática permitió la salida local después de acreditar la autorización específica del pedido; no se cambió la política general de confidencialidad.

**Verificación de este incremento:** lint correcto; pruebas de la selección correctas; comprobación propia de los enlaces sin rotos. El verificador oficial no se ejecutó porque internamente usa Git; no se modificó ese verificador.

---

## 2026-12-29 — Contenido al día y puerta de la orquestación

**Objetivo:** que la documentación diga la verdad de hoy, de forma pareja en los seis procesos, y deje listo el lugar para la modelación. — Explícito

**Qué cambió:**

- **Decisiones (`docs/00-decisiones.md`, nuevo).** Junta las vigentes (21 decisiones, del 10 al 29 de diciembre) y las abiertas: las cinco contradicciones pendientes de la alineación, las tres del 28 de diciembre y la del rediseño del Flujo principal. Cada una con recomendación. La contradicción 1 quedó resuelta el 2026-12-29: LangGraph es el coordinador del agente. Las contradicciones 3, 4, 6 y 8 siguen abiertas. — Explícito (bitácora)
- **Preguntas abiertas** reagrupadas por quién responde (Gerente, Project Manager, contraparte técnica, varias personas, responsable del proyecto) y por estado (respondida en parte primero). Las 65 preguntas se conservan con su código P. — Explícito (documento)
- **Inicio** (`docs/00-inicio.md`): sección «Dónde estamos» actualizada al 2026-12-29 con lo logrado y lo que frena. Enlace a decisiones.
- **Qué tenemos hoy** (`docs/00-que-tenemos-hoy.md`): retiradas las frases «nada en operación» y «nada toca cuentas»; añadido el resultado de la prueba de acceso del 28, las decisiones abiertas y la etiqueta «Probado».
- **Documentación** (`docs/README.md`): absorbió la guía de revisión (`00-guia-de-revision.md`), que pasó al archivo con vigencia «respaldo». El README incluye ahora por dónde empezar, cómo está organizado, el estado, qué está probado, convenciones y el mapa de `docs/`.
- **Alineación** (`docs/04-automatizacion/alineacion-por-proceso.md`): nota de vigencia actualizada. Los PR #19 y #25 se cerraron; los #24 y #26 están integrados; el punto 3 de la sección «Qué decide Natalia» se marcó como resuelto.
- **Plantilla de modelo** (`docs/plantillas/modelo.md`, nuevo): las secciones comunes de los seis `2-modelo.md` (proceso, datos, reglas, control, supuestos y qué falta).
- **Puerta de entrada al agente** (`docs/05-orquestacion/README.md`, sección 8 nueva): criterios para que un proceso pase de la documentación a la orquestación del agente.
- **Guía de terminal** (`docs/05-orquestacion/operacion-desde-la-terminal.md`): los huecos «un comando único» y «un apagado limpio» se marcaron como resueltos (`make practica` y `make apagar`).
- **README principal**: aclarado que el prototipo se prueba con datos ficticios para las reglas y con cuentas reales para el acceso; enlace a decisiones y a documentación en lugar de la guía de revisión.
- **Nota de Adobe** (`docs/procesos/5-gastos-de-ti/adobe-conciliacion.md`): etiqueta «Explícito» al recuento de PDF y enlaces; script de auditoría marcado como «Por confirmar» porque está en el espacio de trabajo local.

- **README de los seis procesos**: se añadió la línea de fase, pendiente y espera a cada uno. Se actualizó la fecha al 2026-12-29. Las secciones ya eran uniformes.

**Lo que no cambió:** la ruta del expediente en la metodología ya apuntaba a `docs/procesos/N-nombre-corto/`.

**Decisiones de la responsable del proyecto:**

- **LangGraph es el coordinador del agente.** La contradicción 1 de la alineación queda resuelta. — Explícito (2026-12-29)
- **Quitar los recuentos reales de facturas de `adobe-conciliacion.md`.** El repositorio es público; se conserva «siete de diez cuentas». — Explícito (2026-12-29)

**Verificación:** `verificar-docs.sh` correcto (0 cifras, 0 menciones de IA, 0 enlaces rotos). Pruebas del laboratorio: 726 pasan, 107 se saltan.

---

## 2026-12-29 — Proceso 1: modelo listo para validar (ficha 4)

**Participantes:** Natalia

**Qué se hizo:**

- **Contraste completo** del entendimiento y el modelo con las fuentes originales (documento de 15 hojas, 24 capturas, modelo local de 18 fichas, mecanismo del Project Manager, verificación de la lectura). Resultado: 13 hallazgos, 0 contradicciones, 2 fricciones menores.
- **Correcciones al modelo** (`1-entendimiento.md` y `2-modelo.md`): se incorporaron los 13 hallazgos y las 2 fricciones, con fuente y etiqueta. Los principales: estados del agente del módulo (puntaje 0.87, margen de 2 días), discrepancia de fecha entre el CSV del banco y el ERP, el botón «Fix a match», seis skills publicadas, paquete de categorización, árbol de carpetas del Drive, y la actualización del supuesto 1 (de 2 a al menos 6 diferencias).
- **Seis fichas de integración** en la nueva sección 8 de `2-modelo.md`: banco→módulo, banco→libro, módulo→libro, recibo→módulo, libro→reporte→Gerente, aviso→equipo de TI. Cada una con origen, destino, dueño, disparador, medio, campos, estados, falla, permisos, comprobación, fuente y qué falta.
- **Tabla de trazabilidad** (sección 9): paso → regla → requisito R1–R10 → prueba. Huecos listados explícitamente (pasos 5–9a son decisiones humanas; R10 necesita exportación real; tabla D incompleta).
- **Línea base y aceptación** (sección 11): tres medidas (coincidencia por titular, diferencias explicadas, sin datos sensibles), umbrales «Por confirmar», conjunto de referencia pendiente de P-03.
- **Guía de la sesión** (`guia-sesion-a-mano.md`) ampliada: cinco bloques imprescindibles (casos reales, tabla D, tabla G, D6/D8) marcados con ★; lo que puede ir después por mensaje se separa; criterios de éxito actualizados.
- **README del proceso** actualizado con las nuevas secciones del modelo.

**Lo que no cambió:** el diseño (`3-requisitos-y-diseno.md`) no se amplió ni aprobó. El lienzo y los PDF no se tocaron. Ningún archivo del laboratorio cambió.

---

## 2026-12-29 — Proceso 1: correcciones antes de la validación

**Participantes:** Natalia

Se revisó lo registrado en la entrada anterior y se corrigió lo siguiente:

- **Trazabilidad** (`2-modelo.md`, sección 9): rehecha con la numeración del entendimiento; varios pasos tenían otra acción, regla o prueba. Queda escrito que el recuento del diseño sale de la exportación del módulo y no del libro.
- **Causa del fallo de emparejamiento:** la diferencia de fechas entre el banco y el módulo es Explícita; que fuera la causa queda Por confirmar con Tecnología.
- **Línea base** (sección 11): se añaden tiempo, frecuencia, revisiones a mano, falsos pendientes y correcciones. Los umbrales los fija el Gerente (P-19) antes de medir.
- **Guía de la sesión:** ajustada a 45 minutos, con los casos reales al centro.
- **Datos internos:** se quitaron dos direcciones web y un volumen de filas.

El modelo sigue en borrador. **Siguiente paso:** la sesión con el Project Manager. — Explícito

---

## 2026-12-29 — Proceso 2: modelo listo para validar

**Participantes:** Natalia

**Decisión de alcance.** El proceso 2 es solo el reporte de los lunes, de lectura. El lote que escribe categorías en QuickBooks queda para después y se conserva. Resuelve la contradicción 8 de la [alineación](04-automatizacion/alineacion-por-proceso.md). — Explícito (Natalia)

**Qué se hizo:**

- **Contraste** del entendimiento y el modelo con las 38 fichas del documento de capturas. Están todas recogidas. Las capturas y la grabación no se volvieron a abrir.
- **Modelo** ([2-modelo.md](procesos/2-quickbooks-sin-categorizar/2-modelo.md)): siete integraciones (sección 7), trazabilidad de cada paso (sección 8), y línea base y criterios de aceptación (sección 9).
- **Guía** de 45 minutos para la [sesión de validación](procesos/2-quickbooks-sin-categorizar/guia-sesion-validacion.md).
- **Discrepancia nueva** (la 11 del entendimiento): no está confirmado que los gastos del módulo se sincronicen con QuickBooks.

**Qué falta:**

- [ ] Gerente: qué cuenta como «sin categorizar» (G-2.1).
- [ ] Project Manager: la sesión de validación, con casos reales.
- [ ] Equipo de TI: si existe la sincronización de gastos con QuickBooks.

El modelo sigue en borrador. El laboratorio no cambió.

---

## 2026-12-29 — Plataforma de datos y modelo automatizado de los procesos 1 a 4

**Participantes:** Natalia

**Qué se hizo:**

- **Plataforma de datos** ([README](04-automatizacion/plataforma-de-datos/README.md)): capas, lista única de tablas, sincronización, y Excel con Power Query. Parte de la propuesta de modelamiento que entregó la responsable del proyecto. — Explícito
- **Modelo automatizado** de [recibos](procesos/1-recibos-pendientes/modelo-automatizado.md), [QuickBooks](procesos/2-quickbooks-sin-categorizar/modelo-automatizado.md), [inventario](procesos/3-inventario/modelo-automatizado.md) y [puntos](procesos/4-puntos-de-fidelidad/modelo-automatizado.md), con los mismos nueve puntos.
- **Contraste con el código:** la plataforma lista los comportamientos que hay que corregir antes de usar datos reales. Cuatro del cruce de facturas y las fechas se reprodujeron con datos ficticios. El código no cambió.

**Decisión registrada.** El 2026-12-28 la responsable del proyecto decidió buscar la fuente común primero en el ERP. Faltaba en el [registro de decisiones](00-decisiones.md). — Explícito (Natalia)

**Qué falta:**

- [ ] Responsable del proyecto: papel del libro de Excel, calendario y exportación real de gastos ([abiertas](00-decisiones.md#de-la-plataforma-de-datos)).
- [ ] Preguntas nuevas: P-65 a P-69 ([preguntas abiertas](01-contexto/preguntas-abiertas.md)).
- [ ] Project Manager y Tecnología: validar.

Todo queda como propuesta. Ningún proceso cambia de fase.

---

## 2026-12-29 — Revisión de la plataforma de datos y nuevo orden de etapas

**Participantes:** Natalia

**Por qué.** La responsable del proyecto preguntó si el análisis tiene lógica, si funciona y si la ingeniería es adecuada. — Explícito (Natalia)

**Qué se encontró:**

- La lógica se sostiene como diseño. Falta demostrarla con datos reales.
- La primera etapa probaba Adobe en Excel, que no responde ninguna pregunta del Gerente.
- El diseño cubre cuatro procesos sin validar: es más grande de lo que hace falta para empezar.

**Qué cambió**, con la aprobación de la responsable del proyecto:

- La [etapa 1](04-automatizacion/plataforma-de-datos/README.md#etapas) es el recuento de recibos con una exportación real, sin base de datos. Tiene su [prueba mínima](procesos/1-recibos-pendientes/modelo-automatizado.md#prueba-mínima).
- Adobe en Excel pasa a ser una prueba técnica aparte.
- Cada tabla y cada fallo del código dicen cuándo hacen falta. No se quitó ninguno.
- El modelo automatizado de gastos de TI y de caja se escribe después de validar recibos.

**Qué falta:**

- [ ] Responsable del proyecto: decidir si se reabre la exportación real de gastos. Sigue en «no por ahora».
- [ ] Project Manager: sesión de validación de recibos, con casos reales.

El código no cambió. Ningún proceso cambia de fase.

---

## 2026-12-29 — Plataformas de Microsoft: comparación por paso del flujo

**Participantes:** Natalia

**Por qué.** La responsable del proyecto pidió analizar a fondo qué herramientas se adaptan mejor al flujo, incluidas las plataformas de Microsoft: Fabric, Power Platform, Azure Data Factory, Dataverse y las herramientas de SQL Server. — Explícito (Natalia)

**Qué se hizo.** Se releyeron los seis procesos paso por paso, la investigación de herramientas y la presentación del 28 de diciembre, y se consultó la documentación oficial de Microsoft. El resultado está en [plataformas de Microsoft](04-automatizacion/plataforma-de-datos/4-plataformas-microsoft.md).

**Qué se encontró:**

- Lo difícil de los procesos es conseguir el dato: páginas con usuario y código, exportaciones manuales y los pendientes de QuickBooks. Ahí Microsoft no aporta una vía nueva.
- Lo que mejor se adapta es una combinación: el programa propio obtiene y calcula, una fuente común guarda, y Microsoft entra en lo que ven las personas. Coincide con la recomendación de la presentación del 28.
- De Microsoft, lo más útil es Excel con Power Query, para revisar, y Power BI, para la Gerencia, si hay licencia.
- Fabric, Dataverse, Power Apps, Azure Data Factory y las herramientas de SQL Server no resuelven ningún paso que hoy esté sin cubrir.

**Qué cambió:**

- Documento nuevo en la plataforma de datos, como propuesta.
- Pregunta nueva, [P-70](01-contexto/preguntas-abiertas.md): licencias de Microsoft, dónde se guardan los archivos y qué equipo usa cada persona.
- Decisión abierta nueva en [decisiones](00-decisiones.md): el papel de las plataformas de Microsoft.

**Pedido de insumos.** La responsable del proyecto informó que, tras una reunión del mismo día, envió al Project Manager un pedido con cuatro partes: la relación de cuentas y accesos por plataforma, y la autorización de la API de QuickBooks para las seis compañías; los libros de Excel de los cuatro procesos prioritarios, con su estructura original; las automatizaciones que ya existen, con extracciones, resultados y reportes de una misma fecha de corte; y el licenciamiento de Microsoft. — Explícito (Natalia). De la reunión no hay notas en el repositorio: su contenido queda Por confirmar.

**Avisos sobre ese pedido:**

- La API de QuickBooks no lee los movimientos pendientes del banco (P-51): la autorización no resuelve por sí sola el reporte de los lunes.
- Las cuentas personales de millas siguen con la recomendación de que la persona entra y el programa lee ([decisiones](00-decisiones.md)).
- Siguen pendientes la autorización escrita para entrar a las cuentas (P-32) y la de datos en servicios externos (P-03).
- Los archivos reales se guardan fuera del repositorio.

**Qué falta:**

- [ ] Project Manager: responder el pedido y dar fechas; confirmar las licencias (P-70).
- [ ] Responsable del proyecto: confirmar si el pedido reabre la exportación real de gastos; entregar al Project Manager el informe de Adobe por cuenta.
- [ ] Contraparte técnica: responder si el ERP puede ser la fuente común (P-69).

El código no cambió. Ningún proceso cambia de fase.

---

## 2026-12-29 — Respuesta del Project Manager al pedido de insumos

**Participantes:** Natalia, Daniel (por escrito)

**Qué respondió.** — Explícito (mensaje del Project Manager, entregado por Natalia el 2026-12-29)

- **Plataformas:** empezar con Adobe y con la cuenta de LifeMiles de Natalia. Las demás, cuando esas pruebas pasen.
- **QuickBooks:** necesita que el equipo técnico y Natalia lo guíen para crear la aplicación y la autorización. Pide una sesión conjunta.
- **Excel:** entregó un libro de prueba de la LLC con `CC - Bank T` y `ChK - Bank Transactions`. Conserva las columnas originales y sus transacciones son ficticias.
- **Automatizaciones:** entregó las instrucciones de tres skills: `bank-transaction-categorization`, `asset-purchases-sync` y `expedia-reconciliation`.
- **Licencias de Microsoft:** primero se define el camino y lo aprueba la contraparte técnica; después se adquieren las que hagan falta. No dijo cuáles hay hoy, así que P-70 sigue abierta.

**Contenido de los archivos.** Está en la [nota de la entrega](02-entendimiento/sesiones/2026-12-29-entrega-del-project-manager.md): qué hace cada skill, cómo se conectan las hojas del libro y qué cambia en cada proceso. Nueva pregunta: [P-71](01-contexto/preguntas-abiertas.md).

**Qué se comprobó en los archivos:**

- El libro no trae las pestañas de compras de activos, compras de Amazon ni programas de puntos. — Explícito
- Las skills nombran programas, reglas y archivos de estado que no venían en la entrega. — Explícito
- El Project Manager solo describe como ficticias las transacciones. Otras pestañas parecen conservar datos reales de clientes, facturas y equipo: el libro se trata como confidencial. — Inferido

**Qué falta:**

- [ ] Project Manager: el libro de categorización que usan las skills, aunque sea de prueba; los programas y las reglas; qué significa una celda de recibo vacía.
- [ ] Responsable del proyecto: organizar la sesión de QuickBooks.
- [ ] Contraparte técnica: aprobar el camino de Microsoft.

No es una validación de los modelos. Ningún proceso cambia de fase.

---

## 2026-12-29 — Pruebas gratuitas de Microsoft: pregunta de la contraparte técnica

**Pregunta.** La contraparte técnica preguntó por correo si la prueba de concepto se puede hacer con la prueba gratuita o los 90 días que da Microsoft. — Explícito (correo entregado por Natalia)

**Qué se comprobó en las páginas oficiales, el 2026-12-29:**

- Power Automate Premium: prueba de 90 días, con cuenta de trabajo ([tipos de licencia](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/types), [registro](https://learn.microsoft.com/en-us/power-automate/sign-up-sign-in)). — Explícito
- Fabric: prueba de 60 días, solo para evaluar; incluye una licencia similar a Power BI Premium por usuario y depende de la configuración del administrador ([prueba de Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-trial)). — Explícito
- El entorno de desarrollo de Microsoft 365 también dura 90 días, pero pide requisitos como una suscripción de Visual Studio o un programa de socios, y es solo para desarrollar ([preguntas frecuentes](https://learn.microsoft.com/en-us/office/developer-program/microsoft-365-developer-program-faq)). — Explícito

**Propuesta, sin aprobar:** un solo reporte, recibos pendientes, con datos ficticios. La prueba de Excel con Power Query va primero. El alcance y lo que se mide están en [plataformas de Microsoft](04-automatizacion/plataforma-de-datos/4-plataformas-microsoft.md#prueba-de-concepto-con-las-pruebas-gratuitas).

- [ ] Contraparte técnica: cuenta corporativa, permiso del administrador y licencias actuales (P-70).

---

## 2026-12-29 — Auditoría integral de los procesos 1 a 4 y hoja de ruta

**Participantes:** Natalia

**Por qué.** La responsable del proyecto incorporó una investigación complementaria y pidió contrastarla con el repositorio, la bóveda y n8n, y separar lo que se puede avanzar ya de lo que depende del Project Manager. — Explícito (Natalia)

**Qué se hizo:**

- Se comparó por huella la investigación complementaria con el repositorio. Se conserva fuera de git.
- Se ejecutaron las pruebas del laboratorio: pasan.
- Se consultaron en modo de lectura los flujos de n8n: ocho, cuatro publicados, sin cambios desde el 21 de diciembre.
- Se releyeron el código y los documentos de los cuatro procesos, la plataforma de datos, el agente y la ingeniería inversa de los libros.
- Se releyeron en fuentes oficiales las vías de cada proceso y las herramientas del mercado.
- Se leyeron las instrucciones de la skill de compras de activos que el Project Manager entregó ese mismo día.

El resultado está en la [auditoría y hoja de ruta](04-automatizacion/auditoria-y-hoja-de-ruta.md).

**Qué se encontró:**

- La investigación complementaria no trae lógica ni contenido de proceso que el repositorio no tenga. Aporta tres consultas de Power Query, los ensayos del proceso 1, un estudio de mercado y un mapa del código.
- Proceso 1: de las ocho propiedades de sincronización, tres no se cumplen todavía: guardar las decisiones manuales, rechazar una extracción incompleta y comparar con el reporte del Project Manager. Las tres se pueden construir con datos inventados.
- Proceso 2: lo construido es un lote de categorías, no el reporte. El soporte del proveedor confirma que no hay vía soportada para leer los movimientos pendientes del banco (P-51). La primera dependencia es de la Gerencia (G-2.1).
- Proceso 3: no hay módulo de activos. Las instrucciones de la skill dan fuente al pedido, al envío y a los artículos con cantidad, y confirman que la llave no usa el número de fila. Siguen sin fuente las ubicaciones y el historial de estados.
- Proceso 4: hay dos motores sin código común y tres defectos ya anotados sin corregir.
- Power Query no se ha ejecutado nunca; las consultas están escritas.
- En Excel para Mac, Power Query no trae PostgreSQL, ODBC ni páginas web, y Excel para la web no actualiza libros guardados en una nube de terceros. — Explícito (documentación oficial, 2026-12-29)
- El pedido de la Gerencia sobre autonomía y herramientas del mercado no está registrado con fecha y texto.

**Qué cambió:**

- Documento nuevo: [auditoría y hoja de ruta](04-automatizacion/auditoria-y-hoja-de-ruta.md), en borrador.
- Dos decisiones abiertas nuevas en [decisiones](00-decisiones.md#abiertas).

**Qué falta:**

- [ ] Responsable del proyecto: decidir si los procesos 2 y 3 admiten laboratorio antes de validar el modelo; aclarar cuál decisión del 21 de diciembre se reabre para la exportación real; registrar el pedido de la Gerencia.
- [ ] Contrastar las tres skills y el libro de prueba con los modelos de los procesos 1, 3 y 4.
- [ ] Gerencia: responder G-2.1.
- [ ] Tecnología: responder TI-1.1 y P-69.

**Código.** Se añadieron ocho pruebas con dos cortes inventados ([`test_gastos_dos_cortes.py`](../agente/pruebas/test_gastos_dos_cortes.py)). Ninguna función cambió. La suite pasa completa. Dos de ellas fijan vacíos conocidos: un corte truncado reemplaza al anterior sin aviso, y sin columna de persona el recuento queda sin titular. Ningún proceso cambia de fase.

---

## 2026-12-29 — Prueba de concepto de recibos en desarrollo

**Pedido.** La responsable del proyecto pidió hacer la prueba en un entorno de desarrollo y que funcione. — Explícito

**Qué se construyó.** Un programa del laboratorio que toma una exportación inventada, la controla, publica un corte y genera el Excel de recibos pendientes por titular. Deja listas dos consultas de Power Query y un comando que compara el libro con el corte ([guía](../agente/procesos/analitica/recibos/README.md)).

**Qué se comprobó.** Las 17 pruebas de esta pieza pasan. El segundo corte agrega los cargos nuevos y retira los recibos que llegaron; un corte dañado no reemplaza al anterior. — Probado (ficticio)

**Qué falta:**

- [ ] Responsable del proyecto: ejecutar las consultas en Excel; ahí no se han probado.
- [ ] Contraparte técnica: cuenta y permiso para las pruebas de Microsoft (P-70).

Ningún proceso cambia de fase.

## 2026-12-29 — De la descarga de Adobe al libro de Excel

**Pedido.** La responsable del proyecto entregó un diagrama con cuatro prioridades (extraer, conectar con Excel, centralizar y distribuir) y aprobó el plan para completar la segunda. — Explícito

**Qué se encontró.** La descarga, el registro y el archivo para Excel ya existían, pero separados: la publicación se ejecutaba a mano y sus fallos no se guardaban.

**Qué se construyó:**

- La descarga de Adobe puede publicar el archivo al terminar. Está apagado hasta configurar la carpeta de salida.
- El trabajo anota si se publicó, si no hubo cambios o por qué se bloqueó.
- El reporte por cuenta muestra el nombre enmascarado en lugar de un código.
- Hay un corte ficticio, consultas listas para pegar y un comando que compara el libro con el corte.

**Qué se comprobó.** Las pruebas de estas piezas pasan con datos ficticios. No se entró a ninguna cuenta ni se cambió ningún flujo. — Probado (ficticio)

**Qué falta:**

- [ ] Responsable del proyecto: ejecutar las consultas en Excel, primero con los datos ficticios.
- [ ] Decidir quién lleva el calendario antes de programar la descarga.

El detalle y los ajustes al diagrama están en [Recorrido de Adobe a Excel](04-automatizacion/plataforma-de-datos/5-recorrido-adobe-a-excel.md). La base central y las herramientas de Microsoft siguen a la espera de Tecnología. Ningún proceso cambia de fase.

## 2026-12-30 — El asistente, ordenado por los seis reportes

**Pedido.** La responsable del proyecto pidió que el asistente quede bien orquestado según el modelamiento, y aprobó el plan. — Explícito

**Decisión.** El horario lo lleva el supervisor. n8n queda para correos, códigos, avisos y Drive. — Explícito (responsable del proyecto, 2026-12-30)

**Qué cambió:**

- El catálogo lista los seis reportes en su orden, con su pregunta, lo que falta y quién lo resuelve. Lo demás queda aparte, en pausa.
- El asistente puede decir cómo va cada reporte. Tiene guías nuevas para QuickBooks sin categorizar, inventario y puntos, marcadas como incompletas: no calculan nada.
- Sin una fuente real, el cruce de facturas, el lote de categorías y los comprobantes responden «sin fuente». Antes usaban datos inventados sin avisar.
- Un pedido programado repetido ya no abre otra descarga, ni siquiera después de un corte.

**Qué se comprobó.** Las pruebas automáticas pasan y el servicio respondió en local, con y sin modo de práctica. — Probado (ficticio)

**Qué sigue igual.** El horario y las descargas siguen apagados. No se entró a ninguna cuenta ni se cambió ningún flujo de n8n. Ningún proceso cambia de fase.

**Qué falta:**

- [ ] Project Manager: validar el reporte de recibos, el primero de la lista.
- [ ] Autorizar cuándo se enciende el horario y decidir con Tecnología dónde corre.

El detalle está en [Orquestación](05-orquestacion/README.md).

## 2026-12-30 — El asistente lleva el reporte de recibos de principio a fin

**Pedido.** La responsable del proyecto pidió terminar de orquestar el asistente y aprobó el plan. — Explícito

**Qué cambió:**

- Un solo pedido recorre la exportación, los controles, el cruce, el recuento y el Excel, y deja el reporte por revisar. Si algo no cuadra, se detiene y conserva el corte anterior.
- Dar por bueno o rechazar un reporte siempre pide permiso a una persona, y solo vale para los datos que vio.
- El supervisor puede prepararlo a una hora fija. Queda apagado.
- La práctica se configura y se enciende desde el repositorio, con datos inventados y sin tocar carpetas de trabajo.

**Qué se comprobó.** Las pruebas automáticas pasan. Además se conversó con el asistente, con el modelo de lenguaje y datos inventados, y el reporte llegó a «por revisar» desde el chat. — Probado (ficticio)

**Qué sigue igual.** El horario y las descargas siguen apagados. No se entró a ninguna cuenta, no se usó la exportación real y no se cambió ningún flujo de n8n. Ningún proceso cambia de fase.

**Qué falta:**

- [ ] Project Manager: validar los controles del reporte y responder [P-72](01-contexto/preguntas-abiertas.md).
- [ ] Decidir cuándo se usa una exportación real.

El detalle está en [Orquestación](05-orquestacion/README.md) y en la [guía de la terminal](05-orquestacion/operacion-desde-la-terminal.md).

## 2026-12-30 — Varias cuentas de un proveedor en un solo pedido

**Pedido.** La responsable del proyecto pidió que el asistente revise las cuentas de forma simultánea y que las facturas queden en Drive por medio de n8n. — Explícito

**Qué cambió:**

- Un solo pedido corre las cuentas de una lista, tres a la vez, cada una en su ventana. Si una falla, las demás siguen y se informa el motivo.
- La subida a Drive es una sola, al terminar todas, para que ninguna factura se mande dos veces.
- El supervisor puede pedirlo a una hora fija. Queda apagado.

**Qué se comprobó.** Tres cuentas inventadas a la vez, con un portal y un receptor de archivos de práctica: las dos con clave buena bajaron y entregaron sus facturas, y la otra quedó informada. — Probado (ficticio)

**Qué falta:**

- [ ] Correrlo con las cuentas reales y encender la subida a Drive.
- [ ] En n8n: comprobar la carpeta de destino y buscar el archivo antes de guardarlo. Si la respuesta se pierde después de guardar, hoy el reintento dejaría una copia.

El detalle está en la [guía de la terminal](05-orquestacion/operacion-desde-la-terminal.md).

## 2026-12-30 — La lectura de gastos del ERP: sirve para recibos, con condiciones

**Qué pasó.** El equipo de TI avisó que el MCP del ERP ya tiene una lectura de gastos, en desarrollo y de solo lectura. La responsable del proyecto pidió evaluar, contra lo modelado en los seis procesos, si lo que existe sirve. — Explícito

**Qué se revisó.** El código del servidor y del ERP, en su rama de desarrollo, contra el modelo automatizado de recibos y los ocho criterios de viabilidad. No se ejecutó ninguna consulta ni se vieron datos.

**Qué se encontró:**

- Hay una lista de todos los gastos para Finanzas, integrada el 2026-12-29, con titular, estado del recibo, categoría y PO. Cubre casi todo lo que pide el reporte de recibos pendientes. — Explícito (código)
- No entrega el estado del banco ni las fechas del recibo, y no filtra por fechas. — Explícito (código)
- Hoy solo entra una persona con su usuario y un permiso de edición. No alcanza para correr a una hora fija. — Explícito (código)
- Para los otros cinco procesos no es la fuente principal.

**Veredicto.** Viable con condiciones, solo para el proceso 1. La lectura no corrige los errores de emparejamiento del ERP: sigue haciendo falta comparar con el reporte del Project Manager.

**Qué sigue igual.** No se construyó nada ni se conectó nada. Ningún proceso cambia de fase.

**Qué falta:**

- [ ] Equipo de TI: confirmar que está publicada, la dirección y si desarrollo tiene datos reales ([P-73](01-contexto/preguntas-abiertas.md)).
- [ ] Equipo de TI: un permiso de solo lectura que también pueda usar un acceso de servicio ([P-74](01-contexto/preguntas-abiertas.md)).
- [ ] Equipo de TI y Gerente: qué compañías cubre ([P-65](01-contexto/preguntas-abiertas.md)).
- [ ] Después: una lectura de prueba y la comparación de un corte con el reporte del Project Manager.

El detalle está en la [revisión de viabilidad](04-automatizacion/viabilidad/2026-12-30-lectura-de-gastos-del-erp.md).

## 2026-12-30 — Primera conexión con el ERP, solo de lectura

**Decisión.** La responsable del proyecto pidió conectarse solo para leer; los cambios en el servidor los hace el equipo de TI. — Explícito

**Qué se hizo.** Se registró la conexión de desarrollo, ella entró con su usuario y se bloquearon en su equipo las herramientas que escriben. Se leyeron solo catálogos: categorías, oficinas, ubicaciones y campos del inventario. No se consultó ningún gasto.

**Qué se encontró.** La lista de gastos para Finanzas está disponible. La ficha de los equipos ya tiene campos de serial, compra, pedido y garantía, todos opcionales. — Explícito (lectura)

**Qué falta:**

- [x] Los datos de desarrollo son reales, según confirmó la responsable del proyecto ([P-73](01-contexto/preguntas-abiertas.md)).
- [ ] Gerente: autorizar que esos datos pasen por el asistente ([P-03](01-contexto/preguntas-abiertas.md)). Hasta entonces no se consultan gastos con él.
- [ ] Equipo de TI: a qué organización pertenece el usuario.
- [ ] Equipo de TI: los ajustes de lectura y el permiso para el agente ([P-74](01-contexto/preguntas-abiertas.md)).

El detalle está en la [revisión de viabilidad](04-automatizacion/viabilidad/2026-12-30-lectura-de-gastos-del-erp.md).

## 2026-12-30 — El paso a paso de los cuatro primeros procesos, desde su diagrama

**Qué pidió la responsable del proyecto.** Leer el diagrama de flujo de cada proceso, no solo el resumen, para comprender el paso a paso completo. — Explícito

**Qué se hizo.** Se recorrieron los diagramas de recibos, QuickBooks, inventario y puntos caja por caja, con sus decisiones y sus vueltas. Cada caja se unió con los pasos detallados del expediente y con lo que el ERP permite leer. No se consultó ningún dato ni se cambió ningún diagrama.

**Qué se encontró:**

- La lista de gastos del ERP sirve a los cuatro procesos, pero solo en recibos tiene el dato central. En los otros tres da una parte. — Inferido, falta probarla
- Al diagrama de inventario le falta el camino de las compras que no son de Amazon. — Explícito (expediente)
- El diagrama de puntos repite el ingreso a la aerolínea por cada tiquete; el 21 de diciembre se entró una sola vez. — Explícito (expediente)
- En recibos, la revisión de los importes en naranja se dedujo de un solo caso. — Inferido
- En QuickBooks, la categoría se busca por cada transacción pendiente, no por cuenta. — Explícito (expediente)

**Qué falta:**

- [ ] Project Manager: confirmar los puntos abiertos de cada proceso.
- [ ] Decidir si se corrigen los diagramas de inventario y de puntos.
- [ ] Equipo de TI: los ajustes de la lista de gastos, ahora con búsqueda por comercio, archivo del recibo y notas.

El detalle está en el [paso a paso de los cuatro procesos](04-automatizacion/lectura-del-erp-por-proceso.md).

## 2026-12-30 — Amazon es prioritario en inventario

**Qué dijo la responsable del proyecto.** Amazon es la parte prioritaria: ahí tiene que entrar el agente a sacar la información, y por eso importa tener los datos centralizados. — Explícito

**Cómo queda:**

- El detalle de cada compra (artículos, cantidad y factura) está en Amazon, no en el ERP. La base común une ese detalle con el cargo. — Propuesto
- El acceso se busca por el reporte o la API oficial. Las condiciones de Amazon Business prohíben los robots en la página, según la [investigación del proceso 3](../investigacion/automatizacion-por-proceso/proceso-3.md). — Explícito
- La misma factura, guardada una vez, sirve para recibos y para inventario. — Propuesto

**Qué falta:**

- [ ] Project Manager: quién administra la cuenta de Amazon Business, si es una sola para todas las compañías y si deja descargar el reporte de pedidos (P-59).
- [ ] Equipo de TI: si la cuenta permite usar la API (TI-3.3).

## 2026-12-30 — Lectura de prueba del ERP: cruce con los cuatro procesos prioritarios

**Qué pasó.** La responsable del proyecto aprobó la primera lectura de prueba del ERP en desarrollo. Se leyeron catálogos y datos de gastos, y se cruzó lo obtenido con los lienzos de los procesos 1 a 4. — Explícito

**Qué se leyó.** Tres titulares con sus tarjetas, la distribución de gastos por estado de conciliación, las categorías del plan de cuentas, y las categorías, subcategorías y oficinas de inventario. Los datos de desarrollo son reales.

**Ranking por demanda (de mayor a menor impacto del ERP):**

1. **Recibos (proceso 1):** impacto alto. El ERP reemplaza los pasos 1 a 4 completos.
2. **Inventario (proceso 3):** impacto medio. Da la lista de compras de equipo y los catálogos.
3. **QuickBooks (proceso 2):** impacto bajo. Solo una de seis compañías.
4. **Puntos (proceso 4):** impacto mínimo. Solo los cargos de viaje para la lista base.

**Proceso 1 (recibos) — lo que confirma:**

- El estado de conciliación ya viene calculado: faltante, emparejado, por revisar, discrepancia de importe. Reemplaza la exportación CSV, la conciliación manual y el pintado de colores (pasos 1 a 4 del modelo). — Explícito (lectura)
- Las razones de no emparejamiento explican cada caso. — Explícito (lectura)
- El titular viene con el nombre y los últimos cuatro de la tarjeta, que es lo que pide el reporte. — Explícito (lectura)

**Proceso 1 — lo que falta:**

- Poner verde a mano y avisar al equipo de TI siguen siendo manuales (necesitan escritura en el ERP). — Explícito
- El campo de usuario del titular no siempre está: el agrupamiento por persona necesita una regla alternativa. — Explícito (lectura)
- El permiso de solo lectura para un acceso de servicio ([P-74](01-contexto/preguntas-abiertas.md)) sigue sin confirmar.

**Proceso 2 (QuickBooks) — lo que confirma:**

- El módulo devuelve categorías con código para Inflight LLC. Cubre el paso 6b del modelo, una de las seis compañías. — Explícito (lectura)
- El plan de cuentas completo sirve de referencia para el cruce. — Explícito (lectura)

**Proceso 2 — lo que falta:**

- Las otras cinco compañías, los avisos de conexión del banco y la bandeja de pendientes dependen de la API de QuickBooks ([TI-2.1](01-contexto/preguntas-abiertas.md)). Es el bloqueador principal. — Explícito
- El Excel 36PP y la categorización de Grupo Somos quedan fuera del ERP. — Explícito

**Proceso 3 (inventario) — lo que confirma:**

- La lectura de gastos filtrada por las cuentas de equipo da la foto de Asset Purchases, que hoy arma una skill del asistente. — Explícito (lectura)
- Las categorías de inventario (5 categorías, 55 subcategorías) y las oficinas (3) sirven de referencia para la subcategoría y la ubicación. — Explícito (lectura)
- La búsqueda de ítems permite verificar si un equipo ya existe en el inventario. — Explícito (lectura)

**Proceso 3 — lo que falta:**

- Amazon manual: sin API ni exportación de pedidos (D1, TI-3.3). — Explícito
- El serial y la garantía no tienen campo en el módulo de gastos (D4, TI-3.1). — Explícito
- Las copias de Excel del inventario no se sustituyen sin un módulo de inventario en el ERP (TI-3.2). — Explícito
- Colombia no registra sus compras (PM-3.5). — Explícito

**Proceso 4 (puntos) — lo que confirma:**

- La lectura de gastos con cuentas de viaje da la lista de cargos para armar Loyalty Programs automáticamente. — Explícito (lectura)

**Proceso 4 — lo que falta (casi todo):**

- El captcha del sitio de la aerolínea exige a una persona (D1). — Explícito
- El asistente lee el 2FA del correo y usa la cuenta de empresa; revisar con TI (D2, TI-4.1). — Explícito
- El resultado hoy es solo «No», sin programa, cuenta ni fecha (D3). — Explícito
- Se pierden millas: no se pone el número de la empresa al reservar (D4). — Inferido
- Enrolled? y Member # vacías (D5); criterio no escrito (D6). — Explícito
- Nada escrito ni en el ERP; reporte a mano, sin enviar (D7). — Explícito
- El Gerente no ha dicho si quiere vuelo por vuelo o saldos por programa (G-4.1). — Explícito

**Qué sigue igual.** No se construyó nada. Ningún proceso cambia de fase. Los pedidos a Tecnología siguen vigentes; ahora tienen evidencia de qué devuelve el MCP y en qué formato.

## 2026-12-30 — Amazon, con la metodología de Adobe, y las prioridades

**Qué se decidió.** La responsable del proyecto decidió que Amazon se trabaje igual que Adobe: el agente entra a la cuenta con acceso guardado, solo lee, baja lo que falta y actualiza la información en un solo lugar. También pidió pasar ya a la página real. — Explícito

**Riesgo aceptado.** Las condiciones de Amazon Business prohíben los robots. La responsable del proyecto lo conoce y lo aceptó. Esta decisión reemplaza lo que dice sobre el acceso la entrada «Amazon es prioritario en inventario». — Explícito

**Qué se construyó, probado hasta ahora con datos inventados:**

- El ingreso y la descarga de los pedidos recientes. Repetirla no duplica nada. Ante una comprobación de seguridad o una clave rechazada, se detiene y avisa.
- La lectura de cada factura, con sus envíos y artículos, en el mismo registro que las de Adobe.
- El cruce de cada cargo con su pedido. Si hay dos posibles, decide una persona.
- Una fila de inventario propuesta por unidad, en un Excel aparte. No escribe en el libro ni en el ERP.
- La consulta y el pedido desde el chat. Actualizar Amazon siempre pide permiso.

**Código del correo y trazabilidad.** La responsable del proyecto pidió que, apenas el sitio mande un código al correo, el agente active un flujo de n8n solo para Amazon, lo tome y lo escriba, y que todo quede trazado. — Explícito

- Construidos el pedido del código, el flujo y la tabla de corridas; probados con datos inventados. El flujo queda sin publicar hasta que exista su credencial propia.
- Las pruebas usan el buzón de la responsable del proyecto. Con el correo oficial, después y con autorización de quien lo recibe.
- La comprobación «soy humano» la marca una persona; el agente espera y continúa.

**Prioridades, con lo que ya existe:**

| # | Qué | Qué hay | Qué falta | Quién |
|---|---|---|---|---|
| 1 | Amazon, para inventario y recibos | El recorrido completo, con datos inventados | El usuario y la primera corrida real | Project Manager y responsable del proyecto |
| 2 | Recibos desde el ERP | El reporte, con datos inventados, y la lectura de prueba | Adaptar el lector y un permiso de solo lectura para el agente | Responsable del proyecto y Tecnología |
| 3 | Adobe | La descarga por cuenta | Correr todas las cuentas y la carpeta de Finanzas en Drive | Responsable del proyecto |
| 4 | QuickBooks | El modelo y la categoría de una compañía | Qué cuenta como «sin categorizar» y el acceso | Gerente y contraparte técnica |
| 5 | Puntos | La lectura de millas | Que una persona pase la comprobación del sitio, y validar | Project Manager |

**La base común empieza con lo que ya existe:** el registro del agente guarda juntas las facturas de Adobe y Amazon. Si la contraparte técnica confirma otra base, se pasa ahí. — Propuesto

**Primera mirada a la página real.** Se abrió el ingreso de amazon.com sin iniciar sesión. El agente no reconocía el campo del correo y el sitio salía en español, que los lectores no entienden. Se corrigieron las dos cosas y ya reconoce el ingreso. — Explícito (comprobado)

**Límite.** Las páginas de después del ingreso no se han visto: la clave, el código, la lista de pedidos y la factura se ajustan con la primera corrida real. — Por confirmar

**Qué falta:**

- [ ] Project Manager: con qué usuario entra el agente y quién recibe el código (P-59).
- [ ] Project Manager: cuántos días puede haber entre el pedido y el cargo, y cómo se cuentan los paquetes (PM-3.3).
- [ ] Responsable del proyecto: guardar la clave en el llavero y hacer la primera corrida, con pocos días.

## 2026-12-30 — La factura, de la cuenta al Excel, sin repetir ninguna

**Qué se decidió.** El objetivo no es entrar a las cuentas: es extraer cada factura, guardarla en Drive, registrar sus datos y llevarlos al Excel. Una factura que ya se procesó y se cargó no se vuelve a descargar. — Explícito (responsable del proyecto)

El agente entra también a LifeMiles con el acceso guardado, y las tres cuentas se actualizan en un solo pedido. — Explícito (responsable del proyecto)

**Qué se construyó, probado con datos inventados:**

- **El registro** guarda neto, impuestos, líneas y huella de cada factura, y en qué paso va. Las anteriores se completan con el PDF guardado.
- **Drive** busca antes de guardar. El flujo quedó publicado; se comprobaron sus dos caminos y la búsqueda en la carpeta de prueba.
- **Un solo Excel**, `Facturas.xlsx`, con el estado de cada cuenta y el detalle de cada factura. Si no cuadra, queda el anterior.
- **Un solo pedido en el chat**, «actualiza las cuentas», con un permiso: Adobe, Amazon, LifeMiles, Drive y Excel.

En la prueba completa se corrió dos veces seguidas: la segunda no agregó ninguna factura ni ningún archivo.

**Un ajuste a la regla.** Si dos cuentas de un proveedor ven la misma factura, cuenta una sola vez; de otro modo se sumaría dos veces. — Propuesto

**Qué falta:**

- [ ] Responsable del proyecto: la primera corrida real, con una cuenta de Adobe, dos veces, y revisar el Excel.
- [ ] Responsable del proyecto: poner la misma clave en el servicio y en el flujo de Drive. Hoy no coinciden y n8n rechaza la subida; por eso falta probar una subida completa.
- [ ] Project Manager: la carpeta compartida de Finanzas en Drive y el acceso de Amazon.
- [ ] Contraparte técnica: dónde vive la base común.

## 2026-12-30 — Factura y recibo de Adobe, en la carpeta compartida

**Qué se pidió.** Bajar la factura y el recibo de cada cuenta de Adobe, de noviembre y diciembre, y guardarlos en la carpeta compartida por mes y por cuenta. El Project Manager los necesita para encontrar un cargo que no sabe de qué cuenta es. — Explícito ([sesión del 30](02-entendimiento/sesiones/2026-12-30-suscripciones-y-quickbooks.md))

**Qué se construyó:** la descarga del recibo y su comprobación con la factura, la memoria por documento, el flujo de n8n y la hoja «Entrega» del Excel. El detalle está en [suscripciones a Drive](04-automatizacion/plataforma-de-datos/6-suscripciones-a-drive.md).

**Qué se comprobó:** las pruebas con datos inventados pasan y la cuenta de n8n puede guardar en la carpeta compartida. No se ha subido ningún documento.

**Aparte.** La suite completa pasa en su orden normal. Cuatro pruebas (una en `test_local.py` y tres en `test_origen_de_datos.py`) fallan si esos archivos se corren sueltos o en otro grupo. Ya pasaba antes de estos cambios: dependen del orden y falta corregirlo.

**Qué falta:**

- [ ] Responsable del proyecto: la primera corrida con una cuenta y después las demás. La clave y el flujo ya están listos.
- [ ] Project Manager: las dos cuentas pendientes y la validación.

**Lo que añadió la transcripción de la sesión:**

- El Excel muestra ahora, por factura, el día de pago, el total y la terminación de la tarjeta que dice el recibo, para buscar el cargo. Probado con datos inventados.
- Hay una aplicación nueva de QuickBooks, separada de la que ya funciona. Falta el acceso y no resuelve los movimientos pendientes del banco (P-49, P-51).
- El Project Manager envía el listado de suscripciones (P-78).
- Preguntas nuevas: P-76, P-77 y P-78.

## 2026-12-30 — Adobe: la factura y el recibo son obligatorios, y se comprueban por mes

**Regla.** De cada fila se bajan los dos documentos: la factura con «Descargar PDF» y el recibo con «Ver recibo». — Explícito (responsable del proyecto, con capturas de la pantalla real)

**Error corregido antes de la primera entrega.** Los meses de una cuenta comparten el número de pedido y casi siempre el valor, y con eso bastaba para aceptar un recibo. Ahora tiene que traer el número de la factura o, si solo trae el pedido, también su fecha. Un mismo archivo no puede ser el recibo de dos facturas. Lo que no se puede comprobar queda «por revisar» y no se sube.

**También:** el botón se reconoce por el letrero que aparece al pasar el cursor, un recibo desactivado se informa sin hacer clic, y se guarda el recibo que se abre encima de la lista.

**Comprobado** con un portal inventado que imita la pantalla. Una prueba falló una vez con el equipo cargado, por un clic que se trabó, y no volvió a repetirse; se añadió un segundo intento. **Por confirmar:** la primera entrega real.

El detalle está en [facturas y recibos de suscripciones](04-automatizacion/plataforma-de-datos/6-suscripciones-a-drive.md).

## 2026-12-30 — Primera entrega real de Adobe a la carpeta compartida

**Resultado.** La corrió la responsable del proyecto. Siete de las ocho cuentas quedaron al día, con factura y recibo. A tres de ellas todavía no les toca diciembre: cobran el último día del mes. — Explícito (resumen de la corrida)

**Corregido después.** La fecha de pago quedaba vacía, porque Adobe la escribe en español; ya se lee en los once recibos.

**Sin confirmar.** Una cuenta con una sola factura no se leía, porque el agente tomaba los textos de toda la página. El primer arreglo falló en la cuenta real. El segundo acepta otra distribución de la fila y, si no la entiende, informa su forma sin datos.

**Pendiente:** repetir la corrida para esa cuenta, diciembre de las tres cuentas, y las dos cuentas sin acceso. **Validación:** pendiente del Project Manager.

## 2026-12-30 — El agente recuerda lo que pasó, y las ocho cuentas quedan al día

**Resultado.** La cuenta de una sola factura quedó completa en diciembre; no tiene factura de noviembre. Siguen pendientes diciembre de tres cuentas, que cobran el último día del mes, y las dos cuentas sin acceso. — Explícito (registro de la corrida)

**Decisión.** Cada aviso queda registrado y el agente lo usa como memoria. — Explícito (responsable del proyecto)

**Construido.** Una bitácora que solo se agrega, sin correos, enlaces, importes ni códigos. Junta las corridas y los avisos de n8n. El agente la recibe antes de cada respuesta. **Por confirmar:** la primera conversación real.

## 2026-12-30 — El agente busca solo lo que falta de Adobe

**Pedido.** Registrar lo que está y lo que no, y que el agente complete lo pendiente de forma automática. — Explícito (responsable del proyecto)

**Construido.** El agente lee el registro y entra solo a las cuentas con algo pendiente, desde el chat o una vez al día. No agrega meses y no reintenta una clave rechazada. **Comprobado** con datos inventados. **Por confirmar:** el primer uso real y el encendido del horario, que sigue apagado.

## 2026-12-30 — El agente en un servidor, con memoria persistente

**Pedido.** Que el agente se lance cada tanto, viva en un servidor, conserve su memoria y deje toda la información trazada. — Explícito (responsable del proyecto)

**Resultado.** Diseño en borrador: [el agente en un servidor](05-orquestacion/agente-en-servidor.md). Falta la autorización de la empresa (P-03) y definir el equipo (P-61).

**Corregido.** El Excel muestra la hora del equipo, y cada recibo guarda la corrida que lo bajó.

## 2026-12-30 — El agente retoma lo que se corta, sin duplicar

**Decisión.** El objetivo es un agente persistente: recibe, ejecuta, espera cuando necesita ayuda y retoma con trazabilidad. — Explícito (responsable del proyecto)

**Construido.** Un trabajo cortado por un reinicio se retoma una vez, con su mismo número. Solo hay una corrida a la vez. El supervisor deja una señal de vida.

**Comprobado** con datos inventados: el proceso se mató en tres puntos de la entrega y el servicio a la mitad; todo quedó completo y sin repetidos. **Pendiente:** el servidor (P-61, P-03) y la prueba de cerrar el computador. El horario sigue apagado.

## 2026-12-30 — QuickBooks: la conexión por la API, lista para la primera consulta

**Pedido.** Empezar la consulta a la API de QuickBooks con lo que recomendó Tecnología. — Explícito (responsable del proyecto)

**Construido.** La [conexión](procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/README.md), solo de lectura y con la aplicación propia. Lee la compañía, el plan de cuentas y lo asentado sin categoría. Guarda la última clave de renovación antes de consultar. Los datos de la aplicación van en un `.env` que git ignora. — Explícito (decisión de la responsable del proyecto)

**Comprobado** con un QuickBooks inventado que cambia la clave en cada uso. **Pendiente:** la primera consulta en la compañía de prueba, con el acceso que pasa el Project Manager. No resuelve la bandeja del banco (P-51) ni la definición del recuento (G-2.1).

## 2026-12-30 — Los modelos de los cuatro primeros procesos, con lo que da el ERP

**Pedido.** No construir nada nuevo por ahora, dejar guardados los flujos de n8n como están y corregir el modelo de los procesos con lo que ya entrega la lectura del ERP. — Explícito (responsable del proyecto)

**Flujos de n8n.** Los diez tienen su copia limpia en el [índice](../agente/integraciones/n8n/README.md). No se creó ni se cambió ninguno.

**Qué cambió en los modelos:**

- **[Recibos](procesos/1-recibos-pendientes/modelo-automatizado.md):** la fuente pasa a ser la lectura del ERP. Entran los ocho estados, el control de lectura completa y una lista aparte para los cargos que nunca tendrán recibo.
- **[QuickBooks](procesos/2-quickbooks-sin-categorizar/modelo-automatizado.md):** el ERP solo sugiere la categoría de la compañía principal. El recuento sale de QuickBooks.
- **[Inventario](procesos/3-inventario/modelo-automatizado.md):** el ERP ya tiene un módulo de inventario. Falta decidir cuál manda, ese o el Excel.
- **[Puntos](procesos/4-puntos-de-fidelidad/modelo-automatizado.md):** el ERP da la lista de cargos de viaje. Dice quién pagó, no quién voló.
- **[Modelo de datos](04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md#qué-llena-la-lectura-del-erp):** una sola tabla dice a dónde va cada campo del ERP y qué tan lleno llegó.

**Corrige la entrada «Lectura de prueba del ERP»:**

- Decía que el ERP reemplaza completos los pasos 1 a 4 de recibos. Reemplaza la exportación y da el estado; la revisión sigue, porque el ERP puede emparejar mal.
- Decía que el serial y la garantía no tienen campo. No lo tienen en gastos; sí en el módulo de inventario.
- Decía que el titular viene con nombre. En la muestra llegó casi siempre vacío.
- Decía que la categoría viene con código. Viene por nombre, y solo en parte de los gastos; el código está en el catálogo.

**Por aclarar:** la muestra trae casi solo cuentas y tarjetas de prueba, y los datos de desarrollo constan como reales (P-73).

**Validación:** pendiente del Project Manager. Ningún proceso cambia de fase.

## 2026-12-31 — Qué falta del ERP para el primer reporte de recibos

**Pedido.** Evaluar todo el proyecto y confirmar si lo que se le pide a Tecnología es lo único que falta. — Explícito (responsable del proyecto)

**Qué se hizo.** Se contrastaron los seis procesos y el agente con el código del ERP y de su MCP. Solo lectura; no se consultaron gastos.

**Qué faltaba pedir** — Explícito (código):

- **Producción:** la lista de gastos solo está en desarrollo. Sin ella no se compara con el reporte del Project Manager.
- **Titular:** el ERP crea las tarjetas del banco sin persona asignada, y el reporte va por titular.
- **Cargo o abono:** sin ese dato, un reembolso puede contarse como recibo pendiente.
- **Permiso:** uno nuevo, solo de lectura, es la condición para que el agente entre sin una persona.

**Qué se deja de pedir:** el filtro por comercio, las notas, el archivo del recibo y el código contable. No hacen falta para contar recibos.

**No es de Tecnología:** la autorización para trabajar con gastos reales (P-03) la da el Gerente, y sin ella no hay comparación.

**Desarrollo no responde.** El 31 no se pudo repetir la lectura de catálogos. Causa por confirmar con Tecnología.

## 2026-12-31 — QuickBooks: primera consulta por la API

**Resultado.** La conexión propia leyó la compañía de prueba del proveedor: nombre, plan de cuentas e informe de movimientos. — Explícito (salida de la orden de prueba)

**Qué lo frenaba.** La dirección de retorno no estaba registrada en la aplicación. Se agregó, y quedó en la [guía](procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/2-conectar-paso-a-paso.md).

**Qué se añadió.** El asistente puede consultar esa lectura, rotulada como compañía de prueba. No cuenta como fuente del reporte.

**Qué falta.** Comprobar el recuento con un movimiento sin categoría en la compañía de prueba; que el Gerente defina qué se cuenta (G-2.1), porque la API no entrega la bandeja del banco (P-51); y, para las compañías reales, las claves de producción, una dirección `https` y la autorización de un administrador.

## 2026-12-31 — La conexión con QuickBooks, en su propia carpeta

**Pedido.** Documentar la conexión en una carpeta prioritaria. — Explícito (responsable del proyecto)

**Qué se hizo.** La nota única se repartió en una [carpeta del proceso 2](procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/README.md): portada, cómo funciona, guía paso a paso, pruebas y condiciones para las compañías reales. Está enlazada al principio de la página de inicio.

**Qué deja claro.** Conectar no resuelve el reporte de los lunes (P-51, G-2.1), y el recuento falta comprobarlo con un movimiento en la compañía de prueba. Falta la revisión de Tecnología.

## 2026-12-31 — El MCP de QuickBooks: qué ofrece

**Pedido.** Leer la documentación del MCP del proveedor, ver sus posibilidades y ventajas, y dejarlo documentado. — Explícito (responsable del proyecto)

**Qué se encontró.** Da reportes, cuentas por pagar y por cobrar, productos y ventas, con permisos de solo lectura. No llega a la bandeja del banco (P-51), no tiene compañía de prueba y admite cinco compañías por espacio de trabajo. — Explícito (documentación del proveedor)

**Cómo queda.** [Documentado](procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/5-mcp-del-proveedor.md) y sin activar. Seguir con la API es una recomendación, Propuesta. También se anotó qué pide el proveedor para dar claves de producción.

## 2026-12-31 — El modelo de recibos, aplicado con datos ficticios

**Pedido.** Empezar a aplicar los modelos. Se eligió recibos porque es el único que ya recorría todo el camino y lo que faltaba era código propio. — Explícito (responsable del proyecto)

**Qué se hizo.** Catorce casos del [modelo automatizado](procesos/1-recibos-pendientes/modelo-automatizado.md#8-con-qué-se-prueba) pasaron a tener prueba y código; con los que ya existían son 20 de 22. — Explícito (pruebas)

- **Leer:** los ocho estados del ERP, y fechas o signos dudosos que detienen el corte.
- **Contar:** «sin titular» por tarjeta, lo que está por revisar, y pagos, intereses y reembolsos aparte.
- **Emparejar:** respeta el signo, la moneda y el nombre completo del proveedor.
- **Decidir:** se confirma solo lo mostrado, y la decisión se conserva entre cortes.
- **Comparar:** un comparador con el reporte del Project Manager da la causa probable de cada diferencia. Si no la encuentra, dice «sin explicar».
- **Lectura del ERP:** la conversión de sus páginas está lista y sin conectar.

**Un caso ya pasaba antes** de cambiar el código: el margen de tres y cuatro días.

**Qué falta.** El recibo adjunto y los colores (casos 9 y 10). Para comparar con datos reales: la autorización del Gerente (P-03), la lectura en producción (P-73) y el reporte del Project Manager del mismo día. El modelo sigue propuesto.

## 2026-12-31 — Reglas para usar la conexión con el ERP

**Decisión.** La conexión se usa solo para leer. Tecnología permite crear datos en desarrollo y ese permiso no se usa. — Explícito (responsable del proyecto)

- Antes de cada lectura se comprueba que no haya herramientas nuevas que escriban.
- Una consulta a la vez, con registro local de para qué se hizo.
- Los datos de desarrollo se tratan como reales.
- Por ahora solo catálogos: organizaciones, categorías y campos de inventario. Los gastos y los titulares esperan la autorización del Gerente (P-03).

**Por qué no respondía desarrollo:** se apaga todos los días a las 7 p. m. — Explícito (Tecnología). Las demás preguntas siguen sin respuesta.

## 2026-12-31 — El recorrido de una cuenta, con su rastro

**Pedido.** Que cada descarga llegue a Drive, que cada ingreso quede registrado con lo que se extrajo y su resultado, que n8n busque el código cuando el sitio lo pida y que esto sirva para las distintas cuentas. — Explícito (responsable del proyecto)

**Qué se hizo.** Se ordenaron las ideas en [un documento](05-orquestacion/recorrido-de-una-cuenta.md) y se contrastaron con el código. La mayor parte ya existe para Adobe.

**Qué se encontró** — Explícito (código):

- No se guarda quién pidió cada ingreso. Un documento decía que sí; se corrigió.
- El control mensual no incluye el proveedor en su llave. Hay que corregirlo antes de sumar otro.
- El flujo de Drive por mes y cuenta acepta únicamente Adobe.

**Los códigos.** Se registra su uso, no el número. — Propuesto

**Queda abierto.** La autorización para leer los buzones (P-11). Solo se documentó: no se cambió código ni flujos.

## 2026-12-31 — Ningún fallo se queda sin registrar

**Pedido.** Que si algo deja de funcionar quede en el registro y el agente pueda ver por qué. — Explícito (responsable del proyecto)

**Qué se encontró.** Varios fallos se perdían: una caída quedaba solo como «fallo», y no se anotaba si fallaba la subida a Drive, si n8n no respondía o si había otra corrida en curso. — Explícito (código)

**Qué se hizo.** Cada fallo queda con su causa, la última pantalla y qué hacer. Cada ingreso dice quién lo pidió. Del código queda cuánto tardó y si sirvió, nunca el número. Hay un resumen por cuenta para la persona y para el agente. [Detalle](05-orquestacion/recorrido-de-una-cuenta.md#si-algo-deja-de-funcionar).

**Cómo se comprobó.** Con pruebas y una demostración de cuentas inventadas. No se entró a ninguna cuenta real ni se cambió n8n.

**Queda para después.** Separar los proveedores en el control mensual, que se hace al sumar Amazon a Drive, y el alias del buzón de cada código.

## 2026-12-31 — Varias cuentas y la fila al final del flujo

**Pedido.** Que la estructura sirva para varias cuentas de varios proveedores, no solo Adobe: también Amazon y distintas cuentas de Uber. Y que el flujo de n8n registre al final qué se extrajo, con fecha y hora. — Explícito (responsable del proyecto)

**Qué se encontró.** El ingreso ya separa proveedor y cuenta. El control mensual y el flujo de Drive no. Ese flujo guarda el documento, pero no anota nada al terminar. — Explícito (código y copia del flujo)

**Qué se propone.** Tres niveles, proveedor, cuenta y documento, y una hoja con los ingresos y los documentos. [Diseño](05-orquestacion/recorrido-de-una-cuenta.md#varios-proveedores-y-varias-cuentas). Sin construir.

## 2026-12-31 — Segunda lectura del catálogo del ERP

- Tres consultas en desarrollo, solo de lectura: organizaciones, categorías de gasto y categorías de inventario. — Explícito (lectura)
- La lista de organizaciones volvió a llegar vacía: queda para el equipo de TI (P-65).
- El catálogo de gastos no cambió y el de inventario se obtuvo completo ([detalle](04-automatizacion/viabilidad/2026-12-30-lectura-de-gastos-del-erp.md)).

## 2026-12-31 — El recorrido del agente, paso a paso

La responsable del proyecto pidió más detalle y que todo funcione solo. El [recorrido de una cuenta](05-orquestacion/recorrido-de-una-cuenta.md) ahora tiene 25 pasos, con quién hace cada uno, qué pasa si falla y en qué estado está. — Propuesto

## 2026-12-31 — La orquestación en un documento y la traza de cada sesión

La responsable del proyecto pidió que el agente deje escrito todo lo que hizo en una sesión y que la orquestación completa esté en un solo archivo. — Explícito

- **Documento:** [la orquestación del agente](05-orquestacion/orquestacion-del-agente.md), con cada herramienta, a quién llama, qué no hace y si pide permiso. Una prueba lo compara con el código.
- **Traza:** cada conversación deja una hoja con lo pedido, el plan, cada paso, lo que pasó en las cuentas, los permisos, los archivos, lo pendiente y la respuesta. La escribe el código. — Probado (datos inventados)
- **Dónde queda:** las sesiones, en el equipo y fuera del repositorio; práctica y real en carpetas distintas.
- **Corrección:** la nota de orquestación decía siete herramientas con permiso; son diez.
- **Falta:** la primera sesión con cuentas reales, y decidir cuánto tiempo se guardan y quién las lee.

## 2026-12-31 — Una sola carpeta para el agente

La responsable del proyecto pidió organizar las carpetas para reconocer de inmediato cuál llama al agente. — Explícito

- **Qué cambió:** todo lo del agente pasó de `laboratorio/finanzas/` a [`agente/`](../agente/README.md). Se llama desde `agente/nucleo/agente.py`; antes la carpeta se llamaba `cerebro`.
- **Herramientas:** el archivo único se dividió en uno por tema. Los nombres, las descripciones y los permisos que recibe el modelo son idénticos. — Probado
- **Pruebas de concepto:** el ciclo con Hermes quedó en [`laboratorio/ciclo-anterior/`](../laboratorio/ciclo-anterior/README.md), con sus pruebas. No se borró nada.
- **Orden nueva:** `make conversar` habla con el agente encendido desde la terminal.
- **Las entradas anteriores** de esta bitácora conservan los nombres de carpeta de su fecha; sus enlaces ya llevan al lugar nuevo.

## 2026-12-31 — Las pruebas de uso, solo con páginas reales

La responsable del proyecto pidió que las pruebas se hagan con las páginas oficiales y dejar de usar datos inventados. — Explícito

- **Terminal:** `make real` enciende el agente con las cuentas reales y `make conversar` habla con él. La práctica hay que pedirla aparte.
- **Cuentas pendientes:** el agente ya no entra a las cuentas de Adobe marcadas como pendientes en la lista de entrega.
- **Se quedan con datos inventados** las pruebas automáticas del código, que corren en GitHub: allí no hay cuentas ni claves.
- **Todavía sin fuente real:** recibos espera la autorización de la Gerencia (P-03), y QuickBooks solo lee la compañía de prueba.

## 2026-12-31 — LifeMiles no abría y el agente se cortaba al segundo mensaje

Lo encontró Natalia al usar el agente con las cuentas reales. Son dos fallos distintos, y ninguno era de la clave.

- **LifeMiles no abría:** la ventana de Chrome de la práctica seguía viva y ocupaba la conexión de la ventana real. Ahora `make real` y `make apagar` la cierran, sin tocar la real, y el aviso dice qué hacer.
- **El agente se cortaba al segundo mensaje:** las novedades se escribían en sus instrucciones en cada mensaje, y el modelo rechaza una conversación en la que cambia algo anterior. Ahora viajan con cada mensaje y lo anterior no se toca.
- **Comprobado:** tres mensajes seguidos con el modelo real y texto inventado, y las pruebas automáticas.
- **La terminal avisa si el agente falla:** antes se quedaba callada. Ahora dice que se detuvo y por qué.
- **Ensayado el recorrido de una conversación:** cuatro mensajes y dos permisos seguidos, con datos inventados, sin cortes.
- **Registro limpio:** se borraron, con el sí de Natalia y una copia previa, los avisos inventados de LifeMiles que unas pruebas del código habían dejado en el registro real. Las pruebas ya no escriben ahí.
- **Falta:** repetir el ingreso a LifeMiles con la cuenta real.

## 2026-12-31 — El agente entró a Adobe desde el chat, y ahora recuerda lo ya pedido

**Primera corrida real desde el chat,** pedida y aprobada por Natalia. Entró a las cuentas activas de Adobe y encontró las facturas de diciembre de las tres cuentas a las que les faltaba. A una de ellas también le bajó facturas de meses viejos, hasta que se cerró su ventana. No subió nada a Drive. Cuatro cuentas no terminaron: sus ventanas de Chrome se cerraron durante la corrida. — Explícito (registro y traza de la sesión)

**Regla de Natalia:** el agente tiene que recordar que esas facturas ya se pidieron, y lo que hay en Drive no se toca.

- **Mira primero su registro:** si la cuenta está al día, responde cuándo se pidió, qué hay guardado y desde qué día se busca la próxima. No entra. — Explícito (código y pruebas)
- **Cuándo sí entra:** si la última revisión completa se cortó, si llegó el día de cobro siguiente, si falta algún archivo o si la persona insiste después de saberlo.
- **Con todas las cuentas,** solo entra a las que les falta algo.
- **Drive:** los flujos solo buscan y agregan. Una prueba nueva falla si alguno llega a tener un paso que borre, mueva o reemplace.
- **Si se cierra una ventana,** el aviso lo dice así, en vez de «fallo inesperado».
- **Límite conocido:** una factura adicional dentro del mismo mes, fuera del cobro habitual, se ve en la visita siguiente o al pedir que entre otra vez.

## 2026-12-31 — LifeMiles, a la carpeta compartida

- **Decisión de la responsable:** los movimientos de LifeMiles van en CSV y Excel a la misma carpeta compartida que Adobe, en su propia carpeta: LifeMiles / mes / persona. — Explícito
- **Qué cambió:** el agente tiene una orden nueva, con permiso previo, que sube los movimientos ya guardados. No entra a la cuenta y no repite un contenido que ya esté ese mes. Usa un flujo propio de n8n, «Finanzas · LifeMiles a Drive», gemelo del de Adobe, que no se tocó.
- **Qué no va:** los vuelos con que se comparan, hasta confirmar que son reales. — Por confirmar
- **Primera lectura real desde el agente:** LifeMiles terminó bien. La actividad de febrero y junio quedó incompleta y la de marzo no aparece; falta revisar por qué.
- **Falta para operar:** el periodo de prueba de n8n terminó y sus flujos no se ejecutan, tampoco la entrega de Adobe a Drive. El flujo de LifeMiles quedó publicado. Con el plan activo se prueba y se hace la primera subida real.

## 2026-12-31 — Trazabilidad por cuenta, entrega comprobada y recuperación

- **Pedido de la responsable:** saber a qué cuentas se entró de verdad, separar proveedores y cuentas, comprobar cada entrega y seguir después de un corte sin repetir nada. — Explícito
- **Ya en el agente:** el registro distingue pedir, visitar, autenticarse y entrar. De lo anterior dice «sin dato». — Probado con datos inventados
- **Instalado el mismo día, con autorización de la responsable:** cuentas de varios proveedores que no se mezclan, entrega con comprobación, reanudación, hoja de seguimiento, vistas para el Excel y una consulta nueva para el agente, `ver_actividad`.
- **Pruebas:** las dos baterías completas pasan en la copia y, después de instalar, en el proyecto. Los datos anteriores del registro quedaron iguales. De los 22 escenarios pedidos, 19 pasan, 2 quedan a medias y 1 está pendiente; el detalle está en la [revisión de viabilidad](04-automatizacion/viabilidad/2026-12-31-trazabilidad-por-cuenta.md#los-22-escenarios).
- **Migración ensayada sobre una copia del registro real:** mismos conteos, integridad correcta y vuelta atrás idéntica. El registro real no se migró.
- **El registro real sí recibió una ampliación:** una tabla y dos columnas nuevas, al encender el agente con el código de los accesos. Solo agrega, y había una copia previa.
- **n8n:** dos flujos preparados para revisar. No se creó ni publicó nada.
- **Corregido e instalado el mismo día:** la lista de pendientes ya muestra las facturas de diciembre descargadas que faltan en la carpeta compartida, y sus recibos como «buscarlo en la cuenta». Ahora sale de los documentos y no de lo anotado en la última entrega. Comprobado con el agente encendido, solo leyendo; el registro conservó sus conteos. Subirlas espera el plan de n8n. — Explícito (sesión del 2026-12-31)
- **Falta para operar:** autorizar la migración, un plan de n8n y repetir lo principal con Drive real. — Pendiente

## 2026-12-31 — El agente trabaja directo cuando la persona lo pide

- **Decisión de la responsable:** la automatización va directa, con una regla fija en vez de una aprobación cada vez. — Explícito
- **Directo:** entrar a las cuentas de Adobe, Amazon y LifeMiles, bajar lo que falta y dejarlo en la carpeta compartida, cuando una persona lo pide en su conversación.
- **Con permiso:** dar por bueno o rechazar un reporte, confirmar o descartar parejas de cargo y factura, preparar categorías, ordenar algo a n8n y leer un extracto con el modelo.
- **Si no lo pide una persona:** los pedidos del supervisor, de n8n o de otro programa se detienen siempre.
- **Límites que siguen en el código:** no repite lo ya bajado ni lo ya entregado, no borra ni reemplaza, y no insiste con una clave rechazada.
- **Varias cuentas en un mismo pedido:** esperan su turno, porque el servicio atiende un pedido a la vez.
- **Riesgo aceptado:** si el agente entiende mal un pedido, ya no hay una pausa que lo frene.
- **Qué no cambia:** el horario automático sigue apagado.

## 2026-12-31 — La carpeta del agente, una carpeta por responsabilidad

- **Pedido de la responsable:** organizar el agente según una estructura de referencia para proyectos de agentes, adaptada a este proyecto y con nombres en español. — Explícito
- **Cómo queda:** el agente, sus herramientas, el modelo, las instrucciones, el servicio, las integraciones y los procesos tienen cada uno su carpeta. El [mapa](../agente/README.md#carpetas) dice a qué equivale cada una.
- **Entrada única:** `agente/principal.py`, que llama a las órdenes que ya existían. Las órdenes de `make` no cambian.
- **Qué no cambia:** lo que hace el agente, sus permisos, sus instrucciones, las conversaciones guardadas, el registro de facturas y lo que está en Drive.
- **Diferencias a propósito:** sin carpeta `src/`, dos instalaciones de dependencias y las claves donde estaban.
- **Pruebas:** pasan las mismas de antes y 36 nuevas, que avisan si falta una carpeta, si una ruta deja de existir o si un programa no arranca al correrlo. — Explícito (sesión del 2026-12-31)
- **Detectado de paso:** la imagen del contenedor no arranca, porque no incluye las conexiones. Ya pasaba antes de este cambio y hoy no se usa; se corrige al preparar el servidor. — Pendiente
- **En las entradas anteriores,** los nombres de carpeta son los de su fecha; solo se corrigieron los enlaces.

## 2026-12-31 — Tres habilidades nuevas para el agente

- **Pedido de la responsable:** empezar a crear habilidades para el agente, con el formato abierto de Agent Skills. — Explícito
- **Hallazgo:** el agente ya usaba ese formato. El repositorio público de referencia trae la especificación y un revisor, no habilidades para instalar.
- **Elegidas por la responsable:** `cuentas-y-entrega`, `diagnosticar-fallos` y `proponer-habilidades`. Quedan nueve.
- **`recibos-de-proveedores` pasa a llamarse `cuentas-y-entrega`:** conserva sus reglas y suma Amazon, LifeMiles y la entrega a Drive.
- **El agente propone y no activa:** deja borradores en su memoria; se revisan con `make habilidades` y una persona los pasa al repositorio.
- **Qué no cambia:** los permisos, las herramientas, las cuentas, lo que está en Drive ni el horario, que sigue apagado. Las reglas que protegen siguen en el texto que el agente lee siempre.
- **Probadas el mismo día con el agente real:** en cuatro preguntas abrió la habilidad que tocaba, no entró a ninguna cuenta y dejó un borrador sin activarlo. Lo que dijo de las cuentas y de los fallos coincide con el registro. — Explícito (sesión del 2026-12-31)
- **Corregido después de la prueba:** contaba como faltantes en Drive facturas antiguas que no son parte de la entrega pedida. Falta repetir esa pregunta. — Pendiente

## 2026-12-31 — Primera habilidad propuesta por el agente

- **Propuesta por el agente y aprobada por la responsable:** `revision-de-la-manana`, que responde qué falta hoy. — Explícito
- **Alcance decidido:** solo cuentas de proveedores y Drive. LifeMiles y los reportes quedan fuera. — Explícito
- **Qué se ajustó del borrador:** menos consultas, sin contar facturas antiguas como faltantes y una respuesta de diez líneas como máximo.
- **Solo mira:** no entra a cuentas ni sube nada. Tampoco llega sola: el horario sigue apagado.
- **Apagado corregido:** `make apagar-real` cerraba también la terminal de la conversación y podía cerrar el navegador. Ahora encender y apagar miran solo a quien atiende cada puerto.
- **Falta:** probarla. El agente ya se reinició con ella. — Pendiente

## 2026-12-31 — Cómo se crean y se documentan las habilidades

- **Pedido de la responsable:** saber dónde están las habilidades, tener a mano lo que trae el repositorio del formato y poder crear una cada vez que el proyecto avance. — Explícito
- **Carpeta nueva:** [las habilidades del agente](05-orquestacion/habilidades/README.md), con la guía, el registro de las diez y qué se usa del repositorio.
- **En el método:** al cerrar la ficha de un producto se pregunta si merece una habilidad. Siempre se propone; la aprueba la responsable.
- **Qué muestra el registro:** cinco se abrieron en una conversación real, una falta probarla y de cuatro no hay dato. Ninguna valida un proceso.
