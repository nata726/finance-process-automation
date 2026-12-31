---
tipo: viabilidad
diseno: "Lectura directa de los gastos del ERP para el reporte de recibos pendientes"
tareas:
  - T10
agentes:
  - asistente de Finanzas
veredicto: viable-con-condiciones
fecha: "2026-12-30"
estado: borrador
vigencia: vigente
---

# Viabilidad: lectura directa de los gastos del ERP

**Diseño revisado:** el canal «lectura directa» del [modelo automatizado de recibos](../../procesos/1-recibos-pendientes/modelo-automatizado.md) · **Veredicto:** viable con condiciones, solo para el proceso 1 · **Estado:** borrador · **Validación:** pendiente del equipo de TI y del Project Manager

Se revisa con los [criterios de viabilidad](../criterios-de-viabilidad.md). Un diseño viable sigue siendo una hipótesis hasta que el modelo de su tarea esté validado.

## Resumen

- El equipo de TI avisó el 2026-12-30 que el MCP del ERP ya tiene una lectura de gastos, en el entorno de desarrollo y de solo lectura. — Explícito (aviso del equipo de TI)
- La lectura que sirve es la **lista de gastos para Finanzas**, integrada el 2026-12-29: todos los gastos de una organización, con titular y estado del recibo. Cubre casi todo lo que pide el reporte de recibos pendientes. — Explícito (código)
- **Veredicto:** viable con condiciones para el proceso 1. Para los otros cinco procesos no es la fuente principal.

**De dónde sale.** Del código del servidor MCP y del ERP, en su rama de desarrollo, leído el 2026-12-30. No se ejecutó ninguna consulta ni se vieron datos. Lo marcado «Explícito (código)» describe lo que el código dice; cómo se comporta con datos queda Por confirmar hasta una lectura de prueba. El detalle técnico se conserva fuera del repositorio.

## Primera lectura en desarrollo (2026-12-30)

Solo catálogos; no se consultó ningún gasto. — Explícito (lectura)

- El servidor está publicado y el acceso con usuario funciona. La lista de gastos para Finanzas aparece disponible. Los datos son reales, según confirmó la responsable del proyecto ([P-73](../../01-contexto/preguntas-abiertas.md)): rige la condición 4.
- El usuario de la responsable del proyecto no figura en ninguna organización. No se sabe si eso limita la lista de gastos.
- El catálogo de categorías trae las cuentas contables, con código y cuenta principal. Sirve al proceso 2.
- La ficha de un equipo tiene campos para serial, precio y fecha de compra, tienda, número de pedido, garantía, vida útil y depreciación. Todos son opcionales: falta saber cuántos están llenos. Sirve al proceso 3.
- Las herramientas que escriben quedaron bloqueadas en el equipo de la responsable del proyecto.

## Segunda lectura en desarrollo (2026-12-31)

Solo catálogos, una consulta a la vez. No se consultaron gastos, personas ni artículos. — Explícito (lectura)

- **Organizaciones:** la lista llegó **vacía**, igual que el 30 de diciembre. Puede ser que el usuario no tenga organizaciones asignadas o que la consulta pida otro permiso. — Por confirmar (P-65)
- **Categorías de gasto:** sin cambios frente al 30 de diciembre. Incluye las cuentas de equipo que usa el inventario.
- **Inventario:** cinco categorías (cómputo, drones, equipo de campo, oficina y servidores), con sus subcategorías. Sirven de lista cerrada para clasificar un equipo nuevo.

## Para qué se necesita la conexión

Para una sola cosa: **leer los gastos con su titular y su estado de recibo sin que el Project Manager exporte el archivo a mano.** Es lo que piden TI-1.1 y TI-1.2 en los [requisitos por reporte](../../02-entendimiento/requisitos-por-reporte.md), y es la parte del acceso que seguía abierta en [P-05](../../01-contexto/preguntas-abiertas.md).

De paso entrega la categoría de cada gasto, que es un insumo del proceso 2 (TI-2.2).

## Lo que pide el modelo contra lo que entrega la lista

| Lo que pide el [modelo](../../procesos/1-recibos-pendientes/modelo-automatizado.md) | ¿Lo entrega? | Nota |
|---|---|---|
| Identificador estable del gasto | Sí | Ya no hace falta la huella provisional |
| Titular; dos tarjetas de una persona suman en un titular | Sí | Identifica a la persona, no solo la tarjeta |
| Cargo sin titular | Sí | Llega vacío: va a la fila «sin titular» |
| Fecha, comercio, importe y moneda | Sí | La moneda viene en cada gasto |
| Estado del recibo | Sí | Ocho estados; ver abajo |
| Gasto de empresa o personal | Sí | |
| PO real, no un identificador interno | Sí | Entrega el código del PO. Sin PO equivale a gasto interno |
| Categoría | Sí | |
| Por qué el ERP emparejó un recibo con un cargo | Sí | Motivo y confianza: ayuda a revisar los dudosos |
| Estado del banco, en un campo aparte | No | El ERP ya lo devuelve; falta que el MCP lo pase |
| Fechas del recibo y su archivo | No | El ERP ya devuelve la fecha registrada con el recibo; falta que el MCP la pase. El archivo solo sale en el detalle de cada gasto. Hace falta para proponer parejas, no para contar |
| Filtro por fechas | No | El ERP ya sabe filtrar por fechas por dentro; falta abrirlo en esta lista. Hoy llega del más nuevo al más viejo, por páginas |
| Corte «a hoy» consistente | A medias | Se lee por páginas mientras los datos pueden cambiar |
| Todas las compañías | Por confirmar | Lee una organización por consulta ([P-65](../../01-contexto/preguntas-abiertas.md)) |

Todo es Explícito (código), salvo la última fila.

### Los estados de un gasto

Responde en parte [P-47](../../01-contexto/preguntas-abiertas.md). — Explícito (código); el significado oficial lo confirma el equipo de TI.

| Estado | Qué significa | ¿Cuenta como recibo pendiente? |
|---|---|---|
| Espera el recibo | Hay cargo del banco y falta el recibo | Sí |
| Espera el cargo | Hay recibo y falta el cargo del banco | No. Se muestra aparte |
| Emparejado | Recibo y cargo coinciden | No |
| Importe distinto | Recibo y cargo no coinciden en el importe | Por revisar |
| Diferencia aceptada | Finanzas aceptó la diferencia | No |
| Confirmado sin recibo | Finanzas confirmó el cargo y no se espera recibo | No |
| Por revisar | El ERP no pudo decidir | Por revisar |
| Descartado | No cuenta | No |

La última columna es una propuesta. — Inferido. La valida el Project Manager (PM-1.3).

«Confirmado sin recibo» se añadió al ERP el 2026-12-29. La lista lo devuelve, pero todavía no deja filtrar por él. — Explícito (código)

### Lo que la lectura no resuelve

- **Los errores del emparejamiento.** Si el ERP da por faltante un recibo que sí está, la lista trae ese mismo error (TI-1.3, TI-1.4). Sigue haciendo falta comparar con el reporte del Project Manager y explicar cada diferencia.
- **La comparación con el libro.** El Project Manager cuenta los colores de su libro; la lista cuenta estados del ERP. No se espera que cuadren a la primera.

## Criterios

| # | Criterio | Resultado | Evidencia | Condición o motivo |
|---|---|---|---|---|
| 1 | Acceso | Con condiciones | Es la vía oficial del equipo de TI | La documentación del servidor dice que aún no está desplegado; el aviso dice que está en desarrollo. Falta confirmarlo y tener la dirección ([P-73](../../01-contexto/preguntas-abiertas.md)) |
| 2 | Integración | Cumple | Usa lo que el equipo de TI ya construyó | No duplica nada |
| 3 | Datos | Con condiciones | Forma y campos conocidos por el código | Faltan el volumen, las compañías cubiertas ([P-65](../../01-contexto/preguntas-abiertas.md)) y si desarrollo tiene datos reales ([P-73](../../01-contexto/preguntas-abiertas.md)) |
| 4 | Cálculo | Cumple | El [lector](../../../laboratorio/finanzas/procesos/gastos_csv.py) y el [recuento](../../../laboratorio/finanzas/procesos/reporte_gastos.py) son código con pruebas | El modelo de lenguaje no lee ni cuenta |
| 5 | Seguridad | Con condiciones | La lista solo lee | Exige un permiso de edición, y con el acceso de una persona quedarían a la vista sus herramientas de escritura. Hace falta un permiso de solo lectura ([P-74](../../01-contexto/preguntas-abiertas.md)) |
| 6 | Operación | No cumple todavía | Solo entra una persona con su usuario, y la sesión dura un día | No sirve para correr a una hora fija sin esa persona. Hace falta un acceso de servicio de solo lectura ([P-74](../../01-contexto/preguntas-abiertas.md)) |
| 7 | Autonomía | Cumple | Solo lectura | El reporte sigue pasando por «por revisar» antes de publicarse |
| 8 | Prueba mínima | Cumple | Se puede ensayar con respuestas inventadas | El recuento ya está probado con datos ficticios |

El criterio 6 no se cumple hoy para operar, pero sí alcanza para una lectura de prueba. Por eso el veredicto es «con condiciones» y no «no viable».

## Los otros cinco procesos

| Proceso | ¿Es su fuente? | Qué aporta | Qué manda |
|---|---|---|---|
| 2. QuickBooks sin categorizar | No | La categoría de los cargos de la compañía que usa el módulo | La conexión con QuickBooks |
| 3. Inventario | Todavía no | El ERP ya tiene un módulo de inventario; el MCP solo busca artículos, pocos por consulta. El ERP ya los lista completos, por páginas, y enlaza cada artículo con el gasto de su compra; falta abrirlo en el MCP. Responde en parte [P-60](../../01-contexto/preguntas-abiertas.md) | Un listado completo de solo lectura |
| 4. Puntos de fidelidad | No | Los cargos de viaje, como lista de entrada | Las cuentas de los programas |
| 5. Gastos de TI | No | Los cargos de licencias y suscripciones | Los tableros de costos y la hoja de licencias |
| 6. Caja semanal | No | Nada directo | El libro en Excel |

— Explícito (código) lo que aporta; Inferido lo que manda.

## Condiciones

| # | Condición | Pregunta | Responsable |
|---|---|---|---|
| 1 | Confirmar que la lectura está publicada en desarrollo, su dirección y si ese entorno tiene datos reales o de prueba | [P-73](../../01-contexto/preguntas-abiertas.md) | Equipo de TI |
| 2 | Un permiso de solo lectura para la lista, que también pueda tener un acceso de servicio | [P-74](../../01-contexto/preguntas-abiertas.md) | Equipo de TI |
| 3 | Saber qué compañías están como organización en el módulo | [P-65](../../01-contexto/preguntas-abiertas.md) | Equipo de TI y Gerente |
| 4 | Si desarrollo tiene datos reales: la autorización para que pasen por un asistente externo | [P-03](../../01-contexto/preguntas-abiertas.md) | Gerente |
| 5 | Mejoras a la lista: filtro por fechas, estado del banco, fecha del recibo, y si es cargo o abono | [P-74](../../01-contexto/preguntas-abiertas.md) | Equipo de TI |
| 6 | Pasar la lista de gastos y la de titulares a producción | [P-73](../../01-contexto/preguntas-abiertas.md) | Equipo de TI |
| 7 | Que cada tarjeta tenga su persona asignada. El ERP las crea sin titular al traerlas del banco | [P-73](../../01-contexto/preguntas-abiertas.md) | Equipo de TI |

Las condiciones 6 y 7 se añadieron el 2026-12-31, al releer el código. — Explícito (código)

**Tamaño de cada ajuste,** según el código:

| Ajuste | Qué hay que hacer |
|---|---|
| Estado del banco, fecha del recibo, y cargo o abono | El ERP ya los devuelve: falta que el MCP los pase |
| Filtro por fechas | El ERP ya sabe filtrar por dentro: falta abrirlo en el ERP y en el MCP |
| Permiso de solo lectura para un agente | Hay que construirlo. Es la condición para que el reporte corra solo |
| Archivo del recibo | Hay que construirlo. No hace falta para contar |

Las condiciones 1 a 3 van antes de construir. La 6 hace falta para comparar con el reporte real. La 5 mejora el resultado, pero no bloquea, y es un ajuste acotado: el ERP ya tiene esos datos. — Explícito (código) lo que tiene el ERP; Inferido el tamaño del ajuste

## Qué cambia en la propuesta

- **La fuente del proceso 1** pasa de «exportación a mano; después, lectura directa» a «lectura directa disponible en desarrollo, con condiciones». La exportación sigue siendo el camino mientras no se cumplan.
- **El recuento, los controles y el libro de Excel no cambian.** Solo cambia de dónde llegan los gastos.
- **Al leer por páginas** hay que quitar los repetidos por identificador y comprobar que el total coincide. Si no coincide, no se publica y se conserva el último corte válido, como ya hace el reporte.
- **El orden recomendado:**
  1. la respuesta del equipo de TI a las condiciones 1 a 3;
  2. una lectura de prueba que muestre solo recuentos por estado;
  3. comparar un corte con el reporte del Project Manager, del mismo día y la misma compañía;
  4. solo entonces, adaptar el lector.
- **No se construye el lector todavía.** El contrato cambió el 2026-12-29 y puede volver a cambiar.

## Validación

Pendiente. Falta la respuesta del equipo de TI a las condiciones y la validación del Project Manager sobre los estados. Se registra en la [bitácora](../../00-bitacora.md).
