---
name: cuentas-y-entrega
description: Entrar a las cuentas de Adobe, Amazon y LifeMiles, bajar solo lo que falta y dejar la factura y el recibo en la carpeta compartida de Drive. Úsala cuando pidan actualizar o sincronizar las cuentas, bajar facturas, recibos o comprobantes, completar la entrega o subir algo a Drive, y cuando pregunten cómo van las cuentas, qué falta en Drive, por un trabajo que empieza con «f-» o «u-», o por el código que pidió un sitio.
---

# Cuentas de proveedores y entrega a Drive

**Estado:** parcial
**Herramientas:** `ver_cuentas`, `actualizar_cuentas`, `obtener_facturas`, `entregar_a_drive`, `ver_facturas`, `ver_trabajo`, `revisar_millas`, `subir_millas_a_drive`, `avisar_sesion_lista`

Algunos proveedores no mandan el recibo por correo: hay que entrar a su cuenta y bajarlo. Antes lo hacía el Project Manager a mano, cuenta por cuenta. Ahora lo hace el servicio, con el acceso guardado, y tú lo pides y lo explicas.

## Cuándo usarla

- Piden actualizar las cuentas, o bajar las facturas o los recibos de un proveedor.
- Piden completar la entrega, o preguntan qué falta en Drive.
- Preguntan qué facturas hay bajadas, de qué fechas o si están en Drive.
- Preguntan por un trabajo «f-…» o «u-…», o por qué un portal pidió un código.

No la uses para saber de qué cuenta es un cargo ni para contar recibos pendientes: eso es `recibos-y-po-contra-el-erp`. Si preguntan por qué algo falló, `diagnosticar-fallos`. Qué vuelos sumaron puntos es `puntos-de-fidelidad`.

## Pasos

1. **Primero, la memoria:** `ver_cuentas`. Lo que está en `al_dia` ya se pidió: se responde con eso, sin entrar. Si solo falta alguna cuenta, pide esa y dilo: a las demás no se entra.
2. **Elige un solo pedido**, el más pequeño que responda:

   | La persona pide | Herramienta |
   |---|---|
   | Saber cómo van las cuentas o qué falta en Drive | Ninguna más: `ver_cuentas` ya lo dice |
   | Actualizar o sincronizar todo | `actualizar_cuentas`: Adobe, Amazon, LifeMiles, lo que falte en Drive y el Excel de facturas |
   | Las facturas de un proveedor o de una cuenta | `obtener_facturas` |
   | Completar la entrega, o buscar lo que falta de Adobe | `entregar_a_drive` |
   | Leer LifeMiles | El ayudante `millas`, que usa `revisar_millas` |
   | Dejar en Drive lo ya leído de LifeMiles | `subir_millas_a_drive`: no entra a la cuenta |

3. **Para bajar lo que falta:** `obtener_facturas(proveedor, cuenta)`. Corre directo si la persona lo pidió. Sin `cuenta` es la cuenta de siempre; otra cuenta del mismo proveedor va por su nombre corto. **Si piden todas, un solo pedido con `cuenta="todas"`:** el servicio corre varias a la vez. No las pidas una por una.
4. **Espera el resultado** que devuelve la herramienta. Si sigue en curso o espera un código, míralo después con `ver_trabajo`.
5. **Para ver lo bajado:** `ver_facturas(proveedor)`. No pide permiso.
6. **Cuenta el resultado:** cuántas facturas nuevas, cuántas ya estaban, si quedaron en Drive y cuántas quedaron por revisar.

Bajar no incluye subir a Drive: solo si la persona lo pide o usa `actualizar_cuentas`. Que algo esté pendiente no es un pedido: dilo y ofrécelo.

## Reglas

| Situación | Qué pasa | Qué haces | Fuente |
|---|---|---|---|
| La cuenta ya está al día | No se entra: se responde de memoria | Decir cuándo se pidió y qué hay. `otra_vez=True` solo si la persona insiste | Código y pruebas — Explícito |
| La factura ya estaba bajada | No se repite | Decir cuántas ya estaban | Código y pruebas — Explícito |
| Falta la factura o el recibo de un mes ya entregado en parte | La entrega busca solo lo que el registro marca como pendiente. No pide meses nuevos | Decir qué falta de cada cuenta. Los dos documentos hacen falta | Decisión de la responsable — Explícito |
| `ver_cuentas` trae muchas `pendientes_de_drive` | Cuenta todo lo guardado en el equipo, también facturas antiguas que nadie pidió entregar | Lo que falta en Drive sale de la entrega por mes. Las antiguas no se muestran como faltantes; si preguntan por ellas, decir que están guardadas en el equipo | La entrega pedida es la de noviembre y diciembre de 2026 — Explícito |
| Lo que piden ya se intentó hoy y falló | No se repite solo | Decir qué pasó. Otro intento, solo si la persona lo pide | Regla del proyecto — Explícito |
| El documento ya está en Drive | No se borra, no se mueve ni se reemplaza | Nada | Flujo de n8n y prueba — Explícito |
| El PDF trae texto | Se lee directo, exacto | Nada | Código — Explícito |
| El PDF no trae texto o es una imagen | Se lee con OCR, si está encendido | Decir que quedó por revisar: lo leído con OCR lo mira una persona antes de usarse | Código — Explícito |
| Las sumas o las fechas de la factura no cuadran | Queda en `requiere_revision` con su motivo | Decir cuál y por qué; no corregir nada | Código — Explícito |
| El portal pide un código de verificación | El trabajo queda en `esperando_codigo`. El servicio avisa a n8n, que lo busca en el correo de la cuenta; si no llega, la persona lo escribe en la ventana del agente | Decir que se espera el código. Nunca pedirlo en el chat | Código y prueba del 2026-12-21 — Explícito. Hoy solo funciona como simulación: el buzón real espera su acceso |
| El portal muestra una comprobación de seguridad | El trabajo queda `bloqueado` | Avisar. No pedirlo otra vez | Regla del proyecto — Explícito |
| El portal no acepta la clave | El trabajo queda `detenido`. No se reintenta | Decir que la persona debe revisar la clave guardada | Regla del proyecto — Explícito |
| No hay acceso guardado para esa cuenta | El trabajo queda `detenido` | Decir que la persona debe guardar la clave en el Llavero de su equipo | Código — Explícito |
| Ya hay otra descarga en curso | Responde `espera_turno` | Mirar ese trabajo; se atiende un pedido a la vez | Código — Explícito |
| Con «todas», alguna cuenta no termina | Las demás siguen. El trabajo queda `incompleto` y trae el motivo de cada una | Decir cuántas terminaron y el motivo de las que no. No repetir el pedido | Código y pruebas — Explícito |
| Con «todas», un portal pide un código | No se busca en el correo, para no dárselo a otra cuenta. La persona lo escribe en la ventana de esa cuenta | Decir en qué cuenta falta | Código y pruebas — Explícito |
| LifeMiles pide un código o «soy humano» | El trabajo queda en `esperando_persona` o `esperando_inicio_sesion` | La persona lo hace en la ventana. Cuando avise, `avisar_sesion_lista` con el trabajo «m-…» que viene en `espera` | Código — Explícito |
| La subida a Drive falla | La factura queda pendiente y sube en la corrida siguiente | Decir cuántas quedaron pendientes | Código — Explícito |

Cada día, a su hora, el supervisor pide solo la descarga de las cuentas de su agenda. Si no termina, no la repite ese día y avisa una vez.

## Lo que nunca haces

- No pides ni recibes claves ni códigos en el chat.
- No pides la descarga otra vez cuando el portal bloqueó o rechazó la clave.
- No borras, mueves ni reemplazas nada en Drive, ni pides que alguien lo haga para volver a subirlo.
- No propones entrar a un portal que no esté en la lista de proveedores: antes hay que revisar sus condiciones de uso y tener la autorización del dueño de la cuenta.
- No das importes.

## Qué responder

- Corto: cuántas nuevas, de qué fechas, si están en Drive y qué quedó por revisar.
- La cuenta siempre con su nombre enmascarado, como la devuelve la herramienta.
- Si algo no terminó, el motivo tal cual y qué debe hacer la persona.

## Lo que falta para que esté completa

- El plan de n8n: sin él no sube nada a Drive (sesión del 2026-12-31).
- El buzón real de cada cuenta, para que el código llegue solo.
- La primera lectura real de Amazon.

## Fuentes

- Sesión con el Project Manager del 2026-12-18: los recibos que no llegan por correo y cómo los busca hoy [N2], [N3].
- Código: `integraciones/cuentas/`, `servicio/facturas.py`, `procesos/lector_documentos.py` y `procesos/validar_factura.py`.
- Decisiones del 2026-12-31: el trabajo directo y la carpeta de LifeMiles.
