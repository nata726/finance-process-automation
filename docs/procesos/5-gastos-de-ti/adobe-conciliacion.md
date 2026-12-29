---
tipo: evidencia
estado: parcial
fecha: 2026-12-28
proceso: recibos pendientes por titular
vigencia: vigente
---
# Adobe · De la descarga al registro en Expenses

**Última descarga registrada en el corte revisado · 28 de diciembre de 2026 (UTC).** El acceso anterior produjo facturas locales para siete cuentas. Se verificó lo que ya estaba descargado. Queda abierta la conciliación con el cargo y la confirmación del soporte en Inflight Expenses.

## Evidencia real verificada en modo lectura

Se releyeron los PDF con las herramientas del laboratorio. Se contrastaron número, fecha, periodo, moneda y total con el registro SQLite. El validador revisó consistencia interna. Se comparó el contenido binario para detectar copias idénticas. No se usaron contraseñas, sesiones, buzones ni servicios externos.

| Grupo local por orden de primera descarga | PDF verificados | Con enlace registrado | Sin enlace | Cargos vinculados localmente |
|---|---:|---:|---:|---:|
| 1 | 33 | 32 | 1 | 0 |
| 2 | 17 | 0 | 17 | 0 |
| 3 | 21 | 0 | 21 | 0 |
| 4 | 36 | 0 | 36 | 0 |
| 5 | 1 | 0 | 1 | 0 |
| 6 | 36 | 0 | 36 | 0 |
| 7 | 36 | 0 | 36 | 0 |
| **Total** | **180** | **32** | **148** | **0** |

180 números únicos, 180 contenidos distintos, ningún PDF local sin registro. — Explícito (relectura local del 2026-12-28). Los grupos se identifican solo para este corte. Los 32 enlaces tienen destinos distintos en Drive. Falta comprobar que cada destino siga disponible y contenga la factura esperada. La falta de enlace local no prueba ausencia en Drive. La falta de vínculo local tampoco demuestra que falten 180 recibos en Expenses.

El informe de la responsable del proyecto del 28 de diciembre describe además dos accesos rechazados y otro sujeto a verificación del titular. Son antecedentes comunicados, sin repetir los inicios de sesión. Verificar con el responsable la cobertura temporal de cada cuenta, especialmente el grupo con un documento. No inferir que todas las facturas históricas están descargadas.

## Recorrido y puntos de control

~~~mermaid
flowchart TD
  A[Un solo calendario] --> B[Cuenta autorizada y empresa comprobada]
  B --> C[Playwright y facturas de Adobe]
  C --> D[PDF local y registro]
  D --> E[Validar contenido e identidad]
  E --> F[Verificar archivo previo en Drive]
  F --> G[Subir solo ausentes y comprobar respuesta]
  E --> H[Conciliación de solo lectura]
  I[CSV real de Expenses por compañía] --> H
  H --> J{Coincidencia única y autorizada}
  J -->|Dudosa| K[Revisión del PM]
  J -->|Sí| L[Propuesta de vínculo]
  G --> L
  L --> M[Confirmación y adjunto autorizado en Expenses]
  M --> N[Releer cargo y verificar documento]
  N --> O[Recalcular pendientes por titular]
~~~

El diagrama presenta el objetivo. Solo se verificó localmente hasta la validación de los PDF y la presencia de enlaces anotados. El cruce puede prepararse antes de completar la carga a Drive.

## Componentes que se conservan

- Bajo laboratorio/finanzas, cuentas/correr.py separa perfiles por cuenta. cuentas/agente.py obtiene los documentos. cuentas/registro.py mantiene el registro. cuentas/factura_pdf.py y procesos/validar_factura.py interpretan y validan los PDF.
- El JSON compartido «Facturas de proveedores» pide adobe por defecto y consulta el estado cada 15 segundos. El supervisor en cerebro/supervisor.py también admite una agenda. Confirmar cuál está activo. Elegir un solo calendario con una entrada por perfil autorizado y una ejecución por ventana. No se verificó la configuración publicada en n8n Cloud.
- El JSON «Facturas a Drive» recibe el PDF, lo guarda y devuelve un enlace. cuentas/drive.py busca pendientes por proveedor completo. Activar una sola cuenta podría cargar pendientes de las demás. Antes de reanudar, limitar el lote por cuenta y empresa, validar la carpeta y comprobar duplicados remotos. El flujo exportado no muestra una comprobación previa por factura. Un fallo después de subir y antes de guardar el enlace podría duplicar archivos.
- servicio/app.py admite GASTOS_CSV. Sin fuente configurada puede recurrir al ERP ficticio. En operación real bloquear el cruce si falta el archivo, no se conoce la empresa o el corte está incompleto. No ejecutar la confirmación general sobre una mezcla de empresas.
- servicio/gastos.py, procesos/gastos_csv.py, procesos/cruce_facturas.py y servicio/cruce.py ya cubren lectura, propuesta, confirmación local y exportación. Confirmar en SQLite no adjunta documentos al ERP. La clave de registro por proveedor y factura y el nombre enmascarado de la cuenta no bastan para garantizar la empresa receptora.

## Próxima prueba con información real

1. Obtener de Inflight Expenses el CSV de All, sin filtros por estado, para una compañía y periodo identificados, con movimientos de Adobe. La carpeta local Finanzas/Gastos estaba vacía. Los CSV de categorías no sustituyen la exportación. Pedir el reporte del mismo corte para comparar.
2. Confirmar el mapa entre cuenta Adobe, contrato, empresa pagadora y cuenta receptora. Verificar ID de gasto estable, fecha, comercio, moneda, importe, tarjeta, titular y estado. Separar filas duplicadas, ilegibles, sin ID o con estado desconocido. No asumir que una tarjeta identifica al titular por sí sola.
3. Reutilizar el cruce sobre el subconjunto autorizado sin escribir. Comparar fechas, moneda, importe y referencia. Revisar coincidencias múltiples, devoluciones y diferencias entre los márgenes de dos y tres días. Separar el soporte ya registrado del faltante y del dudoso.
4. Antes de adjuntar, comprobar con la contraparte técnica si el MCP cubre lectura del módulo nuevo, búsqueda de adjuntos y escritura autorizada. En caso de solo lectura, entregar propuestas al responsable. Verificar por lectura posterior el ID de gasto y el documento. Repetir el corte sin crear duplicados.
5. Comparar totales por titular con el Project Manager, mantener excepciones visibles y publicar solo el último corte completo. Power Query puede consumir la salida validada. Una carga a Drive no cierra el pendiente de Expenses.

## Procedencia y reproducción

**Continuidad del 2026-12-28:** se repitió la auditoría de solo lectura y se conservaron los recuentos de este corte. Se reprodujeron los ensayos anteriores y se preparó una [vista CSV controlada para Power Query](../../../laboratorio/finanzas/analitica/README.md). Dos ejecuciones reales probaron publicación e idempotencia. El [diagnóstico](../../../investigacion/arquitectura/continuidad-datos-2026-12-28.md) y la [matriz de pruebas](../../../investigacion/arquitectura/matriz-pruebas-adobe-2026-12-28.md) separan lo probado de lo pendiente. La actualización dentro de Excel sigue sin comprobarse por falta de acceso de control al equipo; no hay libro ni dashboard terminado. El pedido actual autoriza esta transformación local de lo ya descargado, sin nuevas sesiones ni escritura en Expenses.

Fuentes internas: modelos del proceso 1, informe de Adobe de la responsable del proyecto, exportaciones de n8n compartidas en sesión de trabajo, código del laboratorio y archivos locales existentes. El ensayo de navegador ficticio anterior se descartó para este corte. El script de auditoría está en el espacio de trabajo local, no en el repositorio. — Por confirmar (comprobar si se versiona o si se documenta su ubicación). Ejecutarlo con el intérprete del laboratorio y la carpeta laboratorio/finanzas como único argumento. Solo imprime agregados. Los documentos financieros y las bases permanecen fuera de las notas.
