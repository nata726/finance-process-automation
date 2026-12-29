---
tipo: requisitos-y-diseno
estado: borrador
fecha: 2026-12-22
tarea: T10
vigencia: vigente
---

# T10 — Recibos pendientes por titular: requisitos y diseño

**Estado:** borrador, sin aprobar · **Creado:** 2026-12-22

**Qué es este documento.** Cubre un solo incremento: responder la primera pregunta del correo del Gerente, cuántos recibos pendientes hay por titular a hoy [15:39–15:40]. No es el diseño completo de T10.

**Lo que no cumple todavía.** El [modelo](2-modelo.md) no está validado por Daniel, y este diseño no lo han aprobado Miki ni Fabián, como pide la fase 3 de la [metodología](../../00-metodologia.md). El incremento se construyó en el laboratorio, con datos inventados, por decisión de Natalia del 2026-12-22 ([bitácora](../../00-bitacora.md)). Nada pasa a operación sin esas validaciones. — Explícito

Las marcas [hh:mm] son la hora del reloj de la [sesión del 21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md). [LLC Lnnn] es la guía del Project Manager, como en el modelo.

## 1. Alcance

| Entra | No entra |
|---|---|
| Contar los cargos que el módulo de gastos tiene sin recibo, por titular y por mes | Comparar con el libro de Daniel, que es donde hoy se descartan los falsos pendientes |
| Decir cuántos de esos pendientes ya tienen su recibo bajado de la cuenta del proveedor | Marcar colores, copiar el PO o escribir en el libro o en el módulo |
| Dejar un archivo de trabajo con el resumen, los recibos listos para subir y el detalle | Subir el recibo al módulo ([P-62](../../01-contexto/preguntas-abiertas.md)) |
| | Enviar el reporte al Gerente: lo envía Daniel |

## 2. Requisitos

Cada requisito cita la parte del modelo de la que sale. La prueba está en `laboratorio/finanzas/pruebas/` de la rama del laboratorio; los datos de las pruebas son inventados.

| # | Requisito | Criterio de aceptación | De dónde sale | Prueba |
|---|---|---|---|---|
| R1 | Contar por titular | Una persona con dos tarjetas aparece una sola vez | Modelo de datos, informe [16:21] — Explícito | `test_una_persona_con_dos_tarjetas_cuenta_una_vez` |
| R2 | Dar el detalle por mes | Cada titular trae sus pendientes repartidos por mes del cargo | Modelo de datos, informe [16:21] — Explícito | `test_cuenta_los_cargos_sin_recibo_de_cada_titular_con_el_detalle_por_mes` |
| R3 | No sumar lo que espera su cargo | El estado «espera cargo» se cuenta en una columna aparte | Tabla F y tabla D [16:14] — Explícito el estado; contarlo aparte, Propuesto | `test_lo_que_espera_su_cargo_va_aparte_y_no_suma_a_los_pendientes` |
| R4 | No adjudicar un cargo sin titular | Va en una fila «sin titular» y no cuenta como titular | Hueco del modelo: la guía solo dice que la partida sin tarjeta va a la cuenta principal [LLC L244] — Por confirmar | `test_un_cargo_sin_titular_se_cuenta_aparte_y_no_se_le_adjudica_a_nadie` |
| R5 | Dejar fuera lo descartado y lo que ya tiene recibo | No aparecen en el recuento | Tabla F — Inferido; Por confirmar (P-47) | `test_los_descartados_y_los_que_ya_tienen_recibo_no_cuentan_y_los_estados_raros_se_avisan` |
| R6 | Avisar lo que no se entiende | Un estado desconocido o un archivo sin la columna del titular se dicen; no se adivina | Regla del proyecto — Explícito | La anterior y `test_un_archivo_sin_la_columna_del_titular_lo_avisa_y_no_reparte_los_pendientes` |
| R7 | Decir de cuándo es el dato | La respuesta trae el nombre del archivo y la fecha de la exportación: ese es el «a hoy» | Pregunta del Gerente [15:39–15:40] — Explícito | `test_los_pendientes_por_titular_llegan_sin_nombres_y_dicen_cuantos_ya_tienen_recibo_bajado` |
| R8 | Decir cuántos ya tienen recibo bajado | Por titular y en total, con la regla de la tabla E | Tabla E — Propuesto | `test_dice_cuantos_pendientes_ya_tienen_su_recibo_bajado` |
| R9 | Guardar la reserva | En el chat solo hay recuentos: cada titular va por su número de fila. Nombres, comercios e importes van solo en el archivo de trabajo | Confidencialidad de la metodología; [P-03](../../01-contexto/preguntas-abiertas.md) — Explícito | La de R7 y `test_el_excel_de_pendientes_trae_el_resumen_por_titular_los_recibos_listos_y_el_detalle` |
| R10 | Coincidir con el reporte de Daniel | El mismo día y con la misma exportación, los recuentos por titular coinciden, o cada diferencia tiene explicación | Condición de la fase 5 de la metodología — Propuesto | **Pendiente:** necesita la exportación real y el reporte de Daniel |

**Regla que falta.** La guía ignora los reembolsos y los pagos de la tarjeta [LLC L244]. En la exportación todavía no se sabe cómo distinguirlos, así que hoy no se filtran ([P-64](../../01-contexto/preguntas-abiertas.md)). — Por confirmar

## 3. Alternativas

| Alternativa | A favor | En contra |
|---|---|---|
| Esperar el reporte directo del módulo | Es lo que Daniel quiere y ya pidió a Tecnología [16:21]; sería la fuente definitiva | No tiene fecha |
| Seguir con el asistente de Daniel | Ya lo hace, y pasa por el libro | Solo corre en su equipo y con su cuenta; su objetivo es poder compartirlo [17:07] |
| Leer la exportación del módulo y contar | No depende de su equipo; se puede pedir por chat; reúne los recibos ya bajados | No pasa por el libro: puede traer falsos pendientes |
| No automatizar | Sin riesgo de duplicar | La pregunta se sigue respondiendo a mano cada semana |

**Decisión (propuesta):** leer la exportación, como puente. Se retira cuando el módulo entregue su propio reporte. — Propuesto; la aprueban Miki y Fabián

**Para no duplicar a Tecnología.** En la lista del 2026-12-22 se pregunta para cuándo sale el reporte directo del módulo: si sale pronto, este incremento no pasa del laboratorio. — Explícito

## 4. Diseño

```mermaid
flowchart LR
    exportar["Persona exporta los gastos del módulo"] --> carpeta["Carpeta de gastos del equipo"]
    carpeta --> contar["Programa cuenta por titular"]
    facturas["Recibos bajados del proveedor"] --> contar
    contar --> chat["Chat: solo recuentos"]
    contar --> excel["Archivo de trabajo con nombres"]
    excel --> revisar["Project Manager revisa y entrega"]
```

- **Sin modelo de lenguaje en el recuento.** Leer, contar y armar el archivo es código fijo. El agente solo pide el recuento y lo explica.
- **El archivo de trabajo** tiene tres hojas: el resumen por titular, los recibos ya bajados que se pueden subir y el detalle de cada pendiente. Queda en una carpeta del equipo, fuera del repositorio.
- **La fuente puede cambiar.** Cuando Tecnología dé la lectura del módulo, cambia solo la parte que lee; el recuento no.

## 5. Autonomía por etapa

| Etapa | Quién | Qué puede hacer el programa |
|---|---|---|
| Obtener | Una persona exporta del módulo | Nada: no entra al módulo |
| Contar | El programa | Leer el archivo y contar |
| Revisar | Daniel | Nada: no decide si un pendiente es real |
| Entregar | Daniel | Nada: no envía nada |

## 6. Riesgos y controles

| Riesgo | Control |
|---|---|
| El recuento trae pendientes falsos, porque no pasa por el libro | La respuesta dice siempre que es lo que dice el módulo. R10 compara con el reporte de Daniel |
| El archivo real trae otras columnas | El lector reconoce las columnas por nombre y dice cuáles no entendió o faltan |
| Nombres o importes llegan a un servicio externo | R9: no salen del archivo de trabajo |
| Se duplica el reporte que hará el módulo | La pregunta a Tecnología y la decisión de retirarlo |

## 7. Lo que falta para aprobarlo

- [ ] Daniel: validar el modelo y las reglas R3 a R5.
- [ ] Daniel: compartir la exportación del módulo; con ella, ejecutar R10.
- [ ] Miki: autorizar el uso de datos reales (P-03) y aprobar el diseño.
- [ ] Fabián: confirmar que no duplica el reporte del módulo y decir su fecha.
- [ ] Definir cómo se reconocen los reembolsos y los pagos de la tarjeta (P-64).
