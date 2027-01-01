---
tipo: guia
estado: borrador
fecha: 2026-12-31
vigencia: vigente
---

# 2. Conectar, paso a paso

**Estado:** borrador · **Fecha:** 2026-12-31 · **Seguida de verdad:** el 2026-12-31, con la compañía de prueba · [Volver a la portada](README.md)

**Antes de empezar:**

- el acceso al portal de desarrolladores del proveedor. Puede pedir un código que llega al celular de quien es dueño de la cuenta: conviene avisarle;
- un Mac con el laboratorio instalado (`make preparar`, desde `agente`);
- hacer todo en ese mismo equipo, porque `localhost` significa «este equipo».

## Parte 1. En el portal, una sola vez

1. Abrir <https://developer.intuit.com/dashboard> y entrar a la aplicación **Test app 2**.
2. En el menú de la izquierda, **Settings**; arriba, la pestaña **Redirect URIs**; debajo, **Development**.
3. Dejar la dirección que ya viene, la del Playground. Pulsar **Add URI** y pegar esta, sin espacios ni barra al final:

```
http://localhost:8790/quickbooks
```

4. Pulsar **Save**, recargar la página y comprobar que siguen las dos.
5. En **Keys and credentials**, sección de desarrollo, encender «Show credentials» y copiar Client ID y Client secret.
6. Copiar `integraciones/conectores/.env.example` como `integraciones/conectores/.env` y pegar los dos datos después del `=`:

```
QUICKBOOKS_DESARROLLO_CLIENT_ID=
QUICKBOOKS_DESARROLLO_CLIENT_SECRET=
```

El botón **Get production keys** no se usa aquí: es para las compañías reales.

## Parte 2. Autorizar la compañía

Desde la carpeta `agente`:

```bash
uv run python -m integraciones.conectores.quickbooks_api conectar
```

1. Se abre el navegador. Hay 15 minutos para terminar.
2. Elegir la **compañía de prueba**, que suele decir «Sandbox», y pulsar **Connect**.
3. La página dice: «Listo. Ya puedes cerrar esta hoja y volver a la terminal».
4. La terminal dice «Conectada:» y el nombre de la compañía.

Se hace una vez por compañía. No hay que repetirlo en cada consulta.

## Parte 3. Comprobar

```bash
uv run python -m integraciones.conectores.quickbooks_api probar
```

Si salió bien, muestra algo así. Los números son inventados:

```
Compañía de ejemplo
  Conectada. Cuentas: 5, de banco y tarjeta: 2
  Sin categoría, ya asentado: 2 (del 2026-01-01 al 2026-12-31)
    Uncategorized Expense: 2
    Uncategorized Income: 0
  Pendientes en la bandeja del banco: sin dato, la API no los entrega
```

La última línea **no es un error**: es un límite de la API. No muestra importes ni claves.

## Si algo falla

| Qué dice | Dónde | Qué hacer |
|---|---|---|
| «El valor del parámetro de consulta redirect_uri no es válido» | Navegador | La dirección no está registrada o no es idéntica. Repetir la parte 1, pasos 2 a 4. Pasó el 2026-12-31 y así se resolvió |
| «Falta llenar en integraciones/conectores/.env» | Terminal | Pegar los datos que nombra el mensaje |
| «QuickBooks no reconoce la aplicación» | Terminal | Los datos están incompletos o son de producción: corregirlos en `integraciones/conectores/.env` |
| «Ya hay otra conexión esperando en este equipo» | Terminal | Terminarla en el navegador o cerrarla con Control + C |
| «No se autorizó: no llegó una respuesta válida» | Terminal | Se canceló o pasaron los 15 minutos: repetir `conectar` |
| «Todavía no hay compañías conectadas» | Terminal | Hacer la parte 2 |
| «QuickBooks ya no acepta la clave guardada» | Terminal | Repetir `conectar` |
| «QuickBooks pidió esperar» | Terminal | Intentar en un minuto |
| «Sin dato:» debajo de una compañía | Terminal | Leer el motivo que sigue. No significa cero |

## Si una clave queda a la vista

Vale para un chat, un correo, una captura o un documento.

1. Borrar el mensaje o el archivo.
2. Generar otro Client secret en **Keys and credentials**. — Por confirmar en pantalla
3. Cambiarlo en `integraciones/conectores/.env`.
4. Correr `probar`. Si pide volver a conectar, repetir la parte 2.

Las claves nunca se envían por chat ni se copian en un documento.
