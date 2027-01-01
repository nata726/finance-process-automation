# Comprobador de puntos

**Estado:** demostración, sin validar · **Fecha:** 2026-12-16 · **Ticket:** IFCORE-619 · **Datos:** ficticios

Dice, vuelo por vuelo, si se registraron los puntos en LifeMiles o AAdvantage. Es un solo archivo, [comprobador.html](comprobador.html), que se abre con doble clic en cualquier computador. No se instala, no tiene conexión, no pide claves, no usa un modelo y no guarda nada al cerrarse.

## Usarlo

1. Pegar o abrir la lista de vuelos.
2. Entrar a la cuenta, copiar la actividad y pegarla. Una vez por cuenta.
3. Leer el resultado y descargarlo en CSV. Ese archivo sirve como lista de vuelos en la siguiente revisión.

## Demostración con credenciales de ejemplo

```bash
integraciones/puntos/demo.sh            # abre ventanas; la persona escribe los datos inventados
integraciones/puntos/demo.sh --grabar   # hace el video en puntos/salidas/demostracion.mp4
```

Los sitios son inventados y corren en el mismo equipo. El lector no admite otra dirección.

## Desde la terminal, con Hermes

```bash
integraciones/puntos/instalar.sh                  # lo deja en ~/hermes-lifemiles
~/hermes-lifemiles/puntos           # cuenta de práctica
~/hermes-lifemiles/puntos lifemiles # cuenta de la persona
```

| Orden | Qué hace |
|---|---|
| `/abrir` | Abre una ventana de Chrome en la cuenta. Entra la persona |
| `/explorar` | Describe la página sin mostrar datos |
| `/leer` | Lee los movimientos y los guarda en el equipo |
| `/puntos` | Lee, compara con los vuelos y dice cuáles faltan |
| `/cerrar` | Cierra la ventana |

Hermes recibe la orden, [agente.py](agente_millas.py) lee la ventana con Playwright y el comprobador compara. Las órdenes con `/` no pasan por el modelo. También se le puede hablar normal, pero el modelo solo elige la orden y nunca recibe el resultado: al contarlo cambiaba rutas, fechas y cantidades.

Comprobado el 2026-12-17 con la cuenta de práctica: las cinco órdenes funcionan en una terminal real y con Chrome. Hablándole normal, dio una respuesta útil en 6 de 10 frases. Con una cuenta real: sin probar. American no se lee.

## Cómo decide

| Resultado | Cuándo | Regla del [modelo](../../../docs/procesos/4-puntos-de-fidelidad/2-modelo.md) |
|---|---|---|
| Registrado | Coincide el tiquete, o la fecha y la ruta con una sola opción, y hay puntos | R-T6-21 |
| Todavía es pronto | No ha volado, o no aparece y sigue dentro de la espera | R-T6-22 |
| No registrado | Pasó la espera, se miraron todas las cuentas que tocan y el periodo está completo | R-T6-23 |
| No se puede saber | Falta una cuenta, un periodo o el detalle de un mes | R-T6-20, R-T6-13 |
| Revisar | Hay dudas: líneas repetidas, parecidas, sin puntos, o viajero distinto del titular | R-T6-99 |
| No aplica | Cancelado u hotel | R-T6-01, R-T6-03 |

En AAdvantage exige mirar la cuenta de la empresa y la del viajero. En LifeMiles, solo la del viajero, porque no consta una cuenta de la empresa. — Por confirmar

**Diferencia con `procesos/t6.py`:** allí la persona anota si el vuelo aparece; aquí se deduce de la actividad copiada. Las dos comparten las reglas del modelo, pero no el código.

## De dónde salen los vuelos

La comparación no sabe de dónde vienen los datos. Hoy acepta una tabla pegada, un CSV o una lista JSON con los mismos campos: `id`, `viajero`, `programa`, `fecha`, `ruta`, `tiquete`, `titular`, `estado` y `tipo`. Cambiar la hoja de cálculo por el ERP es cambiar quién entrega esa lista.

## Plazos que usa

Consultados el 2026-12-16 en las páginas públicas. La espera se puede cambiar en la pantalla.

| Programa | Espera | Para reclamar | Fuente |
|---|---|---|---|
| LifeMiles | 8 días. La ayuda dice más de 4 días para Avianca; las condiciones, 8 para varias aliadas | Hasta 1 año después | [Ayuda](https://ayuda.avianca.com/hc/es/articles/37369774843419--C%C3%B3mo-puedo-acumular-millas-al-volar-con-avianca-y-otros-aliados-a%C3%A9reos), [gestión de millas](https://www.avianca.com/es/lifemiles/acumula-millas/gestiona-tus-millas) |
| AAdvantage | 5 días. Una página dice 5 y otra, 3 | Menos de 12 meses | [Solicitud de millas](https://www.aa.com/web/loyalty/request-missing-miles), [formulario](https://www.aa.com/forms/request-flight-miles/) |

## Límites

- El formato de AAdvantage es supuesto: falta ver una actividad real.
- El texto copiado de LifeMiles no se ha probado todavía con una cuenta real.
- No sabe si la fecha de la actividad es la del vuelo o la del abono. Por eso, sin tiquete, una fecha cercana va a «Revisar».
- No sabe si la tarifa acumulaba puntos.
- Entrar, copiar y pegar lo hace una persona. [Qué permite cada sitio](../portales/ENLACES.md).

## Para pasarlo a un servidor

**Estado:** propuesta, sin construir (2026-12-17). Hoy el lector depende de una ventana de Chrome abierta en un Mac.

| Hoy | En un servidor |
|---|---|
| La persona entra en la ventana de este equipo | Entra por una ventana remota, la primera vez y cuando venza la sesión |
| La sesión vive en el perfil de Chrome | Se guarda cifrada y aparte. Playwright la exporta sin cifrar, así que el cifrado es nuestro |
| La ruta de Chrome y las órdenes son de macOS | Chromium de Playwright y un horario del sistema |
| Los errores quedan en un archivo | Además, un aviso por el canal acordado |

**Antes de construirlo:** comprobar si LifeMiles deja entrar desde el servidor, con el visto bueno del equipo técnico; tener el acuerdo escrito de American Airlines, que hace falta para extraer datos aunque no haya IA; y la autorización para guardar sesiones. Si el sitio bloquea, se detiene y avisa.
