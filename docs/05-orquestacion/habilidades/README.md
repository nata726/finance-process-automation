---
tipo: guia
estado: borrador
fecha: 2026-12-31
vigencia: vigente
---

# Las habilidades del agente

Una habilidad es una guía corta que el agente abre solo cuando la necesita. Le dice cómo hacer **un** trabajo: qué mirar primero, qué reglas seguir, qué no hacer y cómo responder. No le da permisos ni herramientas nuevas.

Esta carpeta explica cómo nace una habilidad, cómo se prueba y qué queda escrito. Lo pidió la responsable del proyecto el 2026-12-31. — Explícito

| Si buscas… | Abre |
|---|---|
| Cuándo crear una, cómo escribirla y cómo probarla | [Guía](guia.md) |
| De dónde salió cada una, quién la aprobó y qué pasó al probarla | [Registro](registro.md) |
| Qué trae el repositorio público del formato y qué usamos de él | [El repositorio](repositorio.md) |
| La plantilla para empezar | [`proponer-habilidades`, sección «Plantilla»](../../../agente/instrucciones/skills/proponer-habilidades/SKILL.md#plantilla) |

## Dónde está cada cosa

| Qué | Dónde |
|---|---|
| Las que están en uso | [`agente/instrucciones/skills/`](../../../agente/instrucciones/skills/README.md), una carpeta por habilidad |
| Las que propone el agente | Su memoria, en `/memories/habilidades/`. `make habilidades` las muestra y las copia a `agente/salidas/habilidades/`, que no se versiona |
| Lo que el agente lee siempre, con o sin habilidad | [`agente.md`](../../../agente/instrucciones/agente.md) y [`proceso.md`](../../../agente/instrucciones/proceso.md) |
| Las pruebas | `agente/pruebas/nucleo/test_skills.py` y `test_habilidades.py` |
| El repositorio del formato | [github.com/agentskills/agentskills](https://github.com/agentskills/agentskills). Hay una copia local de consulta, que no se versiona |

## El camino de una habilidad

```mermaid
flowchart TB
    caso["Caso real o corrección"]
    merece{"¿Merece una habilidad?"}
    leccion["Lección o nada"]
    borrador["Borrador: persona o agente"]
    forma["Revisión de la forma"]
    decide{"¿La responsable la aprueba?"}
    archivo["El borrador no se usa"]
    repositorio["Carpeta de skills y pruebas"]
    prueba["Prueba en una conversación nueva"]
    bien{"¿Abrió la correcta y acertó?"}
    uso["En uso"]
    caso --> merece
    merece -->|"No"| leccion
    merece -->|"Sí"| borrador
    borrador --> forma
    forma --> decide
    decide -->|"No"| archivo
    decide -->|"Sí"| repositorio
    repositorio --> prueba
    prueba --> bien
    bien -->|"No: se corrige"| repositorio
    bien -->|"Sí"| uso
```

Cuando una habilidad en uso falla, ese fallo es un caso real nuevo y el camino vuelve a empezar.

| Paso | Qué se hace | Quién | Qué queda escrito |
|---|---|---|---|
| 1. Nace | Un trabajo que se repite, una corrección o un fallo | Cualquiera | El caso, en la ficha del registro |
| 2. Borrador | Se escribe con la plantilla | Una persona o el agente | El borrador |
| 3. Forma | Nombre, descripción, secciones y herramientas que existen | `make habilidades` y las pruebas | Lo que le falta |
| 4. Aprobación | Se decide si se usa y con qué alcance | La responsable | La decisión, en la bitácora |
| 5. Prueba | Preguntas reales en `make conversar` | La responsable | Qué habilidad abrió y si acertó, en el registro |
| 6. En uso | Se guarda en el repositorio con sus pruebas | Quien prepara el cambio | El commit y el pull request |

## Tres momentos para preguntarse si hace falta una

1. **Al cerrar un bloque de trabajo** o una ficha de producto: «¿esto merece una habilidad para el agente?».
2. **Al corregir al agente** dos veces por lo mismo.
3. **Cuando el agente lo propone.** Se le puede pedir: «propón una habilidad para…».

La respuesta puede ser no. Los criterios están en la [guía](guia.md#cuándo-vale-la-pena).

## Lo que no cambia

- El agente propone y nunca activa: no puede escribir en la carpeta de habilidades. — Confirmado (código y prueba)
- Las reglas que protegen (claves, Drive, permisos) viven en el texto que el agente lee siempre, no en una habilidad, porque podría no abrirla.
- Una habilidad describe un proceso; no lo valida. Lo valida el Project Manager.
