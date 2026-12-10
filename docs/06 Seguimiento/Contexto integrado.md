---
fecha: 2026-12-10
autor: chatgpt
estado: borrador
tipo: contexto-integrado
---

# Contexto integrado de entendimiento e investigación

## Base compartida

La carpeta de trabajo elegida por Natalia es Documents/GitHub/Automatizacion funciones de PM (el nombre físico termina con un espacio). La documentación vigente se consulta en docs/; los originales confidenciales de fuentes/ no se copian ni se publican. Esta síntesis integra documentación de trabajo, no chats privados.

## Alcance operativo actualizado

Según README.md y docs/02-entendimiento/IFCORE-619-levantamiento.md, el proyecto trata del trabajo manual de Daniel en Finanzas, no del desarrollo de project management del equipo técnico. Miki define prioridades; Daniel valida el proceso; Fabián es la contraparte técnica; Natalia conduce el trabajo.

El levantamiento IFCORE-619 está en fase de entendimiento. Su correspondencia con T4 (categorización de transacciones), T6 (vuelos y fidelización) y T9 (reembolsos de vuelos cancelados) es una lectura propuesta que Daniel y Fabián deben confirmar. No equivale a requisitos aprobados. T7, recuperación de facturas, conserva su identidad propia.

## Método común

Modelar por tarea proceso, datos, reglas y control; distinguir Explícito, Inferido y Por confirmar. Validar con Daniel antes de cerrar el modelo; acordar diseño y autonomía antes de construcción para operación. Medir línea base y validación en paralelo. El código calcula; el modelo puede orquestar y explicar resultados comprobados.

## Investigación técnica que se conserva

n8n, LangGraph, harness y tools Playwright constituyen la hipótesis técnica investigada y la base de un laboratorio sintético. El laboratorio de facturas demuestra controles locales, no valida el proceso financiero de IFCORE-619 ni autoriza implementar cuentas reales.

La propuesta previa de Expedia como piloto se refiere a la exploración de soportes T7; no reemplaza la priorización actual del levantamiento. No se reactivan Hermes ni Skyvern por esta integración.

Separar estado de ejecución, registro de efectos, conocimiento RAG aprobado y secretos. Las sesiones deben aislarse por organización y cuenta. El correo asociado a un login no concede lectura del buzón. Correo, bancos y entrega final a Claude siguen sujetos a su alcance y validación.

## Evidencia y fuentes

- Documentación del proceso: README.md, docs/00-metodologia.md, docs/01-contexto/actores.md y docs/02-entendimiento/IFCORE-619-levantamiento.md de esta carpeta.
- Observación: docs/02-entendimiento/sesiones/2026-12-09-observacion.md, borrador pendiente de validación.
- Investigación y evidencia sintética: CONTEXTO_COMPARTIDO.md y docs/05 Reuniones y fuentes/Fuentes de investigacion.md de la copia de investigación Inflight, publicada inicialmente en el repositorio privado.
- Playwright: https://playwright.dev/python/docs/auth
- LangGraph: https://docs.langchain.com/oss/python/langgraph/persistence

Las capacidades técnicas se comprobarán nuevamente al diseñar una integración concreta. Esta nota no incorpora ni confirma detalles de versiones de protocolo contenidos en otras investigaciones.

## Diferencias resueltas y abiertas

| Tema | Criterio de integración |
| --- | --- |
| Nombre PM | Alcance operativo: Finanzas; se conserva el nombre histórico |
| Prioridad Expedia | Hipótesis de T7, separada del levantamiento T4/T6/T9 |
| Pruebas del laboratorio | Evidencia sintética técnica, no validación de negocio |
| Accesos | Titular, administrador, MFA, suplente y permisos pendientes |
| Reglas de Daniel | Obtener MD/blueprints, plantilla sin datos y ejemplos sintéticos |
| Datos externos | P-03 y consentimiento por resolver; no trasladar originales |
| Git | Dos historiales locales apuntan al mismo remoto; no sobrescribir ni forzar historia |

## Siguiente trabajo

Contrastar esta síntesis con el levantamiento vigente; cerrar su interpretación con Daniel y Fabián; recopilar los artefactos de reglas y formatos; preparar los cuatro modelos de cada tarea. Mantener los cambios de cada asistente separados y registrar quién validó cada conclusión.
