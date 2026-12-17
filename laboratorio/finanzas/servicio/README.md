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
| Recibe el archivo de la tarjeta o de la cuenta corriente, de Drive o del correo | Buscar el abono de un aviso de cancelación |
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
cd laboratorio/finanzas
./servicio/clave.sh                       # crea la clave en servicio/.env y la copia, sin mostrarla
set -a; source servicio/.env; set +a
uv run python -m servicio                 # escucha en 127.0.0.1:8780
```

Con Docker Desktop abierto:

```bash
cd laboratorio/finanzas/servicio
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

1. Importar en n8n los tres workflows, desde el menú de tres puntos, «Import from File»: `n8n/agente-finanzas.json`, `n8n/agente-finanzas-errores.json` y `n8n/agente-finanzas-consultar.json`. En los ajustes del primero, elegir el segundo como «Error Workflow».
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
| Millas y archivos | Una vez al día. Millas arranca el agente que hace el login; falta conectar su espera en n8n. Archivos responde «por habilitar» |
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

Es la ruta de millas. **Corre en el equipo, no en Docker,** porque necesita una ventana de Chrome donde la persona inicie sesión. Fabián dijo que LifeMiles no se puede poner en un servidor.

1. **Pedido:** n8n pide `POST /trabajos` con `ruta=millas`, `programa=lifemiles` y su dirección de retorno en `aviso_url`. El servicio responde «en_proceso» enseguida.
2. **Abre la cuenta:** el agente abre Chrome en LifeMiles con `puntos/agente.py` y Playwright.
3. **Espera la sesión:** si falta iniciarla, queda en «esperando_inicio_sesion» y avisa a n8n.
   - La persona entra en la ventana con su clave y su código. El programa no los ve ni los guarda.
   - Después se responde con `POST /trabajos/{id}/sesion-lista`.
   - Lo intenta hasta 3 veces.
4. **Lee y compara:** lee la actividad y la compara vuelo por vuelo, con las reglas del comprobador. Avisa a n8n con un resumen y una fila por vuelo.
5. **Si el sitio bloquea,** queda «bloqueado» y no insiste.

**Otros datos:**
- **AAdvantage** responde «por habilitar»: American exige un permiso escrito para leer su sitio con programas. Una persona pega la actividad.
- **Avisos:** solo van a los sitios de `AGENTE_AVISOS`, por ejemplo la instancia de n8n. Cualquier otra dirección se rechaza.
- **Modo:** `AGENTE_MILLAS_MODO=practica` usa la cuenta de práctica; `lifemiles`, la real.
- **Lo que falta en n8n:** la espera de la sesión y del resultado, con un nodo Wait «On Webhook Call».

## Lo que responde el agente

| Ruta | Para qué |
|---|---|
| `POST /trabajos` | Formulario con `ruta` y `archivo`. `cuenta` (tarjeta o corriente) es opcional si el nombre del archivo la dice. Con `ruta=cancelaciones` se mandan `mensaje_id`, `aerolinea`, `fecha` y `asunto`, nunca el cuerpo. Con `ruta=millas`, `programa` y `aviso_url`. Las rutas `erp` y `archivos` responden «por habilitar» y qué falta |
| `GET /trabajos?estado=…` | Los últimos 20 trabajos, o solo los de un estado. Sin importes |
| `GET /rutas` | Qué hace hoy cada ruta y qué le falta |
| `GET /trabajos/{id}` | Cómo va un trabajo |
| `POST /trabajos/{id}/decision` | `{"accion": "aprobar" o "rechazar", "huella": "..."}`. Solo vale con la huella de la versión que se mostró |
| `POST /trabajos/{id}/sesion-lista` | Millas: la persona ya inició sesión. Opcional `{"aviso_url": "…"}` |
| `GET /trabajos/{id}/copia` | El Excel de esa versión, mientras siga siendo la vigente |
| `GET /estado` | Si la copia cuadra con lo registrado |
| `GET /salud` | Si está encendido; no pide clave |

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
