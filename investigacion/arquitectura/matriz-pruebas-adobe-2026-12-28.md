---
tipo: pruebas
estado: parcial
fecha: 2026-12-28
vigencia: vigente
---

# Matriz de pruebas del recorrido de Adobe

Fuente: pedido de continuidad de la responsable del proyecto, sección 19. **Probado** se limita a la capa indicada; una simulación no acredita el sistema real. [Diagnóstico](continuidad-datos-2026-12-28.md) y [pruebas ejecutables](../../laboratorio/finanzas/pruebas/test_adobe_csv.py).

| # | Caso | Estado y evidencia | Falta para aceptación completa |
|---|---|---|---|
| 1 | Primera carga | Probado: sintética y publicación real del CSV | Carga en Excel |
| 2 | Segunda idéntica | Probado: CSV real sin reescritura; archivo intacto | Refresco sin duplicados en Excel |
| 3 | Nueva factura | Probado sintético: aumenta una identidad | Refresco en libro sintético |
| 4 | Cambio de documento | Probado sintético: nueva versión; PDF real revalidado | Sustitución controlada de PDF en copia sintética |
| 5 | Cambio de enlace | Probado sintético: modificación aunque conserve indicador de enlace | Motor M y destino remoto autorizado |
| 6 | Filas reordenadas | Probado sintético: mismo corte | Libro |
| 7 | Columnas reorganizadas | Probado Python por nombre; M preparado por encabezado | Motor M |
| 8 | Columnas faltantes | Probado: normalización y lectura CSV bloquean esquema incompleto | Cambio de esquema de SQLite en copia; motor M |
| 9 | Movimientos iguales legítimos | Probado para facturas distintas con fecha/importe iguales | Cargos Expenses con IDs distintos |
| 10 | Duplicados | Probado: identidad repetida o contradictoria bloqueada | Duplicado remoto en Drive |
| 11 | Archivo incompleto | Probado: pérdida de ID previo conserva CSV | Cobertura independiente de la primera carga |
| 12 | Archivo vacío | Probado: bloqueo y conservación | Motor M y libro |
| 13 | Error de conexión | Probado: fuente inexistente no crea SQLite; fallo simulado conserva CSV | Errores de servicio en entorno aislado |
| 14 | Cuenta bloqueada | Pendiente; no se reintentaron accesos reales | Simular conector y conservar corte por cuenta |
| 15 | Cambio de sesión | Pendiente; no se abrieron perfiles | Sesión ficticia del conector |
| 16 | Recuperación tras interrupción | Probado: excepción antes de reemplazo y reintento | Caída real de proceso y restauración |
| 17 | Corrección manual previa | Archivo separado intacto; ensayo histórico conserva decisión | Aplicación y permiso de corrección en nuevo recorrido |
| 18 | Cambio de categoría | Ensayo histórico reabre evidencia modificada; categorías no implementadas aquí | Modelo y API de decisiones |
| 19 | Monedas diferentes | Probado sintético: USD/EUR/JPY separadas | Catálogo aprobado y formato Excel |
| 20 | Configuraciones regionales | Python rechaza decimal/fecha ambiguos; M usa cultura explícita | Refrescar con dos configuraciones regionales |
| 21 | Simultáneas | Segundo escritor bloqueado en mismo directorio | Varios procesos/servicios y unicidad de trabajos |
| 22 | Reintento tras parcial | Publicación anterior intacta y reintento único | Recuperación de entregas externas inciertas |
| 23 | Factura con varios cargos | Propuesto N:M, no implementado | Caso autorizado y regla de asignación |
| 24 | Pedido con múltiples activos | Propuesto líneas/unidades, no implementado | Caso y validación de inventario |
| 25 | Viaje con acreditación pendiente | Modelo existente, sin prueba nueva | Elegibilidad, ventana y consulta autorizada |
| 26 | Actualización Power Query | Pendiente: acceso de control al equipo bloqueado | Importar, cambiar fuente sintética, refrescar y verificar |
| 27 | Último corte válido | Probado CSV ante vacío, parcial y falla | Publicación por cuenta y conservación en Excel |
| 28 | Ejecución con Excel cerrado | Código desacoplado; estado de la app no inspeccionado | Cerrar Excel y ejecutar; distinguir de refrescar libro cerrado |
| 29 | Cuentas y compañías | Facturas de cuentas distintas no se fusionan | Mapa compañía/cuenta y controles de escritura |
| 30 | Contra reporte del Project Manager | Pendiente: Gastos sin exportación real | Reporte y exportación del mismo corte |

También se prueba bloqueo de salidas dentro del repositorio y detección de edición del CSV publicado. Las pruebas nuevas están en `pruebas/`: las descubre la configuración habitual del laboratorio. La regresión seleccionada no equivale a toda la suite.
