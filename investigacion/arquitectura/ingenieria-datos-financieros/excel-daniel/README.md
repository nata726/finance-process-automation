---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · ingeniería inversa del libro maestro
---

# Excel del Project Manager · del libro maestro al modelo relacional

[Volver a ingeniería de datos](../README.md) · [Modelo y reglas](01-modelo.md) · [Ejecución, controles y bitácora](02-operacion.md) · [Fuentes del piloto](../postgresql-local/04-fuentes-directas.md)

**Qué se comprobó el 31 de diciembre de 2026.** Se leyó una versión de prueba del libro en su ubicación privada y se contrastó con cuatro archivos de la investigación v3.2. El esquema `excel` está instalado en PostgreSQL 18 local, en `ifcore_piloto`. Contiene metadatos de un libro. Las tablas financieras nuevas están vacías. La propuesta de uso empresarial y la validación con Finanzas siguen abiertas.

## Qué puede explicar Finanzas

En tarjeta, el libro asigna el mes por la fecha de operación, y **algunas filas cambiarían de mes** si se tomara la de contabilización. En cuenta corriente se usa la contabilización. En todas las filas con importe, el mes calculado coincide con el guardado en el libro. Los recuentos no se publican: el analizador los muestra al ejecutarlo. Esto comprueba una regla temporal. Quedan por validar los importes contra el ERP, los titulares y el perímetro de cada corte.

Ejemplo ficticio. Una compra de tarjeta del 31 de enero contabilizada el 2 de febrero aparece en enero en este libro. Si el reporte del ERP se corta por contabilización, se explica la diferencia como desfase de fecha y se busca el cargo en el periodo contiguo. Se conserva una sola operación y se informan ambas fechas.

**Dos fuentes del Project Manager con fines distintos.** El maestro sirve para estudiar movimientos y clasificación. La columna P de tarjeta indica gasto interno según la [guía de fuentes](../01-fuentes-y-contratos.md). El reporte separado `Missing Receipts` define la comparación operativa de pendientes por titular. No se encontró esa hoja en esta versión. No se derivan pendientes del valor de P, de un color ni de la ausencia de un PDF.

## Ruta de lectura

| Paso | Evidencia o decisión |
|---|---|
| 1. Ubicar el original | La ruta es privada y se pasa al ejecutar. No se escribe en el repositorio. Preservar el archivo fuera de las salidas y comparar su huella con el perfil previo. |
| 2. Contrastar estructura | [Analizador](analizar.py) contrasta las hojas, los rangos, las celdas, las fórmulas, los encabezados seleccionados, las relaciones entre hojas y los errores guardados. |
| 3. Documentar destino | [Modelo y diccionario](01-modelo.md) distingue movimiento, clasificación observada, auxiliares y enlace revisado. Todas las posiciones físicas tienen destino comprobado en el catálogo SQL. |
| 4. Probar y registrar | [Migración](01-modelo.sql) y [pruebas](02-pruebas.sql). Las filas ficticias se revierten en pruebas. En el piloto se registra estructura, sin transacciones. |
| 5. Revisar excepciones | [Consultas y validación](02-operacion.md). Revisar primero los errores que alimenten el informe elegido. Registrar los casos abiertos y la decisión de Finanzas. |
| 6. Comparar el corte | [Procedimiento del corte](../postgresql-local/03-corte.md) y [reglas de conciliación](../03-conciliacion.md). La autorización del corte se comunicó en la conversación. Falta identificar su alcance exacto y el archivo correspondiente para ejecutar la comparación. |

## Responsabilidades

- **Ingeniería de datos** mantiene la trazabilidad desde versión, hoja y fila hasta la transacción revisada. Reutiliza las dimensiones y la identidad de transacción de [base central](../base-central/README.md).
- **Ficha 8** mantiene el acceso, Playwright, memoria de cuentas, reintentos y entrega mediante n8n y Drive. Este trabajo no invoca el agente, no inicia sesiones, no pide códigos ni descarga documentos.
- **Finanzas** confirma qué versión se usa, la compañía, moneda, calendario y reglas. Tecnología define el alojamiento de empresa en P-69. Power Query consumirá las [vistas aprobadas](../04-power-query.md) al superar los controles. La base local sigue aislada.

## Procedencia

Se conservaron el inventario previo, el diccionario previo, las dependencias, los errores y el diagnóstico anterior en el material privado del equipo, fuera del repositorio. Se reutilizó el [perfil del piloto](../postgresql-local/perfil_libro.py). El análisis de las demás hojas llega a estructura y dependencias. Queda pendiente validar el cálculo interno de cada informe.
