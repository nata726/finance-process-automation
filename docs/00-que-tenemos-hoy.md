---
vigencia: vigente
estado: borrador
fecha: 2026-12-31
---

# Qué tenemos hoy

Resumen para quien revisa el proyecto completo. Dice, en una página, qué existe hoy, qué funciona, qué es todavía un prototipo y qué falta. El detalle de cada proceso está en las [notas de proceso](procesos/1-recibos-pendientes/README.md) y el método en la [metodología](00-metodologia.md).

## En una frase

El proyecto automatiza el trabajo manual que hoy hace el Project Manager en Finanzas. Estamos en la etapa de entender y modelar: los seis procesos tienen su modelo en borrador y **ninguno está validado todavía** por el Project Manager. En paralelo, existe un **agente que funciona en un equipo del proyecto**: ya entra a cuentas reales de Adobe y LifeMiles, baja lo que falta y lleva el registro. Los reportes se prueban todavía con datos ficticios. Lo que falta para pasar a operación es la validación del Project Manager, la autorización de la Gerencia para usar los gastos reales, un servidor y un plan de n8n.

## Los seis procesos y su estado

Todos en la primera fase (entender), con el modelo en borrador y pendientes de la validación del Project Manager. El orden es el del correo del Gerente.

| # | Proceso | Estado |
|---|---------|--------|
| 1 | [Recibos pendientes](procesos/1-recibos-pendientes/README.md) | El más avanzado: tiene modelo automatizado y programa, y 20 de sus 22 casos pasan con datos ficticios. Falta compararlo con el reporte del Project Manager. |
| 2 | [QuickBooks sin categorizar](procesos/2-quickbooks-sin-categorizar/README.md) | Modelo en borrador y primera lectura por la API, en la compañía de prueba. La API no entrega los pendientes del banco; falta que el Gerente defina qué cuenta como «sin categorizar». |
| 3 | [Inventario de activos](procesos/3-inventario/README.md) | Modelo en borrador. Depende de recorrer compras reales; el proveedor pone límites de acceso. |
| 4 | [Puntos de fidelidad](procesos/4-puntos-de-fidelidad/README.md) | Modelo en borrador y lectura de LifeMiles con una cuenta real. Falta que el Gerente defina el formato del reporte. |
| 5 | [Gastos de TI](procesos/5-gastos-de-ti/README.md) | Modelo en borrador. Falta que el Gerente defina el alcance y el periodo. |
| 6 | [Caja semanal](procesos/6-caja-semanal/README.md) | Modelo en borrador. Va al final; depende de que la categorización esté al día. |

## Qué está construido

El agente y sus piezas están en [`agente/`](../agente/README.md). Las pruebas automáticas usan datos inventados; el acceso a las cuentas ya se probó con cuentas reales.

- **La terminal y un chat** para pedirle el trabajo al agente, con registro de lo que hace.
- **El agente**, que planifica y coordina. Cuando una persona lo pide en su conversación de la terminal, entra a las cuentas, baja lo que falta y lo deja en Drive **sin pedir otro permiso**. Sí pregunta antes de dar por bueno un reporte, confirmar un cruce o cambiar categorías (decisión del 2026-12-31).
- **Diez habilidades**, guías que el agente abre cuando las necesita. Puede proponer nuevas; una persona las aprueba ([habilidades](05-orquestacion/habilidades/README.md)).
- **El servicio de reglas**, que aplica las reglas y escribe los resultados siempre de la misma forma; las cifras y las decisiones no pasan por el modelo, y una persona aprueba antes de publicar.
- **El acceso a las cuentas**, que entra a los portales con el navegador para bajar los recibos. Adobe y LifeMiles ya se leyeron con cuentas reales; Amazon está probado con datos inventados. Una persona resuelve el código de verificación y cualquier captcha; las contraseñas quedan en el llavero del equipo, nunca en el proyecto.
- **La conexión con el correo y con Drive**, por n8n, que recibe los códigos y guarda factura y recibo por proveedor, mes y cuenta. Está en pausa desde el 2026-12-31: terminó el periodo de prueba de n8n.
- **Un conjunto amplio de pruebas automáticas** que respaldan las reglas y el comportamiento del asistente.

De las diez cuentas de Adobe, ocho entran y descargan las facturas; faltan dos por su acceso. El resultado completo y cómo se coordinan las piezas están en la [orquestación](05-orquestacion/README.md). Ningún proceso está validado todavía por el Project Manager; esa validación es el paso que separa las pruebas de la operación.

## Qué está propuesto

La [plataforma de datos](04-automatizacion/plataforma-de-datos/README.md) describe cómo saldrían los reportes: extraer por cuenta, guardar el original, normalizar, decidir con reglas y publicar un corte revisado. Los procesos 1 a 4 tienen además su modelo automatizado. Es un diseño: no adelanta la fase de ningún proceso.

## Cómo encaja

```mermaid
flowchart LR
    pm["Project Manager"] -->|"Pide y aprueba"| chat["Terminal o chat"]
    chat -->|"Encarga el trabajo"| agente["Agente"]
    agente -->|"Aplica las reglas"| servicio["Servicio de reglas"]
    agente -->|"Entra cuando se lo piden"| cuentas["Acceso a las cuentas"]
    correo["Correo"] -->|"Códigos"| cuentas
    servicio -->|"Escribe lo aprobado"| excel["Copia de Excel"]
    cuentas -->|"Guarda los recibos"| drive["Drive de Finanzas"]
    agente -->|"Deja constancia"| registro["Registro y memoria"]
```

## Qué funciona, qué es prototipo, qué falta

- **Funciona con cuentas reales:** el acceso a ocho de las diez cuentas de Adobe, la lectura de una cuenta de LifeMiles y el registro de cada corrida. La entrega a Drive funcionó y está en pausa por el plan de n8n. — Probado
- **Funciona con datos ficticios:** el reporte de recibos pendientes, los pedidos de Amazon y el servicio de reglas con sus pruebas. — Probado
- **Es prototipo:** todo el conjunto corre en un equipo del proyecto, no en un servidor, y se enciende a mano. El horario automático está construido y apagado hasta que se autorice.
- **Falta:** la validación de los seis modelos por el Project Manager; las definiciones del Gerente para los procesos 2, 4 y 5; un servidor para que no dependa de un equipo encendido; un plan de n8n para volver a entregar en Drive; la autorización de la Gerencia para usar los gastos reales; y las [decisiones abiertas](00-decisiones.md#abiertas) sobre accesos, conductor y n8n.

## Lo que decide la Gerencia

- **Validación de los modelos:** nada avanza de la primera fase sin que el Project Manager confirme cada modelo.
- **Definiciones pendientes:** qué cuenta como «sin categorizar», el formato del reporte de puntos y el alcance de los gastos de TI.
- **Datos reales:** la autorización para usar información real de la empresa y para leer los códigos que llegan al correo de cada cuenta.

## Nota sobre el motor del asistente

Se evaluó una herramienta externa (Hermes) como motor del asistente y **se descartó**: no se recomienda para el camino de escritura financiera y su aislamiento usa un mecanismo que el sistema operativo marca como obsoleto. El coordinador del agente es **LangGraph** (decisión del 2026-12-29). Las notas que todavía mencionan Hermes quedan como registro histórico.
