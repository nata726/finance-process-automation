---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Plan de implementación y validación por incrementos

**Inferido:** este plan prepara una construcción revisable. Hoy se entrega documentación. El paso a construcción sigue la metodología; los experimentos sintéticos se acotan y no equivalen a aceptación de Finanzas. Fuentes D1–D3 y R1–R4 del [registro](fuentes-y-trazabilidad.md).

La [vista corta](primer-ensayo.md) delimita el primer montaje: las ampliaciones no se despliegan a la vez.

## Incrementos

| Etapa | Qué se prepara o implementaría | Evidencia de salida | Condición | Etiqueta y fuente |
| --- | --- | --- | --- | --- |
| A. Cerrar entendimiento | Recibir estructura de MD, CSV y Excel; confirmar reglas y acceso de lectura al módulo/MCP según P-05 | Modelos revisados y trazabilidad | Daniel y responsables validan según metodología | Explícito documental, D2–D3 |
| B. Núcleo ficticio | Contratos, normalización, reglas demostrativas, copia y diario de efectos | Casos repetibles y controles del archivo | Entorno sintético acotado | Inferido, R4 |
| C. Persistencia y harness | Objetivo, lotes, pausa, create_agent, skill de solo lectura y tools | Reinicio y límites comprobados | Versiones fijadas, sin permisos generales | Inferido, R1–R3 |
| D. Revisión y memoria | Simular respuesta autenticada; recuperar revisión; consultar memoria preparada | Rechazo sin escritura, aprobación vigente y aislamiento | Sin promociones automáticas de reglas | Inferido, R2–R4 |
| E. Navegador ficticio | Playwright, entrega de sesión simulada y descarga | Origen permitido, archivo verificado y paro ante cambio | Sin cuentas reales | Inferido, D1, D5, R5 |
| F. RAG comparado | Índice con documentación ficticia aprobada | Comparación contra búsqueda exacta | Política de datos y métricas acordadas | Inferido, R4–R5 |
| G. Canal y operación | Adaptador de revisión, alertas y restauración | Validación de identidad, respaldo y responsable | Entorno y proveedores autorizados | Inferido, D1, D3 |
| H. Datos reales supervisados | Reproducir casos reservados y probar sin afectar originales | Aceptación independiente y registro por el flujo vigente | Permisos y modelo validados antes | Explícito en fases; detalle Inferido, D2 |
| I. Integración y ampliación | ERP y después T6/T9, cada uno con sus modelos | Contratos y pruebas específicos | No duplicar al equipo técnico | Inferido, D1, D3 |

**Por confirmar:** responsables de ejecución, versiones instaladas, plazos, umbrales y costo. No se estiman sin evidencia.

## Pruebas mínimas propuestas

Cada caso es **Inferido**, derivado del contrato R4, de D1 y de la comparación R1; los resultados están **Por confirmar**.

| Prueba | Qué debe observarse |
| --- | --- |
| Lote conocido y ambiguo | Resultado determinista del código y pendientes explícitos, sin categoría inventada |
| Corte y duplicados | Casos tardíos y movimientos parecidos no se pierden por una identidad simplificada |
| Rechazo | El destino original no cambia; se conserva revisión y motivo |
| Aprobación vigente | Solo se publican filas y versión aprobadas, con evidencia |
| Aprobación obsoleta | Cambiar entrada, original, reglas, skill/instrucciones o modelo invalida la revisión afectada y vuelve a modo sombra antes de escribir |
| Reinicio durante espera | Se recuperan el lote y su revisión, sin otra solicitud duplicada |
| Exclusión por libro | Dos trabajos dirigidos al mismo destino no publican sobre la misma versión sin detectar el conflicto |
| Caída después de escribir | Conciliación del efecto; no repetición ciega |
| Pausa del objetivo | Otro evento no reinicia el trabajo ni habilita escritura |
| Memoria entre lotes | Solo contexto aprobado del alcance correcto; conflictos se revisan |
| Inyección y permisos | Texto en CSV, documentos o memoria no amplía herramientas ni autoridad |
| Límite agotado | Estado pendiente o fallido identificado; no informe de éxito |
| Navegación | Dominio externo bloqueado, sesión vencida pendiente y cambio de página que detiene |
| Integridad del Excel | Conservación y recálculo según motor requerido; reconciliación de resultados |
| Falla de entrega | Informe pendiente de entrega sin duplicar la publicación |

## Pruebas del objetivo automático

**Inferido:** después de validar el modo supervisado, comprobar que un caso cubierto por una política vigente termina sin aprobación individual; una excepción no escribe; revocar la política o cambiar versiones bloquea el efecto; reinicios, concurrencia y entrega no duplican; la memoria no cambia el alcance. Un conjunto solo se publica parcialmente si su contrato lo permite. Fuente: [operación automática](operacion-automatica.md), D2 y R4. Resultados Por confirmar.

## Qué medir

**Inferido:** integridad del archivo, efectos no autorizados o duplicados, trazabilidad por fila, validez de evidencia, errores/abstenciones, revisión humana requerida, llamadas a modelo/tools y duración. Medir el efecto de memoria/RAG sobre un conjunto reservado sin contaminarlo. Fuentes: D2, R1, R4.

**Inferido:** fijar primero los criterios obligatorios y los umbrales de calidad. Una reducción de duración no compensa una escritura no autorizada. Para comparar harnesses, usar el mismo modelo, archivos, skill, contratos y alcance; auditar las tools efectivas de cada configuración. Fuente: R1.

## Dependencias que se remiten al registro oficial

| Quién aporta o valida | Dependencia existente | Qué desbloquea | Estado y fuente |
| --- | --- | --- | --- |
| Daniel | E-1–E-8, E-12–E-13 | Reglas, formatos, casos, fórmulas y dependencias | Por confirmar, D3 |
| Fabián | P-05/P-33, E-11/E-14 y P-29/P-04 | Destino, integración, infraestructura y no duplicación | Por confirmar, D3 |
| Responsables de datos y accesos | P-03/P-30/P-32/P-33 | Proveedores, cuentas, vía autorizada y extracto requerido | Por confirmar, D1, D3, D5 |
| Responsables del proceso y operación | Umbrales, suplencias y mantenimiento | Autonomía inicial, recuperación y continuidad | Por confirmar, D2–D3 |

**Explícito sobre esta entrega:** ninguna casilla de prueba se da por aprobada; no se habilita una cuenta ni se crea una programación real.
