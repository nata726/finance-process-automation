---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Boceto de propuesta para T4

## Pregunta

¿Qué podemos presentar a Fabián y preparar con datos ficticios mientras Daniel completa las reglas y los archivos pendientes?

## Respuesta corta

**Inferido — hipótesis de diseño:** un flujo pequeño que capture y normalice archivos, prepare la categorización con las reglas e historial, espere revisión y produzca una copia verificable con su informe. LangGraph conduce y el harness aplica controles. Los roles pueden vivir en el mismo proceso. Respaldo: [viabilidad](viabilidad-tecnica-t4.md), [propuesta agéntica](../../../docs/archivo/04-propuesta-agentica/propuesta-agentica.md) y [metodología](../../../docs/00-metodologia.md).

**Explícito documental:** T4 y la propuesta general siguen pendientes de validación. Este boceto complementa la investigación y no reemplaza los modelos, la propuesta de docs/ ni sus decisiones. Fuente: [inicio de la bóveda](../../../docs/00-inicio.md).

## Boceto y lectura

Abrir el [Canvas editable](boceto-t4.canvas) en Obsidian. El núcleo está a la izquierda; las extensiones posteriores a la derecha; controles y estado se agrupan debajo. El color distingue categorías de diseño y no acredita aprobación.

**Inferido:** todo el flujo siguiente es propuesto. Las líneas discontinuas muestran extensiones que no son requisitos para la primera prueba. LangGraph controla la secuencia completa; no se representa como otro agente de negocio. Fuente: [evidencia técnica](../referencias/evidencia-tecnica-t4.md), F01–F04.

```mermaid
flowchart TB
    captura["Captura de CSV e historial ficticios"]
    clasificar["Reglas y propuesta de categorización"]
    revisar["Daniel revisa el lote"]
    registrar["Preparar copia con cambios aprobados"]
    validar["Validar integridad y recálculo disponible"]
    salida["Copia e informe con evidencia"]
    detener["Detener y conservar pendientes"]
    rag["Pinecone: evaluación posterior"]
    navegador["Playwright: portal ficticio posterior"]
    operacion["n8n y observabilidad: posteriores"]
    plataforma["Entrega a plataforma: por confirmar"]

    captura --> clasificar --> revisar --> registrar --> validar
    validar -->|"Controles cumplidos"| salida
    validar -->|"Fallo o evidencia insuficiente"| detener
    rag -.->|"Contexto aprobado"| clasificar
    navegador -.->|"Entrada autorizada"| captura
    operacion -.->|"Disparador posterior"| captura
    salida -.-> plataforma
```

**Inferido:** si el recálculo no puede comprobarse, puede conservarse un borrador técnico identificado como pendiente, pero no publicarse un libro como resultado financiero validado. Fuente: evidencia técnica F17–F20 y [contrato](contrato-y-pruebas-t4.md).

## Base de la propuesta para Fabián

Todas las filas son propuestas **Inferidas**; se someten a revisión y no describen código ya implementado.

| Aspecto | Propuesta inicial | Respaldo |
| --- | --- | --- |
| Propósito | Reducir preparación y revisión repetitiva, manteniendo una explicación de cada resultado | Metodología y viabilidad; ahorro Por confirmar |
| Alcance | T4 con CSV, historial, reglas y libro ficticios | [Borradores T4](../modelos/t4-borradores.md) |
| Implementación candidata | Núcleo Python, conductor LangGraph, persistencia local y un trabajador por libro | Evidencia F01–F07; [contrato](contrato-y-pruebas-t4.md) |
| Capa de lenguaje | Inicialmente explica ambigüedades; proponer categorías sería una ampliación de alcance por validar | [Categorizador](../../../docs/archivo/04-propuesta-agentica/agentes/agente-categorizador.md) y viabilidad |
| Control humano | Daniel revisa propuestas y lote; la herramienta de registro comprueba la aprobación y la versión antes de escribir una copia | [Registro](../../../docs/archivo/04-propuesta-agentica/agentes/agente-de-registro.md), evidencia F03 |
| Datos y seguridad | Rutas y acciones limitadas; secretos fuera del modelo, del RAG y de las notas; eventos depurados | Evidencia F07, F14, F16, F21 |
| Éxito del laboratorio | Resultado esperado reproducido, errores detectados y repetición sin duplicar efectos | Contrato de pruebas y metodología |
| Entrega inicial | Propuesta de cambios, copia técnica si corresponde, informe y pendientes; sin envío externo automático | Contrato, destino de integración Por confirmar |
| Evolución | Playwright en portal ficticio; evaluación de Pinecone; después programación y observación según necesidad | Evidencia F08–F16, F22–F24 |

## Qué preparar mientras llega el complemento

**Inferido:** avanzar en el contrato ficticio de entradas, los resultados esperados, el mapa de herramientas permitidas y las pruebas de corte, historial ambiguo, reenvío, reinicio y preservación del libro. Son experimentos técnicos separados del proceso oficial. El detalle ya está en [contrato y pruebas](contrato-y-pruebas-t4.md); no se crean nuevas reglas empresariales.

**Inferido:** el primer entregable de implementación candidato será una ejecución manual local con evidencia. El piloto con aceptación real requiere completar las fases y validaciones de la metodología. No se promete operación continua, precisión ni ahorro antes de medirlos.

## Qué depende del complemento pendiente

Esta tabla remite a dependencias existentes; no crea otro registro de preguntas ni solicita contraseñas.

| Dependencia | Qué condiciona | Fuente y etiqueta |
| --- | --- | --- |
| MD y reglas depuradas, catálogo y ejemplos resueltos | Fidelidad de categorías, ambigüedades y excepciones | [Levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md), AS-1, E-1, E-2, E-3, E-7 — Por confirmar |
| Formato de CSV y significado de fechas e identidad | Importación, bordes temporales y duplicados | Levantamiento P-26, E-6 — Por confirmar |
| Estructura y dependencias del libro | Herramienta de escritura y motor de recálculo | Levantamiento P-27, E-4, E-5 — Por confirmar |
| Destino y frontera con el ERP | Integración y ausencia de duplicación con el equipo técnico | Levantamiento E-11, E-13, E-14 — Por confirmar |
| Permisos, frecuencia y operación | Datos externos, disponibilidad, intervención y canal de entrega | Levantamiento E-8 y [restricciones](../../../docs/03-restricciones-y-riesgos/restricciones-y-criterios.md) — Por confirmar |

## Referencias y estado

- [Viabilidad técnica](viabilidad-tecnica-t4.md): fundamento y límites.
- [Evidencia técnica](../referencias/evidencia-tecnica-t4.md): documentación oficial.
- [Contrato y pruebas](contrato-y-pruebas-t4.md): comportamiento verificable.
- [Borradores de T4](../modelos/t4-borradores.md): proceso actual y procedencia.
- [Especificación JSON Canvas](https://jsoncanvas.org/spec/1.0/), consultada el 2026-12-11: formato técnico del boceto, no evidencia de viabilidad del agente.

**Explícito sobre esta entrega:** se preparan un boceto y una nota de investigación; no se implementa ni se prueba aquí el agente.

## Extensión de persistencia para explorar

Ver [agente persistente para T4](agente-persistente-t4.md) y [revisión de la plantilla](../referencias/revision-persistent-agent.md). Inferido: este boceto continúa representando el trabajo de un lote; el objetivo duradero, los eventos, la memoria y la recepción de decisiones se estudian como una capa exterior. La extensión no cambia las aprobaciones ni acredita disponibilidad continua.
