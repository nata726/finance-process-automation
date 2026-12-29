---
fecha: '2026-12-10'
tipo: investigacion
tema: reembolsos
tarea: T9
estado: borrador
pedido: ../pedidos/2026-12-10-conciliacion-reembolsos-vuelos.md
validacion: pendiente
vigencia: respaldo
---

# Conciliación de vuelos cancelados y reembolsos

## Pregunta y respuesta corta

Respuesta al [pedido de conciliación](../pedidos/2026-12-10-conciliacion-reembolsos-vuelos.md).

**Explícito documental:** la observación describe cancelaciones, avisos y comparación del importe cancelado con el abono [S 45:01–47:31], especialmente [S 47:31]. Fuente: [nota de observación](../../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md).

**Inferido — hipótesis de control:** separar el derecho al reembolso, su importe esperado y su liquidación bancaria. La igualdad de importe es una comprobación necesaria para el caso simple observado, no una regla universal para toda cancelación.

## Plazos y responsable: distinguir ámbito y causa

| Situación | Hallazgo | Límite | Fuente y etiqueta |
| --- | --- | --- | --- |
| Vuelo cubierto por normativa estadounidense cancelado o significativamente modificado por la aerolínea | Puede corresponder devolución si no se acepta transporte alternativo o compensación sustitutiva | No equivale a cancelación voluntaria de cualquier tarifa; confirmar jurisdicción, causa y elección del viajero | [F1], [F3] — Explícito normativo; aplicación al caso Por confirmar |
| Reembolso sujeto a la definición de prompt refund del reglamento | Siete días hábiles para compra con crédito; veinte días calendario para otros medios enumerados por la norma, incluido débito | El inicio del cómputo remite a la solicitud conforme a la regla; no contar simplemente desde cualquier aviso de cancelación | [F2] — Explícito; cómputo concreto Por confirmar |
| Compra mediante agencia en línea | Identificar al merchant of record, la entidad del cargo; es clave para dirigir la reclamación | No se presume que toda devolución la emita la agencia o que su plazo operativo sea idéntico al de la aerolínea | [F1] — Explícito; responsable concreto Por confirmar |
| Cancelación voluntaria o tarifa con restricciones | No todo billete no reembolsable genera devolución por decisión del viajero | Revisar tarifa y condiciones; un crédito de viaje no es un abono bancario | [F1], [F3] — Explícito; resultado del caso Por confirmar |
| Tramitación mediante Expedia | Sus términos atribuyen la devolución a quien cobró y al medio de pago original; no dan visibilidad completa del trámite del proveedor | No se verificó un plazo operativo universal ni el retraso de reflejo en cada banco | [F4] — Explícito; plazo local Por confirmar |

**Explícito:** la FAQ de consumo [F1] y la definición reglamentaria [F2] no coinciden en la unidad del plazo no crediticio: la FAQ dice business days y el reglamento calendar days. Esta investigación cita la definición de [F2]; no elimina la discrepancia. **Inferido:** confirmar norma aplicable, evento inicial y orientación vigente antes de usar un plazo como alerta de incumplimiento.

## Dinero, crédito y estado de liquidación

| Resultado | Cómo tratarlo en el control propuesto | Etiqueta y respaldo |
| --- | --- | --- |
| Devolución monetaria emitida | Mantener pendiente hasta localizar la liquidación correspondiente | Inferido de la distinción entre reembolso y abono observado [S 47:31] |
| Crédito o voucher aceptado | Registrar en un control de créditos con sus condiciones; no marcarlo como dinero devuelto | Inferido de las alternativas expresas de [F3] |
| Reembolso parcial | Conciliar contra el importe reembolsable documentado, no contra todo el viaje por defecto | Inferido; condiciones y uso parcial señalados en [F1] |
| Reversión o cargo no liquidado | Investigar si corresponde liberación de autorización, devolución o ajuste | Por confirmar en el banco; no se verificó un formato universal |
| Abono en extracto | Buscar referencias, moneda, fechas y procedencia junto al importe | Inferido de [S 47:31] y concepto de merchant of record en [F1]; descriptor exacto Por confirmar |

No se documenta una descripción bancaria universal ni se inventan códigos o números de cuenta.

## Casos y señales propuestos

Todo este apartado es **Inferido — hipótesis para diseño**, basado en la conciliación observada [S 47:31] y en las condiciones de [F1–F4]. Los ejemplos son ficticios y no incluyen cifras.

| Caso ficticio | Riesgo | Señal o revisión propuesta |
| --- | --- | --- |
| Reserva Ejemplo Azul cancelada, sin respuesta del proveedor | Confundir cancelación con autorización de devolución | Estado pendiente de elegibilidad; revisar documento del proveedor |
| Reserva Ejemplo Verde, reembolso comunicado pero sin abono | Cerrar antes de liquidación | Mantener pendiente y revisar fecha y plazo aplicable |
| Reserva Ejemplo Ámbar, devolución repartida en abonos | Dar por perdido un remanente o duplicar el cierre | Conciliar el conjunto contra el esperado, con referencia documental |
| Reserva Ejemplo Gris, tramo utilizado y otro cancelado | Exigir devolución total indebidamente | Determinar parte reembolsable y motivo de diferencia |
| Reserva Ejemplo Violeta, voucher aceptado | Contabilizar crédito como devolución de efectivo | Separar estado crédito aceptado del estado abono recibido |
| Reserva Ejemplo Turquesa, referencia o moneda distintas | Asociar un abono al cargo equivocado | Revisar proveedor, fecha, referencia y tratamiento de moneda |
| Reserva Ejemplo Coral, cobro de agencia y aerolínea | Dirigir reclamación o conciliación a entidad incorrecta | Identificar quién cobró cada componente |
| Reserva Ejemplo Blanca, abono ya conciliado vuelve a aparecer | Doble uso de la misma evidencia | Evitar reasignar el abono sin revisión de la relación previa |

## Datos conceptuales del control

**Inferido — hipótesis:** referencia ficticia del caso, ticket/itinerario referenciado en el sistema autorizado, evento y causa de cancelación, medio original referenciado sin datos de cuenta, entidad cobradora, resolución elegida, importe esperado en su sistema restringido, referencias de abonos y evidencia del cierre. Fuente: [S 45:01–47:31] y [F1–F4]. El repositorio solo conserva esquema y ejemplos ficticios, no esos valores reales.

**Por confirmar:** tratamiento contable de diferencias, comisiones, impuestos, moneda, créditos, reembolsos parciales y ajustes. No se fijan tolerancias ni asientos contables por inferencia.

## Fuentes oficiales

Consultadas el 2026-12-10.

- [F1: información de reembolsos del Department of Transportation](https://www.transportation.gov/individuals/aviation-consumer-protection/refunds).
- [F2: 14 CFR 260.2, definiciones](https://www.ecfr.gov/current/title-14/chapter-II/subchapter-A/part-260/section-260.2).
- [F3: 14 CFR 260.6, devoluciones ante cancelación o cambio significativo](https://www.ecfr.gov/current/title-14/chapter-II/subchapter-A/part-260/section-260.6).
- [F4: términos Expedia, apartado Refund](https://www.expedia.com/legal/terms).

## Límites

No se determina elegibilidad jurídica de reservas reales ni se verifica el extracto de un banco. La jurisdicción, condiciones de tarifa, emisor del abono y plazo específico deben confirmarse antes de automatizar decisiones. La lectura automática de correo sigue siendo una fase separada y no se ejecutó.
