---
fecha: '2026-12-10'
tipo: investigacion
tema: acceso-expedia
tarea: T6
estado: borrador
pedido: ../pedidos/2026-12-10-acceso-reservas-expedia.md
validacion: pendiente
vigencia: respaldo
---

# Vías oficiales para reservas y reembolsos de Expedia

## Pregunta y respuesta corta

Respuesta al [pedido de acceso Expedia](../pedidos/2026-12-10-acceso-reservas-expedia.md).

**Explícito documental:** el proceso observado usa una sesión iniciada por Daniel para consultar reservas; las cancelaciones se ven en itinerarios y avisos. Fuente: [observación](../../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md), [S 27:15–30:32], [S 45:01–47:31].

**Inferido — hipótesis para diseño:** no dar por autorizado un navegador automatizado por ser propia la cuenta. Separar consulta manual, notificaciones, contratación de API y exportación; comprobar primero el producto y las condiciones aplicables.

## Alternativas y requisitos

| Vía | Qué está sustentado | Alcance y costo | Etiqueta y fuente |
| --- | --- | --- | --- |
| Rapid API de socios | Requiere ser socio, aprobación, credenciales y revisión antes de producción | API de negocio contratada; no demuestra acceso al historial de compras previas de una cuenta de consumidor. Tarifa y costo aplicables no publicados en la página consultada | Explícito sobre incorporación; acceso histórico y costo Por confirmar [F2] |
| Rapid Flight API | Existe documentación específica de vuelos | No basta para afirmar acceso a vuelos, cancelaciones y reembolsos de la cuenta actual; validar contrato y cobertura | Explícito sobre producto; cobertura Por confirmar [F3] |
| Cuenta o programa empresarial | Debe identificarse el producto que la empresa realmente utiliza | No se confirmó una cuenta corporativa con delegación, informes o API de lectura para la cuenta observada | Por confirmar; pregunta del pedido y alcance de [F1–F3] |
| Consulta manual y soporte de la reserva | Los términos distinguen la cuenta, la confirmación y la gestión de cambios | No acredita extracción masiva ni una exportación CSV/Excel; confirmar función disponible y permiso de descarga | Explícito sobre esos mecanismos; exportación Por confirmar [F1] |
| Notificaciones y confirmaciones | Expedia informa sobre cambios/cancelaciones comunicados por la aerolínea | Pueden ser evidencia del evento; no prueban un abono bancario. La lectura automática del buzón tiene autorización independiente | Explícito sobre aviso [F1]; alcance de uso Inferido |
| Informe o exportación oficial | No se verificó un endpoint o exportador de historial de esta cuenta | Pedir a soporte formato, cobertura, consentimiento, periodicidad y condiciones antes de diseñar | Por confirmar |

## Restricciones del navegador

**Explícito:** la sección de uso del servicio de [F1] incluye la prohibición de acceso, monitorización o copia de contenido mediante robots, scrapers u otros medios automatizados, así como eludir medidas de limitación.

**Inferido:** ser titular de la cuenta, mantener una sesión iniciada o supervisar una herramienta no constituye una excepción demostrada. Antes de un piloto real, solicitar una vía autorizada o aclaración escrita del proveedor sobre la cuenta y la operación. No eludir CAPTCHA ni controles de acceso.

**Por confirmar:** dominio/región y versión de términos que rigen la cuenta y cada reserva; un acuerdo de socio podría establecer un alcance distinto. No se concluye que Expedia carezca de APIs; se distingue su existencia del permiso para esta cuenta.

## Reservas, cancelaciones y reembolsos no son el mismo registro

**Inferido — hipótesis de datos:** registrar por separado reserva, evento de cancelación, aceptación del proveedor, reembolso emitido y abono confirmado. Un correo o un itinerario cancelado no cierra la conciliación. Respaldo: eventos observados [S 45:01–47:31] y [F1].

## Comprobaciones a proponer al equipo

- **Por confirmar:** producto, cuenta empresarial o individual, región y titular que puede autorizar.
- **Por confirmar:** si existe contrato de socio y su alcance para reservas anteriores.
- **Por confirmar:** informes o exportaciones, metadatos incluidos y estado de cancelación/reembolso.
- **Por confirmar:** precio del acceso que corresponda y restricciones de conservación de datos.
- **Inferido:** mantener el prototipo de navegador en datos ficticios hasta resolver permisos y condiciones.

Son pendientes de investigación; las preguntas oficiales se gestionan mediante [pendientes para documentación](../../pendientes-para-documentacion.md).

## Fuentes oficiales

Consultadas el 2026-12-10.

- [F1: términos del servicio Expedia, uso, cambios y reembolsos](https://www.expedia.com/legal/terms).
- [F2: incorporación y requisitos de Rapid API](https://developers.expediagroup.com/rapid/setup).
- [F3: documentación de Rapid Flight API](https://developers.expediagroup.com/rapid/flights).

## Lo que no se pudo confirmar

No se verificaron exportaciones, API de actividad de una cuenta de consumidor, un producto corporativo elegible para esta empresa ni precios de su acceso. Las opciones anteriores son hipótesis para la fase de diseño, no autorización para automatizar.
