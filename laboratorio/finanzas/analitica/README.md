# Vista local de Adobe para Power Query

**Estado:** laboratorio parcial, 2026-12-28. Extracción y CSV probados. Consultas M preparadas, todavía sin ejecutar en Excel. El permiso específico para leer la información ya descargada y generar la vista local procede del pedido de continuidad de la responsable del proyecto, apartados 6, 15 y 25, recibido el mismo día. No autoriza nuevos accesos a portales.

El [diagnóstico](../../../investigacion/arquitectura/continuidad-datos-2026-12-28.md) reúne la evidencia, limitaciones y siguiente paso. Se amplía el registro de `cuentas/registro.py`: no se reemplaza ni se crea otro agente, conector o registro operativo.

## Ejecutar

Desde `laboratorio/finanzas`, con el entorno existente:

```bash
.venv/bin/python analitica/adobe_csv.py \
  --origen "$HOME/Documents/Finanzas/Facturas/facturas.sqlite" \
  --pdf "$HOME/Documents/Finanzas/Facturas/adobe" \
  --salida "$HOME/Documents/Finanzas/Laboratorios/Adobe-PowerQuery-2026-12-28"
.venv/bin/python -m pytest pruebas/test_adobe_csv.py -q
```

Los datos derivados reales quedan fuera del repositorio. El proceso imprime solo estado y recuentos. Un código de salida distinto de cero indica fallo. No consume `.env`, llavero, perfiles, redes ni modelos de lenguaje. Conviene ejecutar con la cuenta local autorizada y mantener el directorio fuera de sincronizaciones no aprobadas.

## Contrato de publicación

- `actual.csv`: único punto de entrada de Power Query, con detalle, identidad y controles juntos. UTF-8 con BOM, separador coma, fechas ISO, importes decimales con punto y moneda explícita. No sumar monedas distintas.
- `cortes/*.csv`: historial de publicaciones. No importar todos juntos: se contarían varias versiones de la misma factura.
- `.publicacion.lock`: exclusión de escritores del mismo directorio; cubre extracción y publicación desde la CLI.

SQLite se abre con `mode=ro` y `query_only`. La transacción fija una lectura coherente; los PDF se revalidan usando los lectores existentes. El identificador deriva de proveedor, cuenta local y número de factura; su estabilidad depende de que esa cuenta local mantenga el mismo identificador. No identifica todavía compañía ni titular económico. Los identificadores opacos son seudónimos, no anonimización.

Las versiones detectan cambios del PDF, enlace, cargo, periodo y datos normalizados. Un enlace cambiado cuenta como modificación aunque siga siendo «con enlace». Un lote vacío, identidades duplicadas, datos ilegibles, PDF discrepante o desaparición de identidades previas bloquean la publicación. El CSV se relee y reconcilia por moneda antes de publicarse con `os.replace`; se sincronizan fichero y directorio. Si se interrumpe antes de sustituirlo, el anterior permanece y puede quedar un archivo huérfano en `cortes/`. La prueba simula una excepción, no un apagado físico.

Una repetición idéntica no reescribe `actual.csv`. Su fecha `extraccion_utc` es la de la **última publicación distinta**, no la del intento más reciente. Los recuentos de nuevas/modificadas pertenecen a esa publicación. La salida de la CLI informa del intento actual. Todavía no existe un registro persistente de intentos fallidos ni de latidos: debe integrarse con trabajos/eventos del servicio antes de programar.

El primer corte certifica solo lo que contiene el registro local. No acredita cobertura del portal, periodos completos, existencia remota en Drive ni soporte en Expenses. Una extracción que omita una factura nunca observada no puede detectarse solo con la comparación histórica. Hace falta evidencia de cobertura por cuenta y periodo. La ejecución falla de forma global ante un PDF inválido: la publicación por cuenta con continuación del resto pertenece a la siguiente etapa.

No se leen ni escriben decisiones manuales. La prueba de conservación solo acredita que un fichero separado permanece intacto. No demuestra aplicación de correcciones, autorización de actores ni sincronización bidireccional.

## Consultas preparadas

Crear un libro nuevo exclusivamente para este laboratorio cuando se restablezca el acceso a Excel. No se ha generado un XLSX estático como sustituto de la prueba pendiente.

1. Crear el parámetro de texto `pRutaAdobe` con la ruta completa de `actual.csv`.
2. Crear la consulta `01_Origen_Adobe` con [el M de origen](powerquery/01_Origen_Adobe.pq), como conexión. Valida encabezados por nombre, tipos, identidad, cobertura declarada y metadatos. Los errores deben detener la carga.
3. Crear `04_ReporteMensual`, `04_ReportePorCuenta` y `05_Controles` con los archivos homónimos de [powerquery](powerquery/). Cargarlos como tablas en hojas independientes.
4. Crear `00_Dashboard`: tarjetas de facturas, cuentas, PDF verificados y estado de enlaces; evolución mensual y facturación separada por moneda. Mostrar fecha del CSV y lectura de Power Query. Mantener `06_Manual_Inputs` separada y sin escribir sobre resultados de consulta.
5. Guardar el nuevo libro junto al laboratorio, sin sobrescribir libros originales.

Las capas `02_Transformacion` y `03_Integracion` se reservan para transformaciones o uniones necesarias; este CSV ya llega normalizado. `06_Parametros` contiene la ruta. No se añaden consultas vacías solo para completar nombres. El M no ha sido validado por un motor M ni por Excel; las pruebas de Python no acreditan su sintaxis o comportamiento.

## Prueba de aceptación pendiente en Excel

Registrar versión/licencia/canal, abrir editor y confirmar la importación. Refrescar el CSV real y comparar los recuentos con el registro. Después, en un directorio sintético separado, agregar una factura ficticia, publicar y refrescar: debe aparecer una sola vez. Repetir, cambiar el orden, modificar un enlace y simular una fuente parcial: el parcial debe fallar y conservar el último resultado. No se inyectan casos ficticios en el registro real.

Cerrar Excel y repetir la extracción demuestra independencia del backend; no demuestra actualización de un libro cerrado. Documentar por separado ambas pruebas y verificar tablas, fórmulas, gráficos y aspecto antes de entregar a Finanzas.
