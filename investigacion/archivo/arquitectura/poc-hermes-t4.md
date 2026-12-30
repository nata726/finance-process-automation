---
tipo: investigacion
estado: propuesta
fecha: 2026-12-16
tarea: T4
tema: agente-persistente
vigencia: respaldo
---

# Prueba de concepto de Hermes para T4

> **Vigencia (2026-12-23).** Respaldo. T4 está en pausa y este diseño es anterior al ensayo, que ya se hizo con datos ficticios: ver la [comparativa](../../../docs/archivo/05-prueba-de-concepto/6-comparativa.md). Qué conductor se usa está sin decidir (contradicción 1 de la [alineación por proceso](../../../docs/04-automatizacion/alineacion-por-proceso.md)).

## Propósito y procedencia

**Explícito · solicitud de Natalia, 16 de diciembre de 2026.** Preparar una prueba de concepto con datos ficticios, comparar Hermes con LangGraph y conservar un agente propio. Esta solicitud habilita la investigación de Hermes como candidato. No constituye una elección productiva ni autoriza cuentas reales.

**Inferido · propuesta de ingeniería.** El objetivo es completar una actualización verificable de una copia de Excel y recuperar el trabajo después de un fallo. El componente propio comprende contratos, herramientas, reglas, pruebas, registro de efectos y operación. Hermes y LangGraph serán adaptadores intercambiables. La independencia se evaluará sustituyendo el conductor sin cambiar el resultado esperado.

**Explícito · evidencia interna.** El [modelo de T4](../../../docs/procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) sigue en borrador y remite a la configuración vigente como autoridad [LLC L66]. El [contrato existente](contrato-y-pruebas-t4.md) ya exige conservar marcas, conciliar y comprobar efectos antes de repetirlos. Este ensayo no certifica las reglas reales ni el libro empresarial.

Lectura de la entrega

1. Este documento define construcción y límites.
2. [Casos y evaluación](poc-hermes-t4-evaluacion.md) define el resultado esperado.
3. [Investigación oficial y Reddit](../referencias/hermes-t4-documentacion-y-reddit.md) explica el fundamento y sus limitaciones.

## Diseño propuesto

Todo este apartado es **Inferido**, sustentado en el contrato interno y en H1–H5 y L1 del documento de referencias.

```mermaid
flowchart TD
    E[CSV ficticios y copia inicial de Excel] --> A[Admitir lote y fijar versiones]
    A --> C{Conductor del ensayo}
    C --> H[Hermes]
    C --> L[LangGraph]
    H --> T[Herramientas comunes por MCP local]
    L --> T
    T --> N[Normalizar y detectar superposiciones]
    N --> R[Aplicar reglas ficticias versionadas]
    R --> V[Conciliar filas, importes y saldos]
    V --> P{Política permite publicar esta copia}
    P -->|Sí| W[Guardar y reabrir copia]
    P -->|No| Q[Registrar pendiente y motivo]
    W --> X{Resultado coincide con lo esperado}
    X -->|Sí| I[Informe y cierre verificado]
    X -->|No| Q
    T <--> D[(Registro operativo de lotes y efectos)]
    Q --> I
```

Un conductor por ejecución, con la misma interfaz MCP local para evitar que el transporte favorezca una alternativa. El núcleo puede ejecutarse directamente como referencia determinista. No encadenar Hermes con LangGraph dentro del mismo ensayo.

El harness propio aplica permisos, versiones, bloqueo por libro, límites de tiempo, validación y registro en el servidor de herramientas. La restricción debe cumplirse aunque el modelo solicite una operación fuera de orden.

## Paso a paso de implementación

Cada paso es **Inferido · diseño del ensayo**. El estado inicial de todos es pendiente.

| Paso | Trabajo | Evidencia para avanzar |
|---|---|---|
| 1 | Inventariar funciones reutilizables del laboratorio y distinguir las de facturas de las de T4 | Lista de componentes y pruebas existentes, sin afirmar que las pruebas de facturas validan T4 |
| 2 | Fijar versión de Hermes, versión de LangGraph, dependencias, modelo y parámetros | Manifiesto reproducible, fecha y licencias revisadas. Nada de actualizaciones automáticas durante el ensayo |
| 3 | Crear el conjunto ficticio y su resultado esperado independiente | CSV, copia de libro y tabla de decisiones revisados antes de ejecutar agentes |
| 4 | Implementar y verificar el núcleo determinista | Todos los casos financieros pasan invocando directamente las herramientas |
| 5 | Publicar las herramientas por MCP local | Esquemas de entrada y salida, catálogo limitado y errores estructurados |
| 6 | Añadir el adaptador Hermes | Perfil aislado, herramientas limitadas, una instrucción de tarea estable y sin capacidad de modificar reglas o evaluador |
| 7 | Añadir el adaptador LangGraph | Estado por lote, checkpoint persistente y nodos que llaman a las mismas herramientas |
| 8 | Ejecutar casos con estado limpio y orden alternado | Evidencias por caso, por conductor y por repetición |
| 9 | Inyectar fallos y reanudar | Cierre correcto o pausa justificada, sin duplicación |
| 10 | Evaluar una sesión nueva y luego una ejecución programada | Resultado completo con historial conversacional vacío y registro operativo intacto |
| 11 | Comparar resultados y esfuerzo de mantenimiento | Matriz completada con datos medidos y decisión argumentada |

**Por confirmar.** Modelo disponible, presupuesto máximo del ensayo, versión a fijar y motor de recálculo de Excel. Si no hay proveedor configurado, se puede completar el núcleo y sus pruebas, pero la comparación de agentes queda sin ejecutar. No se solicitan claves en notas.

## Herramientas comunes

**Inferido · contratos propuestos.** Los nombres siguientes son interfaces por implementar, no herramientas disponibles.

| Herramienta | Entrada mínima | Salida y límites |
|---|---|---|
| admitir_lote | Identificadores de archivos permitidos y versión de reglas | lote_id, huellas y estado. No acepta rutas arbitrarias |
| leer_lote | lote_id | Filas normalizadas, origen y errores. No transforma texto de celdas en instrucciones |
| preparar_propuesta | lote_id y versión | Decisión por fila, regla, motivo y destino propuesto |
| conciliar_propuesta | lote_id y propuesta_id | I-1, I-2 e I-3 por cuenta y fecha, más excepciones |
| publicar_copia | lote_id, propuesta_id y autorización verificable | Identificador del artefacto. Comprueba permiso, versiones, bloqueo y conciliación en servidor |
| verificar_copia | artefacto_id | Cambios observados, integridad y estado de recálculo |
| consultar_estado | lote_id | Estado, último efecto y acción permitida |
| generar_informe | lote_id | Resumen derivado de evidencia. Solo declara completo un artefacto verificado |

El modelo no puede otorgarse autorización. Para la fase inicial, una decisión de revisión se registra fuera del agente. Después se ensaya una política previa que permite publicar únicamente casos ficticios rutinarios en una copia. Cada política identifica versión, alcance, vigencia y destino.

No montar el directorio personal ni importar perfiles existentes. El trabajador del agente solo accede a datos ficticios. Deshabilitar terminal, escritura genérica, instalación de skills y herramientas no necesarias en el perfil del ensayo. El servidor MCP conserva la escritura financiera. Verificar las capacidades efectivamente expuestas al iniciar, según H2–H3.

## Estado, memoria y recuperación

**Inferido · diseño basado en H1 y L1.** Mantener cuatro elementos diferenciados.

| Elemento | Contenido | Responsable |
|---|---|---|
| Contexto de conversación | Objetivo y explicaciones temporales | Conductor |
| Memoria contextual | Convenciones y referencias aprobadas | Perfil aislado por alternativa |
| Reglas | Catálogo, prioridades y versión de prueba | Núcleo, solo lectura para el agente |
| Registro operativo | Lote, propuesta, decisión, intención de escritura, efecto observado y entrega | Servicio común con SQLite |

Estados propuestos del lote

`recibido → validado → propuesto → conciliado → autorizado → escribiendo → verificado → entregado`

Estados de salida alternativa

`requiere_revision · bloqueado · efecto_incierto · fallido`

Antes de escribir, persistir intención y versión esperada. Después guardar la copia y verificarla. SQLite y Excel no forman una sola transacción. Si el proceso cae entre guardar y registrar, consultar la copia, comparar su manifiesto y resolver el efecto antes de reintentar. Si no se puede determinar qué ocurrió, marcar efecto_incierto y retener la publicación.

Un nuevo archivo con filas superpuestas necesita identificar movimientos. La huella del archivo solo identifica un archivo. Dos filas con igual fecha, importe y descripción pueden ser legítimas. En el conjunto ficticio usar identificadores estables y añadir un caso sin identificador para probar abstención.

La memoria aprendida no puede sobrescribir el catálogo. Un antecedente nuevo se guarda como propuesta pendiente. Reiniciar con conversación vacía debe preservar la corrección financiera mediante el registro común.

## Autonomía que vamos a medir

**Inferido · propuesta coherente con el objetivo de Natalia y la validación pendiente del modelo T4.**

- Etapa A, modo sombra. Produce propuesta e informe sin escribir.
- Etapa B, copia supervisada. Una decisión externa autoriza cada lote ficticio.
- Etapa C, delegación de casos definidos. Una política de prueba permite cierres rutinarios sin intervención por lote.
- Etapa D, continuidad. Reinicio y horario repiten el mismo contrato y conservan excepciones pendientes.

El objetivo final es que Daniel reciba el resultado de los casos delegados. Las decisiones de negocio todavía desconocidas no se resuelven por confianza del modelo. Los movimientos tardíos conservan su excepción hasta validar el tratamiento. La publicación parcial de un lote también necesita una política explícita.

## Entregables esperados del implementador

**Inferido · especificación.** Un núcleo reutilizable, dos adaptadores, un generador de datos ficticios, resultados esperados independientes, pruebas automáticas, manifiesto de ejecución y reporte comparativo. Registrar duración de implementación y ajustes manuales.

El ensayo tendrá su propio directorio futuro en laboratorio. Bases de ejecución, perfiles y credenciales permanecen fuera de lo versionado. La documentación de arquitectura sigue en investigación y las decisiones canónicas se integran por el proceso de revisión vigente.

**Por confirmar.** La integración real por MCP, el acceso a bancos o transporte y el recálculo del libro de Daniel son pruebas posteriores. Playwright conserva su función en el portal ficticio si se añade la prueba de adquisición. Esta comparación comienza cuando el archivo ya está disponible.
