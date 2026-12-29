---
tipo: prueba-de-concepto
estado: borrador
fecha: 2026-12-16
vigencia: respaldo
---

# Comparativa de alternativas

> **Vigencia (2026-12-23).** Queda de respaldo. Recomienda Hermes para probar valor en T4, que está en pausa. Otros documentos lo excluyen y el conductor sigue sin decidir: contradicción 1 de la [alineación por proceso](../../04-automatizacion/alineacion-por-proceso.md).

**Estado:** borrador, sin validar por Fabián ni Miki · **Fecha:** 2026-12-16 · **Datos:** ficticios

Reúne la investigación del 9 al 16 de diciembre. La elección de la ruta es de Fabián y de Miki ([P-40](../../01-contexto/preguntas-abiertas.md)).

**En breve.** Para probar valor ahora conviene un núcleo propio conducido por Hermes. LangGraph dio el mismo resultado y conviene con varios usuarios o en un servidor. Si el módulo de gastos puede exportar al Excel, esa vía pasa a ser la primera. — Inferido

## Quién conduce

El conductor decide cuándo empieza el trabajo y qué pasa si se corta. Las reglas y la escritura son del núcleo.

| Opción | Qué trae hecho | Qué la frena | Evidencia |
|---|---|---|---|
| Habilidad actual de Daniel | Reglas, categorías y escritura que ya usa | Vive en su equipo y su cuenta; faltan sus reglas (P-34) | Sin ejecutar |
| Núcleo con una tarea programada | El horario del sistema | No navega ni conversa | Probado en parte |
| Núcleo con Hermes | Horario, MCP, navegador, bóveda y mensajería | Unir la navegación y reforzar el aislamiento | Probado |
| Núcleo con LangGraph y n8n | Pausas, reanudación y flujos a medida | Horario, navegación y operación por construir | Probado en parte; n8n, no |
| Deep Agents propio | Contexto largo y subagentes | Trae más de lo que pide esta tarea | Documentado |
| LangSmith gestionado | Servidor, horario y Slack | Los datos salen a la nube (P-03) | Documentado |
| Módulo de gastos del ERP | Los movimientos y un agente que ya categoriza | Falta la exportación (P-29) | Depende del equipo técnico |

Fuentes: [viabilidad por proceso y cuatro rutas](../04-propuesta-agentica/viabilidad/2026-12-14-propuesta-por-proceso.md), [plantilla de agente persistente](../04-propuesta-agentica/viabilidad/2026-12-11-plantilla-persistent-agent.md) y [selección de tecnologías](../../../investigacion/archivo/diseno/2026-12-11-agente-finanzas/seleccion-y-descarte.md).

## Hermes y LangGraph, con los mismos casos

Los dos condujeron el mismo núcleo, sin un modelo de lenguaje, tres veces cada uno y con un ciclo por minuto. — Explícito (ensayo del 2026-12-16)

| Medida | Hermes 1.0.4 | LangGraph 1.3.1 |
|---|---|---|
| Corte, repetición, respuesta de Daniel, correo falso y registro | 15 de 15 | 15 de 15 |
| Filas repetidas | Ninguna | Ninguna |
| Segundos para retomar un corte | De 8 a 68 | 1 |
| Memoria en reposo | De 142 a 357 MB | 107 MB |
| Horario | Incluido | No viene en el paquete abierto |
| Navegador, bóveda y mensajería | Incluidos; apagados en el agente | No vienen |
| Pausa a mitad de un flujo | Sin probar | 24 de 24, el 2026-12-15 |

Las seis copias del libro terminaron con las mismas filas.

**Una falla que encontró la prueba.** Con un horario por hora, Hermes no retomaba un ciclo cortado: esperaba al siguiente turno. Se corrigió en el conductor. Al encender, si quedó un ciclo a medias, se corre de inmediato. La misma prueba pasó después del arreglo.

**Límites.** Son cinco casos en un solo equipo. LangGraph corrió con un conductor pequeño, escrito para esta prueba, y sin aislamiento. n8n no se instaló.

Se repite con `conductores/comparar_conductores.py`, en el [laboratorio](../../../laboratorio/finanzas/README.md). Necesita un entorno con las versiones de [viabilidad](../../../laboratorio/viabilidad/README.md).

## Cómo entra la información

| Vía | A favor | En contra | Evidencia |
|---|---|---|---|
| MCP del ERP o Plaid | Oficial y con permisos | Falta exponer tarjeta, millas e inventario | ERP ficticio |
| Correo | Llega solo | El permiso alcanza todo el buzón | Servicio inventado |
| La persona descarga | Permitida y simple | Sigue siendo manual | Probado |
| Playwright con recorrido fijo | Repetible y sin modelo | Se rompe si la página cambia; LifeMiles rechazó el navegador automático | Sitio inventado |
| Navegador de Hermes, con la persona | Lee páginas sin una API | Quedó incompleto y confundió un dato | Una cuenta personal |
| Navegador gestionado | La entrega a la persona ya viene hecha | Las páginas pasan por otro proveedor (P-03) | Documentado |

El análisis completo está en [posibilidades del navegador](../04-propuesta-agentica/viabilidad/2026-12-11-navegador-posibilidades.md). La comparación de modelos está en [resultados y límites](4-resultados-y-limites.md).

## Cómo cambió la decisión

| Fecha | Qué se decidió | Por qué |
|---|---|---|
| 2026-12-10 | Playwright, n8n y LangGraph, para el laboratorio de facturas | Un recorrido fijo y comprobable |
| 2026-12-11 | LangGraph, seleccionado. Hermes, fuera del piloto | Los datos no debían salir y no se quería otro agente general |
| 2026-12-14 | Cuatro rutas; se recomienda reforzar la habilidad de Daniel | Es lo más rápido y evita un tercer categorizador |
| 2026-12-15 | La autonomía es el destino | Daniel debería recibir el resultado |
| 2026-12-16 | Hermes entra como ensayo | Trae piezas hechas: el ciclo completo corrió en un día |

## Qué haría cambiar de opción

| Si ocurre esto | Conviene |
|---|---|
| El módulo de gastos exporta con el formato del libro (P-29) | Esa vía |
| Daniel comparte sus reglas, acepta los controles y se quiere lo más rápido | Reforzar su habilidad |
| Varias personas aprueban, o el agente pasa a un servidor | LangGraph |
| Ninguna plataforma autoriza la navegación con Hermes | Tarea programada o LangGraph |
| El trabajo actual toma poco tiempo y tiene pocos errores (P-09) | No automatizar más |

**Sin confirmar:** las condiciones de la licencia de n8n para uso interno, y el costo y el tiempo de construir la opción con LangGraph.
