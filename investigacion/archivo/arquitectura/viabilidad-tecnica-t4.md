---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Viabilidad técnica de T4 y arquitectura mínima

## Pregunta

¿Cómo automatizar progresivamente T4 con controles verificables, conservando lo que ya funciona y sin depender de todas las tecnologías investigadas?

## Respuesta corta

**Inferido — hipótesis de diseño:** T4 tiene un camino técnicamente viable para un laboratorio sintético y una asistencia supervisada. La operación real, autónoma y continua sigue **Por confirmar**. Esta conclusión se apoya en las capacidades y limitaciones de [las fuentes técnicas](../referencias/evidencia-tecnica-t4.md), no en pruebas de rendimiento ejecutadas aquí.

El producto propuesto es un procesador controlado de CSV e historial que prepara un borrador de categorización y un informe verificable. LangGraph conduce; herramientas programadas validan y calculan; el modelo comienza explicando casos ambiguos. Una propuesta de categoría generada por el modelo sería un experimento posterior, sujeto a revisión del alcance. Playwright queda como adaptador de adquisición. Pinecone se evalúa como recuperación opcional, sin convertirse en la fuente de verdad de las reglas.

**Explícito documental:** el [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md) sigue en entendimiento; los modelos actuales y sus validaciones pertenecen a la [metodología](../../../docs/00-metodologia.md). Esta investigación no aprueba el diseño ni acredita aceptación de Finanzas.

## Punto de partida y límites

| Evidencia del proceso | Implicación para investigar | Fuente y etiqueta |
| --- | --- | --- |
| Daniel descarga CSV e inicia el proyecto | Empezar con archivos disponibles; el login bancario no es una condición del primer laboratorio | [Observación](../../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md), [S 09:49], [S 10:48], [S 11:02] — Explícito; implicación Inferida |
| Se incorporan movimientos posteriores al corte y se reutiliza el historial | Reproducir y probar primero esas reglas; un corte de fecha no demuestra deduplicación general | Observación, [S 12:13], [S 12:34–12:49]; [reglas](../modelos/t4-reglas.md) — Explícito; garantía adicional Por confirmar |
| Daniel revisa y corrige; existen ambigüedades | Mantener revisión y medir correcciones antes de aumentar autonomía | Observación, [S 13:43], [S 16:17–16:46] — Explícito |
| El Excel alimenta otros resultados mediante fórmulas | La compatibilidad del libro y el recálculo son condiciones de aceptación independientes | Observación, [S 15:06–15:28]; fuentes F17–F20 de la evidencia técnica — Explícito; condición propuesta Inferida |
| Se desea categorizar en ERP y exportar | Confirmar con Fabián el destino y la frontera con el módulo existente antes de construir otra aplicación | Observación, [S 14:29–14:48], [S 15:37]; levantamiento E-11, E-14 — Explícito; integración Por confirmar |

Los ocho pasos y sus excepciones permanecen en los [borradores T4](../modelos/t4-borradores.md); no se sustituyen ni se confunden con el laboratorio de facturas. La nómina sin detalle queda pendiente de explicación; no se infiere un reparto. RC-6 pertenece al informe relacionado sin recibos. **Explícito documental / Por confirmar en la implementación:** [reglas y controles](../modelos/t4-control.md), [S 04:19], [S 21:02], [S 23:37–24:17].

## Relación con la propuesta agéntica existente

**Explícito documental:** la [propuesta agéntica](../../../docs/archivo/04-propuesta-agentica/propuesta-agentica.md) organiza el trabajo completo por tareas y está marcada como hipótesis. Esta investigación se concentra en T4 y no reemplaza esa propuesta ni sus olas. Fuente D5 del registro técnico.

**Inferido:** los roles de [captura](../../../docs/archivo/04-propuesta-agentica/agentes/agente-de-captura.md), [categorización](../../../docs/archivo/04-propuesta-agentica/agentes/agente-categorizador.md) y [registro](../../../docs/archivo/04-propuesta-agentica/agentes/agente-de-registro.md) pueden implementarse como módulos o nodos del mismo proceso. Separar responsabilidades y permisos no exige desplegar un servicio o un bucle de modelo por cada rol.

**Explícito documental / Por confirmar para una ampliación:** la nota del categorizador limita inicialmente el modelo a describir casos ambiguos. La evaluación posterior de propuestas de categoría planteada aquí ampliaría ese alcance y necesita validación expresa; no se activa en el núcleo ni se presenta como acuerdo existente. Captura continúa sin login bancario y registro mantiene aprobación previa, empezando por una copia. Respaldo: D5 y los límites de las tres notas enlazadas.

## Arquitectura mínima propuesta

Toda elección de esta tabla es **Inferida**, para revisión técnica; su respaldo se detalla en [evidencia técnica](../referencias/evidencia-tecnica-t4.md).

| Pieza | Responsabilidad acotada | Cuándo incorporarla | Respaldo |
| --- | --- | --- | --- |
| Núcleo Python | Parseo, tipos, cortes, reglas exactas, conciliación, archivos e informe | Primer laboratorio | Metodología; F17–F19, F25 |
| LangGraph | Flujo explícito, estado persistente, pausas y recuperación | Laboratorio del conductor | F01–F04 |
| SQLite local | Checkpoints y registro de trabajos en estructuras separadas | Laboratorio con un trabajador | F02; no se extrapola a concurrencia productiva |
| LangChain | Adaptador de modelo, salida estructurada y recuperación | Cuando se evalúe la asistencia con modelo | F05, F07, F08; LangGraph no lo exige |
| Playwright en Python | Descargar de un portal ficticio mediante una función limitada | Después de estabilizar las entradas | F13–F16; MCP no es un requisito del núcleo |
| Pinecone | Buscar antecedentes documentales y ejemplos aprobados | Experimento de RAG con beneficio medido | F08–F12 |
| n8n | Iniciar trabajos y consultar su estado; sin replicar las reglas | Cuando el servicio sea repetible y recuperable | F22 |
| Registros locales depurados | Tiempos, errores, versiones y resultados de controles | Desde el primer laboratorio | Metodología; F03–F04 |
| Grafana o LangSmith | Supervisión adicional según necesidad y tratamiento autorizado de datos | Posterior al núcleo; evitar duplicación sin propósito | F23–F24 |

**Inferido:** comparar primero si el núcleo puede integrarse al flujo existente. Una aplicación externa se justifica si aporta ejecución recuperable, herramientas reutilizables o integración al ERP que el flujo actual no pueda cubrir con menor esfuerzo. Fuente: restricciones R3, R5 y R8 de [restricciones y criterios](../../../docs/03-restricciones-y-riesgos/restricciones-y-criterios.md).

**Inferido — límite del alcance:** un proceso local y un trabajador por libro bastan para la prueba; no se proponen microservicios, una plataforma de múltiples agentes ni un planificador autónomo general. Firecrawl queda para una fase documental posterior y Chainlit no forma parte del diseño. Ninguno es dependencia de T4. Respaldo del alcance: proceso observado y contrato de laboratorio.

## Flujo lógico propuesto

**Inferido:** el diagrama representa un diseño futuro, no la implementación existente. El tramo discontinuo de sugerencias solo se activa durante la evaluación con modelo; el flujo básico funciona con reglas y revisión manual. Respaldo: F01–F08 y [contrato](contrato-y-pruebas-t4.md).

```mermaid
flowchart TB
    entrada["CSV e historial ficticios"]
    validar["Validar entradas y fijar versiones"]
    calcular["Aplicar cortes, identidad y reglas exactas"]
    preparar["Preparar borrador y pendientes"]
    comprobar["Comprobar cambios e integridad"]
    revisar["Revisión humana del borrador"]
    publicar["Revalidar entradas y publicar copia"]
    informar["Informe con evidencia y límites"]
    recuperar["Recuperación opcional en Pinecone"]
    proponer["Propuesta del modelo con fuentes"]
    bloquear["Detener y registrar causa"]

    entrada --> validar --> calcular --> preparar --> comprobar
    comprobar -->|"Correcto"| revisar --> publicar --> informar
    comprobar -->|"Falla"| bloquear
    validar -->|"Falla"| bloquear
    calcular -.->|"Caso pendiente"| recuperar
    recuperar -.-> proponer
    proponer -.-> preparar
```

**Inferido:** el harness vive en el servicio y las herramientas, no solo en el prompt. Controla rutas autorizadas, identidad del trabajo, versiones, permisos, concurrencia, límites, evidencia y publicación. Los datos de una página o del RAG nunca autorizan nuevas acciones. Respaldo: F03, F07, F16, F21.

## Dónde está la viabilidad y dónde falta evidencia

| Dimensión | Dictamen provisional | Condición para avanzar | Etiqueta y respaldo |
| --- | --- | --- | --- |
| Procesamiento sintético de archivos | Camino de implementación disponible; aún no probado para T4 | Pruebas del contrato con resultados esperados independientes | Inferido, F17–F19, F25 |
| Asistencia del modelo | Técnicamente integrable; utilidad no demostrada | Superar la referencia sin modelo sin aumentar errores peligrosos ni revisión total | Por confirmar, F05, metodología |
| Recuperación con Pinecone | Integración documentada; necesidad no demostrada | Recuperar evidencia correcta y mejorar frente a una búsqueda exacta o contexto pequeño | Explícito en F08–F10; beneficio Por confirmar |
| Integridad y recálculo del Excel real | Condicionado al libro y al motor elegido | Inventario estructural autorizado y prueba de dependencias y resultados calculados | Por confirmar, levantamiento E-5 y F17–F20 |
| Obtención desde portales reales | Condicionada por plataforma y autorización | Permisos, titularidad, sesión, disponibilidad y condiciones del portal verificados | Por confirmar, levantamiento P-26, P-28; F14–F16 |
| Trabajo mientras Daniel no está | Posible solo dentro de una autonomía y un entorno definidos | Host disponible, recuperación probada y responsable de intervención | Inferido, F02–F04; frecuencia en E-8 Por confirmar |
| Integración al ERP y entrega del informe | Sin contrato confirmado | Revisar interfaz, roles, destino y mecanismo de entrega con Fabián | Por confirmar, E-11, E-13, E-14 y R5 |
| Viabilidad económica | Sin estimación defendible aún | Medir carga, revisión humana, consumo y mantenimiento con tarifas vigentes | Por confirmar, metodología y F12 |

**Inferido:** el primer informe será un artefacto local revisable. Disponer de una API de modelo, de MCP o de una suscripción de usuario no demuestra que podamos insertar informes en una conversación o proyecto de la plataforma existente. Ese canal requiere su propio contrato y prueba.

## Orden de trabajo propuesto

1. **Contrato sintético:** acordar ejemplos, resultado esperado y reglas ficticias. No presentar ese contrato como estructura del Excel real.
2. **Núcleo verificable:** archivos, reglas, borrador e informe; separar conservación de fórmulas de recálculo.
3. **Conductor recuperable:** pausas, reanudación, bloqueo por libro y reconciliación de efectos.
4. **Asistencia evaluada:** modelo con salida estructurada; después Pinecone contra una referencia sencilla.
5. **Adquisición y operación:** Playwright en portal ficticio; luego, si se aprueba, n8n y observabilidad ajustados al entorno.

**Inferido:** cada etapa avanza por evidencia, no por incorporar una herramienta. Es una secuencia para laboratorio; las condiciones de paso a datos reales siguen siendo las de la metodología. El detalle de pruebas y entregables está en [contrato y pruebas](contrato-y-pruebas-t4.md).

## Documentación y revisión

- [Evidencia técnica y límites](../referencias/evidencia-tecnica-t4.md): fuentes oficiales consultadas y lo que no demuestran.
- [Contrato y pruebas](contrato-y-pruebas-t4.md): comportamiento propuesto que debe revisar quien implemente.
- [Borradores del proceso actual](../modelos/t4-borradores.md): referencia documental de T4.
- [Pendientes para documentación](../../pendientes-para-documentacion.md): propuestas de integración, sin editar decisiones, preguntas ni bitácora en esta investigación.

**Por confirmar:** no se ha auditado aquí el código del laboratorio de facturas para reutilizarlo, instalado dependencias, ejecutado T4, probado cuentas ni medido rendimiento. No se declara aprobada ninguna tecnología para producción.

## Boceto para presentación

Ver [propuesta breve](boceto-propuesta-t4.md) y [Canvas editable](boceto-t4.canvas). Inferido: resumen visual de esta hipótesis para preparar la revisión con Fabián, manteniendo visibles las dependencias pendientes de Daniel; no cambia las validaciones requeridas.
