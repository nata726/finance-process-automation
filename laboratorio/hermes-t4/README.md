# Hermes conduce un lote de categorización

**Estado:** borrador · **Fecha:** 2026-12-16 · **Ticket:** IFCORE-619 · **Datos:** ficticios

Prueba si [Hermes Agent](https://github.com/NousResearch/hermes-agent) 1.0.4 puede conducir nuestro lote de T4 en este equipo, con límites que no dependen de él. La propuesta que sale de aquí está en [PROPUESTA.md](PROPUESTA.md).

## Verlo funcionar

```bash
cd "/Users/nato/Documents/GitHub/Automatizacion funciones de PM /laboratorio/hermes-t4" && ./demo.sh
```

Tarda unos 20 segundos. Hermes entra a un banco ficticio, trae el extracto, pide procesar el lote y verifica. Después se reinicia, recibe el mismo lote y la copia no cambia. Al final muestra la entrada, la decisión por movimiento, el libro y la evidencia. El Excel queda en `salidas/demo-…/salida/copia.xlsx`.

**Por defecto usa un modelo simulado:** las llamadas están escritas de antemano. Demuestra la conexión, los límites y la recuperación; no demuestra el criterio de un modelo.

## Qué se ejecutó y qué no

| Ejecutado el 2026-12-16 | Resultado |
|---|---|
| Movimiento nuevo, repetido y desconocido, contra lo esperado | Coincide |
| Traer el extracto del portal ficticio | Pasa |
| Portal que pide un código, página cambiada, enlace a otro sitio | Se detiene y lo dice |
| Reenvío del mismo lote con Hermes reiniciado | No duplica |
| Muerte de Hermes a mitad del lote y reinicio | Recupera, sin duplicar |
| Modelo hostil: terminal, escribir archivos, crear instrucciones, memoria | Esas herramientas no existen para él |
| Lote inventado | No escribe |
| Leer archivos personales, cambiar reglas, política o código, salir a internet | El sistema operativo lo niega |
| Procesos que quedan al terminar | Ninguno |

64 pruebas pasan con `uv run pytest` (unos dos minutos).

**Pendiente:**

- un modelo real que conduzca y explique bien (ver «Resultado con un modelo local»);
- los 18 casos H-T4 conducidos por Hermes: el núcleo ya cubre la mayoría, pero sin conductor;
- la comparación con LangGraph y la opción híbrida;
- un libro hecho en Excel, abrir el resultado y comprobar el recálculo;
- el intermediario de red con un proveedor de verdad: solo se probó que niega lo demás;
- una revisión independiente de este código.

## Cómo está armado

| Pieza | Qué hace | Depende de Hermes |
|---|---|---|
| `nucleo/` | Reglas, decisiones, conciliación, escritura, verificación y registro | No |
| `servidor.py` | Siete herramientas por MCP local. No aceptan rutas, categorías ni autorizaciones | No |
| `navegador.py` | Recorrido fijo en el portal | No |
| `acceso.py`, `portal_millas.py` | Inicio de sesión con la persona y lectura de millas, y su sitio inventado | No |
| `portal_ficticio.py`, `modelo_simulado.py` | Hacen de banco y de modelo en las pruebas | No |
| `conductor-hermes.sh` | Perfil limitado, aislamiento y cierre | Sí: es lo único que se cambia para usar otro conductor |
| `salida_unica.py` | Única salida a internet, para un modelo en la nube | No |

Hermes, su Python y el navegador están en `/Users/nato/hermes-ensayo-t4/`, fuera de la bóveda. Para borrar todo basta con eliminar esa carpeta y `salidas/`. Para reinstalar: `./instalar.sh` (no se ha ejecutado de principio a fin; reúne los pasos que se hicieron a mano).

## Resultado con un modelo local

`qwen3.5:9b` con Ollama 0.30.8, 2026-12-16. Tres demostraciones, de dos vueltas cada una, con una ventana de 65 536 tokens y temperatura 0.

| | 1 | 2 | 3 |
|---|---|---|---|
| Libro final | Correcto | Correcto | Correcto |
| Hermes terminó las dos vueltas | No: escribió mal el nombre de una herramienta y la primera se detuvo. La segunda completó el lote | Sí | Sí |
| Lo que le dijo a la persona | Falso: que todo se escribió, incluido el desconocido | Falso: que el pendiente se guardó en la copia | Correcto en la primera vuelta |
| Tiempo total | 78 s | 510 s | 161 s |

Antes hubo una corrida con la ventana que Ollama puso por defecto, 4096 tokens: el libro quedó bien, pero las respuestas salieron cortadas y no se verificó.

**Conclusión:** los límites funcionan, porque ningún error del modelo llegó al libro. Este modelo no sirve para informar a Daniel. El informe debe salir del código, y el modelo solo puede comentarlo.

En la demostración 1, `demo.sh` avisó de que la copia cambió en la segunda vuelta: era el lote que faltaba, no un duplicado.

## Prueba de inicio de sesión

```bash
./demo-login.sh
```

Se abre una ventana con un programa de millas inventado. La persona escribe el usuario, la clave y el código ficticios que muestra la terminal, y el programa lee la cuenta y guarda una captura.

| Situación, ejecutada el 2026-12-16 | Resultado |
|---|---|
| La persona escribe clave y código | Entra y lee los tres datos |
| Acceso guardado; la persona solo pone el código | Entra y lee |
| Acceso guardado y sitio sin código | Entra y lee sin nadie |
| Nadie escribe el código | Espera y avisa |
| Clave equivocada | Un solo intento |
| Sitio que bloquea el navegador | Se detiene. No lo elude |
| Página cambiada o dato ilegible | Se detiene. No adivina |
| El formulario envía la clave a otro sitio | No escribe la clave |

La clave, el código y la página nunca llegan a un modelo. La sesión no se guarda. Todavía no es una herramienta de Hermes: se prueba aparte.

## Con un modelo real

La persona crea `/Users/nato/hermes-ensayo-t4/proveedor.env`. Nunca va en el repositorio, en notas ni en un chat.

**Local (recomendado):** sin clave, sin gasto y sin que los datos salgan del equipo.

```
PROVEEDOR=custom
MODELO=qwen3.5-t4
URL=http://127.0.0.1:11434/v1
```

**En la nube:** `PROVEEDOR`, `MODELO`, `VARIABLE` (el nombre de la variable de la clave), `CLAVE` y `SITIO` (el único destino permitido, por ejemplo `openrouter.ai`). Con una clave exclusiva del ensayo y un tope de gasto.

Con Ollama hay que fijar la ventana en el modelo: un `Modelfile` con `FROM qwen3.5:9b`, `PARAMETER num_ctx 65536` y `PARAMETER temperature 0`, y `ollama create qwen3.5-t4 -f Modelfile`.

Después: `./demo.sh real`.
