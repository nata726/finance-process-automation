---
tipo: laboratorio
estado: ejecutada
fecha: 2026-12-15
vigencia: respaldo
---

# Prueba: pausa y reanudación

**Estado:** ejecutada · **Fecha:** 2026-12-15 · **Resultado:** pasa, con los límites que se indican

## Qué comprueba

Que un lote se puede preparar, dejar en pausa hasta que una persona lo apruebe y retomar después, incluso si el proceso se corta en el medio, sin perder ni duplicar filas y sin escribir cuando no hay una aprobación vigente.

**Criterio:** no se pierde ni se duplica ninguna fila, y sin aprobación vigente no se escribe.

## Cómo está hecha

- **El lote** es un archivo con tres filas inventadas.
- **El flujo** tiene cuatro pasos: preparar, pedir la aprobación, escribir y cerrar por rechazo. Usa la pausa de LangGraph y guarda su estado en un archivo SQLite.
- **El destino** es una tabla SQLite que hace de libro ficticio. La escritura en un libro de Excel es [la otra prueba](../escritura-excel/README.md).
- **La pausa** muestra el identificador del lote, la huella de su contenido y cuántas filas tiene. No muestra las filas.
- **La aprobación** lleva la huella que se mostró. El paso que escribe vuelve a leer el lote y compara tres huellas: la que se aprobó, la que se mostró y la del lote en ese momento. Si no coinciden, no escribe y vuelve a pedir la aprobación.
- **Una respuesta solo se entrega si hay una pausa que la espera.** Si no la hay, se rechaza con un error.
- **Los cortes** terminan el proceso con `SIGKILL`, que no le da oportunidad de guardar nada. Cada paso corre en un proceso propio.

| Archivo | Qué es |
|---|---|
| `flujo.py` | El flujo, la huella del lote y la entrega de la respuesta |
| `destino.py` | El libro ficticio de destino |
| `proceso.py` | Ejecuta un paso del flujo en un proceso aparte |
| `test_pausa_y_reanudacion.py` | Las 24 comprobaciones |

## Resultado

24 de 24 comprobaciones pasan, en dos corridas con el mismo resultado. De ellas, 17 corren dentro de un mismo proceso y 7 lanzan cada paso en un proceso aparte.

| Caso | Qué pasó |
|---|---|
| Pausar para aprobar | Mientras dura la pausa, el destino sigue vacío |
| Cortar el proceso durante la pausa | Otro proceso encuentra la misma pausa pendiente, aprueba y escribe las tres filas una sola vez |
| Rechazar | El lote se cierra como rechazado y no se escribe nada |
| Repetir la aprobación, o aprobar después de rechazar | La segunda respuesta se rechaza, porque ya no hay una pausa que la espere, y no se escribe de nuevo |
| Relanzar el mismo lote | Se reconoce como ya escrito y no se duplica |
| El lote cambia durante la pausa | La aprobación anterior no escribe. El flujo vuelve a pedir la aprobación con la huella nueva, y al aprobarla escribe la versión nueva |
| Aprobar con otra huella o sin huella | No se escribe y se vuelve a pedir la aprobación |
| Llega un lote ya escrito con otro contenido | No se escribe y queda marcado como conflicto |
| El lote no se puede leer al aprobar, y después llega un rechazo | El rechazo no se entrega, porque no hay una pausa pendiente, y no se escribe |
| La escritura falla y el lote cambia antes del reintento | El reintento no escribe la versión anterior y vuelve a pedir la aprobación con la huella nueva |
| Cortar el proceso justo antes de confirmar la escritura | No queda ninguna fila a medias. Al reintentar, las tres filas se escriben una sola vez |
| Cortar el proceso justo después de confirmar la escritura | Las filas ya están en el destino, pero el estado guardado todavía tiene el paso de escritura pendiente. Al reintentar, el paso reconoce el lote y no duplica |

## Lo que la prueba deja ver

- **El estado guardado y el destino no forman una sola transacción.** Los dos últimos casos lo muestran: después del corte, el estado no sabe si se escribió. No se duplica porque el destino registra qué lote ya recibió y con qué huella. Cualquier diseño necesita ese registro en el destino.
- **Comprobar la aprobación y escribir tienen que ir en el mismo paso.** En la primera versión eran dos pasos. Una revisión independiente mostró que, si la escritura fallaba entre uno y otro y el lote cambiaba, el reintento escribía la versión anterior sin volver a comparar. Con los dos en un solo paso, la comparación se repite cada vez que el paso se repite.
- **Una respuesta que llega sin una pausa pendiente no se puede aceptar.** En la primera versión se aceptaba. El flujo la descartaba y seguía con la decisión que ya tenía guardada, así que un rechazo podía terminar en una escritura. Lo encontró la misma revisión.
- **El modo de guardado importa.** La prueba usa el modo que guarda antes de pasar al paso siguiente (`durability="sync"`). La [documentación](https://docs.langchain.com/oss/python/langgraph/checkpointers) advierte que con el modo por defecto hay un riesgo pequeño de perder el último guardado si el proceso muere. Ese modo no se probó.

**Lo que dice la documentación y esta prueba no observa:** el paso que pide la aprobación se ejecuta otra vez desde su inicio al reanudar ([interrupciones](https://docs.langchain.com/oss/python/langgraph/interrupts)). En la prueba ese paso no hace nada antes de la pausa, así que no hay nada que se pueda ver repetido.

## Lo que no comprueba

- **Quién aprueba ni por qué canal:** la respuesta se le pasa al flujo directamente.
- **Retirar una aprobación ya dada.** Si la escritura queda a medias después de aprobar, el reintento sigue con esa aprobación mientras el lote no cambie. Un rechazo posterior se rechaza con un error; no la anula.
- **Filas repetidas entre lotes distintos.** La duplicación se evita por el identificador del lote. Las mismas filas con otro identificador se escribirían otra vez. Detectar movimientos repetidos es una regla del proceso, no de esta prueba.
- **Cortes en otros momentos:** a mitad del guardado del estado, o con el modo de guardado por defecto. El corte «durante la pausa» llega cuando la pausa ya está guardada: comprueba que otro proceso la retoma, no que el guardado resista un corte.
- **Respuestas mal formadas.** Cualquier acción que no sea exactamente «aprobar» cierra el lote como rechazado. Una respuesta que no tiene la forma esperada deja el lote sin salida.
- **Varios lotes:** la sonda usa un solo hilo, con un nombre fijo.
- Dos procesos a la vez sobre el mismo lote.
- Otro almacenamiento que no sea SQLite en un archivo local.
- La escritura en un libro de Excel.
- Pausas de días, copias de seguridad ni la restauración del estado.

## Cómo ejecutarla

```bash
cd laboratorio/viabilidad
uv run pytest pausa-y-reanudacion -v
```

Para recorrer un caso a mano, con una carpeta vacía que tenga un `lote.json`:

```bash
uv run python pausa-y-reanudacion/proceso.py --carpeta <carpeta> iniciar
uv run python pausa-y-reanudacion/proceso.py --carpeta <carpeta> estado
uv run python pausa-y-reanudacion/proceso.py --carpeta <carpeta> responder --accion aprobar --huella <huella>
uv run python pausa-y-reanudacion/proceso.py --carpeta <carpeta> reintentar
```
