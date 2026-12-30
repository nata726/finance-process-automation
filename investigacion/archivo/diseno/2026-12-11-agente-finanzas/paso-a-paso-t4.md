---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Paso a paso propuesto del agente en T4

**Inferido — modelo del piloto supervisado:** estas etapas describen lo que se pretende implementar. No son una ejecución ni una reconstrucción nueva del proceso observado. El proceso actual se mantiene en los [modelos T4](../../modelos/t4-borradores.md). Cada fila es Inferida y remite a D1–D4, R2–R4 u O4–O7 del [registro](fuentes-y-trazabilidad.md).

| Paso | Responsable o capacidad | Entrada y acción | Salida verificable | Si falta algo o falla | Respaldo |
| --- | --- | --- | --- | --- | --- |
| 01 | Activador y recepción | Evento permitido, archivo o solicitud; n8n solo si es la autoridad elegida | Evento registrado y referencia del trabajo | Rechazar origen no permitido; evento repetido no crea otro efecto | R2, R4 |
| 02 | Servicio de permisos | Comprobar identidad, objetivo activo y cuenta habilitada | Alcance confiable del lote | Esperar acceso autorizado; no intentar conseguirlo | D1, R3 |
| 03 | Registro duradero | Distinguir lote nuevo de reanudación; reservar el trabajo | Estado y siguiente paso | Recuperar pendiente; no reprocesar por un nuevo horario | R2, O4–O6 |
| 04 | Entrada autorizada | Preferir exportación/lectura ERP autorizada para EE. UU.; en el ensayo admitir archivo o Playwright ficticio | Archivo aislado y manifiesto | Sesión vencida: solicitar intervención; detener si cambió la página | D1, D9 P-05/P-33, R4, O7 |
| 05 | Normalización en código | Validar esquema, tipos, entidad y formato | Filas normalizadas y rechazos identificados | Formato desconocido: pendiente, sin inventar columnas | D3, R4 |
| 06 | Contexto y versiones | Cargar skill, reglas y referencias aprobadas | Versiones fijadas para ese lote | No hay versión vigente: detener el análisis | D2–D3, R3 |
| 07 | Selección en código | Aplicar corte, política de duplicados y tratamiento de movimientos tardíos | Filas elegibles y descartes justificados | Conflicto de identidad/fecha: revisión; no usar solo similitud o hash como identidad financiera | D3 E-6, R4 |
| 08 | Clasificación en código | Aplicar reglas e historial autorizado | Categoría sustentada o SIN CLASIFICAR | Regla solapada o sin respaldo: revisión manual | D2, D4, R4 |
| 09 | Agente con tools | Elegir consultas permitidas; explicar ambigüedades con evidencia | Explicación estructurada, dudas y procedencia | Sin evidencia o con límite agotado: conservar pendiente | D4, R1, R3 |
| 10 | Preparación y control | Construir copia aislada y resumen de cambios; verificar fórmulas e integridad | Borrador identificable y resultados de controles | No publicar si no se prueba conservación/recálculo requerido | R4, D3 E-5 |
| 11 | Revisión humana | Presentar filas, dudas y artefacto por canal autorizado | Aprobación, rechazo o corrección autenticados | Daniel ausente: guardar estado y esperar; no sustituir su aprobación | D1, D4, O6 |
| 12 | Control previo al efecto | Con exclusión por libro, revalidar lote, contenido, original, reglas, skill/modelo, permisos, pausa y destino | Autorización vigente para el efecto concreto | Cambio detectado: invalidar revisión y pedir una nueva | R4 |
| 13 | Registro en código | Publicar únicamente la copia y filas aprobadas | Artefacto verificado y registro de efectos | Resultado incierto: conciliar antes de reintentar | D1, R4, O6 |
| 14 | Informe | Redactar desde resultados comprobados y dudas conservadas | Informe con estado y referencias de evidencia | Fallo del modelo: conservar resumen estructurado y marcar redacción pendiente | R3–R4 |
| 15 | Entrega autorizada | Depositar informe en ubicación permitida; adaptar canal cuando se apruebe | Confirmación verificable de entrega | Fallo de entrega no revierte una publicación ya confirmada; reintento deduplicado | R4, D3 E-11 |
| 16 | Continuidad | Cerrar el lote, conservar excepciones y esperar nuevo evento | Objetivo persistente y próximo trabajo elegible | Objetivo pausado o retirado: no reactivarlo automáticamente | R2 |

Para el [objetivo de operación automática](operacion-automatica.md), los casos elegibles pasan el control de política en lugar de esperar aprobación individual. Se conservan la validación previa al efecto, la exclusión por libro y la conciliación. Las excepciones permanecen pendientes. Esta transición es Inferida y debe validarse por tipo de caso.

## Qué contiene el informe

**Inferido:** identificador y versión del lote, estado, origen permitido, reglas utilizadas, filas procesadas y pendientes, controles y errores, revisión recibida, referencia de la copia y situación de entrega. La redacción no oculta excepciones ni convierte un pendiente en completado. Respaldo: R3–R4.

**Por confirmar:** interfaz para consultar el informe desde el asistente de la empresa. No se presupone que una API de generación pueda insertar contenido en una conversación del producto. Hasta definir una integración autorizada, el ensayo deja informe local.

## Cuando Daniel no está disponible

**Inferido:** el primer ensayo usa un único trabajador. La publicación mantiene exclusión por libro durante la comprobación de versión y el efecto; si el libro cambió, cancela esa publicación y vuelve a revisión. Esta condición no se sustituye por reservar el identificador de trabajo. Fuente: R4, repetición y concurrencia.

**Inferido:** pueden avanzar las consultas y la preparación permitidas; la escritura que exige revisión espera. Un suplente solo interviene si su autoridad está documentada. Las sesiones que requieren al titular también esperan; no se elude MFA. Respaldo: D1, R2, R4–R5.

## Qué permanece a cargo de personas

**Explícito documental:** Daniel valida el proceso y sus reglas; Fabián revisa integración y duplicación con el equipo; el diseño pasa por sus fases. **Por confirmar:** responsable operativo, suplencias y umbrales. Fuentes: D2–D3 y criterios de viabilidad.
