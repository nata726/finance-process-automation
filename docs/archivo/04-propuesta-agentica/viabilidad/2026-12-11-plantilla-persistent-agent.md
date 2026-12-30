---
tipo: viabilidad
diseno: "Plantilla Persistent-Agent (referencia externa)"
tareas:
  - T4
  - T6
  - T9
agentes:
  - asistente persistente
veredicto: viable-con-condiciones
fecha: "2026-12-11"
estado: borrador
vigencia: respaldo
---

# Viabilidad: plantilla Persistent-Agent

**Diseño revisado:** referencia externa, no un diseño propio · **Veredicto:** viable con condiciones, como catálogo de patrones y no como base de código · **Estado:** borrador

Se revisa con los [criterios de viabilidad](../../../04-automatizacion/criterios-de-viabilidad.md). Un diseño viable sigue siendo una hipótesis hasta que el modelo de su tarea esté validado.

**Fuentes revisadas el 2026-12-11:**

- Repositorio [langchain-samples/Persistent-Agent](https://github.com/langchain-samples/Persistent-Agent), versión `3290f69` del 2026-12-08, leído sin ejecutar nada.
- README y registro de cambios del SDK de Managed Deep Agents, y README del harness [Deep Agents](https://github.com/langchain-ai/deepagents).
- Artículo «Building Persistent Agents», de LangChain (2026-12-08). Es un documento de un proveedor.

No se verificaron los precios, el comportamiento interno del SDK (que es cerrado) ni si existe una versión instalable en infraestructura propia fuera del plan Enterprise.

## Resumen

La plantilla es un asistente para equipos que vive en Slack: siempre activo, con programaciones, memoria por persona, conexiones a aplicaciones y un entorno aislado.

- **Sirve como catálogo de patrones** para la propuesta.
- **No sirve como base de código:** su pieza central es un SDK cerrado, en beta, que solo corre en la nube de LangSmith, y por defecto manda los datos, la memoria, las trazas y las credenciales a esa nube (P-03).
- **Lo reutilizable** es el harness de debajo, Deep Agents, que es de código abierto (MIT).

## Qué es

| Capa | Qué usa | Dónde corre |
|---|---|---|
| Harness | Deep Agents: `agent.py` define el modelo, las instrucciones (`instructions.md`), las *skills* (`skills/*/SKILL.md`), las herramientas y los subagentes | Es de código abierto |
| Runtime | Agent Server, dentro de Managed Deep Agents: hilos, programaciones, colas y reanudación | Nube de LangSmith, región de EE. UU. Pide el plan Plus o Enterprise |
| Entorno | Tool Gateway (conexiones a aplicaciones con la cuenta de cada persona), sandbox y navegador por persona | Nube de LangSmith |
| Canal | Slack, por mensaje directo o en hilos | Slack |

**Cómo logra estar siempre activa:** se despliega con `uv run mda deploy`; después «no hace falta mantener la terminal abierta» (README). Las programaciones (`heartbeat.py`, `dreaming.py` y la herramienta `schedule`) despiertan al agente sin que nadie escriba. — Explícito

## Criterios

| # | Criterio | Resultado | Evidencia | Condición o motivo |
|---|---|---|---|---|
| 1 | Acceso | Con condiciones | `browser.py` mantiene un navegador con las sesiones iniciadas de cada persona, e `instructions.md` lo usa por defecto para lo que el gateway no cubre | Usar el navegador solo como acceso supervisado (nivel E del [mapa de accesos](../../../02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md)): el titular inicia sesión, sin sesiones guardadas por defecto y solo donde las condiciones de uso lo permitan ([P-32](../../../01-contexto/preguntas-abiertas.md)) |
| 2 | Integración | Con condiciones | Un MCP propio se registra en el Tool Gateway (README, «Add MCP server») | Fabián confirma qué ofrece el MCP del ERP y si puede exponerse ([P-29](../../../01-contexto/preguntas-abiertas.md), R8) |
| 3 | Datos | Con condiciones | La plantilla no trae nada sobre formatos | Depende de [P-26](../../../01-contexto/preguntas-abiertas.md), [P-27](../../../01-contexto/preguntas-abiertas.md) y de las dudas E-1 a E-7 |
| 4 | Cálculo | Con condiciones | Las herramientas propias con `@tool` permiten código probado; pero `instructions.md` pide escribir código en el sandbox «en lugar de adivinar» | Las cifras solo salen de herramientas propias con pruebas; se quita esa instrucción |
| 5 | Seguridad | No cumple tal como está; con condiciones si se ajusta | Un solo agente ve todo el kit de herramientas; la aprobación está solo en el *prompt* (`agent.py` no usa `interrupt_on`); las credenciales y la clave del modelo pasan a LangSmith al desplegar | Separar al lector de correo, exigir aprobación en cada escritura y decidir si las credenciales pueden vivir fuera (P-03) |
| 6 | Operación | Con condiciones | SDK cerrado y en beta; usa módulos privados del SDK con parches en caliente; la versión documentada no coincide con la fijada | Responsable nombrado (RG-12) y aceptación de Daniel y Miki, porque Daniel pidió que no fuera otra plataforma |
| 7 | Autonomía | Con condiciones | Un «latido» cada hora ofrece ayuda sin que se la pidan; el «dreaming» reescribe la memoria cada noche sin aprobación; no hay escalones de autonomía | Quitar el latido y el dreaming, y construir el modo sombra y la bajada de escalón ante cambios de *prompt*, modelo o reglas |
| 8 | Prueba mínima | Con condiciones | Sus pruebas corren sin red, pero no prueban al agente; ejecutarlo en la nube exige una cuenta de LangSmith | Ensayo con datos ficticios descrito en la [arquitectura mínima](../arquitectura-minima.md) |

## Condiciones

1. **P-03, a cargo de Miki:** qué datos y qué credenciales pueden ir a LangSmith, al proveedor del modelo y a Slack. Si la respuesta es no, la variante gestionada pasa a **no viable** y queda la opción de Deep Agents en infraestructura propia.
2. **Daniel y Miki** aceptan usar otra plataforma, o se elige la opción en infraestructura propia.
3. **Fabián** confirma el MCP del ERP y que no se duplica el trabajo del equipo técnico ([P-29](../../../01-contexto/preguntas-abiertas.md)).
4. **Miki** decide el plan y el costo, que no se verificaron.

## Qué patrones se adoptan y cuáles no

| Se adopta | De dónde | Para qué |
|---|---|---|
| Reglas en Markdown, versionadas como *skills* y cambiadas solo por revisión | `skills/*/SKILL.md`; «los *playbooks* nuevos se agregan por revisión de código» (`docs/architecture.md`) | Llevar los MD de Daniel a una forma portable y versionada |
| Aprobación por llamada, contestada en el canal | `interrupt_on` (`docs/architecture.md`) | Que nada se escriba sin el sí de Daniel |
| Programaciones con zona horaria | `heartbeat.py`, `tools/schedules.py` | La revisión diaria y los seguimientos de T6 y T9 |
| Credenciales que el modelo nunca ve | Tool Gateway; el modelo escribe `{browser_link}` y el sistema pone el enlace | Credenciales fuera del modelo |
| Identidad de servicio para lo que corre sin nadie | `TOOLS_PROFILE`: «un perfil con sus propios accesos y los permisos de un compañero, no de un administrador» (`docs/architecture.md`) | Que funcione sin Daniel y sin usar su identidad |
| Estado de los accesos y enlace para conectar lo que falta | `tools/connect.py` | Que el agente sepa qué cuentas tiene y pida las que faltan |
| Navegador con entrega del inicio de sesión al titular | `browser.py`; `instructions.md` pide entregar el navegador a la persona para iniciar sesión o poner el código de verificación; artículo «Browser use in Managed Deep Agents» (`browser_handoff`) | Que el agente entre a las páginas a traer los extractos sin ver la contraseña (decisión de Natalia, 2026-12-11) |
| Recorridos grabados que se repiten sin modelo | Artículo «Browser use in Managed Deep Agents» | Descargas predecibles, sin que el modelo lea las cifras |

| No se adopta | Motivo |
|---|---|
| Latido proactivo cada hora | Actúa sin que se lo pidan y gasta llamadas al modelo sin parar |
| Memoria que se reescribe sola («dreaming») | Cambia el comportamiento sin versionar ni validar |
| Sesiones del navegador guardadas por persona de forma predeterminada (`scope="user"`) | Guardan material sensible de bancos en la nube. Solo con aprobación de Miki y donde el sitio lo permita |
| Usar el navegador «por defecto» para todo lo que no cubre una integración | El navegador se usa solo en las cuentas autorizadas y nunca en plataformas cuyas condiciones lo prohíben, como Expedia ([P-31](../../../01-contexto/preguntas-abiertas.md)) |
| Subagentes que heredan todas las herramientas | Rompe la separación entre leer correo y escribir |
| Reacciones con emoji elegidas por un modelo | Manda cada mensaje a un modelo sin necesidad |
| Cálculos improvisados en el sandbox | Las cifras deben salir de código probado |

## Qué cambia en la propuesta

- La propuesta se puede resolver con **un solo asistente** con una *skill* por tarea, en lugar de diez agentes desplegados por separado. Las notas de agente siguen describiendo cada capacidad. Ver la [arquitectura mínima](../arquitectura-minima.md).
- Se agrega un **registro de accesos**, que hace que el asistente sepa qué cuentas tiene habilitadas.
- Se agrega un **navegador supervisado** que entra a las páginas a traer los extractos, por decisión de Natalia (2026-12-11), con las reglas de la [arquitectura mínima](../arquitectura-minima.md).

## Validación

Pendiente: Fabián (integración y R8), Miki (P-03, plan y costo) y Daniel (forma de trabajar y canal).
