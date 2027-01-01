---
tipo: diseno
estado: propuesto
fecha: 2026-12-29
tarea: T10
vigencia: vigente
---

# Recibos pendientes: de dónde sale cada dato y cómo llega a Excel

**Estado:** borrador, propuesto · **Fecha:** 2026-12-29 · **Validación:** pendiente del Project Manager y de Tecnología

Responde tres preguntas sobre un solo reporte: de dónde sale cada campo, dónde se guardan los datos y qué hace que Power Query se actualice. Completa el [modelo automatizado](modelo-automatizado.md) y usa las tablas de la [plataforma de datos](../../04-automatizacion/plataforma-de-datos/README.md).

**Citas:** [H n], [LLC Ln] y [V mm:ss], como en el [modelo de hoy](2-modelo.md). **[Libro]** es el libro de prueba de la [entrega del 29](../../02-entendimiento/sesiones/2026-12-29-entrega-del-project-manager.md).

## Lo esencial

1. **Los datos se guardan en un solo lugar central, y Excel no es ese lugar.** Primero se pregunta si puede ser el ERP. Si no alcanza, una base administrada por Tecnología (P-69).
2. **Power Query no pone en marcha nada.** El programa publica un corte ya revisado y Power Query lo trae cuando alguien actualiza el libro.
3. **El reporte sale aunque nadie abra Excel.** Lo genera el programa desde el mismo corte.
4. **El recorrido ya funciona con datos inventados,** salvo un tramo: falta actualizar el libro en un Excel de verdad.

## El recorrido

```mermaid
flowchart LR
    modulo["Exportación del módulo (falta TI-1.1)"]
    programa["Programa: lee y comprueba"]
    central["Lugar central (falta P-69)"]
    corte["Corte publicado"]
    reporte["Reporte en Excel ya generado"]
    consulta["Power Query"]
    libro["Libro de revisión"]
    persona["Project Manager"]
    modulo -->|"Entrega los cargos"| programa
    programa -->|"Guarda original y resultado"| central
    central -->|"Publica si todo cuadra"| corte
    corte -->|"Genera sin abrir Excel"| reporte
    corte -->|"Se lee al actualizar"| consulta
    consulta -->|"Llena las tablas"| libro
    libro -->|"Se revisa"| persona
    persona -->|"Registra su decisión"| central
```

| # | Paso | Qué lo inicia | Si falla |
|---|---|---|---|
| 1 | Obtener la exportación | Hoy, una persona. Después, el calendario | No se sigue. Queda el corte anterior, con su fecha |
| 2 | Leer y comprobar | La llegada del archivo | Se rechaza y se avisa por qué |
| 3 | Guardar el original y el resultado | El paso 2 | No se publica |
| 4 | Publicar el corte | Que cuadren filas y pendientes | Nadie ve un corte a medias |
| 5 | Generar el reporte | El corte nuevo | Se repite desde el mismo corte |
| 6 | Actualizar el libro | Una persona, o la apertura del libro | El libro muestra la fecha del corte que tiene |
| 7 | Guardar la decisión | El Project Manager | Sin guardar, el caso sigue abierto |

El regreso del paso 7 no está construido.

## Dónde se guardan los datos

El lugar cambia con la etapa. El corte publicado conserva la misma forma en las tres, así que solo cambia de dónde lo lee la consulta. — Propuesto

| Etapa | Lugar | Por qué | Estado |
|---|---|---|---|
| **1. Prueba** | Carpeta local, fuera del repositorio | Son datos inventados | Funciona |
| **2. Piloto con una exportación real** | Carpeta privada en un equipo que decida la empresa. Cada corte se conserva | Son datos financieros, y Drive ya perdió un lote [LLC L182] | Falta el equipo (P-61) y reabrir la decisión sobre la exportación |
| **3. Operación** | El ERP o una base administrada | Varios procesos usan los mismos cargos y hacen falta permisos, historial y respaldo | Falta la respuesta de Tecnología (P-69) |

**El ERP sirve como lugar central si cumple cinco condiciones:**

- [ ] Da un identificador que no cambia entre exportaciones.
- [ ] Guarda el historial, no solo el último estado.
- [ ] Permite leer con un usuario de solo lectura.
- [ ] Tiene dónde guardar la decisión de una persona, con motivo y fecha.
- [ ] Admite datos que no nacen en él: QuickBooks, inventario y puntos.

**Si no las cumple, PostgreSQL o Azure SQL:** la que Tecnología ya administre. Las dos sirven, porque Excel lee el corte y no la base. La diferencia aparece solo si se quiere conectar Excel directamente: Power Query en Mac no trae PostgreSQL ([orígenes por versión](https://support.microsoft.com/en-us/office/power-query-data-sources-in-excel-versions-e9332067-8e49-46fc-97ff-f2e1bfa0cb16)), y con Azure SQL habría que probarlo.

**Qué no es el lugar central:** el libro de Excel, una carpeta de Drive ni el flujo de n8n.

## Cómo se actualiza Power Query

| Forma | Sirve para | Límite |
|---|---|---|
| **A mano:** «Actualizar todo» | La prueba y el piloto. En Windows y Mac [1, 2] | Depende de una persona |
| **Al abrir el libro** | El uso diario: se marca una vez en las propiedades de la conexión [1] | La página no aclara si está en Mac: se prueba |
| **Cada cierto número de minutos** [1] | No hace falta: el corte no cambia tan seguido | Solo con el libro abierto. — Inferido |
| **En la web, sin Excel instalado** | Más adelante, si los libros pasan a SharePoint u OneDrive | No actualiza un libro guardado en la nube de otro proveedor, como Drive ([orígenes por versión](https://support.microsoft.com/en-us/office/power-query-data-sources-in-excel-versions-e9332067-8e49-46fc-97ff-f2e1bfa0cb16)) |
| **Con Power Automate** | No sirve para esto | Puede responder que terminó sin haber actualizado ([Microsoft](https://learn.microsoft.com/en-us/office/dev/scripts/testing/power-automate-troubleshooting)) |

**Recomendación:** a mano en la prueba y al abrir en el piloto. Nada importante depende de ese paso, porque el reporte final ya salió.

**Si la fuente cambia,** solo se modifica la consulta de origen. Las demás agrupan lo que ella trae.

## De dónde sale cada campo

El reporte que recibe el Gerente tiene un resumen y un bloque por titular [H 14]. **Módulo** es la exportación del módulo de gastos. «Hecho» quiere decir que funciona con datos inventados.

### Resumen

| Campo | Fuente | Transformación y regla | En el laboratorio | Falta validar |
|---|---|---|---|---|
| `Cardholder` | Módulo, persona | Se agrupa por nombre. Sin nombre, va a «Sin titular» | Hecho | Que la exportación traiga la persona (TI-1.1) |
| `Cards` | Módulo, cuenta | Terminaciones distintas de cada titular | Hecho en el reporte del servicio; falta en la prueba de Excel | Si va completa o enmascarada |
| `#Receipts` | Módulo, estado | Cuenta los cargos en «Waiting for the receipt» | Hecho | Qué hacer con los falsos pendientes (tabla D) |
| `Total` | Módulo, importe | Suma por titular y por moneda. Que sea un importe, Inferido | **Falta** | Reembolsos (P-64) |
| `Nov`, `Dec` | Módulo, fecha | Cuenta por mes del cargo | Hecho en el servicio; en Excel solo está el total por mes | Qué meses y qué fecha usar (G-1.1) |

### Detalle por titular

| Campo | Fuente | Transformación y regla | En el laboratorio | Falta validar |
|---|---|---|---|---|
| `Date` | Módulo, fecha | Se pasa a un solo formato | Hecho | Formato real. Hoy `03/04` se lee como mes y día |
| `Merchant` | Módulo, comercio | Se conserva el texto original | Hecho | El nombre puede diferir del que da el banco |
| `Amount` | Módulo, importe | Decimal exacto, con su moneda | Hecho, pero **pierde el signo** | Reembolsos (P-64) |
| `PO#` | **Libro,** columna del PO | La del módulo a veces trae un identificador interno [H 9] | Usa la del módulo | Copia vigente del libro (P-27, PM-1.4) |
| `Card` | Módulo, cuenta | Solo la terminación | Hecho | — |
| `Notes` | Notas del Project Manager en el reporte anterior [H 9] | Se copian al reporte nuevo | **Falta** | Dónde las escribirá |

### Campos que añade el sistema

| Campo | Para qué | En el laboratorio |
|---|---|---|
| Fecha del corte | Saber de cuándo es «a hoy» | Hecho |
| Identificador del corte | Comprobar que el libro y el reporte salieron de los mismos datos | Hecho |
| Filas y pendientes esperados | Detener la carga si el corte llegó incompleto | Hecho |
| Situación | Falta, tiene, espera el cargo, descartado o por revisar | Hecho |
| Días y antigüedad | Ver primero lo más viejo. No está en el reporte de hoy | Hecho; por aprobar |

### Módulo o libro: no cuentan lo mismo

El Project Manager cuenta los importes en rosado del libro [H 14]. El programa cuenta el estado del módulo. **No van a coincidir a la primera:** el módulo marca como pendientes algunos recibos que ya están. Cada diferencia se explica con la tabla de la [prueba mínima](modelo-automatizado.md#prueba-mínima).

**La columna `Receipt` del libro no sirve para contar pendientes.** Según la guía, su «Yes» marca gastos internos [LLC L126, L153]. En el libro de prueba hay además «No» y vacías, sin explicación (P-71).

## Qué está probado y qué falta

La prueba está en [`procesos/analitica/recibos/`](../../../agente/procesos/analitica/recibos/): publica dos cortes inventados, genera el Excel y trae las dos consultas de Power Query. Sus pruebas automáticas pasan (2026-12-29).

| Qué | Estado |
|---|---|
| Publicar un corte y reemplazarlo sin duplicar | Probado (ficticio) |
| Rechazar un archivo vacío, truncado o sin columnas | Probado (ficticio) |
| Generar el reporte sin abrir Excel | Probado (ficticio) |
| Actualizar el libro con Power Query | **Sin ejecutar:** lo hace una persona en Excel |
| Guardar decisiones y notas | Sin construir |
| Usar el lugar central | Sin construir: espera P-69 |

**Por corregir antes de usar datos reales:**

1. **El signo del importe se pierde.** Un reembolso se vería como una compra.
2. **Un cargo que deja de venir bloquea el corte.** Protege de un archivo truncado, pero también rechazaría una exportación con otro rango de fechas. La [sincronización](../../04-automatizacion/plataforma-de-datos/2-sincronizacion.md#repetir-sin-duplicar) propone marcarlo como «no visto».
3. **El nombre del titular se agrupa tal como llega.** Escrito de dos formas, saldría como dos personas.

## Qué sigue

| Orden | Qué | Quién |
|---|---|---|
| 1 | Hacer la prueba en Excel: cargar el corte 1, publicar el 2, actualizar dos veces y comparar | Responsable del proyecto |
| 2 | Añadir `Total`, tarjetas, meses y notas a la prueba, y corregir los tres puntos | Laboratorio |
| 3 | Preguntar por las cinco condiciones del ERP | Tecnología (P-69) |
| 4 | Revisar la tabla de campos con un reporte real delante | Project Manager |
| 5 | Reabrir la exportación real y elegir dónde se guarda | Responsable del proyecto, con Tecnología (P-61) |

## Fuentes

1. [Actualizar una conexión de datos externa en Excel](https://support.microsoft.com/en-us/excel/refresh-an-external-data-connection-in-excel), leída el 2026-12-29.
2. [Importar y transformar datos en Excel para Mac](https://support.microsoft.com/en-us/excel/import-and-shape-data-in-excel-for-mac-power-query), leída el 2026-12-29.
