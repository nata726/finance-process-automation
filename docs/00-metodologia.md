# Metodología de trabajo

**Estado:** borrador (2026-12-09)

## Por qué existe este documento

Natalia lo planteó así (2026-12-09):

> «vamos a realizar un proceso de entendimiento profundo y luego un proceso adecuado de ingeniería para modelación […] requiero un proceso serio de automatización, aunque acá es importante la rapidez de la entrega, para mí es importante entregar productos sólidos y que pueda explicar».

Este documento convierte esa indicación en un proceso concreto. Para cada tarea que se automatice, define:

- qué se hace;
- en qué orden;
- qué se entrega en cada fase;
- qué tiene que cumplirse para pasar a la siguiente.

## Idea central

1. **Primero se entiende y después se modela.** La solución sale del modelo, no de una intuición.
2. **Cada producto es explicable.** Se puede decir qué hace, con qué datos, con qué reglas, dónde decide una persona y cómo se comprobó que funciona.
3. **La rapidez viene de trabajar tarea por tarea, no de saltarse fases.**

## Qué significa «modelar» aquí

Modelar es representar de forma explícita y verificable cómo funciona el trabajo. Por cada tarea se hacen cuatro modelos:

| Modelo | Qué responde | Forma |
|--------|--------------|-------|
| **Proceso** | ¿Qué pasos hay, en qué orden, quién los hace, con qué herramienta, qué los dispara y dónde se decide algo? | Diagrama de flujo con un carril por rol |
| **Datos** | ¿De dónde sale cada dato, qué campos tiene, qué calidad tiene y qué tan sensible es? | Tabla de fuentes y campos; diagrama de entidades si hace falta |
| **Reglas** | ¿Qué decisiones toma Daniel y con qué criterio? ¿Qué cálculos hace (sus «lógicas»)? | Tablas de decisión (condición → resultado) con ejemplos resueltos |
| **Control** | ¿Qué hace la máquina, qué hace o aprueba una persona, qué pasa si algo falla y cómo se apaga? | Tabla de puntos de control |

Primero se modela el **proceso actual**, tal como se hace hoy. Después, el **proceso futuro**: qué se automatiza, qué queda manual y dónde aprueba una persona.

Un modelo de reglas es bueno solo si **reproduce casos reales**. Con las mismas entradas tiene que dar el mismo resultado que Daniel. Si no lo hace, el modelo está incompleto, aunque parezca razonable.

## Fases por tarea

```mermaid
flowchart LR
    F1[1. Entendimiento] --> C1{Daniel confirma<br/>la descripción}
    C1 -->|sí| F2[2. Modelado]
    C1 -->|no| F1
    F2 --> C2{El modelo reproduce casos reales<br/>y el modelo futuro está aprobado}
    C2 -->|sí| F3[3. Requisitos y diseño]
    C2 -->|no| F2
    F3 --> C3{Diseño aprobado<br/>y sin duplicar al equipo técnico}
    C3 -->|sí| F4[4. Construcción]
    C3 -->|no automatizar| FIN[Se documenta la decisión]
    F4 --> C4{Cumple los criterios<br/>de aceptación}
    C4 -->|sí| F5[5. Validación en paralelo]
    C4 -->|no| F4
    F5 --> C5{Resultados aceptados<br/>y paso a operación aprobado}
    C5 -->|sí| F6[6. Operación]
    C5 -->|no| F4
```

| Fase | Qué se hace | Qué se entrega | Condición para pasar | Quién valida |
|------|-------------|----------------|----------------------|--------------|
| **1. Entendimiento** | Observar, preguntar, reunir los artefactos reales (hojas, correos, informes) y medir la línea base: tiempo, errores, retrabajo y esperas | `1-entendimiento.md`: ficha del proceso actual + línea base | La descripción es correcta y está completa | Daniel |
| **2. Modelado** | Los cuatro modelos del proceso actual y, después, el modelo futuro | `2-modelo.md`: diagramas, tabla de datos, tablas de reglas con ejemplos y puntos de control | El modelo de reglas reproduce casos reales y el modelo futuro está aprobado | Daniel (el modelo actual); Daniel y Miki (el futuro) |
| **3. Requisitos y diseño** | Requisitos con criterios de aceptación medibles. Alternativas con sus ventajas e inconvenientes: *skill*, adaptar el MCP, aplicación sencilla, automatización parcial o **no automatizar**. Registro de la decisión. Riesgos y controles de la tarea | `3-requisitos-y-diseno.md` | Diseño aprobado y confirmado que no duplica al equipo técnico | Miki; Fabián |
| **4. Construcción** | Construir por incrementos pequeños; cada incremento se prueba contra los casos del modelo | Producto + `4-pruebas.md` | Cumple todos los criterios de aceptación | Natalia |
| **5. Validación en paralelo** | El producto funciona junto al proceso manual durante los ciclos acordados y se comparan los resultados. Daniel mantiene el control y su entrega no depende del producto | `5-validacion.md` | Resultados aceptados; paso a operación aprobado | Daniel; Miki |
| **6. Operación** | Uso normal, con responsable, forma de apagarlo y métricas frente a la línea base | `ficha-de-producto.md` | — | — |

**Cómo se valida:** con un mensaje breve o una revisión corta con quien corresponda, no con reuniones largas. Cada validación queda en la [bitácora](00-bitacora.md): qué se validó, quién, cuándo y con qué observaciones.

**Volver atrás es parte del método.** Si aparece información que contradice un modelo, la tarea vuelve a la fase que corresponde y el cambio queda anotado. Lo que no se hace es seguir construyendo sobre un modelo que ya se sabe incorrecto.

## Rapidez sin saltarse fases

- **Tarea por tarea.** Cada tarea avanza por su cuenta. La primera priorizada puede llegar a validación mientras otras siguen en entendimiento. No hay que entender las ocho tareas para empezar a entregar.
- **Detalle proporcional.** Una tarea pequeña puede tener un modelo de media página. Lo que no cambia es que exista y que se valide.
- **Tiempo máximo por fase.** Para cada tarea se acuerda cuánto puede durar cada fase y se anota en la bitácora. Si se supera, se revisa el alcance en vez de alargar la fase en silencio.
- **Primero lo de más valor y menos riesgo.** El orden lo dan los [criterios de priorización](03-restricciones-y-riesgos/restricciones-y-criterios.md).
- **La entrega de Daniel nunca depende de algo sin validar.** Hasta que la fase 5 termine, el proceso manual sigue siendo el oficial.

## Explicabilidad

### Ficha de producto

Todo producto que llega a operación tiene una ficha de una página con estos apartados:

1. **Problema que resuelve** y para quién.
2. **Qué hace y qué no hace.**
3. **Datos:** de dónde los toma, con qué permisos y qué hace con ellos.
4. **Reglas que aplica**, con enlace al modelo de reglas.
5. **Dónde decide una persona** y qué pasa si no aprueba.
6. **Cómo se verifica** que funcionó en cada ejecución.
7. **Cómo se apaga** y cómo se vuelve al proceso manual.
8. **Métricas:** línea base frente al resultado actual.
9. **Limitaciones conocidas** y casos que no cubre.
10. **Responsable** de operarlo y de mantenerlo.

### Cadena de trazabilidad

Cualquier comportamiento del producto se puede seguir hacia atrás hasta su origen:

```
reunión / sesión → tarea (inventario) → modelo (proceso, datos, reglas, control)
   → requisito → decisión de diseño → prueba → resultado de validación
```

Cada requisito cita la parte del modelo de la que sale. Cada prueba cita el requisito que comprueba. Así se responde a «¿por qué hace esto?» sin depender de la memoria de nadie.

## Datos y confidencialidad en el modelado

Las cifras de la empresa son confidenciales incluso dentro de ella ([reunión, D1](01-contexto/2026-12-09-reunion-arranque.md)). Por eso:

- Los ejemplos de esta documentación (tablas de reglas, casos de prueba) usan **datos sintéticos** que tienen la misma forma que los reales.
- Las pruebas con datos reales se hacen fuera de esta carpeta, en el entorno que se acuerde (ver [P-03](01-contexto/preguntas-abiertas.md)). Aquí solo se registra el resultado: si pasó o no y qué diferencias hubo, sin cifras.
- Las notas de las sesiones se limpian de cifras antes de guardarse aquí.
- Los originales (transcripciones, extractos, archivos de trabajo) solo se guardan en `fuentes/`. Esa carpeta tiene permisos restringidos y está excluida de git ([P-01](01-contexto/preguntas-abiertas.md)).

## Convenciones de notación

- **Diagramas:** Mermaid dentro del Markdown. Se versionan como texto, se ven en GitHub y en VS Code, y se pueden editar sin herramientas especiales. En los diagramas de proceso hay un subgrupo por rol (Daniel, Miki, sistema, etc.).
- **Reglas:** tablas de decisión con columnas de condiciones y de resultado, y al menos un ejemplo resuelto por regla.
- **Fuentes:** `[mm:ss]` para la transcripción de la reunión de arranque. Para las sesiones de observación, la fecha y el número de la nota.
- **Etiquetas:** **Explícito** (lo dijo o lo mostró alguien), **Inferido** (deducción) y **Por confirmar**.
- **Estado de cada documento:** borrador, revisado o aprobado.

## Papeles

| Persona | Papel en el método |
|---------|--------------------|
| Natalia | Conduce el proceso: observa, modela, diseña, construye y documenta |
| Daniel | Dueño del proceso actual: valida el entendimiento y el modelo, y participa en la validación en paralelo |
| Miki | Prioriza; aprueba el modelo futuro, el diseño y el paso a operación |
| Fabián | Contraparte técnica: confirma que no se duplica el trabajo del equipo técnico y acompaña las integraciones con la plataforma |

Papeles propuestos a partir de la [reunión de arranque](01-contexto/2026-12-09-reunion-arranque.md); pendientes de confirmar con cada persona.

## Expediente por tarea

Cuando una tarea del [inventario](02-entendimiento/inventario-de-tareas.md) entra en la fase 1, se crea su carpeta:

```
docs/tareas/Tn-nombre-corto/
  1-entendimiento.md
  2-modelo.md
  3-requisitos-y-diseno.md
  4-pruebas.md
  5-validacion.md
  ficha-de-producto.md
```

Cada archivo se crea al llegar a su fase. Así todo lo que hace falta para explicar un producto queda en un solo lugar.
