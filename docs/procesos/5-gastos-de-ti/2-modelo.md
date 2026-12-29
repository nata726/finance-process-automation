---
tipo: modelo
estado: borrador
fecha: 2026-12-23
tarea: T18
vigencia: vigente
---

# T18 — Reporte de gastos de TI: modelo

**Estado:** borrador, sin validar · **Creado:** 2026-12-23

Propuesta de los cuatro modelos del **proceso actual** para la fase 2 de la [metodología](../../00-metodologia.md). No es un diseño ni propone una solución. Se apoya en el [entendimiento](1-entendimiento.md), que el Project Manager todavía no ha validado: hasta entonces todo es provisional. Las fuentes, los nombres y las etiquetas se leen igual que allí. Los identificadores R-T18, S-T18 y C-T18 son de este documento.

El 21 el reporte no estaba armado. Este modelo describe las piezas que el Project Manager mostró y lo que dijo que le falta; no describe un reporte que ya exista.

## 1. Modelo de proceso

El recorrido y su diagrama están en la [sección 3 del entendimiento](1-entendimiento.md#3-el-proceso-de-hoy). Aquí se separa quién hace cada etapa.

| Etapa | Qué se hace | Quién hoy | Con qué | Fuente |
|---|---|---|---|---|
| Traer los costos de la nube | El tablero lee AWS y se actualiza solo | El tablero, construido por el desarrollador que hizo los tableros | Grafana › Inflight › «AWS costs» | [V 1:13:26], [V 1:13:36]; [H 1] |
| Traer el gasto de la API de modelos | El tablero lee el gasto por llave | El tablero, del mismo desarrollador | Grafana › Inflight › tablero de costos de la API de modelos | [V 1:15:50]; [H 5] |
| Leer los tableros | Poner el rango del mes, leer totales, categorías y llaves | El Project Manager, a mano | Los dos tableros | [V 1:13:36], [V 1:15:50]; [H 1], [H 2], [H 5] |
| Agrupar | Dar grupo a cada servicio de AWS; saber qué agente es cada llave | El tablero tiene una agrupación «más o menos»; lo que falta, pendiente con el Líder técnico y la persona de la oficina de Colombia | «AWS costs»; tablero de la API | [V 1:14:32], [V 1:17:52] |
| Licencias | Ver las cuentas de Adobe y a quién están asignadas | El Project Manager | «EDITION LOGINS» | [V 1:19:26]; [H 6] |
| Suscripciones | Sumar por proveedor y mes; arrastrar fórmulas; completar la lista maestra | Las fórmulas suman; el Project Manager arrastra y agrega a mano | Libro v11, `D&S` | [V 1:19:26]; [V ≈1:21:00] (pantalla); [H 7] |
| Desglosar | Por departamento | El Project Manager; es un plan | `D&S` como base | [V 1:19:26] |
| Entregar | Enviar «el reporte de IT» al Gerente | El Project Manager | Medio no dicho | [V 1:15:50] |

**Disparador:** la viñeta «IT Expenses?» del correo del Gerente [V ≈48:00] (pantalla). La frecuencia no se dijo. — Explícito; la frecuencia, Por confirmar

**Esperas y excepciones**

- El grupo de los servicios en «Otros» espera al Líder técnico y a la persona de la oficina de Colombia [V 1:14:32]. — Explícito
- Saber qué agente es cada llave espera al equipo técnico: el pedido es anterior a la sesión y no estaba resuelto [V 1:17:52]. — Explícito
- El 21 nadie tenía a cargo los tableros [V 1:15:39], [V 1:15:50]. — Explícito
- `D&S` no tiene todos los meses ni todos los proveedores: el Project Manager los completa a mano [V 1:19:26]; [H 7]. — Explícito
- El desglose por departamento no existe todavía [V 1:19:26]. — Explícito

## 2. Modelo de datos

Solo nombres de archivos, tableros, paneles, pestañas, columnas y cuentas. Ningún valor.

### 2.1 Fuentes

| Fuente | Qué es | Dónde vive | Quién la escribe o la mantiene | Formato | Sensibilidad | Fuente |
|---|---|---|---|---|---|---|
| «AWS costs» | Costo de AWS por día, categoría y servicio | Grafana, carpeta «Inflight» | El desarrollador que hizo los tableros; hoy sin responsable | Tablero con filtros, tarjetas, gráficas y tablas | Media: costos de la empresa | [V 1:13:26], [V 1:15:50]; [H 1]–[H 4] |
| Tablero de costos de la API de modelos | Gasto de la cuenta de API por día, llave y modelo | Grafana, carpeta «Inflight» | El mismo desarrollador; hoy sin responsable | Tablero | Media: costos; además, llaves con nombre de persona | [V 1:15:50]; [H 4], [H 5] |
| Los otros cuatro tableros de la carpeta | «Inflight agents», «Inflight logs» y los dos «Informe de costos…» | Grafana, carpeta «Inflight» | Por confirmar | Tableros | Por confirmar | [H 1], [H 5]. No se abrieron |
| «EDITION LOGINS», pestaña «IMAGE EDITING AND LICENCES» | Cuentas de software del equipo de edición, con su asignación | Google Sheets | El equipo de edición, según la sesión del 18 [02:33]; quién la actualiza, Por confirmar | Hoja | **Alta:** según la pantalla, tiene claves vigentes ([P-58](../../01-contexto/preguntas-abiertas.md)) | [V 1:19:26]; [V ≈1:20:00] (pantalla); [H 6] |
| Libro v11, pestaña `D&S` | «Dues & Subscriptions Analysis»: las suscripciones por proveedor y mes | `Inflight Finacial Report & Forecast FY 2026 Final (v11).xlsx`. Antes de abrirlo, la pantalla mostraba la carpeta `1.4.11 Financial and Expenses Reports`; que el libro esté ahí, Inferido | El Project Manager; las fórmulas suman solas | Excel con fórmulas | Alta: gastos por proveedor | [V 1:19:26]; [V ≈1:21:00] (pantalla); [H 7] |
| `CC - Bank T` y `ChK - Bank Transactions` del libro v11 | Las transacciones de tarjeta y de cuenta corriente, ya categorizadas | El mismo libro | El Project Manager, que las copia desde su archivo de trabajo | Excel | Alta: cargos y tarjetas | [V ≈1:21:00] (pantalla); [H 7]; sesión del 18 [01:16:01]; [LLC L126], [LLC L127] |
| El archivo de trabajo, «Expenses» | El archivo donde categoriza | Por confirmar | El Project Manager | Excel | Alta | [V 1:19:26]. Que sea el libro de categorización: Inferido |

**Cuándo cambia cada fuente y cómo se obtiene**

- **Tableros:** se actualizan solos. Al 21, «AWS costs» decía «Conectado» y la fecha y hora de su última carga [H 1]; los dos tableros muestran «Datos al» con fechas distintas [H 2], [H 5]. — Explícito (pantalla); la cadencia de carga, Por confirmar
- **«EDITION LOGINS»:** cuando cambia una cuenta o su asignación. — Por confirmar
- **`D&S`:** se recalcula cuando cambian las pestañas del banco; los meses nuevos necesitan que el Project Manager arrastre las fórmulas [V 1:19:26]; [H 7]. — Explícito
- **Pestañas del banco del libro v11:** cuando el Project Manager copia lo categorizado (sesión del 18 [01:16:01]). — Explícito lo dicho el 18; que siga igual, Inferido
- **Validaciones que ya existen:** las de la [sección 4](#4-modelo-de-control).

### 2.2 «AWS costs»

[H 1]–[H 4]. — Explícito (pantalla)

| Parte | Qué trae |
|---|---|
| Filtros | «Agrupar por» (se vio «Día») y «Categoría» (se vio «All»); periodo en UTC; abrió en «Last 3 months» |
| Estado | «Conectado» y la fecha de la última actualización de los datos de AWS |
| Tarjetas | «Costo AWS del periodo», «Este mes», «vs. mismo día del mes anterior», «Mes anterior completo» y «Datos al». La primera y la cuarta abrevian con «K» |
| «Costo por categoría» | Barras diarias por categoría, con la leyenda «Name / Total»: Desarrollo, Otros, Almacenamiento y Soporte |
| «Servicios con más costo» | Barras por servicio, de mayor a menor |
| «Desarrollo por servicio» y «Subtotal Desarrollo» | El detalle de la categoría Desarrollo |
| «Detalle por categoría y servicio» (fila plegable) | «Desarrollo en el tiempo»; «Por categoría» con `Categoría`, `Costo` y `%`; «Categoría · servicio» con `Categoría`, `Servicio`, `Costo ↓` y `% del total` |
| «Conciliación y estado de los datos» (fila plegable, tres paneles) | No se abrió |

**Servicios vistos:** EC2, AWS Transfer Family, S3, AWS Support, RDS, AmazonCloudWatch, Amazon Lightsail, Elastic IP, Amazon EC2 Container Registry (ECR), AWS Key Management Service y API Gateway [H 3], [H 4]. Su grupo está en la [tabla A](#tabla-a--a-qué-grupo-va-cada-servicio-de-aws). — Explícito (pantalla)

### 2.3 Tablero de costos de la API de modelos

[H 5]; [V ≈1:19:00] (pantalla). — Explícito (pantalla)

| Parte | Qué trae |
|---|---|
| Filtros | «Agrupar por», «Entorno» y «Automatización»; periodo en UTC |
| Tarjetas | «Gasto del periodo» (con «K» en la vista de tres meses, entero en la de un mes), «Este mes», «vs. mismo día del mes anterior», «Mes anterior completo» y «Datos al» |
| «Gasto por automatización» | Barras diarias por API key, con la leyenda «Name / Total». En noviembre: seis llaves de agentes, «Otras» y «Sin API key» |
| «Automatizaciones con más gasto» | Las llaves de mayor gasto; en la vista de tres meses, tres de las cuatro primeras llevan nombre de persona |
| «Gasto por modelo» | El gasto por modelo del proveedor |
| «Detalle por API key y modelo» | Debajo; el costo diario por modelo |

**Las llaves.** Se nombran solo por su patrón técnico: prefijo de entorno (`prod-`, `dev-`) y nombre de agente (por ejemplo, `…-reconciliation` y `…-agents-expense`). Las llaves con nombre de persona no se listan. — Explícito (pantalla)

### 2.4 «EDITION LOGINS»

[H 6]; [V ≈1:20:00] (pantalla). — Explícito (pantalla)

| Columna (sin encabezado en la captura) | Qué guarda |
|---|---|
| Equipo o dueño | El equipo dueño de la cuenta |
| Persona asignada | A quién está asignada la cuenta |
| Servicio o plan | Por ejemplo «ADOBE», «ADOBE - MULT» o «ADOBE - ONLY PS LR» |
| Sitio | Dónde se inicia sesión |
| Usuario | El usuario de la cuenta; no se copia |
| Según la pantalla, además | Fechas de compra y de vencimiento, estado y columnas de credenciales, que no se copian |

- **Costo:** la captura no muestra costo. — Inferido; pregunta al Project Manager
- **El 18** dijo que esa hoja la maneja el equipo de edición y tiene sus inicios de sesión (sesión del 18 [02:33]). — Explícito

### 2.5 Libro v11, pestaña `D&S`

[H 7]; [V ≈1:21:00] y [V ≈1:22:00] (pantalla). — Explícito (pantalla)

**Pestañas del libro, de izquierda a derecha:** `Financial Reporting - LLC`, `Weekly Cash Analysis v3`, `P&L Dashboard`, `P&L`, `Transactions Summary`, `ChK - Bank Transactions`, `CC - Bank T`, `Details >>`, `Project Expenses`, `Team & Contractors`, `D&S`, `Meals`, `Travel expenses` y una más, cortada en la captura.

| Bloque | Columnas o contenido |
|---|---|
| Título | «Dues & Subscriptions Analysis»; el subtítulo dice que sigue todo el gasto recurrente en software y suscripciones y que lo parte por proveedor, por cuenta y por tarjeta |
| «1 · 2026 Subscriptions – Master List» | `New` (E), `Vendor` (F), `Jan` a `Nov` (G a Q), `FY 2026 YTD` (S) y `Totals`. La columna R no se ve; que sea diciembre, Inferido. «Nov» estaba vacía |
| «1.2 · 2025 Subscriptions – Reference List» | Desde la columna W |
| Columnas de control | `2025 Subscriptions` (B), `2026 Subscriptions on DB` (C) y la D, sin encabezado, con 1 o 0 |
| Fórmula de los meses | Suma condicional (SUMIFS) desde `CC - Bank T` y `ChK - Bank Transactions`, para la cuenta 6140 Dues & subscriptions |
| Control de la lista | Un conteo (COUNTIF) sobre la lista de proveedores en la celda D40 |
| Presupuesto | Un bloque «2026 Dues & Subscription Budget» |

**Las pestañas del banco que lee la suma**, según el blueprint ([LLC L126], [LLC L127]). — Explícito en el blueprint; qué columnas usa la suma, Inferido

| Pestaña | Columnas que interesan |
|---|---|
| `CC - Bank T` | Fecha (C), monto (H), cuenta (J), subcuenta (K), proveedor (L), unidad de negocio (M) |
| `ChK - Bank Transactions` | Fecha de asiento (D), monto (F), cuenta (J), subcuenta (K), proveedor (L) |

### 2.6 Cuentas contables

Sin cifras: solo los códigos y lo que dice cada fuente.

| Cuenta | Qué es | Dónde aparece | Etiqueta |
|---|---|---|---|
| 6140 Dues & subscriptions | Las suscripciones; es la cuenta que suma `D&S` | Pantalla [V ≈1:21:00]; blueprint [LLC L95], [LLC L133], [LLC L153], [LLC L159] | Explícito |
| 6170 IT & Cloud Services, con subcuentas | Servicios de TI y de nube; 6172 es IT Development | Solo en el blueprint [LLC L97], [LLC L147], [LLC L157] | Explícito en el blueprint; si el reporte la usa, Por confirmar |

**AWS no figura en ninguna cuenta escrita.** Por analogía iría a 6170; la subcuenta, Por confirmar. La cuenta de la API de modelos y de los planes por asiento tampoco se dijo. — Por confirmar

### 2.7 Claves y nombres

- **Tres palabras para lo mismo:** el Project Manager dice «agente»; el tablero dice «Automatización» y «API key» [V 1:17:52]; [H 5]. Si una llave es un solo agente: Por confirmar
- **«Buckets»:** el Project Manager llama así a cada renglón de costo de AWS [V 1:14:32]. En AWS, un bucket es un contenedor de S3: la palabra puede confundir al hablar con el equipo técnico. — Inferido
- **«Consumo» y «costo»:** él dice consumo; la pantalla muestra costo en dólares [V 1:14:32]; [H 3]. — Explícito
- **«Departamento» y «Country»:** el desglose que quiere es por departamento [V 1:19:26]; el blueprint reparte por unidad de negocio en la columna «Country» [LLC L157]. No son lo mismo. — Explícito los dos; cómo se cruzan, Por confirmar
- **La cuenta como llave común:** el código contable (6140, 6170) es lo único que comparten `D&S` y el blueprint. — Inferido

### 2.8 Huecos

- Lo que muestran «Conciliación y estado de los datos» y los cuatro tableros que no se abrieron. — Por confirmar
- Dónde vive la tabla servicio → grupo, y si existe una tabla llave → agente. — Por confirmar
- La lista de departamentos y quién va en cada uno. — Por confirmar (PM-5.3)
- Quién ocupa cada asiento de los planes y qué tarjeta paga cada uno. — Por confirmar
- Si existe una pestaña parecida a `D&S` para la cuenta 6170. Si no existe, la nube y la API solo llegan al reporte desde los tableros. — Por confirmar
- `rules/inflight.json` y `ds_vendors.json` vigentes, que según el blueprint mandan sobre él [LLC L60–L68], [LLC L159]. — Por confirmar

## 3. Modelo de reglas

Cada tabla declara su política de resolución y su regla por defecto, como pide la [metodología](../../00-metodologia.md#tablas-de-decisión). Los ejemplos son sintéticos. Ninguna de estas reglas se dijo como decisión: describen lo que se vio y lo que se pidió.

### Tabla A — ¿A qué grupo va cada servicio de AWS?

**Política:** prioridad: un grupo por servicio; lo dicho por el Project Manager prevalece sobre lo que muestra el tablero. **Regla por defecto:** servicio sin grupo → «Otros» en el tablero, y revisión con el Líder técnico.

| ID | Servicio | Grupo | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T18-01 | EC2 | Desarrollo | [V 1:14:32]; [H 3] | Explícito |
| R-T18-02 | S3 | Almacenamiento | [V 1:14:32] | Explícito |
| R-T18-03 | AWS Support | Soporte | [V 1:14:32] | Explícito |
| R-T18-04 | RDS | Desarrollo | [V 1:14:32]; [H 3] | Explícito |
| R-T18-05 | Elastic IP y API Gateway | Desarrollo | [H 3], [H 4] | Explícito (pantalla) |
| R-T18-06 | AWS Transfer Family, AmazonCloudWatch y Amazon Lightsail | «Otros», pendiente de grupo | [V 1:14:32]; [H 3], [H 4] | Explícito; el grupo, Por confirmar (TI-5.3) |
| R-T18-07 | Amazon EC2 Container Registry (ECR) y AWS Key Management Service | «Otros»; no los nombró | [H 4] | Explícito (pantalla); el grupo, Por confirmar |
| R-T18-00 | Un servicio nuevo, sin grupo | «Otros» y revisión con el Líder técnico | [H 4] | Explícito lo que hace el tablero; la revisión, Propuesto |

**Ejemplo:** un cargo diario de máquinas virtuales va a Desarrollo (R-T18-01); un servicio que aparece por primera vez cae en «Otros» hasta que el Líder técnico le da grupo (R-T18-00).

**Solapes y huecos:** el Project Manager presenta la agrupación como aproximada [V 1:14:32]. No se sabe quién la mantiene ni dónde vive.

### Tabla B — ¿Qué es cada API key?

**Política:** Por confirmar: hoy no hay regla; es el pedido TI-5.1. **Regla por defecto:** llave sin dato → «sin identificar» y pregunta al equipo técnico.

| ID | Llave | Agente | Qué hace | Área | Fuente | Etiqueta |
|---|---|---|---|---|---|---|
| R-T18-10 | La de conciliación (`…-reconciliation`) | Por confirmar | Su ejemplo: tomar los datos de la herramienta | Su ejemplo: «finance» | [V 1:17:52] | Explícito el ejemplo; a qué llave se refiere, Por confirmar |
| R-T18-11 | Las llaves `…-agents-expense`, con `prod-` y `dev-` | Por confirmar | Por confirmar | Por confirmar | [H 5] | Por confirmar |
| R-T18-12 | Las demás llaves de agentes | Por confirmar | Por confirmar | Por confirmar | [H 5] | Por confirmar |
| R-T18-13 | «Otras» y «Sin API key» | Por confirmar | Por confirmar | Por confirmar | [H 5] | Por confirmar |
| R-T18-14 | Llaves con nombre de persona | No son agentes; si entran al reporte, Por confirmar | — | — | [H 5] | Inferido |
| R-T18-00 | Llave nueva sin dato | «Sin identificar» y pregunta | — | — | — | Propuesto |

**Restricción dicha:** la llave conserva su nombre técnico; el otro nombre vive dentro del reporte [V 1:18:45]. — Explícito

**Ejemplo:** una llave `prod-…-conciliacion-ficticia` se muestra en el reporte como «agente de conciliación · finanzas · toma los movimientos y los cruza», sin cambiar el nombre de la llave.

### Tabla C — ¿Qué suma `D&S`?

**Política:** prioridad. **Regla por defecto:** cargo de suscripción sin la cuenta 6140 → no entra en `D&S`; queda fuera del reporte salvo que se lea de otra fuente.

| ID | Condición | Resultado | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T18-20 | Cargo de tarjeta o de cuenta corriente con cuenta 6140 | Suma en el mes y el proveedor de la lista maestra | [V ≈1:21:00] (pantalla) | Explícito |
| R-T18-21 | El proveedor no está en la lista maestra | No aparece hasta que el Project Manager lo agrega | [V 1:19:26]; [H 7] | Explícito lo dicho; que la suma lo omita, Inferido |
| R-T18-22 | El mes no tiene la fórmula arrastrada | Queda vacío | [H 7] | Explícito |
| R-T18-23 | Cargo de la nube o de la API con cuenta 6170 | No entra en `D&S` | [LLC L147], [LLC L157] | Inferido |

**Ejemplo:** el cobro mensual de un programa de diseño, en 6140, suma en su mes (R-T18-20); un proveedor nuevo con el mismo código no aparece hasta que se agrega a la lista (R-T18-21).

**Contraste con el blueprint.** El blueprint asigna la cuenta de cada proveedor: el software va a 6140 o a sus subcuentas [LLC L95], [LLC L147]; los cobros agrupados de una tienda de aplicaciones, a 6141 [LLC L99]; un proveedor de GPU, a 6171, y uno de infraestructura, a 6174 [LLC L97], [LLC L147]; un cargo del asistente, a 6140 o a 6170 según la tarjeta [LLC L157]. Un proveedor nuevo de 6140 entra a la lista cuando el Project Manager lo confirma [LLC L159]. — Explícito en el blueprint; si aplica igual en la v11, Por confirmar

### Tabla D — ¿Cómo se escribe la cifra?

**Política:** prioridad. **Regla por defecto:** cifra con abreviatura → se escribe completa, en dólares.

| ID | Condición | Resultado | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T18-30 | Costo de AWS del periodo | En dólares, sin «K» | [V 1:13:36] | Explícito |
| R-T18-31 | Gasto del periodo de la API de modelos | En dólares, sin «K» | [H 5] | Inferido (se dijo sobre AWS) |
| R-T18-32 | Centavos | Por confirmar | [V 1:13:36] | Por confirmar (PM-5.2) |

**Ejemplo:** el tablero muestra el costo del periodo abreviado con «K»; el reporte lo escribe completo, con todas sus cifras y en dólares (R-T18-30).

### Tabla E — ¿A quién se asigna cada suscripción?

**Política:** Por confirmar: el eje del reporte es el departamento, que todavía no existe. **Regla por defecto:** suscripción sin asignación → pregunta al Project Manager.

| ID | Suscripción | Asignación dicha | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T18-40 | Cuenta de la API de modelos | Desarrollo; es donde están los agentes | [V 1:15:50] | Explícito |
| R-T18-41 | Plan por asiento de desarrollo («Development») | Solo desarrolladores; asientos asignados a personas | [V 1:15:50], [V 1:19:26] | Explícito |
| R-T18-42 | Plan por asiento de administración y PM («Admin and PM») | Administración, «project management» y los pilotos; asientos asignados a personas | [V 1:15:50], [V 1:19:26] | Explícito |
| R-T18-43 | Kling AI | Equipo de edición | [V 1:19:26] | Explícito; el reloj añade desarrollo, Por confirmar |
| R-T18-44 | Nomachine | Equipo de edición | [V 1:19:26] | Explícito |
| R-T18-45 | Cuentas de Adobe | Asignadas a personas, según la hoja de licencias | [V 1:19:26]; [H 6] | Explícito |
| R-T18-46 | Un plan con asientos de varias áreas | Por confirmar | — | Por confirmar (PM-5.3) |

**Ejemplo:** un plan con tres asientos, dos de desarrollo y uno de administración, no tiene regla de reparto (R-T18-46).

**Contraste con el blueprint:** reparte los cargos del asistente por la tarjeta que paga y por unidad de negocio, no por asiento ni por departamento [LLC L157]. — Explícito

### Tabla F — ¿Qué periodo y qué corte?

**Política:** Por confirmar. **Regla por defecto:** sin periodo definido → se pregunta al Project Manager.

| ID | Condición | Resultado | Fuente | Etiqueta |
|---|---|---|---|---|
| R-T18-50 | Leer un mes | Rango absoluto del primer al último día, en UTC, aplicado a mano | [V 1:13:36]; [H 1], [H 2] | Explícito lo que se hizo; si es la regla, Por confirmar (PM-5.5) |
| R-T18-51 | Los dos tableros con «Datos al» distinto | Por confirmar qué corte vale | [H 2], [H 5] | Por confirmar |

**Ejemplo:** el reporte de un mes usa en los dos tableros el mismo rango del 1 al último día; si un tablero tiene datos hasta un día antes que el otro, no está dicho cuál manda.

## 4. Modelo de control

**Autonomía hoy, por etapa**

| Etapa | Qué pasa hoy | Quién aprueba |
|---|---|---|
| Obtener | Los tableros traen los costos solos; la hoja y `D&S` las mantienen personas | Nadie aprueba la carga de los tableros; hoy no tienen responsable |
| Analizar | El Project Manager lee y agrupa; lo que falta, pendiente con el equipo técnico | El Project Manager |
| Decidir | El Project Manager decide qué entra, cómo se escribe la cifra y, cuando lo haga, cómo se desglosa | El Project Manager; el alcance, Por confirmar con el Gerente |
| Ejecutar | El Project Manager arrastra, agrega, arma y envía | El Project Manager |

**Controles que existen hoy**

| ID | Control | Fuente | Etiqueta |
|---|---|---|---|
| C-T18-01 | «AWS costs» muestra «Conectado» y la fecha de la última actualización de los datos | [H 1] | Explícito (pantalla) |
| C-T18-02 | Los dos tableros muestran «Datos al» | [H 2], [H 5] | Explícito (pantalla) |
| C-T18-03 | «AWS costs» tiene una fila «Conciliación y estado de los datos» | [H 3], [H 4] | Explícito que existe; qué revisa, Por confirmar |
| C-T18-04 | `D&S` tiene columnas de control (`2025 Subscriptions`, `2026 Subscriptions on DB` y 1 o 0) y un conteo de proveedores | [H 7]; [V ≈1:22:00] (pantalla) | Explícito que existen; que sirvan para detectar faltantes, Inferido |
| C-T18-05 | El Project Manager revisa a ojo qué suscripciones faltan | [V 1:19:26] | Explícito |

**Qué no se hace solo hoy:** poner el periodo, pasar la cifra a dólares completos, saber qué agente es cada llave, arrastrar las fórmulas, completar la lista, desglosar y enviar. Lo hace el Project Manager [V 1:13:36], [V 1:17:52], [V 1:19:26]. — Explícito

**Evidencia que queda:** los tableros guardan la historia de los periodos; el libro v11 guarda `D&S` con sus meses. Del reporte enviado no hay evidencia, porque el 21 no existía. — Explícito; dónde quedaría el reporte, Por confirmar

**Riesgos que ya se ven**

- La hoja de licencias tiene claves vigentes ([P-58](../../01-contexto/preguntas-abiertas.md)); ni Natalia ni un agente deben recibirlas. — Explícito (pantalla)
- Los tableros no tienen responsable desde que salió el desarrollador ([P-53](../../01-contexto/preguntas-abiertas.md)). — Explícito
- «Otros» es la segunda categoría por costo [H 2]. — Explícito (pantalla)
- Llaves con nombre de persona y llaves de agentes en el mismo tablero [H 5]. — Explícito (pantalla); qué significa para el reporte, Por confirmar
- Dos fechas de corte entre tableros [H 2], [H 5]. — Explícito (pantalla)
- El blueprint documenta la v9 del libro y la sesión usó la v11 [LLC L32]; [H 7]. — Explícito
- Dos listas de proveedores: `ds_vendors.json` en el blueprint [LLC L159] y las de la propia pestaña [H 7]. — Explícito; cuál manda, Por confirmar
- La fila de 6172 IT Development tiene un espacio no separable en su nombre, pendiente de corregir [LLC L423], [LLC L500]. Excel la encuentra; otro motor de cálculo podría perder ese gasto. — Explícito en el blueprint

## 5. Supuestos

| ID | Supuesto | Cómo se confirma |
|---|---|---|
| S-T18-01 | El alcance del Gerente es el que entiende el Project Manager: «todo lo relacionado a IT» | G-5.1 |
| S-T18-02 | El archivo «Expenses» es el libro de categorización de los otros expedientes | Pregunta al Project Manager |
| S-T18-03 | Las pestañas del banco del libro v11 son copia de las del archivo de trabajo, como dijo el 18 | Pregunta al Project Manager |
| S-T18-04 | La nube y la API de modelos no pasan por la cuenta 6140, y por eso no están en `D&S` | Pregunta al Project Manager (cuenta) |
| S-T18-05 | Los ceros de la columna de control de `D&S` son los proveedores que faltan | PM-5.4 |
| S-T18-06 | La columna R de `D&S`, oculta, es diciembre | Una copia de la pestaña |
| S-T18-07 | La pestaña `D&S` y los dos tableros bastan para el reporte; no hace falta otra fuente | G-5.1, G-5.2 |

## 6. Qué falta para validar este modelo

- [ ] El Project Manager valida el [entendimiento](1-entendimiento.md) recorriendo de tres a cinco meses o reportes reales, uno de ellos excepcional (PM-5.1).
- [ ] El equipo de TI responde TI-5.1, el pedido prioritario: se completa la tabla B.
- [ ] El equipo de TI responde TI-5.3 y dice dónde vive la regla servicio → grupo: se completa la tabla A.
- [ ] El equipo de TI responde TI-5.4 y TI-5.5 ([P-53](../../01-contexto/preguntas-abiertas.md)).
- [ ] El Project Manager da la lista de departamentos y la regla para los planes con asientos de varias áreas (PM-5.3): se completa la tabla E.
- [ ] El Project Manager dice qué suscripciones faltan y qué significan las columnas de control (PM-5.4): se completan la tabla C y C-T18-04.
- [ ] El Project Manager dice la cuenta de la nube y de la API, y si existe un análisis de 6170.
- [ ] Una copia de «EDITION LOGINS» sin las columnas de credenciales ([P-58](../../01-contexto/preguntas-abiertas.md)).
- [ ] El Gerente confirma el alcance, el periodo, el formato y la frecuencia, y si entra el «contrato con IT» (G-5.1, G-5.2).
- [ ] Se arma el conjunto de referencia, fuera del repositorio.
