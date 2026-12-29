---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Arquitectura lógica y diagramas

**Inferido — hipótesis de diseño:** los diagramas muestran responsabilidades y permisos propuestos, no servicios ya desplegados. Un proceso puede agrupar varios bloques. Fuentes: D1–D4, R1–R4 y O1–O8 del [registro](fuentes-y-trazabilidad.md).

![Vista lógica del agente persistente](diagramas/arquitectura-finanzas.svg)

[Ampliar SVG](diagramas/arquitectura-finanzas.svg) · [Editar Mermaid](diagramas/arquitectura-finanzas.mmd)

Para revisar únicamente lo que se montaría primero, abrir la [vista corta del ensayo](primer-ensayo.md).

**Alcance de esta vista:** recorrido supervisado para el piloto. El [objetivo automático con revisión por excepción](operacion-automatica.md) amplía la operación mediante una política autorizada; no elimina sus controles. Esta distinción es una propuesta Inferida a partir del objetivo de Natalia del 2026-12-11.

## Arquitectura y flujo de autoridad

**Inferido:** n8n es candidato a activación si el runtime no asume ya ese papel. El registro de acceso valida el evento; LangGraph recupera el trabajo, ejecuta código y solicita al modelo análisis acotado. La revisión habilita un efecto específico tras revalidar el estado, no un permiso general. El navegador y los secretos permanecen separados del modelo. Las conexiones posteriores no están habilitadas. Fuentes: D1, R1–R4.

```mermaid
flowchart LR
    subgraph entrada ["Activación y acceso"]
        activador["Evento, archivo o solicitud"]
        acceso["Identidad y objetivo activo"]
        captura["Exportación ERP, archivo o Playwright ficticio"]
    end
    subgraph ejecucion ["Un asistente lógico"]
        conductor["LangGraph: objetivo, lote y siguiente paso"]
        agente["create_agent y skill aprobada"]
        consultas["Tools acotadas de consulta"]
        codigo["Código: normalizar, aplicar reglas y validar copia"]
    end
    subgraph revision ["Revisión y entrega"]
        persona["Daniel o revisor autorizado"]
        control["Validar aprobación, versiones y efecto"]
        publicacion["Publicar copia e informe"]
    end
    subgraph memoria ["Persistencia con responsabilidades separadas"]
        diario["Objetivos, eventos, revisiones y efectos"]
        checkpoint["Checkpoint por hilo"]
        conocimiento["Memoria aprobada entre lotes"]
    end
    subgraph posterior ["Posterior y condicionado"]
        rag["Pinecone: contexto autorizado"]
        erp["Escritura ERP por interfaz autorizada"]
    end
    activador -->|"Registra evento"| acceso
    acceso -->|"Admite trabajo"| conductor
    acceso -->|"Permite origen"| captura
    captura -->|"Archivo aislado"| codigo
    conductor -->|"Orquesta"| codigo
    conductor -->|"Analiza ambigüedad"| agente
    agente -->|"Consulta evidencia"| consultas
    conductor -->|"Presenta copia validada"| persona
    persona -->|"Decisión autenticada"| control
    control -->|"Revalida estado y permiso"| conductor
    control -->|"Solo si sigue vigente"| publicacion
    conductor -->|"Lee y actualiza"| diario
    conductor -->|"Guarda y recupera"| checkpoint
    consultas -->|"Solo lectura"| conocimiento
    consultas -.->|"Etapa RAG"| rag
    publicacion -.->|"Integración posterior"| erp
```

**Explícito documental:** P-05 señala el acceso de lectura al módulo/MCP como bloqueo actual de EE. UU.; P-33 pregunta si se requiere el extracto oficial. **Inferido:** preferir esa fuente existente antes de navegación bancaria. El bloque posterior ERP representa escritura, no excluye usar el módulo como origen. Fuente: D9.

**Inferido:** control consulta el estado vigente antes de publicar; la copia ha pasado validaciones y la decisión está ligada a su contenido. El objetivo puede estar pausado aunque un lote tenga aprobación anterior. La promoción a memoria revisada se hace por otro proceso. Fuentes: R2–R4.

## Recorrido de un lote

**Inferido:** el flujo siguiente representa el proceso futuro. Entrada inválida, control insuficiente y aprobación obsoleta dejan evidencia y bloquean la publicación. El rechazo cierra sin efecto; solo una corrección autorizada genera una revisión nueva. No se recicla una aprobación. Los 16 pasos se detallan en [paso a paso](paso-a-paso-t4.md). Fuentes: D2–D4, R4.

```mermaid
flowchart TB
    evento["Evento autorizado y deduplicado"] --> alcance{"Objetivo activo y acceso permitido"}
    alcance -->|"No"| pendiente["Conservar pendiente o rechazar sin efecto"]
    alcance -->|"Sí"| recuperar["Crear o recuperar lote y versiones"]
    recuperar --> entrada["Admitir y normalizar archivo permitido"]
    entrada --> seleccion["Código: corte, duplicados y reglas"]
    seleccion --> analisis["Agente: consultas permitidas y explicación"]
    analisis --> copia["Preparar copia y verificar integridad"]
    copia --> valido{"Controles suficientes"}
    valido -->|"No"| pendiente
    valido -->|"Sí"| revisar["Guardar revisión y esperar decisión"]
    revisar --> decision{"Decisión autenticada"}
    decision -->|"Rechaza"| rechazado["Cerrar lote sin efecto"]
    decision -->|"Corrige"| corregir["Conservar motivo y crear revisión nueva"]
    decision -->|"Aprueba"| vigencia{"Lote, permiso y versiones vigentes"}
    vigencia -->|"No"| corregir
    vigencia -->|"Sí"| registrar["Publicar copia y conciliar efecto"]
    registrar --> informe["Informe basado en evidencia"]
    informe --> entrega["Entrega autorizada y confirmación"]
    entrega --> continuar["Cerrar lote; objetivo sigue esperando eventos"]
    corregir --> recuperar
```

## Estados propuestos del lote

**Inferido:** estados conceptuales, no nombres de una API implementada. Cada transición se comprueba desde código; la redacción del modelo no marca por sí sola un lote como publicado o entregado. Fuentes: R3–R4 y O4–O6.

```mermaid
stateDiagram-v2
    [*] --> recibido
    recibido --> enCola: evento admitido
    recibido --> rechazado: evento no permitido
    enCola --> procesando: objetivo activo
    procesando --> esperaInsumo: falta dato o sesión
    esperaInsumo --> procesando: dato autorizado
    procesando --> esperaRevision: copia validada
    procesando --> fallido: fallo sin efecto
    esperaRevision --> rechazado: decisión de rechazo
    esperaRevision --> procesando: corrección con nueva revisión
    esperaRevision --> listoParaPublicar: aprobación vigente
    listoParaPublicar --> esperaRevision: estado o versión cambió
    listoParaPublicar --> publicando: permiso revalidado
    publicando --> efectoIncierto: resultado no confirmado
    efectoIncierto --> publicado: efecto conciliado
    efectoIncierto --> listoParaPublicar: ausencia de efecto probada
    publicando --> publicado: copia y efecto verificados
    publicado --> entregaPendiente: informe preparado
    entregaPendiente --> completado: entrega confirmada
    completado --> [*]
    rechazado --> [*]
```

**Inferido:** la pausa del objetivo es una condición independiente del estado del lote. Bloquea la admisión y los efectos nuevos; no borra una revisión ni deshace un archivo ya publicado. Un efecto incierto exige conciliación antes de reintentar. Publicado y entregado son estados distintos. Fuentes: R2–R4.

**Por confirmar:** nombres definitivos, persistencia instalada, transacciones, recuperación y eventos exactos del canal. El contrato que se implemente deberá hacer pasar las [pruebas](plan-de-validacion.md).
