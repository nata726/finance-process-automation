---
vigencia: vigente
estado: borrador
fecha: 2026-12-29
---

# Qué tenemos hoy

Resumen para quien revisa el proyecto completo. Dice, en una página, qué existe hoy, qué funciona, qué es todavía un prototipo y qué falta. El detalle de cada proceso está en las [notas de proceso](procesos/1-recibos-pendientes/README.md) y el método en la [metodología](00-metodologia.md).

## En una frase

El proyecto automatiza el trabajo manual que hoy hace el Project Manager en Finanzas. Estamos en la etapa de entender y modelar: los seis procesos tienen su modelo en borrador y **ninguno está validado todavía** por el Project Manager. En paralelo, existe un **prototipo técnico que funciona con datos ficticios** y un acceso probado con cuentas reales de un proveedor. Lo que falta para pasar a operación es la validación del Project Manager y la autorización de la Gerencia.

## Los seis procesos y su estado

Todos en la primera fase (entender), con el modelo en borrador y pendientes de la validación del Project Manager. El orden es el del correo del Gerente.

| # | Proceso | Estado |
|---|---------|--------|
| 1 | [Recibos pendientes](procesos/1-recibos-pendientes/README.md) | El más avanzado: tiene un diseño preliminar y una guía para hacerlo a mano. Sin aprobar. |
| 2 | [QuickBooks sin categorizar](procesos/2-quickbooks-sin-categorizar/README.md) | Modelo en borrador. Falta que el Gerente defina qué cuenta como «sin categorizar». |
| 3 | [Inventario de activos](procesos/3-inventario/README.md) | Modelo en borrador. Depende de recorrer compras reales; el proveedor pone límites de acceso. |
| 4 | [Puntos de fidelidad](procesos/4-puntos-de-fidelidad/README.md) | Modelo en borrador. Falta que el Gerente defina el formato del reporte. |
| 5 | [Gastos de TI](procesos/5-gastos-de-ti/README.md) | Modelo en borrador. Falta que el Gerente defina el alcance y el periodo. |
| 6 | [Caja semanal](procesos/6-caja-semanal/README.md) | Modelo en borrador. Va al final; depende de que la categorización esté al día. |

## Qué está construido (prototipo, con datos ficticios)

Hay una prueba técnica armada, pensada para demostrar que el camino funciona, siempre con datos inventados. Tiene estas piezas:

- **Una interfaz de chat** para pedirle el trabajo al asistente y aprobar cada paso, con registro de lo que hace.
- **El asistente** (el agente) que planifica y coordina, y que **se detiene a pedir permiso antes de entrar a una cuenta**.
- **El servicio de reglas**, que aplica las reglas y escribe los resultados siempre de la misma forma; las cifras y las decisiones no pasan por el modelo, y una persona aprueba antes de publicar.
- **El acceso a las cuentas**, que entra a los portales con el navegador para bajar los recibos. Hoy está hecho para una sola plataforma. Una persona resuelve el código de verificación y cualquier captcha; las contraseñas quedan en el llavero del equipo, nunca en el proyecto.
- **La conexión con el correo y con Drive**, que lee lo que llega y guarda los recibos.
- **Un conjunto amplio de pruebas automáticas** que respaldan las reglas y el comportamiento del asistente.

El 2026-12-28 la responsable del proyecto probó el acceso con cuentas reales de un proveedor, una por una: de diez cuentas, siete entran y descargan las facturas. El resultado completo y cómo se coordinan las piezas están en la [orquestación](05-orquestacion/README.md). Ningún proceso está validado todavía por el Project Manager; esa validación es el paso que separa las pruebas de la operación.

## Qué está propuesto

La [plataforma de datos](04-automatizacion/plataforma-de-datos/README.md) describe cómo saldrían los reportes: extraer por cuenta, guardar el original, normalizar, decidir con reglas y publicar un corte revisado. Los procesos 1 a 4 tienen además su modelo automatizado. Es un diseño: no adelanta la fase de ningún proceso.

## Cómo encaja

```mermaid
flowchart LR
    pm["Project Manager"] -->|"Pide y aprueba"| chat["Interfaz de chat"]
    chat -->|"Encarga el trabajo"| agente["Asistente"]
    agente -->|"Aplica las reglas"| servicio["Servicio de reglas"]
    agente -->|"Pide permiso y entra"| cuentas["Acceso a las cuentas"]
    correo["Correo"] -->|"Códigos y avisos"| agente
    servicio -->|"Escribe lo aprobado"| excel["Copia de Excel"]
    cuentas -->|"Guarda los recibos"| drive["Drive de Finanzas"]
    agente -->|"Deja constancia"| registro["Registro y memoria"]
```

## Qué funciona, qué es prototipo, qué falta

- **Funciona (con datos ficticios):** la interfaz de chat, el servicio de reglas y sus pruebas, el acceso a una plataforma con permiso humano, y la conexión con correo y Drive. Con cuentas reales de un proveedor, siete de diez entran y descargan facturas (prueba del 2026-12-28). — Probado
- **Es prototipo:** todo el conjunto corre en un equipo del proyecto, no en un servidor. La interfaz de chat y el asistente son dos piezas que hay que conectar cada vez.
- **Falta:** la validación de los seis modelos por el Project Manager; las definiciones del Gerente para los procesos 2, 4 y 5; un servidor para que no dependa de un equipo encendido; la autorización de la Gerencia para trabajar con datos reales; y las [decisiones abiertas](00-decisiones.md#abiertas) sobre accesos, conductor y n8n.

## Lo que decide la Gerencia

- **Validación de los modelos:** nada avanza de la primera fase sin que el Project Manager confirme cada modelo.
- **Definiciones pendientes:** qué cuenta como «sin categorizar», el formato del reporte de puntos y el alcance de los gastos de TI.
- **Datos reales:** la autorización para usar información real de la empresa y para leer los códigos que llegan al correo de cada cuenta.

## Nota sobre el motor del asistente

Se evaluó una herramienta externa (Hermes) como motor del asistente y **se descartó**: no se recomienda para el camino de escritura financiera y su aislamiento usa un mecanismo que el sistema operativo marca como obsoleto. El coordinador del agente es **LangGraph** (decisión del 2026-12-29). Las notas que todavía mencionan Hermes quedan como registro histórico.
