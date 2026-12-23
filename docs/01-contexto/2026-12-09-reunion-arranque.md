---
tipo: sesion
estado: borrador
fecha: 2026-12-09
vigencia: vigente
---

# Reunión de arranque — 2026-12-09

**Estado:** borrador

| Campo | Valor |
|-------|-------|
| Fecha y hora | miércoles 2026-12-09, 12:15–13:26 (71 min) |
| Fuente | Transcripción automática de Notta, de 25 páginas. Copia local en `fuentes/2026-12-09-reunion-arranque-transcripcion-notta.pdf`, una carpeta que nunca se versiona (ver [P-01](preguntas-abiertas.md)). Nombre del archivo original: `Reunion 9 de diciembre presentacion de objetivo en optimizacion PM.pdf` |
| Título que puso Notta | «Revisión del módulo de gastos y prioridades de automatización financiera» |
| Foco de este documento | Lo que afecta a Natalia y a Daniel. El resto de temas aparece al final, solo para trazabilidad |

## Cómo leer este documento

- `[mm:ss]` o `[hh:mm:ss]`: marca de tiempo de la transcripción.
- `[acta]`: resumen automático de Notta (secciones «Acciones» y «Decisiones»). Es generado por la herramienta y puede tener errores; si contradice la transcripción, vale la transcripción.
- **Explícito**: se dijo así en la reunión. **Inferido**: deducción de este análisis. **Por confirmar**: dudoso, hay que validarlo.
- No se registran cifras financieras (ver D1).

## Participantes

| Etiqueta en Notta | Persona | Rol (detalle en [actores](actores.md)) |
|-------------------|---------|-----------------------------------------|
| Speaker 1 | Miki | Finanzas |
| Speaker 2 | Fabián | Equipo técnico, módulo de gastos |
| Speaker 3 | Natalia | Automatización (incorporación reciente) |
| Speaker 4 | Erika | Por confirmar |
| Speaker 5 | Daniel | Finanzas |

La correspondencia entre etiquetas y personas la da el acta de Notta, y coincide con la transcripción: por ejemplo, Speaker 3 se presenta como Natalia [05:50].

## Propósito de la reunión

- **Explícito:** revisar el módulo de gastos, aclarar las necesidades de Finanzas y priorizar automatizaciones [acta].
- **Explícito:** presentar a Natalia y acordar su primer encargo [02:24], [01:01:00].

## Resumen centrado en Natalia y Daniel

### Contexto que dio Miki [02:24]

- Finanzas son Miki y Daniel. No trabajan solo para Inflight: manejan unas ocho empresas vinculadas a los dueños.
- Están bajo mucha presión y no logran aprovechar en su día a día todas las herramientas de IA que existen.
- La idea es que Natalia les ayude a implementar herramientas mientras el equipo de Andrés termina el desarrollo del ERP para toda la empresa. Más adelante, lo que se construya debería pasarse al ERP de Inflight y de las demás empresas.

### Encargo principal [01:01:00]

1. Daniel hace mucho trabajo manual de reportes financieros: inventario, flujo de caja y plan de negocio.
2. Miki le envía cada día a las 8:30 un correo con las tareas del día.
3. Miki percibe que Daniel dedica mucho tiempo a afinar en un asistente de IA las lógicas con que arma esos informes. Lo que Miki quiere es que, con un clic, se obtenga la información.
4. Por ahora esos datos no están en el ERP: están en Google Sheets y Excel.
5. Método que propuso Miki:
   - Natalia se sienta con Daniel desde las 8:00 y él comparte pantalla.
   - Natalia toma notas sin interrumpir.
   - Al final del día Natalia sale con un plan.
   - Al día siguiente le propone a Daniel cómo hacer cada cosa.
6. Erika estuvo de acuerdo en hacer la reunión al día siguiente [01:03:33].

### Otras líneas donde aparecen Natalia o Daniel

- **Trabajo diario de Daniel en el ERP** [43:41]. El objetivo es ir sustituyéndolo con agentes; por ejemplo, revisar si un gasto es una anomalía. Hay que definir hasta dónde llega el agente y en qué punto se necesita la aprobación de una persona. Miki lo planteó como «tema general para Natalia y para Fabián».
- **Millas y puntos de fidelidad** [45:22]–[53:14]. Comprobar que los vuelos hayan acumulado millas en sus programas y avisar a Daniel de las que falten. Se empieza solo con el programa de Inflight LLC.
- **Facturas y recibos** [57:32]–[01:00:40]. Daniel tiene que pedirle las facturas a cada persona. Se habló de cuentas empresariales en plataformas como Uber y Lyft y de una solución con navegador para Expedia. Fabián dijo que en Expedia «de pronto sí Natalia nos puede apoyar» [01:00:07].
- **Gastos históricos** [29:52]–[33:06], [43:02]–[43:27]. Fabián propuso un proceso de un solo uso para leer, clasificar y cargar los gastos de 2024–2026 que hoy están en Excel, y mencionó que ahí Natalia podría ayudar.

### Cómo construir [01:04:14]

Fabián le planteó a Natalia que hay que evaluar qué es más fácil, según qué se necesita, de qué depende y la relación entre tiempo y beneficio:

- un *skill*;
- adaptar el MCP de la plataforma;
- una aplicación sencilla que se pueda ejecutar en el escritorio y genere los informes como los hace Daniel.

### Expectativa de entrega

- Miki: «estamos trabajando con resultados»; el objetivo es entregar, no tardar semanas porque el proceso no se entendió [01:03:39].
- Miki no quiere repetir el caso de Andrés: un mes trabajando en algo que no era prioritario [33:06].
- A Natalia: «son cosas muy puntuales […] no te desanimes» [54:50].

## Encargos que involucran a Natalia o Daniel

| ID | Encargo | Responsable | Plazo | Fuente | Etiqueta |
|----|---------|-------------|-------|--------|----------|
| A1 | Observar el trabajo manual de Daniel e identificar qué se puede automatizar | Natalia, con Daniel | 2026-12-10; hora no confirmada (Miki sugirió las 8:00) | [01:01:00], [01:03:33], [acta] | Explícito |
| A2 | Compartir con Natalia los correos de tareas que Miki le envía | Daniel | sin plazo | [01:01:00] | Explícito |
| A3 | Compartir las hojas de gastos de 2025 y 2026, y las de 2024 si existen (aunque falten campos) | Daniel, hacia Fabián | sin plazo | [32:15], [acta] | Explícito |
| A4 | Enviar el informe de inventario los lunes y el de flujo de caja los martes | Daniel | recurrente | [01:01:00], [acta] | Explícito |
| A5 | Documentar en Markdown su flujo automatizado para Expedia y enviarlo | Daniel, hacia Fabián | sin plazo | [01:00:32] | Explícito (lo ofreció Daniel) |
| A6 | Decidir el tipo de solución (*skill*, MCP o aplicación sencilla) según tiempo, dependencias y beneficio | Natalia y el equipo | — | [01:04:14], [acta] | Explícito |

## Decisiones que afectan el trabajo de Natalia y Daniel

| ID | Decisión | Fuente | Etiqueta |
|----|----------|--------|----------|
| D1 | **Confidencialidad.** No se habla de los números de la empresa, ni hacia fuera ni dentro. Hay que asumir que solo los asistentes a esta reunión tienen acceso a esa información | [16:23]–[17:22] | Explícito |
| D2 | **Primero se listan todos los puntos** y al final se priorizan para Natalia | [33:06] | Explícito |
| D3 | **Orden de los módulos financieros:** Inflight LLC → entidades personales → Inflight Colombia → Inflight Dubái. El módulo de ingresos seguirá el mismo orden | [49:01]–[51:19], [acta] | Explícito |
| D4 | **Millas:** se empieza con el programa de Inflight LLC; los personales, cuando exista el módulo de gastos personal | [51:19], [acta] | Explícito |
| D5 | **«Pagado por»** es el titular de la tarjeta, no quien la usó físicamente. **«Reportado por»** es quien presenta el gasto. Es relevante para Daniel: reporta muchos gastos y el sistema se los estaba atribuyendo a él | [34:20]–[34:44] | Explícito |
| D6 | **Expedia:** solución con navegador y una persona que la supervise | [01:00:07]–[01:00:29] | Explícito |
| D7 | Los temas de Bancolombia se los queda Fabián, para no cargar a Daniel con ellos | [54:50] | Explícito |

## Observaciones de este análisis

- **Inferido.** La reunión cerró con una lección: priorizar la visión del negocio y del usuario final por encima de la técnica [01:09:59]–[01:10:11]. Aplica directamente a este proyecto: primero entender el trabajo de Daniel, después elegir la tecnología.
- **Inferido.** Finanzas lleva meses esperando mejoras [01:09:32]–[01:09:46]. Un resultado pequeño pero útil y pronto vale más que una solución completa y tardía.
- **Inferido.** Hay presión sobre la capacidad del equipo técnico, que quiere volver a «project management» [01:06:25]–[01:09:29]. Lo que pida este proyecto al equipo técnico debe ser poco y concreto.

## Fuera de alcance (solo para trazabilidad)

Temas del módulo de gastos y del equipo técnico. No se trabajan aquí.

| Tema | Fuente | Responsable mencionado |
|------|--------|------------------------|
| Marca de gasto personal o de empresa, y flujo de reembolso | [08:23]–[10:53] | Fabián, Miki |
| Combustible y uso de vehículos | [09:36], [11:12] | pendiente de discutir |
| Conexión de los datos de inventario al ERP | [11:12]–[12:17] | Fabián, Andrés (se cruza con T1; ver [inventario](../02-entendimiento/inventario-de-tareas.md)) |
| Zonas horarias de las transacciones bancarias | [12:40]–[15:11] | Fabián |
| Datos heredados de la migración | [15:47]–[18:17] | Fabián |
| Conciliación de comercios (nombre fiscal frente a nombre comercial) | [18:17]–[24:45] | Fabián |
| Tarjetas subordinadas | [25:07]–[28:01] | Fabián, Andrés |
| Validez de recibos | [28:07]–[29:39] | Fabián |
| Origen y destino en gastos de transporte | [39:37] | Fabián |
| Filtros jerárquicos de transacciones | [40:30]–[41:22] | Fabián |
| Contratos asociados a gastos | [41:22]–[42:50], [55:49]–[56:31] | Fabián, Miki |
| Compras de equipos con tarjeta de una persona para otra entidad | [37:15]–[38:37] | pendiente |
| Open banking de Bancolombia | [53:36]–[54:50], [01:05:58] | Fabián |
| Pagos de proveedores clasificados como reembolsos | [56:36]–[57:26] | Fabián, Miki |
| Migración de las entidades personales | [01:05:08]–[01:06:25] | Andrés, Fabián |
| Capacidad del equipo técnico y desarrollo de «project management» | [01:06:25]–[01:09:59] | Erika, Fabián, Miki |
