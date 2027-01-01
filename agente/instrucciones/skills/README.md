# Skills del agente de Finanzas

Cada reporte que el agente conoce tiene su skill: una carpeta con un `SKILL.md`. El agente recibe siempre el nombre y la descripción de todas, y abre el archivo completo solo cuando lo necesita. Las lee, pero no puede cambiarlas.

Una skill describe el proceso; no lo valida. Lo valida el Project Manager.

## Las que hay

Van en el orden de los reportes. La lista única, con la pregunta, la fuente y lo que falta de cada uno, está en [`procesos/catalogo.json`](../../procesos/catalogo.json); el agente la lee con `ver_reportes`.

| Reporte | Skill | Estado | Qué le falta |
|---|---|---|---|
| 1. Recibos pendientes | [`recibos-y-po-contra-el-erp`](recibos-y-po-contra-el-erp/SKILL.md) | Parcial | La regla del falso pendiente, la lectura por API y cómo se elige el PO |
| Apoyo de recibos y gastos de TI | [`recibos-de-proveedores`](recibos-de-proveedores/SKILL.md) | Completa | El buzón real de cada cuenta, para el código de verificación |
| 2. QuickBooks sin categorizar | [`quickbooks-sin-categorizar`](quickbooks-sin-categorizar/SKILL.md) | Incompleta | La definición (G-2.1) y una vía de lectura (P-51) |
| 3. Inventario | [`inventario`](inventario/SKILL.md) | Incompleta | Saber si lo llevará el ERP (P-60) y una copia vigente |
| 4. Puntos de fidelidad | [`puntos-de-fidelidad`](puntos-de-fidelidad/SKILL.md) | Incompleta | La forma del reporte (G-4.1) y el margen de espera |
| En pausa | [`categorizacion-bancaria`](categorizacion-bancaria/SKILL.md) | Incompleta | El archivo de reglas vigentes (P-34) |
| En pausa | [`categorias-en-quickbooks`](categorias-en-quickbooks/SKILL.md) | Incompleta | Los accesos al módulo y a QuickBooks, y la validación de la regla |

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

- Carpeta con el nombre de la skill y, dentro, `SKILL.md`.
- Encabezado con `name` (igual a la carpeta) y `description`: qué hace y cuándo usarla.
- Una línea `**Estado:**` con completa, parcial o incompleta, y otra `**Herramientas:**` con las que usa.
- Secciones: «Cuándo usarla», «Pasos», «Reglas», «Lo que nunca haces» y «Qué responder».
- Cada regla, en tabla, con su fuente y su etiqueta: Explícito, Inferido o Por confirmar.
- Sin cifras, sin correos de cuentas y sin claves. Lo que no se sabe se marca; no se inventa.

Las pruebas de `pruebas/test_skills.py` comprueban esta forma.
