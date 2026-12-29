---
tipo: propuesta
estado: hipótesis
fecha: 2026-12-11
vigencia: respaldo
---

# Propuesta agéntica

> **Vigencia (2026-12-23).** Queda de respaldo. Pone T4 como MVP y los recibos en la tercera ola; hoy manda el [orden del correo del Gerente](../../00-inicio.md), con T4 en pausa. Qué se mantiene y qué falta decidir está en la [alineación por proceso](../../04-automatizacion/alineacion-por-proceso.md).

**Estado:** hipótesis · **Fecha:** 2026-12-11

> **Hipótesis.** Es un enfoque candidato y no compromete el diseño. Cada parte pasa a la fase 3 (requisitos y diseño) cuando el modelo de su tarea esté validado, como pide la [metodología](../../00-metodologia.md). La [guía de observación](../../02-entendimiento/guia-observacion-daniel.md) ya prevé presentarle a Daniel «enfoques candidatos, marcados como hipótesis».

Las marcas `[R mm:ss]` son de la [reunión de arranque](../../01-contexto/2026-12-09-reunion-arranque.md), y las `[S mm:ss]`, de la [sesión de observación](../../02-entendimiento/sesiones/2026-12-09-observacion.md); las dos son del 2026-12-09.

Cada diseño nuevo se revisa con los [criterios de viabilidad](../../04-automatizacion/criterios-de-viabilidad.md) antes de llevarlo a Daniel y a Fabián. Los términos técnicos están explicados en los [conceptos de la arquitectura](../../04-automatizacion/conceptos-de-la-arquitectura.md). La [arquitectura mínima](arquitectura-minima.md) propone construir esta propuesta con un solo asistente, una *skill* por tarea y un registro de accesos.

El detalle está en una nota por agente (sección 6) y en una nota por cuenta ([mapa de flujos y accesos](../../02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md), sección 3). El [canvas](propuesta-agentica.canvas) las muestra juntas, y el [tablero](../../00-tablero.base) las agrupa por segmento, por ola y por tarea.

## 1. Qué es y qué no es

- **Es** una forma de organizar en agentes el trabajo de Daniel, de T1 a T12. Sale de lo que se propuso en la reunión y en la sesión.
- **No es** un diseño aprobado ni una decisión de construir. Las doce tareas están en la fase 1 ([inventario](../../02-entendimiento/inventario-de-tareas.md)). «No automatizar» y «automatizar una parte» siguen siendo resultados válidos.
- **Se valida en dos pasos:**
  1. Daniel la contrasta con su forma de trabajar.
  2. Fabián confirma que no duplica al equipo técnico (R8).

## 2. Qué se propuso en la reunión y en la sesión

| Quién | Qué | Tarea | Fuente | En esta propuesta |
|---|---|---|---|---|
| Miki | Que los agentes asuman el trabajo diario de Daniel en el ERP, definiendo dónde aprueba una persona | T5 | [R 43:41] | [Revisión de gastos](agentes/agente-de-revision-de-gastos.md) |
| Fabián | Los agentes del módulo de gastos son autónomos y se pueden desplegar | T5 | [R 45:17] | Revisión de gastos, coordinada con el equipo técnico |
| Miki | Verificar que las millas se cargaron, crear el programa con aprobación y avisar si faltan; informe por programa | T6 | [R 45:22], [R 47:26] | [Millas y puntos](agentes/agente-de-millas-y-puntos.md) |
| Fabián | Consultar las millas a través del MCP de la plataforma | T6 | [R 46:37] | Millas y puntos |
| Daniel | Un apartado de puntos dentro de ese MCP | T6 | [S 55:45–55:58] | Millas y puntos |
| Daniel | Un agente que revise los correos de cancelación y concilie el cargo con el reembolso | T9 | [S 47:16] | [Reembolsos](agentes/agente-de-reembolsos.md) |
| Miki | Cuentas empresariales en Uber, Lyft, Expedia y Airbnb, con conciliación por sus API | T7 | [R 58:16] | [Facturas y recibos](agentes/agente-de-facturas-y-recibos.md) |
| Fabián | Revisar las integraciones una por una y gestionarlas con el MCP | T7 | [R 59:16], [R 01:00:40] | Facturas y recibos |
| Miki y Fabián | Expedia: navegador con una persona que supervise (D6) | T7 | [R 01:00:07–01:00:29] | Tensión 1 de la sección 8 |
| Daniel | Categorizar y revisar dentro del ERP, y exportar de ahí al Excel | T4 | [S 14:29–15:37] | [Captura](agentes/agente-de-captura.md), [categorizador](agentes/agente-categorizador.md) y [registro](agentes/agente-de-registro.md) |
| Miki | Obtener la información de los informes con un clic | T1–T3 | [R 01:01:00] | [Informes](agentes/agente-de-informes.md) |
| Daniel | Un aviso cuando cambie el estado de una factura | T12 | [S 17:27–18:28] | [Alertas](agentes/agente-de-alertas.md) |
| Fabián | Tres formas de construir: *skill*, adaptar el MCP o una aplicación sencilla | Todas | [R 01:04:14] | Tensión 4 de la sección 8 |
| Fabián | Un proceso de una sola vez para migrar los gastos históricos | T8 | [R 32:32] | No es un agente: lo lleva el equipo técnico |
| Ticket IFCORE-619 | Un flujo agéntico que tome los insumos, aplique las mismas reglas y actualice el módulo y los Excel sin pasos manuales | T4, T6, T9 | Jira, 2026-12-10 | Captura, categorizador, registro, millas y reembolsos |

## 3. Qué necesita Daniel de la solución

- Que funcione **aunque él no esté**, sin depender de su asistente personal [S 33:55], [S 52:38–52:54]. — Explícito
- Que sea **portable**, como una *skill* [S 33:15–33:38]. — Explícito
- Que alimente el **Excel** mientras exista y, más adelante, el **ERP** [S 51:26]. — Explícito
- Que **no** sea una plataforma totalmente diferente [S 49:47–50:10]. — Explícito
- Que, si es posible, se pueda usar **desde el teléfono** [S 35:42–36:00]. — Explícito

## 4. Principios

Vienen de la [metodología](../../00-metodologia.md) y de las [restricciones](../../03-restricciones-y-riesgos/restricciones-y-criterios.md):

- **El lenguaje orquesta y explica; el código calcula.** Ninguna cifra sale del texto de un modelo de lenguaje.
- **Cuatro etapas por agente:** obtener, analizar, decidir y ejecutar.
  - Cada etapa tiene su escalón de autonomía: modo sombra → sugerencia → aprobación previa → ejecución con revisión.
  - Se sube por tipo de caso, con los umbrales que fije Miki ([P-13](../../01-contexto/preguntas-abiertas.md), [P-19](../../01-contexto/preguntas-abiertas.md)), y se baja ante cualquier cambio o incidente.
- **Siempre con aprobación:** pagos, envíos externos y crear programas de fidelidad.
- **Seguridad:**
  - la autorización vive fuera del modelo;
  - el acceso de solo lectura se impone en el origen;
  - extraer, calcular y escribir van separados;
  - un agente que lee correo no envía correos ni escribe en el ERP en la misma sesión.
- **Restricciones:** una persona aprueba (R4); todo debe poder pasar al ERP, preferiblemente por su MCP (R5); se respeta el orden de entidades (R6); lo personal no se mezcla con lo de la empresa (R7); no se duplica al equipo técnico (R8).
- **Acceso:** cada cuenta tiene un nivel de acceso, de la A a la E, y no se eluden los controles de ninguna plataforma (sección 5 del [mapa de flujos y accesos](../../02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md)).

## 5. Arquitectura por capas

```mermaid
flowchart LR
    subgraph F["Fuentes: los segmentos de cuentas"]
        S1["1. Bancos y tarjetas"]
        S2["2. Nómina"]
        S3["3. Reservas de viaje"]
        S4["4. Aerolíneas y puntos"]
        S5["5. Transporte y alojamiento"]
        S6["6. Correos"]
    end
    CAP["Captura y normalización"]
    subgraph A["Agentes de tarea"]
        CAT["Categorizador · T4"]
        REV["Revisión de gastos · T5"]
        MIL["Millas y puntos · T6"]
        REE["Reembolsos · T9"]
        FAC["Facturas y recibos · T7, T10"]
        PRO["Proyectos y PO · T11"]
    end
    H{"Revisión y aprobación<br/>de Daniel"}
    REG["Registro"]
    subgraph D["7. Destinos"]
        XL["Excel financiero"]
        ERP["ERP, módulo de gastos"]
    end
    INF["Informes · T1–T3"]
    ALE["Alertas · T12"]
    S1 --> CAP
    S2 --> CAP
    CAP --> CAT
    S3 --> MIL
    S4 --> MIL
    S3 --> REE
    S6 --> REE
    S5 --> FAC
    S6 --> FAC
    CAT --> H
    REV --> H
    MIL --> H
    REE --> H
    FAC --> H
    PRO --> H
    H --> REG
    REG --> XL
    REG -.->|"si se confirma, por MCP"| ERP
    XL --> INF
    ERP --> INF
    ERP --> ALE
```

**Piezas transversales,** que no son agentes:

- **Orquestación:** quién inicia cada agente y en qué orden. La arquitectura candidata de la [investigación](../../../investigacion/archivo/arquitectura/arquitectura-propuesta.md) solo se probó con datos ficticios.
- **Credenciales fuera del modelo:** usuarios propios o permisos de lectura que se pueden quitar ([P-30](../../01-contexto/preguntas-abiertas.md)).
- **Registro de evidencia:** cada propuesta y cada cambio quedan con su fuente, para que Daniel apruebe viendo de dónde sale.

## 6. Tareas y agentes

| Tarea | Agente | Ola | Segmentos que usa | Dónde aprueba una persona |
|---|---|---|---|---|
| T1. Informe de inventario | [Informes](agentes/agente-de-informes.md) | Futuro | 7 | Daniel revisa antes de enviar a Miki |
| T2. Informe de flujo de caja | [Informes](agentes/agente-de-informes.md) | Futuro | 7 | Daniel revisa antes de enviar |
| T3. Plan de negocio | [Informes](agentes/agente-de-informes.md) | Futuro | 7 | Daniel y Miki |
| T4. Registro de movimientos en Excel | [Captura](agentes/agente-de-captura.md), [categorizador](agentes/agente-categorizador.md) y [registro](agentes/agente-de-registro.md) | MVP | 1, 2, 6 y 7 | Daniel aprueba las categorías y el lote antes de escribir |
| T5. Revisión de gastos | [Revisión de gastos](agentes/agente-de-revision-de-gastos.md) | Por definir con el equipo técnico | 1 y 7 | Daniel decide qué es una anomalía |
| T6. Millas y puntos | [Millas y puntos](agentes/agente-de-millas-y-puntos.md) | Segunda ola | 1, 3 y 4 | Crear un programa, siempre con aprobación |
| T7. Facturas y recibos | [Facturas y recibos](agentes/agente-de-facturas-y-recibos.md) | Tercera ola | 3, 5 y 6 | Pedir una factura a otra persona, siempre con aprobación |
| T8. Migración de históricos | No es un agente | — | — | La lleva el equipo técnico |
| T9. Reembolsos de vuelos cancelados | [Reembolsos](agentes/agente-de-reembolsos.md) | Segunda ola | 1, 3 y 6 | Daniel confirma la conciliación |
| T10. Transacciones sin recibo | [Facturas y recibos](agentes/agente-de-facturas-y-recibos.md) | Tercera ola | 1 y 7 | Daniel revisa el listado antes de enviarlo a Miki |
| T11. PO y reembolso por proyecto | [Proyectos y PO](agentes/agente-de-proyectos-y-po.md) | Futuro | 1 y 7 | El cobro al cliente, siempre con aprobación |
| T12. Alerta de facturas | [Alertas](agentes/agente-de-alertas.md) | Futuro | 7 | Daniel define quién recibe cada aviso |

## 7. Olas

El orden es Inferido. Las prioridades las fija Miki con los [criterios de priorización](../../03-restricciones-y-riesgos/restricciones-y-criterios.md).

- **MVP:** captura, categorizador y registro, sobre las cuentas de Inflight LLC en EE. UU., el Excel y el módulo de gastos. Sin iniciar sesión en ningún banco.
- **Segunda ola:** millas y puntos, y reembolsos. Empiezan como registro y seguimiento, con la evidencia que aporta Daniel. Expedia, la cuenta empresarial de American Airlines y el correo de cancelaciones entran cuando haya una vía permitida y autorización ([P-31](../../01-contexto/preguntas-abiertas.md), P-28, P-11). También entran las subtarjetas y la API de nómina.
- **Tercera ola:** facturas y recibos, con Uber, Lyft, Airbnb, Booking, Avianca, Iberia y los correos del equipo.
- **Futuro:** informes, proyectos y PO, y alertas. Cada una necesita su propio entendimiento y depende de que T4 funcione.
- **Por definir con el equipo técnico:** la revisión de gastos (T5).

**Términos** (agregado el 2026-12-14). Un *ensayo* usa datos ficticios. Un *piloto* es la primera ejecución con datos reales, en paralelo con el proceso manual. El *MVP* es lo primero que se pilotearía, que es T4. — Inferido del uso en el [informe de procesos](../02-entendimiento/IFCORE-619-informe-de-procesos.md)

**Rutas para T4** (agregado el 2026-12-14). La categorización se puede lograr por cuatro rutas: reforzar la habilidad que Daniel ya usa, usar el módulo de gastos con exportación, construir el asistente nuevo o no automatizar más. Se recomienda ensayar la primera y pedir en paralelo las respuestas de la segunda. La elección es de Fabián y de Miki ([P-40](../../01-contexto/preguntas-abiertas.md)); la comparación está en la [revisión de viabilidad](viabilidad/2026-12-14-propuesta-por-proceso.md). Lo que sigue describe la ruta del asistente nuevo. — Explícito la recomendación (Natalia, 2026-12-14); Inferido el resto

**Cómo se reutiliza lo que deja T4** (agregado el 2026-12-14). No se arma un sistema por proceso. Es un solo asistente, con una *skill* por proceso ([arquitectura mínima](arquitectura-minima.md)), y cada ola reutiliza la base que deja T4: los movimientos categorizados, las reglas versionadas, la aprobación de Daniel y la escritura en una copia del Excel. — Inferido

- **Variantes del mismo motor:** Droneview (PR-06) y 36PP (PR-07 y PR-08) usan el motor de T4 con sus propias reglas y su propio libro ([mapa de procesos](../../02-entendimiento/mapa-de-procesos.md)). — Explícito el motor común [LLC L65]; que entren como variantes es Inferido.
- **Por decidir:** las candidatas T13 (comparación con TI) y T14 (seguros), que salieron de los archivos de Daniel, además de T5.
- **Las herramientas por proceso,** como propuesta por validar, están en [herramientas por proceso](herramientas-por-proceso.md).

```mermaid
flowchart LR
    subgraph ola1 ["MVP"]
        t4["T4 Categorización de Inflight"]
    end
    subgraph base ["Lo que deja T4"]
        baseComun["Movimientos, reglas y aprobación"]
    end
    subgraph ola2 ["Segunda ola"]
        t6["T6 Millas y puntos"]
        t9["T9 Reembolsos de vuelos"]
    end
    subgraph ola3 ["Tercera ola"]
        t10["T10 Recibos"]
        t7["T7 Facturas y recibos"]
    end
    subgraph futuro ["Futuro"]
        informes["T1 a T3 Informes"]
        t11["T11 PO por proyecto"]
        alertas["T12 Alertas"]
    end
    subgraph variantes ["Variantes del mismo motor"]
        droneview["PR-06 Droneview"]
        pp36["PR-07 y PR-08 36PP"]
    end
    subgraph porDecidir ["Por decidir"]
        t5["T5 Revisión de gastos"]
        t13["T13 Comparación con TI"]
        t14["T14 Seguros"]
    end
    t4 -->|"Deja"| baseComun
    baseComun -->|"Cargos de vuelo"| t6
    baseComun -->|"Abonos"| t9
    baseComun -->|"Cargos sin recibo"| t10
    t10 -->|"Recibos que faltan"| t7
    baseComun -->|"Vía el libro maestro"| informes
    baseComun -->|"Gastos por proyecto"| t11
    baseComun -->|"Mismo motor, otras reglas"| droneview
    baseComun -->|"Mismo motor, otras reglas"| pp36
```

## 8. Tensiones abiertas

1. **Expedia.** En la reunión se acordó un navegador con una persona que supervise (D6, [R 01:00:07–01:00:29]), pero sus condiciones de uso prohíben el acceso con robots ([investigación](../../../investigacion/archivo/plataformas/acceso-reservas-expedia.md)). Se resuelve con Fabián y Miki ([P-31](../../01-contexto/preguntas-abiertas.md)).
2. **Destino del resultado:** el Excel, el ERP o los dos ([P-29](../../01-contexto/preguntas-abiertas.md)).
3. **Dónde se ejecuta.** Por ahora sería un flujo externo, con posibilidad de conectarlo después ([bitácora](../../00-bitacora.md), 2026-12-10). Queda por ver qué va dentro del ERP y si hace falta una base de datos (duda E-14 del [levantamiento](../../02-entendimiento/IFCORE-619-levantamiento.md)).
4. **Con qué se construye:** *skill*, MCP o aplicación sencilla [R 01:04:14]. Daniel pide que sea portable y que se pueda usar desde el teléfono. Es una decisión de la fase 3.
5. **No duplicar.** T4, T5 y T10 se cruzan con el módulo de gastos ([P-04](../../01-contexto/preguntas-abiertas.md), R8).

## 9. Qué falta para pasar a diseño

Para el MVP, que es T4:

1. Recibir de Daniel el contexto de su asistente (AS-1), el Excel ([P-27](../../01-contexto/preguntas-abiertas.md)), los CSV ([P-26](../../01-contexto/preguntas-abiertas.md)) y la lista de cuentas ([P-28](../../01-contexto/preguntas-abiertas.md), [P-30](../../01-contexto/preguntas-abiertas.md)).
2. Validar el entendimiento con Daniel recorriendo de 3 a 5 casos reales, al menos uno excepcional.
3. Hacer y validar los cuatro modelos de T4: proceso, datos, reglas y control.
4. Resolver con Fabián [P-29](../../01-contexto/preguntas-abiertas.md) y con Miki los umbrales ([P-13](../../01-contexto/preguntas-abiertas.md), [P-19](../../01-contexto/preguntas-abiertas.md)).
5. Acordar el entorno para trabajar con datos reales ([P-03](../../01-contexto/preguntas-abiertas.md)).

Las demás tareas siguen el mismo camino, cada una a su ritmo.
