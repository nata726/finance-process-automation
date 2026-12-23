---
tipo: indice
estado: borrador
fecha: 2026-12-23
vigencia: vigente
---

# Investigación

Aquí está la investigación que sostiene el proyecto: opciones técnicas, plataformas, fuentes externas y borradores. Es material de trabajo, no decisiones. El estado real se lee en el [inicio](../docs/00-inicio.md).

## Lo que vale hoy

La investigación del 23 de diciembre, en [automatizacion-por-proceso/](automatizacion-por-proceso/README.md), sigue el orden de trabajo actual. Es insumo: sus recomendaciones son preliminares y ningún proceso está validado por Daniel.

| Informe | Qué dice, en una línea |
|---|---|
| [Proceso 1 · Recibos pendientes por titular](automatizacion-por-proceso/proceso-1.md) | Automatizar una parte: el sistema propone el recibo y Daniel decide cada caso dudoso |
| [Proceso 2 · QuickBooks sin categorizar](automatizacion-por-proceso/proceso-2.md) | Automatizar una parte: no hay API de la bandeja de pendientes, pero sí un indicador sustituto |
| [Proceso 3 · Inventario](automatizacion-por-proceso/proceso-3.md) | Automatizar una parte: los pedidos salen por reporte o API, sin navegador; el serial se toma al recibir el equipo |
| [Proceso 4 · Puntos de fidelidad](automatizacion-por-proceso/proceso-4.md) | Prevenir antes que controlar: la entrada a la cuenta y el captcha no se automatizan |
| [Piezas transversales](automatizacion-por-proceso/transversal.md) | Compara orquestación, aprobación por lotes y conectores, e incluye las fuentes de los gastos de TI (proceso 5) |
| [Verificación](automatizacion-por-proceso/verificacion.md) | La segunda revisión de cada afirmación contra su fuente |

El proceso 6, caja semanal, todavía no tiene informe. Lo que tiene que decidir Natalia está en la [alineación por proceso](../docs/04-propuesta-agentica/alineacion-por-proceso.md).

**También vigentes:**

- [Pendientes para la documentación](pendientes-para-documentacion.md): lista abierta de lo que debería cambiar en `docs/`.
- Plantillas: [modelos de tarea](plantillas/plantilla-modelos-tarea.md), [ficha de cuenta](plantillas/ficha-de-cuenta.md) y [nota de reunión](plantillas/nota-de-reunion.md).
- [Tablero](tablero.base): todas las notas, por proceso, por vigencia y por tema.

## Cómo leer la vigencia

- **vigente:** se usa hoy.
- **respaldo:** en pausa; puede volver a hacer falta.
- **historico:** se conserva como registro; no se usa para decidir.

## Respaldo, por tema

### Varios procesos (15 al 17 de diciembre)

| Nota | De qué trata | Vigencia |
|---|---|---|
| [Montaje en n8n](arquitectura/montaje-n8n-finanzas.md) | Guía de montaje por rutas, con un [flujo de prueba](arquitectura/n8n-prueba-t6.json) de puntos | respaldo |
| [Metodología de autonomía](arquitectura/metodologia-autonomia-finanzas.md) | Cuándo puede Daniel recibir el resultado sin aprobar cada caso | respaldo |
| [Viabilidad del asistente](arquitectura/viabilidad-agente-finanzas.md) | Evaluación técnica: viable con condiciones | respaldo |
| [Propuesta por proceso](arquitectura/propuesta-automatizacion-finanzas.md) | Once procesos, con el orden anterior | respaldo |
| [Panorama operativo](arquitectura/panorama-operativo-finanzas.md) | Qué trabajo llega, quién lo hace y cuál es la salida (sin fecha) | respaldo |
| [Lectura de las guías de Daniel](referencias/lectura-finanzas-daniel.md) | Inventario de las guías recibidas y sus huellas (sin fecha) | respaldo |

### Ensayo de Hermes (16 de diciembre)

| Nota | De qué trata | Vigencia |
|---|---|---|
| [Diseño de la prueba](arquitectura/poc-hermes-t4.md) | Comparar Hermes y LangGraph con datos ficticios de T4 | respaldo |
| [Protocolo de evaluación](arquitectura/poc-hermes-t4-evaluacion.md) | Casos y criterios; no trae resultados | respaldo |
| [Documentación y comunidad](referencias/hermes-t4-documentacion-y-reddit.md) | Fuentes oficiales y experiencias de Reddit | respaldo |

El resultado del ensayo está en la [comparativa](../docs/05-prueba-de-concepto/6-comparativa.md).

### Puntos, viajes y devoluciones (T6 y T9)

| Nota | De qué trata | Vigencia |
|---|---|---|
| [Acceso a programas de fidelidad](plataformas/acceso-programas-fidelidad.md) | Roles y vías oficiales; antecedente del proceso 4 ([pedido](pedidos/2026-12-10-acceso-programas-fidelidad.md)) | respaldo |
| [Reservas y reembolsos de Expedia](plataformas/acceso-reservas-expedia.md) | Vías oficiales y límites de uso ([pedido](pedidos/2026-12-10-acceso-reservas-expedia.md)) | respaldo |
| [Conciliación de reembolsos](referencias/conciliacion-reembolsos-vuelos.md) | Vuelos cancelados, T9, fuera del orden actual ([pedido](pedidos/2026-12-10-conciliacion-reembolsos-vuelos.md)) | respaldo |

Los pedidos conservan el estado pendiente hasta que se revise su respuesta.

### Categorización de extractos (T4, en pausa)

| Nota | De qué trata | Vigencia |
|---|---|---|
| [Borradores del modelo](modelos/t4-borradores.md) | Índice de [proceso](modelos/t4-proceso.md), [datos](modelos/t4-datos.md), [reglas](modelos/t4-reglas.md) y [control](modelos/t4-control.md) ([pedido](pedidos/2026-12-10-modelo-T4-categorizacion.md)) | respaldo |
| [Lectura operativa](modelos/t4-lectura-operativa.md) | El proceso según la guía de la LLC | respaldo |
| [Entrega de diseño del 11 de diciembre](diseno/2026-12-11-agente-finanzas/leeme.md) | Once notas del agente persistente; el índice da la ruta de lectura | respaldo |
| [Viabilidad técnica](arquitectura/viabilidad-tecnica-t4.md) | Propuesta por etapas y sus condiciones | respaldo |
| [Boceto](arquitectura/boceto-propuesta-t4.md) | Versión breve, con [lienzo](arquitectura/boceto-t4.canvas) | respaldo |
| [Contrato y pruebas](arquitectura/contrato-y-pruebas-t4.md) | Entradas ficticias, controles y recuperación | respaldo |
| [Tecnología por operación](arquitectura/t4-tecnologia-por-operacion.md) | Qué herramienta para cada operación | respaldo |
| [Agente persistente](arquitectura/agente-persistente-t4.md) | Objetivo, eventos y memoria entre lotes | respaldo |
| [Harness y tools](arquitectura/harness-y-tools-t4.md) | Catálogo de herramientas y controles | respaldo |
| [Deep Agents y create_agent](arquitectura/comparacion-deep-agents-create-agent-t4.md) | Comparación de los dos marcos | respaldo |
| [Evidencia técnica](referencias/evidencia-tecnica-t4.md) | Fuentes oficiales, capacidades y límites | respaldo |
| [Mapa de LangChain](referencias/mapa-documentacion-langchain.md) | Documentación oficial consultada | respaldo |
| [Plantilla Persistent Agent](referencias/revision-persistent-agent.md) | Revisión del código de referencia, sin desplegar | respaldo |

El modelo de T4 que se consulta es el de su [expediente](../docs/tareas/T4-categorizacion/2-modelo.md).

### Piezas técnicas y facturas (10 de diciembre)

| Nota | De qué trata | Vigencia |
|---|---|---|
| [Cuentas y sesiones](arquitectura/cuentas-y-sesiones.md) | Cómo se entra a cada cuenta y quién responde | respaldo |
| [Harness](arquitectura/harness.md) | Controles que rodean al agente | respaldo |
| [LangGraph y conductor](arquitectura/langgraph-y-conductor.md) | Orden de etapas y estado | respaldo |
| [Memoria y RAG](arquitectura/memoria-y-rag.md) | Qué se guarda y dónde | respaldo |
| [n8n](arquitectura/n8n.md) | Inicio y programación de trabajos | respaldo |
| [Tools Playwright](arquitectura/tools-playwright.md) | Acciones permitidas en el navegador | respaldo |
| [Validación y evidencia](arquitectura/validacion-y-evidencia.md) | Qué se comprueba antes de registrar | respaldo |
| [Laboratorio de facturas](piloto-facturas/laboratorio-y-evidencia.md) | Qué se probó con datos ficticios | respaldo |
| [Plan de pruebas de facturas](piloto-facturas/plan-de-pruebas.md) | Casos y resultado esperado | respaldo |

### Fichas de plataformas y fuentes (10 de diciembre)

Las fichas tienen los datos de cada cuenta por confirmar. Todas son respaldo.

- Plataforma interna y finanzas: [ERP](plataformas/erp-inflight.md), [Plaid](plataformas/plaid.md), [Bancolombia](plataformas/bancolombia.md), [Excel y Google Sheets](plataformas/excel-y-google-sheets.md).
- Viajes y puntos: [Expedia](plataformas/expedia.md), [Uber](plataformas/uber.md), [Lyft](plataformas/lyft.md), [Airbnb](plataformas/airbnb.md), [Booking](plataformas/booking.md), [Advantage](plataformas/programa-advantage.md).
- Correo: [Gmail](plataformas/correo-gmail.md).
- Fuentes: [fuentes oficiales](referencias/fuentes-de-investigacion.md) y [registro de fuentes](referencias/registro-de-fuentes.md).

### Código

[Finanzas](../laboratorio/finanzas/README.md) (T4, T9 y T6), [facturas](../laboratorio/facturas/README.md) (T7) y [pruebas de viabilidad](../laboratorio/viabilidad/README.md). Todo con datos ficticios.

## Histórico

| Nota | Qué la reemplaza |
|---|---|
| [Arquitectura propuesta](arquitectura/arquitectura-propuesta.md) | [Piezas transversales](automatizacion-por-proceso/transversal.md) |
| [Ficha del primer piloto](piloto-facturas/ficha-del-primer-piloto.md) (facturas de Expedia) | [Proceso 1](automatizacion-por-proceso/proceso-1.md) |
| [Inventario de plataformas](plataformas/inventario-de-plataformas.md) | [Mapa de flujos y accesos](../docs/02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) |
| [Uso profesional de Obsidian](arquitectura/uso-profesional-de-obsidian.md) | [Inicio](../docs/00-inicio.md) |
| [Mapa del proyecto](mapa-del-proyecto.canvas) (lienzo de la exploración de facturas) | [Inicio](../docs/00-inicio.md) |

## Reglas

1. **Sin datos reales de la empresa:** nada de cifras, números de cuenta, contraseñas, códigos ni contenido de las transcripciones. Los ejemplos usan datos inventados.
2. **Cada afirmación lleva su fuente:** enlace y fecha de consulta para las fuentes externas, o cita a `docs/` para lo del proyecto. Lo que no tiene fuente se marca «sin confirmar».
3. **No se duplica `docs/`.** Las decisiones, las preguntas abiertas y la bitácora viven en `docs/`. Si algo de la investigación debe cambiar allí, se anota en [pendientes-para-documentacion.md](pendientes-para-documentacion.md) y entra por pull request.
4. **Las soluciones son hipótesis.** Nada de lo que está aquí autoriza a construir: el modelo se valida con Daniel y el diseño se aprueba antes ([metodología](../docs/00-metodologia.md)).
5. **Estilo:** español, voz neutra, enlaces Markdown relativos (no `[[wikilinks]]`).

**Estados de un pedido:** el pedido con respuesta entregada sigue pendiente hasta su revisión. El término expediente se reserva a `docs/tareas/`; aquí no hay decisiones ni validaciones oficiales.

## Formato de cada nota

El nombre del archivo va en minúsculas y con guiones, por ejemplo `expedia.md`. Los pedidos y sus respuestas pueden llevar la fecha: `2026-12-10-acceso-reservas-expedia.md`.

```markdown
---
fecha: 2026-12-10
tipo: investigacion        # investigacion | modelo | pedido | indice
estado: borrador           # pendiente | borrador | revisado | usado
vigencia: vigente          # vigente | respaldo | historico
tarea: T6                  # si aplica
proceso: 4                 # si aplica
pedido: pedidos/2026-12-10-acceso-reservas-expedia.md   # si responde a un pedido
---
```

Secciones de una nota de investigación: Pregunta, Respuesta corta, Detalle, Fuentes y Lo que no se pudo confirmar.

| Carpeta | Contenido |
|---|---|
| `automatizacion-por-proceso/` | La investigación vigente, un informe por proceso |
| `pedidos/` | Preguntas de investigación y encargos, uno por archivo |
| `modelos/` | Borradores de los modelos de una tarea antes de integrarse en `docs/tareas/` |
| `diseno/` | Entregas de diseño para revisión técnica |
| `arquitectura/` | Hipótesis técnicas; ninguna está aprobada |
| `plataformas/` | Una nota por plataforma o sistema |
| `piloto-facturas/` | Exploración de facturas (T7) con datos ficticios |
| `referencias/` | Fuentes externas y lectura de las guías recibidas |
| `plantillas/` | Plantillas de notas |

## Archivo: guía de lectura de T4 para la revisión técnica

> **Vigencia (2026-12-23).** Histórico. Es la guía del 11 al 15 de diciembre, cuando T4 iba primero. Se conserva por sus enlaces a los tableros de FigJam.

| Pregunta de revisión | Dónde encontrar la respuesta |
|---|---|
| ¿Qué se propone automatizar y cómo se comprueba cada resultado? | [Propuesta por proceso](arquitectura/propuesta-automatizacion-finanzas.md) · [Once flujos para revisión en FigJam](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=43-1867) |
| ¿Qué trabajo llega, quién lo hace y cuál es la salida? | [Panorama de procesos](arquitectura/panorama-operativo-finanzas.md) · [Índice visual de FigJam](https://www.figma.com/board/b5IrfLTJXozYC9qRWCoFkE?node-id=11-740) · [Mapa de dependencias](https://www.figma.com/board/b5IrfLTJXozYC9qRWCoFkE?node-id=10-527) |
| ¿De qué entidad, documento o parte de la sesión procede una regla? | [Inventario de las cuatro guías](referencias/lectura-finanzas-daniel.md) · [Levantamiento del ticket](../docs/02-entendimiento/IFCORE-619-levantamiento.md) |
| ¿Qué está documentado para T4 y qué sigue en discusión? | [Proceso, datos, reglas y controles](modelos/t4-borradores.md) · [Contraste con las guías recibidas](modelos/t4-lectura-operativa.md) · [Recorrido actual en FigJam](https://www.figma.com/board/b5IrfLTJXozYC9qRWCoFkE?node-id=8-378) |
| ¿Qué solución se propone y bajo qué condiciones sería viable? | [Resumen para Fabián](diseno/2026-12-11-agente-finanzas/resumen-para-fabian.md) · [Tecnología por operación](arquitectura/t4-tecnologia-por-operacion.md) · [Evaluación y ajustes pedidos](../docs/04-propuesta-agentica/viabilidad/2026-12-11-diseno-agente-finanzas.md) |
| ¿Cómo se comprueba antes de delegar la operación? | [Extracto ficticio en FigJam](https://www.figma.com/board/b5IrfLTJXozYC9qRWCoFkE?node-id=9-450) · [Contrato y pruebas de T4](arquitectura/contrato-y-pruebas-t4.md) · [Preguntas y responsables](../docs/01-contexto/preguntas-abiertas.md) |

**Un caso que une las piezas:** un cargo contabilizado antes del corte que llega en un extracto posterior.

| Etapa | Cargo contabilizado antes del corte que llega en un extracto posterior |
|---|---|
| Evidencia · Explícito | La guía de la LLC combina fecha de contabilización y comprobación contra el libro. **Inferido:** un cargo puede quedar fuera por fecha aunque falte en Excel. [Lectura de T4, S04 líneas 78–80](modelos/t4-lectura-operativa.md) |
| Decisión de negocio · Por confirmar | Daniel contrasta un caso ficticio y señala qué resultado espera en el libro y en el informe. La forma de recuperar un movimiento tardío sigue abierta. [Levantamiento, E-6](../docs/02-entendimiento/IFCORE-619-levantamiento.md) |
| Diseño · Inferido | Conservar el cargo como excepción identificable y permitir que el resto del lote avance si la política lo admite. El informe distingue lote procesado de cargo conciliado. [Ejemplo visual](https://www.figma.com/board/b5IrfLTJXozYC9qRWCoFkE?node-id=9-450) |
| Prueba · Inferido | Usar el libro inicial y un extracto ficticio con un cargo nuevo, uno repetido y uno tardío. Comparar cada destino con el resultado acordado y repetir el lote para comprobar que no se duplica el efecto. [Contrato de pruebas](arquitectura/contrato-y-pruebas-t4.md) |
| Integración · Por confirmar | Fabián verifica qué ofrece el conector existente del ERP, los permisos, la equivalencia con el extracto y el destino autorizado. Estos resultados orientan la vía de entrada del piloto operativo. [Revisión técnica, acceso e integración](../docs/04-propuesta-agentica/viabilidad/2026-12-11-diseno-agente-finanzas.md) |
