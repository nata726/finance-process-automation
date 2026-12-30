---
tipo: diseno
estado: propuesto
fecha: 2026-12-29
vigencia: vigente
---

# Plataformas de Microsoft y herramienta por paso del flujo

**Estado:** propuesto · **Fecha:** 2026-12-29 · Parte de la [plataforma de datos](README.md) · **Validación:** pendiente del Project Manager y de Tecnología

Qué herramienta se adapta mejor a cada paso del flujo y qué papel tendrían las plataformas de Microsoft: Power Query, Power BI, Power Automate, Power Apps, Dataverse, Fabric, Azure Data Factory, Azure SQL y las herramientas de SQL Server. Lo pidió la responsable del proyecto el 2026-12-29. Es una comparación para decidir: no adelanta la fase de ningún proceso ni reemplaza la [revisión de viabilidad](../criterios-de-viabilidad.md) formal.

## Cómo se leen las fuentes

- **[MS n]:** página oficial de Microsoft, consultada el 2026-12-29. La lista está [al final](#páginas-de-microsoft-consultadas).
- **Presentación del 28:** la presentación de opciones de Microsoft que preparó la responsable del proyecto el 2026-12-28. Se conserva fuera del repositorio.
- Las demás citas y las etiquetas son las del [README](README.md#cómo-se-leen-las-fuentes).
- **Precios:** no se copian aquí. Están en las páginas de Microsoft [MS 1], [MS 2] y [MS 3], y cambian por país y por contrato.

## Conclusión

**Lo que mejor se adapta es una combinación.** El programa propio obtiene y calcula; una fuente común guarda; Microsoft entra en la parte que las personas ven: el libro de revisión y, si hay licencia, un tablero. — Propuesto

Coincide con la presentación del 28, que recomienda mantener el agente y n8n e incorporar Microsoft solo donde simplifique la entrega, la consulta o la aprobación. — Explícito (presentación del 28)

Llevar todo a Microsoft no se adapta mejor. Lo difícil de estos procesos es **conseguir el dato**, y en ese paso sus plataformas no aportan una vía nueva. — Inferido de la tabla siguiente

## Lo que el flujo exige

| Hecho | Qué implica para la elección | Fuente y etiqueta |
|---|---|---|
| **Vía 1, páginas:** parte de los datos se obtiene entrando a páginas con usuario, código de verificación o captcha | Hace falta un programa que navegue y un equipo donde correrlo | [Recibos](../../procesos/1-recibos-pendientes/2-modelo.md), [puntos](../../procesos/4-puntos-de-fidelidad/2-modelo.md). Explícito |
| **Vía 2, conexiones:** QuickBooks y el ERP se leen por su conexión, no por su página. La de QuickBooks no entrega los pendientes del banco (P-51); la del ERP aún no entrega los cargos de tarjeta (P-05) | Hacen falta una autorización por compañía en QuickBooks y un usuario de lectura en el ERP. Mientras tanto, la exportación manual | [QuickBooks](../../procesos/2-quickbooks-sin-categorizar/modelo-automatizado.md), [preguntas abiertas](../../01-contexto/preguntas-abiertas.md). Explícito |
| Lo que entra con navegador, usuario y clave corre en un equipo local | La nube no cubre la extracción | [Sesión del 16](../../02-entendimiento/sesiones/2026-12-16-avance-del-agente.md) [27:15]. Explícito (Tecnología) |
| Son pocos reportes, semanales, para seis compañías | Las herramientas pensadas para grandes volúmenes sobran | [QuickBooks](../../procesos/2-quickbooks-sin-categorizar/modelo-automatizado.md), [caja](../../procesos/6-caja-semanal/README.md). Explícito la frecuencia; Inferido lo del volumen |
| Los libros están en Google Drive, con la versión de escritorio | Las conexiones de Microsoft con Excel piden OneDrive o SharePoint [MS 6] | [Recibos, entendimiento](../../procesos/1-recibos-pendientes/1-entendimiento.md) [V 33:49–34:09]. Explícito |
| Ya se perdió un lote guardado en Drive | Una carpeta sincronizada no es un lugar seguro para los cortes | [LLC L182]. Explícito |
| El estado de un recibo está en el **color** del importe | Una conexión de tabla trae valores, no colores: hay que leerlo con código | [LLC L248]. Explícito el color; Inferido la consecuencia |
| Cinco de los seis procesos parten de los mismos dos libros | Pesa más la fuente común que la herramienta de cada reporte | [Mapa de procesos](../../02-entendimiento/mapa-de-procesos.md). Inferido |
| El Project Manager prefiere no abrir otra plataforma y quiere algo portable | Cada plataforma nueva va contra ese pedido | [Aplicabilidad](../aplicabilidad-por-proceso.md) [S 49:47–50:10]; [observación del 9](../../02-entendimiento/sesiones/2026-12-09-observacion.md) [S 33:15–33:38]. Explícito |
| El destino es el módulo del ERP, no las hojas de cálculo | Lo que se construya alrededor de Excel debe poder cambiar de fuente | [Sesión del 16](../../02-entendimiento/sesiones/2026-12-16-avance-del-agente.md) [23:57]. Explícito |
| El Gerente quiere la información «con un clic» | Un tablero que se actualiza solo encaja con ese pedido | [Caja, entendimiento](../../procesos/6-caja-semanal/1-entendimiento.md) [R 01:01:00]. Explícito el pedido (G-6.2); Inferido el encaje |
| En la lista de suscripciones del libro aparecen Microsoft 365 y Power BI | Puede haber licencias ya contratadas | [Gastos de TI](../../procesos/5-gastos-de-ti/2-modelo.md) [H 7] (pantalla de `D&S`). Explícito que aparecen; Por confirmar qué licencias están activas (P-70) |

## La combinación propuesta

```mermaid
flowchart LR
    origenes["Cuentas, ERP y archivos"]
    fuenteComun["Fuente común (falta P-69)"]
    corte["Corte validado"]
    libro["Libro de revisión en Excel"]
    projectManager["Project Manager"]
    reporte["Reporte generado"]
    tablero["Tablero de Power BI (falta P-70)"]
    gerencia["Gerencia"]
    origenes -->|"Extrae el programa propio"| fuenteComun
    fuenteComun -->|"Validan Python y SQL"| corte
    corte -->|"Consulta Power Query"| libro
    libro -->|"Presenta"| projectManager
    projectManager -->|"Aprueba en el agente"| reporte
    reporte -->|"Entregan supervisor y n8n"| gerencia
    corte -.->|"Actualiza, si hay licencia"| tablero
    tablero -.->|"Consulta"| gerencia
```

## Paso por paso

| Paso | Opciones comparadas | La que mejor se adapta | Por qué |
|---|---|---|---|
| **1a. Obtener los datos de páginas** | Programa propio con navegador · robot de escritorio de Power Automate | **Programa propio** | La descarga de facturas ya funciona con cuentas reales autorizadas ([qué está construido](README.md#qué-está-construido)). El robot de escritorio de Microsoft solo corre en Windows y, sin una persona presente, pide una licencia por robot [MS 8]. Sus conexiones no llegan a estos portales — Inferido |
| **1b. Obtener los datos por conexión** | Programa propio · n8n · Power Automate · Data Factory | **Programa propio, de lectura:** QuickBooks con la autorización de cada compañía y el ERP con la conexión de Tecnología | Power Automate no tiene conexión con QuickBooks Online [MS 24]. La de Data Factory solo lee tablas contables [MS 14]. Ninguna resuelve los pendientes del banco (P-51) |
| **2. Guardar** | ERP · PostgreSQL · Azure SQL · almacén de Fabric · Dataverse | **Primero el ERP. Si no alcanza, una base administrada: PostgreSQL o Azure SQL, la que Tecnología ya maneje** | Es la decisión del 2026-12-28 ([decisiones](../../00-decisiones.md)). La presentación del 28 propone Azure SQL si no hay una base administrada. Fabric pide una capacidad de pago [MS 12] y Dataverse no viene con Microsoft 365 [MS 5] |
| **3. Validar y cruzar** | Python y SQL · Power Query o Dataflow · expresiones de Power Automate | **Python y SQL** | Ya existe, con pruebas. El criterio 4 pide que las cifras salgan de código que se pueda probar. Dos motores darían dos resultados ([regla central](3-excel-y-power-query.md)) |
| **4. Revisar** | Libro de Excel con Power Query · Power Apps · interfaz de chat · módulo del ERP | **Libro de Excel con Power Query, solo de revisión** | Es la herramienta que el Project Manager ya usa y no toca sus libros. Power Apps pide licencia Premium [MS 3] y repetiría el módulo |
| **5. Entregar** | Archivo generado · SharePoint con aviso · tablero de Power BI | **Archivo generado sin abrir Excel. Power BI como segunda forma, si la licencia existe** | El archivo no depende de que nadie abra un libro (decisión del 28). El tablero responde al «con un clic» |
| **6. Programar y avisar** | Supervisor y n8n · Power Automate | **Supervisor y n8n, con un solo calendario** | Ya están construidos. Power Automate haría lo mismo con sus conexiones estándar [MS 9]; conviene solo si los reportes se entregan en SharePoint |
| **7. Aprobar** | Pausa del agente · aprobaciones de Power Automate · enlace de correo de n8n | **Pausa del agente** | Probada en el laboratorio con datos ficticios. Las aprobaciones de Microsoft se responden por Outlook, Teams o su portal [MS 10]; el canal de la empresa está por confirmar (P-55) |

## Proceso por proceso

| Proceso | Lo que lo frena | Qué aportaría Microsoft |
|---|---|---|
| [1. Recibos](../../procesos/1-recibos-pendientes/modelo-automatizado.md) | La exportación real del módulo y la validación | El libro de revisión y, después, un tablero por titular |
| [2. QuickBooks](../../procesos/2-quickbooks-sin-categorizar/modelo-automatizado.md) | Ninguna conexión lee los pendientes del banco (P-51) | **Nada.** La conexión de Data Factory lee tablas contables y su permiso vence a los 180 días [MS 14] |
| [3. Inventario](../../procesos/3-inventario/modelo-automatizado.md) | Los términos del proveedor prohíben los robots; falta saber si el ERP asume el inventario (TI-3.2) | Poco. El destino previsto del inventario es una hoja de Google |
| [4. Puntos](../../procesos/4-puntos-de-fidelidad/modelo-automatizado.md) | La persona debe entrar: hay captcha y código | Solo mostrar el resultado |
| [5. Gastos de TI](../../procesos/5-gastos-de-ti/2-modelo.md) | Falta el alcance. Las fuentes son dos tableros, una hoja de Google y una pestaña del libro | **El mejor candidato para Power BI:** lee hojas de Google [MS 15] y junta fuentes. Solo con una copia sin las claves (P-58) |
| [6. Caja](../../procesos/6-caja-semanal/README.md) | Se queda en Excel hasta demostrar equivalencia | Power Query podría reemplazar la copia manual de dos pestañas entre los libros (P-38). Por confirmar: no trae los colores y hay que probarlo con una copia |

## Veredicto por plataforma

| Plataforma | Veredicto | Motivo |
|---|---|---|
| Power Query en Excel | **Usar** | Para revisar. La [prueba](3-excel-y-power-query.md#guía-de-la-prueba-en-excel) ya está diseñada. En Mac importa y actualiza archivos CSV y libros de Excel [MS 16] |
| Power BI | **Probar si hay licencia** | Es lo más útil de Microsoft para este flujo. Un reporte se arma en el navegador subiendo un archivo [MS 17]; el programa de escritorio es solo para Windows [MS 18] |
| Azure SQL | **Candidata** | Junto con PostgreSQL, si el ERP no puede ser la fuente común. Decide Tecnología (P-69) |
| Power Automate | **Solo si se entrega en SharePoint.** Se ensaya en la [prueba de concepto](#prueba-de-concepto-con-las-pruebas-gratuitas) | Repite lo que hace n8n. Para escribir dentro de un libro lo exige en OneDrive, SharePoint o un grupo de Microsoft 365 [MS 6] |
| Fabric, con Dataflow Gen2 | **No por ahora.** Su prueba gratuita sirve para ensayar Power BI | Pide una capacidad y licencia por persona [MS 12], [MS 13]. Duplicaría las reglas |
| Dataflows de Power Platform y Dataverse | **No** | Otra base más. Dataverse no está incluido en las licencias de Microsoft 365 [MS 5] |
| Power Apps | **Esperar** | Depende de lo que cubra el módulo del ERP (P-04) |
| Azure Data Factory | **No** | Pide una suscripción de Azure y se cobra por uso [MS 19]. Para leer un equipo o una red privada necesita un equipo con Windows encendido [MS 20] |
| Herramientas de integración y análisis de SQL Server | **No** | Salvo que Tecnología ya administre un SQL Server (P-69) |
| Copilot Studio | **No** | Ya hay un agente en pruebas, y falta definir qué datos pueden ir a servicios externos (P-03) |

## Límites comprobados

- **Excel en línea:** la conexión de Power Automate trabaja con libros en OneDrive, SharePoint o grupos de Microsoft 365, con tablas, y no admite ediciones simultáneas [MS 6].
- **Hojas de Google:** la conexión de Power Automate no deja elegir hojas de unidades compartidas [MS 11]. Power BI sí lee hojas de Google; Excel no tiene ese origen [MS 15].
- **Licencia incluida en Microsoft 365:** cubre las conexiones estándar. Las Premium, las hechas a medida, los robots y Dataverse quedan fuera [MS 5]. PostgreSQL es Premium [MS 7].
- **Power BI:** con capacidad compartida admite ocho actualizaciones programadas al día [MS 21]. Quien publica y quien ve necesitan licencia de pago, salvo en capacidades grandes [MS 2], [MS 12].
- **«Publicar en la web»** deja el reporte a la vista de cualquier persona en internet, sin autenticación [MS 22]. No se usa con datos de la empresa.
- **Equipos:** la puerta de enlace para leer datos locales se instala en Windows, en un equipo siempre encendido [MS 23].
- **Fabric:** tiene una prueba gratuita de 60 días que no está pensada para operar y depende de la configuración del administrador [MS 13].
- **Actualizar un libro desde Power Automate** puede informar éxito sin haber actualizado ([README](README.md#qué-hace-cada-herramienta)).

## Contra los ocho criterios

Compara la combinación propuesta con la alternativa de llevar todo a Microsoft. Es una primera lectura con los [criterios del proyecto](../criterios-de-viabilidad.md). — Inferido

| Criterio | Combinación propuesta | Todo en Microsoft |
|---|---|---|
| 1. Acceso | Los mismos bloqueos | Los mismos bloqueos |
| 2. Integración | El ERP va primero | Crea otra base junto al ERP: riesgo de duplicar a Tecnología (R8) |
| 3. Datos | Lee los libros como están, incluido el color | Exige mover los libros y convertir el color en columna |
| 4. Cálculo | Código con pruebas | Reglas en consultas, sin pruebas automáticas |
| 5. Seguridad | Datos en el equipo o en la base que se elija | Datos en la nube de Microsoft: falta la respuesta a P-03 |
| 6. Operación | Falta definir dónde corre y quién lo mantiene (P-61) | **Ventaja:** tableros y actualización sin depender de un equipo personal. La extracción sigue necesitando un equipo, y es otra plataforma que administrar |
| 7. Autonomía | Aprobación antes de enviar | Igual |
| 8. Prueba mínima | Ya hay pruebas con datos ficticios | Habría que empezar con una prueba gratuita |

## Qué cambiaría esta recomendación

- Que la empresa ya tenga contratadas una capacidad de Fabric, Power BI y SharePoint (P-70).
- Que Tecnología decida llevar sus datos a Azure (P-69).
- Que los libros pasen a SharePoint u OneDrive.
- Que el mantenimiento quede en Finanzas y no en Tecnología: un tablero es más fácil de mantener que un programa.

## Sin confirmar

- Qué pasa con los flujos de Power Automate cuando termina su prueba: la página no lo dice [MS 4].
- Qué licencias de Microsoft están activas y si hay OneDrive o SharePoint (P-70).
- Qué equipo usa cada persona. Hay indicios de que el Project Manager trabaja en Mac — Inferido.
- El precio de la capacidad de Fabric: la página no mostró valores en la consulta.
- Si Power BI actualiza una hoja de Google sin instalar una puerta de enlace.

## Prueba de concepto con las pruebas gratuitas

El 2026-12-29 la contraparte técnica preguntó si la prueba de concepto se puede hacer con la prueba gratuita o los 90 días de Microsoft. **Sí se puede.** Coincide con la respuesta del Project Manager: primero se define el camino, la contraparte técnica lo aprueba y después se compran las licencias. — Explícito los dos mensajes ([bitácora](../../00-bitacora.md)); el alcance que sigue, Propuesto

| Herramienta | Qué ofrece gratis | Para qué se probaría |
|---|---|---|
| Excel con Power Query | No necesita prueba si ya hay Excel de Microsoft 365 (P-70) | Revisar el corte. Va primero |
| Power Automate | 90 días con las funciones Premium, salvo los créditos de inteligencia artificial y el almacenamiento [MS 4]. Pide una cuenta de trabajo o de estudio y Tecnología puede tener cerrado el registro [MS 25] | Avisar y pedir la aprobación |
| Fabric | 60 días, solo para evaluar; incluye una prueba individual de Power BI [MS 13]. El administrador debe permitirla | Tablero para la Gerencia |

**Alcance:** un solo reporte, recibos pendientes por titular, con **datos inventados del laboratorio**. No se usa el libro del Project Manager: sus transacciones son ficticias, pero otras hojas parecen reales.

| Paso | Qué se hace | Se da por bueno cuando |
|---|---|---|
| 1 | El programa propio genera el corte en CSV | Pasa sus controles |
| 2 | Excel con Power Query lo carga y lo actualiza dos veces | Los totales no cambian ni se duplican filas |
| 3 | Power BI muestra el mismo corte | Coincide con Excel, por titular y por mes |
| 4 | Power Automate avisa y pide la aprobación | Llega una sola vez y queda registrado quién aprobó |
| 5 | Se carga un segundo corte, con un recibo que llegó después | El pendiente desaparece en las tres vistas |

Durante el paso 4, n8n no manda el mismo aviso. Dos calendarios darían dos envíos.

**Al terminar se informa:** qué coincidió, qué falló, qué quedó a mano, cuánto trabajo tomó y qué licencia haría falta para seguir. Con eso la contraparte técnica aprueba o descarta. Probar no es adoptar.

**Lo que esta prueba no resuelve:** entrar a las páginas, leer los pendientes de QuickBooks ni recibir la exportación del ERP.

**Cuidados:**

- Las pruebas se activan cuando los pasos 1 y 2 estén listos, para no gastar los días.
- Al terminar la de Fabric se pierde el acceso a su capacidad y el contenido se conserva 14 días [MS 13]. El reporte se guarda aparte antes.
- No se usa «Publicar en la web» [MS 22] ni datos reales antes de la respuesta a P-03.

**Hace falta de la contraparte técnica:** la cuenta de trabajo, el permiso del administrador y las licencias que ya existen (P-70).

## Orden propuesto

1. **Ahora:** validar recibos con el Project Manager y correr la prueba de Excel con datos ficticios. No dependen de ninguna licencia.
2. **Con la respuesta a P-70:** hacer la [prueba de concepto](#prueba-de-concepto-con-las-pruebas-gratuitas) con licencias existentes o con las pruebas gratuitas.
3. **Con la respuesta a P-69:** elegir la fuente común.
4. **Con recibos validado:** decidir con la Gerencia si el reporte llega como archivo, como tablero o de las dos formas.

Ninguna prueba con datos reales en un servicio de Microsoft se hace antes de la respuesta a P-03.

## Páginas de Microsoft consultadas

1. [Precios de Power Automate](https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing)
2. [Precios de Power BI](https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing)
3. [Precios de Power Apps](https://www.microsoft.com/en-us/power-platform/products/power-apps/pricing)
4. [Tipos de licencia de Power Automate](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/types)
5. [Licencias incluidas con otros productos](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/deep-dive-on-specific-license)
6. [Conexión Excel Online (Business)](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/)
7. [Conexión PostgreSQL de Power Automate](https://learn.microsoft.com/en-us/connectors/postgresql/)
8. [Requisitos de los flujos de escritorio](https://learn.microsoft.com/en-us/power-automate/desktop-flows/requirements)
9. [Conexiones estándar](https://learn.microsoft.com/en-us/connectors/connector-reference/connector-reference-standard-connectors)
10. [Aprobaciones](https://learn.microsoft.com/en-us/connectors/approvals/)
11. [Conexión Google Sheets de Power Automate](https://learn.microsoft.com/en-us/connectors/googlesheet/)
12. [Licencias de Fabric](https://learn.microsoft.com/en-us/fabric/enterprise/licenses)
13. [Prueba de Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/fabric-trial) y [Dataflow Gen2](https://learn.microsoft.com/en-us/fabric/data-factory/dataflows-gen2-overview)
14. [Conexión QuickBooks de Data Factory](https://learn.microsoft.com/en-us/azure/data-factory/connector-quickbooks)
15. [Orígenes de Power Query por producto](https://learn.microsoft.com/en-us/power-query/connectors/) y [Google Sheets](https://learn.microsoft.com/en-us/power-query/connectors/google-sheets)
16. [Orígenes de Power Query por versión de Excel](https://support.microsoft.com/en-us/excel/power-query-data-sources-in-excel-versions)
17. [Crear un reporte en el servicio de Power BI](https://learn.microsoft.com/en-us/power-bi/create-reports/service-report-create-new)
18. [Obtener Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-get-the-desktop)
19. [Precios de las canalizaciones de Data Factory](https://azure.microsoft.com/en-us/pricing/details/data-factory/data-pipeline/)
20. [Entorno de ejecución autohospedado](https://learn.microsoft.com/en-us/azure/data-factory/create-self-hosted-integration-runtime)
21. [Actualización de datos en Power BI](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data)
22. [Publicar en la web](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-publish-to-web)
23. [Instalar la puerta de enlace de datos](https://learn.microsoft.com/en-us/data-integration/gateway/service-gateway-install)
24. [Todas las conexiones de Power Automate](https://learn.microsoft.com/en-us/connectors/connector-reference/)
25. [Registro en Power Automate](https://learn.microsoft.com/en-us/power-automate/sign-up-sign-in)
