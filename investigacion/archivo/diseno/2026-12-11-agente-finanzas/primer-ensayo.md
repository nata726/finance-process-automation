---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Vista corta del primer ensayo

**Inferido — alcance para revisión:** probar el núcleo persistente de T4 con el menor número de piezas. Se conservan las seis responsabilidades de la arquitectura objetivo, pero no se despliegan todas las ampliaciones. Fuentes: D1–D4, D9–D10 y R1–R4 del [registro](fuentes-y-trazabilidad.md).

```mermaid
flowchart LR
    entrada["Entrada ficticia que representa exportación o lectura ERP"] --> flujo["LangGraph"]
    flujo --> analisis["create_agent y una skill de solo lectura"]
    flujo --> tools["Código: normalizar, categorizar y registrar"]
    flujo --> estado["SQLite: objetivo, lote, checkpoints y efectos"]
    flujo --> revision["Aprobación simulada y autenticada"]
    revision --> control["Revalidar versión, permiso y exclusión por libro"]
    control --> copia["Copia del Excel ficticio y evidencia"]
```

**Inferido:** las flechas muestran responsabilidades; registrar solo se ejecuta después del control. Normalizar y categorizar producen resultados deterministas; el modelo consulta evidencia y explica ambigüedades. Mantener un único trabajador y exclusión del destino. Los módulos de SQLite tienen responsabilidades separadas, no una aprobación dentro de un resumen. Respaldo: R1–R4.

## Lo que entra

| Pieza | Alcance exacto del ensayo | Etiqueta y fuente |
| --- | --- | --- |
| Entrada | Archivos ficticios o respuesta simulada de la exportación/lectura del módulo; contrato sintético declarado | Inferido, D3, D9, R4 |
| LangGraph | Crear y recuperar el lote, pausar y volver a comprobar el estado | Inferido, O4, O6 |
| Harness | create_agent y skill revisada de solo lectura; tools de consulta acotadas y límites | Inferido, R1, R3 |
| Tres capacidades de negocio | Normalizar, categorizar por reglas y registrar lo aprobado; no escritura libre | Inferido, D1, R4 |
| SQLite | Objetivo, trabajos y diario de efectos; checkpoints duraderos configurados por separado | Inferido, R2–R4, O4 |
| Revisión | Evento local de prueba, con identidad y decisión ligadas al lote y versión; no Slack instalado | Inferido, R4 |
| Memoria inicial | Contexto ficticio aprobado de solo lectura entre lotes; sin consolidación ni promoción automática | Inferido, R2–R3 |
| Salida | Copia ficticia validada e informe local verificable | Inferido, R4 |

## Lo que se deja después

**Inferido:** n8n, PostgreSQL, Pinecone/RAG, conectores de canal, escritura ERP y lectura de correo quedan fuera de esta configuración mínima. Playwright se prueba sobre el portal ficticio en el siguiente incremento. La memoria entre lotes se amplía con Store duradero cuando se evalúe su operación. Fuentes: R1–R5 y [plan por incrementos](plan-de-validacion.md).

**Explícito documental:** P-05 prioriza confirmar el acceso de lectura al módulo/MCP para EE. UU. **Por confirmar:** qué exporta y qué herramientas de consulta ofrece. El simulador no demuestra que el contrato sintético coincida con el ERP real. Fuente: D9.

**Inferido:** el ensayo debe demostrar que el mismo trabajo sigue pendiente tras reinicio, que rechazar no escribe y que una decisión repetida no duplica efectos. No demuestra todavía un servicio disponible continuamente ni sustituye la validación con Finanzas. Fuentes: R2, R4, D2.

[Arquitectura objetivo y memoria](arquitectura-y-diagramas.md) · [Paso a paso completo](paso-a-paso-t4.md) · [Pruebas y condiciones](plan-de-validacion.md)
