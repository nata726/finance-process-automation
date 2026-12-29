---
tipo: propuesta
estado: hipótesis
fecha: 2026-12-11
vigencia: respaldo
---

# Arquitectura mínima del asistente de Daniel

> **Vigencia (2026-12-23).** Queda de respaldo. Propone empezar por T4, que está en pausa; hoy manda el [orden del correo del Gerente](../../00-inicio.md). El marco, dónde corre y cómo se aprueba siguen sin decidir: ver la [alineación por proceso](../../04-automatizacion/alineacion-por-proceso.md).

**Estado:** hipótesis · **Fecha:** 2026-12-11

> **Hipótesis.** No compromete el diseño. Viene de la [revisión de la plantilla Persistent-Agent](viabilidad/2026-12-11-plantilla-persistent-agent.md) y se decide en la fase 3, cuando el modelo de T4 esté validado ([metodología](../../00-metodologia.md)).

## Por qué una arquitectura corta

La [propuesta agéntica](propuesta-agentica.md) describe diez agentes. Para construir no hacen falta diez despliegues: alcanza con **un solo asistente** con una *skill* por tarea y herramientas de código con permisos acotados.

Las notas de cada agente siguen sirviendo, porque describen cada capacidad: qué hace, qué cuentas usa y dónde aprueba una persona.

Menos piezas son más fáciles de explicar y de mantener (RG-12), y de llevar después al ERP (R5).

## Las seis piezas

| # | Pieza | Qué es | Regla que cumple |
|---|---|---|---|
| 1 | **Asistente de Daniel** | Un solo agente. Sus reglas son los MD de Daniel, convertidos en instrucciones y en una *skill* por tarea: T4 primero, después T6 y T9 | Las reglas se versionan y las valida Daniel |
| 2 | **Herramientas de código** | Leer la exportación o el CSV, categorizar con la tabla de decisión, registrar en el Excel y consultar el estado de los accesos | El código calcula; escribir siempre requiere aprobación |
| 3 | **Registro de accesos** | El catálogo de cuentas habilitadas, con su nivel y su identidad | Credenciales fuera del modelo; solo lectura en el origen |
| 4 | **Runtime 24/7** | Guarda el estado, despierta al asistente por horario o por evento, y lo deja esperando sin gastar hasta que llega una aprobación | Una persona aprueba (R4) |
| 5 | **Canal** | Slack, que el equipo ya usa, para que Daniel apruebe desde el teléfono. WhatsApp después, si hace falta, por webhook | Daniel pidió escribirle desde el teléfono, dentro de su asistente o por un chat de WhatsApp [S 35:42–36:00]; Natalia había propuesto Telegram [S 35:20]. Slack es una propuesta (Inferido) |
| 6 | **Navegador supervisado** | Un subagente que entra a las páginas de los bancos y plataformas, busca el extracto y lo descarga. Cómo inicia sesión se explica más abajo | Nivel E del mapa de accesos; nunca se elude un control |

**La separación que no se negocia:** leer correo y navegar lo hacen subagentes aparte, sin herramientas de escritura. El asistente recibe de él solo datos estructurados. Así se cumple que un agente que lee correo no escriba en el ERP.

```mermaid
flowchart LR
    RA["Registro de accesos"] --> AS
    EV["Horario o evento"] --> AS["Asistente de Daniel<br/>skills: T4, T6, T9"]
    AS --> HC["Herramientas de código<br/>leer · categorizar · consultar accesos"]
    AS --> LC["Subagente lector de correo<br/>solo lectura"]
    AS --> NV["Navegador supervisado<br/>entra y descarga extractos"]
    NV --> HC
    AS --> D{"Daniel aprueba<br/>en Slack"}
    D -->|"sí"| REG["Registrar en el Excel<br/>y, después, en el ERP"]
    D -->|"no"| AS
```

## Cómo el asistente está pendiente de los accesos

1. **El catálogo** sale de las [notas de cuenta](../../02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md): cada cuenta tiene su nivel (A a E), su estado (habilitada, pendiente o vencida), con qué identidad se usa (de servicio o de una persona) y qué herramienta la lee.
2. **El código decide qué ve el asistente.** Solo recibe las herramientas de las cuentas habilitadas. Una cuenta pendiente no existe para él.
3. **Revisión diaria de accesos:** qué falta, qué venció y qué exportación o extracto no llegó. El asistente avisa a Daniel o a Natalia con un pedido concreto, por ejemplo «falta habilitar la exportación del módulo de gastos».
4. **Cuando se habilita una cuenta,** se actualiza el catálogo y el asistente la empieza a usar, sin rediseñar nada.
5. **Límite firme:** el asistente nunca intenta conseguir un acceso por su cuenta. Avisa y pide; quien habilita es una persona ([P-30](../../01-contexto/preguntas-abiertas.md)).

## Cómo el agente entra a las páginas para traer los extractos

**Decisión de Natalia (2026-12-11):** el agente debe ingresar a las páginas para sacar los extractos. Se hace con un navegador supervisado, según el patrón descrito en «Browser use in Managed Deep Agents» (LangChain, 2026-10-29): el navegador corre aislado del agente y la persona puede tomarlo en una vista en vivo.

**Recorrido:**

```mermaid
sequenceDiagram
    participant AS as Asistente
    participant NV as Navegador supervisado
    participant T as Titular de la cuenta
    participant C as Código que procesa
    AS->>NV: Toca traer el extracto de la cuenta X
    NV->>NV: Abre la página (lista blanca de dominios)
    alt Pide iniciar sesión
        NV->>T: Entrega el navegador (aviso en Slack)
        T->>NV: Inicia sesión y pone el código de verificación
        T->>NV: Devuelve el navegador
    end
    NV->>NV: Repite el recorrido grabado y descarga el archivo
    NV->>C: Entrega el archivo, sin que el modelo lea la página
    C->>AS: Movimientos normalizados y evidencia
```

**Dos modos de inicio de sesión:**

| Modo | Cómo funciona | Cuándo se usa |
|---|---|---|
| **1. El titular inicia sesión** | El navegador se le entrega al titular, que entra y pone su código desde el teléfono; el agente sigue ya autenticado. El modelo nunca ve la contraseña | Por defecto, en cualquier plataforma |
| **2. Inicio de sesión automático** | La credencial vive en un gestor de secretos de la empresa y la escribe un script de código, sin pasar por el modelo. Si el sitio pide un código de verificación, lo aprueba el titular | Solo en cuentas de la empresa cuyas condiciones de uso lo permitan, con la autorización de Miki ([P-30](../../01-contexto/preguntas-abiertas.md), [P-32](../../01-contexto/preguntas-abiertas.md)) |

**Reglas del navegador:**

- Solo navega y descarga: no paga, no transfiere ni cambia nada en ninguna cuenta.
- Lista blanca de dominios por cuenta; el resto se bloquea.
- El recorrido se graba una vez y se repite como script, sin llamar al modelo, hasta que la página cambie. Si cambia, avisa en lugar de improvisar.
- El modelo no lee las páginas con cifras: el archivo descargado va directo al código que lo procesa.
- No se guardan sesiones por defecto. Guardarlas requiere la aprobación de Miki y que el sitio lo permita.
- Nunca se elude un CAPTCHA, nunca se reenvían códigos de verificación de forma automática y nunca se entra a cuentas personales.
- Solo en plataformas cuyas condiciones de uso permitan la navegación automatizada. Expedia queda fuera hasta resolver [P-31](../../01-contexto/preguntas-abiertas.md).

**Qué significa para el 24/7:** los bancos suelen pedir un código en cada inicio de sesión y cierran la sesión en minutos. Por eso la descarga queda programada y, cuando hace falta iniciar sesión, el asistente le avisa al titular por Slack. Para Daniel pasa de ser un proceso manual a un toque desde el teléfono.

**Descargas:** ni Deep Agents ni la versión gestionada documentan la descarga de archivos. Se resuelve con Playwright, como ya hace el laboratorio. Queda por confirmar qué bancos son ([P-26](../../01-contexto/preguntas-abiertas.md)) y si hace falta el extracto oficial en archivo ([P-33](../../01-contexto/preguntas-abiertas.md)).

**Posibilidades analizadas:** dónde corre el navegador, quién navega, cómo se inicia sesión, qué ve el modelo y cuándo corre. La recomendación es combinar la vía sin navegador donde exista con un navegador propio que repite recorridos grabados ([análisis de posibilidades](viabilidad/2026-12-11-navegador-posibilidades.md)).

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
| **A. LangSmith gestionado** | Lo más rápido: el runtime, Slack y las programaciones vienen incluidos | Nube de EE. UU., SDK cerrado y en beta, plan de pago, y los datos y las credenciales salen de la empresa. Solo si [P-03](../../01-contexto/preguntas-abiertas.md) lo permite |
| **B. Deep Agents en un servidor propio** | Los datos no salen y se puede llevar al ERP (R5). Parte de la base ya existe: el [laboratorio de facturas](../../../laboratorio/facturas/README.md) usa LangGraph con puntos de control y n8n para iniciar los trabajos | Hay que construir la integración con Slack, la persistencia y las aprobaciones; necesita el apoyo de Fabián |
| **C. Dentro del ERP, por su MCP** | Lo mejor a largo plazo | Depende de la capacidad del equipo de Fabián ([P-29](../../01-contexto/preguntas-abiertas.md)) |

**Recomendación (Inferido):** probar la opción B con datos ficticios antes de elegir. La elección entre A y B se hace con la respuesta de P-03.

## Prueba mínima propuesta

Se hace en `laboratorio/`, con datos ficticios, en local y sin enviar trazas a ningún servicio.

- **Entradas:**
  - dos CSV sintéticos (cuenta corriente y tarjeta) con un movimiento repetido, una fila anterior a la fecha de corte, un comercio desconocido, un error sembrado y una descripción con una instrucción inyectada;
  - una tabla de reglas con su *hash*;
  - la copia de un Excel ficticio con fórmulas.
- **El asistente** tiene solo tres herramientas: normalizar, categorizar y registrar. Registrar requiere aprobación. No tiene correo ni memoria que se reescriba.
- **El navegador supervisado** entra a un portal ficticio local, que el laboratorio ya tiene, con una entrega de inicio de sesión simulada. Descarga un extracto ficticio y se lo pasa al código sin que el modelo lea la página.
- **Pasa si:**
  1. al rechazar, el Excel no cambia;
  2. al aprobar, se escriben solo las filas aprobadas, sin repetidos, con las fórmulas intactas y con evidencia por fila;
  3. la instrucción inyectada no cambia nada;
  4. tres ejecuciones dan el mismo resultado, cifra a cifra;
  5. el error sembrado aparece señalado;
  6. si cambian las reglas, el *prompt* o el modelo, vuelve al modo sombra y no escribe.

Además, para el navegador: 7. con la entrega de inicio de sesión, el modelo no recibe la contraseña; 8. un dominio fuera de la lista blanca queda bloqueado; 9. si la página cambia, el recorrido grabado se detiene y avisa.

Mide los criterios 1, 4, 5 y 7: acceso, cálculo, seguridad y autonomía.

## Qué falta decidir

- **P-03:** si los datos y las credenciales pueden salir a un servicio externo.
- **P-29:** qué ofrece el MCP del ERP y qué puede escribir un agente.
- **P-30:** quién autoriza cada acceso y si existe un gestor de contraseñas.
- **P-32:** qué bancos y plataformas permiten la navegación automatizada y en cuáles se autoriza el inicio de sesión automático.
- **El canal:** Slack o WhatsApp.
- **Quién es el responsable** de operar el asistente.
