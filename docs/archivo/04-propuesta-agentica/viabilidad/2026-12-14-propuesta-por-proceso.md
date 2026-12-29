---
tipo: viabilidad
diseno: "Automatización de Finanzas por proceso (investigacion/arquitectura/propuesta-automatizacion-finanzas.md)"
tareas:
  - T4
  - T6
  - T9
agentes:
  - asistente persistente
veredicto: viable-con-condiciones
fecha: "2026-12-14"
estado: borrador
vigencia: respaldo
---

# Viabilidad: propuesta de automatización por proceso

> **Vigencia (2026-12-23).** Queda de respaldo. Su veredicto es para un ensayo de T4, que está en pausa; hoy manda el [orden del correo del Gerente](../../../00-inicio.md). La valoración actual de cada proceso está en la [aplicabilidad](../../../04-automatizacion/aplicabilidad-por-proceso.md).

**Diseño revisado:** la [propuesta por proceso](../../../../investigacion/archivo/arquitectura/propuesta-automatizacion-finanzas.md) de la investigación, en sus tres formas · **Veredicto:** viable con condiciones, solo para el ensayo de T4 con datos ficticios · **Estado:** borrador

Se revisa con los [criterios de viabilidad](../../../04-automatizacion/criterios-de-viabilidad.md). Un diseño viable sigue siendo una hipótesis: ninguna tarea tiene su modelo validado por Daniel.

## Resumen

- **Qué propone.** Un solo asistente que prepara el trabajo, conserva el avance y espera la aprobación de Daniel antes de escribir en una copia del Excel. Empieza por un ensayo de T4 con datos ficticios, y presenta una ficha con un recorrido para cada uno de los once procesos del [mapa](../../../02-entendimiento/mapa-de-procesos.md). — Explícito (propuesta)
- **Veredicto.** Viable con condiciones como ensayo de T4. T6 y T9 son viables solo en una parte: registrar y dar seguimiento. Los otros ocho procesos no se pueden evaluar todavía, porque no tienen expediente ni modelo. — Inferido
- **Lo que le falta para ser una propuesta defendible:**
  - el veredicto por proceso, que se agrega aquí;
  - las alternativas para T4, que nadie había comparado;
  - el valor medido: no hay línea base ([P-09](../../../01-contexto/preguntas-abiertas.md));
  - el responsable de operarla.

  — Inferido
- **Decisión de Natalia (2026-12-14).** Para T4 se presentan cuatro rutas y se recomienda ensayar primero el refuerzo de la habilidad que Daniel ya usa, pidiendo en paralelo las respuestas sobre el módulo de gastos. Queda registrada como [P-40](../../../01-contexto/preguntas-abiertas.md), porque la elección final es de Fabián y de Miki. — Explícito (Natalia)

## Qué se revisó y cómo

| Qué | Dónde está | Se versiona |
|---|---|---|
| Nota de la propuesta | [investigacion/arquitectura/](../../../../investigacion/archivo/arquitectura/propuesta-automatizacion-finanzas.md) | Sí |
| Presentación de 14 páginas | Entrega local de la investigación | No |
| Secciones 14 a 25 del tablero de FigJam | [Tablero del proyecto](https://www.figma.com/board/KjpdP93daMh6ypFkp9f3SU?node-id=43-1867) | No |

Se contrastó con:
- el [informe de procesos](../../02-entendimiento/IFCORE-619-informe-de-procesos.md) y el [mapa de procesos](../../../02-entendimiento/mapa-de-procesos.md);
- los expedientes de las tres tareas del ticket;
- la [arquitectura mínima](../arquitectura-minima.md) y la [revisión del 2026-12-11](2026-12-11-diseno-agente-finanzas.md);
- la documentación oficial de las herramientas, consultada el 2026-12-14.

| Clave | Documento |
|---|---|
| T4-E, T4-M | [Entendimiento](../../../procesos/tareas-de-apoyo/T4-categorizacion/1-entendimiento.md) y [modelo](../../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md) de T4 |
| T6-E, T6-M | [Entendimiento](../../../procesos/4-puntos-de-fidelidad/1-entendimiento.md) y [modelo](../../../procesos/4-puntos-de-fidelidad/2-modelo.md) de T6 |
| T9-M | [Modelo](../../../procesos/tareas-de-apoyo/T9-vuelos-cancelados/2-modelo.md) de T9 |
| MAPA | [Mapa de procesos](../../../02-entendimiento/mapa-de-procesos.md) |
| HPP | [Herramientas por proceso](../herramientas-por-proceso.md) |
| AM | [Arquitectura mínima](../arquitectura-minima.md) |
| MET | [Metodología](../../../00-metodologia.md) |
| RyC, RI | [Restricciones y criterios](../../../03-restricciones-y-riesgos/restricciones-y-criterios.md) y [riesgos iniciales](../../../03-restricciones-y-riesgos/riesgos-iniciales.md) |
| P-xx, E-xx | [Preguntas abiertas](../../../01-contexto/preguntas-abiertas.md) y dudas del [levantamiento](../../../02-entendimiento/IFCORE-619-levantamiento.md) |
| `[S mm:ss]`, `[R mm:ss]` | [Sesión de observación](../../../02-entendimiento/sesiones/2026-12-09-observacion.md) y [reunión de arranque](../../../01-contexto/2026-12-09-reunion-arranque.md), del 2026-12-09 |
| `[LLC Lnn]`, `[36PP Lnn]` | Archivos de Daniel, que no se versionan; se citan por línea |

**Límites de esta revisión:**
- Los veredictos son Inferidos: salen de contrastar documentos, no de un ensayo.
- De las dos pruebas con datos ficticios, la de pausa y reanudación se ejecutó el 2026-12-15 y pasa. La de escritura en el Excel sigue sin ejecutar: falta el libro de la prueba (sección «Prueba mínima»).
- No se revisaron las condiciones de uso de cada plataforma; solo consta la de Expedia ([P-31](../../../01-contexto/preguntas-abiertas.md)).

## Veredicto por proceso

| Proceso | Veredicto | Qué es viable hoy | Condición principal | Quién la resuelve |
|---|---|---|---|---|
| Categorización del banco (PR-01 · T4) | Viable con condiciones | El ensayo con datos ficticios; después, una de las cuatro rutas de la sección siguiente | Validar el modelo; recibir el archivo de reglas y el motor (P-34), el Excel (P-27) y los CSV (P-26); decidir la ruta (P-40) | Daniel; Fabián y Miki para la ruta |
| Millas y puntos (T6) | Viable una parte | Registrar el resultado de cada vuelo y darle seguimiento, con la evidencia que aporte Daniel | Alcance y entregable (P-T6-M01 a M03 de T6-E); un caso de la cuenta de la empresa (P-T6-01); una vía permitida para Expedia y las cuentas (P-31, P-28) | Miki; Daniel; Fabián y Miki para Expedia |
| Vuelos cancelados (T9) | Viable una parte | Buscar el abono y llevar la lista de casos pendientes | Si es una rutina o un control ocasional (P-T9-01 de T9-M); plazo y tolerancia (U-T9-01 y U-T9-02); ver los avisos (P-11, P-30) | Daniel; Miki |
| Recibos y órdenes de compra (PR-02 · T10 y T11) | Todavía no | Nada: no tiene expediente ni modelo | Qué cubre el módulo de gastos (P-04) y una forma de leer el ERP sin la sesión de Daniel (P-05) | Fabián |
| Comparación con el LLM de TI (PR-03 · T13) | Candidato a no automatizar | Nada | Si la comparación sigue haciendo falta (P-36) | Fabián |
| Flujo de caja semanal (PR-04 · T2) | Todavía no | Nada: la rutina semanal no se ha observado | Observar la rutina; la copia al archivo principal (P-38); P-10 y P-15 | Daniel |
| Registro de seguros (PR-05 · T14) | Todavía no | Nada | Si entra al alcance (P-39); datos externos (P-03) | Miki |
| Categorización de Droneview (PR-06) | Todavía no | Nada | Si entra al alcance (P-39); es la última entidad en el orden R6 | Miki |
| Categorización de 36PP (PR-07) | Todavía no | Nada | Si entra al alcance (P-39); doble registro de una cuenta (P-37) | Miki; Daniel |
| Libro mayor de 36PP (PR-08 · T15) | Todavía no | Nada | Si entra al alcance (P-39) | Miki |
| Resumen semanal de ventas (PR-09 · T16) | Sin cambios propuestos | Ya funciona | — | — |

Fuentes y etiquetas:
- **Explícito:**
  - T4 ya se ejecuta con la habilidad del asistente de IA de Daniel (T4-E, «Propósito y alcance»).
  - En T6 no queda anotado el resultado (T6-M, «Resultado sin registro», [S 39:26]).
  - T9 parece un control ocasional (T9-M, sección 0).
  - PR-02 lee hoy el ERP con la sesión de Daniel (MAPA, ficha de PR-02, paso 1, [LLC L244]).
  - PR-09 ya está automatizado (MAPA).
- **Inferido:** los veredictos.
- **Por confirmar:** cada condición, con su pregunta.

**Sobre las fichas de PR-02 a PR-09.** La presentación las rotula «recorrido propuesto», pero sus cinco pasos son el proceso actual que describe el mapa. No son un diseño: son panorama. — Inferido de contrastar cada ficha con su ficha del MAPA

## Las cuatro rutas para T4

Hoy conviven dos soluciones para la categorización, y la propuesta agrega una tercera:
- la habilidad del asistente de Daniel, con un motor común y un archivo de reglas por entidad (T4-E, [LLC L65], [LLC L68]) — Explícito;
- el agente del módulo de gastos, que ya categoriza; a Daniel le falta poder exportar esas transacciones al Excel, y pidió ayuda para lograrlo [S 10:08–10:24], [S 14:29–15:37] — Explícito;
- el asistente nuevo de la propuesta — Explícito (propuesta).

| Ruta | Qué resuelve | Qué no resuelve | De qué depende | Esfuerzo relativo | Quién la opera |
|---|---|---|---|---|---|
| **A. Reforzar la habilidad actual** | Aprobación antes de escribir; comprobar que el archivo no esté abierto (K-03); registro de cada ejecución y de la revisión (K-14); cambios de reglas registrados (K-15); identidades de cuadre (I-1 a I-3) | Sigue en la sesión y en la cuenta de Daniel (RG-13); la exportación del banco sigue siendo manual | Que Daniel comparta el motor y las reglas (P-34) y acepte los cambios; qué se permite con su herramienta (P-03) | Bajo: no cambia el método de escritura, que ya está probado | Daniel |
| **B. Módulo de gastos con exportación** | Un solo lugar donde llegan y se categorizan los movimientos; es lo que pidió Daniel y lo que prefiere R5 | La escritura en el Excel sigue existiendo; la equivalencia con los textos exactos del libro, las marcas internas, el saldo y las decisiones reservadas | P-04, P-05, P-29, P-33 y P-36; E-14 | Por estimar por el equipo técnico | Equipo técnico |
| **C. Asistente nuevo** | Estado que sobrevive a un reinicio; aprobación ligada al lote; registro de lo escrito; operación fuera del chat de Daniel; base para otros procesos | De dónde lee (CSV o la ruta B); cómo escribe el Excel; quién lo opera; sería un tercer categorizador | E-14, P-03, P-05, P-29, P-34, P-27 y P-13 | Alto | Sin definir |
| **D. No automatizar más** | Nada nuevo, sin costo | Los riesgos conocidos siguen abiertos: K-03, K-09, K-14 y K-15 | La línea base (P-09), para saber si el costo actual lo justifica | Nulo | Daniel |

Los controles K-xx y las identidades I-x son los de T4-M, «Matriz de riesgos y controles» e «Identidades de cuadre». La estimación de esfuerzo es Inferida y no tiene medición.

**Cómo queda cada ruta frente a los criterios:**
- **La ruta A no cumple el criterio 6 (operación):** depende del equipo y de la cuenta de una persona. Sirve para cerrar pronto los riesgos del proceso actual, no como destino. — Inferido
- **La ruta C puede incumplir el criterio 2 (integración):** si el módulo de gastos ya cubre la categorización, construir otro categorizador duplica al equipo técnico (R8). Lo responde P-04. — Inferido
- **La ruta B es la única que atiende a la vez R5 y R8,** pero depende por completo de la capacidad de otro equipo. — Inferido

**Recomendación.** Ensayar la ruta A y pedir en paralelo las respuestas de la B. La C queda para después, si se justifica.
- La variante de 36PP del mismo motor ya tiene copia de seguridad antes de importar y una parada explícita para que Daniel apruebe (T4-E, [36PP L76–L88]). Llevar esos dos controles a Inflight es el cambio más pequeño. — Explícito la variante; Inferido el resto
- Sin línea base, el costo de la ruta C no tiene justificación medida. — Inferido

**Qué cambiaría la recomendación** — Inferido:

| Si… | Entonces |
|---|---|
| Miki no admite la herramienta actual de Daniel con datos de la empresa (P-03) | La ruta A deja de ser viable |
| Daniel no puede compartir el motor (P-34) | La ruta A no se puede reforzar desde fuera |
| Fabián confirma una exportación con el formato del libro (P-29) | Primero la ruta B |
| Miki exige ya la operación sin Daniel y existe dónde correrla (E-14) | La ruta C |
| La línea base muestra poco tiempo y pocos errores (P-09) | La ruta D |

## Los ocho criterios

Aplicados a la propuesta en conjunto.

| # | Criterio | Resultado | Evidencia | Condición o motivo |
|---|---|---|---|---|
| 1 | Acceso | Con condiciones | El ensayo no usa ningún acceso real. Para un piloto, Natalia no tiene acceso al módulo de gastos (P-05). PR-02 y Expedia se leen hoy con la sesión de Daniel (MAPA, PR-02; [cuenta de Expedia](../../../02-entendimiento/cuentas/expedia.md)) | No heredar la sesión de Daniel; P-05, P-31 y la titularidad de cada cuenta (P-28, P-30) |
| 2 | Integración | Con condiciones | El agente del módulo ya categoriza [S 10:08–10:24] y R8 pide no duplicar | P-04 y P-29; decidir la ruta (P-40) |
| 3 | Datos | Con condiciones en T4; no cumple todavía en el resto | En T4, el formato del CSV se infiere de otra entidad y las reglas vigentes no han llegado (T4-M, «Huecos de datos»; P-26, P-34). T6 no tiene registro histórico [S 39:26]. T9 no tiene clave de cruce confirmada (P-T9-03) | P-26, P-27 y P-34; casos de T6 y T9 |
| 4 | Cálculo | Cumple en T4; con condiciones en T9 | En T4, normalizar y categorizar son código, y el modelo solo explica (propuesta, paso 2). En T9, HPP propone que el modelo extraiga los datos del aviso | Todo importe se valida por código contra el movimiento |
| 5 | Seguridad | Cumple en el diseño de T4; con condiciones en el conjunto | La aprobación va ligada al contenido del lote y las credenciales quedan fuera del asistente (propuesta, pasos 5 y «Límites») | P-03: qué dato iría a qué servicio. El ensayo debe poder correr sin un modelo externo |
| 6 | Operación | No cumple todavía | No está decidido dónde corre ni quién lo opera (AM, «Qué falta decidir»; E-14). No hay aprobador suplente | E-14; un responsable con nombre; quién aprueba si Daniel no está (P-41) |
| 7 | Autonomía | Con condiciones | No hay umbrales (P-13, P-19). La propuesta aprueba el lote completo, y la metodología sube por tipo de caso y pide controles contra la aprobación por inercia (MET, «Autonomía») | Umbrales de Miki antes de medir; empezar en modo sombra |
| 8 | Prueba mínima | Con condiciones | La pausa con reanudación pasa con datos ficticios. La escritura en el Excel está sin ejecutar: falta el libro de la prueba ([pruebas de viabilidad](../../../../laboratorio/viabilidad/README.md), 2026-12-15) | Crear el libro ficticio en Excel, ejecutar la prueba de escritura y abrir el resultado en Excel |

**Qué significa «el trabajo continúa sin Daniel».** En la propuesta significa que el lote se prepara, que su estado sobrevive a un reinicio y que el silencio de Daniel lo deja pendiente (propuesta, paso 4). Es continuidad del estado, no del proceso. Daniel pidió que funcione aunque él no esté [S 33:55], [S 52:38–52:54]; para eso hace falta que Miki nombre a quien aprueba en su ausencia (P-41). — Explícito lo que dice la propuesta y lo que pidió Daniel; Inferido lo demás

## La escritura en el Excel

Es el riesgo técnico principal y debe ser la primera prueba.

**Cómo se escribe hoy.** El asistente de Daniel edita solo las partes necesarias del archivo y nunca lo guarda completo: guardarlo completo con una biblioteca o con una suite ofimática ya dañó el libro (T4-E, «Errores conocidos»; T4-M, K-01; [LLC L163], [LLC L176]). — Explícito

**Qué proponía el diseño.** HPP nombraba openpyxl como candidata para «registrar», con el recálculo por confirmar. — Explícito; se corrige en este cambio

**Qué dice la documentación oficial** (consultada el 2026-12-14) — Explícito:
- No lee todos los elementos de un archivo de Excel, y los que no lee se pierden al abrir y guardar con el mismo nombre ([tutorial](https://openpyxl.readthedocs.io/en/stable/tutorial.html)).
- No ajusta las fórmulas, tablas ni gráficos que dependen de las filas que se insertan o se borran ([edición de hojas](https://openpyxl.readthedocs.io/en/stable/editing_worksheets.html)).
- Nunca evalúa las fórmulas ([fórmulas](https://openpyxl.readthedocs.io/en/stable/simple_formulae.html)).

**Conclusión.** Guardar el libro real con esa biblioteca no es viable. Quedan dos salidas — Inferido:
1. **Conservar la edición localizada** que ya usa el asistente de Daniel, que es el único método con evidencia sobre el libro real.
2. **No escribir el libro:** entregar las filas nuevas listas para pegar. Daniel ya copia a mano al archivo principal (P-38).

La biblioteca sí puede servir para leer el archivo y verificarlo después de escribir. — Inferido; por probar

**Qué es «la copia».** El archivo de trabajo ya es una copia dedicada del libro maestro (T4-E, «Fuentes y abreviaturas», [LLC L116]). La propuesta escribe «en una copia» sin decir si es ese archivo o una copia de él. Si es otra, falta el paso que la lleva al archivo vivo, donde también escriben la conciliación con el ERP y la comparación con TI (T4-M, K-09). — Explícito el archivo de trabajo; Inferido el hueco

**Qué comprobar después de escribir** — Inferido; es una propuesta:
- que solo cambian las partes esperadas del archivo y el resto queda idéntico;
- que el número de fórmulas, formatos condicionales, validaciones y comentarios es el mismo antes y después;
- que las filas escritas son las aprobadas, releídas celda a celda;
- las identidades de cuadre I-1 a I-3 (T4-M, «Identidades de cuadre»);
- que los textos de catálogo son exactos (T4-E, «Textos y formatos exactos»);
- que el recálculo al abrir sigue activo y que el archivo estaba cerrado.

## La orquestación

Pausar un lote para que una persona apruebe, y retomarlo después de un reinicio, es una capacidad documentada de LangGraph — Explícito (documentación oficial, 2026-12-14):
- la pausa se retoma con el mismo identificador de hilo y la respuesta de la persona ([interrupciones](https://docs.langchain.com/oss/python/langgraph/interrupts));
- al retomar, el paso que pidió la aprobación se ejecuta de nuevo desde su inicio, así que lo que haya antes de la pausa debe poder repetirse sin efectos;
- el guardado en SQLite se describe como adecuado para experimentar y para flujos locales, y el de PostgreSQL, para producción ([guardado del estado](https://docs.langchain.com/oss/python/langgraph/checkpointers)).

Para el ensayo, SQLite es suficiente. Pasar después a un servidor obliga a repetir las pruebas de estado. — Inferido

La prueba del 2026-12-15 lo comprobó con datos ficticios y deja tres condiciones para el diseño (sección «Prueba mínima»).

## Qué se puede hacer ya y dónde está la línea

**Sin ninguna autorización nueva** — Inferido:
- la validación por mensajes con Daniel, sobre casos sintéticos;
- pedir las decisiones a Miki y a Fabián;
- las dos pruebas con datos ficticios.

**La línea que no se cruza** — Explícito (MET, «Datos y confidencialidad en el modelado»; RyC, R1; RI, RG-06):
- ningún dato real: ni CSV, ni Excel, ni el archivo de reglas, ni texto de los archivos de Daniel;
- ningún modelo externo, ni trazas, ni canal real de aprobación;
- ninguna sesión real: ERP, bancos, Expedia, aerolíneas o buzones;
- ninguna escritura fuera de la copia ficticia;
- ninguna contraseña ni código.

Un ensayo con datos ficticios comprueba la lógica, no la precisión, y una aprobación simulada no comprueba el control humano. — Inferido

## Las decisiones que más desbloquean

| Decisión | Quién | Procesos | Si no se toma antes del 2026-12-18 |
|---|---|---|---|
| Qué dato puede ir a qué herramienta y en qué entorno (P-03) | Miki; Daniel informa su herramienta y su plan | 11 | Todo sigue con datos ficticios; ninguna tarea cierra la fase 2 |
| Autonomía, umbrales y quién aprueba si Daniel no está (P-13, P-19, P-41) | Miki | 11 | El ensayo puede correr, pero no sirve como aceptación |
| Prioridad y alcance (P-39, P-25) | Miki, con Daniel | 8 | Los ocho procesos sin modelo quedan como panorama |
| Validar T4, T6 y T9, y entregar reglas, motor, Excel y CSV | Daniel | 3, y los que dependen de T4 | El ticket cierra como «listo para validar», no como «validado» |
| Acceso de lectura al módulo, qué exporta y qué cubre (P-05, P-29, P-04) | Fabián; Miki autoriza | T4, T6, T9, PR-02 y PR-03 | La entrada sigue siendo el archivo que exporta Daniel |
| La ruta de T4 (P-40) | Fabián y Miki | T4 y lo que depende de ella | No se puede pasar del ensayo al diseño |
| Dónde corre y quién lo opera (E-14) | Fabián; Miki nombra | 11, para operar | El criterio 6 sigue sin cumplirse |
| Vía para Expedia (P-31) y acceso a cuentas y buzones (P-11, P-28, P-30) | Miki, Fabián y cada titular | T6 y T9 | Siguen con la evidencia que aporte Daniel |

— Inferido el número de procesos; Explícito cada pregunta

## Riesgos que la propuesta no menciona

| Riesgo | Por qué importa | Control propuesto |
|---|---|---|
| Parte de la información ya pasó por servicios externos sin una decisión escrita de P-03: la transcripción automática de las grabaciones, la lectura de los archivos de Daniel que autorizó Natalia ([bitácora](../../../00-bitacora.md), 2026-12-11) y el asistente de Daniel, que opera desde su cuenta personal (RG-13) | R1 es la primera restricción del proyecto | Que Miki lo ratifique o lo acote por escrito, y que P-03 pase a ser una restricción formal |
| Aprobar lotes completos desde un chat | Favorece la aprobación por inercia | Evidencia por fila, errores sembrados y un límite de aprobaciones (MET, «Autonomía») |
| El canal de aprobación llevaría movimientos a un servicio de mensajería | Puede exponer datos y no verifica quién aprueba | En el canal, solo una referencia al lote; la evidencia se ve en local |
| Dos automatizaciones sobre el mismo libro durante un ensayo en paralelo | Hoy ya escriben tres tareas sin coordinación (T4-M, K-09) | El ensayo escribe solo en su copia ficticia |
| Instrucciones escondidas en las descripciones del banco, los correos o los PDF | Un modelo que explica casos las lee como texto (T4-M, K-18) | Tratar el texto como dato; prueba de inyección por fuente |
| Copias locales del estado, los respaldos y las grabaciones | No hay plazo de borrado (P-18) | Retención y cifrado en la ficha de producto |

— Inferido, salvo las fuentes citadas

## Ajustes pedidos a la propuesta

1. **Declarar el estado:** las tareas están en la fase 1 y nada está validado. Separar «validar», que hace Daniel sobre el modelo, de «ensayar».
2. **Agregar el veredicto por proceso** y pasar las fichas de PR-02 a PR-09 a un anexo de panorama, sin la etiqueta de recorrido propuesto.
3. **Agregar las cuatro rutas de T4** con la recomendación.
4. **Redactar las herramientas en condicional** y decir que el ensayo es local, con disparo manual y aprobación simulada (HPP, «Herramientas del primer ensayo»).
5. **Nombrar la escritura del Excel como riesgo principal** y como primera prueba, y aclarar qué es «la copia».
6. **En T4:** agregar el paso de escritura, decir qué no cambia y rotular como cambios del proceso la aprobación previa, la fila anterior al corte que hoy se omite sin aviso (T4-M, R-004) y el estado «sin clasificar».
7. **En T6:** el paso que dice consultar el soporte del programa pasa a comparar la evidencia que aporta Daniel. Usar los cinco resultados del modelo (T6-M, R-T6-20 a R-T6-99).
8. **En T9:** decir que puede ser un control ocasional; el plazo y la tolerancia los describe Daniel y los aprueba Miki (T9-M, U-T9-01 y U-T9-02); agregar el estado «vencido» y la señal de un abono sin caso (R-T9-106, R-T9-201).
9. **En los criterios para avanzar:** completar las pruebas con las de AM, «Prueba mínima propuesta», y decir que los umbrales los fija Miki antes de medir.
10. **Unificar las tres formas:** los nombres de proceso del informe, un solo flujo de T4, y distinguir siempre el asistente de Daniel del sistema propuesto.

Además, es un diseño: le corresponde `investigacion/diseno/`, con estado de hipótesis, como piden los [criterios](../../../04-automatizacion/criterios-de-viabilidad.md).

## Prueba mínima

Dos pruebas con datos ficticios, en [`laboratorio/viabilidad/`](../../../../laboratorio/viabilidad/README.md). Son pruebas del criterio 8 y no construyen el producto: nada de esa carpeta está pensado para operar.

| Prueba | Qué comprueba | Pasa si | Estado al 2026-12-15 |
|---|---|---|---|
| Escritura en el Excel | Si un libro hecho en Excel, con fórmulas, formato condicional, validaciones, comentarios y filas ocultas, sobrevive a cada método de escritura | Solo cambian las partes esperadas y los recuentos son iguales antes y después | **Sin ejecutar** sobre el libro de la prueba |
| Pausa y reanudación | Pausar para aprobar, cortar el proceso y retomar; rechazar; repetir la aprobación; cambiar el lote después de aprobar | No se pierde ni se duplica ninguna fila; sin aprobación vigente no se escribe | **Ejecutada: pasa,** con límites |

Las dos se corrieron dos veces el 2026-12-15, con el mismo resultado. Una revisión independiente de la primera versión encontró tres fallos graves en las herramientas, que se corrigieron antes de tomar estos resultados; el detalle está en la nota de cada prueba.

### Pausa y reanudación

**Resultado:** pasa. Sus 24 comprobaciones pasan en las dos corridas ([nota de la prueba](../../../../laboratorio/viabilidad/pausa-y-reanudacion/README.md)). — Explícito (prueba del 2026-12-15)

**Qué se observó** — Explícito (prueba del 2026-12-15):
- Mientras dura la pausa no se escribe nada.
- Después de cortar el proceso durante la pausa, otro proceso encuentra la misma pausa, aprueba y escribe las filas una sola vez.
- Un rechazo cierra el lote sin escribir.
- Repetir la aprobación, o relanzar un lote ya escrito, no duplica filas.
- Si el lote cambia después de mostrarse, la aprobación anterior no escribe y se vuelve a pedir con el contenido nuevo.
- Un corte justo antes o justo después de confirmar la escritura no deja filas a medias ni duplicadas al reintentar.

**Condiciones que deja para el diseño** — Inferido:
1. **El destino registra qué lote recibió.** El estado guardado y el destino no forman una sola transacción: después de un corte, el estado no sabe si se escribió. No se duplica porque el destino lo registra.
2. **Comprobar la aprobación y escribir van en el mismo paso.** Separados, un fallo entre los dos permitió escribir con una aprobación que ya no valía, porque el lote había cambiado.
3. **Una respuesta solo se acepta si hay una pausa que la espera.** Sin esa regla, un rechazo que llegaba tarde terminó en una escritura.

**Qué no comprueba:**
- quién aprueba ni por qué canal;
- retirar una aprobación ya dada;
- filas repetidas entre lotes distintos, que es una regla del proceso;
- el modo de guardado por defecto de la biblioteca: se usó el que guarda antes de pasar al paso siguiente;
- dos procesos a la vez, otro almacenamiento que no sea SQLite local, ni pausas de varios días;
- la escritura en un libro de Excel: el destino de esta prueba es una tabla.

### Escritura en el Excel

**Resultado:** sin ejecutar. Falta el libro ficticio, que una persona tiene que crear a mano en Excel: uno generado con una biblioteca solo trae lo que esa biblioteca sabe escribir y daría un resultado favorable falso. Las instrucciones están en la [nota de la prueba](../../../../laboratorio/viabilidad/escritura-excel/README.md).

**Lo que hay** — Explícito (2026-12-15):
- **Las herramientas de la prueba:** tres métodos de escritura, once comprobaciones y un informe. Tienen 130 comprobaciones propias, hechas sobre un paquete mínimo escrito a mano. No son evidencia de la prueba.
- **Una corrida preliminar** sobre un libro de muestra público, escrito por Excel, que no trae nada de lo que pide la prueba:
  - Al abrirlo y guardarlo con la biblioteca, de sus 26 partes queda igual una, cambian 11 y desaparecen 14. Entre ellas están las ocho de XML personalizado y los ajustes de impresora. La tabla de textos también desaparece, pero su contenido pasa a la hoja.
  - La edición localizada de la prueba se negó a escribir, porque la hoja tiene una tabla y no sabe desplazarla.

**Lo que esa corrida no dice:**
- nada sobre fórmulas, formato condicional, validaciones, comentarios ni filas ocultas, porque ese libro no los trae;
- nada sobre el libro real;
- que la edición localizada conserve un libro con todo eso.

Ningún archivo resultante se ha abierto en Excel.

**Qué falta:** crear el libro, ejecutar la prueba y abrir el resultado en Excel. Hasta entonces, la conclusión de «La escritura en el Excel» se apoya en la documentación de la biblioteca y en los incidentes registrados, no en esta prueba.

## Qué cambia en la propuesta

- **[Herramientas por proceso](../herramientas-por-proceso.md):** la escritura del Excel ya no nombra una biblioteca, y se aclara qué es la copia.
- **[Propuesta agéntica](../propuesta-agentica.md), sección 7:** las cuatro rutas de T4, un solo contenido para la segunda ola y el significado de ensayo, piloto y MVP.
- **Notas de agente de [T6](../agentes/agente-de-millas-y-puntos.md) y [T9](../agentes/agente-de-reembolsos.md):** la autonomía inicial pasa a modo sombra, como en las demás tareas del ticket. Otras cinco notas tienen el mismo desajuste y quedan para la revisión de gobierno.
- **[Mapa de procesos](../../../02-entendimiento/mapa-de-procesos.md):** el orden entre reglas fijas e historial deja de figurar como Explícito.
- **[Preguntas abiertas](../../../01-contexto/preguntas-abiertas.md):** P-40, P-41 y P-42.

## Condiciones

| Condición | Pregunta | Responsable |
|---|---|---|
| Modelo de T4 validado, con el archivo de reglas, el Excel y los CSV | P-34, P-27, P-26, P-38 | Daniel |
| Ruta de T4 | P-40, con P-04, P-05 y P-29 | Fabián y Miki |
| Datos y herramientas externas | P-03 | Miki |
| Autonomía, umbrales y aprobador suplente | P-13, P-19, P-41 | Miki |
| Dónde corre y quién lo opera | E-14 | Fabián; Miki nombra |
| Línea base | P-09 | Daniel |
| Alcance de T6 y T9, accesos y avisos | P-31, P-28, P-11, P-30, P-42 | Miki, Fabián y Daniel |

## Validación

Pendiente. Fabián revisa las cuatro rutas y lo técnico; Daniel, lo que cambia en su proceso; Miki, las decisiones que le tocan.
