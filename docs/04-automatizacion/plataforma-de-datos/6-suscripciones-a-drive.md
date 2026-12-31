---
tipo: diseno
estado: propuesto
fecha: 2026-12-30
vigencia: vigente
---

# Facturas y recibos de suscripciones, en Drive

**Estado:** en uso, con la primera entrega real hecha y pendientes por cerrar · **Fecha:** 2026-12-30 · Parte de la [plataforma de datos](README.md) · **Validación:** pendiente del Project Manager

Cómo llegan la factura y el recibo de cada cuenta de Adobe a la carpeta compartida de Finanzas, sin repetir ninguno.

## Qué se pidió

Pedido del Project Manager en la [sesión del 2026-12-30](../../02-entendimiento/sesiones/2026-12-30-suscripciones-y-quickbooks.md), contrastado con la transcripción. **Para qué:** encontrar un cargo de Adobe que no sabe de qué cuenta es [13:52]. La factura trae el detalle y el recibo, la tarjeta con que se pagó [17:49–18:05].

| Pedido | Etiqueta |
|---|---|
| Dos documentos por cuenta y mes: la factura y el recibo | Explícito [14:40–15:10] |
| Por ahora, todo noviembre y todo diciembre de 2026 | Explícito [22:04] |
| En la carpeta que compartió, por proveedor, mes y cuenta. En la sesión se dijo «por usuario y mes» [20:21]; el orden lo definió después la responsable del proyecto | Explícito |
| Los dos documentos son obligatorios: la factura con «Descargar PDF» y el recibo con «Ver recibo», de la misma fila | Explícito (responsable del proyecto, con la pantalla real) |
| La carpeta lleva el nombre de la cuenta | Explícito (responsable del proyecto) |
| Se empieza con las ocho cuentas que funcionan; dos quedan pendientes | Explícito (responsable del proyecto) |
| El agente recuerda lo que bajó y no lo repite, salvo que una persona lo pida | Explícito (responsable del proyecto) |
| Listos el mismo 2026-12-30 | Explícito [22:10] |
| Nombre exacto de los archivos | Por confirmar |

```
Carpeta compartida
└── Adobe
    └── 2026-11
        └── Nombre de la cuenta
            ├── Factura-<número>.pdf
            └── Recibo-<número>.pdf
```

## El proceso

Una cuenta a la vez, de principio a fin. Si una falla, queda anotado el motivo y sigue la siguiente.

```mermaid
flowchart TB
    pedido["La persona pide los meses"]
    drive{"¿Se puede guardar en Drive?"}
    alto["Parar sin entrar a ninguna cuenta"]
    memoria{"¿Falta algo de esta cuenta?"}
    entrar["Entrar a la cuenta"]
    factura["Bajar la factura que falta"]
    recibo["Bajar su recibo"]
    cuadra{"¿El recibo es de esa factura?"}
    revisar["Dejar por revisar, sin subir"]
    subir["Guardar en Drive"]
    anotar["Anotar el estado"]
    otra{"¿Queda otra cuenta?"}
    cierre["Actualizar el Excel y el resumen"]
    pedido --> drive
    drive -->|"no"| alto
    drive -->|"sí"| memoria
    memoria -->|"no"| anotar
    memoria -->|"sí"| entrar
    entrar --> factura
    factura --> recibo
    recibo --> cuadra
    cuadra -->|"no"| revisar
    cuadra -->|"sí"| subir
    revisar --> anotar
    subir --> anotar
    anotar --> otra
    otra -->|"sí"| memoria
    otra -->|"no"| cierre
```

## El recorrido automático

**Estado:** construido y probado con datos inventados. El horario está apagado: encenderlo necesita la autorización de la responsable del proyecto.

```mermaid
flowchart TB
    hora["Cada día, a la hora fijada"]
    chat["O la persona lo pide en el chat"]
    leer["Leer el registro: qué está y qué no"]
    falta{"¿Falta algo?"}
    nada["No entrar a ninguna cuenta"]
    clave{"¿El sitio ya rechazó la clave?"}
    corregir["Avisar: la persona corrige la clave"]
    entrar["Entrar solo a esa cuenta"]
    pide{"¿El sitio pide una comprobación?"}
    persona["La persona la completa en la ventana"]
    bajar["Bajar la factura y su recibo"]
    cuadra{"¿Está todo y cuadra?"}
    subir["Guardar en Drive, por mes y cuenta"]
    pendiente["Dejar pendiente, con el motivo"]
    registrar["Registrar el resultado y actualizar el Excel"]
    hora --> leer
    chat --> leer
    leer --> falta
    falta -->|"no"| nada
    falta -->|"sí"| clave
    clave -->|"sí"| corregir
    clave -->|"no"| entrar
    entrar --> pide
    pide -->|"sí"| persona
    pide -->|"no"| bajar
    persona --> bajar
    bajar --> cuadra
    cuadra -->|"sí"| subir
    cuadra -->|"no"| pendiente
    subir --> registrar
    pendiente --> registrar
    corregir --> registrar
```

- Busca solo los meses que alguien ya pidió. No agrega meses nuevos.
- Con el horario, cada cuenta se intenta una vez al día. Lo que quede pendiente se busca al día siguiente.
- Necesita el equipo y el servicio encendidos. La comprobación «soy humano» y los códigos los completa la persona.

## Los datos

| Qué | Dónde queda |
|---|---|
| Los PDF | En el equipo y en la carpeta compartida |
| Qué se bajó, su huella, su enlace y en qué estado va | Registro local del agente; es su memoria entre una corrida y otra |
| La lista de cuentas y la dirección del flujo | Archivos locales, sin versionar |
| El resultado por factura, con fecha de pago, total y terminación de la tarjeta | Hoja «Entrega» de `Facturas.xlsx`, solo en el equipo. Sirve para buscar un cargo. Lo que el recibo no dice con claridad queda vacío |

## La bitácora

Pedido de la responsable del proyecto (2026-12-30): que cada aviso quede registrado, para que el agente sepa qué pasó. — Explícito

- Cada aviso de una corrida se guarda en el registro local con su hora, cuenta, mes y tipo: `empezo`, `aviso`, `listo`, `falta`, `fallo` o `necesita_persona`.
- Solo se agrega. Si una cuenta falla y después sale bien, quedan las dos cosas.
- Antes de guardar se tapan correos, enlaces, importes y códigos. Las contraseñas no pasan por ahí.
- Los avisos de n8n se juntan al leer, sin copiarlos.
- Cada fallo dice qué pasó y qué hacer, también si falla Drive, el Excel o n8n. [Qué se registra](../../05-orquestacion/recorrido-de-una-cuenta.md#si-algo-deja-de-funcionar).
- El agente recibe, antes de cada respuesta, lo pendiente, las cuentas que no funcionaron la última vez y las últimas diez novedades. Puede ver más atrás. Son datos, no instrucciones.
- Una persona la ve en la hoja «Bitácora» de `Facturas.xlsx` o en la terminal.
- Si no se puede escribir, la entrega sigue.

## Las reglas

| # | Si… | Entonces… |
|---|---|---|
| 1 | La factura tiene fecha de un mes | Va a la carpeta de ese mes, y su recibo con ella |
| 2 | El documento ya está bajado | No se baja otra vez |
| 3 | El mismo archivo ya está en su carpeta | No se sube otra vez; se usa ese enlace |
| 4 | El recibo no trae el número de la factura, ni su pedido junto con su fecha; o el total no coincide; o ese archivo ya es el recibo de otra factura | No se sube: «por revisar» |
| 5 | No aparece el recibo o Adobe lo tiene desactivado | Se sube la factura, el recibo queda en «falta» y se busca en la siguiente corrida |
| 6 | Todavía no llega el día de cobro de la cuenta | «Aún no toca»; no se entra |
| 7 | Una persona pide bajar algo de nuevo | Se baja. En Drive no se reemplaza nada |
| 8 | La factura y el recibo de un mes están en Drive | Solo entonces ese mes está «completo» |

**Por qué la fecha.** En la pantalla real, los meses de una cuenta comparten el número de pedido y casi siempre el valor. Con esos dos datos, el recibo de noviembre pasaría como el de diciembre. Si el recibo no trae el número de la factura, su primera fecha tiene que ser la de la factura o hasta tres días después.

Adobe ofrece el recibo aparte de la factura y solo para pagos en línea. El recibo prueba el pago; no reemplaza la factura.

## El control

- El flujo de n8n solo agrega: no borra, no mueve y no reemplaza.
- Solo acepta PDF con nombre, mes y cuenta en el formato esperado, y con una clave propia.
- Las contraseñas y la clave viven en el llavero del equipo.
- Los códigos y las comprobaciones «soy humano» los resuelve una persona en la ventana.
- No hay horario encendido. La revisión diaria está construida y espera una autorización.

## Qué está comprobado

| Qué | Resultado |
|---|---|
| Pruebas con datos inventados: recibo en sus distintas formas, recibo ajeno, recibo de otro mes con el mismo pedido y valor, recibo desactivado, mes sin recibo, dos corridas seguidas | Pasan |
| La cuenta de n8n puede guardar en la carpeta compartida | Comprobado el 2026-12-30, sin escribir nada |
| El recorrido del flujo que crea carpetas y guarda | Comprobado con respuestas simuladas de Drive |
| Los botones de la pantalla real | Vistos en capturas: cada fila tiene «Descargar PDF» y «Ver recibo»; en las filas viejas el recibo está desactivado |
| «Ver recibo» en la página real | Funciona: los recibos bajados pasaron la comprobación y traen la tarjeta y la fecha de pago |
| La primera entrega real, 2026-12-30 | Las ocho cuentas activas quedaron al día. La octava necesitó dos arreglos, porque tiene una sola factura y otra distribución; el segundo funcionó en la cuenta real |

## Qué falta

- [x] Responsable del proyecto: crear la clave del flujo y su credencial en n8n; el flujo ya está publicado.
- [x] Responsable del proyecto: la primera corrida con una cuenta y luego con las demás.
- [x] Responsable del proyecto: repetir la corrida para la cuenta de una sola factura.
- [ ] Responsable del proyecto: desde el 2027-01-01, diciembre de tres cuentas que cobran el último día del mes.
- [ ] Definir dónde sigue n8n: la prueba vence cerca de esa fecha.
- [ ] Project Manager: la clave correcta de una cuenta, y cómo entrar a la que usa el acceso de un tercero.
- [ ] Project Manager: validar la carpeta y qué hacer con un pago sin recibo (P-75).
- [ ] Definir quién traspasa la propiedad de los archivos y cuándo (P-76).
- [x] Pedir la entrega desde el chat, con permiso. **Por confirmar:** el primer uso real.
- [ ] Encender la revisión diaria, con autorización.

Los comandos están en la [guía de la terminal](../../05-orquestacion/operacion-desde-la-terminal.md#nivel-c--cuentas-reales).
