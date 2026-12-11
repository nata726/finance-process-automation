# Preguntas abiertas

**Estado:** documento vivo

Preguntas cuya respuesta cambia lo que se entiende, se modela o se construye. Cuando una se responde, se anota la respuesta, la fuente y la fecha, y se pasa a «Cerrada».

## Abiertas

| ID | Pregunta | A quién | Para qué sirve la respuesta | Origen |
|----|----------|---------|-----------------------------|--------|
| P-03 | ¿Qué datos de la empresa se pueden procesar con herramientas de IA externas, con cuáles y en qué entorno? Incluye con qué herramienta y plan usa Daniel su *skill*, y qué datos retiene el proveedor | Miki; Daniel (herramienta y plan) | Define qué soluciones son viables y cuál es el entorno restringido donde se prueba con datos reales ([metodología](../00-metodologia.md)) | Confidencialidad [16:23]–[17:22] |
| P-04 | ¿Qué partes del trabajo de Daniel va a cubrir el módulo de gastos o sus agentes (registro de movimientos, revisión de anomalías)? | Fabián | Evitar duplicar trabajo del equipo técnico (T4, T5) | [43:41], [45:17] |
| P-05 | ¿A qué herramientas y datos tendrá acceso Natalia (ERP, MCP, hojas de cálculo, correo)? | Miki, Fabián | Saber qué se puede observar, modelar y probar | — |
| P-06 | ¿Lo que la transcripción llama «Play» es Plaid? | Fabián | Precisión del glosario y de los modelos de datos | [01:05:35] |
| P-07 | ¿Qué es exactamente un PO y cómo se asigna? | Miki, Daniel | Aparece en la hoja de gastos de 2026 y en la clasificación de gastos | [31:34], [35:06] |
| P-08 | ¿Cuál es la lista completa de programas de fidelidad y cuál es el principal? | Daniel | Alcance de T6; Daniel dijo que tiene la lista | [47:42]–[48:08] |
| P-09 | ¿Cuánto tiempo dedica hoy Daniel a cada tarea? | Daniel (se mide en la observación) | Línea base para priorizar y para medir el resultado | Metodología, fase 1 |
| P-10 | ¿Dónde están hoy las «lógicas» del flujo de caja y del plan de negocio, y en qué formato? | Daniel | Son la base del modelo de reglas de T2 y T3 | [01:01:00] |
| P-11 | Para buscar facturas en correos de otras personas, ¿quién lo autoriza y con qué alcance? | Miki y cada titular del correo | Requisito legal y de privacidad de T7 | [57:32] |
| P-12 | El «tema alimentario» del que habló Fabián, ¿es el inventario? ¿Quién cierra hoy el inventario y con qué datos? | Fabián, Daniel | Fuente de datos de T1 y posible cruce con el equipo técnico | [11:12]–[12:17] |
| P-13 | En cada tarea, ¿hasta dónde puede actuar un agente sin aprobación? | Miki | Modelo de control de cada tarea | [43:41] |
| P-14 | ¿Qué espera Miki de Natalia y para cuándo, después de la observación? | Miki | Fijar el tiempo máximo de las primeras fases | [01:01:00], [01:03:39] |
| P-15 | El pedido de «flujo de caja hasta marzo», ¿de qué año es y qué horizonte tiene? | Daniel | La transcripción del año es dudosa; afecta el modelo de T2 | [54:50] |
| P-16 | ¿Las hojas de gastos históricos (2024–2026) también se comparten con Natalia, o solo con Fabián? | Miki, Fabián | Alcance del apoyo de Natalia en T8 | [32:15], [43:27] |
| P-17 | ¿Qué papel tiene formalmente Erika? | Erika | Saber a quién se informa y quién aprueba | [01:06:25] |
| P-18 | ¿Cuándo se borran las grabaciones originales una vez analizadas? | Natalia, Miki | Forma parte del consentimiento por escrito de Daniel | [Guía de observación](../02-entendimiento/guia-observacion-daniel.md) |
| P-19 | ¿Qué umbrales se exigen para aceptar un modelo (fidelidad), para aceptar un producto y para cerrar la validación en paralelo (número máximo de ciclos)? | Miki | Ninguna fuente los fija; deben quedar escritos antes de medir | [Metodología](../00-metodologia.md) |
| P-20 | ¿Qué versión del protocolo MCP implementa el servidor del ERP? | Fabián | La revisión 2026-07-28 cambia cómo se conectan los clientes; afecta cualquier integración | Investigación del 2026-12-09 |
| P-21 | Dudas del flujo de git del equipo, que las fuentes no resuelven o en las que se contradicen: (a) prefijos de rama `feat/` o `feature/`; (b) método de merge oficial (la guía dice squash y la práctica es merge commit); (c) si se puede integrar con la evidencia de despliegue pendiente; (d) qué hacer con las casillas de pruebas que no aplican; (e) dónde va la clave de Jira en el commit; (f) plazo de respuesta de un revisor; (g) quién integra, el autor o el revisor; (h) si un «LGTM» comentado cuenta como aprobación; (i) si un hotfix tiene revisión acelerada | Fabián | Mientras no haya respuesta se aplica la regla provisional de [CONTRIBUTING.md](../../CONTRIBUTING.md) | Revisión de la documentación del flujo, 2026-12-10 |
| P-23 | ¿Cuáles son los usuarios de GitHub de Fabián y de Daniel, y tienen acceso al repositorio? | Natalia, Fabián | Hacen falta para pedir revisión en los PR | 2026-12-10 |
| P-24 | Avisar a Fabián de que, en el repositorio de infraestructura, la plantilla de PR versionada contiene la descripción de un PR real (también datos internos) en lugar de la plantilla en blanco | Natalia → Fabián | Cada PR nuevo arranca con la descripción del anterior y con casillas marcadas | Revisión de la documentación del flujo, 2026-12-10 |
| P-25 | ¿Qué cubre exactamente IFCORE-619? ¿Los «vuelos» son la revisión de reservas y puntos (T6)? ¿Entran también T10–T12? **Respondida en parte (2026-12-10):** los «retornos de dinero» son los reembolsos de vuelos cancelados (T9). Lo dijo Daniel en la sesión del 2026-12-09, según recuerda Natalia; no quedó en la grabación con esas palabras | Daniel, Fabián | Fija el alcance del levantamiento y de la validación | [Levantamiento](../02-entendimiento/IFCORE-619-levantamiento.md), 2026-12-10 |
| P-26 | ¿De qué bancos y cuentas salen los CSV que Daniel carga, con qué frecuencia y con qué columnas? Se piden los CSV reales del último periodo | Daniel | Origen y formato de los archivos (criterio 1 del ticket) y casos reales; los datos se guardan solo en `fuentes/` | [S 09:49] |
| P-27 | ¿Puede Daniel compartir el Excel financiero actual, con sus datos, por un canal privado? Se necesita para documentar sus columnas y las fórmulas que dependen de ellas | Daniel | Estructura del Excel (criterio 1 del ticket) y casos reales para validar. Los datos se guardan solo en `fuentes/`; en la documentación queda la estructura, sin cifras | [S 15:06–15:28] |
| P-28 | ¿Cómo se accede a cada cuenta de puntos y de plataformas de viaje sin compartir contraseñas ni códigos? | Daniel, Miki | Hoy hay contraseñas guardadas en el navegador y códigos que llegan al correo de cada persona ([RG-06](../03-restricciones-y-riesgos/riesgos-iniciales.md)) | [S 31:01–31:26], [S 42:11–43:23] |
| P-29 | ¿El «módulo de finanzas» del ticket es el módulo de gastos del ERP? ¿Podrá exportar las transacciones categorizadas al Excel y qué puede escribir en él un agente? | Fabián | Es lo que más pide Daniel y define si el agente escribe en el ERP, en el Excel o en los dos | [S 14:29–15:37], Jira |
| P-30 | ¿Hasta dónde llega el acceso de Natalia a cada cuenta: archivos que le comparten, lectura de un correo, exportación desde el módulo de gastos o un usuario propio con rol de consulta? ¿Quién lo autoriza y existe un gestor de contraseñas de la empresa? | Miki, Daniel; Fabián para el ERP | Define qué puede leer la solución, que funcionará por fuera del ERP, y cómo se manejan las credenciales ([mapa de accesos](../02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md)) | 2026-12-11 |
| P-31 | En la reunión se acordó para Expedia un navegador con una persona que supervise (D6), pero sus condiciones de uso prohíben el acceso con robots. ¿Qué vía se usa: un rol o un informe para empresas, una exportación, o seguir a mano? | Fabián, Miki | Define si T6, T7 y T9 pueden usar Expedia y cómo, sin incumplir sus condiciones ([propuesta agéntica](../04-propuesta-agentica/propuesta-agentica.md), [RG-08](../03-restricciones-y-riesgos/riesgos-iniciales.md)) | [R 01:00:07–01:00:29]; investigación de 2026-12-10 |

## Cerradas

| ID | Pregunta | Respuesta | Fuente | Fecha |
|----|----------|-----------|--------|-------|
| P-00 | ¿A qué se refiere «PM» en este proyecto? | Al trabajo de Daniel en Finanzas | Natalia | 2026-12-09 |
| P-00b | ¿Quién lee esta documentación? | Natalia y Daniel, por ahora | Natalia | 2026-12-09 |
| P-02 | ¿A qué hora y cómo se hace la sesión de observación con Daniel? | Se adelantó al 2026-12-09 a las 15:00. Se graba si Daniel da su consentimiento; ver la [guía](../02-entendimiento/guia-observacion-daniel.md) | Natalia | 2026-12-09 |
| P-22 | ¿Se abre un ticket o una épica de Jira para este trabajo? | Sí. Hay una épica, [IFCORE-618 «Finanzas y automatización»](https://inflightllc-team.atlassian.net/browse/IFCORE-618), y dentro de ella la tarea [IFCORE-619](https://inflightllc-team.atlassian.net/browse/IFCORE-619), asignada a Natalia. Las ramas y los PR llevan la clave `IFCORE-619` | Jira, ticket creado por Fabián | 2026-12-10 |
| P-01 | ¿Dónde se guarda la transcripción original de la reunión? | En una copia local, `fuentes/`, dentro del proyecto. La carpeta está excluida de git con `.gitignore` y solo la puede abrir la usuaria del equipo. El original sigue en Descargas | Natalia | 2026-12-09 |
