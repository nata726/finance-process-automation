# Hermes como conductor: propuesta y resultados

**Estado:** borrador para revisión de Natalia · **Fecha:** 2026-12-16 · **Ticket:** IFCORE-619

Base: el código y la política de seguridad de Hermes 1.0.4 (commit `3158e077`), y el [ensayo](../README.md). No elige la tecnología: eso es de Fabián y de Miki ([P-40](../../../docs/01-contexto/preguntas-abiertas.md)).

## Resultado con un modelo local

`qwen3.5:9b` con Ollama 0.30.8, 2026-12-16, cuando el laboratorio solo tenía T4. Tres demostraciones de dos vueltas, con una ventana de 65 536 tokens y temperatura 0.

| | 1 | 2 | 3 |
|---|---|---|---|
| Libro final | Correcto | Correcto | Correcto |
| Hermes terminó | No: escribió mal una herramienta. La segunda vuelta completó el lote | Sí | Sí |
| Lo que dijo a la persona | Falso | Falso | Correcto en la primera vuelta |
| Tiempo | 78 s | 510 s | 161 s |

**Qué cambió por esto:** el informe lo escribe el código y Hermes solo lo muestra. Falta repetirlo con el paquete completo y un modelo real.

## La propuesta

**Usar Hermes como la cara del agente, no como su cerebro contable.** — Inferido

- **Nuestro núcleo** aplica reglas, concilia, escribe y verifica.
- **Hermes** inicia el trabajo, explica los pendientes y conversa con Daniel.
- **Todo corre en el equipo,** incluido el modelo, si el modelo local pasa las pruebas.

Se justifica solo si esa conversación le ahorra tiempo a Daniel. Para procesar el lote no hace falta un agente: el núcleo lo completa sin él. — Explícito (ensayo)

```mermaid
flowchart LR
    subgraph client ["Persona"]
        danielChat["Daniel"]
    end
    subgraph gateway ["Conductor"]
        hermes["Hermes, aislado"]
    end
    subgraph service ["Código propio"]
        herramientas["Herramientas por MCP local"]
        nucleo["Reglas, conciliación y escritura"]
        recorrido["Navegador de recorrido fijo"]
    end
    subgraph datastore ["Datos"]
        copiaExcel["Copia del Excel"]
        registro["Registro de lotes"]
    end
    subgraph external ["Fuera del núcleo"]
        modeloLocal["Modelo local"]
        portal["Portal del extracto (falta P-32)"]
    end
    danielChat <-->|"Pregunta y decide"| hermes
    hermes -->|"Pide un paso"| herramientas
    herramientas -->|"Ejecuta"| nucleo
    herramientas -->|"Trae el extracto"| recorrido
    nucleo -->|"Escribe lo verificado"| copiaExcel
    nucleo -->|"Anota el efecto"| registro
    herramientas -.->|"Respuestas como datos"| modeloLocal
    recorrido -.->|"Solo lee"| portal
```

## Qué se aprovecha del repositorio

| Hermes ofrece | Qué proponemos | Por qué |
|---|---|---|
| Conexión con herramientas por MCP, con lista de permitidas | **Usar** | Funcionó: el modelo vio solo nuestras siete herramientas |
| Modelos locales | **Seguir probando** | El primero, de 9 mil millones de parámetros, no informó de forma fiable ([resultado](../README.md)). Los datos no salen del equipo. Exige una ventana de 64 000 tokens |
| Mensajería (Slack, WhatsApp y otras) | **Después** | Es lo que más aportaría a Daniel. Abre una entrada nueva: necesita P-03 y probar quién responde |
| Tareas programadas | **Después,** o usar las del sistema | Puede ejecutar un programa sin modelo. Su programador vive en un proceso permanente |
| Marca los resultados de herramientas como datos no confiables | **Usar** | Ayuda contra órdenes escondidas en una descripción. No es una garantía |
| Navegador propio | **No usar** con portales | Ejecuta código que escribe el modelo. Nuestro recorrido es fijo |
| Memoria y habilidades que el agente edita solo | **Apagar** | Las reglas contables cambian solo con aprobación |
| Terminal, archivos y complementos | **Apagar** | El lote no los necesita |

## Persistente y ágil

- **Persistente** es que el trabajo sobreviva, no que el agente esté siempre encendido. El estado está en el registro de lotes: Hermes puede morir o reiniciarse sin perder nada. — Explícito (ensayo)
- **Propuesta:** que el equipo lo despierte por horario o cuando llegue un extracto, haga el lote y se cierre. Un proceso permanente solo hace falta cuando haya mensajería. — Inferido
- **Agilidad:** con el modelo simulado, la demostración completa, que son dos lotes, tarda unos 20 segundos. Con el modelo local probado tardó entre 78 y 510 segundos.

## Navegar la web

Hermes pide «trae el extracto» y un recorrido fijo lo hace: solo entra a un sitio, solo lee, y si la página cambia o pide un código, se detiene y llama a la persona. — Explícito (ensayo, portal ficticio)

**Inicio de sesión: observado en un sitio real** — Explícito (prueba de Natalia con su cuenta personal, en la aplicación de Hermes 1.0.5, 2026-12-16; capturas no versionadas)

- **Qué pasó:** el navegador en segundo plano recibió «Access Denied» del programa de millas. El navegador visible de la aplicación sí cargó la página. Natalia lo dejó en la dirección exacta de entrada, un acceso guardado rellenó el formulario y Hermes leyó la cuenta en 26 segundos. El primer intento había tardado cinco minutos y medio, sin entrar.
- **Qué enseña:** hay que empezar en la dirección exacta de entrada, en un navegador visible.
- **Dónde falló:** Hermes atribuyó a la aerolínea el progreso de millas total. Por eso el dato lo extrae el código, con una captura para comprobarlo.
- **Qué no demuestra:** que el sitio permita automatizar, que funcione cuando venza la sesión o pida un código, ni que sirva para la cuenta de la empresa. Una cuenta personal no es evidencia para T6, que queda limitada a la de la empresa.
- **Riesgos vistos:** la clave quedó en la bóveda de Hermes, el modelo elegido parecía estar en la nube, y Hermes creó y modificó por su cuenta una habilidad para iniciar sesión.

**American Airlines no permite este uso sin autorización escrita,** ni a un programa ni a un agente ([enlaces y condiciones](../../../agente/integraciones/portales/ENLACES.md)). Para T6, la persona abre el enlace, entra y aporta el dato, o se pide el permiso. — Explícito lo que dicen las condiciones

**Qué se propone, solo donde el sitio lo permita** — Inferido: la persona entra en una ventana visible, o el código usa un acceso guardado si Miki lo autoriza; el código de verificación siempre lo pone la persona; nuestro programa lee los datos. Ya está probado en un sitio inventado ([README](../README.md)). No se disfraza el navegador para evitar un bloqueo.

- **Bancos:** faltan sus condiciones de uso y la autorización de Miki ([P-32](../../../docs/01-contexto/preguntas-abiertas.md)).
- **Expedia:** queda fuera, porque sus condiciones prohíben el acceso automatizado ([P-31](../../../docs/01-contexto/preguntas-abiertas.md)).
- **Búsqueda abierta en internet:** técnicamente posible, pero en otro perfil y sin acceso a los datos de Finanzas. Mezclar páginas desconocidas con el Excel es el riesgo que más conviene evitar.

## Por tarea

| Tarea | Qué haría el núcleo | Qué aportaría Hermes | Cuándo |
|---|---|---|---|
| **T4, categorización** | Todo el lote | Iniciar, explicar los pendientes y recoger la respuesta de Daniel | Ahora, con datos ficticios |
| **T9, vuelos cancelados** | Buscar el abono en los movimientos, comparar importes y llevar la lista | Leer un aviso pegado por Daniel y proponer el caso | Después de T4: usa sus movimientos. Falta saber si hay casos suficientes (P-T9-01) |
| **T6, millas y puntos** | Listar los vuelos y registrar el resultado | Pedir a Daniel los datos que falten, vuelo por vuelo | Al final: sin Expedia ni integración, la evidencia sigue siendo manual (P-31, P-42) |

## Seguridad

**El principio:** la política de Hermes dice que el único límite real frente a un modelo es el sistema operativo. Sus aprobaciones y filtros son ayudas. — Explícito (`SECURITY.md`, 2.2)

**Lo que hizo Hermes por su cuenta en las pruebas, y cómo quedó** — Explícito (ensayo):

| Hallazgo | Control |
|---|---|
| Por defecto toma prestadas las sesiones de otros asistentes del equipo | Apagado, y sin permiso para leer la carpeta personal |
| En el modo de una orden omite sus aprobaciones | Los permisos están en nuestras herramientas |
| En el primer arranque descargó unos 800 MB e intentó instalar cuatro complementos | Red cerrada y configuración de solo lectura |
| Deja un proceso en segundo plano al terminar | Se cierra siempre |
| Esconde las herramientas detrás de un buscador que amplía el catálogo | Apagado |

**Un error nuestro, corregido:** la primera regla de red no bloqueaba internet. Se descubrió al comprobarla, y ahora hay una prueba que lo vigila.

**Lo que sigue abierto:**

- El aislamiento usa `sandbox-exec`, una función de macOS que Apple marca como obsoleta. Sirve para el ensayo. Para operar, un contenedor o un equipo dedicado.
- El servidor de herramientas corre dentro del mismo aislamiento que Hermes: puede escribir en la copia, y por eso Hermes también podría si alguien tomara su proceso. Para operar, conviene que escriba otro usuario.
- El resto de las carpetas del sistema se puede leer; solo se bloquea la personal.
- Hermes tuvo avisos de seguridad altos en noviembre y diciembre de 2026, corregidos antes de la 1.0.4. Cada actualización repite estas pruebas.

## Opciones

| Opción | A favor | En contra |
|---|---|---|
| 1. Núcleo con una tarea programada | Lo más simple y seguro. Ya funciona | Daniel no conversa con él |
| 2. Hermes conduce el núcleo | Conversación, mensajería y modelos locales ya hechos | Una plataforma grande que cambia cada pocos días |
| 3. LangGraph conduce el núcleo | Pausas y aprobaciones probadas en el laboratorio | Hay que construir la conversación |
| 4. Híbrida: Hermes conversa, LangGraph ejecuta | Cada uno en lo suyo | Dos sistemas que mantener. El núcleo ya guarda el estado, así que LangGraph solo se justifica si aparecen flujos con varias aprobaciones |

**Recomendación** — Inferido: seguir con la 2 como ensayo y conservar la 1 como referencia. Adoptar Hermes solo si, con un modelo real:

1. da el mismo resultado que la opción 1 en todos los casos;
2. explica los pendientes de forma que Daniel los resuelva más rápido;
3. no supera ningún límite de seguridad.

## Próximos pasos

1. Que el informe a la persona lo escriba el código, y probar un modelo más capaz (decide Natalia).
2. Correr los 18 casos tres veces, con Hermes y con la opción 1.
3. Conectar LangGraph al mismo núcleo y comparar.
4. Mostrarle a Daniel cinco pendientes explicados y medir si le sirve.
5. Solo después: datos reales, con P-03 resuelta.
