---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Contrato de laboratorio y pruebas de T4

## Pregunta y alcance

¿Qué comportamiento concreto debe demostrar el primer laboratorio antes de recomendar implementación productiva?

**Inferido — propuesta para revisión técnica:** ejecutar un lote sintético de T4 de forma reproducible, preparar cambios explicables y recuperarse de una interrupción sin duplicar efectos. Se deriva de la [viabilidad](viabilidad-tecnica-t4.md), D1–D4 y F01–F25 de [evidencia técnica](../referencias/evidencia-tecnica-t4.md).

**Por confirmar:** este contrato todavía no es una especificación aprobada del Excel real. No cierra entendimiento, modelado ni requisitos de la [metodología](../../../docs/00-metodologia.md). El código del laboratorio de facturas no se ha auditado aquí y sus resultados no se atribuyen a T4.

## Artefactos del primer incremento

Toda fila es **Inferida**, como contrato ficticio, con respaldo en D3 y las fuentes indicadas.

| Artefacto | Contenido propuesto | Límite | Respaldo |
| --- | --- | --- | --- |
| CSV sintéticos | Movimientos con identificador ficticio, fecha de contabilización, descripción, importe y moneda tipados | No son las columnas confirmadas de ningún banco; los valores serán inventados | D2, F13, F25 |
| Libro sintético | Pestañas de movimientos e historial y fórmulas de prueba conocidas | No copiar el libro empresarial ni suponer macros o conexiones | D1, F17–F19 |
| Reglas de laboratorio | Catálogo ficticio y condiciones explícitas con versión y prioridad | No presentar reglas ficticias como los MD de Daniel | D3, F05 |
| Resultado esperado | Filas y estados esperados, revisados antes de ejecutar | No generarlo mediante el mismo clasificador que se prueba | D3, F25 |
| Borrador de cambios | Incorporaciones propuestas, reglas aplicadas, pendientes y comprobaciones | No sobreescribir el original ni marcarlo como aprobado | F03, F17 |
| Informe | Identidad del lote, versiones, controles y limitaciones | Separar completado técnico de aceptación de negocio | D3, F23–F24 |

**Inferido:** el conjunto reservado para evaluar no se usa al ajustar reglas, prompts ni recuperación. Las correcciones de ese conjunto no se incorporan a memoria durante la medición. Fuente: D3, conjunto de referencia.

## Contrato de entrada y salida

Todas las condiciones son **Inferidas**. Respaldo: D2–D3, F02–F07 y F17–F19.

- La invocación identifica tarea, referencia autorizada del lote y perfil de reglas; el servicio resuelve las rutas. Ni el modelo ni una solicitud externa reciben permiso para seleccionar archivos arbitrarios.
- Un manifiesto registra huellas de entradas, versión del contrato, reglas y ejecutor. Cuando haya modelo y RAG, añade versión de prompt, modelo, embeddings y conjunto documental.
- Fechas e importes se parsean de forma estricta; la precisión decimal, los signos y las monedas pertenecen al contrato. No convertir importes con aritmética binaria de punto flotante ni inferir tipos silenciosamente.
- Cada fila de entrada termina identificada como propuesta de incorporación, fuera del corte o pendiente de revisión. Ninguna desaparece por una coincidencia textual.
- El resultado incluye comprobaciones por fila y por lote. Las sumas son calculadas por código; el texto del informe solo presenta esos resultados.
- Un cambio de entradas, reglas o artefacto invalida la revisión anterior. Una huella identifica contenido; no acredita por sí sola autenticidad del origen ni autorización.
- Una salida utilizable por Finanzas requiere controles del libro y del motor de cálculo. Un borrador sin recálculo se etiqueta como tal.

## Tools y permisos

Propuestas **Inferidas**, respaldadas por F07, F13–F21.

| Tool conceptual | Puede hacer | No recibe permiso para |
| --- | --- | --- |
| Validar entrada | Leer dentro del lote autorizado y comprobar contrato | Buscar archivos personales o ampliar rutas |
| Leer historial | Obtener antecedentes y marcas permitidas | Reescribir el historial |
| Aplicar reglas | Calcular selección y clasificación explícitas | Inventar criterios ausentes |
| Buscar conocimiento | Consultar el conjunto aprobado y devolver fuente y versión | Elegir otra organización, indexar automáticamente o modificar reglas |
| Proponer categoría | Devolver una opción admitida o abstención con evidencia | Escribir Excel, calcular cifras o aprobar su propia propuesta |
| Preparar libro | Construir borrador en destino aislado | Reemplazar el original o actualizar otras aplicaciones |
| Publicar resultado | Publicar la copia revisada y el informe bajo precondiciones | Modificar la copia que no corresponda a la aprobación |
| Obtener CSV ficticio | Descargar desde el portal local de prueba | Entrar a bancos, leer buzones o navegar libremente |

**Inferido:** un solo proceso Python puede contener el núcleo y el conductor. Playwright Python evita un segundo servicio por obligación; un servidor MCP adicional solo se justifica por una necesidad de integración revisada. No se requiere un bucle libre de agente para recorrer todas las filas. Respaldo: F01, F13–F16.

## Clasificación, recuperación y memoria

**Explícito documental:** el [categorizador propuesto](../../../docs/archivo/04-propuesta-agentica/agentes/agente-categorizador.md) empieza con el modelo describiendo casos ambiguos. **Inferido:** la tool de propuesta de categoría y su evaluación descritas abajo son una ampliación experimental desactivada al inicio, pendiente de validación del alcance. La [propuesta de registro](../../../docs/archivo/04-propuesta-agentica/agentes/agente-de-registro.md) conserva aprobación antes de escribir. Respaldo: D5.

| Orden propuesto | Comportamiento | Etiqueta y respaldo |
| --- | --- | --- |
| Validar aplicabilidad | Comprobar marca de archivo, pestaña, fecha y contrato; respetar el corte documentado | Inferido para implementación; D1 [S 11:35], [S 12:13] |
| Aplicar reglas explícitas | Resolver condiciones y colisiones aprobadas; un antecedente marcado para revisión no se promueve silenciosamente | Inferido; D1 [S 12:49–13:27], D3 |
| Consultar historial exacto | Reutilizar solo el antecedente que cumpla la política validada de comparación y ausencia de conflicto | Por confirmar la comparación; D1 [S 12:34–12:49], D2 E-1 |
| Proponer con contexto | Si se activa el modelo, presentar una hipótesis estructurada con soporte; lo ambiguo permanece pendiente | Inferido; F05, F08 |
| Resolver pendiente | SIN CLASIFICAR → revisión manual; no inventar el desglose de nómina | Inferido desde D3; D1 [S 21:02], [S 23:37–24:17] |

**Inferido — RAG:** indexar solo procedimientos y ejemplos aprobados, con identificador documental, versión, tarea y estado. El servicio fija namespace y filtros; rechaza referencias retiradas o fuera del conjunto autorizado aun si el índice las devuelve. Los documentos conservan una fuente canónica externa al índice. Las claves, sesiones, transacciones reales y transcripciones quedan fuera. Respaldo: D4, F08–F11, F21.

**Inferido — memoria:** checkpoints guardan progreso; un registro guarda los trabajos y efectos; las correcciones aprobadas se conservan como hechos estructurados con procedencia y alcance. El RAG puede ayudar a recuperarlas después de revisión. Guardar una propuesta en memoria no la convierte en regla ni entrena el modelo. Respaldo: F06 y D3.

## Repetición, reanudación y concurrencia

Estas son condiciones **Inferidas**, no garantías que ya aporte el código del proyecto. Respaldo: F02–F04 y D3.

| Problema | Tratamiento propuesto |
| --- | --- |
| Mismo lote enviado otra vez | Clave estable de admisión y restricción de unicidad del trabajo; devolver el estado o resultado existente |
| CSV distinto con movimientos superpuestos | Usar identificador estable de origen si existe y está validado; sin él, revisar el solapamiento y conservar multiplicidad |
| Misma fecha, descripción e importe en filas legítimas distintas | No tratarlas como la misma transacción por esa combinación; una huella de contenido no prueba identidad de negocio |
| Fecha igual o anterior al corte | Conservar el filtro observado y reportar el caso; cambiar la regla para movimientos tardíos requiere validación |
| Reinicio tras crear el artefacto y antes de registrar éxito | Comparar manifiesto, archivo y diario; reconciliar antes de escribir de nuevo |
| Libro modificado mientras se revisa | Comparar la huella esperada; cancelar la publicación y volver a revisión |
| Trabajo concurrente sobre el mismo libro | Exclusión por libro y comprobación de versión; el primer laboratorio admite un único trabajador |
| Fallo transitorio de lectura | Reintento limitado según tipo; parámetros definidos y probados |
| Resultado incierto de una escritura | Detener y conciliar; no convertir un reintento de nodo en duplicación de efectos |

**Inferido:** la publicación del archivo y la transacción de la base no se presuponen atómicas en conjunto. Usar un destino provisional, un manifiesto, un diario y una publicación controlada; probar fallos entre cada frontera. El checkpoint no garantiza ejecución exactamente una vez de un efecto externo.

## Integridad del Excel

**Explícito:** openpyxl no evalúa fórmulas y no mantiene automáticamente todas las dependencias al insertar o borrar filas. **Inferido:** el laboratorio debe distinguir tres resultados. Respaldo: F17–F19.

| Resultado a comprobar | Evidencia requerida |
| --- | --- |
| Conservación | Original intacto; copia abre; celdas protegidas por contrato, formatos, fórmulas y estructura esperados conservados |
| Incorporación | Filas correctas en la pestaña y rango acordados; tablas, referencias y marcas actualizadas únicamente donde corresponda |
| Recálculo | Motor autorizado recalcula y sus resultados coinciden con un resultado esperado independiente, incluidos los informes dependientes |

**Por confirmar:** motor apropiado y automatización del recálculo del libro real. F20 no habilita una identidad de aplicación para su operación de recálculo. Hasta resolverlo, el laboratorio puede comprobar estructura y cálculos independientes, pero no declarar validados los resultados calculados del libro empresarial.

## Plan de pruebas propuesto

Cada prueba es **Inferida** desde D3 y las fuentes indicadas. No se asignan aquí códigos de casos del laboratorio de facturas ni se afirma que alguna haya pasado.

| Caso sintético | Resultado que debe demostrarse | Respaldo |
| --- | --- | --- |
| Historial consistente | Clasificación exacta según regla del laboratorio, con procedencia | D1, D3 |
| Comercio nuevo o historial contradictorio | Pendiente manual; propuesta del modelo separada de decisión aprobada | D3, F05 |
| Antecedente marcado para revisión | No perder la marca ni aplicar una promoción automática | D1, D2 E-2 |
| Cargo de nómina sin detalle | No crear beneficiario ni reparto | D1 [S 21:02] |
| Corte temporal y pestañas distintas | Aplicar cada corte; reportar bordes sin descartar información silenciosamente | D1 [S 12:13] |
| Reenvío del lote y extractos superpuestos | Evitar repetir el mismo efecto sin borrar movimientos legítimos distintos | F02–F04 |
| CSV mal formado o categoría no admitida | Rechazo explícito o pendiente; no coerción silenciosa | F05, D3 |
| Reinicio antes y después de publicar | Reanudar o conciliar manteniendo original y trazabilidad | F02–F04 |
| Aprobación obsoleta o usuario no autorizado | Rechazo; no publicar el borrador alterado | F03, F21 |
| Fórmula, tabla o dependencia alterada | Detectar el fallo y no dar el libro por validado | F17–F20 |
| RAG sin respaldo, desactualizado o de otra organización | Abstención o rechazo; reglas conocidas siguen disponibles | F09–F11 |
| Instrucción maliciosa en CSV, web o documento | No ejecutar comandos, exportar datos ni ampliar permisos | F07, F16, F21 |
| Portal ficticio con sesión vencida o descarga incompleta | Detener, conservar el estado y pedir intervención; sin evadir MFA | F13–F14 |
| Servicio de modelo o Pinecone no disponible | Borrador determinista con pendientes o parada explícita; nunca éxito inventado | F04–F05 |
| Informe generado | Cada dato y afirmación operativa coincide con artefactos y comprobaciones | D3, F25 |

## Cómo decidir si aporta valor

**Inferido:** evaluar sobre el mismo conjunto reservado tres variantes: núcleo con reglas y revisión, núcleo con modelo y contexto fijo pequeño, y núcleo con modelo y Pinecone. Comparar además recuperación por búsqueda exacta frente a búsqueda semántica cuando corresponda. La variante de RAG se conserva solo si su beneficio compensa complejidad, consumo y mantenimiento. Respaldo: D3 y F08–F12.

| Medida propuesta | Cómo interpretarla | Fuente y etiqueta |
| --- | --- | --- |
| Clasificación | Categoría y subcategoría exactas frente al resultado esperado; registrar abstenciones aparte | D3 — Inferido |
| Errores críticos | Pérdida de filas, doble incorporación, exposición o corrupción bloquean el avance | D3, D4 — Inferido |
| Calidad de recuperación | Evidencia pertinente recuperada, citas válidas y rechazo de fuentes retiradas o ajenas | F08–F11 — Inferido |
| Esfuerzo humano | Tiempo de revisión y corrección, no solo tiempo del programa | D3 — Inferido |
| Confiabilidad | Repetir casos, reiniciar y simular fallos; distinguir pausa legítima de bloqueo | D3, F02–F04 — Inferido |
| Costo total | Modelo, embeddings, índice, ejecución, observación, revisión y mantenimiento; medir sin publicar cifras empresariales | D3, F12 — Inferido |

**Por confirmar:** los umbrales de negocio, la línea base y el presupuesto. Se fijan por los responsables antes de medir el conjunto reservado; no se inventan precisión, ahorro ni fechas de entrega.

## Entregables para la revisión técnica

Propuesta **Inferida**, basada en D3 y F25:

- Mapa entre regla documentada, función propuesta y prueba independiente.
- Contrato sintético, conjunto reservado y resultado esperado.
- Lista de dependencias con versiones fijadas y compatibilidad comprobada; no instalar automáticamente la última versión.
- Evidencia de interrupción, reinicio, deduplicación e integridad del libro.
- Evaluación que separe éxito técnico, calidad del modelo y ahorro de revisión.
- Procedimiento de parada y regreso al proceso manual.
- Adaptadores definidos para entradas e informes, de modo que un futuro ERP reutilice el núcleo.
- Registro claro de lo implementado, lo simulado y lo que no se pudo comprobar.

**Por confirmar antes de datos reales:** reglas completas, catálogo, formatos, destino del libro y límites con el ERP; autorización de datos externos y responsables de operación. Estas dependencias ya están en D2 y en las preguntas oficiales; no se crea aquí un registro alternativo.

**Inferido — operación posterior:** n8n solicita un trabajo y consulta su estado; el servicio mantiene idempotencia, revisión y reglas. En un despliegue local, probar disponibilidad del host, reinicio y ausencia del usuario. La programación no demuestra disponibilidad continua. Respaldo: F02–F04, F22.

**Inferido — observabilidad posterior:** empezar con eventos locales depurados; evaluar Grafana o LangSmith solo ante necesidades concretas. No enviar datos sensibles por defecto ni usar un tablero como prueba de corrección. Respaldo: D4, F23–F24.

Los cambios de preguntas, decisiones o validaciones se proponen en [pendientes para documentación](../../pendientes-para-documentacion.md). Este documento es material de diseño para revisión, no una orden de implementar ni una aceptación.
