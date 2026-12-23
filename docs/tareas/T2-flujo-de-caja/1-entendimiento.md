---
tipo: entendimiento
estado: borrador
fecha: 2026-12-23
tarea: T2
vigencia: vigente
---

# T2 — Informe de flujo de caja (análisis de caja semanal): entendimiento

**Estado:** borrador · **Creado:** 2026-12-23 · **Base:** la [sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md), las hojas 7 y 8 de su documento de capturas, la [reunión de arranque](../../01-contexto/2026-12-09-reunion-arranque.md) y la [observación](../../02-entendimiento/sesiones/2026-12-09-observacion.md) del 2026-12-09, y las sesiones del [16](../../02-entendimiento/sesiones/2026-12-16-avance-del-agente.md) y del [18](../../02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md)

Expediente de la fase 1 de la [metodología](../../00-metodologia.md) para la tarea T2 del [inventario de tareas](../../02-entendimiento/inventario-de-tareas.md), dentro del ticket [IFCORE-619](../../02-entendimiento/IFCORE-619-levantamiento.md). Es el reporte 6 de la lista del Gerente, «Cash Analysis» ([qué necesitamos de cada reporte](../../02-entendimiento/requisitos-por-reporte.md#6-análisis-de-caja-semanal)), y el tramo [R6] de la nota de la sesión. Lo valida el Project Manager. Los cuatro modelos del proceso actual están en [2-modelo.md](2-modelo.md).

## Para validar

1. **Qué es.** El reporte de «cash flow» de cada semana: la caja semana a semana de diciembre y la proyección por mes de enero a marzo de 2027, con un bloque de notas. El Gerente solo ve ese resumen [V 1:22:31], [V 1:24:05], [V 1:26:18]; [H 7]. — Explícito
2. **Quién lo pide y quién lo hace.** Lo pidió el Gerente en la reunión de arranque: cada semana, el martes, y con proyección hasta marzo [R 01:01:00], [R 54:50]. Lo arma el Project Manager [V 1:22:36], [V 1:30:56]. — Explícito. El martes no se volvió a mencionar después del 9. — Por confirmar (G-6.1)
3. **Cómo se hace hoy.** Tres preparaciones previas y ocho pasos con una sola decisión: teclear los criterios, dejar que la pestaña recalcule, leer enero a marzo, ver la caja, decidir si alcanza, traer plata de la línea de crédito si no alcanza, copiar el resumen a otro libro, escribir las notas, imprimir y mandar ([sección 3](#3-el-proceso-de-hoy)). — Explícito
4. **Dónde está el trabajo manual.** Pegar las dos pestañas del banco en el libro, teclear los criterios y las fechas de cobro, copiar el resumen a otro libro y escribir las notas ([sección 4](#4-dónde-duele)). — Explícito
5. **Lo que no está escrito.** La lógica de la proyección la fijó el Project Manager y vive en su asistente; no está escrita para que otra persona la corra. El blueprint describe una versión anterior de la pestaña y no conoce el informe aparte (D4; PM-6.3). — Explícito
6. **Lo que falta para tener reglas.** La regla de enero a marzo, porque lo dicho no coincide con lo que se ve en pantalla; el mínimo de caja y dónde se compara; qué celdas se teclean; qué bloque es el «summary»; quién decide el giro de la línea ([sección 11](#11-preguntas)). — Por confirmar
7. **El Project Manager confirma:** las preguntas de la [sección 11](#11-preguntas).

## Cómo leer este documento

- **Fuentes:**
  - `[V mm:ss]` y `[V h:mm:ss]`: minuto de la grabación de la [sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md). Sumando unas 15 h 37 min se obtiene la hora del reloj que usa la nota de la sesión: [V 1:22:36] ≈ 17:00. La transcripción por minutos junta varios minutos en un tramo, así que varias frases comparten la marca de inicio de su tramo; por ejemplo, todo lo dicho entre las 17:03 y las 17:07 lleva [V 1:26:18]. Lo que solo consta en la transcripción con hora del reloj se convierte y lleva «≈»: [V ≈1:28:00] ≈ 17:05;
  - «(pantalla)»: la descripción automática de lo que se compartía. Puede tener errores; cuando choca con una captura, vale la captura;
  - «(Notta)»: la tercera transcripción del 21, en PDF. Conserva palabras que las otras dos pierden, como «dólares» en la frase del mínimo de caja;
  - `[H n]`: hoja n del documento de capturas comentadas de los procesos 5 y 6, que preparó Natalia con la pantalla que el Project Manager compartió el 21. Este proceso ocupa el final de la hoja 7 y el principio de la 8; las capturas 7.1 y 7.2 se citan [H 7]. Las hojas 8 a 10 traen además un resumen automático, que solo sirve para contrastar. El documento no se versiona;
  - `[R mm:ss]`: [reunión de arranque del 2026-12-09](../../01-contexto/2026-12-09-reunion-arranque.md). `[S mm:ss]`: [observación del 2026-12-09](../../02-entendimiento/sesiones/2026-12-09-observacion.md). «Sesión del 16 [mm:ss]» y «sesión del 18 [mm:ss]»: las notas del [16](../../02-entendimiento/sesiones/2026-12-16-avance-del-agente.md) y del [18](../../02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md);
  - `[LLC Lnn]`: línea del blueprint de Inflight LLC del Project Manager (siglas en el [mapa de procesos](../../02-entendimiento/mapa-de-procesos.md)). Solo sirve de contraste: describe la pestaña como quedó el 2026-11-02, no la rutina del 21. No se versiona;
  - F01 a F17: fichas de la lectura guiada del documento de capturas y de las grabaciones, en la carpeta local del proceso. No se versionan; la [sección 12](#12-trazabilidad) dice dónde quedó cada una;
  - P-xx: [preguntas abiertas](../../01-contexto/preguntas-abiertas.md). PM-6.n, TI-6.n y G-6.n: pedidos del modelo de este proceso ([sección 9](#9-lo-que-se-necesita-de-cada-rol)).
- **Nombres:**
  - el libro de trabajo se llama de verdad `Inflight Finacial Report & Forecast FY 2026 Final (v11).xlsx`, con la errata «Finacial» del archivo [H 7]; se escribe así cuando se nombra entero y, en adelante, «libro v11». Es la versión del libro maestro que se usó el 21;
  - «el informe» es el libro `Inflight dec 26 - march 27 cashflow`, donde se pega el resumen [H 7];
  - «el asistente del Project Manager» es la herramienta con la que formuló la pestaña;
  - «Tecnología» es el equipo de TI; el «Líder técnico», su contraparte.
  - Se conservan en inglés las palabras que usó el Project Manager: «assumptions», «forecast», «budget», «summary» y «credit line».
- **Etiquetas:** **Explícito** (se dijo, se vio o está escrito), **Inferido** (se deduce; se dice de qué) y **Por confirmar**.
- **Datos:** sin saldos, metas, montos, monedas con cifra ni fechas de cobro; sin nombres de socios, clientes, propiedades ni personas. Sí se nombran archivos, pestañas, rótulos de filas, columnas y compañías.

## 1. Propósito y alcance

- **El pedido.** En la reunión de arranque, el Gerente puso como ejemplo de lo que pide en su correo diario cerrar el «cash flow» y mandarle cada semana, el martes, un reporte [R 01:01:00]. En la misma reunión habló de entregarle el «cash flow» hasta marzo [R 54:50]. — Explícito
- **El 21, el Project Manager lo recuerda.** Al terminar gastos de TI dijo que había otro reporte que el Gerente le pidió y que también tiene que mandar, el «Cash Analysis» [V 1:19:26]. Que «él» sea el Gerente: Inferido, porque Natalia estuvo en el arranque, donde el Gerente lo pidió. — Explícito
- **No está en el correo de las cinco preguntas.** El correo del Gerente que abrió la sesión lista cinco reportes, y el análisis de caja no es uno de ellos [V 45:08] (pantalla). — Explícito
- **Para qué sirve.** Para ver la caja semana a semana y decidir movimientos: si hay que traer plata de la «credit line» porque no habrá caja para los gastos, o si hay que presionar a los clientes para que paguen [V 1:24:05]. No es el reporte general de finanzas [V 1:24:05]. — Explícito
- **Horizonte.** Hasta marzo del año siguiente [V 1:22:36]; el informe rotula «2027 FORECAST» [H 7]. En el arranque se transcribió otro año ([R 54:50]; P-15). — Explícito; el año, Por confirmar con el Gerente (G-6.1)
- **Frecuencia.** Cada semana: el martes según el pedido del Gerente [R 01:01:00]; el 21, «todas las semanas», sin día [V 1:24:05]. — Explícito; el día, Por confirmar (G-6.1)
- **Qué ve el Gerente.** Solo la parte que el Project Manager llama el resumen del trabajo; los criterios los pone él por detrás [V 1:26:18]. — Explícito
- **Compañía.** Inflight LLC: es la pestaña del blueprint de esa compañía [LLC L407–L411]. — Explícito; que el informe cubra solo la LLC, Inferido
- **Relación con otras tareas:**
  - **T4.** Todo nace de categorizar cada transacción: de ahí salen el estado de resultados, el tablero y el análisis de caja [V 1:24:05]. Las dos pestañas categorizadas se pegan en el libro v11 (sesión del 18 [01:16:01]). — Explícito
  - **T3, plan de negocio.** El Gerente dijo que el Project Manager hace el «cash flow» y el plan de negocio anual «con lógicas» [R 01:01:00]. Si el plan alimenta el «budget» no se dijo (PM-6.7). — Explícito lo dicho; la relación, Por confirmar
  - **Reporte financiero mensual.** En la sesión del 18 se habló de un reporte de cierre de mes que pide el Gerente (sesión del 18 [19:51]). Si es otro entregable del mismo libro: Por confirmar.

## 2. La proyección del presupuesto, en palabras del Project Manager

El 21 no dijo «presupuesto» ni una vez. Dijo «assumptions», «forecast» y «budget», una vez cada una y en la misma frase, y habló de proyectar muchas veces. Lo que sigue va en palabras propias y en el orden de la sesión. — Explícito

1. **Qué es la hoja.** La pestaña es su hoja de trabajo. Toma la información, las «assumptions» y los criterios que se le ponen, y proyecta a partir del «forecast» y del «budget» que tienen, hasta marzo del año siguiente [V 1:22:36]. — Explícito
2. **Lo proyectado frente a lo real.** Se actualiza cada semana: de un lado está lo que dijeron que posiblemente iban a gastar y del otro lo real, y las dos cosas van juntas [V 1:24:05]. — Explícito
3. **De dónde nace.** De categorizar cada transacción. A partir de eso arma el estado de resultados, el tablero y el análisis de caja; por eso el módulo de Expenses es para él «primordial» [V 1:24:05]. — Explícito
4. **El «budget» de `P&L Dashboard`.** El Gerente y el Project Manager hicieron el trabajo en el tablero: desde mayo, mes a mes y categoría por categoría, proyectaron cuánto creían que podía ser el gasto. La fórmula compara a futuro con esas proyecciones y, en la misma pestaña, va registrando lo real [V 1:26:18]. — Explícito. Que «el tablero» sea la pestaña `P&L Dashboard`: Inferido, porque la pantalla pasa a esa pestaña cuando lo dice [V ≈1:29:00] (pantalla)
5. **La lógica que fijó.** Armó el modelo sabiendo a dónde quería llegar. Le dio a su asistente las indicaciones para proyectar, entre ellas tomar el promedio por categoría de los meses anteriores, y la lógica para construirlo. Antes las fórmulas las hacía él; ahora le pidió al asistente que formulara la pestaña y eligiera las fórmulas [V 1:26:18]. — Explícito
6. **No es un modelo de predicción.** Natalia preguntó si usó un modelo de predicción para los tres meses [V 1:25:53]. Respondió que fue un análisis de ida y vuelta con su asistente [V 1:26:18]. — Explícito
7. **Los supuestos que teclea.** Pone a mano los criterios, lo que supone que puede pasar, y proyecta las cuentas por cobrar: lo que responde cada cliente o la fecha en que cree que pagará. Todo está formulado para que la pestaña se actualice enseguida [V 1:26:18]. — Explícito
8. **El año siguiente.** Para los meses del año siguiente, dijo, el cálculo sale del promedio por categoría de lo gastado en el año [V 1:26:18]. — Explícito. Lo que se ve en la captura 7.2 no coincide ([sección 10](#10-diferencias-con-lo-que-ya-decía-el-repositorio); PM-6.2)
9. **El mínimo de caja.** Sabe cuál es el promedio de gasto mensual y que debe mantener en la cuenta un mínimo de caja cada mes, en dólares. Si queda por debajo, pasa lo que se estaba viendo en pantalla [V 1:26:18] (Notta). — Explícito; el valor no se escribe aquí. Su valor vigente y la fila donde lo compara: Por confirmar (PM-6.5)
10. **Su lectura de enero a marzo.** Ató la proyección de esos meses a cobrar las cuentas por cobrar [V 1:26:18]. — Explícito

**Lo que dijo el Gerente sobre la lógica.** El Project Manager hace el «cash flow» con lógicas y ya puso algunas en el asistente; el plan de negocio anual también lo hace con lógicas [R 01:01:00]. En la observación del 9, al hablar de otro reporte, el Project Manager contó que le da a su asistente la base del modelo a través de un proyecto que tiene entrenado con muchas lógicas [S 03:29]. — Explícito; que sea la misma forma de trabajo en caja, Inferido

**Lo que no dijo:** quién decide el giro y la presión a los clientes; dónde compara el mínimo de caja; qué celdas teclea; que la v11 repita el valor de diciembre en «2027 FORECAST». — Explícito (ausencia en las tres transcripciones)

## 3. El proceso de hoy

Los pasos son los del lienzo del modelo del proceso (versión 2, 2026-12-23), en el mismo orden y con la misma numeración. Cada paso sale de lo que dijo el Project Manager o de lo que mostró en pantalla; lo deducido va a las [preguntas](#11-preguntas). «Antes» es trabajo previo a la rutina semanal. Las fichas que respaldan cada paso están en la [sección 12](#12-trazabilidad).

| N.º | Quién (cargo) | Qué hace | Con qué (archivo, pestaña o sistema) | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Inicio | Gerente | Pide el reporte de «cash flow» cada semana, el martes, con proyección hasta marzo | Reunión de arranque; su correo diario | [R 01:01:00], [R 54:50]; [V 1:19:26] | Explícito. El año y la vigencia del martes, Por confirmar |
| Antes | Project Manager, con su asistente para categorizar (T4) | Categoriza cada transacción y pega las dos pestañas en el libro v11; copia y pega las pestañas completas | Libro v11: `ChK - Bank Transactions` y `CC - Bank T` | [V 1:24:05]; sesión del 18 [01:15:46]–[01:16:01]; [S 15:28]; [H 7], [H 8] | Explícito. Cada cuánto las pega, Por confirmar (PM-6.4, P-38) |
| Antes | Gerente y Project Manager | Proyectaron el gasto mes a mes, desde mayo, categoría por categoría: el «budget» | Libro v11: `P&L Dashboard` | [V 1:26:18]; [V ≈1:29:00] (pantalla); [H 8] | Explícito. Que sea esa pestaña, Inferido de la pantalla |
| Antes | Project Manager, con su asistente | Fijó la lógica de la proyección (el promedio por categoría de los meses anteriores) y pidió al asistente que formulara la pestaña | Libro v11: `Weekly Cash Analysis v3` | [V 1:26:18]; [V 1:22:36]; [R 01:01:00] | Explícito |
| 1 | Project Manager | Teclea los criterios, lo que supone que puede pasar, y la fecha en que proyecta el pago de cada cliente | Libro v11: `Weekly Cash Analysis v3` | [V 1:26:18]; [V ≈1:23:00] (pantalla); [V ≈1:28:00] (pantalla); [H 7] | Explícito. Qué celdas son, Inferido de la pantalla (PM-6.4) |
| 2 | — (pestaña formulada) | Recalcula semana a semana lo real de las dos pestañas frente al «forecast» y el «budget» | `Weekly Cash Analysis v3` | [V 1:22:36], [V 1:24:05], [V 1:26:18]; [H 7], [H 8] | Explícito |
| 3 | — (pestaña formulada) | Proyecta enero, febrero y marzo de 2027 en el bloque «2027 FORECAST»; según el Project Manager, con el promedio por categoría | `Weekly Cash Analysis v3` | [V 1:22:36], [V 1:26:18]; [H 7] | Explícito lo dicho. La regla que calcula la v11, Por confirmar (PM-6.2) |
| 4 | Project Manager | Ve la caja semana a semana frente al mínimo de caja mensual, en dólares, que debe quedar en la cuenta | `Weekly Cash Analysis v3`: fila «CASH AT THE END OF THE PERIOD» | [V 1:24:05]; [V 1:26:18] (Notta); [H 7], [H 8] | Explícito. Dónde compara el mínimo, Por confirmar (PM-6.5) |
| Decisión | Project Manager | ¿Habrá caja suficiente para responder a los gastos? Si no, paso 5; si sí, paso 6 | — | [V 1:24:05]; [H 8] | Explícito. Quién decide, Por confirmar (G-6.3) |
| 5 | Project Manager | Trae plata de la «credit line»: el giro se escribe en la fila «+ Credit line draws (your amounts)» | `Weekly Cash Analysis v3` | [V 1:24:05]; [V ≈1:25:00] (pantalla); [H 7] | Explícito la acción; la fila, Explícito (pantalla). Quién aprueba, Por confirmar (G-6.3) |
| 6 | Project Manager, en el informe | Copia el «summary», el primer bloque, y lo pega en el informe; hace uno por cada actualización | Informe `Inflight dec 26 - march 27 cashflow`; carpeta `1.4.11 Financial and Expenses Reports` | [V 1:22:36], [V 1:23:22]; [V ≈1:23:00] (pantalla); [H 7] | Explícito. Qué bloque exacto y si es un libro o una hoja nueva, Por confirmar (PM-6.6) |
| 7 | Project Manager, en el informe | Escribe las NOTES a partir del análisis: posición de caja, cuentas por cobrar y meta de cobro | Informe: bloque «NOTES» | [V 1:23:22]; [H 7] | Explícito la acción; los tres temas, Explícito (pantalla). Si las redacta él o una herramienta, Por confirmar |
| 8 | Project Manager | Imprime «el reporte de "cash flow"» y lo manda al Gerente | Informe impreso | [V 1:23:22]; [V 1:19:26]; [R 01:01:00] | Explícito. El soporte y el canal, Por confirmar |
| Fin | Gerente | Recibe solo el resumen del trabajo | — | [V 1:26:18] | Explícito, en una sola transcripción. Qué bloque ve, Por confirmar |
| Vuelve al 1 | Project Manager | Se actualiza todas las semanas | — | [V 1:24:05]; [H 8] | Explícito |

**Presionar a los clientes**, la otra salida dicha cuando la caja no alcanza, no tiene paso propio en el lienzo: se ve en la nota «3. Collection target» del paso 7 [V 1:24:05]; [H 7]. — Explícito. Si esa nota va siempre o solo cuando la caja no alcanza: Por confirmar

**El orden de los pasos 1 y 2.** El Project Manager contó primero el informe y después los criterios. Teclear va antes de recalcular porque la pestaña se actualiza enseguida con lo tecleado [V 1:26:18]. — Inferido de esa frase

```mermaid
flowchart TB
    subgraph gerente ["Gerente"]
        inicio(["Pide el reporte de cash flow cada semana, el martes, hasta marzo"])
        fin(["Recibe solo el resumen del trabajo"])
    end
    subgraph pm ["Project Manager"]
        logica["Antes: fijar la lógica y pedir que se formule la pestaña"]
        teclear["1 Teclear los criterios y la fecha de pago de cada cliente"]
        verCaja["4 Ver la caja semana a semana frente al mínimo mensual"]
        hayCaja{"¿Habrá caja suficiente para responder a los gastos?"}
        girar["5 Traer plata de la credit line"]
        imprimir["8 Imprimir el reporte y mandarlo al Gerente"]
    end
    subgraph informe ["Informe Inflight dec 26 - march 27 cashflow"]
        copiar["6 Copiar el summary y pegarlo en el informe"]
        notas["7 Escribir las NOTES a partir del análisis"]
    end
    subgraph wca ["Weekly Cash Analysis v3 del libro v11"]
        recalcular["2 Recalcular lo real frente al forecast y el budget"]
        proyectar["3 Proyectar enero a marzo en 2027 FORECAST, regla por confirmar"]
    end
    subgraph pld ["P&L Dashboard del libro v11"]
        budget["Antes: Gerente y Project Manager proyectan el gasto por categoría desde mayo"]
    end
    subgraph bt ["ChK - Bank Transactions y CC - Bank T del libro v11"]
        pegar["Antes: categorizar cada transacción y pegar las dos pestañas"]
    end
    inicio --> teclear
    pegar -->|"Lo real"| recalcular
    budget -->|"Budget y forecast"| recalcular
    logica -->|"Fórmulas"| recalcular
    teclear -->|"Se actualiza enseguida"| recalcular
    recalcular --> proyectar
    proyectar --> verCaja
    verCaja --> hayCaja
    hayCaja -->|"No"| girar
    hayCaja -->|"Sí"| copiar
    girar --> copiar
    copiar --> notas
    notas --> imprimir
    imprimir --> fin
    imprimir -->|"Todas las semanas, vuelve al 1"| teclear
```

**Decisiones y ciclos**

Solo la primera fila es una decisión dicha por el Project Manager. Las demás son reglas que se ven en pantalla o que trae el blueprint; quedan aquí para no perderlas y se confirman con él.

| # | Punto | Condición | Qué pasa | Fuente | Etiqueta |
|---|---|---|---|---|---|
| 1 | ¿Habrá caja suficiente? (paso 4) | No habrá caja suficiente para responder a los gastos | Se trae plata de la «credit line» (paso 5) o se presiona a los clientes para que paguen; después se copia el resumen | [V 1:24:05] | Explícito. Contra qué se compara, el mínimo mensual o el cero, Por confirmar (PM-6.5) |
| 2 | ¿Habrá caja suficiente? (paso 4) | Sí habrá caja | Se pasa directo a copiar el resumen (paso 6) | Lienzo, versión 2 | Inferido: la salida «sí» no se dijo |
| 3 | Presionar a los clientes | Hace falta caja para los gastos | Aparece en la nota «3. Collection target» | [V 1:24:05]; [H 7] | Explícito. Si va siempre, Por confirmar |
| 4 | Semana real o proyectada | La semana ya pasó la fecha de corte de los datos | La semana dice «ACTUAL»; si no, «FORECAST». La cabecera trae «Actuals up to» y las fechas hasta donde llegan el banco y la tarjeta | [H 7]; contraste [LLC L466], [LLC L497] | Explícito (pantalla). La regla exacta en la v11, Por confirmar |
| 5 | Factura con el plazo vencido y sin respuesta del cliente | No hay fecha de pago | No cuenta hasta que alguien escriba una fecha y un importe en las celdas en blanco del bloque «DSO PASSED, NO CLIENT REPLY» | [V ≈1:28:00] (pantalla); contraste [LLC L561] | Explícito (pantalla) |
| 6 | Enero a marzo | Siempre | Dicho: promedio por categoría. En pantalla: cuatro filas de gasto repiten el valor de diciembre | [V 1:26:18]; [H 7]; contraste [LLC L598] | Discrepancia; tabla C del [modelo de reglas](2-modelo.md#3-modelo-de-reglas) (PM-6.2) |
| 7 | Ciclo semanal | Cada semana | Se vuelve al paso 1 y se arma un informe nuevo | [V 1:24:05], [V 1:22:36]; [R 01:01:00] | Explícito. El día, Por confirmar (G-6.1) |

## 4. Dónde duele

| Dolor | Qué pasa | Paso | Fuente | Etiqueta |
|---|---|---|---|---|
| D1 · Pestañas pegadas a mano | Las dos pestañas del banco se copian y pegan en el libro, porque el ERP todavía no las exporta a Excel ya categorizadas. Mientras no se pueda, el Project Manager sigue haciéndolo así | Antes | [S 14:48], [S 15:37]; sesión del 18 [01:16:01] | Explícito |
| D2 · Criterios a mano | Los criterios y la fecha de pago que proyecta para cada cliente se teclean en la pestaña | 1 | [V 1:26:18] | Explícito |
| D3 · Resumen copiado a otro libro | En cada actualización, el «summary» se copia y pega en otro libro antes de escribir las notas e imprimir | 6 | [V 1:22:36], [V 1:23:22] | Explícito |
| D4 · Lo automatizado solo lo tiene él | La mayor parte de lo automatizado está en la cuenta del Project Manager: si él no está, nadie más tiene acceso. Quiere que se pueda compartir y no sabe cómo. Lo dijo de todos los reportes, caja incluida | Antes (lógica) | [V 1:29:51], [V 1:30:08]; [S 52:21]–[S 52:38]; sesión del 16 [23:57] | Explícito |

**Salen de la versión 1 del modelo,** porque venían del blueprint o de una deducción: la foto que envejece entre semanas, la tarjeta que llega detrás del banco, las pocas facturas con fecha del cliente, la diferencia entre la v9 y la v11, y la falta de nombre, carpeta y día del informe. Las que siguen siendo dudas están en la [sección 11](#11-preguntas). — Explícito

## 5. Ficha SIPOC

| Proveedores | Entradas | Proceso | Salidas | Clientes |
|---|---|---|---|---|
| El libro v11, con `ChK - Bank Transactions` y `CC - Bank T` categorizadas y con `P&L Dashboard`; el Project Manager, con los criterios y las fechas de cobro | Lo real de las dos pestañas; el «forecast» y el «budget»; las «assumptions» y los criterios; la fecha de pago proyectada por cliente; el giro de la «credit line» | Pasos 1 a 8, con una decisión dicha: ¿habrá caja suficiente para responder a los gastos? | «El reporte de "cash flow"» impreso, en el informe: semanas de diciembre, «Total Dec», «2027 FORECAST» y «NOTES» | El Gerente, que ve solo el resumen del trabajo |

- **Disparador:** el pedido semanal del Gerente [R 01:01:00]. — Explícito
- **Frecuencia:** cada semana; el martes, según el pedido del Gerente [R 01:01:00], [V 1:24:05]. — Explícito; el día, Por confirmar
- **Responsable hoy:** el Project Manager: él hizo el reporte y hoy los entregables los hace a mano y los manda [V 1:22:36], [V 1:30:56]. — Explícito
- **Fuentes y salidas:** [V 1:22:36], [V 1:23:22], [V 1:24:05], [V 1:26:18]; [H 7].

## 6. Línea base

Nada está medido. Los tiempos de la sesión del 21 no son línea base, porque el Project Manager explicaba mientras trabajaba ([metodología](../../00-metodologia.md#línea-base)). Las métricas se miden en el entorno restringido ([P-03](../../01-contexto/preguntas-abiertas.md)) y aquí solo se anotan agregados, sin cifras de caja.

| Métrica | Qué se mide | De dónde saldría | Estado |
|---|---|---|---|
| Tiempo semanal total | Desde que empieza a actualizar hasta que manda el informe; las esperas, aparte | Observación silenciosa de un martes y autorregistro | Sin medir |
| Tiempo de pegar las pestañas | Copiar y pegar `ChK - Bank Transactions` y `CC - Bank T` en el libro v11 y comprobar que quedaron bien | Autorregistro | Sin medir; depende de P-38 |
| Tiempo de criterios | Teclear criterios, fechas de cobro y filas «(your amounts)» | Autorregistro | Sin medir; depende de PM-6.4 |
| Tiempo de informe | Copiar el «summary», escribir las notas e imprimir | Autorregistro | Sin medir |
| Frescura de los datos | Días entre las fechas «Bank data through» y «Card data through» y la fecha del informe | Cabecera de la pestaña e informes guardados | Sin medir |
| Entregas a tiempo | Semanas en que el informe llega el día pedido | Historial de envíos | Sin medir; depende de G-6.1 |
| Desvío de la proyección | Diferencia entre lo proyectado y lo real por semana, como porcentaje agregado | Informes de semanas sucesivas, en el entorno restringido | Sin medir |
| Retrabajo | Informes rehechos en la misma semana | Carpeta `1.4.11 Financial and Expenses Reports` | Sin medir; depende de PM-6.6 |

## 7. Qué está resuelto y qué no

| Parte | Estado hoy | Fuente | Etiqueta |
|---|---|---|---|
| Categorizar las transacciones | Lo hace su asistente y él revisa (T4) | [S 09:49]–[S 13:43]; [V 1:24:05] | Explícito |
| Pegar las dos pestañas en el libro v11 | A mano | Sesión del 18 [01:16:01] | Explícito |
| Fórmulas de la pestaña | Formuladas por su asistente con la lógica del Project Manager | [V 1:26:18] | Explícito |
| Criterios y fechas de cobro | A mano | [V 1:26:18] | Explícito |
| Recalcular lo real frente a lo proyectado | Con fórmulas, enseguida | [V 1:26:18] | Explícito |
| Enero a marzo | Con fórmulas; la regla no coincide con lo dicho | [V 1:26:18]; [H 7] | Por confirmar (PM-6.2) |
| Decidir el giro de la línea o la presión a los clientes | Una persona; quién, no se dijo | [V 1:24:05] | Por confirmar (G-6.3) |
| Copiar el resumen al informe | A mano | [V 1:23:22] | Explícito |
| Escribir las notas | A mano, a partir de su análisis | [V 1:23:22] | Explícito; quién redacta, Por confirmar |
| Imprimir y mandar | A mano | [V 1:23:22], [V 1:30:56] | Explícito; el canal, Por confirmar |
| La lógica por escrito para otra persona | No existe; vive en su asistente | [V 1:26:18], [V 1:30:08]; [R 01:01:00] | Explícito (PM-6.3) |

**Lo que se quiere a futuro**, dicho por cada quien:

- **El Project Manager:** poder exportar del ERP las transacciones ya categorizadas, para dejar de pegarlas [S 14:48], [S 15:37]; que su automatización se pueda compartir [V 1:30:08]; que la semana siguiente estos entregables no se hagan a mano [V 1:30:56]. — Explícito
- **El Gerente:** tener la información con un clic; por ahora, desde las hojas de cálculo, porque no está en el ERP [R 01:01:00]. — Explícito
- **El Líder técnico:** que la lectura de los datos no dependa de la fuente, hojas hoy y ERP mañana (sesión del 16 [27:15]). — Explícito

**Lectura.** El cálculo ya está resuelto con fórmulas. Lo manual es lo que entra (las pestañas pegadas y los criterios) y lo que sale (el resumen copiado y las notas). Los criterios y las notas son el juicio del Project Manager. «Automatizar una parte» o «no automatizar» son resultados posibles; se decide en la fase 3. — Inferido

## 8. Lo que necesitamos para la proyección, según las reuniones

«De quién» es quien tiene que darlo o confirmarlo. Los códigos son los de la [sección 9](#9-lo-que-se-necesita-de-cada-rol).

| Necesidad | De quién | Reunión y minuto | Etiqueta |
|---|---|---|---|
| El horizonte: hasta marzo de 2027, con el año confirmado | Gerente | Arranque [R 54:50]; sesión del 21 [V 1:22:36]; [H 7] | Explícito; el año, Por confirmar (G-6.1) |
| La cadencia y el destinatario: cada semana, el martes, para el Gerente | Gerente | Arranque [R 01:01:00]; sesión del 21 [V 1:24:05] | Explícito; el día, Por confirmar (G-6.1) |
| La lógica de la proyección, por escrito, para que otra persona la corra | Project Manager | Arranque [R 01:01:00]; observación [S 03:29]; sesión del 21 [V 1:26:18], [V 1:30:08] | Explícito (PM-6.3) |
| El «budget» por categoría de `P&L Dashboard` | Project Manager, con el Gerente | Sesión del 21 [V 1:22:36], [V 1:26:18] | Explícito |
| El plan de negocio anual y si alimenta el «budget» | Gerente y Project Manager | Arranque [R 01:01:00] | Por confirmar (PM-6.7) |
| La regla de «2027 FORECAST», confirmada frente a la captura 7.2 | Project Manager | Sesión del 21 [V 1:26:18]; [H 7] | Por confirmar (PM-6.2) |
| El mínimo de caja mensual, en dólares, y dónde se compara | Project Manager | Sesión del 21 [V 1:26:18] (Notta) | Por confirmar (PM-6.5) |
| Lo real sin copia a mano: exportar las dos pestañas ya categorizadas | Tecnología | Observación [S 14:48]–[S 15:37]; sesión del 18 [01:15:46]–[01:16:01]; sesión del 21 [V 1:24:05] | Explícito (TI-6.1) |
| Los criterios y las fechas de cobro que se teclean | Project Manager | Sesión del 21 [V 1:26:18] | Explícito; cuáles, Por confirmar (PM-6.4) |
| La conexión del libro con la base de datos de finanzas, hoy manual | Project Manager y Tecnología | Sesión del 18 [01:16:09], [01:16:21] | Explícito lo dicho; que alimente la caja, Inferido (TI-6.2) |
| Una salida inmediata, por ahora desde las hojas de cálculo | Gerente | Arranque [R 01:01:00] | Explícito (G-6.2) |
| Lectura de datos independiente de la fuente: hojas hoy, ERP mañana | Tecnología y Project Manager | Sesión del 16 [27:15], [23:57] | Explícito (TI-6.2) |

**Notas:**
- El martes y el horizonte los pidió el Gerente; el 21 el Project Manager confirmó la semana, no el día. — Explícito
- Las otras reuniones no nombran la línea de crédito, el «budget» ni el presupuesto. Lo más cercano es el plan de negocio, en el arranque, y la previsión de caja, en la observación [S 15:06]. — Explícito
- Que el registro de pagos de la sesión del 18 alimente la pestaña de caja es una deducción; por eso la base de datos de finanzas queda en esta tabla y en las preguntas, no en el paso a paso. — Inferido

## 9. Lo que se necesita de cada rol

Los códigos salen del modelo del proceso (versión 2) y son los de los [pedidos del modelo de cada proceso](../../02-entendimiento/requisitos-por-reporte.md#pedidos-del-modelo-de-cada-proceso-2026-12-22), en su [apartado del proceso 6](../../02-entendimiento/requisitos-por-reporte.md#6-análisis-de-caja-semanal-2026-12-23).

| Código | De quién | Qué se necesita | Para qué | Relacionada |
|---|---|---|---|---|
| PM-6.1 | Project Manager | Validar este modelo, recorriendo semanas reales | Cerrar la fase 1 | [sección 11](#11-preguntas) |
| PM-6.2 | Project Manager | La regla de enero a marzo, frente a la captura 7.2 y al blueprint [LLC L598] | Escribir la tabla C del [modelo de reglas](2-modelo.md#3-modelo-de-reglas) | [P-15](../../01-contexto/preguntas-abiertas.md) |
| PM-6.3 | Project Manager | Las lógicas del «cash flow» que puso en su asistente, por escrito | Que otra persona la pueda correr; auditar en lugar de rehacer | [P-10](../../01-contexto/preguntas-abiertas.md); D4 |
| PM-6.4 | Project Manager | Qué celdas teclea cada semana: los criterios, las fechas de cobro y las filas «(your amounts)» | Separar los supuestos fijos de los semanales | D2; [P-38](../../01-contexto/preguntas-abiertas.md) |
| PM-6.5 | Project Manager | El mínimo de caja mensual vigente, en dólares, y dónde lo compara | Escribir la regla de la decisión | Tabla D del [modelo de reglas](2-modelo.md#3-modelo-de-reglas) |
| PM-6.6 | Project Manager | Cómo guarda cada actualización del informe, si es un libro o una hoja, y qué bloque es el «summary» | Tener la salida como modelo | D3 |
| PM-6.7 | Project Manager | El plan de negocio anual y si alimenta el «budget» de `P&L Dashboard` | Saber de dónde sale lo proyectado | T3 |
| TI-6.1 | Tecnología | Que el módulo de Expenses del ERP exporte a Excel `ChK - Bank Transactions` y `CC - Bank T` ya categorizadas | Quitar la copia a mano | D1 |
| TI-6.2 | Tecnología | Conectar el libro con la base de datos de finanzas, hoy a mano, con una lectura de datos independiente de la fuente | Que los cobros no dependan de una copia | — |
| G-6.1 | Gerente | Confirmar cada semana, el martes, y hasta marzo de 2027 | Fijar frecuencia y horizonte | [P-15](../../01-contexto/preguntas-abiertas.md) |
| G-6.2 | Gerente | Qué espera de «con un clic» | Fijar la salida | — |
| G-6.3 | Gerente | Quién decide el giro de la «credit line» y la presión a los clientes | Fijar quién aprueba | Tabla D del [modelo de reglas](2-modelo.md#3-modelo-de-reglas) |

## 10. Diferencias con lo que ya decía el repositorio

No se borra lo anterior: queda aquí, con su fuente, hasta que el Project Manager o el responsable de cada punto lo resuelva.

| Tema | Lo que decía el repositorio | Lo que muestran las fuentes | Fuente | Cómo queda |
|---|---|---|---|---|
| Qué hay hecho | «Ya hay: nada» ([requisitos, sección 6](../../02-entendimiento/requisitos-por-reporte.md#6-análisis-de-caja-semanal)) | La tarea existe en el blueprint, cerrada desde el 2026-11-02, y la pestaña está terminada y formulada. El 21 se vio la v11 en uso, con un informe aparte | [LLC L411], [LLC L632]–[LLC L634]; [V 1:22:36]; [H 7] | Corregido: hay pestaña e informe; lo que falta es el archivo, la lógica por escrito y la regla de enero a marzo. Los requisitos ya lo anotan (2026-12-23) |
| Frecuencia | «Semanal (martes)», en el resumen del [inventario de tareas](../../02-entendimiento/inventario-de-tareas.md); allí, «los martes» como Explícito | El martes lo dijo el Gerente una sola vez, en el arranque. El 21 se dijo «todas las semanas», sin día, y ninguna otra reunión lo repite ni lo contradice | [R 01:01:00]; [V 1:24:05] | Se conserva como pedido del Gerente. Por confirmar (G-6.1) |
| Origen del pedido | El Gerente lo pidió aparte [16:59] ([requisitos](../../02-entendimiento/requisitos-por-reporte.md), [inventario](../../02-entendimiento/inventario-de-tareas.md), [nota de la sesión](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md)) | El pedido está en la reunión de arranque; a las 16:59 el Project Manager recuerda ese pedido anterior | [R 01:01:00], [R 54:50]; [V 1:19:26] | Corregido; los requisitos ya lo anotan (2026-12-23), el inventario y la nota de la sesión todavía no. Que no esté en el correo de las cinco preguntas sigue siendo cierto |
| [P-10](../../01-contexto/preguntas-abiertas.md) | Respondida en parte: el blueprint describe la pestaña; falta ver la rutina semanal | La rutina se vio el 21. La lógica la fijó el Project Manager y vive en su asistente; no está escrita para otra persona | [V 1:22:36]–[V 1:26:18]; [V 1:30:08] | Un paso más; sigue abierta por la lógica escrita y la regla de enero a marzo (PM-6.3, PM-6.2) |
| [P-15](../../01-contexto/preguntas-abiertas.md) | ¿De qué año es «hasta marzo»? | El 21 se dijo «del próximo año» y el informe rotula «2027 FORECAST». En el arranque se transcribió un año que no cuadra con la fecha de la reunión | [V 1:22:36]; [H 7]; [R 54:50] | Respondida en parte: marzo de 2027. Falta que el Gerente lo confirme (G-6.1) |
| Tecnología | Sin pedido a Tecnología en la [sección 6 de requisitos](../../02-entendimiento/requisitos-por-reporte.md#6-análisis-de-caja-semanal); cruce «Bajo» en el inventario | Tecnología entra por el módulo de Expenses y por la base de datos de finanzas | [S 14:48]–[S 15:37]; sesión del 18 [01:16:09]; [V 1:24:05] | Discrepancia. TI-6.1 y TI-6.2 ya están en los pedidos de los requisitos (2026-12-23); la tabla de su sección 6 y el cruce del inventario siguen sin ellos |
| Orden de los primeros pasos | La nota de la sesión pone primero el cálculo y después los criterios (tramo [R6]) | Los criterios se teclean y la pestaña recalcula enseguida | [V 1:26:18] | Corregido en el lienzo, versión 2. Inferido de esa frase |
| Enero a marzo | La nota de la sesión dice que para el año siguiente usa el promedio de gasto por categoría (tramo [R6]) | Es lo que dijo. En la captura 7.2, cuatro filas de gasto repiten el valor de diciembre, como la regla del blueprint | [V 1:26:18]; [H 7]; [LLC L598] | Discrepancia. Por confirmar (PM-6.2) |
| Qué se entrega | La pestaña impresa en PDF, sobre el libro maestro v9 ([mapa de procesos](../../02-entendimiento/mapa-de-procesos.md), PR-04) | Un informe aparte con el resumen pegado y tres notas, sobre el libro v11 | [V 1:23:22]; [H 7]; [LLC L573], [LLC L584] | Corregido. El blueprint quedó atrás |
| Cuándo se usa la línea | Si una semana cerraría en negativo (la [nota del proceso 6](../../procesos/6-caja-semanal.md), antes de su revisión del 2026-12-23) | El umbral que dijo el Project Manager es un mínimo de caja mensual en dólares. La regla del negativo es del blueprint, donde el mínimo es solo un aviso | [V 1:24:05], [V 1:26:18]; [LLC L548] | Por confirmar (PM-6.5) |
| Quién lo lee | Un director financiero que lee el PDF ([mapa de procesos](../../02-entendimiento/mapa-de-procesos.md), PR-04) | El Gerente recibe el resumen | [V 1:26:18]; [LLC L520] | Que sean la misma persona: Inferido |

**Diferencias dentro de las fuentes.** Las resolvió la verificación de la lectura guiada (versión 2):

| Tema | Una fuente dice | Lo que se sostiene | Fuente |
|---|---|---|---|
| Cómo llama al reporte | La nota de la hoja 7 lo presenta como un énfasis especial | El Project Manager lo presenta como otro reporte que el Gerente pidió y que tiene que mandar | [H 7]; [V 1:19:26] |
| Cada cuánto se ve la caja | La nota de las hojas 7 y 8 dice que se ve cada mes | «Semana a semana» | [H 7], [H 8]; [V 1:24:05] |
| Para qué presionar a los clientes | La nota de la hoja 8 habla de sostener el flujo de la caja | Para poder responder a los gastos | [H 8]; [V 1:24:05] |
| De dónde salen los cálculos | La nota de la hoja 8 dice «la mayoría» y nombra las pestañas a su manera | Dijo «todo», señalando la pantalla; los nombres exactos son `ChK - Bank Transactions` y `CC - Bank T` | [H 7], [H 8]; [V 1:24:05] |
| `P&L Dashboard` | La nota de la hoja 8 junta en una sola cosa el estado de resultados y el tablero | Son dos pestañas distintas, `P&L` y `P&L Dashboard` | [H 7], [H 8]; [V 1:24:05] |
| Qué dice del módulo de Expenses | El resumen automático dice que el módulo del ERP es la prioridad | Dijo «primordial», y en ese tramo no dice «ERP» | [H 8]–[H 10]; [V 1:24:05] |
| La nota actual del resumen automático | La presenta como algo dicho | Es el texto de las NOTES que estaba en pantalla | [H 9]; [H 7] |
| Quién dijo «Cash Analysis» | La transcripción por minutos se lo atribuye a Natalia | Lo dijo primero el Project Manager; ella lo repite | [V 1:19:26], [V 1:22:28] |
| «Armo el P&L» | Una transcripción oye otra palabra | Es «P&L» | [V 1:24:05] |
| Qué le muestra al Gerente | La transcripción por minutos lo deja sin sentido | Vale la transcripción con hora del reloj: le muestra el resumen del trabajo | [V 1:26:18] |
| Cuentas por cobrar | Una transcripción oye «recibos» | Dijo «receivables»: habla de cuentas por cobrar | [V 1:26:18] |
| Promedios | El resumen de Notta habla de promedios históricos y de un rango de gasto mensual | Dijo «de todos los meses anteriores» y «en todo el año», y un solo promedio de gasto; las dos cifras eran del mínimo de caja | [V 1:26:18] (Notta) |
| Año del horizonte | La transcripción del arranque pone un año que no cuadra con la fecha de la reunión | El 21 se dijo «del próximo año» y el informe rotula 2027 | [R 54:50]; [V 1:22:36]; [H 7] |

**El blueprint frente a lo dicho o mostrado.** Se registra como contraste, no como fuente del paso a paso:

| Tema | El blueprint dice | Lo dicho o mostrado | Fuente | Etiqueta |
|---|---|---|---|---|
| Libro vigente | La v9 | En toda la sesión se usó la v11 | [LLC L32], [LLC L411]; [V ≈46:00] (pantalla); [H 7] | Explícito |
| Entregable | La propia pestaña, impresa con títulos de impresión | Un informe aparte, con el resumen pegado y las notas | [LLC L573], [LLC L584]; [V 1:23:22] | Explícito los dos |
| Enero a marzo | El ritmo de diciembre por línea | Dicho: promedio por categoría; la captura coincide con el blueprint | [LLC L598]; [V 1:26:18]; [H 7] | Discrepancia (PM-6.2) |
| Línea de crédito | Se sugiere un giro solo si la semana cerraría en negativo | No lo dijo; dijo un mínimo mensual | [LLC L548], [LLC L623]; [V 1:26:18] | Por confirmar |
| Cadencia | Revisión semanal, por confirmar con el Project Manager | Semanal; el martes lo pidió el Gerente | [LLC L433]; [V 1:24:05]; [R 01:01:00] | Explícito |
| Lector | El director financiero | El Gerente | [LLC L520], [LLC L618]; [V 1:26:18] | Inferido que sean la misma persona |
| Nombre del archivo | Lleva la errata «Finacial» | El archivo en pantalla también; la descripción automática la corrige | [LLC L32]; [H 7] | Explícito |

## 11. Preguntas

**Al Project Manager**

| Pregunta | Para qué | Relacionada |
|---|---|---|
| **La regla de enero a marzo.** Dijiste que los meses del año siguiente salen del promedio por categoría de lo gastado en el año, y que al construir la hoja pediste el promedio por categoría de los meses anteriores [V 1:26:18]. Pero en la captura 7.2, en «2027 FORECAST», cuatro filas de gasto («Team: payroll, contractors, officers & consulting», «Inflight SAS & R&D Colombia», «Loans & bank» y «Other checking payments») repiten en JAN, FEB y MARCH el mismo valor de «Total Dec» [H 7]. ¿La v11 calcula el promedio o repite diciembre? ¿Cuál debe valer? | Escribir la tabla C del modelo de reglas | PM-6.2 |
| ¿Cuál es el mínimo de caja mensual vigente y en qué fila de la pestaña lo comparas? | La regla de la decisión | PM-6.5 |
| ¿«Lo único que le muestras» al Gerente es el «summary» que copias? ¿Qué bloque exacto es? ¿Pegas valores o fórmulas? | Definir la salida | PM-6.6 |
| ¿Cada actualización es un libro nuevo o una hoja nueva? ¿Se guarda en `1.4.11 Financial and Expenses Reports`? | Encontrar el historial | PM-6.6 |
| ¿Qué celdas tecleas cada semana y cuáles son supuestos fijos? | Separar lo semanal de lo fijo | PM-6.4 |
| ¿Quién redacta las NOTES? ¿La nota «3. Collection target» va siempre o solo cuando la caja no alcanza? | Saber qué parte es juicio tuyo | — |
| ¿«De aquí y de acá» son `ChK - Bank Transactions` y `CC - Bank T`? ¿«P&L» y «dashboard» son `P&L` y `P&L Dashboard`? | Confirmar los nombres | — |
| ¿«Lo parametrizaste» se refiere a la hoja o al informe? | Saber qué hizo el asistente | PM-6.3 |
| ¿De qué semana es el informe de la captura 7.2? Su «This week» va del 7 al 13 de diciembre y el libro de atrás está en el 21 | Saber si se entrega cada semana | — |
| ¿Hasta qué fecha llegan «Bank data through» y «Card data through» cuando actualizas? ¿Cada cuánto pegas las dos pestañas? | Medir la frescura | PM-6.4, [P-38](../../01-contexto/preguntas-abiertas.md) |
| ¿Quién carga el «QB Cash Report» y cada cuánto? | Saber de dónde salen los cobros reales | — |
| ¿El registro de pagos en la base de datos de finanzas (sesión del 18 [01:16:21]) alimenta los cobros de la pestaña? | Ubicar la base de datos en el proceso | TI-6.2 |
| ¿Sigue la regla del blueprint de girar la línea solo si la semana cerraría en negativo? | La regla de la línea | [LLC L623] |
| ¿Qué cambió en `Weekly Cash Analysis v3` desde la v9 que describe el blueprint? ¿Puedes compartir la radiografía de la pestaña al día? | Auditar en lugar de rehacer | PM-6.3 |
| ¿El reporte financiero mensual de cierre (sesión del 18 [19:51]) es otro entregable? | El alcance de T2 | — |
| ¿Puedes compartir los correos en que el Gerente pide la caja? Él lo propuso en el arranque | Ver el pedido real | [R 01:01:00] |
| ¿Me recorres de tres a cinco semanas reales, una de ellas con giro de la línea o con la meta de cobro? | Condición de validación de la fase 1 | PM-6.1 |

**Al Gerente**

| Pregunta | Para qué | Relacionada |
|---|---|---|
| ¿Lo sigue queriendo cada semana, el martes? | Fijar la frecuencia | G-6.1 |
| ¿El horizonte es marzo de 2027? | Cerrar P-15 | G-6.1 |
| ¿Quién decide el giro de la línea de crédito y la presión a los clientes? | Saber quién aprueba | G-6.3 |
| ¿Qué espera de tenerlo con un clic? | Fijar la salida | G-6.2 |
| ¿Le basta el resumen impreso? ¿Por qué medio lo recibe? | El canal | — |
| ¿Quién puede ver el informe? En el arranque pidió reserva con las cifras, aun dentro de la empresa [R 16:23] | El acceso | [P-03](../../01-contexto/preguntas-abiertas.md) |
| ¿El archivo se le descuadra al abrirlo en su Excel configurado en italiano? (sesión del 18 [35:15]) | El formato | — |

**Al Líder técnico**

| Pregunta | Para qué | Relacionada |
|---|---|---|
| ¿Qué hace «Finance DB Sync»? Solo se vio en pantalla [V ≈35:00] | Ubicar la base de datos de finanzas | TI-6.2 |
| ¿Cómo clasificará el ERP las entradas de la cuenta corriente que hoy toma como reembolsos? [R 56:36]–[R 57:26] | Que los cobros no se pierdan | — |

## 12. Trazabilidad

Cada ficha de la lectura guiada (F01 a F17) y dónde quedó. «Paso» remite a la tabla de la [sección 3](#3-el-proceso-de-hoy).

| Ficha | Tema | Paso o sección donde quedó |
|---|---|---|
| F01 | El pedido del Gerente: cada semana, el martes, hasta marzo | Inicio; secciones 1 y 10 (origen, frecuencia, P-15) |
| F02 | Categorizar cada transacción y pegar las dos pestañas | Antes (pestañas); D1; TI-6.1 |
| F03 | Proyectar el gasto en `P&L Dashboard` con el Gerente, desde mayo | Antes (`P&L Dashboard`); sección 2, punto 4 |
| F04 | Fijar la lógica y pedir al asistente que formule la pestaña | Antes (lógica); sección 2, puntos 5 y 6; D4 |
| F05 | Teclear los criterios y la fecha de pago por cliente | Paso 1; D2 |
| F06 | Recalcular lo real frente al «forecast» y el «budget» | Paso 2; decisiones 4 y 5 |
| F07 | Proyectar enero a marzo en «2027 FORECAST» | Paso 3; decisión 6; sección 11 (regla de enero a marzo) |
| F08 | Ver la caja semana a semana frente al mínimo mensual | Paso 4; sección 2, punto 9 |
| F09 | Decidir si habrá caja suficiente para los gastos | Decisión; decisiones 1 a 3 |
| F10 | Traer plata de la «credit line» | Paso 5; sección 10 (cuándo se usa la línea) |
| F11 | Copiar el «summary» y pegarlo en el informe | Paso 6; D3 |
| F12 | Escribir las NOTES a partir del análisis | Paso 7; sección 11 (quién redacta) |
| F13 | Imprimir el reporte y mandarlo al Gerente | Paso 8 |
| F14 | Recibir solo el resumen del trabajo | Fin; sección 10 (quién lo lee) |
| F15 | Actualizar todas las semanas y volver al paso 1 | Vuelve al 1; decisión 7 |
| F16 | Lo automatizado está en la cuenta del Project Manager | D4; sección 7 (a futuro) |
| F17 | Contraste con los resúmenes automáticos | Sección 10 (diferencias dentro de las fuentes) |

## 13. Registro de validación

| Fecha | Quién | Qué se validó | Observaciones |
|---|---|---|---|
| — | — | Pendiente; lo valida el Project Manager | — |
