---
fecha: 2026-12-10
tipo: investigacion
estado: borrador
tema: arquitectura
vigencia: historico
---

# Uso profesional de Obsidian para el levantamiento

> **Vigencia (2026-12-23).** Histórico. Propuso ordenar la bóveda empezando por T4, que está en pausa. Hoy se entra por el [inicio](../../../docs/00-inicio.md), con los seis procesos.

## Pregunta

¿Cómo aprovechar ejemplos públicos para organizar investigación, evidencia y modelos sin duplicar la documentación de referencia?

## Respuesta corta

**Inferido — hipótesis de organización:** usar Obsidian como espacio de trazabilidad entre pedidos, investigación, modelos y evidencia; conservar las decisiones, preguntas abiertas y bitácora en docs/. La prioridad propuesta es una vista de trabajo de T4 antes de extender la organización a otras tareas. Fuentes del proyecto: [metodología](../../../docs/00-metodologia.md), [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md) y [protocolo de investigación](../../README.md).

## Ejemplos revisados

| Ejemplo | Hallazgo y etiqueta | Aplicación propuesta |
| --- | --- | --- |
| Bóveda de Steph Ango | Explícito: organiza mediante enlaces, propiedades, plantillas y vistas por categoría. Es un ejemplo personal, no una metodología empresarial validada. Fuente: https://stephango.com/vault | Inferido: reutilizar propiedades y enlaces; mantener nuestras carpetas y reglas existentes |
| Vistas de Bases | Explícito: una base admite vistas con filtros, orden y agrupación de archivos y sus propiedades. Fuente: https://obsidian.md/help/bases/views | Inferido: construir una vista de pedidos pendientes y otra de modelos en borrador sobre las notas existentes |
| Modelo de proyectos en la sintaxis de Bases | Explícito: la documentación incluye una vista de proyectos agrupada por estado. Fuente: https://obsidian.md/help/bases/syntax | Inferido: adaptar la agrupación a estados editoriales, sin convertirlos en aprobaciones de negocio |

Consulta de fuentes externas: 2026-12-10. No se descargaron bóvedas, instalaron complementos ni ejecutaron configuraciones de terceros.

## Qué ya tenemos

- **Explícito:** investigacion/ distingue plataformas, arquitectura, piloto de facturas, referencias, modelos, pedidos y plantillas. Fuente: [protocolo](../../README.md).
- **Explícito:** existe un pedido de los cuatro modelos del proceso actual de T4. Fuente: [pedido de T4](../pedidos/2026-12-10-modelo-T4-categorizacion.md).
- **Explícito:** el levantamiento documenta faltantes de reglas, formatos y estructura del Excel; la correspondencia con T4, T6 y T9 requiere confirmación. Fuente: [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md).
- **Inferido:** ya existe estructura suficiente para comenzar; el beneficio inmediato está en conectar los documentos y hacer visible su estado, no en crear otra jerarquía.

## Hipótesis de organización profesional

### Una nota por unidad de trabajo

**Inferido:** conservar separados pedido, investigación y modelo, enlazándolos con Markdown relativo. No crear copias de decisiones ni de preguntas abiertas. Fuente: [protocolo](../../README.md).

Cadena propuesta: pedido → investigación y fuentes → borrador del modelo → evidencia de validación en docs/ → diseño, si se aprueba.

### Propiedades mínimas

**Inferido:** mantener los campos del protocolo y proponer las siguientes precisiones para revisión:

| Campo | Uso propuesto |
| --- | --- |
| fecha | Fecha del registro |
| tipo | Pedido, investigación, modelo o índice |
| estado | Pendiente, borrador, revisado o usado; describe el trabajo editorial |
| tarea | Relación con la tarea, cuando corresponda |
| pedido | Enlace al encargo que responde la nota |

**Inferido:** la certeza se etiqueta por afirmación, no se deduce del estado editorial. Una nota revisada puede contener afirmaciones Por confirmar. La validación de negocio requiere persona, fecha y evidencia en la documentación de referencia. Fuente: [metodología](../../../docs/00-metodologia.md).

### Vistas sobre la información existente

**Inferido:** proponer una base limitada a investigacion/ con tres vistas:

- Pedidos pendientes: tarea, fecha y estado.
- Modelos en preparación: tarea, estado y pedido relacionado.
- Investigación por tema: plataforma o arquitectura, estado y fecha.

Las propuestas de cambios documentales siguen en [pendientes para documentación](../../pendientes-para-documentacion.md); no se crea otra lista de decisiones. Las vistas son presentaciones de las mismas notas, no registros paralelos. Fuente de capacidad: https://obsidian.md/help/bases/views.

### Canvas como revisión de cobertura

**Inferido:** usar el [mapa existente](../mapa-del-proyecto.canvas) para identificar relaciones y dependencias. Para una tarea, conectar proceso, datos, reglas y control a sus notas. No usar la posición o el color de una tarjeta como prueba de validación. Los criterios y responsables deben estar escritos. Fuente del método: [metodología](../../../docs/00-metodologia.md).

## Ejemplo de aplicación a T4

**Inferido — ejemplo de organización, no modelo de negocio aprobado:**

| Pieza | Uso |
| --- | --- |
| Pedido existente | Define los cuatro modelos que se necesitan |
| Nota de investigación | Responde una duda concreta y registra fuentes y límites |
| Borrador de modelo | Relaciona proceso actual, datos, reglas y control |
| Pendiente documental | Propone qué conclusión debe trasladarse a docs/ |
| Validación en docs/ | Conserva quién aceptó el modelo, cuándo y con qué evidencia |

**Por confirmar:** disponibilidad de los archivos de reglas y de ejemplos sintéticos necesarios para redactar y validar el modelo. Fuente: [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md). No se crean esos artefactos ni se rellenan sus resultados mediante suposiciones.

## Secuencia de adopción propuesta

- **Inferido:** comenzar con T4 y el estado real del pedido; completar sus enlaces antes de crear nuevas vistas.
- **Inferido:** revisar el esquema de propiedades y preparar una primera vista tabular de investigación.
- **Inferido:** comprobar con Natalia si la vista permite localizar la siguiente acción y su evidencia sin mantener listas duplicadas.
- **Inferido:** extenderlo a T6 y T9 después de evaluar su utilidad.

Fuentes: pedido de T4, protocolo de investigación y capacidades de Bases citadas arriba. No se propone modificar docs/, instalar complementos ni automatizar publicaciones.

## Lo que no se pudo confirmar

- **Por confirmar:** que Bases esté habilitado y qué vistas ofrece la instalación concreta; no se inspeccionó la interfaz.
- **Por confirmar:** el tiempo que ahorraría esta organización; debe observarse durante su uso.
- **Por confirmar:** la aceptación del esquema por Natalia y su incorporación al procedimiento del proyecto.

## Entrega para revisión

Esta nota es una propuesta de organización. No modifica reglas de negocio ni implica validación del proceso. Los cambios aceptados en documentación se anotarán en pendientes-para-documentacion.md por el procedimiento acordado.
