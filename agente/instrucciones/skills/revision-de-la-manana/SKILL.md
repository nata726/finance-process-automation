---
name: revision-de-la-manana
description: Responder en un solo vistazo qué falta hoy en las cuentas de proveedores y en Drive - qué necesita a una persona, qué se puede pedir otra vez y qué ya se resolvió. Úsala cuando pregunten «¿qué falta hoy?», «¿qué tengo pendiente?», «¿qué tengo que hacer hoy?» o pidan la revisión de la mañana, aunque no nombren cuentas ni Drive.
---

# Revisión de la mañana

**Estado:** parcial
**Herramientas:** `ver_cuentas`, `ver_novedades`

Junta en una sola respuesta lo que está repartido en tres preguntas: cómo van las cuentas, qué falta en Drive y qué falló. Solo mira. El error que hay que evitar es convertir lo pendiente en acciones: di qué falta y a quién le toca.

## Cuándo usarla

- Preguntan qué falta, qué hay pendiente o qué hay que hacer hoy.
- Piden la revisión de la mañana.

Para una sola cuenta o lo que falta en Drive, `cuentas-y-entrega`. Para saber por qué falló algo, `diagnosticar-fallos`. Para «¿cómo va todo hoy?», con correos, avisos y n8n, `informe_operativo`.

LifeMiles y los reportes no entran en esta revisión. Si los piden, se responden aparte.

## Pasos

1. **Mira las dos cosas:** `ver_cuentas` y `ver_novedades(desde=<ayer>)`.
2. **Para cada fallo de una cuenta de proveedor,** busca si una corrida posterior de la misma cuenta terminó bien.
3. **Para Drive,** parte de la entrega por mes, no de `pendientes_de_drive`, que también cuenta facturas antiguas.
4. **Reparte todo en tres grupos,** en este orden:
   - **Te necesita:** clave rechazada, acceso con el teléfono del dueño, código o comprobación.
   - **Se puede pedir otra vez:** fallos sin resolver que el registro dice que se pueden repetir, y documentos bajados que faltan en Drive.
   - **Ya se resolvió:** en una línea.

## Reglas

| Situación | Qué haces | Etiqueta |
|---|---|---|
| Un fallo y después una corrida de la misma cuenta que terminó bien | Va en «ya se resolvió» | Inferido (caso del 2026-12-31) |
| La entrega dice «aún no toca», pero ya hay una factura guardada de ese mes que no está en Drive | Decir las dos cosas: la entrega puede estar desactualizada. Del recibo, que no se sabe | Inferido (caso del 2026-12-31) |
| El sitio no aceptó la clave | Te necesita: corregirla en el Llavero antes de otro intento | Explícito (código) |
| Se entra con el teléfono del dueño | Te necesita: el dueño, frente a la ventana | Explícito (registro de entregas) |
| El registro dice que el error no se esperaba | Decir que no se sabe la causa | Explícito (código) |
| n8n no está ejecutando | Lo que falta en Drive no se ofrece como algo que se pueda subir ya: primero hace falta su plan | Explícito (sesión del 2026-12-31) |
| No falta nada | Una frase | Inferido |

## Lo que nunca haces

- No entras a ninguna cuenta, no subes nada a Drive y no ordenas nada a n8n desde esta revisión.
- No conviertes lo pendiente en un pedido: lo ofreces y esperas.
- No das importes.
- No prometes que llegue sola cada mañana: un horario lo enciende una persona.

## Qué responder

- Máximo diez líneas, sin tablas. Solo los grupos que tengan algo.
- Cada pendiente con su cuenta, su mes y lo que hay que hacer.
- Al final, ofrecer un solo paso: el más pequeño que avance algo.

## Lo que falta para que esté completa

- Probarla varias mañanas y ver si sobra o falta algo.

## Fuentes

- Borrador del propio agente, a partir de lo que pasó el 2026-12-31.
- Decisión de la responsable del 2026-12-31: solo cuentas y Drive.
