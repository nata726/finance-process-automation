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

- [ ] Hacer la sesión grabada con Daniel (hoy, 15:00).
- [ ] Guardar la grabación y la transcripción en `fuentes/` y analizarlas.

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
