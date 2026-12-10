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
