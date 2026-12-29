---
tipo: criterio
estado: borrador
fecha: 2026-12-11
vigencia: vigente
---

# Criterios de viabilidad técnica

**Estado:** borrador · **Fecha:** 2026-12-11

Cómo se revisa si un diseño de la [propuesta agéntica](../archivo/04-propuesta-agentica/propuesta-agentica.md) es técnicamente viable antes de llevarlo a Daniel, Miki y Fabián.

Un diseño viable sigue siendo una hipótesis. Pasa a la fase 3 cuando el modelo de su tarea esté validado y el diseño aprobado, como pide la [metodología](../00-metodologia.md).

## Cómo se trabaja

1. **El diseño** se escribe en `investigacion/diseno/AAAA-MM-DD-tema.md`, marcado como hipótesis. Indica la tarea, los agentes y las cuentas que toca.
2. **La revisión de viabilidad** aplica los ocho criterios de abajo y queda en `docs/04-automatizacion/viabilidad/AAAA-MM-DD-tema.md`, con la [plantilla](../plantillas/revision-de-viabilidad.md).
3. **El veredicto** es uno de tres: viable, viable con condiciones o no viable.
4. **Lo viable** se integra a la propuesta y a las notas de agente. Lo que depende de otras personas pasa a las [preguntas abiertas](../01-contexto/preguntas-abiertas.md).
5. **La validación** la hacen Daniel, contra su forma de trabajar, y Fabián, contra la plataforma. Queda en la [bitácora](../00-bitacora.md).

## Los ocho criterios

| # | Criterio | Qué se pregunta | Evidencia que se pide | No es viable si… |
|---|---|---|---|---|
| 1 | **Acceso** | ¿Cada dato tiene una vía permitida, de los niveles A a E? | La nota de cada cuenta, las condiciones de uso de la plataforma, el rol oficial que se usaría | Hay que eludir un control, usar la sesión o la contraseña de otra persona, o ir contra las condiciones de uso |
| 2 | **Integración** | ¿Usa lo que ya existe, como Plaid hacia el módulo de gastos o el MCP de la plataforma, sin duplicar al equipo técnico? | Qué ofrece hoy la plataforma y la respuesta de Fabián ([P-29](../01-contexto/preguntas-abiertas.md)) | Duplica algo que el equipo técnico ya hace o va a hacer (R8) |
| 3 | **Datos** | ¿Se conocen el formato, el volumen, los repetidos, las fechas y la moneda? | Un ejemplo sintético con la forma real y las dudas abiertas del [levantamiento](../02-entendimiento/IFCORE-619-levantamiento.md) | Depende de un dato que nadie puede entregar |
| 4 | **Cálculo** | ¿Las cifras las produce código que se puede probar? | Qué calcula el código y qué redacta el modelo de lenguaje | Una cifra sale del texto de un modelo |
| 5 | **Seguridad** | ¿Las credenciales están fuera del modelo, el acceso es de solo lectura en el origen y leer correo está separado de escribir? | El mapa de permisos de cada agente | Un mismo agente lee correo y escribe en el ERP o envía correos |
| 6 | **Operación** | ¿Dónde corre, quién lo usa si Daniel no está, qué pasa si falla y cuánto cuesta mantenerlo? | La vuelta al proceso manual, el responsable y lo que pidió Daniel: sin él, portable, Excel y luego ERP, sin otra plataforma, desde el teléfono | Solo funciona en el equipo o en la sesión de una persona (RG-13), o nadie puede mantenerlo (RG-12) |
| 7 | **Autonomía** | ¿Cada etapa tiene su escalón inicial y su punto de aprobación? | La tabla de etapas del agente | Ejecuta sin aprobación algo que la metodología pide aprobar siempre: pagos, envíos externos o crear programas de fidelidad |
| 8 | **Prueba mínima** | ¿La parte de mayor riesgo se puede demostrar con datos ficticios? | Un ensayo en `laboratorio/` con su resultado | — Si no se puede probar sin datos o accesos reales, el veredicto queda «con condiciones» |

## Veredictos

- **Viable:** cumple los ocho criterios, cada uno con su evidencia.
- **Viable con condiciones:** cumple, pero depende de algo por confirmar. Cada condición queda con su pregunta abierta y su responsable.
- **No viable:** falla en algún criterio de la última columna. Se anota el motivo y qué alternativa queda, incluida «no automatizar» o «automatizar una parte».

En Obsidian, el [tablero](../00-tablero.base) agrupa las revisiones por veredicto.
