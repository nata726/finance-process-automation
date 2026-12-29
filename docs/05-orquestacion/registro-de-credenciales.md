---
tipo: guia
estado: borrador
fecha: 2026-12-28
vigencia: vigente
---

# Registro de credenciales: cómo se hace y qué se hizo

Cómo se guarda la contraseña de una cuenta para que la automatización entre sola, y el registro de las diez cuentas probadas el 2026-12-28. Aquí no hay contraseñas, correos ni nombres de cuentas: van numeradas, y la equivalencia la tiene la responsable del proyecto fuera del repositorio.

Las opciones para el futuro (1Password, passkeys, gestor en la nube) están comparadas en [credenciales](../archivo/06-propuesta-final/credenciales.md).

## Quién hace qué

| Quién | Qué hace |
|---|---|
| La persona autorizada | Escribe la contraseña en el llavero, corre la cuenta y está presente en la ventana durante el ingreso |
| El llavero de macOS | Guarda la contraseña cifrada en el equipo |
| La automatización | Lee la contraseña al momento de entrar y la escribe solo si la página es del proveedor |
| El modelo de lenguaje | No participa: no recibe la contraseña ni ve la pantalla de ingreso |

```mermaid
sequenceDiagram
    participant Persona
    participant Llavero
    participant Automatizacion
    participant Proveedor
    Persona->>Llavero: Guarda la contraseña, una vez
    Persona->>Automatizacion: Corre la cuenta
    Automatizacion->>Llavero: Pide el acceso de esa cuenta
    Llavero-->>Automatizacion: Lo entrega en ese momento
    Automatizacion->>Proveedor: Comprueba el sitio y entra
    Proveedor-->>Persona: Si pide un código, lo escribe la persona
    Proveedor-->>Automatizacion: Facturas nuevas
    Automatizacion-->>Persona: Resumen sin importes
```

## Paso a paso

`<nombre>` es un apodo corto de la cuenta, en minúsculas. Cada cuenta tiene su propio ítem en el llavero, `finanzas-adobe-<nombre>`, y su propia ventana de navegador.

**1. Guardar.** El comando pide la contraseña y no la muestra. No se escribe a continuación de `-w`, porque quedaría en el historial de la terminal.

```bash
security add-generic-password -U -s finanzas-adobe-<nombre> -a "<correo de la cuenta>" -w
```

**2. Comprobar que quedó,** sin ver la contraseña:

```bash
security find-generic-password -s finanzas-adobe-<nombre>
```

**3. Probar la cuenta,** desde `laboratorio/finanzas`:

```bash
uv run python -m cuentas adobe:<nombre>
```

La primera vez, macOS pregunta si se permite leer el ítem.

**4. Corregir una contraseña:** repetir el paso 1. `-U` reemplaza la anterior.

**5. Retirar una cuenta:**

```bash
security delete-generic-password -s finanzas-adobe-<nombre>
```

## Qué puede responder

| Estado | Qué pasó | Qué hacer |
|---|---|---|
| `completado` | Entró y registró las facturas | Nada |
| `sin_acceso` | No hay ítem con ese nombre en el llavero | Revisar el nombre o guardar la contraseña |
| `clave_rechazada` | El sitio no aceptó la contraseña | Pedir la correcta y repetir el paso 1. No se reintenta sola, para no bloquear la cuenta |
| `falta_codigo` | El sitio pidió un código y no llegó a tiempo | Volver a correr y escribirlo en la ventana |
| `captcha` | El sitio pidió una comprobación humana | La resuelve la persona. La automatización se detiene y no insiste |
| `otro_sitio` | El ingreso llevó a una página que no es del proveedor | No se escribió la contraseña. La cuenta entra con un tercero: ver «Lo aprendido» |

## Qué se hizo el 2026-12-28

La responsable del proyecto registró y probó las cuentas de un proveedor, una por una y desde la terminal. La lista que entregó el Project Manager tenía quince filas; quitando las repetidas y una sin usuario, quedaron **diez cuentas distintas**. — Explícito

| Cuenta | Registrada | Resultado |
|---|---|---|
| 1 | No aplica | Entra con la cuenta de un tercero y pide el segundo factor en el teléfono de su dueño |
| 2 | Pendiente | La contraseña disponible no es la correcta; se pidió al Project Manager |
| 3 | Sí | Entra y descarga las facturas. Fue la primera en completar el recorrido |
| 4 | Sí | Entra y descarga las facturas |
| 5 | Sí | Entra y descarga las facturas |
| 6 | Sí | Entra y descarga las facturas |
| 7 | Pendiente | La contraseña disponible no es la correcta; se pidió al Project Manager |
| 8 | Sí | Entra y descarga las facturas. Es la de administración del equipo |
| 9 | Sí | Entra y descarga las facturas |
| 10 | Sí | Entra y descarga las facturas |

**Siete de diez ya funcionan.** Faltan dos contraseñas y que la cuenta 1 tenga una propia. No se registró en cuáles pidió código el sitio; se anotará en la próxima corrida. — Por confirmar

## Lo aprendido

- **Hace falta contraseña propia del proveedor.** Una cuenta que entra con un tercero depende del teléfono de su dueño y no se puede automatizar. Se recomienda que todas las cuentas de la empresa usen contraseña propia. — Inferido
- **Una contraseña por ítem y un ítem por cuenta** permite corregir o retirar una sin tocar las demás. — Explícito
- **La revisión del código dejó tres mejoras,** hechas ese mismo día y con pruebas: la contraseña solo se escribe en el sitio del proveedor, un fallo no la muestra en pantalla y el ingreso no se repite solo. — Explícito

## Lista para una cuenta nueva

- [ ] La Gerencia autorizó usar esa cuenta y quedó registrado.
- [ ] Se sabe quién es su dueño y a qué correo llega el código.
- [ ] Tiene contraseña propia del proveedor, no entra con un tercero.
- [ ] La contraseña llegó por un medio seguro: ni chat, ni correo, ni hoja de cálculo.
- [ ] Se guardó en el llavero y se comprobó el ítem (pasos 1 y 2).
- [ ] Se corrió una vez con la persona presente (paso 3).
- [ ] El resultado quedó anotado, sin correos ni importes.

## Qué sigue

| Qué | De quién depende |
|---|---|
| Las dos contraseñas correctas y una propia para la cuenta 1 | Project Manager |
| Registro formal de la autorización; hoy consta como declarada por la responsable del proyecto ([P-32](../01-contexto/preguntas-abiertas.md)) | Gerencia |
| Un gestor de secretos, para que funcione en un servidor: el llavero solo sirve en un equipo ([P-30](../01-contexto/preguntas-abiertas.md)) | Tecnología |
| Pasar a un gestor las contraseñas que hoy circulan en una hoja de cálculo | Project Manager y Tecnología |
| Cambiar la clave del servicio y usar una distinta para cada lado | Responsable del proyecto |
