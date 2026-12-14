---
tipo: entendimiento
estado: borrador
fecha: 2026-12-11
tarea: T4
---

# T4 — Categorización de los movimientos bancarios de Inflight LLC: entendimiento

**Estado:** borrador · **Fecha:** 2026-12-11

## 1. Propósito y alcance

- Este documento describe el proceso **actual** de T4 en **Inflight LLC**: empieza cuando Daniel exporta los CSV de Chase y termina cuando copia los datos ya categorizados al libro maestro v9. Es el entregable de la fase 1 de la [metodología](../../00-metodologia.md) y la base de [2-modelo.md](2-modelo.md).
- **Dentro del alcance** [LLC L60–L68], [LLC L109], [LLC L309] — Explícito:
  - las dos cuentas de Chase, la de tarjeta y la corriente;
  - el archivo de trabajo, con las pestañas CC y ChK;
  - la skill `bank-transaction-categorization`;
  - la revisión de Daniel;
  - la copia al libro maestro.
- **Fuera del alcance.** Solo se mencionan para señalar dependencias:
  - la conciliación de recibos y PO con el ERP, que colorea la misma pestaña CC (T10) [LLC L224–L258] — Explícito;
  - la asignación de PO y el reembolso de viajes (T11) [S 04:53–07:23] — Explícito;
  - el P&L y el flujo de caja (T2), que consumen el resultado [LLC L448–L449], [LLC L469], [LLC L498] — Explícito.
- **Variantes en otras entidades.** Se describen en el [mapa de procesos](../../02-entendimiento/mapa-de-procesos.md); aquí solo se mencionan.
  - **Droneview:**
    - una sola cuenta en dírhams y una sola pestaña;
    - corte por fecha;
    - naranja claro para lo nuevo, y naranja fuerte con «Confirm» para lo dudoso;
    - textos de categoría que deben coincidir exactamente, incluidos los espacios finales.

    Fuentes: [DV L5–L8], [DV L36–L39], [DV L158–L161], [DV L165–L188] — Explícito.
  - **36PP:**
    - una pestaña para las cuentas de varias sociedades;
    - el CSV se identifica por su cabecera y el corte se hace por cuenta;
    - copia de seguridad antes de importar;
    - naranja significa «por revisar» y amarillo, «revisado»;
    - una parada explícita para que Daniel apruebe.

    Fuente: [36PP L76–L88] — Explícito.
  - La skill usa un motor común y un archivo de reglas por entidad [LLC L65], [LLC L68] — Explícito.

## 2. Fuentes y abreviaturas

| Abreviatura | Fuente | Qué es | Dónde está |
|---|---|---|---|
| [LLC Lnn] | `LLC Finance Workspace - Blue Print.md` | Manual vivo de Daniel para las tareas de finanzas de Inflight LLC. La sección de T4 ocupa L58–L220 | Archivo de contexto de Daniel, recibido el 2026-12-11. Se guarda solo en `fuentes/`, con su huella |
| [DV Lnn] | `Droneview_Transaction_Categorization_Task_Guide.md` | Guía de la misma tarea para Droneview | Ídem |
| [36PP Lnn] | `36PP -  Financial Department BLUEPRINT.md` | Manual de 36PP; el proceso bancario está en L76–L113 | Ídem |
| [S mm:ss] | [Sesión de observación del 2026-12-09](../../02-entendimiento/sesiones/2026-12-09-observacion.md) | Daniel muestra T4 en pantalla | Nota en el repositorio; transcripción en `fuentes/` |
| [R mm:ss] | [Reunión de arranque del 2026-12-09](../../01-contexto/2026-12-09-reunion-arranque.md) | Contexto general | Nota en el repositorio |

- **Versión del MD.** Es la del 2026-12-11 [LLC L9]. Desde esa fecha, las reglas que mandan están en `rules/inflight.json`. Ese archivo todavía no llegó. Toda regla citada aquí es un **primer borrador desde el MD, a confirmar con `rules/inflight.json`** [LLC L66] — Explícito.
- **Decisiones ya aprobadas.** Las aprobó Natalia el 2026-12-11 en la revisión AS-1 (registro local, puntos 2, 4 y 5) y aquí se aplican:
  - RC-4 y RC-6 corregidas;
  - reglas nuevas de RC-12 en adelante.
- **Otros documentos:** el [levantamiento de IFCORE-619](../../02-entendimiento/IFCORE-619-levantamiento.md) y la [metodología](../../00-metodologia.md).

**Glosario**

| Término | Significado | Fuente |
|---|---|---|
| CC | Pestaña `CC - Bank T`: movimientos de la cuenta de tarjeta | [LLC L122] |
| ChK | Pestaña `ChK - Bank Transactions`: movimientos de la cuenta corriente | [LLC L122] |
| PIC | Código del titular de la tarjeta. Aquí, «titular A», «titular B», etc. | [LLC L21] |
| GL / Sub-Cat | Cuenta contable (columna J) y subcuenta (columna K) | [LLC L126–L127] |
| PO / MPO | Número de orden de proyecto | [LLC L40] |
| ADM | PO de la división de gastos internos. Solo lo asigna Daniel | [LLC L40], [LLC L50] |
| «Internal» | Marca por defecto de gasto interno | [LLC L50], [LLC L153] |
| Archivo de trabajo | Copia dedicada del libro maestro donde escribe la skill. Su nombre exacto está en `fuentes/` | [LLC L74], [LLC L116] |
| Libro maestro v9 | `Inflight Finacial Report & Forecast FY 2026 Final (v9).xlsx` | [LLC L32] |
| Firma | Fecha de contabilización, importe y, opcionalmente, descripción normalizada | [LLC L80] |
| Corte | Fecha de contabilización de la fila superior de cada pestaña | [LLC L80] |
| Motor / configuración | Scripts comunes de la skill / reglas por entidad | [LLC L65] |

## 3. Resumen en cinco líneas

1. Daniel exporta de Chase dos CSV acumulados, de la tarjeta y de la cuenta corriente, y pide a su asistente de IA, con la skill, que los procese [LLC L62], [LLC L109], [LLC L115] — Explícito.
2. El asistente importa solo lo nuevo en las pestañas CC y ChK del archivo de trabajo [LLC L74], [LLC L78], [LLC L80] — Explícito:
   - corte y firma;
   - sin la fecha de hoy ni lo pendiente;
   - nunca descarta en silencio una línea real.
3. Categoriza con una cascada: reglas fijas, historial, palabras clave, categoría del banco y, por último, revisión. Marca en naranja lo nuevo y pregunta a Daniel los casos reservados [LLC L82], [LLC L86], [LLC L137], [LLC L153] — Explícito; el orden exacto de la cascada es Inferido.
4. Escribe en Drive con una protección por fecha de modificación, renombra los CSV con «Processed -» e informa. Después, Daniel revisa y corrige [LLC L105], [LLC L117], [S 13:43] — Explícito.
5. Daniel copia a mano los datos al libro maestro v9. Su P&L y su flujo de caja leen columnas y textos exactos con SUMIFS [LLC L309], [LLC L469], [LLC L498] — Explícito; cómo se hace la copia está Por confirmar.

## 4. Disparador, frecuencia, roles y sistemas

| Aspecto | Descripción | Fuente | Etiqueta |
|---|---|---|---|
| Disparador | Daniel deja CSV nuevos y pide la ejecución en un chat nuevo. No hay disparador automático | [LLC L62], [LLC L118], [S 11:02] | Explícito |
| Frecuencia | Las fuentes no coinciden: «cada pocos días» [LLC L109], «más o menos semanal» [LLC L118] y unas quince ejecuciones entre el 2026-10-28 y el 2026-12-08 según el registro de cambios [LLC L210]. Ver D-T4-12 | [LLC L109], [LLC L118], [LLC L210] | Explícito; la frecuencia real está Por confirmar |
| Ventana de datos | Cada CSV es acumulado: va desde el inicio del mes | [LLC L115] | Explícito |
| Daniel | Dueño del proceso. Exporta, lanza la ejecución, responde preguntas, revisa, corrige, decide los casos reservados y copia al libro maestro | [LLC L50], [LLC L78], [LLC L82], [LLC L309], [S 13:43] | Explícito |
| Asistente de IA de Daniel, con la skill | Selecciona, categoriza, marca, verifica, escribe y renombra. Pregunta los casos reservados y actúa como un director financiero que señala riesgos | [LLC L54], [LLC L60–L68], [LLC L105] | Explícito |
| Tarea de conciliación con el ERP | Trabaja sobre la pestaña CC del mismo archivo, en otro chat | [LLC L224–L226] | Explícito |
| Fabián | Gestiona un acceso a la plataforma del proveedor de nómina para crear una API. El resultado no se ha confirmado | [S 21:28–23:37] | Explícito |
| Chase | Banca en línea con dos cuentas: tarjeta y corriente | [LLC L109] | Explícito; el acceso y el método de exportación están Por confirmar (P-26) |
| Drive compartido | Carpeta `1.4.11 Financial and Expenses Reports`. Contiene el libro maestro y la carpeta de archivos del asistente, con subcarpetas para CSV, JSON, MD y Python | [LLC L32], [LLC L38] | Explícito |
| Skill | Motor común en Python (`engine/engine.py`, `engine/build_rows.py`) y reglas de la entidad (`rules/inflight.json`), en la carpeta del motor de categorización | [LLC L65] | Explícito |
| Archivo de trabajo | Copia dedicada del libro maestro. Tiene las pestañas CC y ChK y otras más, como compras de activos y las pestañas del proyecto de Las Vegas | [LLC L74], [LLC L116] | Explícito |
| Libro maestro v9 | Libro grande con fórmulas dinámicas: P&L, Dashboard, Transactions Summary, Finance DB y Weekly Cash Analysis | [LLC L32] | Explícito |
| Excel y Google Sheets | Pasar el libro de Sheets a Excel y viceversa lo remodela: inserta columnas y cambia índices de estilo | [LLC L32] | Explícito |
| Chat del asistente | Sirve para preguntar, entregar el archivo e informar | [LLC L86], [LLC L105] | Explícito |

## 5. Diagrama descriptivo

El mismo diagrama, para presentarlo, está en la [sección 8 del tablero de FigJam](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=18-713), con un carril por rol.

```mermaid
flowchart TB
    subgraph banco["Banco"]
        generarCsv["Generar CSV acumulado del mes"]
    end
    subgraph daniel["Daniel"]
        inicio(["Inicio"])
        exportarCsv["Exportar CSV de las dos cuentas"]
        guardarCsv["Guardar CSV en la carpeta"]
        pedirEjecucion["Pedir ejecutar la categorización"]
        responderPreguntas["Responder preguntas del asistente"]
        revisarFilas["Revisar y corregir filas naranjas"]
        ajustarFilas["Dividir préstamo y asignar PO ADM"]
        copiarMaestro["Copiar datos al libro maestro (falta P-T4-01)"]
        fin(["Fin"])
    end
    subgraph asistente["Asistente de IA de Daniel"]
        confirmarArchivo["Confirmar archivo de trabajo"]
        leerEstado["Leer estructura, cortes y marcas"]
        seleccionarFilas["Seleccionar filas nuevas (tabla 3.1)"]
        categorizarFilas["Categorizar filas (tabla 3.2)"]
        hayCasos{"¿Hay casos para Daniel?"}
        preguntarDaniel["Preguntar a Daniel con evidencia"]
        construirArchivo["Insertar filas y aplicar colores"]
        verificarArchivo["Verificar archivo antes de entregar"]
        escribirDrive["Escribir archivo con protección de fecha"]
        renombrarCsv["Renombrar CSV como procesados"]
        informarResumen["Informar resumen y filas amarillas"]
    end
    subgraph driveExcel["Drive y Excel"]
        archivoTrabajo[("Archivo de trabajo, pestañas CC y ChK")]
        libroMaestro[("Libro maestro v9")]
        recalcularInformes["Recalcular resultados y flujo de caja"]
    end
    inicio --> exportarCsv
    exportarCsv --> generarCsv
    generarCsv --> guardarCsv
    guardarCsv --> pedirEjecucion
    pedirEjecucion --> confirmarArchivo
    confirmarArchivo --> leerEstado
    archivoTrabajo -.-> leerEstado
    leerEstado --> seleccionarFilas
    seleccionarFilas --> categorizarFilas
    categorizarFilas --> hayCasos
    hayCasos -->|"Sí"| preguntarDaniel
    preguntarDaniel --> responderPreguntas
    responderPreguntas --> construirArchivo
    hayCasos -->|"No"| construirArchivo
    construirArchivo --> verificarArchivo
    verificarArchivo --> escribirDrive
    escribirDrive -.-> archivoTrabajo
    escribirDrive --> renombrarCsv
    renombrarCsv --> informarResumen
    informarResumen --> revisarFilas
    revisarFilas --> ajustarFilas
    ajustarFilas --> copiarMaestro
    copiarMaestro -.-> libroMaestro
    copiarMaestro --> recalcularInformes
    recalcularInformes --> fin
```

**Cómo leerlo:**

- **Inferido:**
  - El diagrama resume la tabla de la sección 6.
  - Las tablas 3.1 y 3.2 están en [2-modelo.md](2-modelo.md).
  - La protección por fecha, la vuelta atrás y los caminos de error se dibujan en el nivel analítico de ese mismo documento.
- **Por confirmar (P-T4-01):** el nodo de la copia al libro maestro, porque no se sabe cómo ni cuándo se hace.

## 6. Paso a paso trazado

| N.º | Rol | Acción | Entrada | Salida | Sistema o archivo | Regla | Control | Excepción | Fuente | Etiqueta |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Daniel | Decide ejecutar cuando hay movimientos nuevos | — | Decisión de ejecutar | — | — | — | Sin calendario fijo (D-T4-12) | [LLC L109], [LLC L118] | Explícito |
| 2 | Daniel | Exporta el CSV de la cuenta de tarjeta | Banca en línea de Chase | CSV acumulado desde el inicio del mes | Chase | RC-12 | — | Los cargos pendientes salen sin importe | [LLC L80], [LLC L109], [LLC L115], [S 09:49] | Explícito |
| 3 | Daniel | Exporta el CSV de la cuenta corriente | Banca en línea de Chase | CSV acumulado, con el saldo | Chase | RC-12 | — | — | [LLC L109], [LLC L115], [36PP L80] | Explícito; columnas del CSV, Inferido de 36PP |
| 4 | Daniel | Guarda cada CSV, sin prefijo, en su subcarpeta: tarjeta o cuenta corriente | CSV | CSV pendiente | Drive: subcarpetas `CSV Files/CC transactions/` y `CSV Files/ChK Transactions/` de la carpeta de archivos del asistente | RC-1 | El nombre lleva la fecha de exportación | Varios CSV pendientes de una misma cuenta (D-T4-13) | [LLC L115], [S 10:48] | Explícito |
| 5 | Daniel | Abre un chat nuevo y pide ejecutar la categorización de Inflight | Petición | Skill cargada con el procedimiento, el motor y las reglas | Asistente; carpeta del motor | — | — | — | [LLC L62], [LLC L65], [S 11:02] | Explícito |
| 6 | Asistente | Confirma con Daniel qué archivo de trabajo usar | Nombre del archivo | Archivo confirmado | Archivo de trabajo | — | Confirmación de Daniel | Daniel indica otro archivo | [LLC L116] | Explícito |
| 7 | Asistente | Copia la versión viva desde Drive y la descomprime | Archivo en Drive | Copia local y fecha de modificación de referencia | Drive | — | Base de la protección por fecha | Archivo abierto en Excel (D-T4-16) | [LLC L105], [LLC L165] | Explícito; que anota la fecha es Inferido de L105 |
| 8 | Asistente | Vuelve a derivar la estructura en cada ejecución | Copia local | Mapa de hojas, encabezados por nombre, estilos base y estado oculto de cada hoja | Partes XML del archivo | — | Nunca se fijan letras de columna ni números de hoja | Columnas movidas por Daniel | [LLC L74], [LLC L76], [LLC L122], [LLC L181] | Explícito |
| 9 | Asistente | Inventaria las marcas existentes | Copia local | Lista de naranjas sin revisar, amarillos, rosas, magentas, PO ADM y proveedores en amarillo | Archivo de trabajo | RC-4, RC-5, RC-14 | Las marcas se conservan | — | [LLC L82], [LLC L85], [LLC L105], [LLC L155] | Explícito |
| 10 | Asistente | Identifica los CSV sin prefijo «Processed -» | Subcarpetas de CSV | CSV por cuenta | Drive | RC-1 | — | Un CSV ya procesado se salta | [LLC L117], [S 11:35] | Explícito |
| 11 | Asistente | Lee el corte de cada cuenta | Pestaña CC o ChK | Fecha de contabilización de la fila superior | Archivo de trabajo | RC-2 | — | La fila superior no es la más reciente (D-T4-14) | [LLC L80], [S 11:55–12:13] | Explícito |
| 12 | Asistente | Selecciona las filas que importa (tabla 3.1 del modelo) | CSV, corte y firmas del archivo | Filas que se importan, se omiten o quedan en pregunta | Motor de la skill | RC-2, RC-12, RC-13 | Firma; excluye la fecha de hoy; omite las filas con importe vacío | Duplicado grande; fila anterior al corte que falta en el archivo | [LLC L78], [LLC L80], [LLC L96] | Explícito |
| 13 | Asistente | En CC, asigna titular y tarjeta | Columna de tarjeta del CSV | Columnas A (PIC) y B (tarjeta) | Motor; tabla de titulares | — | Una tarjeta se guarda como texto | Tarjeta que no está en la tabla: Por confirmar | [LLC L21–L30], [LLC L135] | Explícito |
| 14 | Asistente | Categoriza cada fila con la cascada (tabla 3.2) | Descripción normalizada, historial y reglas | Columnas I, J, K, L, M o N y notas | Motor; `rules/inflight.json` | RC-3, RC-7 | Una fila sin base va a revisión | Descripción ambigua | [LLC L89–L101], [LLC L137], [LLC L141–L151], [S 12:34–12:49] | Explícito; que las reglas fijas vayan antes que el historial es Inferido |
| 15 | Asistente | Aplica las reglas por importe (tabla 3.4) | Importe y descripción | Categoría, nota o pregunta | Motor | — | Avisa de un importe no habitual | Importe fuera de la tabla | [LLC L78], [LLC L99], [LLC L143–L144] | Explícito |
| 16 | Asistente | Aplica las marcas de uso interno y la unidad de negocio | J, titular y proveedor | CC: P, S y M. ChK: O y P | Motor | RC-14 | La regla manda sobre el historial; no se toca el ADM | Columna del ADM en ChK (D-T4-09) | [LLC L153], [LLC L155], [LLC L157] | Explícito |
| 17 | Asistente | Escribe las columnas auxiliares como valores | Fila categorizada | CC: V–X, AA y AB. ChK: R–V | Motor | — | Sin fórmulas ni vínculos externos | ¿Fórmulas o valores? (D-T4-10) | [LLC L76] | Explícito |
| 18 | Asistente | Detecta proveedores nuevos de suscripciones | J, L y `ds_vendors.json` | Azul claro y «NEW» en la columna O de CC | Motor; `ds_vendors.json` | RC-15 | — | — | [LLC L133], [LLC L159] | Explícito |
| 19 | Asistente | Cruza las filas nuevas con los proveedores en amarillo | L, proveedores en amarillo y lista de supresión | Pregunta, o naranja directo | Motor | RC-5 | Lista de supresión | — | [LLC L86] | Explícito |
| 20 | Asistente | Pregunta a Daniel y espera su respuesta | Casos con evidencia | Ejecución sin finalizar | Chat | RC-5, RC-13 | Aprobación previa | Daniel no responde (D-T4-18) | [LLC L86], [LLC L96], [LLC L99] | Explícito; que la ejecución queda en pausa es Inferido |
| 21 | Daniel | Responde cada pregunta | Preguntas | Amarillo o naranja; a qué corresponde el cargo de Apple; si importa o no la segunda transferencia | Chat | RC-5, RC-13 | — | — | [LLC L86], [LLC L96], [LLC L99] | Explícito |
| 22 | Asistente | Inserta las filas nuevas arriba y desplaza las existentes | Filas categorizadas | Hojas CC y ChK modificadas | Partes XML de las dos hojas, de los estilos y del libro | RC-4 | Solo cambian esas partes; respeta el estado oculto de cada hoja; escribe el texto en línea | — | [LLC L74], [LLC L133], [LLC L166–L169] | Explícito |
| 23 | Asistente | Colorea las filas nuevas | Filas nuevas | Naranja en toda la banda, amarillo confirmado o azul | Estilos del archivo | RC-4, RC-15 | Conserva los colores existentes | — | [LLC L82], [LLC L85], [LLC L86], [LLC L133] | Explícito |
| 24 | Asistente | Activa el recálculo al abrir y quita la cadena de cálculo | Libro | El libro se recalcula entero al abrirlo | Partes XML del libro | — | — | — | [LLC L170], [LLC L180] | Explícito |
| 25 | Asistente | Verifica el archivo | Archivo nuevo y original | Resultado de la verificación | Motor | — | Que cargue; que solo cambien las partes esperadas; que las partes compartidas sigan idénticas; que el número de fórmulas dinámicas no cambie; que las filas se lean bien | Si falla la verificación: Por confirmar | [LLC L171] | Explícito |
| 26 | Asistente | Entrega el archivo en el chat | Archivo verificado | Copia en el chat | Chat | — | — | — | [LLC L105], [LLC L172] | Explícito |
| 27 | Asistente | Comprueba si el archivo de Drive cambió | Fecha de referencia y fecha actual | Sigue, o rehace sobre la versión nueva | Drive | — | Protección por fecha; nunca fuerza la escritura | Daniel editó durante la ejecución | [LLC L105] | Explícito |
| 28 | Asistente | Escribe el archivo en Drive | Archivo verificado | Archivo de trabajo actualizado | Drive | — | — | — | [LLC L105] | Explícito |
| 29 | Asistente | Renombra con «Processed -» los CSV que usó | CSV | CSV marcados | Drive | RC-1 | — | — | [LLC L105], [LLC L117] | Explícito |
| 30 | Asistente | Informa en el chat | Resultado de la ejecución | Resumen; filas amarillas nuevas y anteriores; línea del préstamo que hay que dividir | Chat | — | Informe de los amarillos | — | [LLC L78], [LLC L87] | Explícito; el contenido completo del resumen está Por confirmar |
| 31 | Daniel | Revisa las filas naranjas y corrige | Archivo de trabajo | Filas corregidas y sin naranja; amarillo en lo dudoso | Archivo de trabajo, en Excel | RC-4 | Revisa cada fila nueva | Comida confundida con gasolina; pasaje confundido con servicios de vuelo | [LLC L82], [S 13:06], [S 13:43], [S 16:17–16:46] | Explícito |
| 32 | Daniel | Divide a mano la línea del préstamo | Línea con la nota de división | Líneas de préstamo, línea de crédito e intereses | Archivo de trabajo | RC-12 | — | — | [LLC L78], [LLC L105] | Explícito |
| 33 | Daniel | Cambia «Internal» por un PO ADM donde corresponde | Filas con «Internal» | PO ADM | Archivo de trabajo | RC-14 | — | — | [LLC L50], [LLC L155] | Explícito |
| 34 | Daniel y asistente | Daniel confirma el proveedor nuevo; el asistente lo añade a la lista | Fila azul | `ds_vendors.json` actualizado | `ds_vendors.json` | RC-15 | Confirmación previa | — | [LLC L159] | Explícito; en qué ejecución se añade está Por confirmar |
| 35 | Daniel | Resuelve los asuntos abiertos | Lista de asuntos abiertos | Cuenta definitiva o caso pendiente | Archivo de trabajo | — | — | Movimientos sin origen o sin beneficiario | [LLC L184–L197], [LLC L206] | Explícito; cuándo lo hace está Por confirmar |
| 36 | Daniel | Copia los datos al libro maestro v9 | Pestañas CC y ChK revisadas | Pestañas del libro maestro actualizadas | Libro maestro v9 | — | No hay ninguno documentado | — | [LLC L32], [LLC L309] | Explícito que la hace; cómo y cuándo, Por confirmar (D-T4-01) |
| 37 | Libro maestro | Recalcula el P&L y el flujo de caja | Pestañas CC y ChK del libro maestro | Informes actualizados | Libro maestro v9 | — | El saldo de ChK se compara con el del banco | Un texto de cuenta distinto rompe los SUMIFS | [LLC L448–L449], [LLC L469], [LLC L498], [S 15:06–15:28] | Explícito |
| 38 | Daniel o asistente | Cambia una regla después de una corrección | Corrección de Daniel | Regla nueva en `rules/inflight.json` | Configuración | — | No hay ninguno documentado | — | [LLC L5], [LLC L66] | Explícito que el cambio va en el JSON; quién lo hace y cómo, Por confirmar (D-T4-20) |

## 7. Pasos manuales

- Exportar desde Chase los dos CSV (pasos 2 y 3) [LLC L109] — Explícito.
- Guardarlos sin prefijo en su subcarpeta (paso 4) [LLC L115] — Explícito.
- Abrir un chat nuevo y lanzar la tarea (paso 5) [LLC L62] — Explícito.
- Confirmar el archivo de trabajo (paso 6) [LLC L116] — Explícito.
- Responder las preguntas durante la ejecución (paso 21) [LLC L86], [LLC L96], [LLC L99] — Explícito.
- Revisar y corregir cada fila naranja, quitar el naranja y marcar en amarillo lo dudoso (paso 31) [LLC L82], [S 13:06], [S 13:43] — Explícito.
- Dividir la línea del préstamo en principal, línea de crédito e intereses (paso 32) [LLC L78] — Explícito.
- Cambiar «Internal» por el PO ADM (paso 33) [LLC L50], [LLC L155] — Explícito.
- Confirmar los proveedores nuevos de suscripciones (paso 34) [LLC L159] — Explícito.
- Resolver los asuntos abiertos (paso 35) [LLC L184–L197] — Explícito:
  - Zelle a personas;
  - depósitos de origen desconocido;
  - transferencia a una cuenta propia;
  - gastos de rodaje.
- Copiar los datos al libro maestro v9 (paso 36) [LLC L309] — Explícito.
- Recalcular a mano si el resumen no se actualiza [LLC L180] — Explícito.
- Cerrar el archivo en Excel antes de que el asistente escriba. Está escrito para la tarea del ERP y para 36PP, no para T4 [LLC L256], [36PP L104] — Por confirmar.
- Desglosar los cargos de nómina sin detalle: la sesión lo describe como manual y el MD, como regla [S 23:37–24:17], [LLC L143] — Por confirmar (D-T4-21).

## 8. Lo que no se puede romper aguas abajo

### 8.1 Quién consume las pestañas

| Consumidor | Qué lee | Cómo | Fuente | Etiqueta |
|---|---|---|---|---|
| Weekly Cash Analysis, reales semanales (primer diseño) | ChK: D, F, J y K | SUMIFS por semana: D entre el inicio y el fin de la semana; J empieza por el código de la cuenta (o K, por subcuenta); F negativo. Los cobros son «Sales Revenue» neto; los otros ingresos, los positivos sin «Sales Revenue» | [LLC L469] | Explícito |
| Weekly Cash Analysis, réplica del P&L (diseño vigente) | CC: C, H, I y J. ChK: D, F, J y K | SUMIFS cuyo criterio es la etiqueta de cada fila hoja del P&L, con el espacio duro cambiado por un espacio normal. Los gastos de tarjeta son CC J dentro de una lista de Transactions Summary; los pagos de tarjeta, CC I igual a un texto de Transactions Summary; la línea de crédito y el préstamo a plazo, ChK J igual a etiquetas del Dashboard | [LLC L498] | Explícito |
| Datos que usa el flujo de caja | ChK: D, F, H (saldo real para el saldo inicial y final), J y M. CC: C, H y J | Lectura directa | [LLC L448–L449] | Explícito |
| P&L, Summary y Dashboard | Filas categorizadas de CC y ChK | Fórmulas | [LLC L109], [LLC L111], [S 15:06–15:28] | Explícito; las columnas exactas del P&L están Por confirmar (P-27) |
| P&L por unidad de negocio | M de CC y O de ChK | Por confirmar | [LLC L111], [LLC L157], [LLC L204] | Inferido |
| Vistas por proyecto | PO: S de CC y P de ChK | Excluyen ADM e «Internal» | [LLC L52] | Explícito |
| Conciliación con el ERP (otra tarea, mismo archivo) | CC: H y S | Lee y colorea | [LLC L226], [LLC L241–L253] | Explícito |

### 8.2 Textos y formatos exactos de los que dependen

| Texto o formato | Columna | Por qué importa | Fuente | Etiqueta |
|---|---|---|---|---|
| Nombre de la cuenta empezando por su código e idéntico a la etiqueta de la fila del P&L | J (CC y ChK) | Es el criterio de los SUMIFS | [LLC L469], [LLC L498] | Explícito |
| Doble espacio en «Legal & Professional  Services» | J | Con un espacio de menos, la fila no coincide | [LLC L143] | Explícito el doble espacio; el efecto es Inferido |
| Espacio duro en algunas etiquetas del P&L (la fórmula lo sustituye) | P&L | Un texto de J con espacio duro no coincide | [LLC L498] | Explícito la sustitución; el efecto sobre J es Inferido |
| «Sales Revenue» | J de ChK | Cobros | [LLC L148–L149], [LLC L469] | Explícito |
| «Income» | I | Tipo de los abonos de clientes | [LLC L149] | Explícito |
| «Credit card payment» | J de ChK | Pagos de tarjeta en el flujo de caja | [LLC L150], [LLC L448] | Explícito |
| Texto de pago de tarjeta en I de CC, cuyo valor está en Transactions Summary | I de CC | Pagos de tarjeta | [LLC L498] | Explícito el criterio; el texto exacto está Por confirmar |
| «Internal», «No Info» y «Yes» | CC: P, S y V–X. ChK: P y T–V | Marcas internas y vistas por proyecto | [LLC L52], [LLC L76], [LLC L153] | Explícito |
| Prefijo «ADM» en el PO | S de CC; en ChK, O o P | Vistas por proyecto | [LLC L40], [LLC L52], [LLC L155] | Explícito |
| Etiqueta de programa o producto | M de ChK | La lee el flujo de caja | [LLC L141], [LLC L448] | Explícito |
| Fechas como fecha y no como texto | C de CC, D de ChK | Comparaciones «≥» y «≤» | [LLC L469], [LLC L498] | Inferido |
| Clave de mes como número de serie del primer día del mes | AA de CC, R de ChK | Auxiliar | [LLC L76] | Explícito |
| Signo: negativo es una salida | F de ChK; H de CC | Criterio F «<0» | [LLC L469] | Explícito en ChK; en CC, Inferido |
| Todas las líneas del banco presentes | ChK | El saldo de la columna H cuadra con el banco | [LLC L78], [LLC L448] | Explícito |

### 8.3 Otras condiciones

- Las columnas del archivo de trabajo se mueven, por eso se mapean por el nombre del encabezado [LLC L76], [LLC L126] — Explícito.
- La copia al libro maestro probablemente exige el mismo orden de columnas en los dos libros [LLC L116], [LLC L309] — Inferido; Por confirmar (D-T4-01).
- El rango «Others» del libro maestro tiene ocho cuentas de gastos generales y se localiza por su contenido [LLC L129] — Explícito.

## 9. Errores conocidos y cómo se corrigieron

| Error | Causa | Corrección | Fuente | Etiqueta |
|---|---|---|---|---|
| Guardar el libro completo lo corrompe: se pierden metadatos, cambian los recuentos de las fórmulas FILTER y se reescriben todas las hojas | Guardado completo con openpyxl o LibreOffice | Edición quirúrgica del XML; nunca se guarda el libro completo | [LLC L163], [LLC L176] | Explícito |
| Se truncaba una parte de los estilos | La expresión regular capturaba demasiado | Expresión regular acotada | [LLC L177] | Explícito |
| XML mal formado | Un «&» literal en una fórmula | Se escapa | [LLC L178] | Explícito |
| Al desplazar filas se rompían los rangos de fórmulas compartidas | Fórmulas compartidas | Fórmulas independientes por fila. Hoy las columnas auxiliares son valores | [LLC L76], [LLC L179] | Explícito |
| El resumen no se actualizaba después de importar | Valores en caché y sin recálculo al abrir | Se activa el recálculo al abrir en cada ejecución; si no basta, recálculo manual | [LLC L180] | Explícito |
| Estilos base equivocados | Se leían de la fila superior, que es del lote anterior y está coloreada | Se usa la moda de las filas intermedias | [LLC L181] | Explícito |
| El archivo de trabajo perdió un lote entero (2026-10-01) | Dos copias del libro se sincronizaban por Drive mientras una estaba abierta en Excel | Deduplicar contra el archivo real y confirmar la fecha de la fila superior | [LLC L182], [LLC L215] | Explícito |
| Riesgo de fondo en el manejo de archivos | Copias vivas que se sincronizan | Recomendación: un solo archivo canónico, que no se abra durante la ejecución, y copias fechadas de solo lectura | [LLC L203] | Explícito; si ya se aplica está Por confirmar |
| Un ingreso de un cliente se clasificó como gasto (2026-10-12) | Signo de la transferencia | Corregido; el signo se revisa en cada transferencia | [LLC L194], [LLC L214] | Explícito |
| La categoría del banco era engañosa («Bills & Utilities») | La categoría del CSV | Reglas de excepción | [LLC L214] | Explícito |
| La regla de descartar la línea del préstamo impedía cuadrar el saldo | Descarte de esa línea | Regla revertida: la línea siempre se importa | [LLC L78], [LLC L212] | Explícito |
| Se confundía comida con gasolina y pasaje con servicios de vuelo | Descripción ambigua; la categoría del banco como respaldo | Daniel corrige. Hay una guardia para American Airlines | [LLC L101], [S 16:17–16:46] | Explícito el error; la relación con la guardia es Inferida |
| Vínculos externos al libro maestro en las columnas auxiliares: riesgo de errores de referencia | Vínculos entre libros | Daniel rompió los vínculos; ahora son valores | [LLC L76], [LLC L211], [LLC L309] | Explícito |

## 10. Línea base

- Los tiempos de la sesión **no son línea base**, porque Daniel explicaba mientras trabajaba ([metodología](../../00-metodologia.md), «Línea base») — Explícito.
- Las definiciones de esta tabla se fijan ahora y se reutilizan sin cambios en la fase 5.

| Métrica | Definición | Unidad y desglose | Cómo se mide | Procedencia prevista | Valor | Confianza |
|---|---|---|---|---|---|---|
| M-1 Tiempo por ejecución | Tiempo de trabajo de Daniel desde que empieza a exportar hasta que termina de copiar al libro maestro. Se separa en: exportar y guardar; lanzar y responder; revisar y corregir; copiar. La espera, mientras el asistente trabaja, se mide aparte | Minutos: mediana, rango y número de ejecuciones | Observación silenciosa cronometrada y autorregistro breve en cada ejecución | Observación y autorregistro | Pendiente | — |
| M-2 Filas por ejecución | Filas importadas en cada cuenta (CC y ChK) en una ejecución | Filas: mediana, rango y número de ejecuciones | Recuento del informe del asistente; comparación entre versiones del archivo | Historial: el registro de cambios anota las filas de cada ejecución [LLC L210–L218], y está el historial de versiones de Drive | Pendiente; se extrae en el entorno restringido | — |
| M-3 Porcentaje de filas que requieren una decisión de Daniel | Se suman las filas que preguntó el asistente, las que Daniel cambia al revisar y las que quedan sin clasificar o en «Ask My Accountant». La suma se divide por las filas importadas | Porcentaje por cuenta y por motivo | Comparación entre la versión entregada y la revisada; preguntas del chat | Historial y autorregistro | Pendiente | — |
| M-4 Retrabajo | (a) Filas que Daniel corrige después de la entrega, por campo: J, K, L, unidad de negocio y marcas. (b) Ejecuciones rehechas por cambio en Drive, verificación fallida o incidente. (c) Reglas que se cambian después de una ejecución | Filas y ejecuciones por mes | Comparación entre versiones, registro de cambios y autorregistro | Historial [LLC L174–L182], [LLC L210–L218] | Pendiente | — |
| M-5 Frecuencia | Ejecuciones por mes | Número | Registro de cambios e historial del chat | Historial [LLC L118], [LLC L210] | Pendiente | — |

## 11. Dudas y discrepancias

| ID | Duda | Fuentes que no coinciden o que faltan | Pregunta |
|---|---|---|---|
| D-T4-01 | **Copia al libro maestro.** ¿Cómo y cuándo se hace? ¿Se copian valores, filas nuevas o pestañas enteras? ¿Con los colores? ¿Se comprueba algo después? | [LLC L309] dice que Daniel copia; [LLC L116] dice que la tarea ya no edita el maestro. No hay ningún procedimiento escrito | P-T4-01 |
| D-T4-02 | **Duplicados legítimos.** La descripción es opcional en la firma. No se sabe si dos cargos idénticos y legítimos del mismo día se importan los dos, ni si la firma se compara también dentro del lote. «Grande» no tiene umbral | [LLC L80], [LLC L96] | P-T4-04 |
| D-T4-03 | **Regla por defecto.** El MD dice que una fila sin base se marca para revisión; en CC, además, se le pone la categoría del banco. No hay un estado visible propio, aparte del naranja general, y «Ask My Accountant» funciona como cuenta de espera | [LLC L97], [LLC L137], [LLC L151], [LLC L206] | P-T4-05 |
| D-T4-04 | **Moneda extranjera.** No hay regla en el MD de Inflight. Los cargos de viajes al exterior se categorizaron con la regla de respaldo. Droneview convierte con una paridad fija | [LLC L193], [DV L8] | P-T4-06 |
| D-T4-05 | **Gastos personales.** No hay regla en el MD de Inflight. En la reunión se propuso que, para el ERP, el agente pregunte si un gasto es personal | [R 08:42–10:53] | P-T4-07 |
| D-T4-06 | **Devoluciones y abonos en tarjeta.** No hay regla en el MD de Inflight. La conciliación con el ERP ignora los reembolsos; Droneview usa el tipo «Return» | [LLC L244], [DV L90], [DV L134] | P-T4-08 |
| D-T4-07 | **RC-6.** En la sesión, lo que no tiene recibo iba en morado. En el MD, el rosa en el importe significa «sin recibo» y el morado claro, «PO reemplazado» | [S 04:19], [LLC L249–L253] | P-T4-09 |
| D-T4-08 | **«Internal» frente al PO del ERP.** T4 pone «Internal» por regla, pero el ERP muestra un PO de proyecto en algunas de esas filas. La tarea del ERP solo lo informa. ¿Cuál manda? | [LLC L153], [LLC L253], [LLC L258] | P-T4-10 |
| D-T4-09 | **Columna del ADM en ChK.** L155 dice la columna O, pero en ChK la O es la unidad de negocio y el PO está en la P | [LLC L127], [LLC L155] | P-T4-11 |
| D-T4-10 | **¿Fórmulas o valores?** L76 dice que hoy las columnas auxiliares son valores fijos y que no hay fórmulas. L128 y L167 dicen que se regeneran desde plantillas | [LLC L76], [LLC L128], [LLC L167] | P-T4-12 |
| D-T4-11 | **¿Manda la guía o el JSON?** L38 dice que las guías de tareas escritas por personas son la fuente de verdad de las reglas; L66, que manda la configuración. Droneview cita una guía de Inflight que no se ha recibido | [LLC L38], [LLC L66], [DV L10] | P-T4-03 |
| D-T4-12 | **Frecuencia real** | [LLC L109], [LLC L118], [LLC L210]; en la sesión no se dijo | P-T4-13 |
| D-T4-13 | **Número de CSV.** En la sesión se habló de unos diez; el MD, de dos cuentas. No se sabe qué pasa si hay varios CSV pendientes de una misma cuenta | [S 09:49], [LLC L109], [LLC L115] | P-T4-13 |
| D-T4-14 | **Filas anteriores al corte que faltan en el archivo.** La regla del corte las omite sin aviso, y eso choca con «importar toda línea» | [LLC L78], [LLC L80] | P-T4-18 |
| D-T4-15 | **Precedencia entre reglas fijas e historial.** El MD dice «primero el historial», pero también «seguir la regla y no el historial viejo» y una corrección forzada para American Airlines | [LLC L101], [LLC L137], [LLC L153] | P-T4-17 |
| D-T4-16 | **Archivo abierto.** La comprobación del archivo de bloqueo está escrita para la tarea del ERP y para 36PP, no para T4, que solo usa la fecha de modificación. El lote perdido se perdió con el archivo abierto | [LLC L105], [LLC L182], [LLC L256], [36PP L104] | P-T4-14 |
| D-T4-17 | **«Revisado» y magenta.** Una fila queda revisada cuando se quita el naranja, pero no queda registro. El significado del magenta no está escrito | [LLC L82], [LLC L85], [LLC L205] | P-T4-15 |
| D-T4-18 | **Si Daniel no responde** a una pregunta durante la ejecución, no se sabe qué ocurre | [LLC L86], [LLC L96], [LLC L99] | P-T4-16 |
| D-T4-19 | **Saldo de la cuenta corriente.** ¿Para qué más se usa, además del flujo de caja? | [LLC L448]; decisión 4 de la revisión AS-1 | P-T4-19 |
| D-T4-20 | **Gobierno de las reglas.** No se sabe quién cambia `rules/inflight.json` ni cómo queda registrado. Hoy el asistente reescribe su propia sección | [LLC L5], [LLC L66]; criterio 2 de IFCORE-619 | P-T4-03 |
| D-T4-21 | **Nómina.** La sesión dice que el desglose se hace «por historial»; el MD, que se hace por el identificador del originador y el importe habitual. Hay una API en gestión | [S 21:28–23:37], [S 23:37–24:17], [LLC L143] | P-T4-20 |
| D-T4-22 | **Columnas sin regla escrita:** en CC, Q (Asset Registry), R (ID PU Code), Y y Z; en ChK, W | [LLC L126–L127] | P-T4-21 |

## 12. Registro de validación

| Fecha | Quién | Casos recorridos | Resultado | Observaciones |
|---|---|---|---|---|
| | | | | |
