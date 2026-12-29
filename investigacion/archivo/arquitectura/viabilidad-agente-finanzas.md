---
fecha: '2026-12-15'
tipo: investigacion
tema: arquitectura
estado: borrador
validacion: pendiente
veredicto: viable-con-condiciones
vigencia: respaldo
---

# Viabilidad técnica del asistente de Finanzas

> **Vigencia (2026-12-23).** Respaldo. Recomienda empezar por T4, que está en pausa desde el 2026-12-21, y seguir con T9, que no está en el orden. El [orden de trabajo](../../../docs/00-inicio.md) cambió el 2026-12-22. Lo actual está en [automatización por proceso](../../automatizacion-por-proceso/README.md).

Viable con condiciones / Evaluación para Fabián y Finanzas

**Inferido. Recomendamos autorizar un ensayo local de T4 con datos ficticios.** Una vez iniciado el lote, el asistente prepararía los movimientos y las excepciones aunque Daniel esté ausente. Se detendría antes de escribir hasta que Daniel apruebe la versión exacta. El primer resultado sería una copia comprobable del Excel y un informe de diferencias. [A–C]

### Decisión por proceso

| Prioridad propuesta | Qué se puede ensayar | Qué impide ampliar el uso |
| --- | --- | --- |
| **1. T4**<br>Movimientos | Procesar CSV acumulativos con Python. Guardar el avance localmente con SQLite. | **Por confirmar.** Reglas vigentes, estructura del libro, recálculo y recuperación sin duplicados. [C, D] |
| **2. T9**<br>Devoluciones | Buscar abonos en un archivo de prueba y proponer candidatos a Daniel. | **Por confirmar.** Que el archivo cubra las devoluciones y permita identificar el vínculo. [B, E] |
| **3. T6**<br>Millas y puntos | Simular reservas y actividad de puntos. Distinguir evidencia faltante de acceso fallido. | **Por confirmar.** Qué intercambia el conector MCP y cómo consultar la reserva con permiso. [B, F] |

### Qué permite la vía local

**Explícito.** Fabián indicó que los procesos basados en archivos pueden comenzar en el escritorio. El sistema de gestión empresarial (ERP) tiene flujos de gastos, ingresos e inventario. TI aún debe habilitar la consulta de cargos de tarjeta mediante el conector MCP. Millas e inventario también requieren integración. [B]

**Inferido.** Esta aclaración permite ensayar T4 mientras TI define el conector. Conservamos la preferencia por una fuente corporativa cuando se demuestren cobertura y permisos. La consulta del ERP deja de ser requisito para el ensayo ficticio. [A, B]

### Decisión solicitada a Fabián

**Por confirmar.** Acordar dónde ejecutar la prueba y quién verificará el reinicio. Pedir a TI un ejemplo ficticio de cada operación disponible. Si el escritorio debe funcionar sin supervisión, precisar cuánto tiempo puede estar detenido y quién lo recuperará. [A, B]

**Alcance.** La propuesta evalúa el diseño. Quedan pendientes las pruebas financieras, los accesos reales y el funcionamiento continuo. Las referencias se detallan en la última página.

## Orden de trabajo y dependencia de TI

**Inferido.** Estas bandas comparan dificultad de implementación según fuentes, reglas y permisos. La prioridad de negocio se acuerda con Miki. Lo más sencillo de probar es la lectura de T4. La escritura en Excel se evalúa por separado. [B, G]

| Dificultad | Proceso | Punto de partida y dependencia |
| --- | --- | --- |
| **Baja** | T4. Clasificación | CSV ficticio y copia aislada. La lectura inicial puede probarse sin ERP. |
| **Baja** | PR-09. Ventas | Revisar el comparador semanal existente y la continuidad del histórico antes de proponer cambios. |
| **Media** | T9. Devoluciones | Trabajo local si hay abonos identificables. Si faltan, pedir una fuente adicional a TI. |
| **Media** | PR-03. Comparación con TI | Cotejar archivos del mismo corte. TI aporta la hoja de referencia y aclara qué control ya cubre el ERP. |
| **Media** | PR-05. Seguros | Extraer vigencias y exclusiones con página de respaldo. Un anexo ausente obliga a pedir revisión. |
| **Media** | PR-06. Droneview | Aplicar reglas específicas en su propio libro. Conciliar moneda, corte y comisiones. |
| **Media-alta** | PR-04. Caja | Depende del principal actualizado y los supuestos de Daniel. No incluye ejecutar pagos. |
| **Media-alta** | PR-07. Bancos de 36PP | Separar titularidad económica y origen del movimiento. Controlar totales por entidad. |
| **Media-alta** | PR-08. Mayor de 36PP | Requiere exportaciones por periodo, conciliación por subsidiaria y control de edición del libro. |
| **Alta** | T6. Millas y puntos | Probar con datos simulados. Para operar se necesita la vía de reservas y el alcance de millas por MCP. |
| **Alta** | PR-02. Recibos y órdenes | Comprobar cobertura del módulo de gastos. Una consulta fallida deja el recibo por verificar. |

**Inferido.** T9 puede adelantarse a otros cruces de archivos porque la cancelación conecta el seguimiento del dinero con la revisión de puntos. Si el archivo carece de abonos, se puede continuar con casos simulados mientras TI identifica una fuente válida. [B, E, F]

**Explícito.** El inventario requiere trabajo de integración adicional. Queda fuera de estas once fichas. Los números PR identifican las fichas del informe de procesos. [B, G]

## Arquitectura mínima y opciones de operación

**Inferido.** Un asistente coordina las tareas. Cada tarea tiene reglas, herramientas permitidas y un criterio de cierre. Separar el origen de los datos del procesamiento permite cambiar de un CSV a una consulta autorizada sin reescribir las reglas. [A–C]

### Recorrido propuesto de un lote

| Etapa | Responsabilidad | Control verificable |
| --- | --- | --- |
| **1. Entrada** | Daniel indica el CSV y la copia de referencia. Python valida formato, entidad y periodo. | Rechazar un formato desconocido. El origen se abre solo para lectura. |
| **2. Coordinación** | LangGraph conduce los pasos. SQLite conserva el estado del lote y la revisión pendiente. | Separar el punto de pausa del registro de aprobaciones y efectos. [H] |
| **3. Herramientas** | Normalizar y categorizar con código. Un asistente de consulta con create_agent puede explicar dudas con evidencia. | El control de ejecución (harness) limita herramientas y datos. El modelo no calcula ni autoriza. [J] |
| **4. Aprobación** | Daniel aprueba, corrige o rechaza la versión propuesta. | Un cambio de datos, reglas o libro invalida la aprobación. |
| **5. Registro** | Una herramienta separada escribe en copia, relee y genera el informe. | Una sola edición por libro. Ante duda, conciliar antes de repetir. [H, I] |

### Tres formas de operar

**Inferido. Escritorio supervisado.** Es la opción inicial de menor carga operativa. Permite ensayar sin servidor. Cuando el equipo esté apagado, el proceso quedará detenido. [B, H]

**Inferido. Escritorio con acceso MCP.** Mantendría el mismo proceso y sustituiría solo entradas cuya lectura TI haya demostrado. Requiere permisos y pruebas de equivalencia. [B, K]

**Por confirmar. Ejecución administrada por TI.** Considerarla si se exige operar con el escritorio apagado o con varios usuarios. Definir responsable, respaldo, disponibilidad y coste. Evaluar otra base si aumenta la escritura concurrente. [A, H]

**Inferido.** Diferir n8n hasta necesitar otro disparador. Reservar Playwright para portales autorizados. Evaluar recuperación documental (RAG) solo si las reglas y referencias directas son insuficientes. [A, C]

## T4. Cómo demostrar que el piloto es fiable

**Explícito.** Daniel entrega extractos acumulativos, identifica el libro y revisa las filas incorporadas antes de trasladar el resultado al principal. **Inferido.** Para el piloto proponemos que apruebe el lote antes de escribir en la copia. [C, D]

### Un extracto ficticio de Papelería Nube

**Inferido.** Cada fila describe una prueba independiente. El resultado esperado se prepara antes de ejecutar el clasificador. La coincidencia del proveedor por sí sola no identifica una compra. [C, D]

| Lo que llega | Qué haría el sistema | Qué debe comprobarse |
| --- | --- | --- |
| **Cargo nuevo** | Si está contabilizado, el día cerró y existe una regla inequívoca, proponer la categoría y su origen. | Tras aprobar, aparece una sola fila y coincide con la referencia. |
| **Cargo repetido** | Comparar con el historial. Omitir solo si se confirma que es el mismo movimiento. | Repetir el archivo no añade filas. Dos compras legítimas se conservan. |
| **Cargo tardío** | Si la fecha precede al corte y el cargo falta en el libro, enviarlo a revisión. | Daniel valida la recuperación. El informe lo mantiene visible. |
| **Movimiento abierto** | Si el día sigue abierto o no hay importe contabilizado, aplazarlo. | Revisar en el corte siguiente y distinguirlo de un duplicado. |
| **Regla ambigua** | Mantener «SIN CLASIFICAR», mostrar el motivo y respetar las marcas manuales. | Daniel resuelve. La corrección no cambia la regla para otros lotes. |

### Qué ocurre si el proceso se interrumpe

**Inferido.** Antes de escribir, registrar la intención y comprobar las versiones. Si la aplicación cae al guardar, reabrir la copia. Si el cambio ya consta íntegro, registrar el resultado. Si no puede determinarse, aislar la copia y pedir revisión. [C, H]

**Por confirmar.** Hacer que Excel recalcule la copia y contrastar fórmulas, resultados, estilos y totales con una referencia. La biblioteca openpyxl no evalúa las fórmulas y puede perder elementos gráficos. Si falla la comparación, entregar solo las diferencias. [I]

**Inferido. Informe de salida.** Entregar la versión del lote, el origen de cada regla y una lista de filas incorporadas, omitidas, aplazadas o en revisión. Conciliar el total de filas de entrada con esos cuatro grupos y separar el estado de la copia del estado de entrega del informe. [C]

## T9 y T6. Cuándo termina cada revisión

**Inferido.** Un pasaje puede generar tareas diferentes. Si el comprador cancela un vuelo pagado, suspender la alerta de puntos y comprobar si ya existe un caso T9. Si el vuelo se realiza, revisar T6. Un cambio de la aerolínea requiere que Daniel aclare qué sucedió. [E, F]

### T9. Verificar un reembolso por cancelación

**Explícito.** Daniel identifica la cancelación mediante un aviso o itinerario y busca un abono sin filtros. La fuente exacta y la forma de registrar el cierre siguen pendientes. [E]

| Evidencia disponible | Tratamiento propuesto para T9, inferido de [E] |
| --- | --- |
| Solo reserva o aviso repetido | No iniciar el caso por la reserva sola. Unir dos avisos únicamente si se comprueba que son del mismo hecho. |
| Consulta incompleta | Dejar por verificar. Si la consulta completa no muestra abono ni crédito, mantener pendiente de devolución. |
| Un abono compatible | Comprobar cargo, cancelación, moneda, referencia y uso previo. Daniel confirma el vínculo antes de cerrar. |
| Crédito o diferencia | Separar el crédito de viaje del dinero devuelto. Revisar parciales, otra moneda o varios candidatos. No reclamar automáticamente. |

### T6. Comprobar la acreditación de puntos

**Explícito.** En la observación, Daniel revisó reservas y actividad del programa. No se observó un registro de cierre por vuelo. [F]

| Situación | Tratamiento propuesto para T6, inferido de [F] |
| --- | --- |
| Acceso no disponible | Pendiente de acceso. Conservar el caso y solicitar una vía permitida. El titular gestiona cualquier acceso personal. |
| Vuelo ausente | Pendiente de acreditación. Esperar el margen validado antes de emitir una alerta. |
| Vuelo sin puntos visibles | Pedir revisión. Si aparecen puntos, Daniel verifica programa, fecha y trayecto antes de confirmar. |

**Por confirmar.** Daniel muestra un caso resuelto y otro pendiente de cada tarea, aclara si prima el viajero o la tarjeta y explica los plazos. Miki aprueba la espera y la tolerancia de devolución. [E, F]

**Inferido.** Si dos abonos coinciden en importe y falta la referencia, ambos quedan abiertos como candidatos. Un crédito de viaje tampoco cierra por sí solo una devolución de dinero. [E]

## Qué solicitar a TI para integrar el MCP

**Explícito.** El ERP ya reúne parte de la información. El protocolo de conexión MCP (Model Context Protocol) permite que un cliente descubra las herramientas que ofrece un servidor y las invoque con parámetros definidos. La existencia del conector no acredita qué operaciones están habilitadas para este proyecto. [B, K]

### Muestra técnica solicitada a Fabián

**Por confirmar.** Son requisitos para contrastar con TI. TI debe verificar si el servidor ya devuelve estos campos. [B, E, F, K]

| Capacidad | Datos mínimos de ejemplo | Prueba solicitada |
| --- | --- | --- |
| **Catálogo** | Versión, entorno, transporte, operaciones permitidas, entradas, salidas y errores. | Mostrar el inventario mediante tools/list o documentación equivalente. |
| **T4. Cargos** | Entidad, referencia estable, origen, fecha de contabilización, estado, descripción, importe y moneda. | Comparar una lectura y el CSV del mismo periodo. Explicar diferencias y páginas omitidas. |
| **T9. Abonos** | Referencia del abono, fecha, moneda, importe y vínculo al cargo cuando exista. | Recuperar un abono y demostrar qué pasa si el filtro lo oculta o no hay vínculo. |
| **T6. Millas** | Precisar la dirección del intercambio. Identificar programa, vuelo, fecha, tramo y evidencia de puntos. | Distinguir consulta sin acceso de consulta válida sin actividad. Acordar la fuente de reservas. |
| **Acceso** | Método de autenticación, responsable, permisos por entidad, caducidad, revocación y entorno de pruebas. | Probar lectura permitida, denegación fuera del alcance y ausencia de escritura. |

### Cuándo sustituir el archivo

**Inferido.** Comparar movimientos uno a uno y totales por moneda. Revisar fechas, estados, filtros y paginación. Documentar diferencias y conservar el archivo si falta cobertura. Daniel y Miki deciden si el extracto oficial sigue siendo necesario. [B, D, K]

**Por confirmar.** El inventario queda en una solicitud separada. Para cada capacidad pendiente, pedir responsable, disponibilidad estimada y un ejemplo ficticio. La escritura en ERP no forma parte del ensayo. [B]

**Inferido.** Si el conector devuelve una página incompleta, un error de permiso o una respuesta sin identificador, registrar el motivo y conservar el caso abierto. Una consulta fallida no demuestra que falte el movimiento. [E, K]

## Evaluación de los ocho criterios de viabilidad

**Explícito.** La revisión de diseño del 11 de diciembre calificó la propuesta como viable con condiciones. La tabla aplica los mismos criterios a la alternativa local planteada tras la aclaración de Fabián. El estado técnico de cada prueba sigue abierto. [A, B]

| Criterio | Lectura propuesta | Evidencia para cerrar la condición |
| --- | --- | --- |
| **Acceso** | Condicionado | Fabián delimita carpeta y permisos. Miki aprueba los datos. Daniel entrega ejemplos sin credenciales. [B] |
| **Integración** | Condicionada | TI contrasta las funciones existentes con lo solicitado, documenta brechas y verifica cobertura antes de sustituir archivos. [B, K] |
| **Datos** | Condicionados | Daniel confirma estructura del libro, reglas vigentes y archivos representativos de tarjeta y cuenta corriente. [D] |
| **Cálculo** | Cubierto en diseño | Código verificable para fechas, totales y categorías. Comparar con resultados esperados preparados de manera independiente. [C] |
| **Seguridad** | Cubierta en diseño | Probar un archivo con instrucciones ajenas al proceso, permisos insuficientes y cruce entre entidades. Ninguno debe habilitar acciones. [J] |
| **Operación** | Condicionada | Fabián verifica restauración en equipo autorizado, disponibilidad y procedimiento manual. Designar responsable y suplente. [A, B] |
| **Autonomía** | Acotada en diseño | Rechazo, silencio o cambio de versión impiden escribir. Probar que el modelo no puede ampliar sus permisos. [C, J] |
| **Prueba mínima** | Pendiente | Entregar comparación de dos ejecuciones y de un reinicio con el mismo lote. Confirmar integridad y recálculo de la copia. [C, I] |

### Datos, memoria y acceso

**Inferido.** Guardar por separado el punto de reanudación, el registro de decisiones y el contexto aprobado por entidad. Excluir claves y sesiones del modelo, informes y memoria. Una instrucción dentro de un archivo se trata como dato. La lectura del buzón, los envíos y los pagos quedan fuera del piloto. [A, C, J]

**Por confirmar.** Acordar con TI quién puede leer los registros y durante cuánto tiempo, cómo se restauran y qué se elimina al cerrar el ensayo. Mantener las muestras ficticias separadas de los libros operativos. [A, J]

## Plan de pruebas y decisión de avance

**Explícito.** La metodología exige validar cada proceso con su responsable y mantener el flujo actual como oficial durante la prueba en paralelo. Las pruebas de facturas ficticias no demuestran la categorización bancaria de T4. [A, L]

| Etapa propuesta | Entrega y responsable | Condición de avance |
| --- | --- | --- |
| **Entender** | Natalia contrasta con Daniel las reglas, el corte y la copia al principal. Se mide la línea base. | Daniel reconoce el flujo y las excepciones en casos representativos. |
| **Modelar** | Natalia prepara entradas y salidas esperadas. Reservar un periodo independiente para validación. | Se cumple la fidelidad acordada y Miki aprueba el modelo futuro. |
| **Diseñar** | Fabián revisa dependencias, permisos y recuperación. Delimitar lectura, aprobación y copia. | Se aprueba el diseño y se descartan funciones duplicadas. |
| **Construir y probar** | Probar primero sin escritura y luego sobre copia. Fabián revisa el código. Daniel ejecuta la aceptación. | El lote sobrevive al reinicio. La referencia y la copia coinciden y el original queda intacto. |
| **Validar en paralelo** | Comparar el resultado con el proceso oficial durante ciclos acordados que incluyan un cierre de mes. | Miki revisa las diferencias y autoriza el alcance operativo. |
| **Operar** | El responsable designado vigila fallos, permisos y versiones. Mantener disponible la vía manual. | Se cumplen los umbrales. Ante daño al libro o acceso indebido, suspender y revisar. |

### Cómo medir el beneficio

**Inferido.** Comparar tiempo activo por lote, espera, intervenciones, duplicados y movimientos omitidos frente a la referencia. En T9 contar cierres incorrectos por cancelación y en T6 confirmaciones incorrectas por vuelo. Medir preparación y revisión además de la ejecución. [A, C, E, F]

**Por confirmar.** Miki fija umbrales y ciclos antes de medir. Para estimar el beneficio neto, restar al valor del tiempo ahorrado el coste de soporte, infraestructura y consumo. Sin volúmenes, tiempos y tarifas validados, no se proyecta un ahorro. [A]

**Inferido. Criterio de parada.** Una fila omitida sin explicación, una escritura duplicada o una fórmula alterada impiden ampliar la prueba. Conservar la referencia, aislar la copia y repetir el caso corregido antes de solicitar una nueva aprobación. [C, I]

## Decisiones para la reunión y fuentes

**Por confirmar.** Proponemos cerrar la reunión con un alcance de prueba, un responsable de cada dependencia y una condición explícita para continuar. [A, B]

| Responsable | Acuerdo que se necesita |
| --- | --- |
| **Fabián** | Confirmar el entorno local y la recuperación. Identificar qué expone el MCP, qué falta, quién lo habilita y cómo probarlo sin datos reales. |
| **Daniel** | Validar las reglas y mostrar el traspaso al libro principal. Identificar la vista de abonos y la evidencia válida de puntos por vuelo. |
| **Miki** | Acordar prioridades, datos permitidos, autonomía, tolerancias y umbrales de aceptación. Determinar quién aprueba si Daniel está ausente. |
| **Natalia** | Consolidar la referencia ficticia y las discrepancias. Presentar resultados reproducibles para que los valide una persona distinta de quien construye. |

### Alcance de las referencias

**Explícito** indica una afirmación documentada. **Inferido** identifica una recomendación de ingeniería. **Por confirmar** indica una condición sin evidencia suficiente o pendiente de decisión.

**[A]** Metodología y criterios de viabilidad. Revisión de diseño del 11 dic 2026, criterios 1–8. [Metodología](../../../docs/00-metodologia.md) / [Criterios](../../../docs/04-automatizacion/criterios-de-viabilidad.md) / [Revisión](../../../docs/archivo/04-propuesta-agentica/viabilidad/2026-12-11-diseno-agente-finanzas.md)

**[B]** Orientación de Fabián compartida el 15 dic 2026. [Prioridades y dependencias de TI](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=53-1921) / [Propuesta](propuesta-automatizacion-finanzas.md) / [Preguntas](../../../docs/01-contexto/preguntas-abiertas.md)

**[C]** Arquitectura mínima y contrato de pruebas T4. [Flujo desde el extracto hasta la copia](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-1867) / [Contrato](contrato-y-pruebas-t4.md) / [Diseño](../../../docs/archivo/04-propuesta-agentica/arquitectura-minima.md)

**[D]** Modelo T4, reglas y controles. Informe de procesos, pp. 11 y 14–16. [Modelo T4](../../../docs/procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md)

**[E]** Modelo T9, R-T9-101 a 106, C-13 y U-T9-01/02. [Flujo de devoluciones](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-1895) / [Modelo T9](../../../docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md)

**[F]** Modelo T6, RC-10, R-T6-20 a 23 y C-T6-16. [Flujo de millas y puntos](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-1881) / [Modelo T6](../../../docs/procesos/4-puntos-de-fidelidad/2-modelo.md)

**[G]** Informe de procesos del 14 dic 2026, pp. 8–17. [Once procesos por dificultad](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=56-1906) / [Informe](../../../docs/archivo/02-entendimiento/IFCORE-619-informe-de-procesos.md) / [Herramientas](../../../docs/archivo/04-propuesta-agentica/herramientas-por-proceso.md)

**[H]** LangGraph y SQLite. [Persistencia](https://docs.langchain.com/oss/python/langgraph/persistence) / [Reanudación de tareas](https://docs.langchain.com/oss/python/langgraph/interrupts) / [Escritura concurrente](https://www.sqlite.org/whentouse.html)

**[I]** openpyxl. [Evaluación de fórmulas](https://openpyxl.readthedocs.io/en/stable/simple_formulae.html) / [Límites al guardar un libro](https://openpyxl.readthedocs.io/en/stable/tutorial.html)

**[J]** OWASP. [Permisos mínimos y prevención de inyección de instrucciones](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)

**[K]** MCP, especificación del 25 nov 2025. [Catálogo de herramientas](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) / [Autorización](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization)

**[L]** Laboratorio de facturas del 10 dic 2026, evidencia registrada para T01, T03, T04 y T05. [Evidencia](../piloto-facturas/laboratorio-y-evidencia.md)

**Inferido.** Si el libro no supera la prueba de integridad, mantener el alcance en lectura y borradores. Así se puede evaluar el ahorro y preservar el original. [C, I]
