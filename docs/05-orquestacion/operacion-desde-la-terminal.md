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

En los ejemplos, `LAB` es la carpeta `laboratorio/finanzas` y `CHAT` es la carpeta del repositorio del chat.

## 0. Antes de empezar

1. **La terminal, limpia.** Una variable real olvidada reemplaza en silencio a la de práctica. Este comando debe salir vacío:

   ```bash
   env | grep -E '^(N8N_|GMAIL_|FACTURAS_|SUPERVISOR_|CATEGORIAS_|AGENTE_MODELO)' | cut -d= -f1
   ```

2. **Los puertos, libres.** Ver la [tabla de puertos](#puertos).
3. **Requisitos:** `uv`, los navegadores de Playwright y la clave del modelo guardada en el llavero.

## Nivel A · Práctica local

Sin modelo, sin red externa y sin cuentas. Es la primera comprobación de cualquier cambio.

```bash
cd "$LAB"
./finanzas.sh catalogo        # qué existe y qué falta, por proceso
./finanzas.sh demo directo    # crea un caso inventado, corre dos vueltas y deja el informe
```

La demostración termina con un informe (pendientes, terminados y comprobaciones de la copia) y dice en qué carpeta dejó los archivos.

**Pruebas automáticas**, como las corre la integración continua:

```bash
cd "$LAB"         && SIN_NAVEGADOR=1 uv run pytest -q --ignore=pruebas/test_hermes.py
cd "$LAB/cerebro" && uv run pytest -q
```

Resultado del 2026-12-28: 528 pasan y 105 se saltan (las que necesitan navegador) en el laboratorio; 101 pasan en el asistente. — Probado

## Nivel B · Asistente y chat en práctica

Tres procesos, cada uno en su terminal, en este orden.

**1. El servicio de práctica** (puerto 8781, con sus propios datos):

```bash
cd "$LAB"
set -a; source servicio/.env; set +a
export AGENTE_PUERTO=8781 AGENTE_DATOS="$PWD/salidas/agente-prueba"
export FACTURAS_PRACTICA=1 AGENTE_MILLAS_MODO=practica
uv run python -m servicio
```

**2. La copia de práctica del asistente** (puerto 2025, la que usa el chat):

```bash
cd "$LAB/cerebro/prueba"
uv run langgraph dev --no-browser --port 2025
```

**3. El chat** (puerto 3000):

```bash
cd "$CHAT"
npm run dev
```

**Comprobar la salud.** Los tres deben responder 200:

```bash
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8781/salud
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:2025/ok
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:3000/
```

**Ver el informe del supervisor.** Solo lee; no actúa:

```bash
cd "$LAB/cerebro"
uv run python supervisor.py informe --env prueba/.env.prueba
```

— Probado el 2026-12-28. Dos avisos:

- Si el servicio de práctica está apagado, el informe termina con un error de conexión, sin mensaje claro.
- Ninguno de estos tres arranques está en un comando documentado del proyecto: se dedujeron del código y de la configuración. Es el primer hueco a cerrar.

## El ciclo del supervisor no es práctica

```bash
uv run python supervisor.py ciclo --env prueba/.env.prueba   # NO correr sin leer esto
```

Con el archivo de variables de prueba tal como está, un ciclo puede **pedir facturas a una cuenta real, leer el buzón y mandar correos**. El archivo solo carga variables. Para ver qué haría sin hacerlo está `make ciclo`, que solo consulta.

Si hiciera falta correrlo sin esos efectos, las variables de riesgo se dejan vacías delante de la orden, porque lo que está en la terminal gana sobre el archivo, incluso vacío:

```bash
FACTURAS_AGENDA= N8N_ORDENES_URL= GMAIL_ETIQUETA= SUPERVISOR_TUNEL_URL= CATEGORIAS_LUNES_HORA= \
  uv run python supervisor.py ciclo --env prueba/.env.prueba
```

— Deducido del código (`cerebro/supervisor.py`); **sin ejecutar**. Aun así, el ciclo consulta al asistente y escribe en la base de supervisión. El ciclo completo lo corre una persona que sabe qué va a pasar.

## Nivel C · Cuentas reales

Solo una persona autorizada, y con la autorización de la Gerencia registrada.

**1. Guardar la credencial en el llavero**, una vez por cuenta. La contraseña se escribe en el momento y no se ve:

```bash
security add-generic-password -U -s finanzas-adobe-<nombre> -a "<correo de la cuenta>" -w
```

**2. Descargar las facturas de esa cuenta:**

```bash
cd "$LAB"
uv run python -m cuentas adobe:<nombre>
```

Se abre una ventana de navegador propia de esa cuenta. Si el sitio pide un código, la persona lo escribe ahí. Al terminar imprime un resumen con el estado, cuántas facturas nuevas hubo y cuántas ya estaban.

**Qué puede pasar:**

| Resultado | Qué significa | Qué hacer |
|---|---|---|
| Completado | Entró y registró las facturas | Nada |
| La clave fue rechazada | La credencial del llavero no es la correcta | Corregirla; no se reintenta sola |
| Se detuvo ante un captcha | El sitio pide una comprobación humana | Resolverla en la ventana y volver a correr |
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
| Un interruptor de práctica global | Hoy «prueba» puede tocar cuentas y buzones reales. El modo en seco del supervisor ya existe |
| Una comprobación previa | Para detectar servicio apagado, variables olvidadas o puertos ocupados antes de correr |
| Un registro único de corridas | Hoy hay varios registros que no se cruzan |
| ~~Un apagado limpio~~ | Resuelto: `make apagar` detiene los procesos y cierra las ventanas del navegador |
| Un servidor | Para no depender de un equipo encendido ni de direcciones temporales |

Construir cualquiera de estos es código nuevo y sigue el [método](../00-metodologia.md): primero el modelo validado y el diseño aprobado.
