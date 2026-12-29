---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Propuesta para revisión técnica

> **Vigencia (2026-12-23).** Respaldo. Propone empezar por T4, que está en pausa desde el 2026-12-21. El [orden de trabajo](../../../../docs/00-inicio.md) cambió el 2026-12-22. Lo actual está en [automatización por proceso](../../../automatizacion-por-proceso/README.md).

**Inferido — recomendación:** construir por incrementos un asistente persistente de Finanzas, empezando por T4. El asistente conserva una responsabilidad entre ejecuciones: preparar lotes verificables, mantener excepciones pendientes y registrar únicamente lo aprobado. Cada lote termina o queda pendiente; el objetivo continúa hasta que se pause o retire. Respaldo: D1–D4, R1 y R2 del [registro de fuentes](fuentes-y-trazabilidad.md).

**Objetivo actualizado — Inferido:** el recorrido habitual debe ejecutarse automáticamente bajo una política previamente autorizada; Daniel revisa excepciones y resultados. La aprobación de cada lote corresponde al piloto inicial. El [diseño del modo automático](operacion-automatica.md) precisa política, capacidad escritora, controles y condiciones para progresar. Fuente: solicitud de Natalia del 2026-12-11 y metodología D2.

## Arquitectura recomendada

**Inferido:** LangGraph conduce el proceso y conserva sus pausas; create_agent aporta el harness de análisis, con una skill aprobada por tarea y tools limitadas. El código normaliza y aplica reglas. El modelo consulta evidencia y explica ambigüedades. La publicación se ejecuta desde un paso controlado tras validar la aprobación y la versión del lote. Memoria y RAG se separan del registro de efectos. Respaldo: R1–R4, O1–O6.

**Explícito documental:** la arquitectura mínima propone Deep Agents propio. **Inferido — ajuste propuesto:** conservar sus seis responsabilidades y usar inicialmente create_agent con componentes seleccionados, incluido SkillsMiddleware cuando su configuración se pruebe. Es una recomendación de investigación pendiente de revisión; docs/ no se modifica. Fuentes: D1, R1, O1–O3.

**Explícito documental — actualización de la bóveda:** P-05 identifica que los movimientos de EE. UU. ya llegan al módulo de gastos mediante Plaid y sitúa el acceso de lectura al módulo y a su MCP como bloqueo del MVP. **Inferido:** evaluar primero esa vía y la exportación permitida; no asumir que hay que entrar a los bancos de EE. UU. P-33 mantiene pendiente si se requiere el extracto oficial. La lectura de origen y la futura escritura en el ERP son alcances distintos. Fuente: D9; capacidades concretas Por confirmar con Fabián.

## Qué se propone demostrar primero

- **Inferido:** con archivos y reglas ficticias, crear el lote, detectar ambigüedades y producir una copia revisable.
- **Inferido:** detener y reiniciar el proceso recuperando el mismo trabajo y la revisión pendiente.
- **Inferido:** rechazar sin escribir; aprobar solo la versión revisada; repetir el evento sin duplicar el efecto.
- **Inferido:** consultar contexto aprobado entre lotes, con aislamiento y procedencia, sin convertirlo en reglas nuevas.
- **Inferido:** añadir después Playwright sobre un portal ficticio y comparar Pinecone con consulta exacta.

Respaldo: D1, R4 y [plan de validación](plan-de-validacion.md). No se han ejecutado estas pruebas para T4 en esta entrega.

## Operación y seguridad

**Inferido:** un servicio mantenido fuera del portátil recibe eventos o activaciones autorizadas, verifica el objetivo y reanuda trabajos. Mientras espera aprobación, guarda estado y libera el trabajador. No necesita llamar al modelo continuamente. Su alojamiento, mantenimiento y tratamiento de datos requieren definición; infraestructura propia no garantiza que modelo, embeddings, canal o trazas permanezcan dentro de la empresa. Fuentes: D1–D3, O4–O6.

**Inferido:** la credencial y la sesión están fuera del modelo y del RAG. El navegador usa recorridos permitidos, se limita a leer/descargar y solicita al titular el inicio de sesión cuando corresponda. La lectura del buzón es una capacidad futura separada. Fuentes: D1, D5, R5 y O7.

## Información que condiciona el diseño

**Por confirmar con Daniel:** reglas e instrucciones reales, categorías, formatos, fechas, duplicados, fórmulas y dependencias de archivos. **Por confirmar con Fabián:** qué cubre el ERP, interfaz autorizada, frontera de ejecución y responsable de operación. **Por confirmar con los responsables:** política de proveedores externos, identidades, permisos y canal. Se remite a E-1–E-14 y P-03/P-29/P-30/P-32/P-33; no se crea otro registro oficial. Fuentes: D1, D3, D5.

**Inferido:** la decisión que esta entrega permite revisar es el alcance del primer ensayo y la elección del harness. La operación real requiere completar los modelos y las validaciones de la metodología. Fuente: D2 y [criterios vigentes](../../../../docs/04-automatizacion/criterios-de-viabilidad.md).
