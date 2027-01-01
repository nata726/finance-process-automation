---
tipo: diseño
estado: borrador
fecha: 2026-12-31
vigencia: vigente
---

# La orquestación del agente: cada herramienta y la traza de cada sesión

Reúne en un solo lugar qué puede hacer el agente, a quién llama en cada caso, dónde se detiene a pedir permiso y qué deja escrito. Lo pidió la responsable del proyecto el 2026-12-31. — Explícito

**Fuente:** el código de [`agente/nucleo/`](../../agente/nucleo/README.md). El agente se llama desde `agente.py`, y sus herramientas están en `agente/herramientas/`, un archivo por tema. Una prueba automática compara este documento con el código: si aparece una herramienta nueva o cambia un permiso, la prueba falla hasta que se actualice aquí.

**Validación:** pendiente del Project Manager y de la contraparte técnica.

## Cómo trabaja, de principio a fin

```mermaid
flowchart TB
    persona["Una persona escribe en el chat"]
    bitacora["Lee la bitácora: qué pasó y qué falta"]
    plan["Escribe su plan y abre la guía del reporte"]
    elegir["Elige una herramienta"]
    permiso{"¿Necesita permiso?"}
    decide{"¿La persona aprueba?"}
    servicio["El servicio hace el trabajo con reglas fijas"]
    cuenta["Entra a la cuenta, extrae y guarda"]
    queda{"¿Queda otro paso?"}
    responde["Responde: qué quedó, qué falta y qué hacer"]
    traza[("Hoja de la sesión")]
    persona --> bitacora
    bitacora --> plan
    plan --> elegir
    elegir --> permiso
    permiso -->|"no"| servicio
    permiso -->|"sí"| decide
    decide -->|"sí"| servicio
    decide -->|"no"| queda
    servicio -->|"si hace falta"| cuenta
    servicio --> queda
    cuenta --> queda
    queda -->|"sí"| elegir
    queda -->|"no"| responde
    persona -.-> traza
    elegir -.-> traza
    decide -.-> traza
    servicio -.-> traza
    cuenta -.-> traza
    responde -.-> traza
```

- **El agente decide qué pedir. El servicio decide cómo se hace.** Las reglas, los controles y las cifras están en el servicio, siempre iguales.
- **La traza la escribe el código.** El agente no puede olvidarla ni contarla distinto.
- **El detalle de una cuenta,** con sus 25 pasos, está en [el recorrido de una cuenta](recorrido-de-una-cuenta.md).

## Las herramientas

«Permiso» dice si se detiene hasta que una persona apruebe. «Directo»: corre sin pausa cuando una persona lo pide en su conversación; si el pedido viene del supervisor, de n8n o de otro programa, se detiene. Ninguna devuelve claves ni códigos. — Confirmado (código)

### Los reportes del Gerente

| Herramienta | Qué hace | A quién llama | Qué no hace | Permiso |
|---|---|---|---|---|
| `ver_reportes` | Dice cómo va cada reporte, qué falta y quién lo resuelve | Catálogo y servicio | No calcula ninguno | No |
| `preparar_reporte` | Lleva un reporte de la fuente al Excel por revisar | Servicio | Hoy solo recibos. No lo aprueba | No |
| `ver_corrida` | Muestra en qué paso va la preparación y qué control no pasó | Servicio | Solo lee | No |
| `decidir_reporte` | Anota si la persona lo aprobó o lo rechazó | Servicio | No escribe en ningún libro. Si los datos cambiaron, no vale | **Sí** |
| `ver_recibos_pendientes` | Cuenta los cargos sin recibo por titular | Servicio | Sin nombres ni importes en el chat | No |
| `ver_reporte_gastos` | Cuenta los gastos entre dos fechas | Servicio | Sin importes ni comercios | No |

### Entrar a las cuentas y guardar

| Herramienta | Qué hace | A quién llama | Qué no hace | Permiso |
|---|---|---|---|---|
| `obtener_facturas` | Entra a una cuenta de Adobe o Amazon, o a todas las de la lista, y baja lo que falta | Servicio, portal y n8n | No entra a una cuenta que ya está al día, no repite lo ya bajado ni insiste si el sitio lo frena | Directo |
| `entregar_a_drive` | Completa la factura y el recibo pendientes en la carpeta compartida | Servicio, portal y n8n | No reemplaza ni pide meses nuevos | Directo |
| `actualizar_cuentas` | Actualiza todas las cuentas en un solo pedido: Adobe, Amazon y LifeMiles | Servicio, portales y n8n | Si una falla, sigue con las demás | Directo |
| `ver_cuentas` | Dice cómo está cada cuenta y qué meses faltan | Servicio | No entra a la cuenta | No |
| `ver_facturas` | Lista las facturas ya bajadas | Servicio | Sin importes | No |
| `ver_pedidos_amazon` | Muestra los pedidos bajados y con qué cargo se unen | Servicio | No escribe en el inventario | No |

### Unir cargos con facturas

| Herramienta | Qué hace | A quién llama | Qué no hace | Permiso |
|---|---|---|---|---|
| `ver_cruce_facturas` | Propone de qué factura es cada cargo | Servicio | Una propuesta sigue pendiente | No |
| `confirmar_cruce_facturas` | Da por buenas las parejas que la persona vio | Servicio | No toca las dudosas ni el módulo de gastos | **Sí** |
| `rechazar_pareja_factura` | Descarta una pareja, con su motivo | Servicio | No la vuelve a proponer si no cambia | **Sí** |
| `ver_comprobantes` | Dice qué comprobantes llegaron por correo y si están en el ERP | Servicio | Sin importes | No |

### Puntos y millas

| Herramienta | Qué hace | A quién llama | Qué no hace | Permiso |
|---|---|---|---|---|
| `revisar_millas` | Entra a LifeMiles, lee la actividad y compara los vuelos | Servicio y portal | Solo LifeMiles | Directo |
| `avisar_sesion_lista` | Avisa que la persona ya escribió el código y sigue | Servicio | No recibe el código | No |
| `movimientos_millas` | Lee los movimientos ya guardados | Memoria de millas | No entra a la cuenta | No |
| `exportar_millas` | Deja las millas en CSV y Excel | Memoria de millas y n8n | No cambia cifras | No |
| `subir_millas_a_drive` | Deja los movimientos de LifeMiles en la carpeta compartida, por mes y persona | Memoria de millas, servicio y n8n | No entra a la cuenta, no reemplaza ni repite | Directo |
| `revisar_aadvantage` | Revisa la actividad que copió la persona | Servicio | Nunca abre el sitio de la aerolínea | No |

### QuickBooks

| Herramienta | Qué hace | A quién llama | Qué no hace | Permiso |
|---|---|---|---|---|
| `ver_quickbooks` | Lee cuántas cuentas y movimientos sin categoría hay | Servicio y QuickBooks | Solo lee. Hoy, la compañía de prueba | No |
| `ver_categorias_quickbooks` | Muestra el lote de categorías | Servicio | Solo lee. En pausa | No |
| `preparar_categorias_quickbooks` | Prepara el lote de una semana | Servicio | No escribe en QuickBooks. En pausa | **Sí** |

### Vigilar y explicar

| Herramienta | Qué hace | A quién llama | Qué no hace | Permiso |
|---|---|---|---|---|
| `ver_novedades` | Lee la bitácora: qué pasó, qué falló y qué hacer | Servicio | Solo lee | No |
| `ver_actividad` | Dice a qué cuentas se entró, qué falta y desde dónde se sigue | Servicio | Solo lee. Una corrida no cuenta como acceso | No |
| `informe_operativo` | Resume cómo va todo hoy | Supervisor y servicio | Solo lee | No |
| `revisar_salud` | Comprueba servicio, correo, avisos y trabajos colgados | Supervisor | No repara nada | No |
| `estado_finanzas` | Dice qué está habilitado y qué falta | Servicio | Solo lee | No |
| `listar_trabajos` | Lista los últimos trabajos | Servicio | Solo lee | No |
| `ver_trabajo` | Muestra un trabajo por su identificador | Servicio | Solo lee | No |
| `verificar_correos` | Compara los correos de la etiqueta con los procesados | Supervisor | No abre los correos | No |
| `ver_actividad_n8n` | Muestra lo que n8n contó | Servicio | Solo lee | No |
| `ver_eventos` | Muestra los errores de n8n | Servicio | Solo lee | No |
| `ordenar_a_n8n` | Le pide a n8n leer el correo, avisar o reenviar | n8n | Solo esas tres órdenes | **Sí** |
| `leer_extracto_con_modelo` | Lee un extracto de un banco sin reglas fijas | Servicio y modelo de lenguaje | Apagada hasta la autorización de P-03. El servicio controla los saldos | **Sí** |

**Además** escribe su plan, abre las guías de cada reporte, propone lecciones y le encarga las millas a un subagente. No puede aprobar sus propias lecciones ni cambiar las guías. — Confirmado (código)

**Falta en la orquestación:** la lectura del ERP, Uber y la fila que deja n8n al final. No tienen herramienta todavía. — Pendiente

## La traza de cada sesión

Una sesión es una conversación. Cada una deja una hoja que se actualiza con cada paso, también si se corta. — Probado (datos inventados)

| Parte | Qué dice |
|---|---|
| 1. Qué se pidió | Cada mensaje de la persona, con su hora |
| 2. El plan | Los pasos que se propuso y cuáles completó |
| 3. Qué hizo, paso a paso | Hora, quién, qué herramienta, con qué, resultado y demora |
| 4. Qué pasó dentro de las cuentas | Cada pantalla, si hubo código, qué bajó y qué falló |
| 5. Qué decidió la persona | Cada permiso: aprobado, no aprobado o en espera |
| 6. Archivos que dejó | La ruta de cada Excel, CSV o PDF |
| 7. Qué quedó pendiente | Lo que falló, lo que espera a alguien y lo que sigue en curso |
| 8. Qué respondió | La respuesta final |

**Qué no guarda.** Tapa correos, enlaces, importes y códigos. No guarda la respuesta cruda de las herramientas ni el texto de un error, solo su clase. Una clave escrita en el chat no siempre se puede reconocer: las claves nunca se escriben ahí.

**Cuánto cubre.** Lo que hace el agente en una conversación. Lo que lanza el horario sin conversación queda en el registro de las cuentas, y el agente lo lee en la bitácora.

### Dónde se guarda

| Qué | Dónde | Se versiona |
|---|---|---|
| Este documento | `docs/05-orquestacion/` | Sí |
| Las sesiones reales | `Documentos/Finanzas/Agente/sesiones/<día>/`, en el equipo que corre el agente | No |
| Las sesiones de práctica | `agente/salidas/practica/sesiones/<día>/` | No |

- **Fuera del repositorio** porque es público y una sesión real nombra cuentas y archivos.
- **Práctica y real nunca se mezclan:** van a carpetas distintas.
- **Con el servidor de la empresa,** la carpeta pasa a él, con copia de seguridad. — Propuesto
- **Por decidir:** cuánto tiempo se guardan y quién más las puede leer.
