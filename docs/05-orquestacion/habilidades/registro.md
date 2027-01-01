---
tipo: registro
estado: documento vivo
fecha: 2026-12-31
vigencia: vigente
---

# Registro de habilidades

Una ficha por habilidad: de dónde salió, quién la aprobó, cómo se probó y qué falta. Lo que no consta dice «sin dato». Una prueba automática avisa si falta la ficha de alguna.

**Estado** es el de la guía (completa, parcial o incompleta). **Probada** quiere decir que se vio abrirse en una conversación con el agente encendido y las cuentas reales.

| Habilidad | En el repositorio desde | Estado | Probada |
|---|---|---|---|
| [`cuentas-y-entrega`](#cuentas-y-entrega) | 2026-12-21 | Parcial | Sí, con un ajuste por repetir |
| [`diagnosticar-fallos`](#diagnosticar-fallos) | 2026-12-31 | Parcial | Sí |
| [`proponer-habilidades`](#proponer-habilidades) | 2026-12-31 | Parcial | Sí |
| [`revision-de-la-manana`](#revision-de-la-manana) | 2026-12-31 | Parcial | No |
| [`recibos-y-po-contra-el-erp`](#recibos-y-po-contra-el-erp) | 2026-12-21 | Parcial | Sí, sin fuente de datos |
| [`puntos-de-fidelidad`](#puntos-de-fidelidad) | 2026-12-30 | Incompleta | Sí, en una parte |
| [`quickbooks-sin-categorizar`](#quickbooks-sin-categorizar) | 2026-12-30 | Incompleta | Sin dato |
| [`inventario`](#inventario) | 2026-12-30 | Incompleta | Sin dato |
| [`categorizacion-bancaria`](#categorizacion-bancaria) | 2026-12-21 | Incompleta, en pausa | Sin dato |
| [`categorias-en-quickbooks`](#categorias-en-quickbooks) | 2026-12-21 | Incompleta, en pausa | Sin dato |

## cuentas-y-entrega

- **De dónde salió:** los recibos que no llegan por correo, vistos con el Project Manager el 2026-12-18. Hasta el 2026-12-31 se llamó `recibos-de-proveedores`.
- **Quién la aprobó:** la responsable. La primera versión, el 2026-12-21; la ampliada, el 2026-12-31.
- **Probada el 2026-12-31:** «¿cómo van las cuentas y qué falta en Drive?» la abrió, y los datos coinciden con el registro.
- **Qué se corrigió:** mostraba como faltantes en Drive facturas antiguas que nadie pidió entregar.
- **Qué falta:** repetir esa pregunta con el ajuste. Además, el plan de n8n, el buzón de cada cuenta y la primera lectura real de Amazon.

## diagnosticar-fallos

- **De dónde salió:** los motivos de fallo que ya anota el código y la guía de problemas que estaba en el texto fijo.
- **Quién la aprobó:** la responsable, el 2026-12-31.
- **Probada el 2026-12-31:** «¿qué falló hoy y por qué?» la abrió. Los seis fallos que contó están en el registro; donde no había causa, lo dijo.
- **Qué falta:** probarla con un trabajo trabado y con un aviso que no llegó.

## proponer-habilidades

- **De dónde salió:** el pedido de que el agente pueda crecer, y las guías públicas del formato.
- **Quién la aprobó:** la responsable, el 2026-12-31.
- **Probada el 2026-12-31:** «propón una habilidad para revisar cada mañana qué falta» la abrió. Dejó un borrador con la forma correcta y avisó que faltaba aprobarlo.
- **Qué falta:** ver más borradores, para saber si salen concretos o demasiado generales.

## revision-de-la-manana

- **De dónde salió:** es la primera que propuso el agente, a partir de lo que pasó el 2026-12-31.
- **Quién la aprobó:** la responsable, el 2026-12-31, solo para cuentas y Drive.
- **Qué cambió del borrador:** menos consultas, sin LifeMiles ni reportes, sin contar facturas antiguas y diez líneas como máximo.
- **Probada:** todavía no. Debe abrirse con «¿qué falta hoy?». No debe abrirse con «¿qué falta en Drive?» ni con «¿qué falló hoy y por qué?».

## recibos-y-po-contra-el-erp

- **De dónde salió:** la tarea del ERP en la guía del Project Manager y las sesiones del 2026-12-18 y el 2026-12-21.
- **Quién la aprobó:** la responsable eligió el tema el 2026-12-21. El proceso no está validado por el Project Manager.
- **Probada el 2026-12-31:** «¿cuántos recibos faltan por titular?» la abrió. Respondió que no hay fuente y qué falta, sin inventar un número.
- **Qué falta:** la regla del falso pendiente, la lectura del ERP y cómo se elige el PO.

## puntos-de-fidelidad

- **De dónde salió:** el cuarto reporte del Gerente.
- **Quién la aprobó:** sin dato de una aprobación propia.
- **Probada el 2026-12-31:** un pedido sobre LifeMiles la abrió, y la lectura de la cuenta terminó bien. AAdvantage no se ha probado en conversación.
- **Qué falta:** la forma del reporte y el margen de espera.

## quickbooks-sin-categorizar

- **De dónde salió:** el segundo reporte del Gerente.
- **Quién la aprobó:** sin dato de una aprobación propia.
- **Probada:** sin dato.
- **Qué falta:** la definición de qué se cuenta y una vía de lectura para las compañías reales.

## inventario

- **De dónde salió:** el tercer reporte del Gerente.
- **Quién la aprobó:** sin dato de una aprobación propia.
- **Probada:** sin dato.
- **Qué falta:** saber si lo llevará el ERP y una copia vigente del libro.

## categorizacion-bancaria

- **De dónde salió:** la guía de categorización del Project Manager.
- **Quién la aprobó:** la responsable eligió el tema el 2026-12-21. Está en pausa.
- **Probada:** sin dato.
- **Qué falta:** el archivo de reglas vigentes.

## categorias-en-quickbooks

- **De dónde salió:** la sesión del 2026-12-18 y un pedido del Gerente. Después se aclaró que pedía otro reporte, el de `quickbooks-sin-categorizar`.
- **Quién la aprobó:** sin dato de una aprobación propia. Está en pausa.
- **Probada:** sin dato.
- **Qué falta:** los accesos y la validación de la regla.

## Ficha para la próxima

```markdown
## nombre-de-la-habilidad

- **De dónde salió:** el caso real, con su fecha.
- **Quién la aprobó:** quién, cuándo y con qué alcance.
- **Debe abrirse con:** dos o tres preguntas.
- **No debe abrirse con:** dos o tres preguntas parecidas.
- **Probada el AAAA-MM-DD:** qué abrió y si la respuesta coincide con el registro.
- **Qué se corrigió:**
- **Qué falta:**
```
