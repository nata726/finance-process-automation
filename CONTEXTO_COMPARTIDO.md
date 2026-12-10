# Contexto compartido de Inflight

Actualizado: 10 de diciembre de 2026. Leer junto con AGENTS.md, el código y la evidencia vigente. Este archivo consolida el proyecto; no reproduce automáticamente chats de Codex o Claude.

## Actualización del entendimiento operativo

La carpeta común elegida es Documents/GitHub/Automatizacion funciones de PM. La documentación más reciente sitúa el trabajo en Finanzas y el levantamiento IFCORE-619; su correspondencia propuesta es T4, T6 y T9, por confirmar con Daniel y Fabián. Expedia y el laboratorio de facturas pertenecen a una exploración técnica separada y no sustituyen esa prioridad.

Leer [Contexto integrado](docs/06%20Seguimiento/Contexto%20integrado.md) y su registro de procedencia. La documentación fuente está en borrador; integrar no equivale a validar.

## Objetivo y personas

Natalia prepara una propuesta de ingeniería para reducir trabajo manual de Daniel, referente del proceso operativo de Finanzas de Inflight Solutions. Fabián es el líder técnico. Existe una plataforma interna y se mencionó un MCP; sus tools y permisos concretos deben comprobarse.

## Decisiones confirmadas por la usuaria

- Playwright es el único ejecutor activo del piloto.
- n8n inicia trabajos y LangGraph conduce el proceso con harness y tools controladas.
- Primero facturas, cuentas y sesiones ficticias; después una cuenta real supervisada.
- Lectura de correo en una fase futura.
- Concentrarse en la arquitectura existente; Hermes no forma parte del alcance activo.
- Usar Obsidian para notas y mapas; versionar el proyecto en el repositorio privado nata726/finance-process-automation.
- Conservar un contexto común de investigación para Codex y Claude Code.

## Lo que existe y su evidencia

invoice-lab contiene un laboratorio determinista: n8n, API de trabajos, LangGraph, tools Playwright, validación, ledger SQLite y checkpoints SQLite. Una cuenta ficticia, un trabajador local y origen local permitido.

La evidencia guardada muestra T01, T03, T04, T04 y T05 con veredicto pass tanto por API como desde n8n. No acredita login real, renovación MFA, RAG semántico, supervisor con modelo, multicuenta ni integración final con Claude.

## Propuesta y pendientes

Expedia es candidata al piloto real porque Daniel ofreció documentar su flujo Cowork. No está cerrada la selección. Obtener su MD y observar el proceso; confirmar cuenta, organización, titular, administrador, rol, MFA, suplente, periodo, documento y destino.

Fuentes mencionadas: Uber, Lyft, Expedia, Airbnb y posible Booking; ERP/MCP, Plaid o «Play», Bancolombia, Excel/Sheets, correo Gmail y programa transcrito como «Advantage». Administradores no identificados. Confirmar producto exacto y separación entre datos empresariales y personales.

El correo de login/recuperación no concede permiso de lectura del buzón. No automatizar bancos por navegador en este piloto.

## Arquitectura objetivo

n8n → LangGraph/conductor y harness → tools Playwright → validación → registro → informe. Añadir después RAG de procedimientos aprobados y consulta de informes desde Claude por MCP. No asumir que MCP publica en cualquier chat personal.

Cuenta real: alta supervisada, sesión aislada y protegida, comprobación de identidad/permisos en cada trabajo. MFA, CAPTCHA o bloqueo producen needs_input y liberan el trabajador; la reanudación es explícita. No eludir retos ni repetir contraseñas a ciegas.

## Aportes de investigación

Se retoman de Abad conductor determinista, contratos de tools, verificación, abstención, trazabilidad y separación de memorias. No trasladar automáticamente Jev, sus cifras, colas distribuidas ni topología multiagente.

Ver [Fuentes oficiales](docs/05%20Reuniones%20y%20fuentes/Fuentes%20de%20investigacion.md), [Aportes de Codex](docs/06%20Seguimiento/Aportes%20de%20Codex.md), [Contexto de Claude integrado](docs/06%20Seguimiento/Aportes%20de%20Claude.md) y [Decisiones](docs/01%20Proyecto/Decisiones.md).

## Siguiente etapa

Cerrar [la ficha del piloto](docs/03%20Piloto/Ficha%20del%20primer%20piloto.md) con Daniel y Fabián y validar las diferencias recogidas en el contexto integrado. Actualizar [la bitácora](docs/06%20Seguimiento/Bitacora.md) después de cada relevo.
