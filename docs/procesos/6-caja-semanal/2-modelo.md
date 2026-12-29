---
tipo: modelo
estado: borrador
fecha: 2026-12-23
tarea: T2
vigencia: vigente
---

# T2 — Informe de flujo de caja (análisis de caja semanal): modelo

**Estado:** borrador, sin validar · **Creado:** 2026-12-23

Propuesta de los cuatro modelos del **proceso actual** para la fase 2 de la [metodología](../../00-metodologia.md). No es un diseño ni propone una solución. Se apoya en el [entendimiento](1-entendimiento.md), que el Project Manager todavía no ha validado: hasta entonces todo es provisional. Las fuentes, los nombres y las etiquetas se leen igual que allí. Los identificadores R-T2, S-T2 y C-T2 son de este documento.

**Cómo se usa el blueprint.** Las citas `[LLC Lnn]` describen la pestaña como quedó el 2026-11-02, en la v9 del libro. Sirven de contraste: cada regla que solo está en el blueprint se marca así y se confirma con el Project Manager, porque el 21 se usó la v11 y se vieron filas y un informe que el blueprint no tiene.

## 1. Modelo de proceso

El recorrido y su diagrama están en la [sección 3 del entendimiento](1-entendimiento.md#3-el-proceso-de-hoy). Aquí se separa quién hace cada etapa.

| Etapa | Qué se hace | Quién hoy | Con qué | Fuente |
|---|---|---|---|---|
| Preparar lo real | Categorizar cada transacción y pegar las dos pestañas completas en el libro v11 | Su asistente categoriza y el Project Manager revisa (T4); el Project Manager pega | `ChK - Bank Transactions` y `CC - Bank T` | [V 1:24:05]; sesión del 18 [01:15:46]–[01:16:01]; [S 15:28] |
| Preparar lo proyectado | El «budget» por categoría, mes a mes desde mayo | El Gerente y el Project Manager, una vez | `P&L Dashboard` | [V 1:26:18] |
| Fijar la lógica | La regla de la proyección y las fórmulas de la pestaña | El Project Manager fija la lógica; su asistente formula | `Weekly Cash Analysis v3` | [V 1:26:18] |
| Teclear los supuestos | Criterios, fechas de pago por cliente y decisiones | El Project Manager, cada semana | `Weekly Cash Analysis v3` | [V 1:26:18]; [H 7] |
| Calcular | Lo real frente a lo proyectado, semana a semana, y enero a marzo | Las fórmulas de la pestaña | `Weekly Cash Analysis v3` | [V 1:22:36], [V 1:26:18] |
| Decidir | Si habrá caja suficiente; si se trae plata de la «credit line» o se presiona a los clientes | El Project Manager; quién aprueba, Por confirmar (G-6.3) | `Weekly Cash Analysis v3` | [V 1:24:05] |
| Informar | Copiar el «summary» al informe y escribir las notas | El Project Manager | Informe `Inflight dec 26 - march 27 cashflow` | [V 1:22:36], [V 1:23:22] |
| Entregar | Imprimir y mandar al Gerente | El Project Manager | Informe impreso; el canal, Por confirmar | [V 1:23:22]; [R 01:01:00] |

**Disparador:** el pedido semanal del Gerente, el martes [R 01:01:00]. — Explícito. Si se arma también fuera de ese día, cada vez que hay que tener uno actualizado [V 1:22:36]: Por confirmar

**Esperas y excepciones**

- **Pedidos puntuales.** El Gerente puede pedir la proyección con plazo corto; en el arranque habló de entregarla en una hora [R 54:50]. — Explícito
- **Lo real depende de T4.** Si la categorización no está al día, la pestaña no tiene lo real de la semana [V 1:24:05]; sesión del 18 [01:16:01]. — Explícito
- **Los datos de tarjeta pueden llegar después que los del banco.** La cabecera muestra por separado hasta dónde llega cada uno [H 7]. El blueprint toma como corte el menor de los dos [LLC L497], [LLC L506]. — Explícito (pantalla); la regla, contraste
- **El archivo se cierra antes de que el asistente escriba.** Así lo pide el blueprint desde que Excel guardó encima y se perdió una pestaña [LLC L421], [LLC L615]. — Explícito en el blueprint; si aplica en la rutina semanal, Por confirmar
- **El informe de la captura 7.2 tiene como semana actual una anterior a la fecha del libro** [H 7]. — Explícito lo que se ve; si el informe no se rehace cada semana, Por confirmar

## 2. Modelo de datos

Solo nombres de archivos, pestañas, filas y columnas. Ningún valor.

### 2.1 Fuentes

| Fuente | Qué es | Dónde vive | Quién la escribe | Formato | Sensibilidad | Fuente |
|---|---|---|---|---|---|---|
| Libro v11: `Inflight Finacial Report & Forecast FY 2026 Final (v11).xlsx` | La versión del libro maestro que se usó el 21; el nombre lleva la errata «Finacial» | Carpeta `1.4.11 Financial and Expenses Reports` | El Project Manager; las fórmulas, su asistente | Excel con fórmulas | Alta: saldos, cobros y pagos | [H 7]; [V ≈1:21:00] (pantalla), [V ≈1:23:00] (pantalla) |
| Informe `Inflight dec 26 - march 27 cashflow` | El resumen pegado y las notas; se imprime | La misma carpeta: Por confirmar (PM-6.6) | El Project Manager | Excel; uno por actualización, libro u hoja | Alta | [V 1:22:36], [V 1:23:22]; [H 7] |
| «QB Cash Report» | El reporte de caja de QuickBooks; la cabecera dice hasta dónde cubre | Por confirmar | Por confirmar | Por confirmar | Alta | [H 7]; contraste [LLC L482], [LLC L497] |
| Base de datos de finanzas | Donde el Project Manager registra cada pago y lo asocia a una factura; el libro se conecta con ella a mano | Base en línea («Inflight Finance DB») | El Project Manager | Por confirmar | Alta | Sesión del 18 [01:16:09], [01:16:21]; [V ≈1:23:00] (pantalla) |
| Radiografía del libro maestro | La documentación de la pestaña, con sus fórmulas | Archivos del asistente del Project Manager | Su asistente | Markdown | Media | [LLC L34], [LLC L411], [LLC L633]. No se ha entregado |

**Cuándo cambia cada fuente y cómo se obtiene**

- **Las dos pestañas del banco:** cuando el Project Manager las copia del libro de categorización y las pega en el libro v11 (sesión del 18 [01:16:01]). — Explícito; cada cuánto, Por confirmar (PM-6.4, [P-38](../../01-contexto/preguntas-abiertas.md))
- **`P&L Dashboard`:** el «budget» se hizo mes a mes desde mayo; la misma pestaña va registrando lo real [V 1:26:18]. — Explícito; si se rehace, Por confirmar
- **`Weekly Cash Analysis v3`:** cada semana, cuando se teclean los criterios y se recalcula [V 1:24:05], [V 1:26:18]. — Explícito
- **Informe:** uno cada vez que hay que tener uno actualizado [V 1:22:36]. — Explícito
- **«QB Cash Report» y base de datos de finanzas:** Por confirmar.
- **Validaciones que ya existen:** las de la [sección 4](#4-modelo-de-control) (C-T2-01 a C-T2-07).

### 2.2 Libro v11

**Pestañas que se vieron en el tramo de caja:** `Weekly Cash Analysis v3`, `P&L`, `P&L Dashboard`, `ChK - Bank Transactions`, `CC - Bank T` y, al lado de la de caja, `Financial Reporting - LLC` [H 7]. `P&L` y `P&L Dashboard` son pestañas distintas [H 7]. — Explícito

**`Weekly Cash Analysis v3`, por filas y bloques** (captura 7.2 y pantallas del 21; los números de fila son los de la v11) — Explícito (pantalla)

| Filas o bloque | Qué hay | Fuente |
|---|---|---|
| Fila 3 | La fecha del día | [H 7] |
| Filas 4 a 9 | La cabecera de corte: hasta dónde llegan los datos del banco («Bank data through»), de la tarjeta («Card data through») y del «QB Cash Report»; «Actuals up to»; y el saldo inicial del banco al 1 de enero | [H 7] |
| Filas 11 a 15 | El encabezado de semanas: mes, semana (o «This week»), inicio, fin y estado | [H 7] |
| Filas del resumen | Los mismos rótulos que el informe (sección 2.3); entre ellas «Team Bonuses» (fila 54), «CASH AT THE END OF THE PERIOD» (fila 57) y «AR LEFT FOR THE NEXT PERIOD» (fila 58) | [H 7] |
| Filas 37, 38 y 41 | Una fila cortada sobre los cobros esperados de diciembre (lectura dudosa); un memo de los giros a Inflight SAS por promedio; la fila de cobros potenciales por plazo. Las filas 38 y 41 llevan celda amarilla | [H 7] |
| Filas 59 y 60 | Ocultas | [H 7] |
| Fila 61 en adelante | «MANUAL DECISIONS»: otros cobros, ventas nuevas aún sin factura, sus cobros y el importe que se pone para ellos (filas 62 a 65) | [H 7] |
| Bloque «Invoices behind the cash in» | Las facturas que respaldan los cobros, separadas en cobros seguros (fecha del cliente y cheques) y potenciales (fecha por plazo), con una fila «Difference (actual - expected)» | [V ≈1:28:00] (pantalla) |
| Bloque «DSO PASSED, NO CLIENT REPLY» | Facturas con el plazo vencido y sin respuesta; la mayoría marcadas «Not counted - type a date». Las columnas F y G, fecha e importe, quedan en blanco para escribirlas | [V ≈1:28:00] (pantalla) |
| Celdas amarillas | Marcan las decisiones manuales: cobros, distribuciones a socios, pagos de propiedades y la sección de la línea de crédito | [V ≈1:23:00] (pantalla) |
| Columnas | Por mes y por semana de octubre a diciembre de 2026, y la proyección de enero a marzo de 2027 | [V ≈46:00] (pantalla) |

**Contraste: secciones de la pestaña en el blueprint (v9).** 0, plan de caja; 1, cuentas por cobrar; 2, facturas (2A, supuestos manuales de cobro; 2B, facturas abiertas; 2C, por cliente); 3, la comisión de un socio; 4, flujo de caja, espejo del tablero; 5, control, oculta; 6, notas [LLC L413]–[LLC L417]. En la v11 las filas están corridas y hay filas nuevas («Team Bonuses», «AR LEFT FOR THE NEXT PERIOD», el bloque de plazo vencido) [H 7]. — Explícito los dos; la correspondencia, Inferido

**`P&L Dashboard`** [V ≈1:29:00] (pantalla) — Explícito (pantalla)

| Elemento | Qué hay |
|---|---|
| Contenido | Lo real y lo proyectado por mes y por línea, desde el año fiscal 2025 hasta diciembre de 2026 |
| Filas que se vieron | «Total Sales», «Total Direct Costs», «Gross Profit» y «Total Indirect Cost» |
| Columnas | La proyección mensual de enero a diciembre de 2026 y los totales «2H 2026» y «FY 2026» |

**`CC - Bank T` y `ChK - Bank Transactions`**

- En `CC - Bank T` se vieron la fecha, la descripción, el monto y las columnas «New category», «Sub-Cat» y «Vendor» [V ≈1:25:00] (pantalla). `ChK - Bank Transactions` no se mostró en el tramo de caja. — Explícito (pantalla)
- Las columnas completas de las dos pestañas están en el [modelo de T4](../tareas-de-apoyo/T4-categorizacion/2-modelo.md) y en el [modelo de T1](../3-inventario/2-modelo.md#22-libro-de-categorización). — Explícito
- **Contraste: cómo las lee la pestaña.** Suma el monto de `CC - Bank T` por fecha de transacción y el de `ChK - Bank Transactions` por fecha de registro, con el criterio de cada renglón de `P&L` sobre la cuenta o la subcuenta. El saldo real del banco sale de la columna de saldo de la cuenta corriente [LLC L448], [LLC L498]. — Explícito en el blueprint; que siga igual en la v11, Por confirmar

### 2.3 Informe `Inflight dec 26 - march 27 cashflow`

El nombre de su pestaña no se ve [H 7]. — Explícito

| Parte | Qué trae | Fuente |
|---|---|---|
| Encabezado | Mes, semana, inicio, fin y estado; el estado vale ACTUAL, FORECAST, TOTAL o NEXT YEAR | [H 7] |
| Columnas | Week 1 a Week 5 de diciembre, una de ellas «This week»; «Total Dec», rotulado «Actual + Fcst»; y «2027 FORECAST», con JAN, FEB y MARCH, del «Jan 1» al «Mar 31» | [H 7] |
| Filas de caja | «Cash at the start of the week (bank)»; tres de cobros: «+ 1. Secure collections…», «+ 2. Potential collections…» y «+ 3. Manual collections…» | [H 7] |
| Filas de pagos | «- Team: payroll, contractors, officers & consulting»; «- Inflight SAS & R&D Colombia (budget + your extra wires)»; una de otra entidad del grupo; «- Loans & bank…»; «- Other checking payments…» | [H 7] |
| Filas de decisión | Cinco con «(your amounts)»: distribuciones a socios, dos con nombres propios que no se transcriben, el pago de tarjeta y «+ Credit line draws». Además, «- Credit line payments: installments, payoffs & interest» y «- Team Bonuses» | [H 7] |
| Filas de cierre | «= TOTAL PAYMENTS of the period», que excluye los giros de la línea; «Net cash flow of the week»; «CASH AT THE END OF THE PERIOD», en banda azul y con formato de color; «AR LEFT FOR THE NEXT PERIOD - all open invoices (incl. on hold / to send)» | [H 7] |
| NOTES | «1. Cash position», «2. Accounts receivable», «3. Collection target» y una frase de cierre | [H 7] |

Las filas llevan los mismos rótulos que el bloque del libro v11 que se ve detrás [H 7]. Que ese bloque sea el «summary»: Inferido (S-T2-04).

### 2.4 Claves y nombres

- **La semana** une el libro y el informe: las mismas columnas de inicio, fin y estado [H 7]. — Explícito lo que se ve; que el pegado respete las columnas, Inferido
- **La categoría** une las pestañas del banco, `P&L` y el «budget» de `P&L Dashboard` [V 1:24:05], [V 1:26:18]; contraste [LLC L498]. — Explícito
- **La factura** une los cobros con la base de datos de finanzas (sesión del 18 [01:16:21]) y con el bloque «Invoices behind the cash in» [V ≈1:28:00] (pantalla). — Explícito lo que se ve; que sea la misma llave, Inferido
- **Mismo nombre, dato distinto:**
  - «budget» y «forecast»: el Project Manager los dijo juntos, en una sola frase, sin separarlos [V 1:22:36]. — Por confirmar si son lo mismo
  - «summary», «esta parte» y «el resumen del trabajo»: tres maneras de nombrar lo que ve el Gerente [V 1:23:22], [V 1:26:18]. — Por confirmar (PM-6.6)
  - «el tablero»: en el 21, `P&L Dashboard` (Inferido); en la observación del 9, el tablero que nace de las dos pestañas [S 15:06]. — Por confirmar

### 2.5 Huecos

- La radiografía de la pestaña al día con la v11 no se ha entregado [LLC L633]. — Explícito
- Las filas 37 y 59–60 no se pudieron leer o están ocultas [H 7]. — Explícito
- No se vio ningún informe de otra semana, ni la carpeta donde se guardan. — Explícito
- El «QB Cash Report» y la base de datos de finanzas no se mostraron por dentro en el tramo de caja. — Explícito
- No se vio la fila donde se compara el mínimo de caja (PM-6.5). — Explícito

## 3. Modelo de reglas

Cada tabla declara su política de resolución y su regla por defecto, como pide la [metodología](../../00-metodologia.md#tablas-de-decisión). Los ejemplos son sintéticos y no llevan importes.

### Tabla A — ¿La semana es real o proyectada?

**Política:** prioridad, de arriba abajo. **Regla por defecto:** semana sin estado → revisión del Project Manager.

| ID | Condición | Resultado | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T2-01 | La semana termina en la fecha «Actuals up to» o antes | ACTUAL: los importes salen de las dos pestañas del banco | [H 7]; [V 1:24:05]; [LLC L466], [LLC L497] | Explícito el rótulo y lo real; el corte exacto, contraste |
| R-T2-02 | La semana termina después | FORECAST: el gasto sale del «budget» de `P&L Dashboard` | [V 1:22:36], [V 1:26:18]; [LLC L486] | Explícito |
| R-T2-03 | «Actuals up to» | El menor entre el corte del banco y el de la tarjeta, con reemplazo manual | [LLC L497], [LLC L506] | Contraste; Por confirmar en la v11 |
| R-T2-04 | Cierre de un mes | La última semana del mes recoge la diferencia con el tablero | [LLC L499] | Contraste; Por confirmar en la v11 |

**Ejemplo:** una semana que terminó antes del corte del banco sale con sus importes reales (R-T2-01); la siguiente, con el «budget» repartido (R-T2-02).

**Solapes y huecos:** si el banco llega a una fecha y la tarjeta a otra anterior, la semana intermedia queda mitad real y mitad proyectada; el blueprint lo resuelve con el corte menor (R-T2-03), pero no se vio en la v11.

### Tabla B — ¿Qué cobros cuentan?

**Política:** recolectar: se suman los tres grupos. **Regla por defecto:** factura sin fecha → no cuenta.

| ID | Condición | Resultado | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T2-10 | Factura con fecha confirmada por el cliente, o cheque recibido | Cuenta en «+ 1. Secure collections» | [H 7]; [LLC L561] | Explícito (pantalla) |
| R-T2-11 | Factura con fecha por plazo | Cuenta en «+ 2. Potential collections» solo si el interruptor de arriba dice «Yes» | [H 7]; [LLC L561] | Explícito (pantalla) |
| R-T2-12 | Supuesto por factura o importe semanal que teclea el Project Manager | Cuenta en «+ 3. Manual collections» | [H 7]; [V 1:26:18] | Explícito |
| R-T2-13 | Plazo vencido y sin respuesta del cliente | No cuenta hasta que alguien escriba fecha e importe en el bloque «DSO PASSED, NO CLIENT REPLY» | [V ≈1:28:00] (pantalla) | Explícito (pantalla) |
| R-T2-14 | La fecha del cliente ya pasó | El cobro pasa a la semana siguiente | [LLC L561] | Contraste; Por confirmar en la v11 |
| R-T2-15 | Ventas proyectadas del tablero | En el blueprint, solo memo. En la v11 aparecen ventas nuevas sin factura dentro de «MANUAL DECISIONS» | [LLC L521]; [H 7] | Por confirmar si ya cuentan |

**Ejemplo:** una factura con fecha que dio el cliente cuenta en su semana (R-T2-10); una factura vencida sin respuesta no cuenta hasta que el Project Manager le escriba una fecha (R-T2-13).

**Solapes y huecos:** el blueprint advierte que un supuesto manual sobre una plata que ya es factura se cuenta dos veces [LLC L419]. No se vio cómo se evita en la v11.

### Tabla C — ¿Cómo se proyecta enero a marzo?

**Política:** Por confirmar: lo dicho y lo mostrado no coinciden. **Regla por defecto:** mientras no se confirme, decide el Project Manager (PM-6.2).

| ID | Regla | Fuente | Etiqueta |
|---|---|---|---|
| R-T2-20 | Dicho al construir la hoja: el promedio por categoría de los meses anteriores | [V 1:26:18] | Explícito |
| R-T2-21 | Dicho para el año siguiente: el promedio por categoría de lo gastado en el año | [V 1:26:18] | Explícito |
| R-T2-22 | Mostrado: cuatro filas de gasto («Team…», «Inflight SAS & R&D Colombia…», «Loans & bank…» y «Other checking payments…») repiten en JAN, FEB y MARCH el valor de «Total Dec». La fila de otra entidad del grupo repite un valor distinto del de diciembre | [H 7] | Explícito (pantalla) |
| R-T2-23 | Blueprint: el ritmo de diciembre por línea, sin los giros extra a Inflight SAS; arranca con la caja de fin de año y suma los cobros fechados de enero a marzo | [LLC L598] | Contraste |

**Ejemplo:** si una categoría gastó distinto cada mes del año, su promedio no da el valor de diciembre. Que cuatro filas a la vez repitan exactamente diciembre se explica con R-T2-23, no con R-T2-21. — Inferido

**Solapes y huecos:** R-T2-20 y R-T2-21 no dicen lo mismo («los meses anteriores» frente a «el año»). La vista es semanal hasta diciembre y mensual de enero a marzo: se ve, no se dijo [H 7].

### Tabla D — ¿Hay caja suficiente y qué se hace si no?

**Política:** Por confirmar: no se dijo quién decide (G-6.3). **Regla por defecto:** la decisión la toma una persona; la pestaña solo calcula.

| ID | Condición | Resultado | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T2-30 | No habrá caja suficiente para responder a los gastos | Se trae plata de la «credit line» o se presiona a los clientes para que paguen | [V 1:24:05] | Explícito |
| R-T2-31 | La caja del mes queda por debajo del mínimo mensual, en dólares, que debe quedar en la cuenta | Es lo que el Project Manager llama no tener caja suficiente | [V 1:26:18] (Notta) | Explícito el mínimo; que sea el disparador de R-T2-30, Inferido (PM-6.5) |
| R-T2-32 | Se trae plata de la línea | El giro se escribe en «+ Credit line draws (your amounts)» y no entra en «= TOTAL PAYMENTS» | [H 7]; [V ≈1:25:00] (pantalla) | Explícito (pantalla) |
| R-T2-33 | Hay que presionar a los clientes | Aparece en la nota «3. Collection target» | [V 1:24:05]; [H 7] | Explícito; si va siempre, Por confirmar |
| R-T2-34 | Blueprint: la semana cerraría en negativo | Se sugiere un giro por lo justo para volver a cero, hasta el límite de la línea; el mínimo es solo un aviso | [LLC L548], [LLC L623] | Contraste; Por confirmar |
| R-T2-35 | Blueprint: hay caja por encima del mínimo | Se sugiere pagar la línea solo con lo que sobra; intereses diarios y cuotas que se recalculan con cada giro | [LLC L548], [LLC L568] | Contraste |

**Ejemplo:** una semana proyectada queda por debajo del mínimo mensual; el Project Manager escribe un giro en la fila de la línea (R-T2-32) y la nota 3 dice cuánto hay que cobrar (R-T2-33).

**Solapes y huecos:** R-T2-31 (mínimo dicho) y R-T2-34 (cero del blueprint) disparan en puntos distintos. Quién aprueba el giro y quién llama a los clientes no se dijo.

### Tabla E — ¿Qué se teclea?

**Política:** inventario de entradas manuales. **Regla por defecto:** en el blueprint, lo que queda en blanco cuenta como cero [LLC L414], [LLC L567]; en la v11, Por confirmar.

| Entrada | Dónde | Cada cuánto | Fuente | Etiqueta |
|---|---|---|---|---|
| Los criterios, lo que supone que puede pasar | `Weekly Cash Analysis v3` | Cada semana | [V 1:26:18] | Explícito; qué celdas, Por confirmar (PM-6.4) |
| La fecha en que proyecta el pago de cada cliente | `Weekly Cash Analysis v3` | Cada semana | [V 1:26:18] | Explícito |
| Las decisiones de las celdas amarillas: cobros, distribuciones, propiedades y la línea | `Weekly Cash Analysis v3` | Por confirmar | [V ≈1:23:00] (pantalla) | Explícito (pantalla) |
| «MANUAL DECISIONS» | `Weekly Cash Analysis v3`, filas 61 a 65 | Por confirmar | [H 7] | Explícito (pantalla) |
| Las cinco filas «(your amounts)» | `Weekly Cash Analysis v3`, reflejadas en el informe | Por confirmar | [H 7] | Explícito (pantalla) |
| Fecha e importe de las facturas con plazo vencido | Bloque «DSO PASSED, NO CLIENT REPLY» | Cuando el cliente responde | [V ≈1:28:00] (pantalla) | Explícito (pantalla); cuándo, Inferido |
| La caja mínima, el límite y la tasa de la línea, los meses para pagar cada giro y el interruptor de los cobros potenciales | Datos de entrada de la pestaña | Por confirmar | [LLC L414], [LLC L566] | Contraste |
| Reemplazo manual de las fechas de corte | Cabecera | Cuando hace falta | [LLC L497] | Contraste |
| Las NOTES | Informe | Cada informe | [V 1:23:22] | Explícito |

### Fichas por línea del informe

La [metodología](../../00-metodologia.md#cálculos) pide una ficha por línea de cálculo. Esta es la versión de la fase 1: de dónde sale cada fila, sin importes. **Entidad y moneda:** Inflight LLC, en dólares (Inferido: el blueprint es de la LLC y el mínimo se dijo en dólares; S-T2-08). **Responsable:** el Project Manager. **Umbral de importancia:** Por confirmar.

| Línea | De qué depende | Lo real | Lo proyectado | Fuente | Etiqueta |
|---|---|---|---|---|---|
| Cash at the start of the week (bank) | El cierre de la semana anterior | El saldo de la cuenta corriente | La caja de cierre de la semana anterior | [H 7]; [LLC L448] | Explícito el rótulo; el cálculo, contraste |
| Tres filas de cobros | Fechas del cliente, plazos y supuestos | «QB Cash Report» | Tabla B | [H 7]; [LLC L482] | Explícito (pantalla) |
| Team: payroll, contractors, officers & consulting | El calendario de pagos al equipo | Las dos pestañas | «Budget» repartido por las fechas de pago | [H 7]; [V 1:26:18]; [LLC L451], [LLC L508] | Explícito el rótulo; el reparto, contraste |
| Inflight SAS & R&D Colombia | El «budget» más los giros extra que se teclean | Las dos pestañas | «Budget» y giros tecleados | [H 7]; [LLC L508] | Explícito (pantalla) |
| Fila de otra entidad del grupo | Fecha fija de pago | Las dos pestañas | «Budget» | [H 7]; [LLC L486] | Contraste |
| Loans & bank y Other checking payments | Fechas fijas de pago | Las dos pestañas | «Budget» | [H 7]; [LLC L486] | Contraste |
| Cinco filas «(your amounts)» | Las decisiones del Project Manager | Lo que teclea | Lo que teclea | [H 7] | Explícito (pantalla) |
| Credit line payments | Los giros anteriores | — | Cuotas e intereses | [H 7]; [LLC L568] | Contraste |
| Team Bonuses | Por confirmar | Por confirmar | Por confirmar | [H 7] | Fila nueva de la v11 |
| TOTAL PAYMENTS | Suma de las filas de pago, sin los giros de la línea | — | — | [H 7] | Explícito (rótulo) |
| Net cash flow of the week | Cobros menos pagos | — | — | [H 7] | Inferido del rótulo |
| CASH AT THE END OF THE PERIOD | Caja inicial más el flujo neto | — | — | [H 7] | Inferido del rótulo; es la identidad que pide la metodología |
| AR LEFT FOR THE NEXT PERIOD | Todas las facturas abiertas, incluidas las retenidas y las que faltan por enviar | — | — | [H 7] | Explícito (rótulo) |

## 4. Modelo de control

**Autonomía hoy, por etapa**

| Etapa | Qué pasa hoy | Quién aprueba |
|---|---|---|
| Obtener | Su asistente categoriza; el Project Manager revisa y pega las dos pestañas en el libro v11 | El Project Manager [V 1:24:05]; sesión del 18 [01:16:01] |
| Analizar | La pestaña recalcula con fórmulas lo real, lo proyectado y enero a marzo | Nadie aprueba el cálculo; lo lee el Project Manager [V 1:26:18] |
| Decidir | El Project Manager teclea los supuestos y decide si hace falta la línea o presionar a los clientes | Por confirmar (G-6.3) |
| Ejecutar | El Project Manager copia el resumen, escribe las notas, imprime y manda | El Project Manager [V 1:23:22] |

**Controles que existen hoy**

| ID | Control | Fuente | Etiqueta |
|---|---|---|---|
| C-T2-01 | La cabecera muestra hasta dónde llegan los datos del banco, de la tarjeta y del «QB Cash Report», y cada semana dice si es ACTUAL o FORECAST | [H 7] | Explícito (pantalla) |
| C-T2-02 | Una fila compara los cobros reales con los esperados | [V ≈1:28:00] (pantalla) | Explícito (pantalla). Para los gastos no se vio una fila así |
| C-T2-03 | Lo que no tiene fecha no cuenta como cobro y queda marcado para que alguien escriba la fecha | [V ≈1:28:00] (pantalla) | Explícito (pantalla) |
| C-T2-04 | Dos filas ocultas debajo de la caja de cierre | [H 7] | Explícito que existen. Que sean el cuadre con el banco del blueprint [LLC L587]: Inferido |
| C-T2-05 | Validador del libro y recálculo en una copia aparte: semanas cerradas iguales al banco y controles en cero | [LLC L421], [LLC L474], [LLC L500], [LLC L528], [LLC L599] | Explícito en el blueprint. Si se corre cada semana: Por confirmar |
| C-T2-06 | El formato de color marca la caja de cierre | [H 7]; contraste [LLC L535] | Explícito (pantalla); qué umbral pinta cada color en la v11, Por confirmar |
| C-T2-07 | El Project Manager lee la caja y escribe las notas antes de imprimir | [V 1:23:22] | Explícito |

**Qué no se hace solo hoy:** pegar las pestañas, teclear los supuestos, decidir el giro o la presión a los clientes, escribir las notas e imprimir. Lo hace el Project Manager [V 1:23:22], [V 1:26:18]; sesión del 18 [01:16:01]. — Explícito

**Evidencia que queda:** un informe por actualización, en un libro o una hoja (PM-6.6) [V 1:22:36]; el libro v11, con su número de versión en el nombre [H 7]; el registro de cambios del blueprint hasta el 2026-11-02 [LLC L634]. — Explícito

**Riesgos que ya se ven**

- La lógica y lo automatizado están en la cuenta del Project Manager; si él no está, nadie más lo corre [V 1:29:51]; [S 52:21]–[S 52:38]. — Explícito (D4)
- La copia a mano de las dos pestañas es el punto más frágil de la cadena ([mapa de procesos](../../02-entendimiento/mapa-de-procesos.md), sección 4; [P-38](../../01-contexto/preguntas-abiertas.md)). — Explícito
- La regla de enero a marzo que dijo el Project Manager no es la que se ve en pantalla (tabla C). — Explícito
- La documentación escrita describe la v9 y no el informe ni las filas nuevas de la v11 [LLC L411], [LLC L634]; [H 7]. — Explícito
- Las fórmulas buscan textos exactos; el blueprint registra un rótulo de cuenta con un espacio especial que puede dejar gasto fuera si el archivo se toca con otra herramienta [LLC L500]. — Explícito en el blueprint
- Las cifras son reservadas aun dentro de la empresa: quién ve el informe no está definido [R 16:23]. — Explícito
- El Gerente abre los archivos en un Excel configurado en italiano, y el formato puede cambiar (sesión del 18 [35:15]). — Explícito; si afecta a este informe, Por confirmar

## 5. Supuestos

| ID | Supuesto | Cómo se confirma |
|---|---|---|
| S-T2-01 | «El tablero» del 21 es la pestaña `P&L Dashboard` | PM-6.1 |
| S-T2-02 | «De aquí y de acá» son `ChK - Bank Transactions` y `CC - Bank T` | PM-6.1 |
| S-T2-03 | Los criterios que teclea son las celdas amarillas, «MANUAL DECISIONS» y las filas «(your amounts)» | PM-6.4 |
| S-T2-04 | El «summary» es el bloque del libro v11 con los mismos rótulos que el informe | PM-6.6 |
| S-T2-05 | «Esta parte» que ve el Gerente es el «summary» | PM-6.6 |
| S-T2-06 | El director financiero del blueprint es el Gerente | G-6.3 |
| S-T2-07 | Las secciones y reglas del blueprint siguen en la v11, salvo lo que se ve cambiado | PM-6.3: la radiografía al día |
| S-T2-08 | El informe cubre Inflight LLC y va en dólares | PM-6.1 |
| S-T2-09 | Quien pidió el reporte, según el Project Manager el 21, es el Gerente | G-6.1 |
| S-T2-10 | El mínimo de caja mensual es el umbral de la decisión «¿habrá caja suficiente?» | PM-6.5 |

## 6. Qué falta para validar este modelo

- [ ] El Project Manager valida el [entendimiento](1-entendimiento.md) con tres a cinco semanas reales, una de ellas con giro de la línea o con meta de cobro (PM-6.1).
- [ ] El Project Manager confirma la regla de enero a marzo (PM-6.2): se cierra la tabla C.
- [ ] El Project Manager comparte por escrito las lógicas y la radiografía de la pestaña al día (PM-6.3). Se auditan como pide la metodología, y sus reglas reemplazan las de contraste.
- [ ] El Project Manager dice qué celdas teclea y cuál es el mínimo vigente (PM-6.4, PM-6.5): se cierran las tablas D y E.
- [ ] El Project Manager comparte un informe de una semana, por canal privado y fuera del repositorio, y dice cómo los guarda (PM-6.6).
- [ ] El Project Manager aclara el plan de negocio y el «budget» (PM-6.7).
- [ ] Tecnología responde TI-6.1 y TI-6.2.
- [ ] El Gerente confirma la frecuencia, el horizonte, la salida y quién decide (G-6.1 a G-6.3).
- [ ] Se arma el conjunto de referencia, fuera del repositorio.
