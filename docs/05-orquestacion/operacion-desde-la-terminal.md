---
tipo: guia
estado: borrador
fecha: 2026-12-28
vigencia: vigente
---

# Operación desde la terminal

Cómo encender, comprobar, correr y apagar lo que existe, en orden y sin sorpresas. Acompaña al [modelo de orquestación](README.md). Usa solo comandos que ya existen; donde falta uno, se dice.

**Regla de oro.** Hay tres niveles, de menor a mayor alcance. Se sube de nivel solo cuando el anterior quedó bien. **Todo lo que entra a una cuenta real lo corre una persona autorizada**, presente en la ventana.

| Nivel | Qué toca | Estado al 2026-12-28 |
|---|---|---|
| A · Práctica local | Nada externo: datos inventados, portal inventado, sin modelo de lenguaje | Probado |
| B · Asistente y chat en práctica | Servicio de práctica, asistente y chat en el equipo; el asistente usa el modelo de lenguaje | Encendido y comprobado |
| C · Cuentas reales | El portal del proveedor, con la credencial del llavero | Probado por la responsable, cuenta por cuenta |

**Las pruebas de uso se hacen con las páginas y cuentas reales,** en el [nivel C](#nivel-c--cuentas-reales). Lo decidió la responsable del proyecto el 2026-12-31. Los niveles A y B, con datos inventados, quedan solo para revisar el código. — Explícito

**Todo se corre desde `agente/`,** la carpeta del agente. `make`, sin nada más, muestra la lista de órdenes. En los ejemplos, `AGENTE` es esa carpeta y `CHAT` es la del repositorio del chat.

## 0. Antes de empezar

1. **La terminal, limpia.** Una variable real olvidada reemplaza en silencio a la de práctica. Este comando debe salir vacío:

   ```bash
   env | grep -E '^(N8N_|GMAIL_|FACTURAS_|SUPERVISOR_|CATEGORIAS_|REPORTES_|AGENTE_MODELO)' | cut -d= -f1
   ```

2. **Los puertos, libres.** Ver la [tabla de puertos](#puertos).
3. **Requisitos:** `uv`, los navegadores de Playwright y la clave del modelo guardada en el llavero.

## Nivel A · Práctica local

Sin modelo, sin red externa y sin cuentas. Es la primera comprobación de cualquier cambio.

```bash
cd "$AGENTE"
./finanzas.sh catalogo        # qué existe y qué falta, por proceso
./finanzas.sh demo directo    # crea un caso inventado, corre dos vueltas y deja el informe
```

La demostración termina con un informe (pendientes, terminados y comprobaciones de la copia) y dice en qué carpeta dejó los archivos.

**Pruebas automáticas**, como las corre la integración continua:

```bash
cd "$AGENTE"
make pruebas
```

Corre tres grupos: el servicio, el agente y el ciclo anterior. Resultado del 2026-12-31: pasan 906, 211 y 81. Las que necesitan un navegador se saltan. — Probado

## Nivel B · Asistente y chat en práctica

Desde el 2026-12-30 basta con dos órdenes. La primera se corre una sola vez:

```bash
cd "$AGENTE"
make configurar-practica MODELO=<proveedor:modelo>
make practica
```

- **`configurar-practica`** crea la configuración local con una clave nueva, que no se muestra, y no toca la que ya exista. Deja vacíos los correos, las órdenes a n8n, el túnel y los horarios.
- **`practica`** enciende el servicio, el asistente y el chat, y comprueba que respondan. Si no encuentra el chat, lo dice y se detiene: su carpeta se indica con `CHAT=/ruta/al/chat`. Todo se lee y se escribe en `salidas/`, no en las carpetas de trabajo. En práctica, el servicio rechaza la descarga de una cuenta real.

**Pedir el reporte.** Abrir `http://localhost:3000` y escribir «prepara el reporte de recibos». Con `127.0.0.1` la página abre, pero no responde.

**O desde la terminal, sin el chat:** `make conversar PRACTICA=1`. Sin `PRACTICA=1`, la orden va al agente de las cuentas reales.

**Probar otros cortes.** Después de cada orden, pedir el reporte otra vez:

```bash
make datos-practica CORTE=1        # el primero
make datos-practica CORTE=2        # más nuevo: cambia el recuento
make datos-practica CORTE=3        # casos raros: pagos, reembolsos, sin titular, por revisar
make datos-practica CORTE=danado   # incompleto: el reporte se detiene
make comparar                      # compara el corte 3 con un reporte inventado del Project Manager
```

**Ver el informe del supervisor.** Solo lee; no actúa:

```bash
cd "$AGENTE"
make informe
```

— Probado el 2026-12-28.

- Si el servicio de práctica está apagado, lo dice y no sigue.

## El ciclo del supervisor no es práctica

```bash
uv run python supervisor.py ciclo --env configuracion/practica/.env.prueba   # NO correr sin leer esto
```

Con un archivo de variables que traiga agenda, buzón u órdenes, un ciclo puede **pedir facturas a una cuenta real, leer el buzón y mandar correos**. El archivo solo carga variables. Para ver qué haría sin hacerlo está `make ciclo`, que solo consulta.

Si hiciera falta correrlo sin esos efectos, las variables de riesgo se dejan vacías delante de la orden, porque lo que está en la terminal gana sobre el archivo, incluso vacío:

```bash
FACTURAS_AGENDA= REPORTES_AGENDA= N8N_ORDENES_URL= GMAIL_ETIQUETA= SUPERVISOR_TUNEL_URL= CATEGORIAS_LUNES_HORA= \
  uv run python supervisor.py ciclo --env configuracion/practica/.env.prueba
```

— Deducido del código (`nucleo/supervisor.py`); **sin ejecutar**. Aun así, el ciclo consulta al asistente y escribe en la base de supervisión. El ciclo completo lo corre una persona que sabe qué va a pasar.

## Nivel C · Cuentas reales

Solo una persona autorizada, y con la autorización de la Gerencia registrada.

**1. Guardar la credencial en el llavero**, una vez por cuenta. La contraseña se escribe en el momento y no se ve:

```bash
security add-generic-password -U -s finanzas-adobe-<nombre> -a "<correo de la cuenta>" -w
```

**2. Descargar las facturas de esa cuenta:**

```bash
cd "$AGENTE"
uv run python principal.py cuentas adobe:<nombre>
```

Se abre una ventana de navegador propia de esa cuenta. Si el sitio pide un código, la persona lo escribe ahí. Al terminar imprime un resumen con el estado, cuántas facturas nuevas hubo y cuántas ya estaban.

**3. O todas las cuentas de una lista, varias a la vez:**

```bash
cd "$AGENTE"
FACTURAS_CUENTAS="adobe:<nombre-uno>, adobe:<nombre-dos>" uv run python principal.py cuentas adobe:todas
```

- En la lista van solo las cuentas que ya funcionan. No se deduce del llavero, para no insistir con claves rechazadas.
- Corren tres a la vez, cada una en su ventana. El número se cambia con `FACTURAS_SIMULTANEAS`.
- Si una falla, las demás siguen, y al final se dice qué pasó con cada una.
- Si un sitio pide un código, la persona lo escribe en la ventana de esa cuenta. Con varias a la vez no se busca en el correo, para no dárselo a otra.
- La subida a Drive es una sola, al final, y solo ocurre si está puesta la dirección de n8n (`FACTURAS_SUBIR_URL`). Sube **todas** las facturas que aún no tengan enlace, no solo las de esa corrida.

**4. O todo desde el chat, con un solo pedido:**

```bash
cd "$AGENTE"
make real
make conversar        # o en el chat: http://localhost:3000
```

- Si la práctica está encendida, `make real` la apaga primero.

- Enciende el servicio, el asistente y el chat con las cuentas reales. No tiene horarios, no manda correos y no sube a Drive.
- La primera vez deja la lista de cuentas de Adobe en `salidas/real/cuentas-adobe.txt`: las que ya tienen ventana y acceso guardado. Si existe la lista de entrega, solo las activas: a las pendientes no se entra. Se borran las que no se quieran y se vuelve a encender.
- En el chat se escribe «actualiza las cuentas» y empieza enseguida, sin otra aprobación. Recorre Adobe, Amazon y LifeMiles, y al final actualiza `Facturas.xlsx`. Si una cuenta falla, sigue con las demás y dice el motivo.
- Si un sitio pide un código o «soy humano», la persona lo hace en la ventana. Con LifeMiles, después avisa en el chat.
- Se apaga con `make apagar-real`.

**5. O llevar factura y recibo a la carpeta compartida**, por mes y por cuenta:

```bash
cd "$AGENTE"
uv run python principal.py cuentas clave-drive
uv run python principal.py cuentas entregar 2026-11 2026-12 adobe:<nombre>
uv run python principal.py cuentas entregar 2026-11 2026-12
uv run python principal.py cuentas resumen                          # cómo va cada cuenta: última vez, fallos seguidos y qué hacer
uv run python principal.py cuentas novedades                        # qué pasó, en orden; acepta un día y una cuenta
```

- La primera orden es de una sola vez: crea la clave del flujo, la guarda en el llavero y la deja copiada para pegarla en su credencial de n8n. No la muestra.
- La segunda hace una sola cuenta; la tercera, todas las de `salidas/real/entrega-adobe.txt`, una a la vez.
- La dirección del flujo va en `salidas/real/entrega-url.txt`. LifeMiles tiene su propio flujo y su dirección va en `salidas/real/lifemiles-url.txt`; la clave es la misma.
- Lo que ya está no se repite. Para bajarlo de nuevo se añade `--otra-vez recibo` o `--otra-vez factura`.
- El proceso y sus reglas están en [suscripciones a Drive](../04-automatizacion/plataforma-de-datos/6-suscripciones-a-drive.md).

**Qué puede pasar:**

| Resultado | Qué significa | Qué hacer |
|---|---|---|
| Completado | Entró y registró las facturas | Nada |
| La clave fue rechazada | La credencial del llavero no es la correcta | Corregirla; no se reintenta sola |
| Se detuvo ante un captcha | El sitio pide una comprobación humana | Resolverla en la ventana y volver a correr |
| Incompleto | Unas cuentas terminaron y otras no | Mirar el motivo de cada una |
| Pide entrar con la cuenta de un tercero | La cuenta no tiene contraseña propia del proveedor | No se automatiza; hay que darle una |

Las contraseñas nunca se escriben en un archivo, una nota ni un mensaje. El proceso completo, el resultado de cada cuenta y la lista para una cuenta nueva están en el [registro de credenciales](registro-de-credenciales.md).

## Apagar

1. `Ctrl+C` en cada terminal: chat, asistente y servicio.
2. Cerrar las ventanas de navegador que abrió la automatización.
3. Comprobar que no quedó nada escuchando. Cada línea debe salir vacía:

   ```bash
   lsof -ti tcp:8781; lsof -ti tcp:2025; lsof -ti tcp:3000
   ```

## Puertos

| Puerto | Qué escucha |
|---|---|
| 8780 | Servicio principal |
| 8781 | Servicio de práctica |
| 2024 | Asistente principal |
| 2025 | Copia de práctica del asistente, la que usa el chat |
| 8791 | Panel local del asistente |
| 3000 | Chat |
| 8123 | Agente de muestra de la plantilla del chat; no se usa |
| 9224 en adelante | Ventanas de navegador de la automatización, una por cuenta |

## Lo que falta para operar de forma profesional

| Hueco | Por qué importa |
|---|---|
| ~~Un comando único para encender, comprobar y apagar~~ | Resuelto: `make practica` enciende y comprueba; `make apagar` apaga |
| Un interruptor de práctica global | `make practica` ya no toca cuentas, buzones ni carpetas de trabajo. Falta que el ciclo completo del supervisor lo respete |
| Una comprobación previa | Para detectar servicio apagado, variables olvidadas o puertos ocupados antes de correr |
| Un registro único de corridas | Hoy hay varios registros que no se cruzan |
| ~~Un apagado limpio~~ | Resuelto: `make apagar` detiene los procesos y cierra las ventanas del navegador |
| Un servidor | Para no depender de un equipo encendido ni de direcciones temporales |

Construir cualquiera de estos es código nuevo y sigue el [método](../00-metodologia.md): primero el modelo validado y el diseño aprobado.
