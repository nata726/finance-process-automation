---
fecha: 2026-12-10
tipo: indice
estado: borrador
---

# Pendientes para la documentación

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
| Revisar los cuatro borradores T4 y confirmar reglas exactas de MD, columnas y fórmulas antes de validación | Levantamiento y registro de validación | [Borradores](modelos/t4-borradores.md), con marcas S por fila | Por confirmar con Daniel; borrador |
| Confirmar la frontera de RC-6, propia del informe sin recibos, y su relación con T4 | Modelos y preguntas pertinentes | [Reglas T4](modelos/t4-reglas.md), [S 04:19] | Inferido como cuestión de alcance |
| Incorporar la restricción contractual de acceso automatizado a Expedia y verificar vía autorizada | Restricciones y preguntas | [Investigación de Expedia](plataformas/acceso-reservas-expedia.md), fuente oficial de términos | Explícito en el sitio consultado; aplicación a la cuenta Por confirmar |
| Confirmar rol y elegibilidad de acceso a cada programa empresarial de fidelidad | Preguntas de accesos | [Investigación de fidelidad](plataformas/acceso-programas-fidelidad.md) | Por confirmar para la empresa |
| Contrastar la igualdad de abono del caso observado con reembolsos parciales, créditos y jurisdicción | Modelo T9 y controles | [Investigación de reembolsos](referencias/conciliacion-reembolsos-vuelos.md), [S 47:31] y fuentes oficiales | Inferido; no cambia la regla observada sin validación |

## Investigación de viabilidad de T4 del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Revisar una arquitectura mínima por incrementos; mantener separados laboratorio sintético, aceptación supervisada y operación real | Requisitos y diseño de T4, cuando corresponda por metodología | [Viabilidad](arquitectura/viabilidad-tecnica-t4.md) y [contrato](arquitectura/contrato-y-pruebas-t4.md) | Inferido; pendiente de revisión, sin decisión aprobada |
| Ampliar la dependencia E-5 del levantamiento para distinguir conservación de fórmulas, actualización de referencias y recálculo con motor autorizado | Levantamiento y preguntas existentes del Excel | [Evidencia técnica](referencias/evidencia-tecnica-t4.md), F17–F20; [S 15:06–15:28] | Explícito en los límites de las bibliotecas; solución Por confirmar |
| Contrastar el diseño propuesto con las dependencias existentes de formatos, reglas, destino y frontera del ERP antes de implementar | E-1 a E-8, E-11 a E-14; criterios de la metodología | [Contrato y pruebas](arquitectura/contrato-y-pruebas-t4.md); [levantamiento](../docs/02-entendimiento/IFCORE-619-levantamiento.md) | Por confirmar; no se crea otro registro de decisiones o preguntas |

## Exploración de persistencia del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Revisar el objetivo duradero, los eventos, la pausa y la continuidad entre lotes como extensión del trabajador T4 | Propuesta agéntica y revisión formal de viabilidad cuando corresponda | [Arquitectura persistente](arquitectura/agente-persistente-t4.md); criterios de viabilidad existentes | Inferido; pendiente, sin ampliar autonomía |
| Contrastar entorno administrado y runtime propio, incluida identidad, disponibilidad, compatibilidad y tratamiento de datos | Dependencias operativas y E-14 del levantamiento | [Revisión de la referencia](referencias/revision-persistent-agent.md), documentación oficial y revisión fijada del código | Por confirmar con el equipo técnico; no se desplegó la referencia |

## Investigación de harness y tools del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Revisar la recomendación comparada de create_agent para T4, conservando una skill por tarea y las seis piezas de la arquitectura mínima; precisar que registrar se ejecuta desde el flujo tras la aprobación | Arquitectura mínima y criterios de diseño de T4, cuando corresponda | [Comparación de harnesses](arquitectura/comparacion-deep-agents-create-agent-t4.md), [harness y tools](arquitectura/harness-y-tools-t4.md), contrato y metodología existentes | Inferido; ajuste propuesto, pendiente de revisión y ensayo comparativo |
| Contrastar límites de llamadas, permisos por defecto, contexto, memoria y pruebas de reinicio al fijar runtime y versiones | Dependencias operativas y revisión técnica existente | [Mapa oficial](referencias/mapa-documentacion-langchain.md), L06–L07, L11, L19–L21 y L23–L29 | Por confirmar; lectura documental sin instalación ni prueba de ejecución |

## Entrega consolidada de Finanzas del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Revisar la arquitectura persistente consolidada, sus capas de memoria, el recorrido de T4 y la frontera de publicación; contrastar los ajustes de harness y navegador con la arquitectura mínima y el acceso prioritario al módulo/MCP señalado en P-05 | Propuesta y revisión formal de diseño cuando corresponda; dependencias existentes del levantamiento | [Entrega para revisión](diseno/2026-12-11-agente-finanzas/leeme.md), fuentes y plan de validación | Inferido; hipótesis documental, sin nuevas aprobaciones ni pruebas ejecutadas |

## Objetivo automático de T4 del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Contrastar el objetivo de Natalia de ejecución automática para casos autorizados con la aprobación por lote del piloto; definir política revocable, capacidad escritora acotada, degradación y tratamiento de excepciones | Arquitectura mínima, autonomía y control de T4 cuando corresponda por metodología | [Operación automática](diseno/2026-12-11-agente-finanzas/operacion-automatica.md), solicitud de Natalia y metodología vigente | Explícito en el objetivo; diseño Inferido, sin activar escrituras ni cuentas |

## Precisión de herramientas y controles de T4 del 2026-12-11

| Qué proponer | Destino de referencia | Respaldo | Etiqueta y estado |
| --- | --- | --- | --- |
| Revisar la correspondencia entre mecanismos y herramientas: contratos, cálculo decimal, autorización en servicio, publicación, recálculo y operación; mantener las decisiones comerciales e infraestructura sujetas a las dependencias existentes | Diseño y revisión técnica de T4 cuando corresponda | [Herramientas y controles](diseno/2026-12-11-agente-finanzas/herramientas-y-controles.md), fuentes H1–H10 y objetivo automático | Inferido; candidatos documentados, sin instalaciones ni pruebas de integración |

## Contraste de las guías financieras recibidas

| Qué revisar | Respaldo | Estado |
|---|---|---|
| Registrar la recepción de las guías y distinguir la configuración vigente de la LLC, las variantes de otras entidades y las dependencias aún ausentes. Revisar E-1 a E-8 y E-11 a E-14 con sus responsables. Mantener T6 y T9 pendientes de evidencia específica. | [Lectura de los insumos](referencias/lectura-finanzas-daniel.md), [contraste T4](modelos/t4-lectura-operativa.md) y [prueba propuesta](arquitectura/t4-tecnologia-por-operacion.md) | Inferido como actualización del levantamiento; aplicación y cierre Por confirmar. |
