---
tipo: viabilidad
diseno: "Navegador que entra a las páginas para traer los extractos"
tareas:
  - T4
  - T6
  - T7
agentes:
  - navegador supervisado
veredicto: viable-con-condiciones
fecha: "2026-12-11"
estado: borrador
vigencia: respaldo
---

# Viabilidad: posibilidades del navegador para traer los extractos

> **Vigencia (2026-12-23).** Queda de respaldo. Su fin es traer extractos del banco, y eso está en pausa desde el 2026-12-21; hoy manda el [orden del correo del Gerente](../../../00-inicio.md). Las reglas de entrada a páginas se deciden en la [alineación por proceso](../../../04-automatizacion/alineacion-por-proceso.md).

**Diseño revisado:** el navegador supervisado de la [arquitectura mínima](../arquitectura-minima.md) · **Veredicto:** viable con condiciones, para la combinación recomendada · **Estado:** borrador

Se revisa con los [criterios de viabilidad](../../../04-automatizacion/criterios-de-viabilidad.md). Parte de la decisión de Natalia del 2026-12-11: el agente debe entrar a las páginas para sacar los extractos. Un diseño viable sigue siendo una hipótesis hasta que el modelo de su tarea esté validado.

## Resumen

Hay cuatro formas de hacerlo, y conviene combinar dos:

1. Para cada cuenta, **primero la vía sin navegador** (integración, API o correo), si existe.
2. Donde no la hay, o donde hace falta el extracto oficial en archivo, un **navegador propio que repite un recorrido grabado**: el titular inicia sesión y el modelo no lee las páginas con cifras.

La versión gestionada de LangSmith queda como atajo solo si P-03 lo permite. Los navegadores en la nube de un tercero quedan descartados por ahora.

## Fuentes revisadas el 2026-12-11

- Artículo «Browser use in Managed Deep Agents», de LangChain (2026-10-29).
- Artículo «How we optimized browser use for Deep Agents», de LangChain (2026-11-03).
- Documentación de [browser use en Deep Agents de código abierto](https://docs.langchain.com/oss/python/deepagents/browser-use), de [browser use en Managed Deep Agents](https://docs.langchain.com/langsmith/python/managed-deep-agents-browser-use) y del [proveedor Browserbase](https://docs.langchain.com/oss/python/integrations/providers/browserbase).
- README de [Stagehand](https://github.com/browserbase/stagehand), de licencia MIT.
- El [laboratorio de facturas](../../../../laboratorio/facturas/README.md), en particular `lab/tools.py`, `lab/graph.py`, `lab/audit.py` y `lab/portal.py`.

**Lo que no está documentado en ninguna de esas fuentes:** descargar archivos con el navegador del agente, usar el navegador en una ejecución programada sin persona presente, y cómo se resuelven el MFA o el CAPTCHA sin una persona. — Explícito (ausencia verificada en las páginas leídas)

## Cinco ejes de decisión

| Eje | Posibilidades |
|---|---|
| **1. Quién navega** | a) El agente navega cada vez, leyendo la página con el modelo · b) Un recorrido grabado como script determinista, con el agente solo orquestando · c) **Híbrido:** se explora con el agente usando datos ficticios o con supervisión y se graba; en producción corre el script, y si la página cambia, el agente propone el arreglo y una persona lo aprueba |
| **2. Dónde corre** | a) Sandbox de LangSmith gestionado · b) **Chrome en un servidor propio**, con Deep Agents de código abierto y Stagehand o Playwright · c) Nube de un tercero (Browserbase) · d) El equipo de Daniel, como hoy (RG-13) |
| **3. Cómo se inicia sesión** | a) **El titular entra en una vista en vivo** y devuelve el navegador · b) Inicio automático: la credencial está en un gestor de secretos y la escribe código; el código de verificación lo aprueba el titular · c) Sesión guardada con cookies o perfil · d) Sin inicio de sesión: integración, API o correo con adjunto |
| **4. Qué ve el modelo** | Las páginas con cifras, por capturas o por el árbol de la página, **frente a** solo metadatos: el archivo descargado va directo al código que lo procesa |
| **5. Cuándo corre** | Programado en horas en que el titular está disponible, con aviso por Slack y reintento si el enlace de entrega caduca, **frente a** desatendido, que solo es posible con inicio automático y sin MFA en cada ingreso |

**Qué dicen las fuentes sobre cada eje:**

- **Eje 1.** El artículo de Managed Deep Agents permite guardar un recorrido que funcionó y repetirlo «sin llamadas al modelo hasta que la página cambie». Stagehand agrupa varias acciones en una sola llamada, que corre sin decisiones del modelo entre pasos. — Explícito
- **Eje 2.** Deep Agents de código abierto puede usar Chrome local «en tu máquina o en un sandbox», sin cuenta de proveedor. La versión gestionada corre en LangSmith. — Explícito
- **Eje 3.**
  - La entrega del navegador a una persona (`browser_handoff`) solo existe en la versión gestionada; su enlace caduca a los 15 minutos. — Explícito
  - Stagehand rellena la credencial desde el entorno con selectores, para que «no llegue al modelo». — Explícito
  - Las cookies persisten con un directorio de perfil. Ese directorio hay que protegerlo como un secreto. — Inferido
- **Eje 4.** Las grabaciones de la versión gestionada capturan el contenido de la página; solo enmascaran los campos de contraseña. — Explícito
- **Eje 5.** Ninguna fuente describe ejecuciones programadas con navegador. — Explícito (ausencia)

## Cuatro escenarios

| Escenario | Qué es | A favor | En contra | Veredicto preliminar |
|---|---|---|---|---|
| **E1. Gestionado** | Navegador de LangSmith con entrega del inicio de sesión, lista de dominios permitidos y una sesión nueva por hilo | La entrega al titular ya viene hecha; es lo más rápido | Nube de EE. UU., SDK cerrado y en beta; las páginas del banco pasan por LangSmith y por el proveedor del modelo; las grabaciones capturan cifras; no documenta descargas | Con condiciones: solo si [P-03](../../../01-contexto/preguntas-abiertas.md) lo permite |
| **E2. Propio** | Deep Agents de código abierto que dispara un script de Playwright en un servidor propio, partiendo del laboratorio | Los datos no salen; es determinista y se puede probar; se puede llevar al ERP (R5); la mitad ya existe | Hay que construir la entrega al titular, la pausa, el verificador de CSV y XLSX y el parser; necesita servidor y responsable | **Viable con condiciones (recomendado)** |
| **E3. Tercero** | Navegadores de Browserbase con un agente propio | Vista en vivo, grabaciones, contextos persistentes | Otro proveedor procesa las páginas del banco (P-03). Ofrece funciones para evitar la detección de bots («Verified mode», proxies residenciales) que no se usan, por la regla de no eludir controles | No recomendado por ahora |
| **E4. Sin navegador** | Plaid y la exportación del módulo de gastos (C), la API de nómina, el correo por OAuth (B) | Menos riesgo y menos mantenimiento | Puede no dar el extracto oficial en archivo; depende de [P-29](../../../01-contexto/preguntas-abiertas.md) | Viable donde exista la integración |

**Criterios, para la combinación recomendada (E4 + E2):**

| # | Criterio | Resultado | Evidencia o condición |
|---|---|---|---|
| 1 | Acceso | Con condiciones | Solo en plataformas cuyas condiciones lo permitan; el inicio de sesión lo hace el titular ([P-32](../../../01-contexto/preguntas-abiertas.md)) |
| 2 | Integración | Con condiciones | Primero Plaid y el módulo de gastos; Fabián confirma la exportación (P-29) |
| 3 | Datos | Con condiciones | Formato real de los extractos por confirmar ([P-26](../../../01-contexto/preguntas-abiertas.md)) |
| 4 | Cálculo | Cumple | El archivo va directo al código; el modelo no lee cifras |
| 5 | Seguridad | Con condiciones | Lista blanca, sin sesiones guardadas por defecto, navegador sin herramientas de escritura; el laboratorio ya bloquea dominios y websockets (`lab/tools.py`) |
| 6 | Operación | Con condiciones | Servidor y responsable por definir; si la página cambia, el script se detiene y avisa |
| 7 | Autonomía | Con condiciones | El titular inicia sesión; las reparaciones del recorrido las aprueba una persona |
| 8 | Prueba mínima | Con condiciones | Requiere ampliar el laboratorio (ver abajo) y decidir incluir bancos en el piloto |

## Recomendación (Inferido)

**Combinar E4 y E2, con quién navega en modo híbrido (eje 1c) y con el titular iniciando sesión (eje 3a) por defecto:**

- **Para cada cuenta, primero la vía sin navegador.** El navegador supervisado entra donde no hay integración o donde hace falta el extracto oficial en archivo. Así se cumple la decisión de Natalia sin abrir riesgos innecesarios.
- **En producción corren scripts deterministas.** El modelo no lee las páginas con cifras; solo orquesta y propone reparaciones, que aprueba una persona.
- **El titular inicia sesión** mediante la entrega del navegador. El inicio automático solo va en cuentas de la empresa autorizadas por Miki (P-32).
- **E1 queda como atajo** para prototipar la entrega del navegador, si P-03 lo permite. E3 queda descartado por ahora.

**Vía por cuenta:**

| Cuenta | Vía principal | Navegador |
|---|---|---|
| [Cuenta corriente](../../../02-entendimiento/cuentas/cuenta-corriente-inflight-llc.md) y [tarjetas](../../../02-entendimiento/cuentas/tarjetas-de-credito-inflight-llc.md) de Inflight LLC | C: Plaid y exportación del módulo de gastos (P-29) | Sí, si hace falta el extracto oficial ([P-33](../../../01-contexto/preguntas-abiertas.md)) y el banco lo permite (P-32) |
| [Bancolombia](../../../02-entendimiento/cuentas/cuentas-de-colombia-bancolombia.md) | — | Candidata, si sus condiciones lo permiten; fuera por ahora |
| [Proveedor de nómina](../../../02-entendimiento/cuentas/proveedor-de-nomina.md) | API (C) | No |
| [Expedia](../../../02-entendimiento/cuentas/expedia.md) | — | No, hasta resolver [P-31](../../../01-contexto/preguntas-abiertas.md) |
| [American Airlines empresarial](../../../02-entendimiento/cuentas/american-airlines-empresarial.md), [Iberia](../../../02-entendimiento/cuentas/iberia.md), [Avianca](../../../02-entendimiento/cuentas/avianca.md) | Rol de gestor o usuario propio (D) | Sí, con un usuario propio, para leer la actividad |
| [Uber](../../../02-entendimiento/cuentas/uber.md), [Lyft](../../../02-entendimiento/cuentas/lyft.md), [Airbnb](../../../02-entendimiento/cuentas/airbnb.md), [Booking](../../../02-entendimiento/cuentas/booking.md) | Cuentas empresariales con exportación (D) | Sí, para descargar recibos del panel de la empresa |
| Correos | OAuth de lectura (B) | No |
| [Excel financiero](../../../02-entendimiento/cuentas/excel-financiero.md) | Acceso al archivo | No |
| [ERP, módulo de gastos](../../../02-entendimiento/cuentas/erp-modulo-de-gastos.md) | MCP (C) | No |

## Qué le falta al laboratorio para probar E2

Ya tiene: Playwright sin cabeza con lista blanca exacta, descargas activadas, websockets y service workers bloqueados, un contexto nuevo sin cookies, auditoría, puntos de control de LangGraph y verificación determinista de PDF. Le falta:

1. Un portal bancario ficticio con inicio de sesión, MFA simulado y extractos `statement.csv` y `statement.xlsx`.
2. Una fase de entrega al titular: ventana visible, pausa con `interrupt()` y reanudación por API o con una espera de n8n. Hoy `needs_input` es un estado final.
3. Una lista de rutas permitidas, en lugar de una sola fija, y la descarga de CSV y XLSX comprobando que no falle.
4. Un verificador de CSV y XLSX: sin macros ni vínculos externos; rechaza celdas que empiecen con `=`, `+`, `-` o `@`; exige la cuenta y el periodo esperados.
5. Un paso `parse` determinista, y un estado que lleve solo metadatos, sin cifras.
6. Capturas enmascaradas o ninguna, y auditoría registrada desde Playwright, porque en un banco real no se controla el portal.
7. Casos nuevos:
   - entrega al titular;
   - pausa por MFA;
   - CAPTCHA, que se detiene sin intentar resolverlo;
   - cuenta equivocada;
   - extracto no disponible;
   - extracto repetido;
   - extracto con fórmulas;
   - periodo distinto;
   - reanudación;
   - tiempo agotado.

**Antes de construirlo,** Natalia debe decidir ampliar el piloto a bancos: hoy la [ficha del primer piloto](../../../../investigacion/archivo/piloto-facturas/ficha-del-primer-piloto.md) los deja fuera.

## Condiciones

1. **P-03 (Miki):** qué puede salir a servicios externos. Define si E1 es posible.
2. **P-32 (Daniel, Miki, Fabián):** qué plataformas permiten la navegación automatizada y dónde se autoriza el inicio automático.
3. **P-33 (Daniel, Miki):** si hace falta el extracto oficial en archivo o bastan las transacciones del módulo de gastos.
4. **Servidor y responsable** para E2, con Fabián (R8).

## Validación

Pendiente: Daniel (qué extractos necesita y de qué bancos), Miki (P-03 y autorizaciones) y Fabián (servidor, integración y R8).
