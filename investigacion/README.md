# Investigación

**Estado:** borrador · **Fecha:** 2026-12-10

Aquí se guarda la investigación que sostiene el proyecto: plataformas, alternativas técnicas, fuentes externas y borradores de modelos. Es material de trabajo. La documentación de referencia, con lo validado, está en [docs/](../docs/00-metodologia.md).

## Empezar aquí

1. Abrir el [mapa del proyecto](mapa-del-proyecto.canvas) en Obsidian para recorrer las categorías y el flujo.
2. Revisar las [plataformas por categoría](plataformas/inventario-de-plataformas.md) y la [arquitectura propuesta](arquitectura/arquitectura-propuesta.md), que es una hipótesis.
3. Ver los [pedidos](pedidos/) abiertos y los [pendientes para la documentación](pendientes-para-documentacion.md).

## Estado actual

| Área | Situación |
|---|---|
| Prioridad | El levantamiento IFCORE-619 y los modelos de Finanzas (T4, T6 y T9) |
| Laboratorio de facturas | Datos ficticios; Playwright, n8n, LangGraph y persistencia local. Es una exploración técnica de T7, separada: no sustituye la priorización del levantamiento |
| Acceso real a plataformas | No validado; alta supervisada, MFA y suplente por definir |
| RAG y supervisor con modelo | Pendiente; el laboratorio actual es determinista |
| Correo | Fase futura; distinto del correo que se usa para iniciar sesión o recuperar una cuenta |
| Entrega de informes al asistente de IA de la empresa | Consulta por MCP pendiente de implementar |

## Estructura

| Carpeta | Contenido |
|---|---|
| [pedidos/](pedidos/) | Preguntas de investigación y encargos de modelación, uno por archivo |
| [modelos/](modelos/) | Borradores de los cuatro modelos de cada tarea (proceso, datos, reglas y control) antes de integrarse en `docs/tareas/` |
| `plataformas/` | Una nota por plataforma o sistema: qué permite, cómo se accede y qué riesgos tiene |
| `arquitectura/` | Hipótesis técnicas para la fase de diseño. Ninguna está aprobada |
| `piloto-facturas/` | Exploración de la recuperación de facturas (T7) con datos ficticios |
| `referencias/` | Registro de las fuentes externas consultadas |
| `plantillas/` | Plantillas de notas |

El código de la exploración de facturas está en [`../laboratorio/facturas/`](../laboratorio/).

## Formato de cada nota

Nombre del archivo: en minúsculas y con guiones, por ejemplo `expedia.md` o `2026-12-10-acceso-reservas-expedia.md` para pedidos y respuestas.

Encabezado:

```markdown
---
fecha: 2026-12-10
tipo: investigacion        # investigacion | modelo | pedido | indice
estado: borrador           # pendiente | borrador | revisado | usado
tarea: T6                  # si aplica
pedido: pedidos/2026-12-10-acceso-reservas-expedia.md   # si responde a un pedido
---
```

Secciones de una nota de investigación: Pregunta, Respuesta corta, Detalle, Fuentes y Lo que no se pudo confirmar.

## Reglas

1. **Sin datos reales de la empresa:** nada de cifras, números de cuenta, contraseñas, códigos ni contenido de las transcripciones. Los ejemplos usan datos inventados.
2. **Cada afirmación lleva su fuente:** enlace y fecha de consulta para las fuentes externas, o cita a `docs/` para lo del proyecto. Lo que no tiene fuente se marca «sin confirmar».
3. **No se duplica `docs/`.** Las decisiones, las preguntas abiertas y la bitácora viven en `docs/`. Si algo de la investigación debe cambiar allí, se anota en [pendientes-para-documentacion.md](pendientes-para-documentacion.md) y entra por pull request.
4. **Las soluciones son hipótesis.** Nada de lo que está aquí autoriza a construir: el modelo se valida con Daniel y el diseño se aprueba antes ([metodología](../docs/00-metodologia.md)).
5. **Estilo:** español, voz neutra, enlaces Markdown relativos (no `[[wikilinks]]`).
