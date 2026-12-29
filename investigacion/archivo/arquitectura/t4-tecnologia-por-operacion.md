---
tipo: investigacion
tema: arquitectura
tarea: T4
estado: borrador
vigencia: respaldo
---

# Decisión técnica propuesta para investigar T4

> **Vigencia (2026-12-23).** Respaldo. Recomienda financiar primero T4, que está en pausa desde el 2026-12-21. El [orden de trabajo](../../../docs/00-inicio.md) cambió el 2026-12-22.

**Inferido · recomendación.** Financiar primero la reproducción del flujo de la LLC en un lote ficticio con una salida de referencia revisada por Daniel. Esto distingue cuánto trabajo consiste en reutilizar el motor, cuánto en adaptarlo y cuánto en añadir persistencia y controles alrededor. **Por confirmar.** La carpeta contiene las guías; el motor, la configuración y el libro representativo se mencionan en ellas. [Inventario de la entrega](../referencias/lectura-finanzas-daniel.md) · S04 L60–76, L113–118.

## Qué tecnología asignar, cuándo y por qué

| Operación | Selección propuesta | Criterio para adoptarla |
|---|---|---|
| Leer y normalizar entradas | Inferido · Python para un lector de CSV por esquema, con identificación de entidad, hoja y versión. En la primera prueba se entregan archivos ficticios localmente. | Cada fila de origen conserva referencia y disposición verificable. Un esquema desconocido detiene el lote. S04 L74–80, L113–131. |
| Categorizar | Inferido · evaluar primero el motor Python y la configuración versionada de la LLC. Encapsularlos como una herramienta que devuelva fila, versión de regla, resultado y motivo de revisión. | Reproducir la salida de referencia. Si el motor resulta inaccesible, trabajar solo con reglas sintéticas rotuladas hasta disponer de reglas aprobadas. S04 L64–68, L84–87. |
| Preparar Excel | Inferido · ensayar sobre una copia el escritor de Excel que Daniel referencia. El método descrito modifica de forma localizada partes del archivo. Validar resultados con el editor o motor de cálculo aprobado y con un verificador independiente. | Coinciden valores, presentación con significado, fórmulas y partes protegidas. La bandera que solicita un recálculo al abrir no prueba el resultado calculado; la biblioteca openpyxl tampoco evalúa fórmulas. S04 L74–76, L161–174 · [Documentación de fórmulas](https://openpyxl.readthedocs.io/en/stable/simple_formulae.html). |
| Supervisar y reanudar | Inferido · añadir LangGraph cuando el tratamiento por lote sea reproducible. Guardar un punto de recuperación por ejecución. El harness comprueba identidad, alcance de la herramienta, versión, validación y decisión antes de publicar. | Simular una caída durante la revisión y otra tras guardar una copia. Se reanuda el mismo lote y se comprueba el efecto previo antes de escribir. El registro duradero de efectos y aprobaciones es independiente del punto de recuperación. [Persistencia](https://docs.langchain.com/oss/python/langgraph/persistence) · [Interrupciones](https://docs.langchain.com/oss/python/langgraph/interrupts) · [Contrato de T4](contrato-y-pruebas-t4.md). |
| Explicar excepciones y conservar memoria | Inferido · un agente con herramientas de consulta limitadas puede redactar la justificación del pendiente. La memoria entre lotes retiene criterios aprobados con entidad, versión y procedencia. La publicación de una nueva regla requiere validación propia. | El mismo dato con la misma regla produce la misma clasificación aunque cambie la explicación. Una corrección de Daniel se mantiene local al caso hasta su aprobación como política. S04 L64–87, L184–195 · [Diseño de herramientas](harness-y-tools-t4.md). |
| Iniciar y entregar | Inferido · añadir n8n cuando esté confirmado el evento de llegada o el horario. Enviar el identificador de un lote; recuperar el estado y entregar al destino autorizado un informe depurado con referencia de la copia, pendientes y comprobaciones. | Repetir el aviso no duplica filas, copias ni entregas. Conservar acuse separado del guardado del libro. Por confirmar · canal de Daniel, administrador, permisos y modo de entrega cuando esté ausente. S04 L113–118 · [Activación programada de n8n](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/). |
| Obtener movimientos desde una plataforma | Por confirmar · pedir a Fabián una muestra ficticia del esquema que permitiría leer el ERP. Comparar campos, estado contabilizado, identificadores y cobertura con el extracto. Playwright queda para un portal aprobado si la exportación resulta indispensable. | Resultado de equivalencia documentado y administrador identificado. El adaptador de navegador custodia su sesión por separado, con pausa ante renovación o segundo factor. [Levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md) · [Autenticación de Playwright](https://playwright.dev/python/docs/auth). |
| Consultar documentos y observar la operación | Inferido · posponer Pinecone hasta que exista una pregunta documental que una búsqueda simple sobre criterios vigentes no resuelva. Para el ensayo basta un registro estructurado de etapas, tiempos, incidencias y efectos. Evaluar Grafana si operación necesita alertas o seguimiento continuo. | La recuperación deberá excluir material histórico superado y aislar entidades. Para observabilidad, acordar quién atiende cada alerta y qué metadatos se pueden mostrar. S04 L64–76, L409–421 · [Viabilidad técnica previa](viabilidad-tecnica-t4.md). |

## Primer ensayo y condiciones de aceptación

**Inferido · alcance.** Usar una entidad ficticia, extractos sintéticos, una copia de libro con la estructura acordada y una segunda copia con el resultado esperado. Registrar aparte las decisiones que Daniel debe tomar. [Reconstrucción de T4](../modelos/t4-lectura-operativa.md) · [Contrato de pruebas](contrato-y-pruebas-t4.md).

| Caso ficticio | Resultado observable para aceptar el piloto | Fundamento |
|---|---|---|
| Cargo ya incorporado y dos cargos legítimos similares el mismo día | El ya incorporado no reaparece. Los dos legítimos se conservan o pasan a revisión si faltan datos para distinguirlos. Ninguna fila desaparece sin explicación. | Inferido · S04 L78–80; S02 L34–41. |
| Movimiento tardío o pendiente que aparece contabilizado después | El informe de conciliación indica su disposición. Una excepción a la política temporal queda para revisión hasta que Daniel confirme su tratamiento. | Inferido · S04 L78–80. |
| Comercio con antecedente marcado y una asignación manual existente | La decisión previa permanece intacta. El caso nuevo muestra la regla que exige consultar o permite seguir. | Inferido · S04 L82–87, L155. |
| Libro cambiado después de preparar el lote | La aprobación queda vinculada a la versión examinada. Un cambio posterior detiene la publicación y genera una nueva comparación. | Inferido · S04 L32–36, L113–118; S01 L102–106. |
| Revisión pendiente y libro con fórmulas dependientes | El revisor puede ver si el caso afecta al total provisional. La aceptación comprueba resultados calculados y estructura con el entorno autorizado. | Inferido · S02 L135, L192–200; S04 L74–76, L161–174. |
| Interrupción entre copia, publicación y entrega | Al reanudar se reconcilia cada efecto pendiente. El mismo lote deja una única salida efectiva y se distingue una entrega pendiente de una entrega confirmada. | Inferido · S04 L113–118 · [Contrato de pruebas](contrato-y-pruebas-t4.md). |

**Inferido · secuencia para decidir.** Primero validar el resultado esperado con Daniel. Después comparar el motor existente con esa referencia. Si coincide y se preserva el libro, integrar control de ejecución y revisión. Activar la programación y la entrega automática solo cuando estén acordados destino, permisos y política de excepciones. S04 L60–87, L113–118 · [Metodología](../../../docs/00-metodologia.md).

| Interlocutor | Evidencia mínima pendiente | Decisión que habilita |
|---|---|---|
| Daniel | Por confirmar · versión del motor y de la configuración que se puedan revisar por el canal autorizado, mapa vigente del libro, muestra ficticia de tarjeta y cuenta corriente con copia inicial y resultado revisado, un caso tardío y uno ambiguo. S04 L32–38, L64–87, L113–118. | Reutilizar, adaptar o especificar la parte que falte. Acordar la salida aceptable y distinguir «requiere revisión» de «puede publicarse». |
| Fabián | Por confirmar · fuente de lectura autorizada, equivalencia de sus campos, entorno de ejecución y cálculo, control de edición simultánea, responsable y destino del informe. [Levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md). | Elegir adaptador de entrada, tecnología de escritura y frontera operativa entre ERP, agente y Excel. |
| Daniel y responsable de autorización | Por confirmar · criterio de aceptación del lote, quién resuelve excepciones y cuándo se admite cierre automático. S04 L84–87, L184–195 · [Metodología](../../../docs/00-metodologia.md). | Pasar de ejecución supervisada a autonomía acotada por entidad y tipo de operación. |
