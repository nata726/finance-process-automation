---
fecha: 2026-12-10
tipo: indice
estado: borrador
vigencia: vigente
---

# Pendientes para la documentación

> **Vigencia (2026-12-23).** Vigente: la lista sigue abierta. Las filas son del 10 al 16 de diciembre, anteriores al orden de trabajo del 2026-12-22; al revisarlas, contrastarlas con el [inicio](../docs/00-inicio.md).

Hallazgos de la investigación que deberían cambiar algo en `docs/`: una decisión, una pregunta abierta, el inventario o la bitácora. Cada uno se revisa y entra por pull request.

| Fecha | Qué cambiar | Dónde | Fuente | Estado |
|---|---|---|---|---|
| 2026-12-10 | Registrar, si Natalia lo confirma, las decisiones de la exploración de facturas (T7): Playwright como único ejecutor del navegador; n8n para iniciar y LangGraph para conducir, con harness; primero cuentas y documentos ficticios, después una cuenta real supervisada; lectura de correo en una fase futura; Hermes fuera del alcance activo | Bitácora | Notas de la investigación, «Decisiones» (2026-12-10) | Por confirmar con Natalia |
| 2026-12-10 | Registrar la decisión de usar Obsidian y GitHub, en un solo repositorio, para notas, diagramas e investigación | Bitácora | Decisión de Natalia, 2026-12-10 | Por registrar |
| 2026-12-10 | Preguntas para Fabián que faltan o amplían P-20 y P-29: el entorno autorizado del ERP y las herramientas MCP que existen; autenticación, roles y organizaciones; dónde se guardan secretos, sesiones, evidencias e informes; quién administra la ejecución, las alertas, la retención y las revocaciones | Preguntas abiertas | Notas de la investigación, «Preguntas para Daniel y Fabián» | Por revisar |
| 2026-12-10 | Preguntas para Daniel sobre T7: qué portal y producto usa, de qué organización y titular es cada cuenta, qué documento recibe (factura, recibo o confirmación) y cómo se ve un resultado correcto | Preguntas abiertas | Ídem | Por revisar |
| 2026-12-10 | Confirmar qué es «Conceptos de Abad», que quedó fuera del repositorio porque podría venir de otro proyecto | — | Notas de la investigación | Por confirmar con Natalia |


## Entrega de modelos e investigación del 2026-12-10

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Revisar los cuatro borradores T4 y confirmar reglas exactas de MD, columnas y fórmulas antes de validación | Levantamiento y registro de validación | [Borradores](archivo/modelos/t4-borradores.md), con marcas S por fila | Por confirmar con Daniel; borrador |
| Confirmar la frontera de RC-6, propia del informe sin recibos, y su relación con T4 | Modelos y preguntas pertinentes | [Reglas T4](archivo/modelos/t4-reglas.md), [S 04:19] | Inferido como cuestión de alcance |
| Incorporar la restricción contractual de acceso automatizado a Expedia y verificar vía autorizada | Restricciones y preguntas | [Investigación de Expedia](archivo/plataformas/acceso-reservas-expedia.md), fuente oficial de términos | Explícito en el sitio consultado; aplicación a la cuenta Por confirmar |
| Confirmar rol y elegibilidad de acceso a cada programa empresarial de fidelidad | Preguntas de accesos | [Investigación de fidelidad](archivo/plataformas/acceso-programas-fidelidad.md) | Por confirmar para la empresa |
| Contrastar la igualdad de abono del caso observado con reembolsos parciales, créditos y jurisdicción | Modelo T9 y controles | [Investigación de reembolsos](archivo/referencias/conciliacion-reembolsos-vuelos.md), [S 47:31] y fuentes oficiales | Inferido; no cambia la regla observada sin validación |

## Investigación de viabilidad de T4 del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Revisar una arquitectura mínima por incrementos; mantener separados laboratorio sintético, aceptación supervisada y operación real | Requisitos y diseño de T4, cuando corresponda por metodología | [Viabilidad](archivo/arquitectura/viabilidad-tecnica-t4.md) y [contrato](archivo/arquitectura/contrato-y-pruebas-t4.md) | Inferido; pendiente de revisión, sin decisión aprobada |
| Ampliar la dependencia E-5 del levantamiento para distinguir conservación de fórmulas, actualización de referencias y recálculo con motor autorizado | Levantamiento y preguntas existentes del Excel | [Evidencia técnica](archivo/referencias/evidencia-tecnica-t4.md), F17–F20; [S 15:06–15:28] | Explícito en los límites de las bibliotecas; solución Por confirmar |
| Contrastar el diseño propuesto con las dependencias existentes de formatos, reglas, destino y frontera del ERP antes de implementar | E-1 a E-8, E-11 a E-14; criterios de la metodología | [Contrato y pruebas](archivo/arquitectura/contrato-y-pruebas-t4.md); [levantamiento](../docs/02-entendimiento/IFCORE-619-levantamiento.md) | Por confirmar; no se crea otro registro de decisiones o preguntas |

## Exploración de persistencia del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Revisar el objetivo duradero, los eventos, la pausa y la continuidad entre lotes como extensión del trabajador T4 | Propuesta agéntica y revisión formal de viabilidad cuando corresponda | [Arquitectura persistente](archivo/arquitectura/agente-persistente-t4.md); criterios de viabilidad existentes | Inferido; pendiente, sin ampliar autonomía |
| Contrastar entorno administrado y runtime propio, incluida identidad, disponibilidad, compatibilidad y tratamiento de datos | Dependencias operativas y E-14 del levantamiento | [Revisión de la referencia](archivo/referencias/revision-persistent-agent.md), documentación oficial y revisión fijada del código | Por confirmar con el equipo técnico; no se desplegó la referencia |

## Investigación de harness y tools del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Revisar la recomendación comparada de create_agent para T4, conservando una skill por tarea y las seis piezas de la arquitectura mínima; precisar que registrar se ejecuta desde el flujo tras la aprobación | Arquitectura mínima y criterios de diseño de T4, cuando corresponda | [Comparación de harnesses](archivo/arquitectura/comparacion-deep-agents-create-agent-t4.md), [harness y tools](archivo/arquitectura/harness-y-tools-t4.md), contrato y metodología existentes | Inferido; ajuste propuesto, pendiente de revisión y ensayo comparativo |
| Contrastar límites de llamadas, permisos por defecto, contexto, memoria y pruebas de reinicio al fijar runtime y versiones | Dependencias operativas y revisión técnica existente | [Mapa oficial](archivo/referencias/mapa-documentacion-langchain.md), L06–L07, L11, L19–L21 y L23–L29 | Por confirmar; lectura documental sin instalación ni prueba de ejecución |

## Entrega consolidada de Finanzas del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Revisar la arquitectura persistente consolidada, sus capas de memoria, el recorrido de T4 y la frontera de publicación; contrastar los ajustes de harness y navegador con la arquitectura mínima y el acceso prioritario al módulo/MCP señalado en P-05 | Propuesta y revisión formal de diseño cuando corresponda; dependencias existentes del levantamiento | [Entrega para revisión](archivo/diseno/2026-12-11-agente-finanzas/leeme.md), fuentes y plan de validación | Inferido; hipótesis documental, sin nuevas aprobaciones ni pruebas ejecutadas |

## Objetivo automático de T4 del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Contrastar el objetivo de Natalia de ejecución automática para casos autorizados con la aprobación por lote del piloto; definir política revocable, capacidad escritora acotada, degradación y tratamiento de excepciones | Arquitectura mínima, autonomía y control de T4 cuando corresponda por metodología | [Operación automática](archivo/diseno/2026-12-11-agente-finanzas/operacion-automatica.md), solicitud de Natalia y metodología vigente | Explícito en el objetivo; diseño Inferido, sin activar escrituras ni cuentas |

## Precisión de herramientas y controles de T4 del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Revisar la correspondencia entre mecanismos y herramientas: contratos, cálculo decimal, autorización en servicio, publicación, recálculo y operación; mantener las decisiones comerciales e infraestructura sujetas a las dependencias existentes | Diseño y revisión técnica de T4 cuando corresponda | [Herramientas y controles](archivo/diseno/2026-12-11-agente-finanzas/herramientas-y-controles.md), fuentes H1–H10 y objetivo automático | Inferido; candidatos documentados, sin instalaciones ni pruebas de integración |

## Contraste de las guías financieras recibidas

| Qué revisar | Respaldo | Estado |
|---|---|---|
| Registrar la recepción de las guías y distinguir la configuración vigente de la LLC, las variantes de otras entidades y las dependencias aún ausentes. Revisar E-1 a E-8 y E-11 a E-14 con sus responsables. Mantener T6 y T9 pendientes de evidencia específica. | [Lectura de los insumos](archivo/referencias/lectura-finanzas-daniel.md), [contraste T4](archivo/modelos/t4-lectura-operativa.md) y [prueba propuesta](archivo/arquitectura/t4-tecnologia-por-operacion.md) | Inferido como actualización del levantamiento; aplicación y cierre Por confirmar. |

## Revisión del informe y las fichas del 14 de diciembre de 2026

| Qué revisar | Respaldo | Estado |
|---|---|---|
| **T6 y T9 ya tienen modelo.** El anexo C y la bóveda coinciden. Cada expediente incluye el entendimiento y el modelo del proceso actual. | [Informe](../docs/archivo/02-entendimiento/IFCORE-619-informe-de-procesos.md), anexo C · [Modelo T6](../docs/procesos/4-puntos-de-fidelidad/2-modelo.md) · [Modelo T9](../docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md) · [Bitácora del 14 de diciembre](../docs/00-bitacora.md) | **Explícito.** Ambos modelos son borradores de fase 1. **Por confirmar.** Validación de Daniel en la sección 11 de [T6](../docs/procesos/4-puntos-de-fidelidad/1-entendimiento.md) y [T9](../docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md). |
| Revisar los enlaces locales del PDF del informe original antes de distribuirlo. Conservar los enlaces relativos a los modelos en la bóveda. | [Informe](../docs/archivo/02-entendimiento/IFCORE-619-informe-de-procesos.md), anexo C · PDF original del 14 de diciembre, p. 18 | **Por confirmar.** Verificar los destinos en la versión de entrega. |
| Valorar como entrada de revisión la sección 14 del tablero del informe. Enlaza el proceso actual, las herramientas y los once flujos individuales propuestos. | [Propuesta](archivo/arquitectura/propuesta-automatizacion-finanzas.md) · [FigJam](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=43-1867) | Inferido como recomendación. Por confirmar la validación de cada tarea. |

### Ajustes para mantener una sola propuesta ante Fabián

**Inferido · revisión de coherencia.** Los siguientes ajustes se proponen para la próxima edición de la documentación. La [propuesta de automatización](archivo/arquitectura/propuesta-automatizacion-finanzas.md) distingue el flujo actual de las condiciones del ensayo. Las preguntas y validaciones siguen en sus expedientes.

| Punto de revisión | Ajuste propuesto · Inferido | Evidencia |
|---|---|---|
| T6 · acceso y resultado | En el diagrama, esperar acceso efectivo antes de consultar. Separar falta de acceso, acreditación pendiente y actividad sin puntos visibles. El rótulo «chequeado o sin puntos» del informe puede provocar una alerta prematura. | [Informe](../docs/archivo/02-entendimiento/IFCORE-619-informe-de-procesos.md), §5.2 · [Modelo T6](../docs/procesos/4-puntos-de-fidelidad/2-modelo.md), §§1 y 3.3, R-T6-20 a R-T6-23 y H-T6-15 |
| T6 · alcance y cancelación | C-T6-06 debería exigir confirmar que el cargo no es pasaje antes de descartarlo. Revisar H-T6-19 porque R-T6-04 ya excluye vuelos cancelados. La cancelación por parte del comprador se deriva a T9 y los cambios de la aerolínea quedan para Daniel. | [Modelo T6](../docs/procesos/4-puntos-de-fidelidad/2-modelo.md), R-T6-01, R-T6-02, R-T6-04, R-T6-05, H-T6-19 y C-T6-16 · [Modelo T9](../docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md), R-T9-002 |
| T9 · fuente y cierre | En el resumen usar «vista de movimientos por confirmar». Usar la coincidencia de importes para localizar posibles abonos. Antes de cerrar, verificar que el abono corresponde al caso y que no se utilizó en otra devolución. Daniel confirma la conciliación. Separar la etiqueta «refund» del ERP de un abono comprobado. | [Informe](../docs/archivo/02-entendimiento/IFCORE-619-informe-de-procesos.md), §5.3 · [Modelo T9](../docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md), K-4, K-5, S-T9-02, C-13 y §4.3 · [Herramientas por proceso](../docs/archivo/04-propuesta-agentica/herramientas-por-proceso.md), T9 |
| T9 · excepciones | Evaluar «no comparable» en R-T9-103 solo si hay abono. Sin abono y sin crédito comunicado, conservar el pendiente. Si se comunica crédito de viaje, enviarlo a revisión aunque no exista abono. Un aviso repetido debe contrastarse con el caso abierto. | [Modelo T9](../docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md), R-T9-003, R-T9-102 a R-T9-106 y HS-01 |
| T9 · autoridad sobre plazos | Ajustado en la ficha de FigJam y en la página 4 de la propuesta del 15 de diciembre. Daniel describe la práctica y Miki aprueba el plazo y la tolerancia. Los reclamos quedan fuera de la automatización. | [Ficha T9 en FigJam](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=44-1895) · [Modelo T9](../docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md), U-T9-01, U-T9-02 y C-11 |
| T6 y T9 · estado editorial | Retirar en ambos avisos iniciales la indicación de que falta anotar el adelanto de los modelos. La bitácora ya recoge esa decisión. Mantener la validación abierta. | [Modelo T6](../docs/procesos/4-puntos-de-fidelidad/2-modelo.md) y [Modelo T9](../docs/procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md), aviso inicial · [Bitácora del 14 de diciembre](../docs/00-bitacora.md) |
| Alcance local y dependencias de TI | **Explícito.** Fabián plantea iniciar los flujos de archivos en el escritorio. Los cargos de tarjeta siguen pendientes de exposición por MCP. **Inferido.** Las fichas de presentación ya distinguen T4 local, T9 condicionado al archivo y T6 con TI. **Por confirmar.** Contrastar P-05 y E-14 con la versión vigente antes de editar documentos comunes. | Orientación de Fabián compartida por Natalia el 15 dic 2026 · [Revisión técnica](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=53-1921) · [Orden por dificultad](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=56-1906) · [Propuesta](archivo/arquitectura/propuesta-automatizacion-finanzas.md) |

## Autonomía por proceso y evidencia del 15 de diciembre de 2026

| Elemento | Propuesta para revisión | Fuente y estado |
|---|---|---|
| Contraste de pruebas | Distinguir el resultado de pausa y reanudación de la prueba de Excel que requiere el libro ficticio. Reflejar la fecha de cada evidencia cuando el equipo integre su revisión. | **Explícito** en las salidas revisadas del 15 de diciembre y el [contraste de pruebas](https://www.figma.com/board/Whoif5XJxvSwXEHAqodZMZ?node-id=1-6). **Por confirmar** la incorporación al dictamen. |
| Autonomía de T4 | Evaluar la autorización previa por clase después de la validación supervisada. Definir suplencia, cambio de versión, cierre parcial y condiciones para regresar a revisión. Separar libro de trabajo y maestro. | **Inferido** del objetivo de Natalia del 15 de diciembre y la [metodología de autonomía](archivo/arquitectura/metodologia-autonomia-finanzas.md). **Por confirmar** con Daniel, Miki y Fabián según [P-13, P-19, P-38 y P-41](../docs/01-contexto/preguntas-abiertas.md). |


## Ensayo comparativo de T4 solicitado el 16 de diciembre de 2026

**Explícito · solicitud de Natalia.** Preparar la prueba de concepto de Hermes con datos ficticios y compararla con LangGraph. **Inferido · propuesta para revisión.** Incorporar el [diseño](archivo/arquitectura/poc-hermes-t4.md), los [criterios de evaluación](archivo/arquitectura/poc-hermes-t4-evaluacion.md) y la [investigación oficial y comunitaria](archivo/referencias/hermes-t4-documentacion-y-reddit.md) como un ensayo alternativo. No hay instalación ni resultados ejecutados. El núcleo, las reglas y las herramientas se mantienen reutilizables. **Por confirmar.** Versión, modelo, presupuesto, recálculo y decisión después de medir. La documentación canónica conserva su estado hasta revisión.


## Trazabilidad por cuenta · 2026-12-31

**Propuesto para revisión.** Contrastar el [diseño por cuenta](diseno/2026-12-31-trazabilidad-por-cuenta.md) con el [recorrido documentado](../docs/05-orquestacion/recorrido-de-una-cuenta.md). Distinguir corridas, inicios de sesión y accesos comprobados. Validar el aislamiento por compañía y proveedor, la recuperación de entregas sin acuse y el aviso de cierre a las dos pestañas de seguimiento. Resolver permisos y retención antes de habilitar la agenda. Pendiente de dictamen técnico y validación operativa.
