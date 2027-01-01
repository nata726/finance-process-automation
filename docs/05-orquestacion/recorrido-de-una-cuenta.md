---
tipo: diseño
estado: propuesto
fecha: 2026-12-31
vigencia: vigente
---

# El recorrido de una cuenta: entrar, bajar, guardar y dejar rastro

Qué hace el agente en cada cuenta, de principio a fin, y qué tiene que quedar escrito. Ordena lo que pidió la responsable del proyecto el 2026-12-31 y lo contrasta con el código.

**Estado:** propuesto · **Validación:** pendiente de la contraparte técnica y del Project Manager

## Las ideas, en orden

| # | Lo que se pide (Explícito) | Hoy | Qué falta |
|---|---|---|---|
| 1 | El agente entra a cada cuenta a la que le den acceso | Adobe funciona con cuentas reales. Amazon está construido, sin su primera corrida real | Accesos, y un servidor para no depender de un equipo personal ([diseño](agente-en-servidor.md)) |
| 2 | Si el sitio pide un código, n8n lo busca en el correo autorizado y se lo da al agente | Construido para Amazon. En Adobe y LifeMiles lo escribe una persona | Repetirlo por proveedor, con autorización |
| 3 | Lo que se descarga se guarda en Drive | Adobe, por proveedor, mes y cuenta | El mismo orden para los demás proveedores |
| 4 | Cada ingreso queda registrado: cuándo, qué se extrajo y qué resultado hubo | Una fila por ingreso, también si falla, con quién lo pidió y por qué falló | El alias del buzón de cada código, [abajo](#qué-queda-escrito-de-cada-ingreso) |
| 5 | El agente recuerda lo que ya hizo | Lo lee del registro antes de entrar. No repite lo que ya está | Copia de seguridad del registro |
| 6 | Se registran todos los códigos | Su uso, en la fila del ingreso: quién lo resolvió, cuánto tardó y si sirvió. [Nunca el número](#el-código-se-registra-su-uso-no-el-número) | De qué buzón salió |
| 7 | Sirve para varios proveedores, cada uno con varias cuentas: Adobe, Amazon, Uber y los que sigan | El ingreso ya separa proveedor y cuenta. El control mensual y las carpetas ya distinguen el proveedor en una copia probada, sin instalar | Instalarlo y autorizar la [migración del registro](../04-automatizacion/viabilidad/2026-12-31-trazabilidad-por-cuenta.md) |
| 8 | n8n deja anotado al final qué se extrajo, con fecha y hora | Construido en una copia y probado con una hoja inventada. El rastro real sigue en el registro del agente | [Crear la hoja y su flujo](#la-fila-que-deja-n8n-al-final) en n8n, con autorización |

## El mapa completo

Cada proveedor es una entrada más; lo que viene después es igual para todos. — Propuesto

```mermaid
flowchart TB
    inicio["Una persona, el chat o el horario"]
    agente["Agente"]
    adobe["Adobe: varias cuentas"]
    amazon["Amazon: una o varias cuentas"]
    uber["Uber: varias cuentas, vía por decidir"]
    erp["ERP, solo lectura"]
    quickbooks["QuickBooks, solo lectura"]
    revisar["Revisar y ordenar los datos"]
    registro[("Registro del agente")]
    drive["n8n guarda el documento en Drive"]
    fila["n8n anota qué se extrajo y cuándo"]
    reglas["Reglas de cada reporte"]
    excel["Excel para que lo revise una persona"]
    inicio --> agente
    agente --> adobe
    agente --> amazon
    agente --> uber
    agente --> erp
    agente --> quickbooks
    adobe --> revisar
    amazon --> revisar
    uber --> revisar
    erp --> revisar
    quickbooks --> revisar
    revisar --> registro
    registro -->|"documentos"| drive
    drive --> fila
    registro -->|"si falló o no había nada nuevo"| fila
    registro --> reglas
    reglas --> excel
```

- **El agente empieza, no n8n.** n8n busca códigos, guarda en Drive, anota y avisa. Así hay un solo horario y nada corre dos veces.
- **La base de datos común** sigue sin decidir ([P-69](../01-contexto/preguntas-abiertas.md)). Hoy el registro es local.

## Varios proveedores y varias cuentas

Tres niveles, siempre los mismos. — Propuesto

| Nivel | Qué dice | Ejemplo |
|---|---|---|
| **Proveedor** | Cómo se entra, cómo se lee su documento y qué completa un mes | Uber |
| **Cuenta** | Un alias, su acceso, su buzón y si está activa o pendiente | Uber, cuenta 2 |
| **Documento** | Tipo, mes, huella, enlace y el ingreso del que salió | Recibo de un viaje |

- **Sumar una cuenta** es una línea en la lista. No se cambia código.
- **Sumar un proveedor** pide tres cosas: por dónde se entra, cómo se lee su documento y qué se espera cada mes.
- **Dos cuentas nunca se mezclan:** proveedor y cuenta van juntos en la carpeta, en el registro y en el control del mes.
- **Si una falla, las demás siguen.**

## La fila que deja n8n al final

Pedido de la responsable del proyecto (2026-12-31): que el mismo flujo registre qué se extrajo, la fecha y la hora. — Explícito · Instalado en el agente el 2026-12-31; la hoja falta crearla en n8n

Una hoja en la carpeta compartida, con dos pestañas unidas por el número de corrida:

| Pestaña | Una fila por | Columnas |
|---|---|---|
| **Ingresos** | Cada vez que se intenta entrar, también si falla | Corrida, fecha, inicio y fin, proveedor, cuenta, quién lo pidió, cómo entró, si se comprobó el acceso, resultado de la extracción, nuevos, repetidos, pendientes, resultado de la entrega y próxima acción |
| **Documentos** | Cada documento, llegue o no a Drive | Documento, corrida, proveedor, cuenta, mes, tipo, referencia, cuándo se extrajo y se entregó, estado, si se creó o ya estaba, referencia de Drive y quién lo comprobó |

- **El agente manda las filas al terminar la entrega.** Van también los ingresos que fallan o no traen nada nuevo. Cada fila tiene su identificador: si algo cambia después, se actualiza la misma.
- **Es la copia para mirar.** La versión que manda es el registro del agente, que también guarda lo que pasa si n8n se cae.
- **Si la hoja falla, el documento se guarda igual** y la fila se envía después, sin repetirla.
- **Nunca lleva** importes, correos, claves ni el número del código.

## La ruta

Es la misma para todas las cuentas. Las líneas punteadas son lo que se escribe en el registro.

```mermaid
flowchart TB
    pedido["Llega el pedido, a mano o por horario"]
    memoria{"¿Falta algo en esta cuenta?"}
    nada["No entrar"]
    entrar["Entrar con el acceso guardado"]
    pide{"¿Qué pide el sitio?"}
    codigo["n8n busca el código en el correo"]
    llego{"¿Llegó a tiempo?"}
    persona["Lo resuelve una persona"]
    bajar["Bajar solo lo que falta"]
    cuadra{"¿El documento es el correcto?"}
    revisar["Dejar por revisar, sin subir"]
    drive["Guardar en Drive y comprobar que llegó igual"]
    registro["Registro de ingresos y documentos"]
    pedido --> memoria
    memoria -->|"no"| nada
    memoria -->|"sí"| entrar
    entrar --> pide
    pide -->|"nada"| bajar
    pide -->|"un código"| codigo
    pide -->|"soy humano"| persona
    codigo --> llego
    llego -->|"sí"| bajar
    llego -->|"no"| persona
    persona --> bajar
    bajar --> cuadra
    cuadra -->|"no"| revisar
    cuadra -->|"sí"| drive
    entrar -.-> registro
    codigo -.-> registro
    bajar -.-> registro
    revisar -.-> registro
    drive -.-> registro
```

**Cuándo para sin insistir:** el sitio rechaza la clave, lleva a una página ajena o la persona no responde. Queda el motivo y sigue la cuenta siguiente.

## Paso a paso

La misma ruta, con quién hace cada paso y en qué estado está. — Propuesto

- **Real:** funciona con cuentas reales de Adobe.
- **Probado:** construido y probado con datos inventados.
- **Falta:** sin construir.

| # | Quién | Qué hace | Si no sale bien | Estado |
|---|---|---|---|---|
| | Horario o persona | Empieza el recorrido, cada día a su hora o por el chat | — | Chat: real. Horario: probado, apagado |
| 1 | Agente | Toma la lista de proveedores y cuentas | — | Real |
| 2 | Registro | Dice qué se hizo ya y qué falta en esa cuenta | Si no falta nada, no se entra | Real |
| 3 | Registro | Abre el ingreso: fecha, hora, cuenta y quién lo pidió | — | Probado |
| 4 | Agente | Abre la página y escribe el acceso guardado | — | Real |
| 5 | Portal | Responde con una pantalla | — | Real |
| 6 | Persona | Marca «soy humano», solo si el sitio lo pide. El agente espera y sigue solo | Se cierra con el motivo | Real |
| 7 | Registro | Si el sitio rechaza la clave, lo anota y avisa. No insiste | Va al 23 | Real |
| 8 | n8n | Si el sitio pide un código, el webhook recibe qué cuenta y a qué hora | Va al 10 | Probado |
| 9 | Correo | n8n busca en el buzón autorizado, solo mensajes de ese proveedor | A los 90 segundos, va al 10 | Probado |
| 10 | Persona | Busca el código y lo escribe | Se cierra con el motivo | Real |
| 11 | n8n | Saca el código y lo envía al agente | — | Probado |
| 12 | Portal | Recibe el código, una sola vez | — | Probado |
| 13 | Registro | Anota quién dio el código, la hora, la demora y si sirvió. Nunca el número | — | Probado |
| 14 | Registro | Si no entró, anota por qué y en qué pantalla quedó | Va al 23 | Probado |
| 15 | Agente | Abre las facturas o recibos y los compara con el registro | — | Real |
| 16 | Agente | Baja solo lo nuevo | — | Real |
| 17 | Persona | Revisa el documento que no cuadra. No se sube | Se vuelve a buscar después | Real |
| 18 | Registro | Anota qué se extrajo: tipo, mes, número y archivo | — | Real |
| 19 | n8n | Ubica la carpeta: proveedor, mes y cuenta | — | Real |
| 20 | Drive | Guarda el PDF, sin reemplazar nada. Si ya estaba, no lo repite | Se reintenta | Real |
| 21 | n8n | Devuelve el enlace | — | Real |
| 22 | Registro | Comprueba que llegó idéntico y guarda el enlace | Anota que no subió y se reintenta | Probado |
| 23 | n8n | Anota en la hoja la fecha, la hora, la cuenta, el resultado y qué se extrajo | La fila se envía después | Falta |
| 24 | Registro | Cierra el ingreso y suma cuántas veces se entró a la cuenta | — | Probado |
| 25 | Agente | Si queda otra cuenta, vuelve al 2. Si no, prepara el Excel y el resumen | — | Probado |
| | Persona | Recibe qué quedó, qué falta y qué hacer | — | Probado |

**La conversación completa,** con los permisos y lo que quedó pendiente, va en [la hoja de cada sesión](orquestacion-del-agente.md#la-traza-de-cada-sesión).

**Una persona solo interviene en cuatro casos:** el sitio pide «soy humano», el código no llegó, el sitio rechazó la clave o un documento no cuadra.

**Los códigos, un flujo por proveedor.** «Finanzas · Códigos de Amazon» está armado, sin publicar. Para Adobe, Uber y los demás es el mismo flujo, con otro remitente y otro buzón: falta crearlos. Si uno falla, los otros siguen.

## El código que llega al correo

El agente pregunta a n8n; n8n nunca llama al equipo del agente. Así no hay que abrirlo a internet.

```mermaid
sequenceDiagram
    participant Portal
    participant Agente
    participant N8n
    participant Correo
    participant Registro
    Portal-->>Agente: Pide un código
    Agente->>Registro: Anota que lo pidió
    Agente->>N8n: Pregunta cada 15 segundos, hasta 90
    N8n->>Correo: Busca solo el remitente de ese proveedor
    Correo-->>N8n: Mensaje posterior al pedido
    N8n-->>Agente: Entrega el código
    Agente->>Portal: Lo escribe una vez
    Agente->>Registro: Anota quién lo entregó y si sirvió
```

**Un flujo por proveedor.** Todos copian el de Amazon y cambian el remitente, el buzón y la clave. Si uno falla o se retira, los demás siguen. — Propuesto

### El código: se registra su uso, no el número

El número vence en minutos y no sirve para seguir el rastro. Guardarlo dejaría una llave de acceso escrita, y el proyecto no guarda claves en ningún registro.

| Se guarda | No se guarda |
|---|---|
| Que el sitio lo pidió, de qué cuenta y a qué hora | El número |
| Quién lo resolvió: n8n, una persona o nadie | El texto del correo |
| De qué buzón salió, con un alias — falta que el flujo lo diga | La dirección del buzón |
| Cuánto tardó y si el sitio lo aceptó | La clave del flujo |
| El número de ejecución de n8n | El contenido de esa ejecución |

## Qué queda escrito de cada ingreso

Una fila por ingreso, también si falla. Todo lo demás se une a ella por su número de corrida. — Confirmado en [`registro.py`](../../agente/integraciones/cuentas/registro.py)

| Pregunta | Dato | Hoy |
|---|---|---|
| ¿Cuándo entró y cuándo terminó? | Inicio y fin | Sí |
| ¿A qué cuenta? | Proveedor y cuenta, sin el correo completo | Sí |
| ¿Quién lo pidió? | La terminal, el chat, el horario o «actualizar todas» | Sí |
| ¿Cómo entró? | Las pantallas que vio, en orden | Sí |
| ¿Pidió código o «soy humano»? | Quién lo resolvió y, si no llegó, el motivo | Sí |
| ¿Cuánto tardó el código y sirvió? | Segundos y resultado | Sí |
| ¿De qué buzón salió el código? | Un alias | **Falta.** Depende de la autorización para leer cada buzón |
| ¿Qué extrajo? | Cuántos documentos nuevos, repetidos y por revisar | Sí |
| ¿De qué ingreso salió cada archivo? | El número de corrida en la factura y en el recibo | Sí |
| ¿Dónde quedó? | El enlace de Drive, tras comprobar que llegó idéntico | Sí |
| ¿Cómo terminó? | Un estado con nombre, qué pasó y qué hacer | Sí |
| Si se cayó, ¿dónde? | La última pantalla y la clase de error, sin copiar su texto | Sí |
| ¿Cuántas veces se entró a cada cuenta? | Un resumen por cuenta: corridas, visitas, autenticaciones y accesos, cada uno por separado | Sí. De lo anterior al 2026-12-31 dice «sin dato» |

### Una corrida no es un acceso

Desde el 2026-12-31 cada cosa se anota por separado, con su hora. — Confirmado en [`hechos.py`](../../agente/integraciones/cuentas/hechos.py) · Probado con datos inventados

| Qué pasó | Visitas | Autenticaciones | Accesos |
|---|---|---|---|
| Falló antes de abrir la página | 0 | 0 | 0 |
| La sesión seguía abierta | 1 | 0 | 1 |
| El sitio rechazó la clave | 1 | 1 | 0 |
| Entró y bajó diez documentos | 1 | 1 | 1 |
| Entró, y después se cayó Drive | 1 | 1 | 1 |
| Solo se revisó que todo funcione | 0 | 0 | 0 |

**Un acceso está confirmado si se sabe de quién es la sesión:** porque se escribió la clave de esa cuenta o porque la página muestra su correo. Si no, queda «sin comprobar». En Adobe y Amazon falta confirmar en qué parte de la página se lee.

## Si algo deja de funcionar

Pedido de la responsable del proyecto (2026-12-31): que quede en el registro y que el agente vea que pasó por esa razón. — Explícito · Construido y probado con datos inventados

| Qué falla | Qué queda escrito |
|---|---|
| La página tarda, se corta internet, falta espacio o un permiso | Esa causa, la última pantalla y qué hacer |
| Un error que nadie esperaba | La clase de error. El agente no inventa la causa |
| El sitio rechaza la clave o el código | Cuál de los dos y qué hacer |
| Se bajó, pero no subió a Drive | Cuántos documentos quedaron en el equipo |
| El Excel no se actualizó | Que sigue el anterior y por qué |
| n8n no responde al pedir el código | Que hay que escribirlo a mano y revisar n8n |
| Había otra corrida en curso | Que no se entró |
| Falla LifeMiles o la preparación de un reporte | El motivo, sin el texto del error |

- **El agente lo sabe antes de responder:** recibe las cuentas que no funcionaron la última vez, con cuántos fallos seguidos llevan, qué pasó, qué hacer y cuándo entraron bien por última vez.
- **Una persona lo ve en la terminal,** con [una orden](operacion-desde-la-terminal.md).
- **Lo que no cubre:** si el equipo o el servicio están apagados, nadie escribe. El agente dice entonces que no pudo leer el registro.

## Si se corta a mitad de una entrega

Cada documento se anota antes de enviarlo. Al volver, el agente mira en qué quedó y sigue desde ahí. — Instalado el 2026-12-31

```mermaid
stateDiagram-v2
    state "Por enviar" as porEnviar
    state "Enviando" as enviando
    state "Confirmada" as confirmada
    state "Por verificar" as porVerificar
    state "En conflicto" as conflicto
    state "Fallida" as fallida
    [*] --> porEnviar
    porEnviar --> enviando: Se anota y se envía
    enviando --> confirmada: Drive tiene lo mismo
    enviando --> porVerificar: Se perdió la respuesta
    enviando --> conflicto: Hay otro con ese nombre
    enviando --> fallida: No salió del equipo
    porVerificar --> confirmada: Se encontró en Drive
    porVerificar --> enviando: No estaba en Drive
    fallida --> enviando: Se reintenta
    conflicto --> enviando: Una persona lo resolvió
    confirmada --> [*]
```

- **Con el documento en el equipo no se vuelve a entrar** a la cuenta.
- **El horario insiste cinco veces como máximo.** Después espera a una persona.
- **Si solo falla la hoja de seguimiento,** se repite solo la hoja.

## La memoria

- **Lo que pasó se responde con el registro,** nunca con lo que el modelo de lenguaje recuerde.
- **Antes de entrar se pregunta qué falta.** Si no falta nada, no se entra.
- **Si se corta, retoma** donde quedó, sin repetir documentos. — Probado con datos inventados
- **Una lección nueva la aprueba una persona** antes de que el agente la use.

El detalle de las tres memorias está en [el agente en un servidor](agente-en-servidor.md#las-tres-memorias).

## Cuenta por cuenta

| Proveedor | Entrar | Código | Qué extrae | Dónde queda |
|---|---|---|---|---|
| **Adobe** | Funciona con cuentas reales | Una persona | Factura y recibo de cada mes | Drive, por mes y cuenta |
| **Amazon** | Construido; falta la primera corrida real | n8n. El flujo espera su credencial | Pedidos, con sus líneas y su factura | Drive, en una carpeta general |
| **Uber** | Por decidir: cuenta de empresa con su integración, o los recibos que llegan al correo ([lo que se sabe](../02-entendimiento/cuentas/uber.md)) | Por confirmar | Recibo de cada viaje | Drive, con el mismo orden |
| **LifeMiles** | Construido, solo lectura | Una persona | Movimientos de millas | Memoria propia, que todavía no distingue la cuenta. Su resultado va a la bitácora, no al resumen por cuenta |

## Lo que hay que corregir antes de sumar otro proveedor

| Hoy | Riesgo | Cambio propuesto |
|---|---|---|
| El control mensual usa cuenta y mes como llave, sin el proveedor ([`registro.py`](../../agente/integraciones/cuentas/registro.py)) | Dos proveedores con el mismo nombre de cuenta se pisan. Con Adobe solo no pasa | **Hecho en una copia.** La migración conserva todo y se puede revertir. Aplicarla al registro real necesita autorización |
| El [flujo que ordena por mes y cuenta](../../agente/integraciones/n8n/README.md) acepta únicamente Adobe | Amazon va a otra carpeta, sin ese orden | **Preparado:** en el flujo propuesto cada destino tiene su carpeta y sus documentos. Falta decidir la carpeta de Amazon |
| La entrega da por hecho una factura y un recibo por mes | En Amazon hay muchos pedidos por mes, y no se sabe si se pedirá recibo | Definir qué documentos completan el mes de cada proveedor |

## En qué orden se construye

Primero con datos inventados y con su prueba. — Propuesto

| Orden | Qué | Se da por hecho cuando |
|---|---|---|
| 1 — **hecho** con datos inventados | Completar el rastro: quién pidió, por qué falló, detalle del código y resumen por cuenta | De un archivo de Drive se llega a quién lo pidió, y nada de lo escrito trae el número del código |
| 2 — **hecho**, instalado el 2026-12-31 | Los tres niveles: proveedor, cuenta y documento, en la lista, el control del mes y Drive | Dos proveedores con la misma cuenta y mes conviven, y lo de Adobe sigue igual |
| 3 — **hecho** en una copia, sin crear en n8n | La fila que deja n8n al final | Un ingreso bueno, uno sin novedades y uno que falla dejan su fila; repetir no la duplica |
| 4 | Amazon en el mismo orden de Drive, y su primera corrida real con pocos días | La persona compara lo bajado con la página |
| 5 | Uber | Está decidida la vía y se conocen las cuentas |
| 6 | Código por n8n para otro proveedor | Hay autorización del buzón, y si n8n falla la persona puede seguir |
| 7 | Mudarlo al servidor | Pasa las [tres pruebas](agente-en-servidor.md#las-tres-pruebas-para-darlo-por-bueno) |

## Qué falta decidir

- [ ] **Gerencia y titular de cada correo:** autorizar que n8n lea el buzón donde llega cada código, y solo ese remitente ([P-11](../01-contexto/preguntas-abiertas.md)). El documento de [acceso por cuenta](acceso-del-agente.md) lo prohibía; el flujo de Amazon ya se construyó por decisión de la responsable del proyecto. Falta alinear la regla.
- [ ] **Project Manager:** a qué correo llega el código de cada cuenta.
- [ ] **Project Manager:** qué documentos completan un mes en Amazon.
- [ ] **Project Manager:** cuáles son las cuentas de Uber, si son personales o de empresa, y a qué correo llegan sus recibos.
- [ ] **Gerencia:** si se abre la cuenta empresarial de Uber que propuso.
- [ ] **Tecnología:** servidor, gestor de claves y continuidad de n8n ([P-61](../01-contexto/preguntas-abiertas.md)).
- [ ] **Responsable del proyecto:** por cuánto tiempo se guarda el registro.

La comprobación «soy humano» la pasa siempre una persona. El horario sigue apagado hasta que la responsable del proyecto lo autorice.
