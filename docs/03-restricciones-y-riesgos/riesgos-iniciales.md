---
tipo: riesgos
estado: borrador
vigencia: vigente
---

# Riesgos iniciales

**Estado:** borrador
**Fuentes:** [reunión de arranque](../01-contexto/2026-12-09-reunion-arranque.md) (marcas `[mm:ss]`), [sesión de observación](../02-entendimiento/sesiones/2026-12-09-observacion.md) (marcas `[S mm:ss]`), ambas del 2026-12-09, y análisis propio

Riesgos que ya se ven al empezar. Los de cada tarea se detallan en su expediente, en la fase 3 de la [metodología](../00-metodologia.md).

**Escala de impacto:** alto (afecta dinero, confidencialidad o la confianza de Finanzas), medio (retrasa o genera retrabajo), bajo (molestia menor).

| ID | Riesgo | Causa | Impacto | Control propuesto | Estado |
|----|--------|-------|---------|-------------------|--------|
| RG-01 | **Exposición de datos financieros** | Cifras confidenciales incluso dentro de la empresa [16:23]–[17:22]. Pueden filtrarse por notas, documentos, repositorios o herramientas externas de IA | Alto | Sin cifras en la documentación; datos sintéticos en los ejemplos; las fuentes originales solo se guardan en `fuentes/`, que nunca se versiona (P-01); regla explícita de qué datos pueden ir a qué herramientas (P-03); accesos mínimos | Abierto |
| RG-02 | **Duplicar trabajo del equipo técnico** | T4 y T5 se cruzan con el módulo de gastos y sus agentes [43:41], [45:17] | Medio | Acordar con Fabián qué cubre cada lado antes de diseñar (P-04); preferir conectarse a la plataforma (MCP) antes que crear sistemas paralelos [01:00:40] | Abierto |
| RG-03 | **Retrasar las entregas de Daniel** | La observación, las pruebas y la validación le quitan tiempo; hay presión explícita por entregar [01:03:39] | Alto | Observar sin interrumpir; el proceso manual sigue siendo el oficial hasta terminar la fase 5; pedirle a Daniel solo validaciones breves | Abierto |
| RG-04 | **Trabajar en algo que no es prioritario** | Precedente mencionado: un mes en algo que no lo era [33:06] | Medio | Priorizar con criterios y con la línea base; Miki valida la prioridad antes de construir; tiempo máximo por fase | Abierto |
| RG-05 | **Acceso a correos de otras personas** | T7 necesitaría leer correos de socios y de otras personas [57:32] | Alto | Consentimiento explícito de cada titular (P-11); acceso de solo lectura, limitado a facturas; registro de accesos | Abierto |
| RG-06 | **Manejo de credenciales** | T6, T7 y T9 requieren entrar en programas de fidelidad y en plataformas de viaje. En la sesión se vio que hay contraseñas guardadas en el navegador, un registro de usuarios de los programas de puntos, y la cuenta empresarial de American Airlines, que envía el código de acceso al correo de la persona [S 31:01–31:26], [S 42:11–43:23]. En la grabación se compartió de viva voz un código de verificación, que sale de una app autenticadora del proveedor de nómina [S 22:09–22:38] | Alto | Nunca guardar credenciales en código ni en documentos; usar un gestor de secretos; en los flujos con navegador, la persona titular inicia sesión (Inferido); en la reunión, para Expedia, se acordó que una persona esté presente y le indique al asistente qué hacer [R 01:00:21]; no pedir ni recibir la hoja de usuarios ni contraseñas ([P-28](../01-contexto/preguntas-abiertas.md)); la transcripción de la sesión se guarda solo en `fuentes/` | Abierto |
| RG-07 | **Mezclar datos personales y de la empresa** | Los puntos y gastos personales de los socios conviven con los de la empresa [48:08] | Medio | Empezar solo con Inflight LLC [51:19]; separar por entidad en el modelo de datos | Abierto |
| RG-08 | **Límites de plataformas externas** | Expedia sin integración [59:56]; Bancolombia, extractos personales solo cada tres meses [53:58]; Plaid sin cuentas colombianas [53:36]; Plaid no siempre identifica la tarjeta [26:19] | Medio | Comprobar la viabilidad técnica antes de diseñar; revisar las condiciones de uso antes de automatizar con navegador (Inferido); no diseñar sobre supuestos | Abierto |
| RG-09 | **Reglas que solo conoce una persona** | Las lógicas del flujo de caja y del plan de negocio están en la cabeza de Daniel y en conversaciones con un asistente de IA [01:01:00] | Medio | Explicitarlas en el modelo de reglas (fase 2) antes de automatizarlas; validarlas con casos reales | Abierto |
| RG-10 | **Errores en la fuente** | La transcripción automática tiene errores de reconocimiento ([glosario](../01-contexto/glosario.md)) y el acta automática puede resumir mal | Bajo | Marcar «Por confirmar»; confirmar con los participantes; la transcripción manda sobre el acta | Abierto |
| RG-11 | **Agentes que deciden sin supervisión** | Se busca que los agentes sustituyan trabajo manual [43:41] | Alto | Modelo de control por tarea: el agente empieza solo sugiriendo y la aprobación de una persona se retira por pasos, con evidencia (Inferido); el límite lo define Miki (P-13) | Abierto |
| RG-12 | **Productos que nadie puede explicar ni mantener** | Presión por entregar rápido | Medio | Ficha de producto y cadena de trazabilidad obligatorias para pasar a operación ([metodología](../00-metodologia.md)) | Abierto |
| RG-13 | **Asistente que opera con sesiones abiertas sobre datos financieros** | Los proyectos del asistente de IA de Daniel ya abren su navegador con sesiones iniciadas (Expedia) y leen y escriben el Excel financiero [S 11:35–12:13], [S 27:15–28:27]. Además, todo depende de su cuenta personal [S 52:38] | Alto | Inventariar qué hace cada proyecto al auditar sus archivos MD; aclarar qué datos procesa el proveedor ([P-03](../01-contexto/preguntas-abiertas.md)); en el diseño, cuentas y permisos propios de la empresa, con el mínimo acceso necesario y registro de acciones (Inferido) | Abierto |
