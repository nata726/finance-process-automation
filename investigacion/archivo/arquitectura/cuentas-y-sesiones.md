---
tipo: nota
estado: propuesta
actualizado: 2026-12-10
proyecto: Inflight
vigencia: respaldo
---

# Cuentas y sesiones

## Resumen

La unidad de acceso es organización + plataforma + cuenta + versión de permisos. Los administradores de las cuentas aún deben identificarse. Daniel y Fabián son contactos del proceso y de tecnología; eso no los convierte en administradores de todos los proveedores.

## Correo y login son permisos distintos

El correo asociado puede ser el identificador de login, un enlace de SSO, recuperación o destinatario de un reto. Esa relación no concede lectura del buzón. [Leer mensajes y adjuntos](../plataformas/correo-gmail.md) es una fase posterior con autorización propia.

## Diseño del acceso real


```mermaid
flowchart TD
    cuenta["Cuenta, organización y permiso"] --> alta["Primer ingreso supervisado"]
    email["Correo de acceso o recuperación"] --> alta
    alta --> guardar["Sesión cifrada y aislada"]
    guardar --> verificar{"¿Identidad y sesión válidas?"}
    verificar -->|"Sí"| lectura["Consulta y descarga permitidas"]
    verificar -->|"No"| reto{"¿MFA o bloqueo?"}
    reto -->|"Sí"| pendiente["needs_input: guardar avance y liberar trabajador"]
    reto -->|"No"| renovar["Una renovación oficial, si está permitida"]
    renovar --> comprobar{"¿Identidad revalidada?"}
    comprobar -->|"Sí"| lectura
    comprobar -->|"No"| pendiente
    pendiente --> humano["Responsable MFA o suplente"]
    humano --> alta
    email -.-> separado["Leer el buzón exige OAuth y alcance independiente"]
```

El estado reutilizable depende del sitio y de su SSO. Se protegerá mediante un gestor de secretos aprobado; las notas guardarán referencias y responsables, no valores secretos. El login real y su renovación no están validados por las sesiones ficticias.

## Límites propuestos

30 segundos por navegación, 120 segundos por cuenta y hasta dos reintentos de red para lecturas. Son presupuestos iniciales a calibrar, no garantías del proveedor. No repetir contraseñas a ciegas. La capacidad multicuenta y su cola independiente quedan por implementar.

Completar [Ficha de cuenta](../../plantillas/ficha-de-cuenta.md) y consultar [autenticación de Playwright](https://playwright.dev/python/docs/auth).
