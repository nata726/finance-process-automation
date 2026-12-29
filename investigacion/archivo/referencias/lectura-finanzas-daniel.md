---
tipo: investigacion
tema: finanzas
tarea: T4
estado: borrador
vigencia: respaldo
---

# Qué procesos describe Daniel y cuál investigar primero

> **Vigencia (2026-12-23).** Respaldo. Recomienda empezar por T4, que está en pausa desde el 2026-12-21. El [orden de trabajo](../../../docs/00-inicio.md) cambió el 2026-12-22. El inventario de las guías sigue sirviendo como fuente.

**Inferido · prioridad para Fabián.** Empezar con una ejecución reproducible de la categorización bancaria de la LLC sobre una copia ficticia. El documento de la LLC describe una implementación previa. La primera decisión es si puede reproducirse y reutilizarse. El resto de la cartera aporta dependencias y patrones, con responsables y resultados distintos. [S04 L58–118] · [Levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md)

## Procedencia

**Explícito · inventario de la entrega.** Cada referencia S remite a un Markdown recibido de Daniel. Las líneas corresponden a las versiones identificadas abajo. Los archivos mencionados dentro de esos documentos son dependencias referidas. La carpeta entregada contiene únicamente estos Markdown.

| Ref. | Archivo recibido | Huella SHA-256 de la versión leída |
|---|---|---|
| S01 | `36PP -  Financial Department BLUEPRINT.md` | `6ed8ce6aca27c39e244bcd8f938c149b7a1ab560743b5e969e2bb3061d1ff391` |
| S02 | `Droneview_Transaction_Categorization_Task_Guide.md` | `4e4939bce861c4d292da0b871d67ab242755759f0c99164838b690cbd93a2c3f` |
| S03 | `InFlight_Sales_Blueprint.md` | `cd492fd095af71c7a6bd073f0b4147cc9af914a5e4753f0124c38e29db3dbad1` |
| S04 | `LLC Finance Workspace - Blue Print.md` | `04da7e426f9ffa9e4026441448ba36f4cf69d7104af81a565720c38a1fc9d9d4` |

## Procesos, resultados y decisiones humanas

| Ámbito | Entrada y trabajo descritos | Resultado esperado y decisión que queda en manos de una persona | Evidencia |
|---|---|---|---|
| LLC · T4, categorización bancaria | Extractos acumulativos de tarjeta y cuenta corriente, libro de trabajo elegido por Daniel y configuración de la entidad. Incorporar movimientos contabilizados elegibles, aplicar reglas y conservar las marcas existentes. | Libro dedicado actualizado y relación de casos señalados. Daniel revisa coincidencias con antecedentes marcados y asignaciones ambiguas. | Explícito · S04 L60–87, L113–118, L184–195 |
| LLC · recibos y órdenes de compra | Usar el resultado bancario y la situación actual del recibo en el ERP. Reexaminar pendientes previos antes de contrastar cargos nuevos. | Lista de recibos pendientes y actualización selectiva de marcas y referencias. Un cargo ya marcado por Daniel puede requerir informarlo sin cambiar su marca. | Explícito · S04 L224–255 |
| LLC · comparación de clasificaciones | Comparar una propuesta externa con el libro de trabajo dentro de la ventana elegida. Las columnas pueden ocupar posiciones distintas. | Diferencias para revisión y conciliación de órdenes. Hace falta identificar las dos versiones usadas en cada comparación. | Explícito · S04 L262–291, L301–309. Identificar versiones por ejecución es Inferido. |
| LLC · tesorería | Combinar saldos, cobros previstos, fechas confirmadas y supuestos aprobados para construir una previsión semanal. El documento conserva diseños anteriores. | Escenario de caja con distinción entre cobros respaldados y posibles. Confirmar la interpretación de los campos vigentes antes de reutilizar cálculos. | Explícito · S04 L407–454, L559–560, L597–603 |
| LLC · seguros | Revisar pólizas y modificaciones, con actualización ante una renovación o cambio. | Registro de coberturas, condiciones y asuntos abiertos. Requiere su propio conjunto documental y revisión. | Explícito · S04 L321–337, L376–405 |
| Droneview · categorización de una cuenta | Importar extractos CSV, completar campos calculados, clasificar y comprobar el resumen dependiente. | Libro actualizado y casos por confirmar. La categoría residual puede llegar al resumen antes de resolverse. | Explícito · S02 L14–41, L98–108, L135–161, L192–211. Efecto previo a revisión Inferido de las fórmulas descritas. |
| Grupo inmobiliario · banco y libro mayor | Consolidar extractos por entidad y, dentro de un alcance más estrecho, incorporar exportaciones del mayor. | Resultados por entidad y consolidado. La cuenta que paga puede diferir del propietario económico. El criterio de asignación sigue abierto en el propio documento. | Explícito · S01 L15–38, L76–108, L123–145, L217–249 |
| Ventas y cobros · informe semanal | Comparar el PDF vigente con el histórico estructurado. Reconciliar cambios de estado, duplicados y cambios de definición. | Informe comparativo y nueva instantánea. Consultar interpretaciones comerciales ambiguas antes del cierre. | Explícito · S03 L36–68, L72–123, L128–163, L181–206 |

**Por confirmar · reservas, puntos y vuelos cancelados.** El campo de puntos que queda vacío al importar, una categoría aérea o la devolución de un proveedor no describen la gestión de T6 ni la conciliación de T9. Continúan pendientes sus entradas, sistemas y ejemplos de cierre. S04 L76, L101, L244–246 · S02 L129–135 · [Alcance del ticket](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md)

## Cómo contrastar las dos lecturas

**Inferido.** Para cada diferencia entre revisores, comparar primero entidad, tarea, versión, líneas y carácter de la afirmación. Una preferencia de diseño y una regla vigente se someten a pruebas distintas. Registrar la discrepancia y la evidencia que permitiría resolverla antes de convertirla en una regla del piloto. S04 L64–72 · [Metodología](../../../docs/00-metodologia.md)

- [T4 paso a paso, controles y diferencias entre fuentes](../modelos/t4-lectura-operativa.md)
- [Tecnología propuesta, pruebas y decisiones para Fabián](../arquitectura/t4-tecnologia-por-operacion.md)
