# Flujos de n8n: índice

**Fecha:** 2026-12-28 · **Ticket:** IFCORE-619

Aquí está registrado cada flujo del proyecto: los once que hay en n8n, los que están diseñados y los de otras pruebas. Son copias limpias, sin credenciales, correos, direcciones ni identificadores reales. Trabajan con datos de prueba, salvo los dos de facturas, que se probaron con una cuenta real autorizada.

## Los once que hay en n8n

Copias sacadas el 2026-12-28; las de Amazon y Suscripciones, el 2026-12-30. «Publicado» quiere decir que n8n atiende su disparador.

| Flujo | Qué hace | Qué lo inicia | En n8n | Copia |
|---|---|---|---|---|
| Finanzas · Flujo principal | Lee el correo y la carpeta Entrada, reparte por ruta, pide la aprobación por correo y avisa el resultado | Reloj cada 15 minutos, a mano u otro flujo | Sin publicar | [flujo-principal](en-n8n/flujo-principal.json) |
| Finanzas · Extractos PDF | Trae un extracto en PDF; el servicio lo lee y controla los saldos | Archivo nuevo en Drive, o a mano | Sin publicar | [extractos-pdf](en-n8n/extractos-pdf.json) |
| Finanzas · Consultar al agente | Consultas de solo lectura: estado, trabajos y rutas | Otro flujo o el asistente | Publicado | [consultar](en-n8n/consultar.json) |
| Finanzas · Órdenes del agente | Recibe órdenes del asistente: leer el correo, avisar o reenviar un aviso | Llamada web con clave | Publicado, con cambios en borrador | [ordenes](en-n8n/ordenes.json) |
| Finanzas · Errores del agente | Avisa por correo y al servicio cuando otro flujo falla | Error de otro flujo | Sin publicar | [errores](en-n8n/errores.json) |
| Finanzas · Códigos de verificación | Busca en el correo el código que pidió un portal y se lo entrega al servicio. Probado como simulación | Llamada web | Publicado | [codigos](agente-finanzas-codigos.json) |
| Finanzas · Códigos de Amazon | Lo activa el agente apenas Amazon le pide un código. Busca en el correo y responde en la misma llamada, sin túnel. No guarda sus ejecuciones | Llamada web con clave propia | Sin publicar: falta su credencial | [codigos-amazon](agente-finanzas-codigos-amazon.json) |
| Finanzas · Facturas de proveedores | Pide la descarga de facturas de un proveedor y sigue el trabajo hasta el final | Reloj cada mañana, o a mano | Sin publicar | [facturas-proveedores](agente-finanzas-facturas-proveedores.json) |
| Finanzas · Facturas a Drive | Recibe cada factura en PDF con su huella. Si ya está en la carpeta, responde con ese enlace; si no, la guarda | Llamada web, o a mano | Publicado | [facturas-drive](agente-finanzas-facturas-drive.json) |
| Finanzas · Suscripciones a Drive | Recibe cada factura y cada recibo, busca o crea la carpeta proveedor / mes / cuenta y guarda el PDF si no estaba. Solo agrega. No guarda las ejecuciones que salen bien | Llamada web con clave propia | Publicado | [suscripciones-drive](agente-finanzas-suscripciones-drive.json) |
| Finanzas · LifeMiles a Drive | Gemelo del anterior: recibe los movimientos de LifeMiles en CSV y Excel, busca o crea la carpeta LifeMiles / mes / persona y guarda el archivo si no estaba. Solo agrega | Llamada web con la misma clave | Publicado el 2026-12-31. Falta probarlo: n8n no ejecuta hasta tener un plan | [lifemiles-drive](agente-finanzas-lifemiles-drive.json) |

De «Órdenes» se guarda el borrador. La versión publicada hace lo mismo; cambian la dirección del servicio y la posición de los nodos.

## Preparados para revisar, sin publicar

Se escribieron el 2026-12-31 y se probaron con un Drive y una hoja simulados. No están en n8n: crearlos o publicarlos necesita autorización.

| Flujo | Qué cambia |
|---|---|
| [Suscripciones a Drive, contrato 2](agente-finanzas-suscripciones-drive-contrato-2.json) | Reemplazaría al publicado. Se detiene si hay dos carpetas con el mismo nombre, no sube un archivo si ya hay otro con ese nombre y otro contenido, vuelve a leer la carpeta después de subir y sabe buscar sin subir. Cada destino autorizado tiene su carpeta |
| [Hoja de seguimiento](agente-finanzas-seguimiento.json) | Nuevo. Escribe las pestañas «Ingresos» y «Documentos» por identificador: repetir una fila la actualiza. `ID-DE-LA-HOJA` es la hoja de cálculo |

**Orden para activarlos:** primero el programa del agente, que entiende los dos contratos; después, el flujo. Para volver atrás se publica otra vez la versión anterior del flujo: el agente lo reconoce solo.

## El rediseño, generado por `armar.mjs`

Es la versión siguiente. Separa la aprobación y las millas en flujos propios, para que una espera no frene a los demás; en n8n esas dos partes siguen dentro del Flujo principal. **Estos archivos no son copia de lo que corre:** se regeneran con `node armar.mjs`, así que no se editan a mano.

| Flujo | Diferencia con lo que hay en n8n |
|---|---|
| [Flujo principal](agente-finanzas.json) | Lanza la aprobación y las millas como flujos aparte |
| [Aprobar copia](agente-finanzas-aprobar.json) | No existe en n8n: sube la copia, pide la aprobación y envía la decisión |
| [Millas](agente-finanzas-millas.json) | No existe en n8n: revisión de millas con su espera |
| [Subir a Drive](agente-finanzas-subir.json) | No existe en n8n: guarda un archivo en Resultados y responde con el enlace |
| [Extractos PDF](agente-finanzas-extractos-pdf.json) | Lanza «Aprobar copia»; en n8n ese paso está apagado |
| [Consultar](agente-finanzas-consultar.json) | Los mismos nodos; cambian ajustes de las consultas |
| [Órdenes](agente-finanzas-ordenes.json) | Los mismos nodos; cambian ajustes del aviso |
| [Errores](agente-finanzas-errores.json) | El mismo flujo; solo cambia la configuración |

## Otros flujos del repositorio

| Flujo | Qué es |
|---|---|
| [Reparto y prueba T6](../../../investigacion/archivo/arquitectura/n8n-prueba-t6.json) | Investigación: reparto por ruta con el caso de puntos |
| [Piloto de facturas](../../../laboratorio/facturas/n8n/invoice-pilot.json) | Laboratorio de facturas, con portales ficticios |
| [Piloto anterior](../../../laboratorio/facturas/n8n/history/invoice-pilot-skyvern.json) | Se conserva como historial |
| [Pruebas](../../../.github/workflows/pruebas.yml) | No es de n8n: GitHub revisa el estilo y corre las pruebas en cada pull request |

## Para importar uno

1. En n8n, menú de tres puntos, «Import from File».
2. Elegir las credenciales en los nodos que las piden. Son de tres tipos: Gmail, Google Drive y Header Auth (la clave del servicio).
3. Cambiar los marcadores:

| Marcador | Qué va ahí |
|---|---|
| `CAMBIAR-POR-LA-DIRECCION-DEL-AGENTE` | La dirección del servicio de Finanzas |
| `correo@ejemplo.test` o `CAMBIAR@correo-de-prueba` | El correo de quien aprueba o recibe avisos |
| `ID-DE-LA-CARPETA` | La carpeta de Drive que dice el nodo |
| `ID-DE-LA-TABLA` | La tabla `entradas-vistas` de n8n, con las columnas clave, ruta y visto |
| `CAMBIAR-POR-EL-ID-…` | El flujo que dice el marcador |
| `CAMBIAR-POR-EL-MCP-DE-TECNOLOGIA` | La conexión al ERP; el nodo está apagado |

4. En los ajustes del flujo, elegir «Finanzas · Errores del agente» como «Error Workflow».

## Cuando un flujo cambia en n8n

1. Descargarlo con «Download» y guardarlo en `en-n8n/`, o sobre su archivo si es uno de los tres que están en esta carpeta.
2. Limpiarlo: quitar `credentials`, `webhookId` y los datos fijados (`pinData`), y poner los marcadores de arriba.
3. Actualizar la fila y la fecha en este índice.
4. Correr `make pruebas` desde `agente`. [`test_flujos_n8n.py`](../../pruebas/test_flujos_n8n.py) falla si un flujo no está en el índice o si trae correos, túneles, carpetas, credenciales o claves.

Se guarda la definición del flujo, nunca sus ejecuciones: esas llevan datos y claves.
