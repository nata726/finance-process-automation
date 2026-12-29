---
tipo: propuesta
estado: propuesta por validar
fecha: 2026-12-14
tareas:
  - T4
  - T6
  - T9
vigencia: respaldo
---

# Herramientas por proceso

> **Vigencia (2026-12-23).** Queda de respaldo. Solo cubre T4, T6 y T9 y parte de un ensayo de T4, que está en pausa; hoy manda el [orden del correo del Gerente](../../00-inicio.md). Las herramientas siguen sin decidir: ver la [alineación por proceso](../../04-automatizacion/alineacion-por-proceso.md) y la [aplicabilidad](../../04-automatizacion/aplicabilidad-por-proceso.md).

**Estado:** propuesta por validar · **Fecha:** 2026-12-14 · **Actualizado:** 2026-12-15, con el [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) de tecnología del agente

> **Propuesta por validar.**
> - Las herramientas se deciden en la fase 3, con el modelo de la tarea validado y el diseño aprobado ([metodología](../../00-metodologia.md)). Aquí son hipótesis.
> - Cada proceso se confirma cuando Daniel lo valide. Hoy T4, T6 y T9 tienen entendimiento y modelo en borrador ([T6-M](../../procesos/4-puntos-de-fidelidad/2-modelo.md), [T9-M](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md)); T6 y T9 sin material escrito de Daniel ([P-35](../../01-contexto/preguntas-abiertas.md)).
> - «No automatizar» y «automatizar una parte» son resultados válidos.

## En dos minutos

- **T4, categorización.** El código lee, selecciona y categoriza. El modelo solo explica los casos dudosos. Daniel aprueba el lote antes de que se escriba en una copia del Excel, y el libro maestro sigue siendo manual. Esta es una de cuatro rutas para T4 ([VP](viabilidad/2026-12-14-propuesta-por-proceso.md)). El 2026-12-15 Natalia propuso unir la primera y la tercera: el destino es el agente persistente, y su motor de reglas parte de lo que ya usa Daniel. La elección formal sigue siendo de Fabián y Miki (P-40), y la tecnología recomendada está en el [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md). Fuentes: [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md), [T4-M](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md). — Inferido
- **T6, millas y puntos.** El código puede listar los cargos de vuelo, proponer la cuenta de puntos y comparar con la actividad del programa; Daniel decide. Expedia y la cuenta empresarial de la aerolínea esperan una vía permitida, y las cuentas personales quedan fuera. Fuentes: [AG-T6](agentes/agente-de-millas-y-puntos.md), [VN](viabilidad/2026-12-11-navegador-posibilidades.md). — Inferido
- **T9, vuelos cancelados.** Parece un control ocasional, por evento, más que una rutina (Por confirmar con Daniel). El código busca el abono y compara importes; Daniel confirma. Detectar la cancelación depende de leer correo o Expedia, que son frentes posteriores. Fuentes: [AG-T9](agentes/agente-de-reembolsos.md), [T9-E](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md). — Inferido

## Cómo leer este documento

| Clave | Documento | Qué aporta |
|---|---|---|
| [MET](../../00-metodologia.md) | Metodología | Fases, autonomía y seguridad del diseño |
| [AM](arquitectura-minima.md) | Arquitectura mínima | Las seis piezas; hipótesis |
| [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md) | Viabilidad del diseño del agente | Veredicto, condiciones y vista corta del primer ensayo |
| [VN](viabilidad/2026-12-11-navegador-posibilidades.md) | Viabilidad del navegador | Vía por cuenta y condiciones |
| [VP](viabilidad/2026-12-14-propuesta-por-proceso.md) | Viabilidad de la propuesta por proceso | Veredicto por proceso, las cuatro rutas de T4 y la escritura en el Excel |
| [CV](../../04-automatizacion/criterios-de-viabilidad.md) | Criterios de viabilidad | Los ocho criterios |
| [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) | Viabilidad de la tecnología del agente persistente | Opción recomendada, respaldo, claves, ejecutor, autonomía, migración y Hermes reevaluado |
| [ACC](../../05-orquestacion/acceso-del-agente.md) | Acceso del agente por cuenta | Vía, identidad, código de verificación y quién autoriza, cuenta por cuenta |
| [T4-E](../../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md), [T4-M](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), [T6-E](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md), [T9-E](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) | Expedientes de las tareas | Cómo se trabaja hoy; en borrador |
| [AG-T6](agentes/agente-de-millas-y-puntos.md), [AG-T9](agentes/agente-de-reembolsos.md) | Notas de agente | Hipótesis por tarea |
| [PE](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/primer-ensayo.md), [HC](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/herramientas-y-controles.md), [SD](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/seleccion-y-descarte.md), [TO](../../../investigacion/archivo/arquitectura/t4-tecnologia-por-operacion.md), [TP](../../../investigacion/archivo/arquitectura/tools-playwright.md), [HT](../../../investigacion/archivo/arquitectura/harness-y-tools-t4.md) | Investigación | Insumo: lo que dice es una hipótesis de la investigación |
| [PA](../../01-contexto/preguntas-abiertas.md), [LEV](../../02-entendimiento/IFCORE-619-levantamiento.md) | Preguntas abiertas (P-xx) y dudas del levantamiento (E-xx) | Condiciones y responsables |
| `[S mm:ss]`, `[R mm:ss]` | [Sesión de observación](../../02-entendimiento/sesiones/2026-12-09-observacion.md) y [reunión de arranque](../../01-contexto/2026-12-09-reunion-arranque.md), del 2026-12-09 | Citas por marca de tiempo |

- **Etiquetas:** **Explícito** (lo dice la fuente), **Inferido** (se deduce de ella) y **Por confirmar** (depende de una pregunta abierta).
- **En las tablas,** la columna «Hoy» sale del expediente de cada tarea y la columna «Propuesta» es siempre Inferida: asigna a cada paso lo que proponen las fuentes de diseño.
- **Valores de «Propuesta»:** automatizar, asistir (propone el sistema y decide una persona), manual o todavía no.

## Principios

1. **El código calcula y una persona aprueba toda escritura.** El modelo orquesta y explica; ninguna cifra sale de su texto. [MET](../../00-metodologia.md) «Idea central»; [AM](arquitectura-minima.md) «Las seis piezas». — Explícito
2. **Solo lectura en el origen.** El acceso de lectura se impone con un rol de solo lectura, y lo que corre solo usa una identidad de servicio de lectura. [MET](../../00-metodologia.md) «Datos y confidencialidad en el modelado»; [AM](arquitectura-minima.md) «Cómo funciona 24/7». — Explícito
3. **Credenciales fuera del modelo.** El titular inicia sesión; el modelo no ve contraseñas ni códigos, y los códigos no se reenvían. [AM](arquitectura-minima.md) «Reglas del navegador»; [CV](../../04-automatizacion/criterios-de-viabilidad.md), criterio 5. — Explícito
4. **El libro maestro lo toca solo Daniel.** [T4-M](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) «Autonomía actual por etapa». — Explícito hoy; que se conserve en la propuesta es Inferido
5. **Nada de la empresa sale a servicios externos sin resolver P-03.** Incluye al proveedor del modelo, las trazas y los navegadores gestionados. [PA](../../01-contexto/preguntas-abiertas.md) P-03; [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md) «Condiciones»; [VN](viabilidad/2026-12-11-navegador-posibilidades.md) «Cuatro escenarios». — Explícito
6. **Leer correo y navegar van en piezas aparte, sin herramientas de escritura.** [AM](arquitectura-minima.md) «Las seis piezas»; [MET](../../00-metodologia.md) «Datos y confidencialidad en el modelado». — Explícito
7. **Primero la vía sin navegador.** Playwright entra solo donde no hay integración y las condiciones de uso lo permiten; Skyvern, Ollama y Hermes quedan fuera del piloto. [VN](viabilidad/2026-12-11-navegador-posibilidades.md) «Recomendación»; [SD](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/seleccion-y-descarte.md). — Explícito. Hermes se reevaluó el 2026-12-15 y queda fuera del camino de escritura financiera ([DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md), «Hermes, reevaluado»). — Inferido

## T4 — Categorización de los movimientos bancarios

Base: la vista corta del primer ensayo ([VD](viabilidad/2026-12-11-diseno-agente-finanzas.md), «Ajustes pedidos»). Describe la ruta del asistente nuevo; las otras rutas para T4 están en [VP](viabilidad/2026-12-14-propuesta-por-proceso.md). El orden y los nombres de los pasos son generales; el detalle está en [T4-E](../../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md).

| Paso | Hoy (quién/cómo) | Propuesta | Herramienta propuesta | Condición o pregunta | Fuente |
|---|---|---|---|---|---|
| Obtener movimientos | Daniel exporta del banco dos CSV acumulados del mes y los guarda en Drive | **Automatizar** la lectura. En el primer ensayo, entrada ficticia | Lectura del módulo de gastos por el MCP del ERP, donde ya llegan las cuentas [R 40:24], [R 01:00:40]; el CSV, como alternativa. Navegador supervisado (Playwright): etapa posterior | P-05, P-29; si hace falta el extracto oficial, P-33 y P-32; equivalencia de campos Por confirmar | [T4-E](../../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md); [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md); [TO](../../../investigacion/archivo/arquitectura/t4-tecnologia-por-operacion.md). Hoy: Explícito |
| Lanzar la ejecución | Daniel abre un chat, pide la ejecución y confirma el archivo de trabajo | **Manual** en el ensayo; **automatizar** después, por horario o evento | Disparo manual; después, `launchd` en un equipo de la empresa, con usuarios de servicio ([DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md)). El programador de un servidor, solo si hace falta operar siempre encendido | E-14 (equipo y responsable) | [T4-E](../../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md); [HC](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/herramientas-y-controles.md); [AM](arquitectura-minima.md). Hoy: Explícito |
| Seleccionar las filas nuevas | El asistente de IA de Daniel aplica el corte y la firma, y omite lo pendiente | **Automatizar** con código | Herramienta «normalizar» (Python con csv, Pydantic y Decimal) | Reglas de selección por validar con Daniel (P-34); formato real (P-26) | [T4-M](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md); [HC](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/herramientas-y-controles.md). Hoy: Explícito |
| Categorizar | El asistente aplica una cascada de reglas, historial y palabras clave, y marca en naranja lo nuevo | **Automatizar** con código; lo que no tiene regla queda «sin clasificar» para revisión | Herramienta «categorizar» con la tabla de reglas versionada | Modelo de reglas validado por Daniel; umbrales de fidelidad (P-19); archivo de reglas (P-34) | [T4-M](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md); [MET](../../00-metodologia.md) «Tablas de decisión»; [AM](arquitectura-minima.md). Hoy: Explícito |
| Explicar los casos dudosos | El asistente pregunta a Daniel en el chat y espera su respuesta | **Asistir**: el modelo explica con evidencia; no decide ni calcula | `create_agent` con una skill de T4 de solo lectura, sin shell ni escritura libre; proveedor del modelo | P-03 (qué datos pueden ir al proveedor del modelo); P-13 | [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md) «Lo que aporta»; [HT](../../../investigacion/archivo/arquitectura/harness-y-tools-t4.md). Hoy: Explícito |
| Aprobar antes de escribir | No hay aprobación previa: el asistente escribe y Daniel revisa después las filas naranjas | **Manual**: Daniel aprueba el lote | LangGraph pausa y reanuda; SQLite guarda el estado. En el ensayo, aprobación simulada; después, un chat en el teléfono, como pidió Daniel [S 35:42–36:00]: Slack o WhatsApp, por decidir | P-13; canal por decidir | [T4-M](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) «Autonomía actual por etapa»; [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md); [AM](arquitectura-minima.md). Hoy: Explícito |
| Registrar en el Excel | El asistente escribe el archivo de trabajo en Drive, con protección por fecha | **Automatizar** después de la aprobación. El archivo de trabajo ya es una copia del libro maestro; falta decidir si se escribe en él o en una copia suya | Herramienta «registrar», precedida por el control de publicación. Método por decidir: la edición localizada que ya usa el asistente de Daniel, o entregar las filas listas para pegar. Guardar el libro completo con una biblioteca queda descartado, porque ya lo dañó [LLC L176] | Estructura del Excel (P-27); prueba de escritura con un libro ficticio; recálculo de fórmulas Por confirmar | [T4-E](../../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md); [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md) «Lo que aporta»; [HC](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/herramientas-y-controles.md); [VP](viabilidad/2026-12-14-propuesta-por-proceso.md) «La escritura en el Excel». Hoy: Explícito |
| Ajustes reservados a Daniel | Daniel divide la línea del préstamo, asigna el PO ADM, confirma proveedores nuevos y resuelve asuntos abiertos | **Manual**; el sistema solo los señala | Ninguna nueva | Validación del modelo con Daniel | [T4-M](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) «Decisiones reservadas a Daniel». Hoy: Explícito |
| Copiar al libro maestro | Daniel, a mano; no hay procedimiento escrito | **Manual** | Ninguna | P-38 | [T4-M](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md); [PA](../../01-contexto/preguntas-abiertas.md). Hoy: Explícito; cómo se copia, Por confirmar |
| Actualizar las reglas | Tras una corrección; no se sabe quién cambia el archivo de reglas | **Manual**: una corrección no se vuelve regla sin que Daniel la valide; un cambio vuelve al modo sombra | Tabla de reglas versionada | P-34 | [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md), criterio 7; [AM](arquitectura-minima.md). Hoy: Por confirmar |

## T6 — Revisión de millas y puntos de los vuelos

Sin material escrito de Daniel; todo sale de una sola observación ([T6-E](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md)). Por eso la propuesta es prudente.

| Paso | Hoy (quién/cómo) | Propuesta | Herramienta propuesta | Condición o pregunta | Fuente |
|---|---|---|---|---|---|
| Identificar los cargos de vuelo | Daniel los busca en la pestaña de tarjetas del Excel | **Asistir**: el código lista los cargos de pasajes aéreos; Daniel confirma | Lectura de los movimientos ya categorizados por T4 o del módulo de gastos | P-05. T4 a veces confunde pasaje con servicios de vuelo [S 16:17–16:46] | [T6-E](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md); [AG-T6](agentes/agente-de-millas-y-puntos.md). Hoy: Explícito |
| Revisar las reservas en Expedia | Daniel inicia sesión; su asistente navega con esa sesión y lee los recibos | **Todavía no** | Ninguna: el navegador supervisado no entra a Expedia | P-31 | [T6-E](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md); [AM](arquitectura-minima.md) «Reglas del navegador»; [VN](viabilidad/2026-12-11-navegador-posibilidades.md). Hoy: Explícito |
| Cruzar reserva y cargo | Daniel | **Todavía no**; después, **asistir** | Código que cruza por fecha, viajero y recorrido | Una fuente de reservas permitida (P-31) | [T6-E](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md); [AG-T6](agentes/agente-de-millas-y-puntos.md) «Etapas». Hoy: Explícito |
| Elegir la cuenta de puntos | Daniel; en la sesión eligió por el viajero. Si decide por el viajero o por la tarjeta está por confirmar (P-T6-05) | **Asistir**: el código propone la cuenta; Daniel confirma | Tabla de decisión en código | Regla sin validar; lista de programas (P-08); se empieza solo con el programa de la empresa [R 51:19] | [T6-E](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md) «Reglas observadas». Hoy: Explícito |
| Consultar la cuenta empresarial de la aerolínea | Daniel, como administrador; la página pide un código que llega al correo de una persona | **Todavía no** | Navegador supervisado (Playwright) con un usuario propio, solo para leer la actividad; o un apartado de puntos en el MCP del ERP, que hoy es una idea [R 46:37], [S 55:45–55:58] | P-28, P-30, P-32; P-29 | [VN](viabilidad/2026-12-11-navegador-posibilidades.md) «Recomendación»; [TP](../../../investigacion/archivo/arquitectura/tools-playwright.md). Hoy: Explícito |
| Consultar las cuentas personales | Daniel, con autorización del titular o con una contraseña guardada en el navegador | **Manual**, fuera del alcance del agente | Ninguna | P-28; alcance de las cuentas personales [R 51:19] | [AG-T6](agentes/agente-de-millas-y-puntos.md) «Límites»; [T6-E](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md). Hoy: Explícito |
| Confirmar los puntos y avisar si faltan | Daniel confirma en la cuenta. El aviso pasada una semana es una propuesta de Miki, no una práctica [R 45:22] | **Asistir**: el código compara vuelo y actividad, el modelo redacta el aviso y Daniel decide | Código de comparación; programador del runtime; Slack, después | Qué cuenta como «confirmado» y el plazo (P-35); P-13 | [T6-E](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md); [AG-T6](agentes/agente-de-millas-y-puntos.md) «Etapas»; [AM](arquitectura-minima.md) «Cómo funciona 24/7». Hoy: Explícito |
| Registrar el resultado | No se observó dónde | **Todavía no** | Por definir: columna de puntos del Excel o el ERP | P-29, P-35 | [T6-E](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md). Hoy: Por confirmar |
| Reclamar o crear un programa | No se observó | **Manual** | Ninguna: crear un programa siempre requiere aprobación | P-35 | [AG-T6](agentes/agente-de-millas-y-puntos.md) «Límites»; [MET](../../00-metodologia.md) «Autonomía». Hoy: Por confirmar |

## T9 — Vuelos cancelados y reembolsos

Es la tarea que menos se conoce: hay un tramo corto de observación y ningún material de Daniel ([T9-E](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md)).

| Paso | Hoy (quién/cómo) | Propuesta | Herramienta propuesta | Condición o pregunta | Fuente |
|---|---|---|---|---|---|
| Detectar la cancelación | Daniel recibe a veces un aviso que el socio envía a Finanzas, o ve la notificación de Expedia o el itinerario. Parece un control ocasional, por evento, no una rutina (Por confirmar, P-T9-01) | **Todavía no**; mientras tanto, **manual** | Lector de correo de solo lectura del buzón que recibe los avisos, separado de la escritura: etapa posterior. Daniel lo pidió [S 47:16] | P-11 y P-30 (autorización del buzón que recibe los avisos, que trae reservas de otros viajeros); P-31 (Expedia) | [T9-E](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md); [AM](arquitectura-minima.md) «Las seis piezas»; [SD](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/seleccion-y-descarte.md). Hoy: Explícito |
| Identificar el vuelo y el importe cancelado | Daniel, desde el aviso | **Manual**; **asistir** cuando se autorice leer el correo | El modelo extrae los datos del aviso y el código los valida | P-11; P-03 | [AG-T9](agentes/agente-de-reembolsos.md) «Etapas»; [T9-E](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md). Hoy: Explícito |
| Seguir el reembolso pendiente | Daniel «está atento»; no se sabe cómo lo sigue | **Asistir**: lista de pendientes y recordatorio por horario | Estado en SQLite y programador del runtime; aviso por Slack, después | Cuánto se espera el abono (P-35); P-13 | [T9-E](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md); [AM](arquitectura-minima.md) «Cómo funciona 24/7». Hoy: Explícito; el cómo, Por confirmar |
| Buscar el abono | Daniel, en una vista de movimientos; en la sesión apareció al quitar un filtro | **Automatizar** la búsqueda | Código que busca abonos candidatos en los movimientos que ya carga T4 o en el módulo de gastos | P-05; dónde se ve el abono (E-10) | [T9-E](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) «Relación con otras tareas»; [AG-T9](agentes/agente-de-reembolsos.md). Hoy: Explícito |
| Comparar cargo, importe cancelado y abono | Daniel | **Asistir**: el código compara; Daniel confirma la conciliación | Código de conciliación; nunca el modelo | Parciales, créditos, moneda y varios abonos, sin regla (P-35) | [T9-E](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) «Reglas observadas»; [AG-T9](agentes/agente-de-reembolsos.md); [MET](../../00-metodologia.md). Hoy: Explícito |
| Registrar la conciliación | No se observó dónde | **Todavía no** | Por definir | E-11, P-29, P-35 | [T9-E](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md); [LEV](../../02-entendimiento/IFCORE-619-levantamiento.md). Hoy: Por confirmar |
| Reclamar si el abono no llega o no cuadra | No se observó | **Manual** | Ninguna: el agente no reclama a nadie | P-35 | [AG-T9](agentes/agente-de-reembolsos.md) «Límites»; [MET](../../00-metodologia.md) «Autonomía». Hoy: Por confirmar |

## Qué no se automatiza

**T4**

- **Copiar al libro maestro.** Lo toca solo Daniel, y el paso no tiene procedimiento escrito (P-38). [T4-M](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) — Explícito
- **Aprobar el lote.** Escribir siempre requiere aprobación. [AM](arquitectura-minima.md) — Explícito
- **Las decisiones reservadas:** dividir el préstamo, el PO ADM, los proveedores nuevos y los asuntos abiertos. Son criterio de Daniel. [T4-M](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) — Explícito
- **Convertir una corrección en regla.** Las reglas las valida Daniel. [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md) — Explícito
- **Escribir en el ERP,** hasta resolver P-29: etapa posterior. [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md) — Explícito
- **Entrar al banco con el navegador.** Es un frente posterior: el piloto deja fuera los bancos hasta que Natalia decida ampliarlo. [VN](viabilidad/2026-12-11-navegador-posibilidades.md) — Explícito

**T6**

- **Las cuentas personales de puntos.** Se empieza solo con el programa de la empresa [R 51:19], y el agente no entra a cuentas personales. [AG-T6](agentes/agente-de-millas-y-puntos.md) — Explícito
- **Expedia,** mientras siga abierta P-31: sus condiciones de uso prohíben el acceso con robots. [PA](../../01-contexto/preguntas-abiertas.md) — Explícito
- **Usar la sesión de otra persona o códigos reenviados.** [AG-T6](agentes/agente-de-millas-y-puntos.md) «Límites»; [AM](arquitectura-minima.md) — Explícito
- **Crear un programa o reclamar puntos** sin aprobación. [MET](../../00-metodologia.md) «Autonomía» — Explícito
- **Decidir sobre un cargo sin reserva.** Hoy lo descarta Daniel a criterio. [T6-E](../../procesos/4-puntos-de-fidelidad/1-entendimiento.md) — Explícito

**T9**

- **Leer buzones.** Es un frente posterior, y necesita la autorización de cada titular (P-11). [SD](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/seleccion-y-descarte.md); [PA](../../01-contexto/preguntas-abiertas.md) — Explícito. El correo con que se inicia sesión en un portal no autoriza leer su buzón ([investigación sobre el correo](../../../investigacion/archivo/plataformas/correo-gmail.md)). — Explícito en la investigación, como hipótesis
- **Expedia,** mientras siga abierta P-31. [PA](../../01-contexto/preguntas-abiertas.md) — Explícito
- **Reclamar a Expedia o a la aerolínea.** El agente no reclama; los envíos externos siempre requieren aprobación. [AG-T9](agentes/agente-de-reembolsos.md); [MET](../../00-metodologia.md) — Explícito
- **Decidir qué hacer con una diferencia:** reembolso parcial, crédito para otro viaje o comisión. Todavía no hay regla. [T9-E](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) — Explícito

## Herramientas del primer ensayo

El primer ensayo es de T4, con datos ficticios. T6 y T9 reutilizarían las mismas piezas cuando su modelo esté validado. — Inferido

| Herramienta | Para qué | Estado | Fuente |
|---|---|---|---|
| LangGraph, en local | Conducir el lote, pausar hasta la aprobación y reanudar | Propuesta: es la opción (a) que recomienda el DT, sujeta a la fase 3, con `SqliteSaver` en modo `sync`. La pausa y reanudación pasa con datos ficticios y destino SQLite en el PR #18 | [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md); [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md); [SD](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/seleccion-y-descarte.md) |
| Script de Python sin framework | Lo mismo, con un estado propio en SQLite | Propuesta como respaldo: opción (b). Las reglas y el publicador no dependerían de LangGraph | [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) |
| `launchd` | Disparar el trabajo por calendario, como servicio del sistema con usuarios de servicio | Propuesta; falta E-14 (equipo de la empresa y responsable) | [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) |
| Gestor de secretos de la empresa o llavero de cada usuario de servicio, con `keyring` | Guardar la clave del modelo, la del cifrado del estado y la de la identidad escritora | Propuesta; si existe un gestor de la empresa, va primero (P-30, P-32) | [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) |
| `create_agent` con una skill de T4 de solo lectura | Explicar los casos dudosos con evidencia | Propuesta; falta probar que la skill funciona así | [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md) |
| Tres herramientas de código: normalizar, categorizar y registrar | Calcular y escribir solo lo aprobado | Propuesta | [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md); [HC](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/herramientas-y-controles.md) |
| SQLite | Estado del lote, aprobaciones y diario de efectos | Propuesta | [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md); [PE](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/primer-ensayo.md) |
| Aprobación humana, simulada en el ensayo | Que nada se escriba sin un sí ligado al lote | Propuesta | [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md); [PE](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/primer-ensayo.md) |
| Copia de un Excel ficticio con fórmulas | Destino del ensayo | Propuesta | [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md); [AM](arquitectura-minima.md) «Prueba mínima propuesta» |
| Módulo de gastos y MCP del ERP, en lectura; CSV como alternativa | Entrada candidata del MVP; en el ensayo se simula | Propuesta, condicionada a P-05 y P-29 | [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md) «Ajustes pedidos» |
| Proveedor del modelo | Lo usa `create_agent` | Sin elegir (P-03). Es «la API key»: lo decide Miki, y el piloto puede correr sin modelo | [HC](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/herramientas-y-controles.md); [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md); [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) |
| Playwright, como navegador supervisado | Traer extractos donde no hay integración | Etapa posterior: siguiente incremento, con un portal ficticio | [PE](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/primer-ensayo.md); [VN](viabilidad/2026-12-11-navegador-posibilidades.md) |
| n8n, PostgreSQL, Pinecone y RAG, canal Slack, escritura en el ERP | Activar, operar, buscar en documentos, aprobar desde el teléfono y registrar en el ERP | Etapa posterior. El disparo propuesto es `launchd`, no n8n; PostgreSQL es el primer paso de la ruta de migración | [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md) «Ajustes pedidos»; [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) |
| Lector de correo | Avisos de cancelación (T9) | Etapa posterior (P-11) | [SD](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/seleccion-y-descarte.md); [AM](arquitectura-minima.md) |
| LangSmith gestionado y Agent Server | Atajo para el runtime y el navegador | No recomendados ahora. El runtime gestionado está en beta pública y depende de P-03; el Agent Server autoalojado exige el plan Enterprise. Quedan como ruta de migración | [AM](arquitectura-minima.md) «Dónde puede vivir»; [VN](viabilidad/2026-12-11-navegador-posibilidades.md); [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) |
| Deep Agents; SDK de agentes de proveedores de modelos | Arnés de agente general | No recomendados ahora: traen capacidades que T4 no necesita, y los SDK atan la solución a un proveedor antes de P-03 | [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) |
| Navegadores en la nube de un tercero; Skyvern y Ollama | — | Descartadas en el piloto | [VN](viabilidad/2026-12-11-navegador-posibilidades.md); [SD](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/seleccion-y-descarte.md) |
| Hermes Agent | — | Reevaluado el 2026-12-15: no se recomienda para el camino de escritura financiera. Se reconsideraría para tareas abiertas sin datos de la empresa; para Finanzas, solo con las señales que pide el DT (*skills* inmutables, versiones estables, sin avisos de severidad alta y las mismas pruebas en el laboratorio) | [SD](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/seleccion-y-descarte.md); [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) |

Los estados son los de las fuentes citadas. — Explícito. Los que vienen del [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) son su recomendación, Inferida y pendiente de la revisión de Fabián.

## Diagrama: qué entra en el primer ensayo de T4

En el ensayo, la entrada es ficticia y la aprobación, simulada. El enlace punteado al módulo de gastos marca la entrada candidata del MVP. Lo que es de etapas posteriores no aparece: n8n, PostgreSQL, Pinecone, Slack, Playwright, el lector de correo y la escritura en el ERP. Fuentes: [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md), [PE](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/primer-ensayo.md). — Explícito las piezas; el dibujo es Inferido

```mermaid
flowchart LR
    subgraph client ["Persona que aprueba"]
        revisorLote["Daniel, revisor del lote"]
    end
    subgraph gateway ["Entrada del ensayo"]
        disparoManual["Disparo y aprobación locales"]
    end
    subgraph service ["Asistente de T4"]
        orquestador["Orquestador LangGraph"]
        agenteSkill["create_agent con skill T4"]
        normalizar["Código: normalizar"]
        categorizar["Código: categorizar"]
        controlPublicacion["Control de publicación"]
        registrar["Código: registrar"]
    end
    subgraph datastore ["Datos del ensayo"]
        entradaFicticia["Movimientos ficticios o CSV"]
        reglasVersionadas["Tabla de reglas versionada"]
        estadoSqlite["SQLite: lote, estado y efectos"]
        copiaExcel["Copia del Excel ficticio"]
    end
    subgraph external ["Sistemas externos"]
        moduloMcp["Módulo de gastos y MCP (falta P-05)"]
        proveedorModelo["Proveedor del modelo (falta P-03)"]
    end
    revisorLote <-->|"Revisa la propuesta y decide"| disparoManual
    disparoManual -->|"Inicia o reanuda el lote"| orquestador
    orquestador -->|"Pide normalizar"| normalizar
    normalizar -->|"Lee la entrada"| entradaFicticia
    normalizar -.->|"Entrada candidata del MVP"| moduloMcp
    orquestador -->|"Pide categorizar"| categorizar
    categorizar -->|"Aplica las reglas"| reglasVersionadas
    orquestador <-->|"Explica casos dudosos"| agenteSkill
    agenteSkill -.->|"Consulta el modelo"| proveedorModelo
    orquestador -->|"Guarda el estado"| estadoSqlite
    orquestador -->|"Envía el lote aprobado"| controlPublicacion
    controlPublicacion -->|"Revalida y autoriza"| registrar
    registrar -->|"Escribe lo aprobado"| copiaExcel
```

## Diferencias entre las fuentes

- **Harness.** La [AM](arquitectura-minima.md) recomienda Deep Agents en un servidor propio; el diseño revisado en la [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md) propone `create_agent` con una skill, y la viabilidad lo acepta como razonable para T4. Este documento sigue la vista corta. — Explícito
- **Herramientas de código.** La [AM](arquitectura-minima.md) nombra cuatro (leer, categorizar, registrar y consultar accesos); la vista corta, tres (normalizar, categorizar y registrar). Consultar accesos queda para después. — Explícito; la lectura es Inferida
- **Dónde llega el abono de T9.** La [AG-T9](agentes/agente-de-reembolsos.md) parte de la cuenta corriente; el [T9-E](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/1-entendimiento.md) lo deja abierto: tarjeta, cuenta corriente, Excel o ERP (E-10). — Por confirmar
- **Expedia.** En la reunión se acordó un navegador supervisado para Expedia, pero sus condiciones prohíben el acceso con robots. Ya está registrado como P-31. — Explícito

## Vía de cada proceso según Fabián

Fuente: Slack con Fabián, 2026-12-14.

| Proceso | Vía | Etiqueta |
|---|---|---|
| T4 · Categorización del banco, con los CSV y el Excel de Daniel | Local, sin desplegar | Explícito |
| T9 · Vuelos cancelados: el abono se busca en la pestaña de la tarjeta, que T4 carga desde los CSV | Local | Inferido |
| T6 · Millas y puntos | Las millas, por el MCP, que todavía no las expone | Explícito |
| Cargos de la tarjeta e inventario en el ERP | Por el MCP, que todavía no los expone | Explícito |
| Recibos y órdenes, sobre los gastos del ERP | Por el MCP; falta saber si el flujo de gastos ya se expone | Por confirmar |

Fabián propone empezar por los procesos locales que no dependen del ERP; los que dependen, el equipo técnico los irá habilitando. — Explícito

## Qué falta decidir y quién

| Pregunta | Qué decide | Quién |
|---|---|---|
| P-03 | Qué datos pueden ir al proveedor del modelo o a otros servicios externos | Miki; Daniel informa su herramienta y su plan |
| P-05 | Acceso de solo lectura al módulo de gastos y al MCP | Miki y Fabián |
| P-29 | Qué exporta el módulo y qué puede escribir un agente | Fabián |
| E-14 | Qué corre dentro del ERP y qué en local; servidor, base de datos y responsable. Respondida en parte (Slack con Fabián, 2026-12-14): lo local, en el escritorio con Python y SQLite; lo del ERP, por el MCP. Falta en qué equipo corre y quién lo opera | Fabián |
| P-13 y P-19 | Hasta dónde actúa sin aprobación y con qué umbrales | Miki |
| P-34 y P-38 | Archivo de reglas de T4 y cómo se copia al libro maestro | Daniel |
| P-40 | Qué ruta se ensaya primero para T4 | Fabián y Miki |
| P-41 | Quién aprueba cuando Daniel no está | Miki |
| P-32 y P-33 | Dónde puede entrar el navegador y si hace falta el extracto oficial | Daniel, Miki y Fabián |
| Piloto con bancos | Si el piloto se amplía a los bancos | Natalia |
| P-31 | Vía permitida para Expedia | Fabián y Miki |
| P-11, P-28 y P-30 | Lectura de correos y acceso a cuentas sin compartir credenciales | Miki, Daniel y cada titular; Fabián, para el ERP |
| P-08 y P-35 | Lista de programas y material de T6 y T9, o la validación por mensajes con dos casos grabados por tarea | Daniel |
| Canal | Slack o WhatsApp | Por asignar |
| Tecnología del agente | Opción (a), con la (b) como respaldo, según el [DT](viabilidad/2026-12-17-tecnologia-agente-persistente.md) | Fabián la revisa; Miki decide P-03 |

Fuentes: [PA](../../01-contexto/preguntas-abiertas.md), [LEV](../../02-entendimiento/IFCORE-619-levantamiento.md), [VD](viabilidad/2026-12-11-diseno-agente-finanzas.md) «Condiciones», [VN](viabilidad/2026-12-11-navegador-posibilidades.md) y [AM](arquitectura-minima.md) «Qué falta decidir». — Explícito
