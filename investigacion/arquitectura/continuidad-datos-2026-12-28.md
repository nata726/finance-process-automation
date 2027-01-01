---
tipo: investigacion
estado: borrador
fecha: 2026-12-28
vigencia: vigente
---

# Continuidad de datos y laboratorio de Adobe

**Resultado probado:** SQLite y PDF locales → validación con el código existente → CSV normalizado fuera del repositorio. Primera publicación correcta. Segunda ejecución: sin cambios, sin duplicados. **Pendiente:** Power Query dentro de Excel, libro, dashboard y aceptación de Finanzas. Esto no completa el proceso empresarial de recibos pendientes.

## Alcance, procedencia y contexto recuperado

Fuente de autorización: pedido de continuidad de la responsable del proyecto adjunto en la sesión del 2026-12-28, apartados 6, 15 y 25. Autoriza usar lo ya descargado localmente sin modificar el original. No se amplió a buzones, bancos, nuevas sesiones ni servicios externos. Las normas generales de ejemplos ficticios siguen aplicando al código, pruebas y notas versionables. Las fases y validaciones de la [metodología](../../docs/00-metodologia.md) siguen pendientes para operación; el pedido habilita este laboratorio técnico separado.

Se consultaron instrucciones, inicio, metodología, levantamiento, estado actual, últimas entradas de bitácora, contexto de sesiones y resumen histórico importado. Se localizaron los cinco directorios pedidos. El antiguo espacio de investigación y sus resultados existen; no contienen la versión principal del laboratorio integrado. `wt-agente-n8n` existe y los 197 archivos comparados de extensión Python, JSON, MJS y Markdown del laboratorio principal coinciden con él. La comparación excluyó entornos, dependencias y cachés. No equivale a una comparación completa de todos los repositorios.

La lectura directa de HEAD e índice identificó la rama local `docs/IFCORE-619-organizar-carpetas`, 498 entradas y ningún archivo seguido modificado al inicio. No se ejecutó Git. Se inventariaron las referencias locales de los otros worktrees, incluidos `wt-asistente`, `wt-comprobador-puntos`, `wt-orden-recibos`, `wt-sesiones` y los worktrees temporales. No se inspeccionó exhaustivamente cada rama ni se consultó su estado remoto. Los nuevos cambios se incorporaron sin sobrescribir código previo.

No se recuperó el historial íntegro de chats anteriores. Los documentos históricos son evidencia con procedencia, no una transcripción completa. La revisión de fuentes es priorizada y continúa; no se afirma haber auditado íntegramente cada nota, blueprint, fórmula o grabación. El registro de pendientes al final evita presentar ese trabajo como terminado.

## Inventario contrastado

| Pieza | Confirmado por inspección | Probado en esta sesión | Pendiente |
|---|---|---|---|
| `integraciones/cuentas/` | Extracción por perfil, llavero, registro y lector Adobe existentes | Auditoría de los PDF descargados con sus lectores | Cobertura temporal; mapa cuenta/compañía; despliegue con gestor de secretos |
| `procesos/` | Lectura de gastos, cruce, reporte y validación determinista | Regresión seleccionada de gastos, cruce y validación | Exportación real y reporte de referencia del Project Manager |
| `servicio/` | API, trabajos y fuentes de gastos configurables | Pruebas seleccionadas, sin levantar el servicio real | Fallar de forma cerrada si falta fuente real; integrar exportador como trabajo |
| `nucleo/` (antes `cerebro/`) | Agente persistente y supervisor con agenda | Ensayo previo reproducido con servicio simulado | Errores de consultas no deben aparecer como supervisión completa |
| CopilotKit | `src/agent.ts` declara un agente de Finanzas en LangGraph, puerto local 2025; conserva un agente de ejemplo separado | Inspección de código, no prueba de conexión | Comprobar UI → agente → API en práctica aislada |
| n8n | Exportaciones y generador son variantes distintas, ya rotuladas en su índice | 33 pruebas de flujos pasan | Configuración productiva actual no consultada; no se publicó nada |
| `integraciones/conectores/` | Hay adaptadores y consulta del registro | No se llamaron conectores reales | Contrato ERP/MCP y permisos de lectura/escritura |
| `registro/`, `integraciones/portales/`, `integraciones/puntos/` | Piezas existentes que se conservan | No se reabrieron cuentas | No extender pruebas Adobe a viajes ni puntos |
| `conductores/` | Historial del diseño anterior | No ejecutado | Playwright sigue como ejecutor activo; no reactivar alternativas |
| `procesos/analitica/` | Vista nueva que lee el registro existente; no mantiene otro registro operativo | 36 pruebas sintéticas y dos ejecuciones reales | Consultas M y presentación en Excel |

Fuentes: [laboratorio](../../agente/README.md), [orquestación](../../docs/05-orquestacion/README.md), [flujos](../../agente/integraciones/n8n/README.md), `servicio/app.py:110–123`, `cerebro/supervisor.py:_cumplir_agenda`, código local de la interfaz y [vista nueva](../../agente/procesos/analitica/README.md). Inspección local del 2026-12-28. Las rutas se conciliaron con la reorganización concurrente del mismo día; se mantuvo el contenido ajeno.

```mermaid
flowchart LR
    S[SQLite original: solo lectura] --> N[Python: normalizar]
    P[PDF locales] --> V[Lectores y validador existentes]
    V --> N
    N --> C{Identidad, tipos y cobertura local}
    A[Corte anterior] --> C
    C -->|Error| E[No reemplazar CSV; informar fallo]
    C -->|Correcto| H[Archivar corte]
    H --> O[Publicar actual.csv atómicamente]
    O --> Q[Power Query: preparado, sin ejecutar]
    Q --> X[Excel y dashboard: pendientes]
    D[Decisiones manuales separadas] -.->|Integración futura autorizada| N
```

## Evidencia y reproducción

| Comprobación | Resultado | Límite |
|---|---|---|
| Auditoría anterior `output/adobe/auditar.py`, ejecutada con el entorno actual (ensayo local, no está en el repositorio) | Todos los PDF descargados verificados, todas las cuentas locales, números y contenidos únicos; ningún PDF sin registro (la cobertura del portal no está confirmada) | Solo evidencia local ya descargada |
| Enlaces y vínculos | Enlaces distintos anotados; la mayoría de facturas sin enlace; cero cargos vinculados localmente | No prueba disponibilidad remota ni pendientes en Expenses |
| Ensayo anterior `output/sincronizacion/ensayo.py`, copiado a temporal (ensayo local, no está en el repositorio) | Correcto: todas las facturas descargadas y todos los grupos mensuales del registro local, conservación de importes y lectura CSV | SQLite en memoria, no PostgreSQL ni Excel |
| `output/IFCORE-619-sincronizacion-pm/ensayo.py`, copia temporal (ensayo local, no está en el repositorio) | Bloquea incompleto, duplicado, sustitución y retroceso; conserva decisiones; reabre evidencia modificada | Fuente ficticia, decisiones simuladas |
| `output/modelo-pm/prueba.py`, copia temporal (ensayo local, no está en el repositorio) | 14 comprobaciones correctas | Enrutamiento simulado |
| `output/IFCORE-619-p1-excel/laboratorio.py` y `verificar.py`, salidas temporales (ensayos locales, no están en el repositorio) | Tres alternativas y controles reproducidos; pausa/reanudación y supervisión incompleta detectada | No interfaz real ni recepción externa; no se repitieron ensayos de navegador |
| Nueva regresión seleccionada | La selección de pruebas pasa: exportador, gastos, cruce, validador y flujos | No es toda la suite ni aceptación financiera |
| Nueva publicación real | Todas las del registro local nuevas en primera publicación; cero nuevas/modificadas en segunda | Solo normalización y CSV; cobertura del portal no confirmada |
| Integridad del origen durante la repetición | Huella de SQLite antes/después idéntica | No acredita inmovilidad concurrente de todos los PDF; cada PDF sí se validó al leer |

Los ensayos históricos se localizaron bajo `output/` en el espacio anterior de investigación (ensayos locales, no están en el repositorio); la ruta exacta y la procedencia están en el contexto local de sesiones. No se reescribieron. Los CSV reales del nuevo laboratorio están bajo `Documents/Finanzas/Laboratorios/Adobe-PowerQuery-2026-12-28/`, fuera de la bóveda. Solo quedan recuentos depurados en estas notas. La revisión automática rechazó inicialmente la escritura fuera del repositorio; tras acreditar el permiso explícito del pedido, permitió la publicación local.

## Diferencias con el modelo centralizado

**Confirmado:** `facturas` tiene PK `(proveedor, clave)`, campos de cuenta, factura, fechas, importes como texto, ruta local, enlace, cargo y validación. No tiene el esquema relacional propuesto por el pedido. No se atribuye una empresa a una cuenta enmascarada.

**Propuesto:** conservar esa base como origen operacional del extractor y agregar capas analíticas con lotes, procedencia, cuentas estables, monedas, versiones, decisiones y publicación por cuenta. Incorporar compañías desde un mapa autorizado, no desde nombres o importes. Separar documento de factura, factura de cargo y cargo de asignación. Una tabla de conciliaciones N:M permite varios cargos por factura; inventario necesita líneas y unidades; fidelidad necesita viaje, segmento, elegibilidad y acreditación por cuenta.

No se elige infraestructura por anticipado. Primero Tecnología debe confirmar qué proporciona el ERP. PostgreSQL es candidato para concurrencia, restricciones y vistas; SQLite sigue siendo suficiente para este recorrido local. [SQLite distingue explícitamente ambos usos](https://www.sqlite.org/whentouse.html), y [PostgreSQL documenta sus restricciones relacionales](https://www.postgresql.org/docs/current/ddl-constraints.html). Investigación del 2026-12-28. No se instaló ni desplegó una base nueva.

## Un solo calendario

**Confirmado:** `agente-finanzas-facturas-proveedores.json` contiene reloj y disparador manual; el supervisor acepta `FACTURAS_AGENDA`. Su método usa proveedor/día y el POST solo lleva proveedor: el comentario «por cuenta» excede lo que acredita ese cuerpo. El candado local de esta vista no resuelve duplicados entre máquinas, agendas ni procesos de extracción.

**Propuesto para diseñar y revisar:** el supervisor existente será propietario de las ventanas y de la creación de trabajos por cuenta autorizada; n8n entregará eventos, webhooks y notificaciones. Si n8n despierta al supervisor, no debe lanzar además la descarga. Clave única de trabajo: proceso, plataforma, cuenta de origen, ventana UTC y revisión de entrada. El servicio deberá hacer cumplir esa unicidad aunque lleguen peticiones simultáneas. Hace falta diseñar la transición y revisar el mecanismo actual antes de activarlo. El nuevo exportador permanece manual; no se cambió ninguna agenda.

La documentación oficial exige publicar un flujo con [Schedule Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/) para usar su reloj y explica su zona horaria. La presencia de un nodo exportado no demuestra que esté activo. Investigación del 2026-12-28.

## Excel y Power Query

**Confirmado:** versión instalada 16.118.1, compilación 16.118.26121929, según `Info.plist`. Licencia y canal no verificados. El intento de inspección de la aplicación devolvió `Computer Use permissions are not granted`; no se pudieron verificar libro activo, complemento, sesión, conectores ni refresco. No se generó un libro estático para presentar la prueba como completa.

**Documentado, no probado aquí:** Microsoft describe CSV, libros y editor M en Mac para Microsoft 365 desde 16.69. Su misma página limita la importación SQL Server a Insiders Beta y conserva además un párrafo antiguo contradictorio sobre ausencia de editor. Se toma la sección actual y se exige comprobación local. PostgreSQL no queda confirmado para Mac por aparecer en la página genérica de su conector. La opción B, CSV validado, es la candidata para esta primera prueba. Fuentes oficiales: [Power Query en Mac](https://support.microsoft.com/en-us/excel/import-and-shape-data-in-excel-for-mac-power-query), [conector PostgreSQL](https://learn.microsoft.com/en-us/power-query/connectors/postgresql). Investigación del 2026-12-28.

Las transformaciones financieras y controles de calidad se ejecutan en Python aun con Excel cerrado. En PostgreSQL quedarían integridad, uniones, versionamiento y vistas. Power Query se ocuparía de tipos, selección, agrupación y forma del reporte. Merge combina por claves; Append apila filas compatibles; Group By agrega; Pivot/Unpivot cambian su forma. Ninguna operación debe inventar identidades, deduplicar cargos solo por importe/fecha o sustituir decisiones humanas. El [query folding](https://learn.microsoft.com/en-us/power-query/query-folding-basics) depende del origen y la transformación; un CSV no ofrece un motor SQL al cual delegar. Investigación del 2026-12-28.

Excel web no accede a la ruta local del Mac: requeriría otro origen autorizado y verificar sus restricciones. Microsoft limita refresco del modelo de datos, ubicaciones cloud de terceros y fuentes con gateway local en su [matriz de versiones](https://support.microsoft.com/en-gb/excel/power-query-data-sources-in-excel-versions?nochrome=true). Office Scripts desde Power Automate no acredita actualización general de Power Query: `refreshAllDataConnections` solo refresca Power BI en ese contexto según [sus límites oficiales](https://learn.microsoft.com/en-us/office/dev/scripts/testing/power-automate-troubleshooting). Investigación del 2026-12-28.

## Responsabilidades y siguientes pasos

- Responsable del proyecto: habilitar acceso de control al equipo para inspeccionar Excel, o realizar la prueba guiada; instalación/inicio de sesión del complemento solo si se comprueba que hace falta. No se solicitan credenciales en chat.
- Desarrollo: ejecutar y verificar el libro en Excel, completar el dashboard y registrar pruebas de actualización antes de declarar terminado el laboratorio 1. Revisar el exportador y extender pruebas por cuenta antes de programarlo.
- Revisión técnica del repositorio: conciliar estas adiciones, ejecutar verificaciones oficiales y preparar ramas/PR por el flujo acordado; esta sesión no ejecuta Git.
- Project Manager: exportación All de Expenses por compañía y corte, referencia del reporte y validación de reglas; resolver mapa entre cuenta, compañía, tarjeta y titular. La carpeta Gastos permanece vacía.
- Contraparte técnica: contrato de datos ERP/MCP, IDs estables, adjuntos, permisos y responsables. Las notas identifican a dos personas del área; confirmar su reparto sin asumir sustitución.
- Gerencia: autonomía y responsables por operación; los permisos de laboratorio no autorizan escrituras financieras.

**Pendiente de investigación posterior:** comparativa profunda de todas las herramientas pedidas, precios/licencias, API de Amazon Business, QuickBooks y fidelidad; lectura cruzada completa de blueprints; fórmulas reales de los libros, arquitectura PostgreSQL definitiva e importación/restauración ejecutadas. Los libros de trabajo y maestro solicitados no se localizaron en los directorios inspeccionados; los XLSX encontrados son otras entregas, no sustitutos. El blueprint de 36PP tiene dos espacios después del guion. La [matriz documental](trazabilidad-excel-2026-12-28.csv) conserva esas incertidumbres.

Preparación de la siguiente etapa: [modelo y recuperación propuestos](postgresql-siguiente-etapa-2026-12-28.md). Docker CLI 29.9.3 y la aplicación están instalados y existe un socket local; no se comprobó el daemon ni se levantaron contenedores. La segunda etapa queda condicionada a cerrar la primera.

## Verificación del cambio

Lint de los dos archivos Python nuevos correcto. Regresión seleccionada correcta. Comprobación propia de los enlaces de las notas del alcance: ninguno roto. Matriz CSV con sus registros y campos por fila. La salida financiera local tiene permisos de archivo `0600` y su lectura final confirmó los recuentos sin imprimir importes. No se ejecutó `verificar-docs.sh` porque invoca Git, prohibido para esta sesión; la comprobación propia no se presenta como ejecución de ese script.
