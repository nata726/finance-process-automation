---
tipo: metodologia
estado: borrador
fecha: 2026-12-09
vigencia: vigente
---

# Metodología de trabajo

**Estado:** borrador (2026-12-09). Revisada el mismo día con la investigación de métodos; ver [Fundamentos](#fundamentos).

## Por qué existe este documento

Natalia lo planteó así (2026-12-09):

> «vamos a realizar un proceso de entendimiento profundo y luego un proceso adecuado de ingeniería para modelación […] requiero un proceso serio de automatización, aunque acá es importante la rapidez de la entrega, para mí es importante entregar productos sólidos y que pueda explicar».

Este documento convierte esa indicación en un proceso concreto. Para cada tarea que se automatice define qué se hace, en qué orden, qué se entrega en cada fase y qué tiene que cumplirse para pasar a la siguiente.

## Idea central

1. **Primero se entiende y después se modela.** La solución sale del modelo, no de una intuición.
2. **El modelo se puede poner a prueba.** Se acepta solo cuando reproduce casos reales que no se usaron para escribirlo.
3. **El lenguaje orquesta y explica; el código calcula.** Toda cifra la produce código predecible y probado, nunca el texto que redacta un modelo de lenguaje.
4. **Cada producto es explicable.** Se puede decir qué hace, con qué datos y reglas, dónde decide una persona y cómo se comprobó que funciona.
5. **La rapidez viene de trabajar tarea por tarea, no de saltarse fases.**

## Qué significa «modelar» aquí

Modelar es representar de forma explícita y verificable cómo funciona el trabajo. Por cada tarea se hacen cuatro modelos:

| Modelo | Qué responde | Forma |
|--------|--------------|-------|
| **Proceso** | ¿Qué pasos hay, en qué orden, quién los hace, con qué herramienta, qué los dispara y dónde se decide algo? | Diagrama de flujo con un carril por rol (ver «Convenciones») |
| **Datos** | ¿De dónde sale cada dato, qué campos tiene, qué calidad tiene y qué tan sensible es? | Tabla de fuentes con responsable, frecuencia, formato esperado, forma de obtención, validaciones existentes y sensibilidad |
| **Reglas y cálculos** | ¿Qué decide Daniel y con qué criterio? ¿Cómo calcula cada cifra (sus «lógicas»)? | Tablas de decisión; una ficha por cada línea de cálculo; registro de supuestos |
| **Control** | ¿Qué hace la máquina, qué hace o aprueba una persona, qué pasa si algo falla y cómo se apaga? | Tabla de autonomía por etapa (ver «Autonomía») |

Primero se modela el **proceso actual**, tal como se hace hoy. Después, el **proceso futuro**: qué se automatiza, qué queda manual y dónde aprueba una persona.

### Tablas de decisión

Siguen el estilo del estándar DMN.

- Las columnas de entrada tienen tipo y valores posibles.
- Cada fila es una regla con su identificador (R-001, R-002…).
- Cada tabla declara su **política de resolución**, es decir, qué pasa cuando dos reglas se aplican a la vez:
  - **Prioridad**: para clasificar, por ejemplo categorizar movimientos bancarios. Gana la salida de mayor prioridad en una lista fija, y así queda explicado por qué se decidió eso.
  - **Recolectar**: para señales, por ejemplo anomalías. Devuelve todas las que se disparan.
  - Se evita «la primera que coincida», porque depende del orden de las filas.
- Cada tabla tiene una **regla por defecto** de prioridad mínima: «SIN CLASIFICAR → revisión manual». Así un hueco se ve, en vez de producir una categoría por silencio.
- Los umbrales (por ejemplo, «importe por encima de lo habitual») son entradas documentadas, no constantes escondidas.
- Se buscan solapes y huecos de forma sistemática. Las reglas sobre texto libre («la descripción contiene…») necesitan casos de prueba propios.

### Cálculos

- **Ficha por línea de cálculo.** Cada línea de un informe (por ejemplo, del flujo de caja) tiene una ficha con:
  - nombre, entidad y moneda, con su regla de conversión;
  - de qué depende el cálculo (por ejemplo, vencimientos o calendario de nómina);
  - fuente y supuesto;
  - responsable y umbral de importancia.
- **Registro de supuestos.** Para cada supuesto se anota su efecto, qué tan fiable es, quién lo propuso y quién lo aprobó.
- **Conciliaciones antes que revisión a ojo.** Las hojas de cálculo operativas casi siempre tienen errores: en un estudio, el 94 % de las revisadas a fondo los tenía, y las inspecciones detectan alrededor del 60 %. Lo que más se escapa es lo que falta. Por eso cada cálculo se protege con identidades que deben cumplirse:
  - la suma de los movimientos clasificados iguala el movimiento del extracto, por cuenta y periodo;
  - el saldo inicial más los cobros menos los pagos iguala el saldo final de cada entidad.

### Cómo se sacan las reglas de Daniel

Lo que un experto dice no siempre coincide con lo que hace. Por eso las reglas se sacan con casos concretos, no con entrevistas generales:

1. Lo que Daniel ya escribió (su *skill*) se usa como primer borrador de las tablas.
2. Daniel categoriza un lote real pensando en voz alta, y en los casos dudosos se le pregunta: «¿por qué esta y no otra?».
3. Con decisiones pasadas se aplica el método de decisiones críticas: «¿qué notaste primero?».
4. Se le explica la tabla resultante para que la corrija (*teach-back*).
5. Las reglas dichas se contrastan con lo que de verdad se clasificó en el historial.

### La *skill* que Daniel ya usa

Es el **primer borrador del modelo de reglas, no el producto**. Se audita sin tocar el original, en siete pasos:

1. **Congelarla.** Copia intacta en `fuentes/` con el *hash* de cada archivo, más la herramienta y el modelo con que se usa y de 3 a 5 ejecuciones reales recientes con sus entradas y salidas.
2. **Revisar la seguridad de todos sus archivos:** llamadas de red, acceso a archivos y operaciones ajenas a su propósito.
3. **Convertir cada instrucción en una regla** con identificador y tipo: negocio, cálculo, formato, proceso o criterio.
4. **Hacer explícitos los supuestos:** qué es una semana, fecha de corte, tipo de cambio, signos, duplicados, redondeo y qué fuente manda cuando no coinciden.
5. **Marcar dónde se calcula cada cifra:** en la hoja, en un script o en el texto que escribe el modelo. Las cifras que salen del texto del modelo son las primeras que pasan a código.
6. **Listar los modos de fallo:** archivo ausente, columna renombrada, importes como texto, cambios en una web, instrucciones escondidas en una página…
7. **Ejecutarla varias veces sobre la misma entrada**, en sesiones limpias, y comparar cifra a cifra. Mientras no se resuelva [P-03](01-contexto/preguntas-abiertas.md), se usan datos sintéticos.

El resultado es la especificación de la tarea, y es literalmente su modelo de reglas (`2-modelo.md`).

### Qué significa «reproduce casos reales»

Para que el modelo de reglas se acepte, tiene que acertar en casos que no se usaron para escribirlo:

- Se arma un **conjunto de referencia** con casos ya resueltos por Daniel, dividido en un **periodo de desarrollo** (para escribir y ajustar las reglas) y un **periodo reservado** que no se toca.
- Los **umbrales de aceptación se fijan y se anotan en la bitácora antes** de ejecutar nada sobre el periodo reservado.
- Se miden dos cosas distintas:
  - **Fidelidad:** ¿el modelo reproduce lo que Daniel entregó en su momento, con los datos que había entonces? La salida de la fase 2 depende de esto.
  - **Precisión:** ¿se acerca a lo que de verdad ocurrió? Mejorarla ya es diseñar el proceso futuro, y lo aprueba Miki.
- Cada discrepancia se clasifica: error de la regla, error histórico del propio proceso o caso ambiguo. Los ambiguos vuelven a la conversación con Daniel.

## Fases por tarea

```mermaid
flowchart LR
    F1[1. Entendimiento] --> C1{Daniel valida<br/>con casos reales}
    C1 -->|sí| F2[2. Modelado]
    C1 -->|no| F1
    F2 --> C2{Fidelidad en el periodo reservado<br/>y modelo futuro aprobado}
    C2 -->|sí| F3[3. Requisitos y diseño]
    C2 -->|no| F2
    F3 --> C3{Diseño aprobado<br/>y sin duplicar al equipo técnico}
    C3 -->|sí| F4[4. Construcción]
    C3 -->|no automatizar| FIN[Se documenta la decisión]
    F4 --> C4{Aceptación por alguien<br/>distinto de quien construye}
    C4 -->|sí| F5[5. Validación en paralelo]
    C4 -->|no| F4
    F5 --> C5{Criterios fijados antes cumplidos<br/>y paso a operación aprobado}
    C5 -->|sí| F6[6. Operación]
    C5 -->|no| F4
```

| Fase | Qué se hace | Qué se entrega | Condición para pasar | Quién valida |
|------|-------------|----------------|----------------------|--------------|
| **1. Entendimiento** | Observar (indagación contextual, pensar en voz alta, preguntas sobre decisiones concretas), reunir los artefactos reales y medir la línea base por separado | `1-entendimiento.md`: descripción del proceso actual, línea base con procedencia y confianza, registro de validación | Daniel valida tras recorrer de 3 a 5 casos reales, al menos uno excepcional; las incidencias abiertas quedan aceptadas por escrito | Daniel |
| **2. Modelado** | Auditar la *skill*; hacer los cuatro modelos del proceso actual y luego el modelo futuro; armar el conjunto de referencia | `2-modelo.md`; el conjunto de referencia real queda fuera del repositorio | Fidelidad dentro de umbrales fijados antes; sin solapes ni huecos no intencionados; modelo futuro aprobado | Daniel (modelo actual); Daniel y Miki (modelo futuro) |
| **3. Requisitos y diseño** | Requisitos con criterios de aceptación medibles; alternativas (*skill* con scripts, MCP, script o aplicación, herramienta de flujos, automatizar una parte o **no automatizar**); registro de la decisión; autonomía por etapa; riesgos y controles | `3-requisitos-y-diseno.md` | Diseño aprobado; confirmado que no duplica el trabajo del equipo técnico | Miki; Fabián |
| **4. Construcción** | Construir por incrementos pequeños y probar en dos capas (ver abajo) | Producto + `4-pruebas.md` | Regresión completa sin fallos, consistencia dentro del umbral y aceptación ejecutada por alguien distinto de quien construye | Daniel ejecuta la aceptación; Fabián revisa el código |
| **5. Validación en paralelo** | El producto funciona en modo sombra junto al proceso manual, que sigue siendo el oficial; se clasifican las discrepancias | `5-validacion.md` con métricas antes y después | Al menos un cierre de mes; varios ciclos seguidos dentro de los criterios fijados antes; sin pasar del máximo de ciclos anotado | Daniel; Miki |
| **6. Operación** | Uso normal, con responsable, criterios para apagarlo, métricas frente a la línea base y regla de degradación | `ficha-de-producto.md` | — | — |

**Pruebas en dos capas (fase 4):**

- **Núcleo de cálculo:**
  - pruebas unitarias y de regresión sobre archivos de referencia;
  - identidades que deben cumplirse: las sumas cuadran y los saldos se encadenan entre semanas;
  - pruebas de lo esperado, por ejemplo: duplicar un cobro debe subir la caja final exactamente en ese importe.
- **Capa de lenguaje:**
  - comprobaciones automáticas: cada cifra del texto coincide con la salida del cálculo y no aparece ninguna cifra que no esté ahí;
  - cada caso se ejecuta varias veces y debe salir bien **en todas** (`pass^k`). Si el asistente acierta el 75 % de las veces, tres ejecuciones seguidas salen bien solo el 42 % de las veces;
  - comparación con la *skill* congelada.
- **Errores sembrados:** se introducen errores a propósito para comprobar que los controles los detectan.

**Cómo se valida:** con un mensaje breve o una revisión corta con quien corresponda, no con reuniones largas. Cada validación queda en la [bitácora](00-bitacora.md) con qué se validó, quién, cuándo y las observaciones. Nunca se pregunta solo «¿está bien?»: se recorren casos concretos.

**Volver atrás es parte del método.** Si aparece información que contradice un modelo, la tarea vuelve a la fase que corresponde y el cambio queda anotado.

## Línea base

- Los tiempos de una sesión donde la persona piensa en voz alta **no son línea base**, porque esa técnica altera la tarea.
- La línea base se obtiene de tres fuentes:
  - observaciones silenciosas y cronometradas de ejecuciones reales;
  - un autorregistro breve en cada ejecución;
  - el historial que ya existe: versiones de las hojas, correos y registros del ERP.
- Cada cifra lleva mediana, rango, número de ejecuciones, procedencia (observada, autorregistro, historial o estimación) y nivel de confianza.
- El tiempo de trabajo se separa del tiempo de espera, y se cuenta el retrabajo.
- Las definiciones de cada métrica se fijan en la fase 1 y se reutilizan sin cambios en la fase 5.

## Autonomía

Cada automatización se divide en cuatro etapas: obtener la información, analizarla, decidir y ejecutar. Cada etapa tiene su propio nivel de autonomía.

- **Escalones:** modo sombra (sin efecto) → sugerencia → aprobación previa → ejecución con revisión.
- **Sube por tipo de caso, no en bloque.** Solo cuando se cumplen, durante varios ciclos seguidos, los umbrales fijados antes. Durante la fase de sugerencia se registra cuántas propuestas se aceptan tal cual, cuántas se editan y cuántas se rechazan.
- **Baja un escalón automáticamente** ante cualquier cambio de modelo, prompt, herramienta o fuente de datos, o ante cualquier incidente.
- **Siempre con aprobación:** pagos, envíos externos y crear programas de fidelidad.
- **Los umbrales** son decisión de Miki ([P-13](01-contexto/preguntas-abiertas.md), [P-19](01-contexto/preguntas-abiertas.md)); ninguna fuente los fija.
- **Contra la aprobación por inercia:**
  - se siembran errores conocidos en lo que revisa Daniel, para comprobar que los detecta;
  - cada propuesta se muestra junto a la evidencia de dónde sale;
  - se limita cuántas aprobaciones se le piden.

## Rapidez sin saltarse fases

- **Tarea por tarea.** Cada tarea avanza por su cuenta. La primera priorizada puede llegar a validación mientras otras siguen en entendimiento.
- **Detalle proporcional.** Una tarea pequeña puede tener un modelo de media página. Lo que no cambia es que exista y que se valide.
- **Tiempo máximo por fase y máximo de ciclos de paralelo.** Se acuerdan por tarea y se anotan en la bitácora. Si se superan, se revisa el alcance en vez de alargar la fase en silencio.
- **Primero lo de más valor y menos riesgo**, según los [criterios de priorización](03-restricciones-y-riesgos/restricciones-y-criterios.md) y con la línea base medida, no con impresiones.
- **La entrega de Daniel nunca depende de algo sin validar.** Hasta que termina la fase 5, el proceso manual sigue siendo el oficial.

## Explicabilidad

### Ficha de producto

Todo producto que llega a operación tiene una ficha de una página con estos apartados:

1. **Problema que resuelve** y para quién.
2. **Qué hace y qué no hace.**
3. **Datos:** de dónde los toma, con qué permisos y qué hace con ellos.
4. **Reglas que aplica**, con enlace al modelo de reglas.
5. **Autonomía por etapa** y dónde decide una persona.
6. **Cómo se verifica** que funcionó en cada ejecución.
7. **Cuándo y cómo se apaga**, y cómo se vuelve al proceso manual.
8. **Métricas:**
   - horas ahorradas **descontando el tiempo de revisión y mantenimiento**;
   - errores;
   - porcentaje de propuestas anuladas o editadas por una persona;
   - porcentaje de errores sembrados que se detectaron.
9. **Limitaciones conocidas** y casos que no cubre.
10. **Responsable** de operarlo y de mantenerlo.

Al cerrar la ficha se responde también: **¿esto merece una habilidad para el agente?** Cuándo sí y cuándo no está en la [guía de habilidades](05-orquestacion/habilidades/guia.md#cuándo-vale-la-pena).

### Cadena de trazabilidad

Cualquier comportamiento del producto se puede seguir hacia atrás hasta su origen:

```
reunión / sesión → tarea (inventario) → modelo (proceso, datos, reglas, control)
   → requisito → decisión de diseño → prueba → resultado de validación
```

Cada requisito cita la parte del modelo de la que sale. Cada prueba cita el requisito que comprueba. Así se responde a «¿por qué hace esto?» sin depender de la memoria de nadie.

## Datos y confidencialidad en el modelado

Las cifras de la empresa son confidenciales incluso dentro de ella ([reunión, D1](01-contexto/2026-12-09-reunion-arranque.md)). Por eso se trabaja con **dos entornos**:

- **Documentación (este repositorio):**
  - tablas, fichas y casos de prueba con **datos sintéticos** de la misma forma que los reales;
  - sirven para documentar y probar la lógica, pero no para medir la precisión.
- **Entorno restringido** (el que se acuerde en [P-03](01-contexto/preguntas-abiertas.md)):
  - ahí viven el conjunto de referencia real y las pruebas sobre el periodo reservado;
  - de ahí solo salen métricas agregadas, sin cifras.
- **Notas de sesiones:** se limpian de cifras antes de guardarse aquí.
- **Originales** (transcripciones, grabaciones, extractos, la *skill* congelada): solo en `fuentes/`, que tiene permisos restringidos y está excluida de git ([P-01](01-contexto/preguntas-abiertas.md)).
- **Seguridad del diseño:**
  - la autorización vive fuera del modelo;
  - el acceso de solo lectura se impone en el origen de los datos, con un rol de solo lectura;
  - extraer, calcular y redactar van separados;
  - un agente que lee correo no puede, en la misma sesión, enviar correos ni escribir en el ERP.

## Convenciones de notación

- **Diagramas:**
  - Mermaid dentro del Markdown, con un subgrupo por rol.
  - Se usan solo los equivalentes del subconjunto básico de BPMN: inicio y fin, tareas, subprocesos, decisiones exclusivas y paralelas, datos y temporizadores.
  - Antes de enseñárselo a Daniel, se revisa con las siete pautas de modelado (7PMG):
    - pocos elementos, y descomponer los diagramas de más de 50;
    - un solo inicio y un solo fin;
    - sin decisiones de tipo «o»;
    - bloques estructurados;
    - etiquetas en forma verbo-objeto.
  - Hay dos niveles:
    - **descriptivo**, para validar con Daniel;
    - **analítico**, para diseñar: añade plazos y esperas, caminos de error y repeticiones del tipo «por cada cuenta».
  - Las decisiones complejas no se dibujan como cascadas: el diagrama remite a su tabla de decisión.
- **Reglas:** tablas de decisión como se describe arriba, con al menos un ejemplo resuelto por regla.
- **Fuentes:** `[mm:ss]` para las grabaciones y transcripciones, o la fecha de la sesión.
- **Etiquetas:** **Explícito**, **Inferido** y **Por confirmar**.
- **Estado de cada documento:** borrador, revisado o aprobado.

## Papeles

| Persona | Papel en el método |
|---------|--------------------|
| Natalia | Conduce el proceso: observa, modela, diseña, construye y documenta. No acepta lo que ella misma construyó |
| Daniel | Dueño del proceso actual: valida el entendimiento y el modelo, ejecuta los casos de aceptación de la fase 4 y participa en la validación en paralelo |
| Miki | Prioriza; fija los umbrales de aceptación y de autonomía; aprueba el modelo futuro, el diseño y el paso a operación. Si hace falta, hace una segunda lectura de los modelos |
| Fabián | Contraparte técnica: confirma que no se duplica el trabajo del equipo técnico, revisa los cambios de código y acompaña las integraciones con la plataforma |

Papeles propuestos a partir de la [reunión de arranque](01-contexto/2026-12-09-reunion-arranque.md) y de la investigación; pendientes de confirmar con cada persona.

## Expediente por tarea

Cuando una tarea del [inventario](02-entendimiento/inventario-de-tareas.md) entra en la fase 1, se crea su carpeta:

```
docs/procesos/N-nombre-corto/
  README.md
  1-entendimiento.md
  2-modelo.md
  3-requisitos-y-diseno.md
  4-pruebas.md
  5-validacion.md
  ficha-de-producto.md
```

Cada archivo se crea al llegar a su fase. Así todo lo que hace falta para explicar un producto queda en un solo lugar.

## Fundamentos

Esta metodología se revisó el 2026-12-09 con una investigación de métodos. El informe completo, con enlaces, se guarda localmente fuera del repositorio. Estas son las fuentes principales:

**Cómo observar y medir el trabajo**
- Indagación contextual (Beyer y Holtzblatt).
- Pensar en voz alta (Ericsson y Simon) y sus efectos sobre la tarea (van den Haak et al.).
- Método de decisiones críticas (Hoffman, Crandall y Shadbolt, 1998).
- Análisis jerárquico de tareas (Annett; Stanton, 2006).
- Dumas, La Rosa, Mendling y Reijers, *Fundamentals of Business Process Management*, sobre descubrimiento de procesos y análisis cuantitativo.

**Cómo modelar procesos y decisiones**
- OMG, BPMN 2.0.2 (2014), e ISO/IEC 19510:2013, que define el subconjunto descriptivo.
- Mendling, Reijers y van der Aalst (2010), *Seven Process Modeling Guidelines* (7PMG).
- OMG, DMN 1.5 (2024).
- Calvanese et al. (2016), sobre cómo detectar solapes y huecos en tablas de decisión.

**Cálculos y hojas de cálculo**
- Panko (2000, 2015), sobre errores en hojas de cálculo y la eficacia de las inspecciones.
- ICAEW, *Financial Modelling Code*.
- *FAST Standard* (02c, 2019).
- HM Treasury, *AQuA Book* (2025): verificación frente a validación, registro de supuestos y revisión independiente.
- AFP (2022), buenas prácticas de previsión de caja.

**Cómo validar**
- Reserva Federal de EE. UU., SR 11-7: validación de modelos, con *back-testing* sobre un periodo no usado y umbrales fijados de antemano.
- NIST SP 800-188 (2023): datos sintéticos frente a entornos protegidos.

**Qué automatizar y con cuánta autonomía**
- Parasuraman, Sheridan y Wickens (2000): niveles de automatización por etapa.
- Feng, McDonald y Zhang (2025): niveles de autonomía de los agentes.
- NIST AI 600-1 (2024): sesgo de automatización y supervisión humana.
- van der Aalst, Bichler y Heinzl (2018); Wellmann et al. (2020); Lacity, Willcocks y Craig (2015): criterios para elegir qué tareas automatizar.

**Control interno y seguridad**
- COSO (2026), *Achieving Effective Internal Control Over Generative AI*. Se consultó a través de resúmenes, no el documento original.
- OWASP: Top 10 para aplicaciones con modelos de lenguaje (2026, consultado vía resumen) y su hoja de buenas prácticas para MCP.

**Skills y MCP**
- Especificación abierta *Agent Skills* (agentskills.io) y su guía para evaluar *skills*.
- Especificación del *Model Context Protocol*, revisión 2026-07-28.

**Datos personales**
- Ley 1581 de 2012 de Colombia (protección de datos personales).

**Lo que ninguna fuente resuelve:**
- pesos validados para priorizar tareas;
- cuánto debe durar la validación en paralelo;
- los umbrales de aceptación y de autonomía.

Son decisiones del proyecto y quedan anotadas en la bitácora antes de medir.
