---
tipo: referencia
estado: borrador
fecha: 2026-12-31
vigencia: vigente
---

# El repositorio del formato: qué trae y qué usamos

**[agentskills/agentskills](https://github.com/agentskills/agentskills)** define Agent Skills, un formato abierto para dar a un agente guías que abre cuando las necesita. El agente de Finanzas ya lo usaba desde antes.

**No trae habilidades para instalar.** Trae las reglas del formato, guías para escribir y un revisor.

- **Versión consultada:** `83021e2`, del 2026-11-04, leída el 2026-12-31.
- **Licencias:** el código, Apache 2.0; los documentos, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). La [guía](guia.md) de esta carpeta es una adaptación en español, con cambios.

## Qué trae

| Archivo | Qué explica | Qué usamos |
|---|---|---|
| [`specification`](https://agentskills.io/specification) | Cómo se llama la carpeta, qué lleva el encabezado y cuánto puede medir | Todo. Lo comprueban las pruebas |
| [`best-practices`](https://agentskills.io/skill-creation/best-practices) | Partir de un caso real, un solo camino por defecto, anotar los tropiezos, ser breve | Casi todo |
| [`optimizing-descriptions`](https://agentskills.io/skill-creation/optimizing-descriptions) | Cómo escribir la descripción y probar si la habilidad se abre | Las preguntas que deben abrirla y las parecidas que no. Pide unas 20; aquí se empieza con 4 a 6 |
| [`evaluating-skills`](https://agentskills.io/skill-creation/evaluating-skills) | Medir si la respuesta mejora, comparando con y sin la habilidad | Pedir evidencia para cada acierto y repetir todo después de un cambio. La comparación con y sin, todavía no |
| [`using-scripts`](https://agentskills.io/skill-creation/using-scripts) | Programas dentro de una habilidad | No: este agente no puede ejecutarlos. Lo que requiere cálculo va en una herramienta del servicio |
| [`quickstart`](https://agentskills.io/skill-creation/quickstart) | Un ejemplo que tira un dado con un comando | No, por lo mismo |
| [`adding-skills-support`](https://agentskills.io/client-implementation/adding-skills-support) | Cómo hacer que un agente lea habilidades | No hace falta: el agente ya las lee |
| `skills-ref` | Un programa que revisa la forma. Sus autores lo presentan como demostración | Como segunda opinión. Lo que manda son las pruebas del proyecto |

## Qué agrega el proyecto

- Estado y herramientas a la vista, y cinco secciones fijas.
- Cada regla con su fuente y su etiqueta.
- Sin cifras, correos ni claves, porque el repositorio es público.
- El agente propone y una persona activa.

## Correr el revisor

Desde una copia del repositorio, sin instalar nada en el agente:

```bash
git clone https://github.com/agentskills/agentskills
cd agentskills/skills-ref
uv run skills-ref validate RUTA/agente/instrucciones/skills/cuentas-y-entrega
```

Si el repositorio cambia, se compara con la versión de arriba antes de tocar las reglas.
