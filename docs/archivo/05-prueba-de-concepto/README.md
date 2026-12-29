---
tipo: prueba-de-concepto
estado: borrador
fecha: 2026-12-16
vigencia: respaldo
---

# Prueba de concepto: un agente persistente para Finanzas

> **Vigencia (2026-12-23).** Queda de respaldo. Prueba categorización (T4), vuelos (T9) y millas (T6) con datos ficticios; hoy manda el [orden del correo del Gerente](../../00-inicio.md), con T4 en pausa y T9 sin puesto. El motor Hermes que se prueba aquí quedó **descartado el 2026-12-28** ([qué tenemos hoy](../../00-que-tenemos-hoy.md)); el camino vigente usa el núcleo propio, no Hermes.

**Estado:** borrador, sin validar por Finanzas · **Fecha:** 2026-12-16 · **Ticket:** IFCORE-619 · **Datos:** ficticios

Un agente que queda encendido en el equipo, se despierta solo en el horario que fija una persona, hace el trabajo repetitivo de Finanzas y deja un informe con lo que hizo y lo que necesita una decisión.

```mermaid
flowchart LR
    subgraph client ["Finanzas"]
        daniel["Daniel"]
    end
    subgraph gateway ["Disparador"]
        hermes["Hermes, siempre encendido"]
    end
    subgraph service ["Código propio"]
        ciclo["Ciclo diario"]
        conectores["Conectores de solo lectura"]
        procesos["Categorización, vuelos y millas"]
    end
    subgraph datastore ["En el equipo"]
        copia["Copia del Excel"]
        registro["Registro de cada ciclo"]
    end
    subgraph external ["Fuentes"]
        correo["Correo oficial (falta P-30)"]
        erp["MCP del ERP (falta P-05)"]
    end
    hermes -->|"Despierta a la hora fijada"| ciclo
    ciclo -->|"Pide las entradas"| conectores
    ciclo -->|"Entrega el lote"| procesos
    conectores -.->|"Lee extractos"| correo
    conectores -.->|"Lee gastos"| erp
    procesos -->|"Escribe y comprueba"| copia
    procesos -->|"Anota cada paso"| registro
    daniel -->|"Fija horario y decide"| ciclo
```

## Qué demuestra y qué no

| Demuestra, con datos ficticios | Todavía no demuestra |
|---|---|
| Corre solo, sin que nadie lo inicie cada vez | Que acierte con las reglas reales de Daniel (P-34) |
| Retoma después de un corte, sin duplicar | Que funcione con el Excel real (P-27) |
| Aparta un correo falso | Que lea un buzón, un banco o el ERP reales |
| Trabaja sin escribir hasta que una persona lo permite | Cuánto tiempo le ahorra a Daniel: no se ha medido |
| Deja un registro que muestra si alguien lo cambió | Que el equipo elegido esté siempre encendido |

## Contenido

1. [El agente persistente](1-agente-persistente.md): disparador, ciclo, estados y seguridad.
2. [Los procesos](2-procesos.md): qué hace cada uno y qué falta en los demás.
3. [Conexiones y accesos](3-conexiones-y-accesos.md): MCP, correo oficial, banco y millas.
4. [Resultados y límites](4-resultados-y-limites.md): evidencia, costo, riesgos y decisiones.
5. [Instalar y usar](5-instalar-y-usar.md): órdenes, inicio de sesión, correo y reglas.
6. [Comparativa de alternativas](6-comparativa.md): qué se evaluó, qué dio la prueba con LangGraph y qué haría cambiar de opción.

Los diagramas para presentar están en el [tablero de Finanzas](https://www.figma.com/board/Whoif5XJxvSwXEHAqodZMZ), fichas 21 a 26.

El código y la forma de repetirlo están en el [laboratorio](../../../laboratorio/finanzas/README.md). Los códigos P-xx son [preguntas abiertas](../../01-contexto/preguntas-abiertas.md).

**Etiquetas.** Lo que se afirma sobre el programa es **Explícito**: sale del código y del ensayo del 2026-12-16. Las conexiones reales y lo que cambiaría para Daniel son una propuesta: **Por confirmar**.
