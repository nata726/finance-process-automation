---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Memoria y continuidad del agente persistente

**Inferido:** persistencia significa conservar objetivo, evidencia y siguiente condición entre activaciones; la mejora debe ser revisable. Fuentes: R2, R3 y O4–O6 del [registro](fuentes-y-trazabilidad.md).

## Capas separadas

| Capa | Qué guarda | Ubicación candidata | Quién puede cambiarla | Etiqueta y fuente |
| --- | --- | --- | --- | --- |
| Objetivo y trabajos | Alcance, responsable, activo/pausado, lotes y siguiente condición | Registro duradero de aplicación | Servicio con identidad y permisos; pausa autorizada | Inferido, R2, R4 |
| Checkpoints | Estado de un hilo y punto de pausa | SQLite en el ensayo; backend duradero del runtime operativo | LangGraph | Explícito en capacidad; backend propuesto Inferido, O4 |
| Eventos y efectos | Recepción, duplicados, aprobación vinculada, intento y efecto observado | Tablas de aplicación separadas del checkpoint | Servicio; evidencia protegida | Inferido, R4, O6 |
| Memoria entre trabajos | Correcciones revisadas y preferencias permitidas con fuente, vigencia y alcance | Catálogo ficticio de solo lectura al inicio; Store duradero cuando se implemente | Proceso controlado de revisión | Inferido, R2–R3, O5 |
| Conocimiento recuperable | Fragmentos aprobados y versiones | Consulta exacta; Pinecone como índice opcional | Ingesta autorizada, separada de la ejecución del lote | Inferido, R4, O8 |
| Reglas y skill | Procedimiento y tablas aprobadas por versión | Paquete de referencia de solo lectura | Revisión de negocio y técnica | Inferido, D2–D3, O3 |
| Artefactos | Entradas admitidas, copia, manifiesto e informe | Almacenamiento protegido fuera de notas y RAG | Tools autorizadas | Inferido, R4 |
| Secretos y sesiones | Material de autenticación | Gestor autorizado y entorno aislado | Responsables de acceso; sin exposición al modelo | Inferido, D1, R5 |

**Explícito:** checkpoints y Store son complementarios. Las implementaciones en memoria del proceso no prueban recuperación tras reinicio. **Inferido:** pueden compartir un servidor de base de datos, con estructuras y permisos separados; no hace falta desplegar un servicio por fila. Fuentes: O4–O5.

## Alcance y procedencia

**Inferido:** toda memoria utiliza organización y titular verificados por el servicio; añade tarea, fuente, versión, estado de revisión y vigencia. El modelo no selecciona otra identidad o namespace. La consulta de Store por prefijo y sus límites de resultados necesitan pruebas para evitar omisiones o exposición de ámbitos mayores. Fuentes: O5 y R4.

**Inferido:** en Pinecone el servicio fija el namespace y filtros permitidos. Los namespaces ayudan a separar datos; no sustituyen la autorización de la aplicación. Si un permiso o documento deja de estar vigente, se impide su uso, se invalidan índices/cachés pertinentes y se conserva la trazabilidad autorizada. Fuente: O8; política concreta y plazos Por confirmar.

## Cómo se incorpora una corrección

1. **Inferido:** Daniel corrige un caso y se conserva la decisión sobre ese caso.
2. **Inferido:** se propone, por separado, si esa corrección puede servir a otros casos.
3. **Inferido:** se revisa su alcance, fuente, conflicto y vigencia.
4. **Inferido:** se aprueba una versión de memoria o una regla mediante su proceso correspondiente.
5. **Inferido:** se evalúa antes de usarla con nuevos lotes; el conjunto reservado no se ingiere mientras se mide.

Respaldo: D2, R2–R4. Una clasificación aprobada no se transforma automáticamente en regla general. Al principio se usa memoria ficticia preparada y de solo lectura; la promoción de memoria se añade en un incremento posterior.

## Reinicio y repetición

**Inferido:** guardar primero el evento; resolver su idempotencia; cargar el objetivo y el trabajo autorizado; distinguir entrada nueva de reanudación; recuperar la condición pendiente; verificar permiso, pausa y versiones antes de continuar. Fuente: R2, R4, O4–O6.

**Explícito:** la reanudación de un interrupt puede ejecutar otra vez el nodo. **Inferido:** ningún checkpoint demuestra por sí solo que una escritura externa ocurrió una sola vez. Si el proceso cae después de escribir y antes de registrar el éxito, verificar el artefacto y conciliar; no repetir a ciegas. La base y el Excel no constituyen una transacción única. Fuentes: O6 y R4.

**Inferido:** la pausa del objetivo bloquea nuevas activaciones y efectos. Cancelar no deshace lo ya publicado. Las aprobaciones obsoletas quedan invalidadas, no reutilizadas en una revisión nueva. Respaldo: R2, R4.

## Qué se comprobará

**Inferido:** recuperar dos lotes en días distintos; mantener una revisión pendiente tras reinicio; aislar otro titular; rechazar memoria vencida; abstenerse ante memorias contradictorias; impedir que un texto recuperado amplíe permisos. Respaldo: R2–R4 y [plan](plan-de-validacion.md).

**Por confirmar:** retención por capa, borrado, respaldo, cifrado, restauración, concurrencia y responsables. No se define una política corporativa en este documento. Dependencias: D3 y criterios de operación.
