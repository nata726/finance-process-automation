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

## Tablero y borradores para revisión

- [Tablero único de investigación](tablero.base): pedidos pendientes, modelos por tarea e investigación por tema.
- [Borradores de T4](modelos/t4-borradores.md): proceso, datos, reglas y control con fuentes documentales.
- [Plantilla de modelos de tarea](plantillas/plantilla-modelos-tarea.md).

Los pedidos con respuesta entregada conservan estado pendiente hasta revisión. El término expediente se reserva a docs/tareas/; este espacio mantiene borradores y referencias, no decisiones ni validaciones oficiales.

## Viabilidad y diseño mínimo de T4

- [Viabilidad técnica de T4](arquitectura/viabilidad-tecnica-t4.md): propuesta por etapas y condiciones pendientes, como hipótesis de diseño.
- [Evidencia técnica](referencias/evidencia-tecnica-t4.md): fuentes oficiales consultadas, capacidades y límites.
- [Contrato y pruebas](arquitectura/contrato-y-pruebas-t4.md): entradas ficticias, controles, recuperación y evidencias para revisión técnica.

Inferido — propuesta del 2026-12-11: para T4, demostrar primero el núcleo con archivos y conductor; evaluar modelo, RAG, navegación y operación en incrementos separados. No modifica la arquitectura del laboratorio de facturas ni acredita validación de Finanzas. Respaldo: las tres notas enlazadas y la metodología.

## Boceto para revisar T4

- [Propuesta breve y diagrama](arquitectura/boceto-propuesta-t4.md).
- [Canvas editable en Obsidian](arquitectura/boceto-t4.canvas).

Inferido — hipótesis para revisión: el boceto separa núcleo, controles y ampliaciones; remite a la propuesta existente y a las dependencias del levantamiento. No acredita implementación ni validación.

## Exploración del agente persistente

- [Objetivo, eventos, memoria y ejecución persistente de T4](arquitectura/agente-persistente-t4.md).
- [Revisión de la plantilla de referencia](referencias/revision-persistent-agent.md), fijada a una revisión del código y sin despliegue.

Inferido — hipótesis: el flujo de T4 permanece como trabajador interno; la persistencia añade seguimiento entre lotes y ejecuciones sin ampliar sus permisos. Fuentes y condiciones: las dos notas enlazadas.

## Harness, tools y lectura del ecosistema

- [Harness y catálogo de tools para T4](arquitectura/harness-y-tools-t4.md): alcance del agente, controles y orden del ensayo ficticio.
- [Mapa de documentación LangChain](referencias/mapa-documentacion-langchain.md): fuentes oficiales, capacidades y límites de la lectura.
- [Comparación de Deep Agents y create_agent para T4](arquitectura/comparacion-deep-agents-create-agent-t4.md): recomendación alineada con las seis piezas de la arquitectura mínima y ensayo comparable pendiente.

Inferido — propuesta para revisión: comenzar con create_agent dentro de LangGraph, conservando una skill aprobada por tarea; evaluar por separado RAG, navegación y runtime. La comparación explica los ajustes propuestos a la arquitectura mínima. No es una decisión aprobada. Respaldo: las notas enlazadas.

## Entrega consolidada para revisión técnica

- [Carpeta de la propuesta del agente persistente de Finanzas](diseno/2026-12-11-agente-finanzas/leeme.md): resumen para Fabián, arquitectura, memoria, paso a paso de T4, selección y validación.
- [Vista corta del primer ensayo](diseno/2026-12-11-agente-finanzas/primer-ensayo.md): piezas mínimas y ampliaciones posteriores.

Inferido — hipótesis para revisión: conserva las seis responsabilidades de la arquitectura mínima y propone create_agent como primer harness. Las dependencias del levantamiento y la validación por fases siguen vigentes. Respaldo: las fuentes de la entrega.
