# Skills del agente de Finanzas

Cada trabajo que el agente conoce tiene su skill: una carpeta con un `SKILL.md`. Sigue la [especificación abierta de Agent Skills](https://agentskills.io/specification). El agente recibe siempre el nombre y la descripción de todas, y abre el archivo completo solo cuando lo necesita. Las lee, pero no puede cambiarlas. La lista se carga al empezar cada conversación: una skill nueva no aparece en las conversaciones anteriores.

Una skill describe el proceso; no lo valida. Lo valida el Project Manager.

## Las que hay

Las de los reportes van en su orden. La lista única, con la pregunta, la fuente y lo que falta de cada uno, está en [`procesos/catalogo.json`](../../procesos/catalogo.json); el agente la lee con `ver_reportes`.

| Reporte | Skill | Estado | Qué le falta |
|---|---|---|---|
| 1. Recibos pendientes | [`recibos-y-po-contra-el-erp`](recibos-y-po-contra-el-erp/SKILL.md) | Parcial | La regla del falso pendiente, la lectura por API y cómo se elige el PO |
| Apoyo de recibos y gastos de TI | [`cuentas-y-entrega`](cuentas-y-entrega/SKILL.md) | Parcial | El plan de n8n, el buzón real de cada cuenta y la primera lectura real de Amazon |
| 2. QuickBooks sin categorizar | [`quickbooks-sin-categorizar`](quickbooks-sin-categorizar/SKILL.md) | Incompleta | La definición (G-2.1) y una vía de lectura (P-51) |
| 3. Inventario | [`inventario`](inventario/SKILL.md) | Incompleta | Saber si lo llevará el ERP (P-60) y una copia vigente |
| 4. Puntos de fidelidad | [`puntos-de-fidelidad`](puntos-de-fidelidad/SKILL.md) | Incompleta | La forma del reporte (G-4.1) y el margen de espera |
| En pausa | [`categorizacion-bancaria`](categorizacion-bancaria/SKILL.md) | Incompleta | El archivo de reglas vigentes (P-34) |
| En pausa | [`categorias-en-quickbooks`](categorias-en-quickbooks/SKILL.md) | Incompleta | Los accesos al módulo y a QuickBooks, y la validación de la regla |
| Cuentas y Drive | [`revision-de-la-manana`](revision-de-la-manana/SKILL.md) | Parcial | Probarla varias mañanas |
| Todos | [`diagnosticar-fallos`](diagnosticar-fallos/SKILL.md) | Parcial | Comprobarla con fallos reales |
| El propio agente | [`proponer-habilidades`](proponer-habilidades/SKILL.md) | Parcial | Ver si los borradores sirven |

Gastos de TI y caja semanal no tienen skill: esperan a que se valide el reporte de recibos.

## Las que faltan

El Project Manager ya tiene estos procesos en su propio asistente. Se escriben aquí cuando comparta su contenido, contrastado con las fuentes. No se crean skills vacías.

| Proceso | Qué hay hoy | Qué se necesita |
|---|---|---|
| Conciliación de Expedia | Lo visto en la sesión del 2026-12-18: el itinerario, la compra y el reembolso | El procedimiento. Además, las condiciones de uso del sitio no permiten entrar con un programa |
| Reporte financiero a socios | Los reportes de ventas y de otra entidad, que son tareas distintas | El procedimiento y el formato del reporte |
| Consultor financiero | El principio de actuar como analista que cuestiona [LLC L54] | Qué preguntas responde y con qué datos |
| Redacción de correos | Nada | El estilo y los casos |

## Cómo escribir una

Cuándo vale la pena, cómo probarla y el registro de cada una están en [las habilidades del agente](../../../docs/05-orquestacion/habilidades/README.md). Aquí, la forma que exige el proyecto:

- Carpeta con el nombre de la skill y, dentro, `SKILL.md`.
- Encabezado con `name` (igual a la carpeta) y `description`: qué hace y cuándo usarla.
- Una línea `**Estado:**` con completa, parcial o incompleta, y otra `**Herramientas:**` con las que usa.
- Secciones: «Cuándo usarla», «Pasos», «Reglas», «Lo que nunca haces» y «Qué responder».
- Cada regla, en tabla, con su fuente y su etiqueta: Explícito, Inferido o Por confirmar.
- Sin cifras, sin correos de cuentas y sin claves. Lo que no se sabe se marca; no se inventa.
- Las reglas que protegen (claves, Drive, permisos) van en [`agente.md`](../agente.md), que el agente lee siempre: podría no abrir una skill.

Las pruebas de `pruebas/nucleo/test_skills.py` comprueban esta forma.

## Las que propone el agente

1. El agente deja un borrador en su memoria, en `/memories/habilidades/`. No lo usa.
2. `make habilidades`, desde `agente/`, muestra los borradores, dice qué les falta y los copia a `agente/salidas/habilidades/`, que no se versiona.
3. Una persona lo revisa. Si lo aprueba, se pasa a esta carpeta con sus pruebas, como cualquier cambio.

La orden solo revisa la forma. Si lo que dice es cierto, lo decide la persona.
