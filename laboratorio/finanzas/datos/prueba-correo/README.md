# Correos de prueba para el Gmail de prueba

Todo es inventado. Se mandan desde el Gmail de prueba a sí mismo, con la etiqueta `Finanzas-Prueba`. Ese Gmail tiene que estar en la lista de remitentes permitidos de «Configuración». n8n los recoge en la siguiente vuelta de 15 minutos, o al momento con «Probar a mano».

| # | Asunto | Adjunto | Qué debe pasar |
|---|---|---|---|
| 1 | Extracto de la tarjeta, diciembre | `tarjeta-diciembre.csv` | Va a extractos: el agente escribe la copia y llega el correo para aprobar |
| 2 | Tu vuelo PR100 fue cancelado | ninguno | Va a cancelaciones: el aviso queda registrado, sin el cuerpo, y llega un aviso |
| 3 | Hola | ninguno | Va a «Revisar»: no es extracto ni aviso |

**Texto del correo 2, para pegar:** «Lamentamos informarte que tu vuelo PR100 del 12 de diciembre, de AAA a BBB, fue cancelado. Reserva de prueba RES-PRUEBA-01.»

**Para comprobar que no se repite:** reenviar el correo 2. El agente responde que el aviso ya estaba registrado y la tabla `entradas-vistas` no lo deja pasar.

**Para comprobar el remitente:** mandar el correo 2 desde otra dirección, también con la etiqueta. Como la búsqueda ya filtra por remitente, normalmente no llega; si llega, va a «Revisar».

**También por la carpeta:** subir `tarjeta-diciembre.csv`, o un CSV de `datos/evaluacion/`, a la carpeta Entrada. Se recoge en la siguiente vuelta.
