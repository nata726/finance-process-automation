---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: "IFCORE-619 · Proceso 1 · conciliación de recibos por titular"
---

# 05 · Prueba de aceptación, decisiones y bitácora

[Inicio](README.md) · [Guía de ejecución](04-power-query.md) · [Preguntas abiertas del proyecto](../../../docs/01-contexto/preguntas-abiertas.md)

## Evidencia técnica del 31 de diciembre de 2026

| Verificación | Resultado | Alcance |
|---|---|---|
| Pruebas automatizadas de cinco archivos centrales | 94 pasaron | Adaptador ERP, comparación, cruce de facturas, prueba de cortes y modelo de recibos |
| Selección ampliada a siete archivos | 159 pasaron, incluidas las anteriores | Añade vista de Adobe y API de QuickBooks simulada. El servidor de prueba local requirió repetir la ejecución con acceso al puerto local |
| Generador de recibos | Se generaron dos cortes ficticios en carpeta temporal y se repitió el segundo | Sin cuentas reales. La segunda ejecución del mismo corte no agregó cargos |
| Ejemplo de Power Query | Comprobación independiente sobre las entradas ficticias de la consulta. Cinco claves, tres comunes, dos exclusivas y 10.000 centavos por lado | Se verificaron los datos y las igualdades fuera de Excel. Falta ejecutar el lenguaje M en Excel |
| Libro de Daniel, actualización real de Power Query y conciliación productiva | Pendientes | Ningún resultado empresarial certificado |

Reproducción desde `agente/` en el entorno de pruebas del proyecto, con servicios simulados.

```bash
uv run pytest -q -p no:cacheprovider pruebas/test_lectura_erp.py pruebas/test_comparar_reporte.py pruebas/test_cruce_facturas.py pruebas/test_prueba_recibos.py pruebas/test_recibos_modelo.py pruebas/test_adobe_csv.py pruebas/test_quickbooks_api.py
```

### Controles de los cortes ficticios de recibos

| Corte | Filas de origen | Faltantes | Con recibo | Espera cargo | Descartado | Por revisar | 0–30 / 31–60 / más de 60 |
|---|---:|---:|---:|---:|---:|---:|---|
| 21 dic | 65 | 23 | 39 | 1 | 1 | 1 | 11 / 6 / 6 |
| 28 dic | 71 | 21 | 47 | 1 | 1 | 1 | 8 / 6 / 7 |
| 28 dic repetido | 71 | 21 | 47 | 1 | 1 | 1 | 8 / 6 / 7 |

De los seis registros nuevos, tres son pendientes. Llegaron cinco recibos. El puente es 23 + 3 − 5 = 21. Es una verificación de cantidades. Las filas del corte también incluyen partidas que no representan cargos exigibles. Esta prueba no utiliza el ejercicio independiente de cinco casos de Power Query.

## Matriz para verificación previa a uso financiero

| ID | Entrada o perturbación | Resultado que debe observarse | Responsable propuesto |
|---|---|---|---|
| T01 | Dos páginas con ID repetido idéntico | Una partida, repetición visible y total único correcto | Datos |
| T02 | Cambia un ID o el total entre páginas, faltan campos o hay timeout | No sustituir corte. Registrar versión y fallo | Tecnología |
| T03 | Mismo importe y fecha sin ID, dos compras reales | Mantener dos ocurrencias y revisar la identidad | Datos |
| T04 | Dos tarjetas de una persona y una sin asignar | Un titular consolidado y un grupo sin titular por tarjeta | Finanzas |
| T05 | Recibo sin cargo, estado nuevo o reapertura | Separar los tres motivos. Ningún alta automática como pendiente claro | Finanzas |
| T06 | Factura y recibo Adobe para un cargo | Un cargo, una factura, dos documentos. Ningún aumento monetario | Datos |
| T07 | Dos cuentas candidatas o cuenta sin terminar | Revisar ambigüedad o declarar cobertura parcial. No inventar pareja | Operación |
| T08 | Monto igual, moneda distinta o sentido desconocido | No validar pareja monetaria. No compensar divisas | Finanzas |
| T09 | Fecha a −1, +3 y +4 días de factura | Las dos primeras pasan solo el criterio de fecha de Adobe. La última queda fuera | Datos |
| T10 | Cuatro por lado y USD 100 por lado en la demostración | C04 y C05 sin pareja. No declarar igualdad | Datos |
| T11 | Igual total, persona distinta o diferencias individuales compensadas | Detectar y explicar cada desviación | Daniel |
| T12 | Cambio de versión de factura o de tarjeta | Reabrir decisión si cambió la evidencia que la sustentaba | Finanzas |
| T13 | Mezcla de revisiones, fila eliminada o importes duplicados al expandir | Bloquear revisión y mantener el último corte válido | Datos |
| T14 | QuickBooks devuelve cero asentados o falla | No cambiar el total de recibos. Indicar el estado propio del proceso 2 | Tecnología |
| T15 | Mismo corte leído dos veces | Mismos IDs, cantidades e importes. Sin duplicar decisiones ni entregas | Datos |

La matriz define lo que se exige. El resultado conjunto de las pruebas de código no certifica cada caso de esta matriz en producción.

## Acta privada del primer contraste

Copiar este formato en el espacio autorizado para el corte. En el repositorio conservar únicamente la conclusión depurada. Revisar con Daniel de tres a cinco casos reales, incluida una excepción, y medir tiempo manual de referencia. La muestra explica las decisiones. Los totales y controles de integridad se calculan sobre el universo completo.

| Elemento | Completar fuera del repositorio |
|---|---|
| Alcance | Ambiente, compañía, organización, periodo, zona horaria, tarjetas, moneda, hora del módulo y hora del reporte |
| Evidencia | Lotes, huellas de versiones, cobertura de cada cuenta Adobe, reglas, versión del libro, hoja y responsable |
| Control del módulo | Total declarado, recibido y único, ilegibles, estados, sin titular, reabiertos y pendientes brutos |
| Control de Daniel | Recuento y valor por titular, mes y moneda en hoja, reporte y copia tabular |
| Puente | Comunes, solo módulo, solo Daniel, ambiguos, diferencias monetarias, traslados de titular y ajustes aprobados |
| Evidencia Adobe | Con factura posible, confirmada, sin candidata, sin cobertura y resuelto en el módulo. No sumar estas banderas |
| Decisión individual | ID del caso, causa, prueba, responsable, momento, resolución, revisión y próxima acción |
| Cierre | ¿Coincide el detalle? ¿Cuadran importes y cantidades? ¿Hay excepciones documentadas? ¿Quién aprueba y cuándo? ¿Qué corte queda visible? |

**Criterio propuesto** · No liberar como validado un resultado con cobertura crítica desconocida, diferencias sin explicar, dirección o moneda sin confirmar, cargo duplicado, asociación ambigua con impacto o ajuste pendiente de aprobación. Un recuento provisional puede mostrarse con su limitación. Con excepciones aceptadas, etiquetar «conciliado con ajustes» y conservar el puente. Usar «idéntico» solo cuando también coincide el detalle.

## Bitácora y próximos acuerdos

- **31 dic · origen del pedido.** Natalia solicitó el recorrido y aportó el diagrama por capas. El [inicio](../../../docs/00-inicio.md), el [modelo de T10](../../../docs/procesos/1-recibos-pendientes/modelo-automatizado.md) y la [plataforma común](../../../docs/04-automatizacion/plataforma-de-datos/README.md) fijan el contexto. El inventario local de herramientas, el análisis agregado de cobertura y la ficha 8 se usaron como antecedentes identificados. No se incorporaron sus archivos privados.
- **31 dic · delimitación.** Reutilizar conectores, comparador, memoria operativa, cruces y consultas. Se añade el contrato de entrega, la prueba explicativa de Excel y los controles del reporte. Motor central pendiente de P-69. Power Automate queda opcional. [Criterios técnicos](../../../docs/04-automatizacion/criterios-de-viabilidad.md).
- **Daniel y Natalia** · Resolver G-1.1, P-27, PM-1.3, PM-1.4, P-64 y P-71. Acordar referencia, meses, fecha, signos, reabiertos, notas, significado de Total, canal privado y evidencia de aprobación. Priorizar un corte común con detalle.
- **Tecnología** · Resolver P-03, P-47, P-65, P-73 y P-74. Confirmar herramienta y organización, asignación de titular, acceso de servicio, enumeraciones, producción y campos faltantes. Definir custodia del corte con P-61 y P-69.
- **Equipo de datos** · Comparar el primer corte autorizado sin cambiar el agente. Cuando exista un puente verificable de identificadores y cobertura, ejecutar el control D de la guía y registrar diferencias. Mantener en la ficha 8 la operación de cuentas y entregas. No exigir QuickBooks productivo para validar el proceso 1.
