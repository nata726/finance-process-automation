---
tipo: sesion
estado: borrador
fecha: 2026-12-30
vigencia: vigente
---

# Sesión del 2026-12-30: suscripciones y conexión de QuickBooks

**Estado:** borrador · **Fecha:** 2026-12-30 · **Validación:** pendiente del Project Manager
**Participantes:** responsable del proyecto, Project Manager y Tecnología.

Fuente: la transcripción automática de la sesión, que se conserva fuera del repositorio. Las marcas `[mm:ss]` son suyas. Vale lo dicho en la transcripción; el resumen automático que la acompaña tiene imprecisiones.

## Lo esencial

1. **El Project Manager busca un cargo de Adobe que no sabe de qué cuenta es** [13:52]. Para eso pide los documentos. — Explícito
2. **Pide dos documentos por cuenta, la factura y el recibo,** de todo noviembre y todo diciembre [14:40–15:10, 22:04]. La responsable del proyecto quedó en tenerlos ese mismo día [22:10]. — Explícito
3. **Hacen falta los dos:** la factura trae el detalle; el recibo dice con qué tarjeta se pagó [17:49–18:05]. — Explícito
4. **Se creó una aplicación nueva de QuickBooks,** aparte de la que ya funciona [07:27–08:02]. — Explícito
5. **Falta el inventario de suscripciones.** El Project Manager envía el listado y después se reúnen los accesos [24:00]. — Explícito

## Adobe

| Tema | Qué se dijo | Etiqueta |
|---|---|---|
| Cuentas | Son diez [11:32]. Una no deja entrar: ya se pidió actualizar su contraseña [15:28–16:55] | Explícito |
| Segunda cuenta pendiente | Una más entra con el acceso de un tercero. No se mencionó en la sesión | Explícito (registro de credenciales) |
| Cantidad de documentos | Se habló de veinte [15:10]. Con dos documentos y dos meses serían cuarenta para las diez cuentas | Inferido |
| Dónde guardarlos | Se planteó una carpeta o el correo [18:05–19:33]. Después de la sesión el Project Manager compartió la carpeta | Explícito |
| Orden de las carpetas | «Por usuario y mes» [20:21]. La responsable del proyecto definió después proveedor, mes y cuenta | Explícito |
| Dueño de los archivos | La propiedad de lo que se guarda en Drive se traspasa después a la persona que define la empresa [19:53–20:21] | Explícito; cuándo y quién lo hace, Por confirmar |
| Para qué sirven después | Que el ERP o un agente los tome de ahí y los cruce con los pagos [18:27]. A Tecnología le sirve cualquier lugar, si es uno solo [18:43–18:59] | Explícito |

## Suscripciones

- La meta es verlas en el ERP, con su detalle por departamento, sin entrar a otro tablero [11:00, 12:10]. — Explícito
- Si aparece una suscripción nueva, el sistema avisa y pide la persona y los equipos asignados [11:32–11:55]. — Explícito
- El motivo: se pagaba una biblioteca de música que nadie usaba [12:32–12:58]. — Explícito
- La Gerencia considera importante saber qué cuentas hay por persona [10:23]. — Explícito (contado por la responsable del proyecto)
- Las de edición las conoce el área de edición; las de TI, la contraparte técnica [13:12–13:32]. — Explícito

**Cuidado propuesto:** el inventario registra quién responde por cada cuenta y dónde está guardada su clave. Nunca la clave. — Propuesto

## QuickBooks

- La aplicación es aparte para que una conexión no le invalide el acceso a la otra [01:18, 09:15–09:33]. — Explícito
- El Project Manager pasará el acceso a la responsable del proyecto [09:54]. — Explícito
- El permiso de la aplicación nueva es solo el de contabilidad [08:02]. — Explícito
- Tecnología recomienda capturar y guardar siempre la última clave de renovación; si se pierde, se genera otra [08:29–09:15]. — Explícito
- Se puede probar en el entorno de desarrollo sin afectar nada; en producción hay que mantener viva la conexión [08:41]. — Explícito
- Entre la API y el conector en beta, Tecnología prefiere la API [06:33]. — Explícito
- En la sesión se dijo que el token cambia con cada consulta [08:29–09:33]. La [documentación oficial](https://developer.intuit.com/app/developer/qbo/docs/develop/authentication-and-authorization/faq) precisa que el acceso dura una hora y que la clave de renovación cambia cada 24 horas. Se renueva al vencer y se guarda siempre la última. — Explícito
- La conexión **no resuelve sola** el reporte de los lunes: los movimientos pendientes del banco no se leen por la API (P-51). — Explícito
- Se vio el anuncio de un conector del proveedor, en beta [06:33]. Si llega a esos movimientos: Por confirmar.
- La decisión vigente es solo lectura. El permiso de contabilidad del proveedor no tiene versión de solo lectura: el límite lo pone el código ([conexión](../../procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/1-como-funciona.md)).

## Fuera de este proyecto

Los avisos de transacciones por mensajería, y si van en uno o dos grupos, los define Tecnología con la Gerencia [24:20–25:14].

## Pendientes

- [ ] Responsable del proyecto: la entrega de noviembre y diciembre, y avisar que faltan dos cuentas.
- [ ] Project Manager: el listado de suscripciones, el acceso de QuickBooks y la contraseña de la cuenta que falla.
- [ ] Project Manager: quién traspasa la propiedad de los archivos y cuándo (P-76).
- [ ] Gerente y contraparte técnica: el camino para los movimientos pendientes (P-51).
