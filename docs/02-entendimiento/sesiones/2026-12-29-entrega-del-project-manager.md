---
tipo: entrega
estado: borrador
fecha: 2026-12-29
vigencia: vigente
---

# Entrega del Project Manager: tres skills y un libro de prueba — 2026-12-29

**Estado:** borrador · **Fecha:** 2026-12-29 · **Validación:** pendiente del Project Manager

Qué respondió el Project Manager al pedido de insumos, qué trae cada archivo que entregó y qué cambia en los procesos. El mensaje está resumido en la [bitácora](../../00-bitacora.md); aquí va el contenido de los archivos.

## Cómo leer este documento

- **[S-categorización Ln], [S-activos Ln] y [S-expedia Ln]:** la línea de cada skill entregada: `bank-transaction-categorization`, `asset-purchases-sync` y `expedia-reconciliation`.
- **[Libro]:** el libro de prueba, leído hoja por hoja con un programa que no lo modifica.
- **Libro de categorización:** el archivo de trabajo que usan las skills. **No es** el libro entregado.
- **Explícito:** está escrito en el archivo o se comprobó en él. Que una skill lo diga no prueba que se cumpla: nadie la vio correr aquí.
- Los originales son confidenciales y quedan fuera del repositorio. Aquí no hay importes, recuentos, clientes ni números de pedido.

## Lo esencial

1. **Las skills explican la lógica, pero no se pueden ejecutar.** Faltan los programas, las reglas por compañía y los archivos de estado que nombran. — Explícito
2. **La de compras de activos es la que más aporta.** Responde dudas del inventario que estaban abiertas. — Explícito
3. **La de Expedia es nueva para el proyecto.** Cruza los viajes con los cargos de tarjeta. No revisa puntos. — Explícito
4. **Ninguna corre sola.** Las inicia una persona y dejan decisiones en sus manos. Es la distancia con el objetivo de operar sin el Project Manager. — Explícito lo primero; Inferido lo segundo
5. **El libro de prueba sirve para ver la estructura, no para comparar resultados:** sus transacciones son ficticias. — Explícito (Project Manager)

## Pedido y respuesta

| Se pidió | Respondió o entregó | Qué falta |
|---|---|---|
| Relación de cuentas y accesos | Empezar por Adobe y por la cuenta de LifeMiles de la responsable del proyecto; las demás, cuando esas pruebas pasen | La relación de las demás cuentas |
| Autorización de QuickBooks para seis compañías | Pide que Tecnología y la responsable del proyecto lo guíen en una sesión | La sesión. La autorización no lee los pendientes del banco (P-51) |
| Libros de los cuatro procesos | Un libro de prueba de la LLC con las dos pestañas del banco | El libro de categorización, con `Asset Purchases` y `Amazon Purchases`; el inventario; los programas de puntos; las otras compañías |
| Automatizaciones | Las instrucciones de tres skills | Programas, reglas y archivos de estado; la conciliación de recibos |
| Extracción, resultado y reporte de un mismo corte | No lo menciona | Todo. Es lo que permite comparar |
| Licencias de Microsoft | Primero se define el camino y lo aprueba la contraparte técnica | Qué licencias hay hoy (P-70) |

## Skill 1. Categorización de transacciones

**Para qué sirve.** Trae al libro los movimientos nuevos del banco, les pone cuenta contable y deja lo dudoso para revisión [S-categorización L8]. Es la tarea [T4](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md).

**Cómo está hecha.** Un solo programa para todas las compañías y un archivo de reglas por compañía. Una regla nunca se escribe dentro del programa [S-categorización L10, L49]. — Explícito

| Etapa | Qué hace | Fuente |
|---|---|---|
| Entrada | Los CSV del banco que no tengan el prefijo «Processed - », el libro y las reglas de la compañía | [S-categorización L18–L19] |
| Lectura | Vuelve a leer la estructura del libro en cada corrida y busca las columnas por su nombre | [S-categorización L20, L38] |
| Selección | Toma lo posterior a la última fecha del libro; omite lo fechado hoy y lo que no tiene importe | [S-categorización L22, L37] |
| Decisión humana | Se detiene y pregunta (tabla siguiente) | [S-categorización L23–L28] |
| Escritura | Inserta las filas arriba, en naranja; conserva las existentes con sus colores | [S-categorización L29] |
| Control | Comprueba el número de filas, los colores y que las demás hojas no cambiaron | [S-categorización L31] |
| Cierre | Devuelve el libro solo si nadie lo editó mientras tanto y renombra los CSV usados | [S-categorización L32] |

**Lo que decide una persona** — Explícito:

| Caso | Qué se pregunta |
|---|---|
| Comercio que el Project Manager ya tenía marcado en amarillo | Si la fila nueva también va en amarillo [L24] |
| Cargo de Apple con un importe nuevo | De qué es [L25] |
| Comercio nuevo o sin categoría | Entra en naranja y se menciona en el resumen [L26] |
| Transferencia grande o que parece repetida | Se confirma antes de importar la segunda [L27] |

**El orden de las reglas.** Primero la regla fija, después el historial y después la palabra clave. Un error en el historial se repite hasta que alguien escribe una regla fija [S-categorización L43, L52]. — Explícito. Coincide con el orden del modelo de T4, y explica cómo se corrige.

**Forma del archivo de reglas.** La skill describe sus campos: libro, carpetas de CSV, tarjeta y titular, comercios, reglas de la cuenta corriente, países y excepciones [S-categorización L52]. Responde parte de P-34. Los valores siguen faltando.

## Skill 2. Compras de activos

**Para qué sirve.** Mantiene iguales la pestaña `Asset Purchases` y las dos pestañas del banco, y desglosa los pedidos de Amazon [S-activos L12–L16]. Alimenta el [inventario](../../procesos/3-inventario/2-modelo.md).

**Tres partes** — Explícito:

| Parte | Qué hace | Fuente |
|---|---|---|
| A. Sincronizar | Compara la pestaña con el banco en los dos sentidos y propone cada cambio | [S-activos L46–L68] |
| B. Amazon | Lee la factura de cada pedido nuevo y lista sus artículos | [S-activos L70–L107] |
| C. Estado | Calcula si cada pedido ya está en el inventario | [S-activos L109–L121] |

**Reglas que sirven al proyecto** — Explícito:

- **La llave de una fila** es hoja, tarjeta, fecha contable, descripción, importe y número de aparición, contado desde abajo. El número de fila nunca se usa [S-activos L35]. Conserva dos compras iguales como dos filas.
- **Se guarda el estado de la última sincronización.** Así se sabe qué lado cambió, y lo que se rechazó no se vuelve a preguntar [S-activos L23, L49–L54, L66].
- **Si cambiaron los dos lados,** decide el Project Manager [S-activos L52].
- **Los reembolsos entran** y los totales quedan netos. Las operaciones de vuelo y la reparación de cámaras no son activos [S-activos L31–L32].
- **Un pedido puede cobrarse en varios cargos.** Cada cargo debe ser igual a un envío o a un grupo de envíos [S-activos L82].
- **Lo que no cuadra se avisa y no se corrige:** totales distintos, devoluciones, facturas que faltan [S-activos L95–L100, L139].

**Qué significa el estado de un pedido.** Responde parte de PM-3.3 — Explícito [S-activos L112–L118]:

| Valor | Significa |
|---|---|
| Yes | Todos sus artículos están en el inventario |
| No | Ninguno está |
| Partially | Unos sí y otros no, o hay menos unidades de las compradas |
| Vacío | No hay nada que comprobar |
| N/A escrito a mano | Se conserva si no hay nada que comprobar; un estado calculado lo reemplaza |
| Pendiente | Falta marcar algún artículo: la celda no se toca y se avisa |

**Lo que sigue a mano:** marcar cada artículo después de registrarlo en el inventario [S-activos L93]. La skill parte de facturas ya guardadas y avisa si falta alguna [S-activos L24, L83]; no dice quién las baja. No escribe seriales ni ubicaciones. — Explícito lo que dice; Inferido por ausencia lo demás

## Skill 3. Conciliación de Expedia

**Para qué sirve.** Compara los viajes de una cuenta de Expedia con los cargos de tarjeta y completa la ruta, los viajeros y el número de itinerario en el libro [S-expedia L3, L25].

**Cómo trabaja** — Explícito:

1. Lee primero su propio registro de itinerarios y el libro, sin abrir el navegador [S-expedia L47–L48].
2. Abre Expedia con la sesión del Project Manager y lee solo lo nuevo, lo que cambió y lo pendiente [S-expedia L20, L49–L53].
3. Empareja por número de itinerario; si no aparece, por importe. Los hoteles, por nombre y fechas [S-expedia L66–L68].
4. Llena **solo celdas vacías**. Si hay un valor distinto, lo informa y no lo cambia [S-expedia L19].
5. Guarda una copia del libro antes de escribir. Los recibos los baja cuando se los piden [S-expedia L21–L22].

**Estados de un itinerario** [S-expedia L34–L42] — los nombres, Explícito; la lectura en español, Inferida donde la skill no la define:

| Estado | Lectura |
|---|---|
| `matched` | Todos los cargos encontrados y las celdas llenas |
| `matched_not_noted` | Cargos encontrados, con celdas vacías |
| `partial` | Falta algo, casi siempre un pago en el hotel o una comisión |
| `pending_bank` | La reserva es posterior a la última fecha del banco |
| `not_found` | No se encontró el cargo |
| `no_charge_expected` | Cancelado o anulado: no se espera cargo |
| `booked_before_2026` | Reserva anterior a 2026 |
| `pay_at_pickup_not_charged` | Se paga al recoger y aún no se cobró |

**Límites:**

- Cubre una sola cuenta. Las reservas hechas con otros usuarios quedan en una lista aparte [S-expedia L44]. — Explícito
- Las condiciones de uso de Expedia prohíben el acceso con robots ([Expedia](../cuentas/expedia.md)). La vía sigue abierta en P-31.
- El registro guarda nombres de viajeros: son datos personales [S-expedia L30]. — Explícito
- No consulta millas ni puntos. — Explícito, por ausencia

## El libro de prueba

Veinte hojas, con el nombre del libro maestro, versión 11. — Explícito [Libro]

**Cómo se conectan las hojas**

```mermaid
flowchart LR
    ordenes["MPO#"]
    banco["CC y ChK del banco"]
    analisis["Hojas de análisis de gasto"]
    resumen["Transactions Summary"]
    resultados["P&L"]
    facturas["All Invoices"]
    cobros["QB Cash Report"]
    ventas["Finance DB"]
    tablero["P&L Dashboard"]
    caja["Weekly Cash Analysis"]
    informe["Financial Reporting"]
    ordenes -->|"Da proyecto y ciudad"| banco
    banco -->|"Suma por mes"| analisis
    banco -->|"Suma por mes"| resumen
    banco -->|"Suma por cuenta"| resultados
    banco -->|"Suma por semana"| caja
    resumen -->|"Alimenta"| resultados
    facturas -->|"Da el año"| cobros
    resultados -->|"Alimenta"| tablero
    cobros -->|"Alimenta"| tablero
    ventas -->|"Alimenta"| tablero
    ventas -->|"Da fechas de cobro"| caja
    tablero -->|"Alimenta"| caja
    tablero -->|"Alimenta"| informe
```

El diagrama muestra las dependencias principales. Las hojas de análisis son `Project Expenses`, `D&S`, `Meals`, `Travel expenses` y `Others`.

**Qué se comprobó** — Explícito [Libro]:

- **Diez hojas leen directamente las dos pestañas del banco.** Un error de categoría llega a todas.
- **No hay conexiones, consultas, macros, tablas dinámicas ni enlaces a otros archivos.** Todo se actualiza copiando datos y con fórmulas, sobre todo `SUMIFS`.
- **`Finance DB`, `MPO#` y `GL` no tienen fórmulas.** Sus datos llegan ya escritos; cómo se actualizan está Por confirmar (P-38).
- **Las sumas cubren todas las filas.** Una nota de `Others` dice que llegan a una fila anterior al final: quedó vieja.
- **El filtro de la pestaña de tarjetas se queda corto** y deja fuera las filas más antiguas, de enero. Quien filtre no las verá bien.
- **Algunas hojas muestran errores** (`#DIV/0!`, `#VALUE!` y `#N/A`). No se sabe si vienen del original o de la copia de prueba. — Por confirmar

**Columnas de las dos pestañas del banco** — Explícito [Libro]:

| Grupo | `CC - Bank T` | `ChK - Bank Transactions` |
|---|---|---|
| Del banco | PIC, Card, Transaction Date, Post Date, Description, Category, Type, Amount | PIC, Card, Details, Posting Date, Description, Amount, Type, Balance |
| De la categorización | Type2, New category, Sub-Cat, Vendor, Country, Description3, Notes | Type2, New category, Sub-Cat, Vendor, Description3, Notes, Country/City |
| De seguimiento | Receipt, Asset Registry, ID PU Code, PO#, Action, Points & Rewards | PO# |
| Con fórmula | MPO#, PROJECT, City, MPO# match (helper), Other G&A Check, MonthKey, Acct | Other G&A Check, MonthKey, Acct, MPO#, PROJECT, City, MPO# match (helper) |

La agrupación es Inferida; los nombres, no.

**Dos avisos para usarlo:**

- **No trae el rosado ni el verde del importe,** que hoy marcan si falta el recibo. Trae la columna `Receipt`, con Yes, No o vacío, pero no los reemplaza: según la guía, su «Yes» marca gastos internos [LLC L126, L153]. Qué significan No y vacío está por preguntar (P-71). — Explícito
- **Se trata como confidencial.** El Project Manager solo dijo que las transacciones son ficticias; clientes, facturas y equipo parecen reales. — Inferido

## Qué cambia en cada proceso

| Proceso | Qué aporta la entrega | Qué sigue faltando |
|---|---|---|
| [1. Recibos](../../procesos/1-recibos-pendientes/2-modelo.md) | Los encabezados reales de las dos pestañas | La exportación del módulo, los colores del importe y un reporte del mismo corte |
| [2. QuickBooks](../../procesos/2-quickbooks-sin-categorizar/2-modelo.md) | Nada sobre los pendientes. La forma de las reglas ayudaría a sugerir categorías | La definición de la Gerencia (G-2.1) y la vía (P-51) |
| [3. Inventario](../../procesos/3-inventario/2-modelo.md) | La llave, el pedido en varios cargos y el significado de los estados | El inventario, los programas y las instrucciones del reporte |
| [4. Puntos](../../procesos/4-puntos-de-fidelidad/2-modelo.md) | Expedia puede dar los viajes, los viajeros y las cancelaciones | Los programas, las cuentas y la regla de acreditación |
| [T4. Categorización](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) | Confirma el orden de las reglas y las paradas | Los valores de las reglas (P-34) |
| [T9. Vuelos cancelados](../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md) | Los estados de cancelación y reembolso de Expedia | Cómo se reclama y en qué plazo |

## Diferencias y riesgos

| Tema | Qué se encontró | Cómo queda |
|---|---|---|
| **Compras iguales** | La categorización dice que nunca omite una línea [L36], pero descarta por fecha y firma [L22]. Solo pregunta por transferencias grandes [L27] | Una segunda compra idéntica podría perderse. Es el choque H-19 del modelo de T4. — Por confirmar con el programa |
| **Un mismo libro, varios escritores** | Las tres skills escriben en el libro de categorización. Cada una comprueba que no haya cambiado, pero no hay un turno común | Si se automatizan, un solo escritor a la vez. — Propuesto |
| **Número de compañías** | La categorización habla de la principal y otras siete, más la personal [L15]; el reporte de QuickBooks es de seis | Dos alcances distintos. — Por confirmar (P-52) |
| **`ID PU Code` guarda cosas distintas** | Números de pedido [S-activos L41] e itinerarios de Expedia [S-expedia L25] | Se separa por tipo antes de cargarlo, como ya dice el [modelo de inventario](../../procesos/3-inventario/modelo-automatizado.md) |
| **Colores** | El rosado `#FFC0CB` marca lo que escribió la skill de activos [S-activos L61–L63]. No es el rosado de recibo faltante, que usa un color del tema | El color no basta: hay que leer también la columna. — Inferido, con apoyo en el modelo de T4 |
| **Nombres de columna** | El lector del laboratorio espera los nombres del blueprint. En el libro cambian el nombre de las dos pestañas y dos encabezados en cada una | Se ajusta cuando se autorice tocar el código. — Propuesto |

## Qué se puede avanzar ya

| Qué | Con qué | Depende de |
|---|---|---|
| Completar el modelo de inventario con las reglas de la skill 2 | Esta nota | Nadie |
| Guardar decisiones con el mismo principio: estado anterior y lado que cambió | Datos inventados | Autorización para tocar el código |
| Adaptar el lector a los encabezados reales | Los nombres de columna de esta nota | Autorización para tocar el código |
| [Recorrido de los datos de recibos](../../procesos/1-recibos-pendientes/datos-y-recorrido.md) hasta Excel | Datos inventados | Una persona que actualice el libro en Excel |
| [Prueba de concepto con Microsoft](../../04-automatizacion/plataforma-de-datos/4-plataformas-microsoft.md#prueba-de-concepto-con-las-pruebas-gratuitas) | Datos inventados | Contraparte técnica (P-70) |

## Qué falta pedir

- [ ] **Project Manager:** el libro de categorización, aunque sea de prueba; los programas y las reglas; un corte completo, con extracción, resultado y reporte; qué significan No y vacío en `Receipt` (P-71).
- [ ] **Responsable del proyecto:** organizar la sesión de QuickBooks.
- [ ] **Contraparte técnica:** cuenta, permiso y licencias para la prueba de Microsoft (P-70).

Ningún proceso cambia de fase con esta entrega.
