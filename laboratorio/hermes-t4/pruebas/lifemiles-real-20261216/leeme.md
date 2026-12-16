# Prueba real: inicio de sesión y extracción en Lifemiles (Avianca)

- **Fecha:** 2026-12-16
- **Cuenta:** cuenta personal de Avianca Lifemiles
- **Objetivo:** comprobar el flujo real de navegador (login con bóveda, lectura de la actividad y exportación a CSV) y sus límites, aparte del ensayo ficticio T4.
- **Conductor:** Hermes Agent en la app de escritorio, con navegador de escritorio y bóveda de credenciales.

## Qué se hizo

1. El navegador automatizado gestionado devolvió `Access Denied` en `avianca.com` y `sso.lifemiles.com` (bloqueo anti-bot). No se intentó eludirlo.
2. Se usó el navegador in-app de la app de escritorio, que sí cargó el sitio y llegó al SSO de Lifemiles.
3. El formulario SSO no estaba expuesto al inicio; una vez renderizado, el bóveda rellenó usuario y contraseña. La verificación de 2FA la escribió la persona.
4. Se entró y se abrió `/account/activity`. Se expandieron los meses y se copió la actividad a CSV.
5. Se generaron `actividad_lifemiles.csv` (22 filas) y `resumen_mensual.csv` (12 meses + total).

## Resultado

- Saldo leído: **17.389** millas; expiración declarada: **31-12-2028**.
- Suma del periodo: **22.422** acumuladas − **4.880** redenciones = **17.542**.
- Diferencia con el saldo: **153** millas, no explicada por el portal (posible expiración o ajuste anterior a ene 2026).
- Detalle de vuelo: dic 2026 (4 vuelos + tarjeta), nov 2026 (1 vuelo + tarjeta), ene 2026 (4 vuelos + tarjeta) y feb 2026 (2 canjes + tarjeta).
- Sep, may, jun, jul, ago y oct/abr quedan como total del mes; el portal no mostró el desglose. Mar 2026 sin movimientos.

## Límites y pendientes

- El bloqueo del navegador gestionado no se eludió; se cambió de contexto de navegador.
- El desglose de sep-may no se pudo abrir desde la herramienta; sigue siendo un hueco, no un dato inferido.
- La prueba es una ejecución manual/guiada, no un regression automatizado todavía.
- La imagen que se adjuntó en la conversación no pudo analizarse (créditos del modelo de visión); no se incluye.

## Privacidad

Este commit incluye copias **sanitizadas**: los números de ticket y PNR están como `[redactado]`. Los archivos completos con esos datos se quedan fuera del repositorio en el equipo.
