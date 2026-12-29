---
fecha: '2026-12-11'
tipo: investigacion
tema: arquitectura
estado: borrador
tarea: T4
validacion: pendiente
vigencia: respaldo
---

# Tecnologías seleccionadas, condicionadas y excluidas

**Inferido — selección para revisión:** los estados siguientes describen el primer ensayo de T4, no una compra ni un despliegue aprobado. Descartar una opción del piloto no demuestra que el producto sea inviable en general. Respaldo: R1–R6 y D1–D3 del [registro](fuentes-y-trazabilidad.md).

| Opción considerada | Estado propuesto | Motivo y condición | Fuente |
| --- | --- | --- | --- |
| LangGraph | Seleccionado para ensayo | Conductor, pausas y recuperación; reglas y efectos mantienen controles propios | R1–R4, O4–O6 |
| create_agent | Harness recomendado para T4 | Componer análisis acotado, tools y controles según el proceso conocido | R1, O1 |
| SkillsMiddleware | Seleccionado como componente a probar | Mantener una skill aprobada por tarea, con lectura limitada | R1, O2–O3 |
| Deep Agents SDK / create_deep_agent | Alternativa condicionada | Evaluar si contexto amplio, planificación y delegación reducen trabajo real de mantenimiento | R1, O2 |
| Plantilla Persistent-Agent y entorno administrado | Fuera del primer ensayo; condicionado | Patrones útiles; dependencias de runtime, permisos, datos y compatibilidad por resolver | R2, R6 |
| SQLite | Candidato del ensayo local | Persistencia duradera sencilla de comprobar; no prueba disponibilidad continua | R2–R4, O4 |
| PostgreSQL y Store duradero | Candidato operativo | Estado y memoria con control de concurrencia; confirmar infraestructura y respaldo | R2, O4–O5 |
| n8n | Activación condicionada | Iniciar o consultar; no duplicar programación ni el harness | R1–R3 |
| Playwright | Ejecutor seleccionado, incorporación por etapa | Recorridos y descargas programados; primero portal ficticio, después accesos permitidos | D1, D5, R5, O7 |
| Playwright MCP | Opcional, no requisito | Explorar tools si aporta valor; no entregar navegación general por defecto al modelo | R3, R5 |
| Pinecone | Aplazado hasta tener base de comparación | RAG autorizado y reemplazable; demostrar mejora frente a consulta exacta | R4–R5, O8 |
| ERP / MCP como origen de lectura | Prioridad de acceso y validación para EE. UU. | Confirmar acceso de consulta y exportación: según P-05, Plaid ya alimenta el módulo; no presuponer navegación bancaria | D9 P-05/P-33, D3 |
| Escritura por MCP del ERP | Posterior y condicionada | Verificar operaciones, destino y permisos; no duplicar al equipo | D3 P-29, R1 |
| Lectura de correo | Fase futura | Alcance propio; lector separado sin herramientas de escritura | D1–D3, R3 |
| Firecrawl | Aplazado | Solo recuperación de documentación web autorizada cuando se justifique | R3 |
| Chainlit | Excluido del diseño activo | Decisión de alcance de la exploración; no hace falta otra interfaz para probar T4 | R3 |
| Grafana | Aplazado | Alertas de operación si la necesidad se demuestra; usar eventos depurados | R5 |
| LangSmith | Servicio condicionado | Disciplina de evaluación desde el inicio; trazas externas sujetas a política de datos | R1, R5 |
| Skyvern, Ollama y Hermes | Excluidos del piloto vigente | Conservar la elección de Playwright; no reactivar motores anteriores ni incorporar otro agente general | D6, R5 y [pendientes existentes](../../../pendientes-para-documentacion.md) |
| Escritura libre, shell y reglas que se reescriben | Excluidas del primer ensayo | No necesarias para el contrato de T4; reducen la posibilidad de demostrar límites | R1, R3–R4 |

## Precisión de implementación

**Inferido:** para aplicar estas decisiones se propone Python con csv, Pydantic y Decimal; openpyxl queda condicionado a la compatibilidad del libro. FastAPI puede servir como interfaz HTTP y OpenTelemetry como instrumentación posterior. Microsoft Graph para recálculo no se selecciona sin resolver sus permisos y el escenario de uso. Estos componentes son candidatos, no servicios que deban desplegarse todos. La [matriz de implementación](herramientas-y-controles.md), R10, explica pruebas y límites con fuentes oficiales H1–H10.

## Qué tuvimos en cuenta al investigar

| Tema | Qué se examinó | Conclusión actual y etiqueta | Dónde está el análisis |
| --- | --- | --- | --- |
| Proceso financiero | Pasos, datos, reglas y controles de T4 | Explícito documental: hay borradores y dependencias sin validar | [Modelos](../../modelos/t4-borradores.md), D3 |
| Navegación | Descarga, sesión vencida, límites de dominios y alternativas de acceso | Inferido: usar vía permitida sin navegador cuando exista y Playwright supervisado donde se autorice | D5, R5 |
| Harness | create_agent frente al ensamblado Deep Agents y sus permisos | Inferido: primera configuración acotada para T4 | R1, R3 |
| Persistencia | Objetivos, eventos, horarios, pausa, aprobación y recuperación | Inferido: objetivo duradero con lotes finitos y diario de efectos | R2, R4 |
| Memoria y RAG | Contexto, Store, checkpoints, correcciones y búsqueda semántica | Inferido: separar capas y medir antes de añadir RAG | R2–R5 |
| Integridad financiera | Cálculo en código, duplicados, corte y Excel | Inferido: demostrar conservación y recálculo requerido, no confiar en la redacción | D2, R4–R5 |
| Operación | Canal, ERP, observabilidad, datos externos y responsables | Por confirmar: condiciones corporativas y frontera con la plataforma | D1, D3, R5 |

**Inferido — ajuste visible respecto a D1:** la hipótesis allí propone Deep Agents propio; esta carpeta propone create_agent como refinamiento del harness, sin cambiar sus seis responsabilidades. La publicación se mantiene como operación controlada del flujo. El navegador puede ser un trabajador Playwright aislado para recorridos grabados. Estos ajustes requieren revisión; no se incorporan aquí a docs/.

**Por confirmar:** no hay un ensayo comparativo ejecutado que demuestre superioridad de precisión, duración o consumo. La recomendación responde al alcance de T4 y debe pasar las [pruebas](plan-de-validacion.md).
