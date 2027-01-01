# Agente de Finanzas para n8n

**Estado:** borrador · **Fecha:** 2026-12-17 · **Ticket:** IFCORE-619 · **Datos:** de prueba

Es el agente del diagrama «De la extracción al registro en Excel». n8n tiene un solo disparador: cada 15 minutos lee el correo y la carpeta Entrada, y una vez al día abre las rutas de millas, ERP y archivos. Después reparte por ruta. La ruta que funciona es la de movimientos bancarios: el archivo llega de una carpeta de Drive o como adjunto del correo. El agente aplica las reglas, escribe en una copia de Excel, la comprueba y espera la aprobación del Project Manager. Si se rechaza, la copia vuelve a como estaba. El libro principal no se toca.

```mermaid
flowchart LR
    reloj["Cada 15 minutos"] -->|"Inicia la lectura"| n8n["n8n en la nube"]
    n8n -->|"Lee"| entrada["Carpeta Entrada y Gmail de prueba"]
    n8n -->|"Envía el archivo"| agente["Agente en Docker"]
    agente -->|"Reglas y copia comprobada"| copia["Copia de Excel"]
    n8n -->|"Sube la copia"| resultados["Carpeta Resultados"]
    n8n -->|"Correo para aprobar"| pm["Project Manager"]
    pm -->|"Aprueba o rechaza"| n8n
    n8n -->|"Envía la decisión"| agente
```

## Qué hace y qué no

| Hace, con datos de prueba | Todavía no |
|---|---|
| Recibe el archivo de la tarjeta o de la cuenta corriente, de Drive o del correo, en CSV o en PDF | Buscar el abono de un aviso de cancelación |
| Un PDF pasa por el control de saldos: solo lo que cuadra llega a la copia | Leer PDF escaneados (OCR) y las reglas de los bancos reales (P-33) |
| Registra los avisos de cancelación una sola vez, sin el cuerpo del correo | Leer los archivos de 36PP, Droneview y seguros |
| No procesa dos veces el mismo archivo | Consultar el ERP: responde «por habilitar» hasta tener el MCP |
| Aplica las reglas, sin modelo de lenguaje | Millas: el navegador todavía no va dentro de Docker |
| Comprueba la copia antes de reemplazarla | Escribir en el libro principal |
| Espera la aprobación, aunque se apague en el medio | Usar las reglas reales de Daniel, que no se han validado |
| Al rechazar, devuelve la copia a como estaba | Varios archivos a la vez: el segundo espera su turno |

Las reglas, la escritura y la comprobación son las de `procesos/t4.py`. El agente agrega la pausa con LangGraph, que guarda su estado en SQLite, y el servicio web que llama n8n.

## Encenderlo

En el equipo, sin Docker:

```bash
cd agente
./servicio/clave.sh                       # crea la clave en servicio/.env y la copia, sin mostrarla
set -a; source servicio/.env; set +a
uv run python -m servicio                 # escucha en 127.0.0.1:8780
```

Para la ruta de millas, el servicio necesita también saber dónde está el navegador interno con que compara: `export PLAYWRIGHT_BROWSERS_PATH=~/hermes-ensayo-t4/navegadores`, o la carpeta donde se instaló. Sin eso, la revisión se detiene al leer.

Con Docker Desktop abierto:

```bash
cd agente/servicio
./clave.sh
docker compose up -d --build              # solo en este equipo, puerto 8780
docker compose logs -f agente
```

**Para que n8n en la nube llegue al agente** se abre un túnel temporal. Expone el agente a internet mientras esté abierto. Por eso el agente exige la clave en cada llamada, y solo se usa con datos de prueba:

```bash
docker compose --profile tunel up -d
docker compose logs tunel | grep trycloudflare      # la dirección para la Configuración de n8n
docker compose --profile tunel down                  # al terminar la prueba
```

Cada vez que se abre, la dirección cambia. Cuando exista el servidor, el túnel sobra y solo cambia la dirección en n8n.

## Conectarlo a n8n

Todos los flujos, con lo que hace cada uno y cuáles hay hoy en n8n, están en el [índice de flujos](../integraciones/n8n/README.md).

1. Importar en n8n los cinco workflows, desde el menú de tres puntos, «Import from File»: `n8n/agente-finanzas.json`, `n8n/agente-finanzas-aprobar.json`, `n8n/agente-finanzas-millas.json`, `n8n/agente-finanzas-errores.json` y `n8n/agente-finanzas-consultar.json`. En «Lanzar aprobación» y «Lanzar millas» del principal, elegir «Finanzas · Aprobar copia» y «Finanzas · Millas». En los ajustes del primero, elegir el segundo como «Error Workflow».
   **Para analizar la plantilla de extractos en PDF:** `n8n/agente-finanzas-extractos-pdf.json` («Finanzas · Extractos PDF») tiene la forma de la plantilla pública «Extracto bancario PDF a Google Sheets con IA». La diferencia es que n8n solo trae el PDF, y leerlo y controlar los saldos lo hace el servicio. Cada franja tiene una nota que compara la plantilla con la adaptación. No se publica junto al principal, porque los dos leen la carpeta Entrada; en operación, los PDF entran por el principal.
2. Credenciales:
   - **Google Drive y Gmail:** las de tu cuenta de prueba.
   - **Header Auth:** nombre `Authorization` y valor `Bearer` seguido de un espacio y la clave. `./clave.sh` la deja copiada.
3. En «Leer la carpeta», elegir la carpeta Entrada. En «Subir copia a Resultados», la carpeta Resultados.
4. En «Configuración»:
   - la dirección del túnel;
   - el correo de quien aprueba;
   - los remitentes permitidos, separados por comas;
   - la hora de las rutas diarias, 7 por ahora.
5. **El correo:**
   - en el Gmail de prueba, crear la etiqueta `Finanzas-Prueba`. «Leer el correo» arma la búsqueda con la etiqueta y los remitentes de la Configuración, con los correos de los últimos dos días;
   - crear una Data Table llamada `entradas-vistas`, con las columnas `clave`, `ruta` y `visto`, y elegirla en «¿Ya lo vimos?» y en «Anotar como visto»;
   - si n8n lo permite, la credencial de Gmail con «Custom Scopes» y solo `gmail.readonly`, más el permiso de enviar para los avisos.
6. Subir a Entrada un archivo de `datos/evaluacion/`, o mandar los correos de `datos/prueba-correo/`. El nombre del archivo debe decir de qué cuenta es: `tarjeta-diciembre.csv` o `corriente-diciembre.csv`.
7. «Probar a mano» hace una vuelta completa en el momento. Activar el workflow lo deja corriendo cada 15 minutos.
8. **Para que corra solo, publica también «Finanzas · Aprobar copia» y «Finanzas · Millas».** Una ejecución a mano usa el borrador de cada workflow, pero la programada usa la versión publicada. Si un workflow no tiene versión publicada, falla. Cada cambio posterior hay que volver a publicarlo.

**Cómo arranca, como en el diagrama:**
1. **«Cada 15 minutos»:** es el único disparador.
2. **«Registrar ejecución»:** anota el id y la hora de la vuelta.
3. **«¿Qué toca ahora?»:** decide qué se lee en esta vuelta:
   - siempre el correo y la carpeta;
   - desde la hora diaria, una sola vez por día, también millas, ERP y archivos.
4. **Lectura:** lee el correo y la carpeta.
5. **«¿Ya lo vimos?»:** deja pasar solo lo nuevo.
6. **«Identificar»:** decide la ruta de cada cosa.
7. **«Switch por ruta»:** la manda a su rama.

Una vuelta sin nada nuevo no manda correos.

**Cómo reparte el Switch:**

| Ruta | Qué hace hoy |
|---|---|
| Extractos | CSV adjunto o CSV de la carpeta Entrada. El agente escribe la copia y se pide la aprobación |
| Cancelaciones | Asunto de cancelación de un remitente permitido. Se registra el aviso y se avisa |
| ERP | Una vez al día. Pasa por el nodo MCP Client, apagado, y el agente responde «por habilitar» |
| Archivos | Una vez al día. Responde «por habilitar» |
| Millas | Una vez al día. Arranca el agente que hace el login, espera la sesión de la persona y avisa el resultado (franja 8) |
| Revisar | Remitente no permitido, más de un CSV, un archivo que no es CSV o un correo que no se reconoce. Se avisa sin procesar |

**Cómo se comporta el workflow:**
- Un correo o archivo ya visto no pasa dos veces: lo frena la Data Table, y el agente tampoco repite el archivo ni el aviso.
- **Se anota como visto solo cuando el agente respondió,** o cuando ya se avisó para revisar. Si el agente está apagado, el túnel cerrado o pide esperar turno, no se anota y la siguiente vuelta lo intenta otra vez. Mientras siga sin responder, avisa en cada vuelta.
- «Leer el correo» busca solo la etiqueta de la Configuración, `Finanzas-Prueba`, y los remitentes permitidos.
- Procesa los archivos de a uno: cada uno tiene su propio correo de aprobación.
- Reintenta tres veces si el agente no responde.
- La aprobación espera 48 horas. Sin respuesta, cuenta como rechazo.
- Si el correo de aviso falla, el trabajo no se marca como fallido.
- **Cualquiera que tenga el enlace del correo puede aprobar,** porque n8n no pide iniciar sesión. Por eso el correo va a una sola dirección.

`node n8n/armar.mjs` vuelve a generar el JSON si cambia el flujo.

## El asistente de consulta en Slack

El «Financial agent» de n8n responde en Slack cómo va la automatización. Usa un modelo de IA, por eso **solo consulta**: nunca aprueba, escribe ni da importes. La aprobación sigue llegando por correo.

1. **Herramienta.** En «Capabilities», con «Add workflow», agregar solo «Finanzas · Consultar al agente», que lee del servicio. El asistente no puede lanzar el flujo (Natalia, 2026-12-17): el flujo revisa solo cada 15 minutos, y una persona puede correrlo a mano.
2. **Model** e **Instructions:** el modelo que se elija y el texto de instrucciones. Este no se sube a git porque se ajusta en n8n.
3. **Slack:** mejor un canal privado solo para esto.
4. En «Finanzas · Consultar al agente», poner en «Configuración» la misma dirección del agente.

| Consulta | Qué responde |
|---|---|
| `estado` | Resumen general y si la copia cuadra |
| `trabajos` | Los últimos 20, o los de un estado |
| `trabajo` | Uno, por su id |
| `rutas` | Qué hace hoy cada ruta y qué le falta |

## El agente que hace el login de millas

Es la ruta de millas. **Corre en el equipo, no en Docker,** porque usa una ventana de Chrome del equipo. Fabián dijo que LifeMiles no se puede poner en un servidor.

1. **Pedido:** n8n pide `POST /trabajos` con `ruta=millas`, `programa=lifemiles` y su dirección de retorno en `aviso_url`. El servicio responde «en_proceso» enseguida.
2. **Abre la cuenta:** el agente abre Chrome en LifeMiles con `integraciones/puntos/agente_millas.py` y Playwright.
3. **Entra solo, una vez:** si falta la sesión, toma el acceso del Llavero del Mac, pulsa «Correo o número Lifemiles», escribe y continúa.
   - Si LifeMiles pide un código de verificación, queda en «esperando_inicio_sesion», avisa a n8n y la persona lo escribe en la ventana. Después se responde con `POST /trabajos/{id}/sesion-lista`. Lo espera hasta 3 veces.
   - Si no hay acceso guardado, la persona entra a mano de la misma forma.
   - Si el sitio rechaza el acceso o muestra un captcha, se detiene y no lo vuelve a intentar, para no bloquear la cuenta.
4. **Abre toda la actividad:** va a la actividad, pulsa «Mostrar más actividad» (hasta 12 veces) y «Mostrar transacciones» en cada mes. No pulsa nada más.
5. **Lee, recuerda y compara:**
   - `integraciones/puntos/lifemiles.py` lee la forma de la página: mes, total del mes y, por movimiento, fecha, vuelo, ruta, tiquete y millas. Los movimientos de aliados no traen fecha en la página: quedan con el primer día del mes y la nota «sin fecha en la página». Un mes está completo si lo que se ve suma su total.
   - `integraciones/puntos/memoria.py` guarda cada movimiento una sola vez, normalizado y con una huella. Leer otra vez no duplica nada; dos movimientos idénticos del mismo día siguen siendo dos. También recuerda los meses que se leyeron completos.
   - Compara vuelo por vuelo con todo lo que recuerda, no solo con lo que se ve ese día. Avisa a n8n con un resumen (vuelos, registrados, movimientos conocidos y nuevos) y una fila por vuelo.

**El acceso de LifeMiles:**
- Se guarda en el Llavero del Mac, cifrado, con el nombre `finanzas-lifemiles`: es un elemento «Contraseña genérica» del Llavero de macOS (`kSecClassGenericPassword`), que se crea con `security add-generic-password`. No es una passkey. Detalle y opciones en [credenciales](../../docs/archivo/06-propuesta-final/credenciales.md). Lo escribe la persona en una ventana de Terminal donde la clave no se ve: `security add-generic-password -U -s finanzas-lifemiles -a <correo o número> -w` (con `-w` al final, la clave se pide aparte y no queda en el historial).
- No va en `.env`, en n8n, en el repositorio ni en los mensajes del agente. Cuando el agente pase a un servidor, el equivalente es el gestor de secretos de ese servidor.
- La memoria (`memoria-millas.sqlite`) vive en la carpeta de datos del agente, fuera del repositorio, y solo la lee el usuario del equipo.

**Otros datos:**
- **AAdvantage** responde «por habilitar»: American exige un permiso escrito para leer su sitio con programas. Una persona pega la actividad.
- **Avisos:** solo van a los sitios de `AGENTE_AVISOS`, por ejemplo la instancia de n8n. Cualquier otra dirección se rechaza.
- **Modo:** `AGENTE_MILLAS_MODO=practica` usa la cuenta de práctica; `lifemiles`, la real.
- **Corre en su propio workflow, «Finanzas · Millas»,** que el flujo principal lanza sin esperarlo. En n8n, una espera pausa toda la ejecución; así el login no frena las demás rutas. Lo mismo pasa con la aprobación de extractos, que va en «Finanzas · Aprobar copia».
- **En n8n, dentro de «Finanzas · Millas»:**
  1. «Pedir revisión de millas» manda `aviso_url={{ $execution.resumeUrl }}`.
  2. «Esperar al agente» aguarda su aviso, hasta 2 horas.
  3. Si falta la sesión, «Pedir iniciar sesión» manda un correo con el botón «Listo», hasta 1 hora. Después «Avisar sesión lista» se lo cuenta al agente y n8n vuelve a esperar.
  4. Al terminar, «Avisar el resultado de millas» manda el resumen y una línea por vuelo.
  5. Si el agente no avisa a tiempo, el correo lo dice.
- **Para que el aviso llegue,** el servicio debe tener la instancia de n8n en `AGENTE_AVISOS`.

## Lo que responde el agente

| Ruta | Para qué |
|---|---|
| `POST /trabajos` | Formulario con `ruta` y `archivo`. `cuenta` (tarjeta o corriente) es opcional si el nombre del archivo la dice. Con `ruta=cancelaciones` se mandan `mensaje_id`, `aerolinea`, `fecha` y `asunto`, nunca el cuerpo. Con `ruta=millas`, `programa=lifemiles` y `aviso_url` (patrón largo); con `programa=aadvantage` y `archivo`, la actividad que la persona copió de su cuenta, que se procesa al momento sin abrir el sitio de American Las rutas `erp` y `archivos` responden «por habilitar» y qué falta |
| `GET /trabajos?estado=…` | Los últimos 20 trabajos, o solo los de un estado. Sin importes |
| `GET /rutas` | Qué hace hoy cada ruta y qué le falta |
| `GET /trabajos/{id}` | Cómo va un trabajo |
| `POST /trabajos/{id}/decision` | `{"accion": "aprobar" o "rechazar", "huella": "..."}`. Solo vale con la huella de la versión que se mostró |
| `POST /trabajos/{id}/sesion-lista` | Millas: la persona ya inició sesión. Opcional `{"aviso_url": "…"}` |
| `GET /trabajos/{id}/copia` | El Excel de esa versión, mientras siga siendo la vigente |
| `GET /trabajos/{p-id}/texto` | El texto de un PDF de un banco sin reglas fijas, en trozos que repiten unas líneas. Lo pide el núcleo para que el modelo lo transcriba |
| `POST /trabajos/{p-id}/movimientos` | `{"partes": [...], "cuenta": "corriente"}`: lo que transcribió el modelo, trozo por trozo. Se lee con el mismo lector de números y pasa por el mismo control de saldos |
| `GET /estado` | Si la copia cuadra con lo registrado |
| `GET /fuentes` | De qué fuentes hay datos reales, cuáles son de práctica (`AGENTE_PRACTICA=1`) y cuáles faltan |
| `GET /quickbooks` | Lo que lee la API de QuickBooks en la compañía de prueba del proveedor. Solo recuentos |
| `POST /trabajos` con `ruta=cuentas` | Actualiza Adobe, Amazon y LifeMiles en un solo trabajo («u-…»), y después Drive y `Facturas.xlsx`. Uno a la vez. `esperando_persona`: un sitio pide un código o «soy humano» |
| `GET /cuentas` | Por cuenta: última corrida, facturas registradas, nuevas, en Drive, por subir y por revisar; y la entrega de cada mes. Sin importes |
| `GET /novedades?desde=…&cuenta=…` | La bitácora: lo que avisaron las corridas y n8n, en orden, y lo que sigue pendiente. Sin importes ni correos |
| `GET /pedidos` | Los pedidos de Amazon ya bajados, su cargo y cuántas filas de inventario proponen. Sin importes |
| `POST /pedidos/exportar` | El Excel con las filas propuestas y el cruce, en una carpeta del equipo. No escribe en el inventario |
| `GET /salud` | Si está encendido y hace cuántos minutos revisó el supervisor; no pide clave |
| `POST /latido` | La señal que deja el supervisor en cada ciclo |
| `POST /trabajos` con `ruta=facturas` y `retomar=<trabajo>` | Sigue, una sola vez, un trabajo que cortó un reinicio |

Las respuestas llevan recuentos, identificadores y motivos, nunca importes ni descripciones, porque n8n las reenvía por correo.

**Estados de un trabajo:**

| Estado | Qué significa |
|---|---|
| `esperando_aprobacion` | La copia ya tiene las filas nuevas y está comprobada |
| `aprobado` | El Project Manager aprobó esa versión de la copia |
| `rechazado` | La copia volvió a como estaba |
| `sin_cambios` | No había filas nuevas |
| `detenido` | El archivo no se pudo usar, y la copia no cambió |
| `copia_cambio` | La copia cambió después de mostrarla, y hay que revisarla |

**Extractos en PDF** (`procesos/pdf_extracto.py` y `procesos/control_saldos.py`). El PDF llega por la misma ruta de movimientos. Si el banco tiene reglas fijas, se lee sin modelo; si no, queda en `formato_desconocido` hasta que el núcleo lo transcriba con permiso. En los dos casos decide el control de saldos: el saldo anterior más cada movimiento da el saldo de la fila, y el inicial más todos, el final; si el banco lista lo más reciente arriba, se prueba el orden inverso. Solo un extracto que cuadra se convierte al CSV interno y sigue como un CSV (`enviado`, con su `trabajo_movimientos`). Si no cuadra queda `control_diferencia`, `control_sin_saldo` o `control_error`, con la fila y el motivo. Otros estados: `sin_texto` (escaneado), `pdf_ilegible`, `falta_cuenta` y `moneda_no_admitida`. El PDF de prueba se crea con `uv run python datos/pdf-prueba/generar.py`.

## Pruebas

```bash
uv run pytest pruebas/test_servicio.py -v
```

Las 16 pruebas cubren estos casos:

- archivo nuevo;
- el mismo archivo dos veces;
- aprobar;
- huella vieja;
- rechazar y volver a la copia anterior;
- apagado durante la pausa;
- un corte justo después de escribir;
- un segundo archivo mientras otro espera;
- rutas por habilitar;
- un aviso de cancelación, una sola vez y sin el cuerpo;
- un aviso sin identificador o con fecha mal escrita;
- archivo mal formado;
- archivo sin cuenta;
- la lista de trabajos, sin importes y filtrada por estado;
- lo que falta por ruta;
- llamada sin clave.
