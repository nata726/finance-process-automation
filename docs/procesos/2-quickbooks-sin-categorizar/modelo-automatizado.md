---
tipo: diseno
estado: propuesto
fecha: 2026-12-29
vigencia: vigente
---

# QuickBooks sin categorizar: modelo automatizado

**Estado:** propuesto · **Fecha:** 2026-12-29, ajustado el 2026-12-30 con la lectura del ERP · **Validación:** pendiente del Project Manager

Cómo saldría este reporte con la [plataforma de datos](../../04-automatizacion/plataforma-de-datos/README.md). Parte del [modelo de hoy](2-modelo.md). Las tablas están en la [lista única](../../04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md#lista-de-tablas).

**Alcance:** solo el reporte de los lunes, de lectura. Escribir categorías en QuickBooks queda para después.

## 1. Qué pregunta responde

«How many uncategorized QB transactions by company as of today»: cuántas transacciones sin categorizar tiene cada compañía. **Explícito.** Se entrega cada lunes.

Falta que el Gerente defina qué es «sin categorizar» (G-2.1). Puede ser:

- lo que está en la bandeja **Pending**, que es lo que se cuenta hoy;
- lo ya asentado en cuentas «Uncategorized».

**Es la primera respuesta que hace falta**, porque decide la vía.

## 2. De dónde sale

**El recuento.** La API contable **no entrega** la bandeja Pending (P-51). Estas son las vías:

| Vía | Qué da | Límite |
|---|---|---|
| **Una persona con sesión**, que consulta o exporta Pending, y el sistema lee el resultado | El recuento real. Es la única que se ha visto funcionar, en su forma de lectura en pantalla | Depende de una persona cada lunes, y necesita un suplente. Qué trae la exportación: Por confirmar |
| **Conector oficial del proveedor** para asistentes | Llegaría a los pendientes, solo en compañías de Estados Unidos | Hoy funciona dentro del asistente (P-51). Falta probar si entrega el recuento y los avisos en una corrida programada. Pasa datos a un tercero (P-03) |
| **MCP del proveedor**, en beta | Resultados, balance, cuentas por pagar y ventas. **No da el recuento** | Sin herramienta para la bandeja ni para contar lo que no tiene categoría ([análisis](conexion-quickbooks/5-mcp-del-proveedor.md)) |
| **Deducir:** cargos del ERP que no están en QuickBooks | Una aproximación | No es el recuento de Pending y hoy cubriría solo la compañía principal |
| **API contable** | Lo ya asentado sin categoría. La [conexión](conexion-quickbooks/README.md) ya lee la compañía de prueba del proveedor; falta la primera compañía real | Solo sirve si el Gerente elige esa definición |

Un navegador automático con la cuenta de una persona **no** es una vía por defecto: las condiciones del proveedor restringen ese uso.

**La categoría sugerida**, por compañía:

| Compañía | Fuente | Estado |
|---|---|---|
| Inflight Solutions LLC | Módulo de gastos, por la lectura del ERP | La lectura ya trae la categoría; falta el acceso de servicio (P-74) |
| 36Land Consulting, IFS International Properties, Palduro Group | Excel 36PP, columna `Category` | Explícito; se actualiza por mes, no cada lunes |
| Raskin WW | Excel 36PP, según la guía | Por confirmar que tenga filas al día |
| Grupo Somos | Su propio Excel | No se ha visto (PM-2.2) |

### Qué aporta el ERP a este reporte

**Solo la categoría sugerida, y solo en la compañía principal.** El recuento sale de QuickBooks.

- **Es la categoría que propone el ERP,** no la que decidió una persona. En la muestra de desarrollo la traía poco más de la mitad de los gastos. — Explícito (lectura)
- **Sin categoría en el ERP, el pendiente queda «sin fuente».** El sistema no la inventa.
- **Cómo se encuentra el gasto:** misma tarjeta, mismo importe y fecha cercana, y que sea el único. El comercio solo ayuda a revisar: los dos sistemas lo escriben distinto y la lectura no deja buscarlo (P-74). El margen de días está Por confirmar.
- **Una compañía sin gastos en el ERP** se muestra «sin fuente», no «sin categoría».

Los campos están en la [tabla común](../../04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md#qué-llena-la-lectura-del-erp).

## 3. Qué se guarda como original

- **De cada cuenta:** nombre literal, recuento de la lista, recuento de Pending, aviso y última descarga.
- **De cada pendiente,** si la vía lo entrega: fecha, descripción, importe con signo y la categoría que sugiere QuickBooks.
- **De la fuente de categoría:** la fila completa, el archivo y su fecha.
- **De la lectura:** compañía, vía usada, hora y quién la hizo.

## 4. Cómo se normaliza y con qué identificador

- **Compañía:** un código propio y el nombre que usa cada sistema. La principal sale dos veces en el selector y se cuenta una.
- **Dueña de la cuenta y compañía imputada** son dos campos [36PP L72, L108]. El reporte cuenta por la compañía de QuickBooks.
- **Recuento, con tres valores:** número leído, **cero verificado** y **sin dato desde [fecha]**. Hoy se usan «clear», «Clear» y el blanco.
- **Conexión:** al día, error 324, error 105 o no leída.
- **Categoría:** la del módulo llega por su nombre; el código está en el catálogo de categorías del ERP. La de 36PP es texto sin código; falta su equivalencia con QuickBooks.

**Identificador.** No se ha visto uno estable en Pending. Por eso lo que se publica es el **recuento por compañía, cuenta, mes y corte**, en `finance.account_snapshots`: no necesita emparejar filas entre semanas. Si la vía entrega cada pendiente, va a `finance.pending_transactions` con su categoría sugerida. Dos filas idénticas cuentan como dos.

## 5. Qué decide el sistema y qué decide una persona

```mermaid
flowchart TB
    cuenta["Leer una cuenta"]
    leida{"¿Se pudo leer?"}
    noLeida["Publicar no leída"]
    aviso{"¿Tiene aviso de conexión?"}
    visibles{"¿Hay pendientes a la vista?"}
    normal["Publicar el recuento"]
    incompleto["Publicar visible e incompleto"]
    sinDato["Publicar sin dato desde la descarga"]
    gerente["Proponer aviso al Gerente"]
    cuenta --> leida
    leida -->|"No"| noLeida
    leida -->|"Sí"| aviso
    aviso -->|"No"| normal
    aviso -->|"Sí"| visibles
    visibles -->|"Sí"| incompleto
    visibles -->|"No"| sinDato
    incompleto --> gerente
    sinDato --> gerente
```

**El sistema:**

- comprueba que estén las seis compañías y todas sus cuentas, también las que están en cero, sea quien sea que las lea;
- con aviso, **nunca** escribe «cero» ni «clear»;
- el número visible de una cuenta con aviso se muestra, y el total se rotula **parcial**;
- busca la categoría en la fuente de cada compañía. Si no hay fuente escrita, pone «sin fuente»;
- si hay varios gastos posibles, no elige;
- si QuickBooks sugiere otra categoría, muestra las dos.

El error 324 pide reconectar. El 105 es un problema temporal, sin acción pedida ([modelo de hoy](2-modelo.md)). Volver a mirarlo antes de enviar es **Propuesto**.

**Las personas:**

| Quién | Qué decide |
|---|---|
| Gerente | La definición, la hora, el formato y la reconexión del banco |
| Project Manager | Las filas por revisar y el envío |
| Contador externo | Categorizar y publicar. Queda fuera de este reporte |

## 6. Qué reporte alimenta

`reporting.vw_uncategorized_qb` → hoja `02_QB_Uncategorized`.

- **Resumen por compañía:** pendientes a la vista, cuentas esperadas, leídas y con aviso, y estado: al día, parcial o sin dato.
- **Detalle por cuenta y mes:** pendientes, conexión, última descarga y nota.
- **Categorías sugeridas:** una fila por pendiente, con comercio, categoría, fuente y si es firme o está por revisar. Sin importes, como hoy.
- **Cuentas por reconectar:** lista aparte, con la fecha de cada una.
- **Encabezado:** definición aplicada, hora de corte y vía usada.

«A hoy» significa, en la práctica, la última descarga nocturna del banco.

## 7. Qué pasa si algo falla

| Caso | Qué hace el sistema |
|---|---|
| Una compañía no se puede leer | Publica las otras cinco y la muestra como «no leída» |
| El recuento de la lista y el de Pending no coinciden | Relee. Si sigue igual, abre un caso |
| Un pendiente no está en 36PP | «Sin fuente todavía»: ese libro va por mes |
| Tarjeta que no está en el módulo | Cuenta el pendiente y lo marca (PM-2.3) |
| Falla la vía de lectura | No reutiliza el recuento anterior como actual. Avisa y se vuelve al reporte manual |
| Aparece una compañía nueva | No la suma. Pregunta (P-52) |

## 8. Con qué se prueba

Todos con datos ficticios. Ninguna de estas pruebas existe todavía.

| # | Entrada | Resultado esperado |
|---|---|---|
| 1 | Una tarjeta sin aviso, dos pendientes de un mes y uno de otro | Dos filas; la compañía suma tres |
| 2 | Una cuenta sin aviso y sin pendientes | Aparece con cero verificado |
| 3 | Error 324 y cero a la vista | «Sin dato desde»; caso para reconectar |
| 4 | Error 105 y cuatro a la vista | Cuatro, incompleto; total parcial |
| 5 | Dos avisos con fechas distintas | Cada nota lleva su fecha |
| 6 | Dos pendientes idénticas, cargadas dos veces | Siguen siendo dos |
| 7 | Dos gastos posibles en el módulo | Sin sugerencia; caso por revisar |
| 8 | 36PP y QuickBooks sugieren distinto | Se muestran las dos |
| 9 | Compañía sin fuente escrita | Recuento correcto y «sin fuente» |
| 10 | Una de seis compañías no se lee | Seis filas, cinco con dato, total parcial |
| 11 | Corrida completa | Cero escrituras en QuickBooks, en el módulo y en los libros |
| 12 | El gasto está en el ERP, pero sin categoría | «Sin fuente»; el recuento no cambia |

## 9. Qué existe, qué falta y quién responde

**Existe**, con datos ficticios: el [lote semanal de categorías](../../../laboratorio/finanzas/procesos/sincronizar_categorias.py). Trabaja sobre gastos **ya registrados** y no cuenta Pending: es otro producto y queda para después. Se aprovechan su política de no elegir entre varios candidatos y la agenda de los lunes. Para este reporte habría que cambiar dos cosas: hoy descarta la pareja si las dos tarjetas están y son distintas, y compara importes sin signo.

| Falta | Quién responde |
|---|---|
| Qué es «sin categorizar», periodo, hora y formato | Gerente (G-2.1) |
| Una vía autorizada para leer Pending y los avisos | Gerente y Tecnología (P-51) |
| Qué conector usa hoy el asistente del Project Manager | Project Manager |
| País y plan de cada compañía, y sus autorizaciones | Tecnología (TI-2.1, P-49, P-52) |
| Acceso de servicio a la lectura del ERP, y qué compañías tienen gastos ahí | Tecnología (P-74, P-65) |
| Si la categoría llega con su código contable | Tecnología (P-74) |
| Copias vigentes de 36PP y del Excel de Grupo Somos | Project Manager (PM-2.2) |
| Tarjetas en desuso y regla de los avisos | Project Manager (PM-2.1, PM-2.3) |
| Equivalencia de categorías con QuickBooks | Contador externo |
