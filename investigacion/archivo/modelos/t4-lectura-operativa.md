---
tipo: investigacion
tema: finanzas
tarea: T4
estado: borrador
vigencia: respaldo
---

# T4 de la LLC · reconstrucción del proceso

[Inventario y referencias S](../referencias/lectura-finanzas-daniel.md) · [Proceso observado](t4-proceso.md) · [Reglas de la sesión y marcas de tiempo](t4-reglas.md)

**Explícito.** El documento principal atribuye la ejecución a un motor común y la política a una configuración específica por entidad. Declara que esa configuración prevalece sobre su texto descriptivo. También relata pruebas de equivalencia anteriores. **Por confirmar.** La versión desplegada, las pruebas y su resultado reproducible requieren el paquete citado, ausente de la entrega. S04 L60–72.

| Paso | Qué ocurre según la fuente de la LLC | Qué comprobar para reproducirlo |
|---|---|---|
| Activar y elegir destino | Daniel deja archivos, designa el libro y trabaja con una copia dedicada a categorización. La frecuencia descrita es aproximada y depende de la llegada de archivos. Explícito · S04 L113–118. | Por confirmar · E-8/E-11. Quién elige la versión cuando Daniel está ausente y qué evento indica que el archivo ya está completo. |
| Identificar entidad y esquema | Hay diferencias entre tarjeta y cuenta corriente. Cambiaron el orden de las columnas y la representación de los campos auxiliares. Explícito · S04 L70–76, L120–131, L302–309. | Inferido · validar encabezados, pestaña y relación interna antes de aplicar la configuración. Ante un esquema desconocido, guardar el diagnóstico y suspender la escritura. |
| Seleccionar movimientos | La descripción combina corte estricto por fecha de contabilización, firma de movimiento y exclusión del día abierto y de filas sin importe contabilizado. La marca de archivo procesado viene después. Explícito · S04 L78–80, L113–118. | Por confirmar · E-6. Cómo recuperar movimientos tardíos o corregidos y distinguir dos compras legítimas que comparten firma. Registrar el motivo de cada exclusión. |
| Clasificar y preservar | El documento describe reglas por entidad, incorporación de líneas que requieren desglose posterior y preservación de decisiones manuales. Algunas coincidencias con antecedentes señalados requieren consulta y otras se exceptúan. Explícito · S04 L64–68, L78–87, L131–160. | Por confirmar · E-1/E-3/E-7. Obtener precedencia, excepciones y versión del catálogo del motor. Antecedentes contradictorios o contrapartes desconocidas requieren disposición explícita. |
| Preparar copia y diferencias | El flujo conserva estilos y marcas de filas anteriores. Daniel puede quitar la marca de novedad al revisar. Las correcciones históricas muestran que ciertas columnas pasaron de fórmulas a valores. Explícito · S04 L74–87, L161–174, L302–309. | Inferido · comparar valores, estructura y estilos contra una referencia antes y después. Las reglas de color deben incluir pestaña, columna y proceso. |
| Resolver revisión | El documento pide consultar coincidencias específicas y entregar la relación de filas señaladas; recoge asignaciones provisionales con decisiones financieras aún abiertas. Explícito · S04 L84–87, L184–195. | Por confirmar · E-2/E-12. Quién puede aprobar por ausencia, qué es solo informativo y qué impide publicar. Conservar estado de revisión separado de la categoría contable. |
| Verificar y cerrar | La descripción prevé entrega del libro y marca del extracto consumido. La conciliación de recibos en el ERP toma el libro como entrada para otro trabajo. Explícito · S04 L113–118, L224–255. | Inferido · registrar por separado copia verificada, publicación y entrega. Si el proceso cae entre dos pasos, releer el destino antes de repetir un efecto. |

## Qué cambia al contrastar los modelos anteriores

| Regla del borrador | Lectura de la nueva evidencia |
|---|---|
| RC-1 · archivo procesado | Explícito · ambas guías usan una marca. La LLC exige contraste contra el libro. Droneview contempla un archivo ya incorporado pero aún sin marca. S04 L80, L113–118 · S02 L25–41. |
| RC-2 · corte | Explícito · la LLC usa fecha de contabilización por hoja y una firma. Droneview habla de la fecha de su única cuenta. Por confirmar · política para llegadas tardías. S04 L78–80 · S02 L34–41. |
| RC-3 · antecedente de clasificación | Explícito · la fuente vigente para la LLC es la configuración. Droneview combina mapa e historia. Por confirmar · desempate y alcance de cada regla. S04 L64–72 · S02 L98–114. |
| RC-4 y RC-5 · marcas y precedentes | Explícito · la LLC conserva marcas de revisión y contempla excepciones a la consulta por coincidencia. Droneview usa marcas distintas en un subconjunto de columnas. Por confirmar · política efectiva por entidad. S04 L82–87 · S02 L156–161. |
| RC-6 · falta de recibo | Explícito · la LLC describe una conciliación posterior con el ERP y marcas distintas según el campo y el estado anterior. Por confirmar · reconciliar la convención de colores de la sesión con este procedimiento. S04 L224–255 · [RC-6 y su referencia temporal](t4-reglas.md). |
| RC-7 · nómina | Explícito · Droneview reconoce un pago de nómina y traslada su periodo a una nota. Por confirmar · esto no resuelve el desglose de la LLC. Solicitar un caso ficticio y su salida esperada. S02 L118, L140 · [RC-7 de la sesión](t4-reglas.md). |
| Sin coincidencia | Explícito · Droneview registra una categoría residual con marca de confirmación; el resumen descrito consulta la categoría sin filtrar esa marca. Inferido · «SIN CLASIFICAR → revisión manual» sirve como estado de seguridad del piloto. Por confirmar · su representación en Excel y en los totales de la LLC. S02 L135, L156–161, L192–200 · S04 L184–195. |

## Discrepancias que cambian la implementación

| Diferencia documental | Consecuencia para la investigación |
|---|---|
| La sección vigente de la LLC define valores auxiliares estáticos y cambios de orden; otras secciones mencionan fórmulas, columnas antiguas y posiciones distintas para la asignación manual. Explícito · S04 L74–76, L126–127, L155, L165–170, L290–309. | Inferido · pedir un libro ficticio representativo y su mapa de columnas. Validar por nombre y función, además de comprobar que se conserva la decisión manual. |
| En el documento inmobiliario hay distintas referencias al libro activo, al estado de migración del mayor y a las partes que podrán cambiar al recalcular. Explícito · S01 L19, L123–143, L217–241. | Inferido · compartir el control de versiones y las pruebas de preservación. El esquema y las categorías siguen ligados a su entidad. |
| Ventas admite varias estimaciones por orden y también describe duplicados que inflan agregados. Se conserva la metodología de versiones anteriores del informe. Explícito · S03 L52–68, L91–108, L140–157. | Inferido · verificar identidad de la línea y versión del formato antes de deduplicar. Es una prueba del proceso comercial, distinta de la firma de movimiento bancario. |
| En caja coexisten fechas estimadas y confirmadas; el resumen vigente convive con instrucciones de diseño anteriores. Explícito · S04 L409–421, L559–560, L597–603. | Inferido · una búsqueda documental debe devolver versión, sección y vigencia. Una instrucción histórica recuperada por similitud puede alterar el pronóstico. |

**Por confirmar · validación empresarial.** La recepción de las guías aporta evidencia para E-1 a E-8 y E-11 a E-13 en ámbitos concretos. E-9 y E-10 necesitan casos de sus propios procesos. E-14, sobre la frontera entre ERP y ejecución local, corresponde a la decisión técnica con Fabián. [Levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md) · [Inventario](../referencias/lectura-finanzas-daniel.md)
