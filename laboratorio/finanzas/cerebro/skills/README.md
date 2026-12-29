# Skills del agente de Finanzas

Cada proceso que el agente conoce es una skill: una carpeta con un `SKILL.md`. El agente recibe siempre el nombre y la descripción de todas, y abre el archivo completo solo cuando lo necesita. Las lee, pero no puede cambiarlas.

Una skill describe el proceso; no lo valida. Lo valida el Project Manager.

## Las que hay

| Skill | Estado | Qué le falta |
|---|---|---|
| [`recibos-de-proveedores`](recibos-de-proveedores/SKILL.md) | Completa | El buzón real de cada cuenta, para el código de verificación |
| [`recibos-y-po-contra-el-erp`](recibos-y-po-contra-el-erp/SKILL.md) | Parcial | La regla del falso pendiente, la lectura por API y cómo se elige el PO |
| [`categorizacion-bancaria`](categorizacion-bancaria/SKILL.md) | Incompleta | El archivo de reglas vigentes (P-34) |
| [`categorias-en-quickbooks`](categorias-en-quickbooks/SKILL.md) | Incompleta | Los accesos al módulo y a QuickBooks, y la validación de la regla |

## Las que faltan

El Project Manager ya tiene estos procesos en su propio asistente. Se escriben aquí cuando comparta su contenido, contrastado con las fuentes. No se crean skills vacías.

| Proceso | Qué hay hoy | Qué se necesita |
|---|---|---|
| Conciliación de Expedia | Lo visto en la sesión del 2026-12-18: el itinerario, la compra y el reembolso | El procedimiento. Además, las condiciones de uso del sitio no permiten entrar con un programa |
| Compras de activos | Se nombra una pestaña del libro [LLC L74], [LLC L305] | El procedimiento y las reglas |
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
