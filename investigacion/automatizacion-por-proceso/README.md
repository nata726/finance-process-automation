---
tipo: investigacion
estado: borrador — insumo, no decisión
fecha: 2026-12-23
vigencia: vigente
---

# Cómo se podría automatizar cada proceso: investigación del 23 de diciembre

Esta carpeta reúne la investigación técnica de los procesos del correo del Gerente. Parte del paso a paso de cada uno, que salió de la sesión del 2026-12-21 con el Project Manager y está en su expediente. Para cada paso manual responde cuatro preguntas: qué opciones técnicas hay, qué fuente oficial lo respalda, qué límites tiene y qué pide a cada rol.

**Es insumo, no una decisión.** Las recomendaciones son preliminares: automatizar, automatizar una parte o no automatizar. La propuesta de cada proceso se modela después, cuando el Project Manager valide cómo se hace hoy. La compara la [alineación por proceso](../../docs/04-automatizacion/alineacion-por-proceso.md).

| Informe | Proceso | Expediente | Recomendación preliminar |
|---|---|---|---|
| [proceso-1.md](proceso-1.md) | Recibos pendientes por titular | [T10](../../docs/procesos/1-recibos-pendientes/1-entendimiento.md) | Automatizar una parte. Se empareja por la fecha del recibo y el comercio normalizado; cada naranja lo decide el Project Manager |
| [proceso-2.md](proceso-2.md) | Transacciones sin categorizar en QuickBooks | [T17](../../docs/procesos/2-quickbooks-sin-categorizar/1-entendimiento.md) | Automatizar una parte. No hay API de la bandeja de pendientes; hay un indicador sustituto y una alerta de desconexión |
| [proceso-3.md](proceso-3.md) | Inventario de activos | [T1](../../docs/procesos/3-inventario/1-entendimiento.md) | Automatizar una parte. Los pedidos de Amazon Business salen por reporte o API, sin navegador; el serial se toma al recibir el equipo |
| [proceso-4.md](proceso-4.md) | Puntos de fidelidad | [T6](../../docs/procesos/4-puntos-de-fidelidad/1-entendimiento.md) | Prevenir antes que controlar. No se automatiza la entrada a la cuenta ni el captcha |
| [transversal.md](transversal.md) | Orquestación, aprobación por lotes, conectores y fuentes de gastos de TI | — | Comparación frente a lo que ya se probó en el laboratorio |

**Cómo se hizo:**
- un investigador por proceso y uno transversal;
- después, una segunda revisión independiente que intentó refutar las afirmaciones contra su fuente;
- 273 afirmaciones revisadas, con el detalle en [verificacion.md](verificacion.md).

**Reglas que se siguieron:**
- Las búsquedas usaron solo términos genéricos, como el nombre del producto o de su API. Nunca datos de la empresa ni de personas.
- Sin precios ni cifras.
- Cada afirmación lleva su fuente con fecha de consulta y su etiqueta: Explícito, Inferido o Por confirmar.
- Las fuentes cuya dirección nombra a un asistente de IA o a un proveedor de modelos se guardan fuera del repositorio, y aquí se citan solo por su identificador.
