---
fecha: '2026-12-15'
tipo: investigacion
tema: arquitectura
estado: borrador
validacion: pendiente
vigencia: respaldo
---

# ¿Cuándo puede recibir Daniel solo el Excel actualizado?

> **Vigencia (2026-12-23).** Respaldo. Propone empezar por T4, que está en pausa desde el 2026-12-21. El [orden de trabajo](../../../docs/00-inicio.md) cambió el 2026-12-22. El método para decidir cuánto delegar puede servir a cualquier proceso.

[Tablero para Fabián](https://www.figma.com/board/Whoif5XJxvSwXEHAqodZMZ?node-id=1-4) · [Cronología](https://www.figma.com/board/Whoif5XJxvSwXEHAqodZMZ?node-id=1-5) · [Propuesta base](propuesta-automatizacion-finanzas.md) · [Revisión de viabilidad](../../../docs/archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md)

**Explícito · objetivo de Natalia, 15 de diciembre de 2026.** Daniel debería recibir el resultado de la actualización rutinaria sin tener que mantener una conversación abierta ni confirmar cada movimiento. El [modelo actual de T4](../../../docs/procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) conserva decisiones manuales y consultas obligatorias. La [orientación de Fabián](../../../docs/00-bitacora.md) del 14 de diciembre permite empezar con los archivos locales. La revisión se incorporó el día siguiente.

**Inferido · decisión propuesta para Fabián.** Empezar por la menor unidad verificable de T4. Tomar el mismo extracto ficticio, comparar el resultado esperado con el motor existente y pedir en paralelo una exportación sintética de gastos. Incorporar persistencia en los pasos que deban esperar o recuperarse. Elegir una vía de clasificación por operación y entidad. La [comparación A–D](../../../docs/archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md) evita pagar por mantener tres clasificadores.

**Por confirmar · alcance de la entrega.** Distinguir recibir filas propuestas, obtener una copia verificada, actualizar el archivo de trabajo y trasladar al libro maestro. El piloto prueba las dos primeras. Aprobar una no autoriza las siguientes. Ver [P-13, P-27, P-38, P-40 y P-41](../../../docs/01-contexto/preguntas-abiertas.md). El acceso a correo y bancos requiere una decisión propia.

## 1. Cómo decidir qué automatizar

**Inferido · método para cada proceso.** Aplicar el mismo ciclo a una unidad identificable, por ejemplo un movimiento, un caso de devolución o un tramo. Fuentes de diseño en [metodología](../../../docs/00-metodologia.md), [criterios de viabilidad](../../../docs/04-automatizacion/criterios-de-viabilidad.md) y [validación y evidencia](validacion-y-evidencia.md).

| Etapa | Trabajo de ingeniería | Evidencia para avanzar |
|---|---|---|
| Observar | Daniel recorre un caso normal, uno dudoso y uno que debe detenerse. Fijar el inicio y el cierre observable. | Casos sintéticos etiquetados por Daniel y tiempo de intervención del proceso actual. |
| Delimitar | Separar la fuente de verdad, la regla y quién puede autorizar el efecto. Distinguir lectura, cálculo, escritura y entrega. | Entrada mínima, excepción, resultado esperado y responsable por acción. |
| Reutilizar | Comparar en el mismo corte la habilidad actual, una exportación si existe y el procedimiento vigente de referencia. | Una explicación por diferencia. Un caso sin datos queda sin evaluar. |
| Probar | Inyectar duplicados, un corte entre escritura y registro, cambios de versión, fallo de acceso y rechazo. | El sistema recupera el estado sin repetir efectos ni transformar un fallo en una ausencia. |
| Contrastar | En paralelo y con autorización, comparar una copia con el resultado oficial. Contar también lo que se retiene. | Evidencia de fidelidad y tiempo ahorrado. Miki aprueba tolerancias, duración y riesgo aceptable. |
| Delegar | Abrir solo una clase de casos que haya pasado los controles. Definir cómo suspenderla y quién resuelve incidentes. | Política identificada por entidad, operación, vigencia, límites y responsable. Volver a supervisión cuando cambie la regla. |

## 2. Estado del arte aplicado a los once procesos

**Explícito · alcance de las fuentes.** El [mapa de procesos](../../../docs/02-entendimiento/mapa-de-procesos.md) recoge nueve guías y dos procesos observados. El [dictamen por proceso](../../../docs/archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md) distingue el piloto, la viabilidad parcial y los procesos sin modelo validado. Los enlaces externos describen prácticas disponibles en otros sistemas. No acreditan herramientas instaladas, permisos ni plazos internos.

**Inferido · cómo leer la tabla.** Cada fila ordena el primer ensayo posible por nuevas dependencias, ambigüedad y consecuencias de equivocarse. La columna de referencia describe capacidades documentadas. La aplicación es una hipótesis y la última columna exige validación. El orden técnico no fija el calendario ni amplía el alcance de [P-39](../../../docs/01-contexto/preguntas-abiertas.md).

| Orden y proceso | Explícito · referencia técnica | Inferido · acción mínima y salida útil | Por confirmar · condición de avance |
|---|---|---|---|
| 01 · [Ventas](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-2007) | [Agrupación de datos](https://learn.microsoft.com/en-us/power-query/group-by) por claves y agregados. | Conservar el resumen ya automatizado. Repetir un periodo cerrado y comprobar la comparación histórica sin sumar una semana dos veces. | Daniel explica cómo reconoce una corrección posterior. Sin fallo demostrado, no invertir en reconstruir. |
| 02 · [T4](../../../docs/procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) | [Conciliación por reglas](https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/set-up-bank-reconciliation-matching-rules) con revisión de coincidencias múltiples. | Aplicar el motor de la entidad a extractos acumulados. Entregar filas candidatas, motivos de omisión y conciliación. Escribir requiere otra prueba. | Daniel confirma configuración, firma de movimiento y tardíos. TI compara la cobertura del módulo de gastos. |
| 03 · [Comparación TI](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-1923) | [Combinación de consultas](https://learn.microsoft.com/en-us/power-query/merge-queries-overview) por claves y filas sin correspondencia. | Alinear cortes. Separar filas únicas, múltiples y ausentes antes de comparar la categoría. Entregar diferencias justificadas. | Fabián aclara si aún se usa la hoja y si duplica otra revisión. Retirar la tarea si perdió utilidad. |
| 04 · [T9](../../../docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md) | [Devoluciones parciales y fallidas](https://docs.stripe.com/refunds) como ejemplo del ciclo de un reembolso. | Vincular cancelación, cargo y crédito o abono. Mostrar candidatos y siguiente revisión. Un aviso por sí solo no cierra el caso. | Daniel acredita la fuente completa. Miki decide margen de espera y tolerancia. |
| 05 · [Seguros](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-1951) | [Extracción de párrafos y tablas](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/prebuilt/layout?view=doc-intel-4.0.0) con estructura documental. | Probar solo con pólizas ficticias. Asociar cada fecha y cobertura a página, versión y anexo. Generar alertas, dejando contradicciones abiertas. | Daniel valida exclusiones y Miki el alcance. El ejemplo técnico no implica subir documentos. |
| 06 · [Droneview](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-1965) | [Aritmética decimal](https://docs.python.org/3/library/decimal.html) con redondeo explícito. | Aislar su configuración, moneda y comisión. Comparar movimientos con el resumen recalculado. | Validar conversión y redondeo. Su posición técnica no altera la prioridad de entidades definida por negocio. |
| 07 · [Caja semanal](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-1937) | [Agrupaciones](https://learn.microsoft.com/en-us/power-query/group-by) por fecha y [rangos de Excel](https://learn.microsoft.com/en-us/office/dev/add-ins/excel/excel-add-ins-ranges-set-get-values). | Separar saldos observados y previsiones, identificar entradas antiguas y emitir un escenario semanal. Mantener pagos fuera del alcance. | Observar la rutina y verificar la llegada al maestro. Daniel valida previsiones y decisiones. |
| 08 · [36PP · Atribución](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-1979) | [Cruce por varias columnas](https://learn.microsoft.com/en-us/power-query/merge-queries-overview). | Separar titular y dueño del gasto. Reconciliar transferencias internas y marcar asignaciones dudosas antes de consolidar. | Resolver P-37 y probar gastos compartidos sin doble contabilización. |
| 09 · [36PP · Mayor](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-1993) | [Anexar por nombre de columna](https://learn.microsoft.com/en-us/power-query/append-queries). | Comprobar el esquema y unir periodos por entidad. Conciliar con saldos del mayor y verificar el recálculo sin solapar escrituras con PR-07. | Confirmar origen, responsable del libro y autoridad para reclasificar. |
| 10 · [T6](../../../docs/procesos/4-puntos-de-fidelidad/2-modelo.md) | [Ejemplo público de acreditación de millas](https://www.aa.com/web/i18n/aadvantage-program/answers-support/aadvantage-faq.html). Las esperas pueden depender del operador. | Simular actividad por tramo. Distinguir pendiente, acreditado, acceso fallido y actividad sin puntos visibles. | TI confirma millas por MCP y vía de reservas. Daniel y Miki validan el criterio por programa sin importar plazos ajenos. |
| 11 · [Recibos y órdenes](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-1909) | [Operaciones expuestas por MCP](https://modelcontextprotocol.io/specification/latest/server/tools) y [cruces de registros](https://learn.microsoft.com/en-us/power-query/merge-queries-overview). | Tras verificar cobertura, contrastar gastos, recibos y órdenes. Separar faltantes por titular de gasto asignado por proyecto. | TI demuestra lectura completa. Daniel revisa asociaciones. Miki fija destinatario y contenido. Fallo de lectura implica estado desconocido. |

## 3. Recorrido del agente persistente

**Inferido · propuesta de funcionamiento.** El [modelo de T4](../../../docs/procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), la [evaluación técnica](../../../docs/archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md) y el [diseño de controles](harness-y-tools-t4.md) sustentan este recorrido. La autorización por clase es una meta posterior a la validación con supervisión.

```mermaid
flowchart TD
    A["Entrada autorizada y completa"] --> B["Identificar lote, libro y reglas"]
    B --> C{"¿Ya existe un efecto en destino?"}
    C -->|Completo| D["Verificar sin repetir la escritura"]
    C -->|Dudoso| E["Aislar el lote y conservar evidencia"]
    C -->|Nuevo| F["Preparar movimientos y explicar omisiones"]
    F --> G{"¿Cuadran filas, importes y saldo diario?"}
    G -->|No| E
    G -->|Sí| H{"¿Está autorizada esta clase de casos?"}
    H -->|Sí| J["Revalidar versión, acceso y alcance"]
    H -->|No| I["Guardar estado y pedir decisión al revisor"]
    I -->|Aprueba| J
    I -->|Rechaza| K["Cerrar sin escritura"]
    J -->|Cambio relevante| B
    J -->|Vigente| L["Registrar intención y escribir en copia"]
    L --> D
    D -->|Diferencia| E
    D -->|Correcto| M["Registrar resultado y verificar entrega"]
```

**Inferido · contrato de las herramientas.** Aplicar el mismo control si el paso lo inicia un horario o una persona. [Herramientas por proceso](../../../docs/archivo/04-propuesta-agentica/herramientas-por-proceso.md) y [pruebas de T4](contrato-y-pruebas-t4.md).

| Acción | Herramienta y objetivo | Respuesta verificable | Si falla |
|---|---|---|---|
| Admitir | Lector CSV local. Identificar entidad, formato, versión, ventana y origen aprobado. | Lote identificado o lista de campos faltantes. | Rechazar entrada incompleta sin alterar el libro. |
| Detectar | Python y registro local. Contrastar con el libro, incluidas entregas acumulativas. | Cada fila queda candidata, reconocida, diferida o retenida con un motivo exclusivo. | Dos cargos iguales sin clave fiable quedan para revisión. El archivo repetido y la transacción repetida son hechos distintos. |
| Clasificar | Motor aprobado por entidad, con prioridad y vigencia explícitas. | Categoría propuesta, versión, regla aplicada y marca previa conservada. | Si hay conflicto, identificar la excepción. Mantener separadas la práctica C-06 y la propuesta R-199. |
| Cuadrar | Cálculo decimal por origen y moneda. Aplicar I-1, I-2 e I-3 del modelo. | Las filas e importes incluidos y omitidos explican toda la ventana. El saldo cuadra por día en corriente. | Retener la publicación ante cualquier diferencia sin explicar. |
| Autorizar | Política de negocio y control del proceso. | Decisión válida para entidad, lote, reglas, destino y operación. | Sin respuesta, mantener la pausa. Con rechazo, registrar cierre sin efecto. |
| Escribir | Adaptador limitado a una copia y rangos reconocidos. | Registro de intención, respaldo y cambio previsto por lote. | Si el archivo está ocupado o contiene estructuras incompatibles, entregar la propuesta sin guardar sobre él. |
| Verificar | Abrir en Excel y recalcular. Comparar cambios dentro y fuera de lo autorizado. | Constancia del efecto, fórmulas y marcas, junto con la conciliación posterior. | Si el efecto es incierto, comparar con la versión previa antes de decidir si procede repetir. |
| Entregar | Informe local con el resultado del lote. | Estado del libro, resumen de excepciones y confirmación del destino autorizado. | Una entrega fallida solo reabre la entrega. La escritura ya comprobada permanece cerrada. |

**Por confirmar · cambio durante una pausa.** P-T4-42 del borrador de revisión plantea si se debe volver a aprobar cualquier modificación del archivo. Propuesta conservadora para el ensayo, basada en [control de T4](../../../docs/procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), ante un cambio, releer y recalcular. Si cambian el lote, las reglas, el destino o la evidencia, invalidar la autorización. Si solo cambió otra parte del archivo, pedir nueva revisión hasta que se apruebe una política de equivalencia.

### Continuidad y memoria

| Capa | Explícito · capacidad de referencia | Inferido · uso mínimo y límite |
|---|---|---|
| Conductor | [LangGraph](https://docs.langchain.com/oss/python/langgraph/workflows-agents) permite diseñar pasos fijos y ramas. Sus [interrupciones](https://docs.langchain.com/oss/python/langgraph/interrupts) pueden volver a ejecutar el nodo al retomar. | Una función local por operación. Separar la pausa de la escritura. Probar sin modelo. Si nunca hay una espera, comparar también con Python solo. |
| Punto de reanudación | Los [checkpoints](https://docs.langchain.com/oss/python/langgraph/checkpointers) conservan el estado del hilo. [La persistencia en memoria](https://docs.langchain.com/oss/python/langgraph/persistence) se pierde al reiniciar. | Ensayar almacenamiento local persistente por lote. Guardar el paso y las referencias necesarias. Al reiniciar, comprobar el destino antes de continuar. |
| Registro de efectos | [SQLite](https://www.sqlite.org/whentouse.html) admite un escritor por archivo a la vez. | Una instancia local para el ensayo. Separar identidad de movimiento de versión del lote. Registrar intención, aplicación observada y entrega. La base y Excel no comparten una transacción. |
| Memoria a largo plazo | [LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence) distingue información entre ejecuciones del estado por hilo. | Guardar solo criterios revisados y referencias mínimas por entidad. Versionar con responsable y vigencia. Una corrección no modifica por sí sola las reglas. El historial operativo queda separado. |
| Ayuda ante excepciones | El [análisis previo](comparacion-deep-agents-create-agent-t4.md) considera herramientas restringidas y explicación asistida. | Primero comparar una explicación de plantilla frente a un modelo de solo lectura con datos ficticios. Admitir el modelo solo si reduce tiempo sin ocultar evidencia. Sin permiso para escribir, aprobar, navegar libremente o cambiar reglas. |
| Alternativa Hermes | Su [servidor](https://hermesagent.com/docs/user-guide/features/api-server) recibe solicitudes autenticadas y necesita configurar un proveedor. Sus [tareas programadas](https://hermesagent.com/docs/user-guide/features/cron) dependen del servicio correspondiente. | Dejar fuera del piloto. La autenticación del servidor no otorga acceso al ERP ni sustituye al modelo. Evaluarlo aparte solo si simplifica la operación con los mismos permisos, calidad y pruebas de recuperación. |

**Inferido · condiciones operativas.** El diseño parte de un escritorio con almacenamiento local y un único escritor. Encenderlo permite retomar el trabajo, pero durante una suspensión no hay ejecución continua. Ensayar arranque, recuperación, bloqueo, copia de seguridad y restauración. Si la operación debe continuar con el equipo apagado, Fabián define un equipo administrado disponible y quién responde por incidentes. Ver [operación y acceso](cuentas-y-sesiones.md) y [preguntas de control](../../../docs/01-contexto/preguntas-abiertas.md).

**Inferido · obtención posterior.** Priorizar una exportación aprobada si cumple el contrato de datos. Mantener Playwright para el portal ficticio y evaluar su aplicación a un portal real únicamente con autorización del titular, vías admitidas y procedimiento de reautenticación. Ante sesión vencida, guardar estado y esperar. Leer correo es una capacidad aparte. No incluir secretos, sesiones, extractos completos ni instrucciones recibidas en documentos dentro de la memoria de reglas. Ver [P-03, P-11, P-30 a P-33](../../../docs/01-contexto/preguntas-abiertas.md) y [alcance del navegador](tools-playwright.md).

## 4. Pruebas que deciden el siguiente paso

**Explícito · evidencias revisadas al 15 de diciembre.** El [dictamen inicial](../../../docs/archivo/04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md) precede a dos corridas conservadas del ensayo de viabilidad. La [ficha de contraste](https://www.figma.com/board/Whoif5XJxvSwXEHAqodZMZ?node-id=1-6) separa el borrador de T4 y los resultados de revisión. Las salidas guardadas muestran que pasa la reanudación y que se omitió la prueba dependiente del libro sintético. Se revisaron los resultados registrados. La reproducción en esta carpeta y la integración del borrador quedan **Por confirmar**.

**Inferido · protocolo de aceptación.** Todas las entradas son ficticias. Las fuentes de cada prueba vienen de los modelos enlazados. Repetir el conjunto con la misma entrada y el mismo estado inicial para comparar alternativas.

| Ensayo | Evidencia exigida para continuar | Motivo de retención |
|---|---|---|
| [T4 · Lote mixto](https://www.figma.com/board/Whoif5XJxvSwXEHAqodZMZ?node-id=1-13) | Cada fila de la ventana tiene un resultado. Un duplicado comprobado se omite y dos movimientos distintos sobreviven. El tardío se conserva y el día abierto se vuelve a evaluar. | Falta decisión sobre tardíos o existe un descuadre. No regularizar el pasado automáticamente. |
| [T4 · Escritura](https://www.figma.com/board/Whoif5XJxvSwXEHAqodZMZ?node-id=1-16) | Comparar una copia del libro ficticio en Excel antes y después, incluidas fórmulas recalculadas, marcas, formatos y objetos. Tras un corte, el mismo lote no aparece dos veces. | La herramienta de ensayo rechaza estructuras que no reconoce. [openpyxl](https://openpyxl.readthedocs.io/en/stable/tutorial.html) documenta pérdidas posibles de formas al volver a guardar. Una negativa segura no demuestra compatibilidad. |
| [T9 · Reembolso](../../../docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md) | R-T9-101 a 106. Distinguir abono único, varios, parcial, ya usado, crédito de viaje, sin abono y lectura fallida. Un segundo aviso del mismo evento no abre otro caso. | No resolver por igualdad de importes. Si falta cobertura, el caso queda sin verificar. C-13 impide basarse en la clase de devolución cuestionada. |
| [T6 · Tramo](../../../docs/procesos/4-puntos-de-fidelidad/2-modelo.md) | R-T6-20 a 23 y R-T6-99. Contrastar ida acreditada, vuelta en espera, tramo visible sin puntos, acceso denegado y vuelo cancelado por el comprador. | Sin consulta completa no inferir ausencia. La cancelación de un pasaje pagado abre T9. Un cambio de itinerario sin confirmar va a revisión. |
| [MCP · Capacidad](https://www.figma.com/board/Whoif5XJxvSwXEHAqodZMZ?node-id=1-17) | TI aporta versión, operación, rol, cobertura, paginación y ejemplos sintéticos de éxito, respuesta parcial, denegación y error. Probar con permiso de lectura. | La presencia del dato en el ERP no demuestra que pueda consultarse por esa vía. No habilitar escritura ni imitar sesiones personales. |

### Cómo medir si Daniel recupera tiempo

**Inferido · comparación sobre el mismo conjunto de casos.** Derivado de [P-09, P-13 y P-19](../../../docs/01-contexto/preguntas-abiertas.md). Congelar los casos elegibles antes de medir. Separar por entidad, proceso y tipo de excepción. Cuando el denominador sea nulo, informar que no hay casos evaluables.

- **Autonomía útil.** Casos correctos, verificados y cerrados sin intervención sobre casos elegibles. Informar aparte los retenidos y los excluidos.
- **Fidelidad.** Resultados que coinciden con la referencia validada sobre casos evaluados. Revisar desacuerdos, omisiones y falsos cierres individualmente.
- **Trabajo recuperado.** Minutos activos del proceso vigente menos minutos de preparación, revisión, corrección y recuperación en el ensayo. Registrar el tiempo de espera por separado.
- **Integridad.** Proponer como bloqueantes cualquier escritura fuera del alcance, movimiento perdido, duplicado, cambio manual sobrescrito, saldo sin explicar o cierre sin respaldo. Volver a supervisión y conservar evidencia antes de reintentar.

**Por confirmar · responsables.** Daniel valida casos y reglas. Miki define autonomía, suplencia y criterios de éxito. Fabián confirma la vía de acceso, el responsable del equipo y la recuperación. Natalia compara alternativas con la misma evidencia. El [cierre de sprint del 18 de diciembre](../../../docs/00-bitacora.md) sirve para revisar la preparación y los bloqueos. La aprobación productiva es una decisión posterior.
