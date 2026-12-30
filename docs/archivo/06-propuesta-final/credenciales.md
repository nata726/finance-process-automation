---
estado: borrador
fecha: 2026-12-18
vigencia: respaldo
---

# Credenciales: cómo se guardan hoy y qué opciones hay

**Estado:** borrador · **Fecha:** 2026-12-18 · **Ticket:** IFCORE-619 · **Decide:** Fabián (P-32)

En la reunión del 2026-12-18 se habló de las credenciales sin cerrar una solución. — Explícito (resumen de la reunión, 2026-12-18)
- Fabián propuso revisar las passkeys y el almacenamiento seguro en el dispositivo, como Keychain (Llavero) o Keystore.
- Daniel preguntó por 1Password.

Este documento explica lo que funciona hoy, compara las opciones y deja una recomendación para decidir. No contiene ninguna clave: solo nombres de ítems y comandos.

## Lo que funciona hoy: el Llavero del Mac

El agente de login de millas toma el acceso de LifeMiles del Llavero (Keychain) del Mac. — Explícito ([`puntos/agente.py`](../../../laboratorio/finanzas/puntos/agente.py), función `acceso_guardado`)

**El nombre exacto:** es un elemento **«Contraseña genérica» (Generic Password) del Llavero de macOS (macOS Keychain)**. — Explícito
- Apple lo llama `kSecClassGenericPassword` ([documentación de Apple](https://developer.apple.com/documentation/security/ksecclassgenericpassword)).
- Desde la terminal se administra con la herramienta `security` del sistema (`man security`). `security add-generic-password` lo agrega al llavero predeterminado del usuario.
- El elemento se llama `finanzas-lifemiles`, y su cuenta es el usuario de LifeMiles.
- No es una passkey de LifeMiles ni un gestor como `pass` o 1Password: es una contraseña genérica guardada en el Llavero.

| Paso | Comando en la terminal | Qué se ve |
|---|---|---|
| **Guardar.** Lo hace la persona dueña de la cuenta, una vez | `security add-generic-password -U -s finanzas-lifemiles -a <usuario> -w` | La clave se pide sin mostrarse en pantalla |
| **Comprobar que existe,** sin ver la clave | `security find-generic-password -s finanzas-lifemiles` | Solo los datos del ítem: nombre, cuenta y fechas |
| **Usar.** Lo hace el agente, solo al entrar | `acceso_guardado()` lee el ítem en ese momento | Nada: no se imprime |
| **Borrar** | `security delete-generic-password -s finanzas-lifemiles` | El ítem desaparece |

**Lo que garantiza:** — Explícito
- La clave está cifrada en el Llavero y ligada al usuario del Mac.
- La primera vez que un programa la lee, macOS pide permiso («Permitir siempre»).
- La clave no pasa por el modelo de lenguaje, por n8n, por Git ni por los registros. El agente escribe el acceso directamente en la página.
- Si el sitio pide un código, lo escribe la persona. Nunca se eluden códigos, captchas ni bloqueos.

La clave del modelo se guarda igual, con el ítem `finanzas-modelo`. La clave con la que n8n llama al servicio está en `servicio/.env`, que no se versiona. — Explícito

**Su límite:** vive en un Mac. Si el equipo está apagado o es de otra persona, no hay acceso. — Explícito

## Las opciones

| Opción | Qué es y dónde vive | Desde la terminal | ¿Sirve para un agente sin persona? | ¿Sirve en un servidor? | Estado |
|---|---|---|---|---|---|
| **Llavero de macOS** | Almacén cifrado del sistema, por usuario del Mac | `security` (viene con macOS) | Sí, después de «Permitir siempre» | No: es del Mac | **En uso.** Explícito |
| **Keystore** | El equivalente en Android, para aplicaciones del teléfono | No aplica en el Mac | No aplica | No | No aplica a este equipo. Explícito |
| **1Password** | Gestor de contraseñas con bóvedas compartidas y auditoría | `op read "op://bóveda/ítem/campo"` ([referencia](https://www.1password.dev/cli/reference/commands/read)) | Sí, con una cuenta de servicio limitada a una bóveda | Sí: las cuentas de servicio son la vía recomendada para servidores ([1Password CLI](https://www.1password.dev/cli/get-started)) | Por confirmar si Inflight lo tiene y con qué plan. La CLI no está instalada |
| **Passkeys** | Una llave que queda en el dispositivo; el sitio guarda solo la parte pública. No hay clave que robar | No se leen: se usan con la presencia de la persona (Touch ID o el teléfono) | No, y está bien así: exigen a la persona, como el código | No | Por confirmar si LifeMiles las ofrece. No se encontró documentación oficial ([centro de ayuda de Avianca](https://ayuda.avianca.com/hc/en-us/articles/37369100446619-What-is-two-step-authentication-and-how-does-it-work)) |

## Recomendación

1. **Hoy, en el equipo:** el Llavero, como está. Cumple lo que pidió Fabián de guardar en el dispositivo, y se puede mostrar desde la terminal. — Propuesto
2. **En el servidor de Tecnología:**
   - el gestor de secretos que ya use Tecnología;
   - si Inflight tiene 1Password: una bóveda «Finanzas-automatización» y una cuenta de servicio de solo lectura para esa bóveda, con vencimiento.

   El servicio leería con `op read` al momento de entrar, igual que hoy con el Llavero. — Propuesto, decide Fabián (P-32)
   - Si el servidor es AWS: AWS Secrets Manager, un secreto por cuenta, legible solo por el rol del agente. AgentCore Identity no tiene un tipo para usuario y clave de un sitio web. Ver [agentcore.md](agentcore.md#4-dónde-van-las-claves). — Propuesto
3. **Passkeys:** si un sitio las ofrece, son la opción más segura. La entrada queda a cargo de la persona, como el código de verificación hoy, y el agente sigue desde la sesión abierta. — Propuesto
4. **En cualquier caso:**
   - una credencial por cuenta y por persona dueña;
   - nunca en archivos del repositorio, en notas ni en mensajes;
   - quién la guarda queda registrado en la bitácora;
   - se borra cuando termina la prueba.

   — Explícito (reglas del proyecto)

## El código de verificación

Algunos portales piden, además de la clave, un código que envían al correo de la cuenta. — Explícito (sesión del 2026-12-18; prueba del 2026-12-21)

- **Primera capa: la sesión guardada.** El agente usa siempre la misma ventana, con su perfil. El portal la reconoce y casi nunca pide el código. — Explícito ([`cuentas/correr.py`](../../../laboratorio/finanzas/cuentas/correr.py))
- **Segunda capa: n8n trae el código.** Cuando el portal lo pide, el trabajo queda en `esperando_codigo` y el servicio avisa a n8n. El flujo «Finanzas · Códigos de verificación» busca el correo llegado después del pedido, saca los seis dígitos y los entrega al servicio. — Explícito ([`servicio/facturas.py`](../../../laboratorio/finanzas/servicio/facturas.py))
- **Respaldo:** si el correo no llega, una persona escribe el código en la ventana del agente. — Explícito
- **El código no se guarda:** vive en memoria hasta que se usa, una sola vez. No va al modelo ni a los registros del servicio. Queda en el correo y en el historial de esa ejecución de n8n. — Explícito
- **Estado:** probado como simulación el 2026-12-21, con un portal de práctica y el buzón de prueba que ya estaba conectado en n8n. — Explícito
- **Para una cuenta real** falta el acceso al buzón de esa cuenta y la autorización de su dueño y del Gerente (P-03, P-11). El cambio es de configuración: el remitente esperado y la credencial del buzón. — Por confirmar

## Para decidir

| Pregunta | Quién |
|---|---|
| ¿Qué gestor de secretos usa Tecnología en sus servidores? ¿Inflight tiene 1Password? | Fabián |
| ¿Qué cuentas de la empresa entran y quién es su dueño? | Daniel y Miki |
| ¿LifeMiles ofrece passkeys para estas cuentas? | Se revisa en la cuenta, con la persona dueña |
