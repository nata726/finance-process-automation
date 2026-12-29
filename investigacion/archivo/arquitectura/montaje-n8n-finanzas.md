---
tipo: investigacion
estado: propuesta
fecha: 2026-12-17
tema: automatizacion
vigencia: respaldo
---
# Finanzas en n8n · Guía de montaje por proceso

> **Vigencia (2026-12-23).** Respaldo. Dice que T6 es la prioridad; el [orden de trabajo](../../../docs/00-inicio.md) cambió el 2026-12-22 y los puntos son el proceso 4. También da al agente la escritura en el Excel: eso está sin decidir (contradicción 11 de la [alineación por proceso](../../../docs/04-automatizacion/alineacion-por-proceso.md)). Para el proceso 4 vale la [investigación del 23](../../automatizacion-por-proceso/proceso-4.md).

**Explícito · Natalia, 17 dic.** Hay una instancia de n8n y T6 es la prioridad. Se usarán datos de prueba. El diseño de referencia es la entrega del 17 dic., láminas «Flujo principal», «Millas y puntos», «Archivos y ERP» y «Requisitos por proceso». El agente será responsable de registrar y verificar los movimientos en Excel. El Project Manager valida las reglas, resuelve excepciones y aprueba la versión que se puede trasladar al libro principal.

**Bitácora · 17 dic. 2026.** Por indicación de Natalia se usa el rol Project Manager y se asigna al agente la escritura en Excel. La sección 2 integra el diagrama de las cinco rutas y los controles de escritura del agente. Se incorpora la recomendación de Fabián, comunicada por Natalia, de guardar los datos extraídos en SQLite. El piloto se limita a una copia de prueba. La publicación en el libro principal sigue pendiente de autorización y pruebas.

**Inferido · Propuesta de montaje.** Mantengo las cinco ramas del dibujo. Cada sección indica su fuente y etiqueta. El montaje, los nombres, los contratos y las pruebas son propuestas. Las capacidades instaladas y los permisos siguen por confirmar.

## 1. Primera ejecución en la instancia

**Inferido · [Flujo manual de prueba](n8n-prueba-t6.json) y [manual de importación](https://docs.n8n.io/workflows/export-import/).**

1. Abre un flujo nuevo en el proyecto de pruebas. En el menú de tres puntos elige **Import JSON** o **Import from File**, según la versión. Selecciona el JSON enlazado. Déjalo sin publicar. Requiere nodos Code de JavaScript y Switch 3.2 compatibles.
2. Pulsa **Execute Workflow**. En «Identificar lote» comprueba que las seis entradas tienen la misma ejecución. En «Repartir por ruta» revisa la salida 0. Deben llegar todas a «T6 · Simular decisión».
3. Abre **Comprobar T6 → Output → JSON**. Espera prueba = correcta, entradas = 6, casos_unicos = 5 y escrituras = 0. Si cambia algún caso, el nodo produce un error para revisar la salida anterior.
4. En «Datos de prueba» cambia únicamente el valor de ruta por extractos, cancelaciones, erp, archivos u otro texto. Ejecuta por separado. Las salidas 1 a 4 devuelven solo_enrutamiento. La salida 5 devuelve ruta_desconocida. Restablece millas al terminar.
5. Duplica el flujo para construir la integración. Conserva el original como prueba de referencia. Sustituye la simulación y su comprobación fija antes de conectar datos externos.

| Caso de prueba | Resultado esperado | Interpretación |
|---|---|---|
| Alba | propuesto | Hay evidencia positiva. Falta confirmación de negocio. |
| Brisa | pendiente_de_acceso | La consulta está bloqueada. No inferir ausencia de millas. |
| Cielo | pendiente_de_acreditacion | Consulta completa sin coincidencia y sin plazo aprobado. |
| Delta | derivar_t9 | El comprador canceló. Se simula la derivación, sin crear el caso. |
| Eco | en_revision | Cobertura parcial. No publicar una conclusión. |
| Alba repetida | repetido_en_lote | No volver a contar el mismo caso dentro de este ensayo. |

**Explícito · [JSON de prueba](n8n-prueba-t6.json).** Solo se simulan las decisiones anteriores. La clave simplificada y la memoria del lote se pierden al terminar. El flujo no accede a servicios externos, no persiste casos, no modifica libros y no envía avisos. Los datos de la ejecución pueden quedar en el historial de la instancia.

## 2. Construcción del flujo principal

**Inferido · Lámina principal y documentación de [Switch](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.switch/), [subflujos](https://docs.n8n.io/flow-logic/subworkflows/), [Data Table](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.datatable/) y [horarios](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/).**

### Arquitectura propuesta · De la extracción al registro en Excel

**Explícito · Diagrama aportado por Natalia, 17 dic. 2026.** El Switch de n8n distribuye cada entrada entre cinco rutas. T6 es la primera prueba. Las rutas comparten un formato JSON, un registro en SQLite y las reglas del Project Manager. El agente de Excel concentra la escritura y verifica la copia antes de solicitar aprobación.

```mermaid
flowchart TD
  A["n8n · Disparador manual, horario, archivo o correo autorizado"] --> B["Identificar el evento y registrar la ejecución"]
  B --> C{"Switch · Selección de ruta"}
  C --> F["T6 · Millas y puntos"]
  C --> G["T4 · Extractos bancarios"]
  C --> H["T9 · Cancelaciones"]
  C --> I["ERP · API o MCP"]
  C --> J["Archivos financieros"]
  F --> T["LangGraph + Playwright"]
  G --> Y["Procesamiento en Python"]
  H --> Y
  I --> Y
  J --> Y
  T --> Z["Normalizar a JSON"]
  Y --> Z
  Z --> DB[("SQLite · Finanzas")]
  DB --> R["Aplicar las reglas del Project Manager"]
  R --> L{"¿La evidencia es suficiente y válida?"}
  L -->|No| M["Registrar excepción y avisar por Slack"]
  L -->|Sí| W["Agente de registro en Excel · Reservar la clave y consultar la copia"]
  W --> X{"¿Qué encontró?"}
  X -->|Nuevo| N["Insertar una fila"]
  X -->|Idéntico| D["Conservar la fila"]
  X -->|Cambio permitido| U["Actualizar la misma fila"]
  X -->|Conflicto o duda| K["Pausar y solicitar revisión"]
  N --> O{"¿La relectura confirma una sola fila y los valores previstos?"}
  D --> O
  U --> O
  O -->|No| K
  O -->|Sí| P["Confirmar versión y resultado en SQLite"]
  P --> S["Notificar por Slack"]
  S --> Q["Aprobación del Project Manager sobre la copia verificada"]
  classDef central fill:#15334e,color:#ffffff,stroke:#15334e
  classDef datos fill:#dcf4ea,color:#006b5d,stroke:#72bca3
  classDef alerta fill:#fff1d3,color:#854200,stroke:#dda447
  classDef navegador fill:#f0ebff,color:#5c43aa,stroke:#bcafe4
  class A,W,Q central
  class DB,N,D,U,P datos
  class L,M,K alerta
  class T navegador
```

**Inferido · Controles del flujo.** Una ruta desconocida se aparta antes del procesamiento. Si el evento ya tiene un resultado verificado, se devuelve ese resultado. Si quedó a medias, se reanuda desde el último paso confirmado. Ante una escritura incierta se relee la copia antes de repetirla. La aprobación queda vinculada a la versión comprobada. El traslado al libro principal es una fase posterior que requiere permisos y los mismos controles de escritura.

**Por confirmar · Conexiones.** El correo, los accesos a portales, el ERP, el libro compartido y Slack requieren habilitación independiente. El diagrama representa el diseño objetivo. El JSON de la sección 1 solo ensaya la distribución y las decisiones de T6 con datos de prueba.

### Configuración de los nodos

| Orden | Nodo o flujo | Configuración y salida |
|---|---|---|
| A | Manual Trigger para ensayo. Después Schedule Trigger, Gmail Trigger o Google Drive Trigger según proveedor | Cada evento inicia una ejecución independiente. Acordar zona horaria y frecuencia antes de publicar. Empezar por una sola fuente por proceso. |
| B | Edit Fields | Crear un elemento por evento. Guardar ruta, proceso, entidad, origen, referencia de entrada, versión, periodo y modo. El correo o documento nunca decide por sí mismo qué herramienta ejecutar. |
| C | Registro del servicio en SQLite | Distinguir ejecución de n8n, evento estable y caso de negocio. Usar entidad + origen + identificador + versión para detectar reenvíos. Si una ejecución quedó a medias, consultar el último paso confirmado. |
| D | Switch | Mantener el orden del ensayo. Asignar una sola salida por elemento y una salida residual. Un archivo no reconocido queda apartado. |
| E | Execute Sub-workflow | Una llamada por lote al subflujo de la rama. Cada hijo empieza con Execute Sub-workflow Trigger, declara sus entradas y devuelve un resultado incluso si no hubo novedades. Esperar su salida para validar. |
| F | Subflujo común de resultados | Cada rama activa normaliza su salida a JSON, guarda los datos permitidos en SQLite y aplica las reglas del Project Manager. Evitar una espera por todas las salidas del Switch, porque en una ejecución normal solo corre una. |
| G | Error Trigger en flujo independiente | Seleccionarlo en los ajustes de los flujos publicados. Guardar referencia, nodo fallido y motivo depurado. Un pendiente de negocio viaja por la salida normal. |

**Inferido · Control de repetición.** Para pruebas secuenciales basta un registro de eventos. Antes de admitir concurrencia, reservar de forma atómica una clave única en el servicio y serializar escrituras por libro. Buscar y después insertar desde dos ejecuciones simultáneas puede duplicar filas. El estado de negocio y las decisiones deben conservarse fuera del historial de n8n.

## 3. Qué hace cada rama

**Explícito · [Catálogo](../../../laboratorio/finanzas/catalogo.json), [paquete financiero](../../../laboratorio/finanzas/README.md) y [orden de ejecución](../../../laboratorio/finanzas/finanzas.py).** Hay lógica de prueba para T4, T9 y T6. El paquete usa la copia de T4 al día y evalúa T9 antes de T6. Pedir T6 no garantiza que las entradas estén listas. El [servicio del laboratorio](../../../laboratorio/finanzas/conductores/servidor.py) incluye una lectura de saldo de prueba. El [evaluador de millas](../../../laboratorio/finanzas/procesos/t6.py) recibe evidencia por cargo. Un saldo total no acredita un vuelo concreto.

### Millas · T6 primero

**Inferido · Lámina de millas y [modelo T6](../../../docs/procesos/4-puntos-de-fidelidad/2-modelo.md).**

1. Iniciar con cargos de prueba ya categorizados, reservas, programas y cancelaciones conocidas. Para conectar el paquete, preparar una copia T4 al día. En operación, validar esa versión y el resultado de T9. Si falla la consulta de cancelaciones, conservar el caso pendiente.
2. Vincular cargo y reserva. Si hay varias reservas o falta el viajero, revisar. Separar hoteles, vuelos futuros y cancelaciones. Si canceló el comprador, derivar a T9 una sola vez. Si canceló la aerolínea, revisar.
3. Identificar el programa y la referencia autorizada de prueba. Usar evidencias preparadas hasta habilitar cada portal. Tratar Expedia, LifeMiles y AAdvantage como accesos independientes. El correo de registro no abre el buzón al flujo.
4. Desde HTTP Request solicitar el trabajo al servicio alojado. En el diseño, LangGraph conserva el paso y Playwright consulta el portal permitido. Para un reto de acceso, guardar pendiente, liberar navegador y solicitar intervención al titular en la interfaz autorizada. Slack solo avisa.
5. Exigir actividad detallada, fecha de consulta, periodo cubierto y coincidencia verificable. Proponer cruce por billete y tramo. Si solo hay fecha y ruta, revisar ambigüedad. El código actual trabaja por cargo. Validar el desglose por tramo antes de ampliarlo.
6. Si aparecen puntos, proponer confirmación. Si el vuelo figura sin detalle, revisar. Sin plazo aprobado, mantener pendiente la ausencia de movimiento. No reclamar, canjear ni marcar como confirmado por el mero éxito de la navegación.

**Por confirmar · Project Manager, Miki y Tecnología.** Margen por programa, evidencia aceptada, responsables, permisos, campos disponibles por MCP y posibilidad de consulta alojada. Una cuenta de prueba vacía solo permite comprobar acceso y ausencia de historial visible.

### Extractos · T4

**Inferido · [Modelo T4](../../../docs/procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md).** Carpeta de prueba → descargar archivo → identificar entidad, tarjeta o cuenta corriente → validar columnas y fechas → aplicar reglas del paquete → verificar copia. Si se habilita el buzón de prueba, el adjunto llega a la misma entrada y se identifica por contenido para no duplicarlo. Separar día abierto, filas sin contabilizar, posibles repetidos y movimientos tardíos. Registrar estos últimos para validar la política de corte. Mantener fórmulas, colores y asignaciones manuales. Si el paquete ya generó la copia, n8n registra su referencia y verifica el resultado sin volver a insertar los movimientos. Probar una segunda pasada sin cambios. Las reglas definitivas y el libro representativo siguen por validar.

### Cancelaciones · T9

**Inferido · [Modelo T9](../../../docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md).** Aviso de prueba o derivación de T6 → distinguir reserva, cambio y cancelación → identificar caso por entidad, reserva y tramo → adjuntar evidencia sin duplicar → buscar abono en movimientos actualizados. Si llega primero el aviso, conservarlo y volver a buscar después de T4. Un abono solo puede aplicarse a un caso. Importes parciales, créditos de viaje y coincidencias múltiples van a revisión. Una coincidencia válida queda propuesta para cierre. Plazo, tolerancia y cierre automático pendientes.

### ERP y archivos · Otros procesos

**Inferido · Láminas de archivos y requisitos, [catálogo](../../../laboratorio/finanzas/catalogo.json) y [mapa](../../../docs/02-entendimiento/mapa-de-procesos.md).** El ERP también puede alimentar T4, T6 y T9. Reutilizar la lectura por API o MCP cuando Tecnología la habilite. Sin esa conexión, probar con exportaciones identificadas por fecha. Un segundo Switch dentro de Archivos selecciona la tarea y entidad.

| Proceso | Entrada y operación propuesta | Salida y condición pendiente |
|---|---|---|
| PR-02 · Recibos y órdenes | Consultar gastos, recibos y órdenes. Cruzar cargos por referencia, fecha, tarjeta e importe. | Faltantes y ambigüedades para Miki. Fabián confirma cobertura y campos. |
| PR-04 · Caja semanal | Con el libro actualizado, separar cobros y pagos reales de previsiones. Contrastar con banco y nómina. | Borrador semanal. El Project Manager debe validar la rutina y las fuentes. |
| PR-06 · Droneview | Recibir extracto mensual y aplicar reglas propias de conversión y comisiones. | Copia por entidad y diferencias. Alcance pendiente de Miki. |
| PR-07 · Gastos de 36PP | Identificar gastos y proponer compañía. Detectar registros que podrían aparecer dos veces. | Asignaciones y dudas. El Project Manager y Miki aclaran la doble anotación. |
| PR-08 · Mayor de 36PP | Importar exportación mensual y comparar débitos y créditos con la carga. | Cuadre o diferencias. Confirmar alcance y formato. |
| PR-05 · Seguros | Leer póliza y anexos. Vincular fecha y cobertura a su página. | Aviso de vencimiento, sin renovación. Miki define documentos permitidos. |
| PR-03 · Comparación con TI | Igualar periodo y conjunto de filas antes de comparar. | Diferencias. Fabián confirma si todavía se usa antes de construirlo. |
| PR-09 · Ventas | Mantener separado el flujo existente. | Verificar continuidad con suplente. No duplicar la ejecución. |

## 4. Cómo conectar el agente y el Excel

**Inferido · Diseño de la lámina principal, [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/), [Wait](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) y [errores](https://docs.n8n.io/flow-logic/error-handling/).** Las rutas HTTP siguientes son un contrato propuesto. Falta implementarlo o adaptarlo al servicio que habilite Tecnología. El ensayo manual no lo necesita.

### De n8n a la consulta

1. **HTTP Request** envía `POST /trabajos` con una clave de trabajo estable, proceso, modo de prueba, referencia al lote y periodo. El servidor comprueba alcance, ruta permitida y versión. Ante un reenvío idéntico devuelve el mismo identificador. Un nuevo corte de consulta recibe otra versión del trabajo y mantiene el identificador del caso.
2. **Wait → HTTP Request** consulta `GET /trabajos/{id}`. Si sigue en curso, esperar hasta el límite acordado. Agotado el tiempo, registrar el estado desconocido y reconciliar por clave antes de repetir. Ante una respuesta de acceso denegado o una verificación adicional, detener la consulta. Solo una reanudación autorizada puede continuarla.
3. **Switch por estado técnico** separa completo, parcial, bloqueado y error. Solo el primero pasa a evaluar la evidencia de negocio. El servicio mantiene las sesiones aisladas y los puntos de reanudación del agente. El registro financiero conserva las decisiones y la versión de las reglas. n8n enlaza ambas referencias con su ejecución.
4. **Salida común** por caso. Ejemplo de prueba para un cargo con actividad visible. En T4 la evidencia identifica la fila del extracto y en T9 identifica la cancelación y el abono. Transferir referencias internas y campos autorizados. Excluir claves, cookies, códigos de verificación y contenido completo de páginas o mensajes.

```json
{
  "modo": "prueba",
  "proceso": "t6",
  "entidad": "demo",
  "caso": "alba",
  "version": "v1",
  "trabajo": "consulta-alba-v1",
  "estado_tecnico": "completo",
  "estado_negocio": "propuesto",
  "evidencia_ref": "actividad-alba",
  "periodo": "corte-de-prueba",
  "cobertura": "completa",
  "regla": "cruce-de-actividad-v1",
  "accion": "revisar_propuesta"
}
```

### De la validación al libro principal

**Inferido · [Microsoft Excel 365](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.microsoftexcel/) y lámina principal.** Propongo una tabla de resultados en un Excel de prueba accesible desde la instancia. Confirmar proveedor, ubicación y permisos. Un archivo en el escritorio del Project Manager no sirve como destino desatendido.

| Paso | Qué configurar | Cuándo se detiene |
|---|---|---|
| Validar | IF comprueba entidad, periodo, versión vigente, evidencia, cobertura y estado permitido para la hoja de prueba. | Ante dudas registrar el motivo, responsable y próxima revisión. Los casos incompletos no pasan a resultados. |
| Escribir | Buscar la clave de entidad, proceso y caso. Si es nueva y no hay dudas, añadir. Si ya coincide, omitir. Si cambió, conservar historial y actualizar solo las columnas permitidas mediante una operación compatible o API aprobada. | Si hay dos filas para la clave, una edición humana o una versión más reciente, apartar el caso. |
| Releer | Comparar clave, versión y valores con lo previsto. Comprobar recuento, totales por moneda cuando aplique y conservación de fórmulas y marcas. | Si se interrumpe la escritura, releer antes de repetir. Ante discrepancias, detener la publicación. |
| Avisar | Registrar el resultado y enviar a Slack solo un resumen y enlace restringido, cuando esté autorizado. | Si falla el aviso, reintentar únicamente el aviso. |
| Aprobar | El Project Manager o su suplente autoriza una versión concreta. En una fase posterior, el agente podrá registrarla en el libro principal, verificarla y guardar la referencia de aprobación. | Si falta aprobación, caduca o cambia el lote, queda pendiente. El Project Manager valida las reglas y excepciones que le correspondan. |

### Agente de registro en Excel · Un único responsable de escritura

**Inferido · Diseño propuesto.** Todas las ramas pasan por el mismo agente de registro. n8n envía una referencia de lote y el destino autorizado. El agente llama a una función de escritura con reglas deterministas. Ninguna rama añade filas directamente. En T4 se reutiliza la escritura del paquete para evitar que n8n vuelva a registrar el mismo lote.

1. **Identificar el movimiento.** Separar la clave de la fila de la versión del contenido y del identificador de ejecución. Conservar el identificador de negocio en una columna protegida de la tabla. El número de fila cambia al ordenar. Si dos fuentes describen la misma operación, vincular ambas evidencias al mismo caso antes de escribir. Si la correspondencia es dudosa, apartarla.
2. **Reservar la escritura.** En SQLite conservar los datos normalizados permitidos, las referencias de evidencia y una clave única por libro, tabla y movimiento. Guardar por separado el historial de versiones, intentos y verificaciones. Admitir un solo escritor por libro. Si está ocupado, dejar el trabajo en espera.
3. **Contrastar con Excel.** Si la clave es nueva y la tabla está conciliada, insertar una fila. Si contenido y clave coinciden, registrar «sin cambios». Si ya constaba como escrita y la fila desapareció, revisar antes de recrearla. Para libros anteriores sin identificadores, conciliar las filas existentes antes de la primera carga.
4. **Limitar cambios.** Una transición autorizada, como pasar de pendiente a acreditado en T6, actualiza la misma fila cuando el estado anterior está registrado y la evidencia es suficiente. Una corrección de importe en T4, dos filas con la misma clave o un cambio manual imprevisto requieren revisión. Conservar fórmulas, marcas y decisiones previas.
5. **Comprobar y recuperar.** Registrar la intención antes de escribir. Releer la tabla por clave, exigir una sola coincidencia y verificar sus valores antes de marcar la operación como completada en SQLite. Si el servicio pierde la respuesta, consultar la copia antes de reintentar. Si el resultado sigue siendo incierto, pausar y avisar al Project Manager.

| Proceso | Identidad propuesta de la fila | Qué evitar |
|---|---|---|
| T6 · Seguimiento de vuelos | Entidad, programa, cuenta de referencia, billete y tramo. Conservar cada movimiento de puntos por separado mediante su identificador de origen. | Crear otra fila por una nueva consulta del mismo vuelo o perder una bonificación legítima. |
| T4 · Movimientos | Entidad, cuenta e identificador bancario. Si falta, revisar la coincidencia con otras fuentes y filas anteriores. | Contar dos veces un cargo recibido en el extracto y por el ERP o fusionar dos compras distintas del mismo valor. |
| T9 · Devoluciones | Caso por entidad, reserva y tramo. Cada abono lleva su propio identificador y se aplica una sola vez. | Sumar dos veces un abono o descartar un segundo reembolso parcial. |

**Explícito · Evidencia de laboratorio, 17 dic. 2026.** Pasaron 37 pruebas locales con datos de prueba. Se ejecutaron las [pruebas de lote T4](../../../laboratorio/finanzas/pruebas/test_lote.py) y la prueba de repetición del [paquete completo](../../../laboratorio/finanzas/pruebas/test_paquete.py). Incluyen repetición de archivo y movimiento, conflicto de contenido, escritura simultánea y recuperación tras guardar la copia. El [registro actual de T4](../../../laboratorio/finanzas/procesos/t4.py) conserva lotes, claves vistas y huella del original en SQLite.

**Por confirmar · Integración.** Falta conectar el agente de registro común a n8n, persistir la actividad detallada de T6 y probar el libro compartido. Criterio de aceptación para T6 · repetir la misma evidencia en ejecuciones distintas, interrumpir el proceso después de escribir y comprobar que queda una sola fila por tramo, con las fórmulas intactas. Verificar además que dos tramos diferentes del mismo billete se conservan.

## 5. Orden de implementación y responsables

**Inferido · Secuencia propuesta sobre el [catálogo](../../../laboratorio/finanzas/catalogo.json).** Las etapas se cierran con evidencia del resultado. Un flujo que terminó correctamente todavía puede tener casos de negocio pendientes.

| Etapa | Qué montamos | Criterio de avance |
|---|---|---|
| 1 · Hoy | Importar el ensayo y recorrer las seis salidas del Switch. | Cinco casos únicos, un repetido y cero escrituras. La ruta desconocida queda apartada. |
| 2 · T6 sin portal | Preparar la copia T4 y casos T9 de prueba. Sustituir la simulación por el evaluador con evidencia preparada. | Un vuelo válido, una cancelación y una consulta incompleta reciben resultados distintos y reproducibles. |
| 3 · Persistencia y Excel | Registrar el caso, ensayar dos ejecuciones idénticas y una interrupción después de escribir. | Una sola fila por caso, marcas intactas y recuperación sin duplicados. La aprobación queda separada. |
| 4 · T6 alojado | Probar cada programa por separado con cuentas de prueba permitidas. Medir actividad visible, intervalo y limitaciones. | Evidencia por vuelo o limitación documentada. El bloqueo pausa el caso. Repetir desde el servidor con el equipo personal apagado. |
| 5 · T4 y T9 recurrentes | Habilitar primero carpeta de prueba y avisos preparados. Incorporar después correo autorizado y ERP por separado. | Un aviso anterior al extracto encuentra su abono una sola vez. Entrada repetida por dos vías sin doble registro. |
| 6 · Ampliación | Incorporar un proceso adicional por vez según alcance y fuente disponible. Publicar horarios solo después de verificar recuperación, alertas y suplencia. | El Project Manager acepta las reglas del proceso y Tecnología valida la continuidad. |

**Por confirmar · Antes de habilitar las conexiones.**

- **Natalia** confirma versión, modalidad de alojamiento, zona horaria del negocio y disponibilidad de nodos en n8n. Conserva una copia de la prueba manual y registra resultados sin información sensible.
- **Fabián y Tecnología** confirman si el entorno actual permite alojar un servicio aislado de Python, LangGraph y Playwright accesible desde n8n. Revisar conectividad autenticada, almacenamiento persistente, gestión de secretos, copias, restauración y alertas. Si ya existe capacidad, se puede reutilizar. Si solo se dispone de n8n administrado, acordar dónde ejecutar el navegador.
- **Tecnología** precisa por fuente las herramientas MCP o API de lectura, sus campos, filtros, paginación, límites y fecha de actualización. Solicitar una muestra de prueba de gastos, cargos, órdenes, ingresos e inventario. Aclarar si para millas se consulta una fuente interna, se entrega el resultado por MCP o se requieren ambas operaciones. Un conector por sí solo no acredita acceso al portal.
- **El Project Manager y Miki** acuerdan qué actividad demuestra una acreditación, plazo por programa, criterio de devolución parcial, responsables de acceso y suplentes. Documentar titular y alcance de cada cuenta de prueba. Si no se permite navegación, evaluar exportación autorizada.
- **Project Manager y Tecnología** definen libro, tabla, columnas protegidas, permisos de la copia, canal de avisos y responsable de aprobar. Mantener el libro principal fuera del alcance de escritura del piloto.
