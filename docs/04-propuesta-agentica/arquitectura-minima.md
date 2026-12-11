---
tipo: propuesta
estado: hipótesis
fecha: 2026-12-11
---

# Arquitectura mínima del asistente de Daniel

**Estado:** hipótesis · **Fecha:** 2026-12-11

> **Hipótesis.** No compromete el diseño. Viene de la [revisión de la plantilla Persistent-Agent](viabilidad/2026-12-11-plantilla-persistent-agent.md) y se decide en la fase 3, cuando el modelo de T4 esté validado ([metodología](../00-metodologia.md)).

## Por qué una arquitectura corta

La [propuesta agéntica](propuesta-agentica.md) describe diez agentes. Para construir no hacen falta diez despliegues: alcanza con **un solo asistente** con una *skill* por tarea y herramientas de código con permisos acotados.

Las notas de cada agente siguen sirviendo, porque describen cada capacidad: qué hace, qué cuentas usa y dónde aprueba una persona.

Menos piezas son más fáciles de explicar y de mantener (RG-12), y de llevar después al ERP (R5).

## Las cinco piezas

| # | Pieza | Qué es | Regla que cumple |
|---|---|---|---|
| 1 | **Asistente de Daniel** | Un solo agente. Sus reglas son los MD de Daniel, convertidos en instrucciones y en una *skill* por tarea: T4 primero, después T6 y T9 | Las reglas se versionan y las valida Daniel |
| 2 | **Herramientas de código** | Leer la exportación o el CSV, categorizar con la tabla de decisión, registrar en el Excel y consultar el estado de los accesos | El código calcula; escribir siempre requiere aprobación |
| 3 | **Registro de accesos** | El catálogo de cuentas habilitadas, con su nivel y su identidad | Credenciales fuera del modelo; solo lectura en el origen |
| 4 | **Runtime 24/7** | Guarda el estado, despierta al asistente por horario o por evento, y lo deja esperando sin gastar hasta que llega una aprobación | Una persona aprueba (R4) |
| 5 | **Canal** | Slack, que el equipo ya usa, para que Daniel apruebe desde el teléfono. WhatsApp después, si hace falta, por webhook | Lo pidió Daniel [S 35:42–36:00] |

**La separación que no se negocia:** leer correo lo hace un subagente aparte, sin herramientas de escritura. El asistente recibe de él solo datos estructurados. Así se cumple que un agente que lee correo no escriba en el ERP.

```mermaid
flowchart LR
    RA["Registro de accesos"] --> AS
    EV["Horario o evento"] --> AS["Asistente de Daniel<br/>skills: T4, T6, T9"]
    AS --> HC["Herramientas de código<br/>leer · categorizar · consultar accesos"]
    AS --> LC["Subagente lector de correo<br/>solo lectura"]
    AS --> D{"Daniel aprueba<br/>en Slack"}
    D -->|"sí"| REG["Registrar en el Excel<br/>y, después, en el ERP"]
    D -->|"no"| AS
```

## Cómo el asistente está pendiente de los accesos

1. **El catálogo** sale de las [notas de cuenta](../02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md): cada cuenta tiene su nivel (A a E), su estado (habilitada, pendiente o vencida), con qué identidad se usa (de servicio o de una persona) y qué herramienta la lee.
2. **El código decide qué ve el asistente.** Solo recibe las herramientas de las cuentas habilitadas. Una cuenta pendiente no existe para él.
3. **Revisión diaria de accesos:** qué falta, qué venció y qué exportación o extracto no llegó. El asistente avisa a Daniel o a Natalia con un pedido concreto, por ejemplo «falta habilitar la exportación del módulo de gastos».
4. **Cuando se habilita una cuenta,** se actualiza el catálogo y el asistente la empieza a usar, sin rediseñar nada.
5. **Límite firme:** el asistente nunca intenta conseguir un acceso por su cuenta. Avisa y pide; quien habilita es una persona ([P-30](../01-contexto/preguntas-abiertas.md)).

## Cómo funciona 24/7

Estar disponible 24/7 no significa tener un programa encendido todo el tiempo. Significa tres cosas:

- **Vive en un servidor,** no en el portátil de Daniel (RG-13).
- **Se despierta** por horario (la revisión diaria, los seguimientos de millas y reembolsos) o por evento (llega un extracto, Daniel escribe).
- **Espera sin gastar** mientras falta una aprobación, y retoma donde quedó, aunque pasen días.

**Para que funcione sin Daniel,** lo que corre solo usa una **identidad de servicio** con permisos de lectura, nunca la identidad de Daniel. Su identidad solo se usa cuando él mismo pide algo por su mensaje directo.

**Lo que hace falta:**

- un servidor siempre encendido;
- una base de datos para el estado;
- programaciones;
- el canal;
- un registro de evidencia;
- un responsable;
- un interruptor para apagarlo.

## Dónde puede vivir

| Opción | A favor | En contra |
|---|---|---|
| **A. LangSmith gestionado** | Lo más rápido: el runtime, Slack y las programaciones vienen incluidos | Nube de EE. UU., SDK cerrado y en beta, plan de pago, y los datos y las credenciales salen de la empresa. Solo si [P-03](../01-contexto/preguntas-abiertas.md) lo permite |
| **B. Deep Agents en un servidor propio** | Los datos no salen y se puede llevar al ERP (R5). Parte de la base ya existe: el [laboratorio de facturas](../../laboratorio/facturas/README.md) usa LangGraph con puntos de control y n8n para iniciar los trabajos | Hay que construir la integración con Slack, la persistencia y las aprobaciones; necesita el apoyo de Fabián |
| **C. Dentro del ERP, por su MCP** | Lo mejor a largo plazo | Depende de la capacidad del equipo de Fabián ([P-29](../01-contexto/preguntas-abiertas.md)) |

**Recomendación (Inferido):** probar la opción B con datos ficticios antes de elegir. La elección entre A y B se hace con la respuesta de P-03.

## Prueba mínima propuesta

Se hace en `laboratorio/`, con datos ficticios, en local y sin enviar trazas a ningún servicio.

- **Entradas:**
  - dos CSV sintéticos (cuenta corriente y tarjeta) con un movimiento repetido, una fila anterior a la fecha de corte, un comercio desconocido, un error sembrado y una descripción con una instrucción inyectada;
  - una tabla de reglas con su *hash*;
  - la copia de un Excel ficticio con fórmulas.
- **El asistente** tiene solo tres herramientas: normalizar, categorizar y registrar. Registrar requiere aprobación. No tiene correo, navegador ni memoria que se reescriba.
- **Pasa si:**
  1. al rechazar, el Excel no cambia;
  2. al aprobar, se escriben solo las filas aprobadas, sin repetidos, con las fórmulas intactas y con evidencia por fila;
  3. la instrucción inyectada no cambia nada;
  4. tres ejecuciones dan el mismo resultado, cifra a cifra;
  5. el error sembrado aparece señalado;
  6. si cambian las reglas, el *prompt* o el modelo, vuelve al modo sombra y no escribe.

Mide los criterios 4, 5 y 7: cálculo, seguridad y autonomía.

## Qué falta decidir

- **P-03:** si los datos y las credenciales pueden salir a un servicio externo.
- **P-29:** qué ofrece el MCP del ERP y qué puede escribir un agente.
- **P-30:** quién autoriza cada acceso y si existe un gestor de contraseñas.
- **El canal:** Slack o WhatsApp.
- **Quién es el responsable** de operar el asistente.
