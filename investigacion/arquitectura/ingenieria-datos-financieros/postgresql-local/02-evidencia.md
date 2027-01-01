---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · PostgreSQL local y primera carga
---

# 02 · Bitácora de implementación y aceptación

[Inicio](README.md) · [Repetir las comprobaciones](01-operacion.md) · [Próxima validación](03-corte.md)

**31 de diciembre de 2026 · equipo local.** La responsable confirmó que hay un corte autorizado y que aún no hay servidor asignado por Tecnología. Decidió avanzar con PostgreSQL local aislado. El alcance de la ejecución real fue control documental de Adobe de los dos meses priorizados en la [entrega de suscripciones](../../../../docs/04-automatizacion/plataforma-de-datos/6-suscripciones-a-drive.md). El expediente del corte financiero sigue por identificar. Esta nota conserva resultados depurados según la [metodología](../../../../docs/00-metodologia.md).

| Verificación ejecutada | Resultado |
|---|---|
| Versión del servidor, canal de acceso y directorio de datos | PostgreSQL 18.3 en clúster propio. Conexión local por socket y sin escucha de red |
| Segunda instalación sobre la misma versión | Detectó las dos bases previamente instaladas |
| Permisos | Diez comprobaciones de denegación con roles restringidos, incluidas las dos entradas financieras en el piloto |
| Caso ficticio de P1 y QB | El primer envío generó candidato, el segundo se reconoció como repetido y el contable quedó separado. Sin decisión falló Q06 y no hubo publicación |
| Ámbito de prueba | La prevalidación rechazó otra organización. La simulación no dejó el candidato financiero |
| Pruebas negativas sintéticas | Cambiar contenido con el mismo lote o declarar más pares que documentos provocó rechazo sin filas parciales y con registro de intento |
| Captura real | Una captura con dos filas mensuales. El reenvío idéntico se reconoció como repetido. Lectura posterior igual al resultado agregado de SQLite |
| Control cruzado | El número de cuentas con todas sus parejas marcadas como entregadas coincidió con el resumen de entregas por mes. Hay documentos sin pareja entregada en diciembre |
| Aislamiento | Cero entradas financieras y cero sellos en la base piloto en la verificación posterior |
| Copia y restauración | Se contrastaron captura, bitácora, vista y versión en una base temporal independiente del mismo clúster |

## Qué significa la medición

1. El periodo proviene de la fecha de factura. La clave del proveedor y de la factura vincula el recibo dentro de SQLite. No se trasladan claves, titulares, números, tarjetas, enlaces, archivos ni importes.
2. Hay recibo registrado si tiene archivo o entrega informados. Cada documento se considera entregado si el registro tiene su referencia de entrega. Un par requiere las dos referencias en la misma factura. El control no abrió Drive ni verificó que los archivos sigan allí.
3. Se compara el número de cuentas cuyos pares aparecen completos contra el número de cuentas distintas del resumen de entregas con ambos estados en Drive. Igualdad en cantidad no acredita que sean exactamente las mismas cuentas ni que todas las cuentas previstas estén presentes.
4. La huella identifica los recuentos ordenados, no los PDF ni la composición individual. Cambios entre documentos que mantengan las mismas cantidades requieren investigación en la ficha 8. No hay un desglose por compañía validado. No atribuir las métricas a una compañía determinada.
5. La diferencia entre facturas y pares entregados mide seguimiento documental. Solo el cruce financiero puede determinar los cargos pendientes del reporte del Project Manager. No hay un cierre financiero derivado de estas métricas.

## Evidencia reproducible

El [control de origen](control_adobe.sql) y la vista `reporting.vw_control_adobe` permiten comparar ambas lecturas. El lote y las horas de ingreso se consultan en `piloto.captura`. El registro de inicios y desenlaces está en `piloto.intento`. Los resultados del equipo se consultan mediante `piloto.py estado`. La base, las copias y los artefactos reales permanecen fuera del repositorio.
