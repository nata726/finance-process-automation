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

## Comprobantes de pago y cobro (ruta `comprobantes`)

También inventados. Se envían desde una dirección que esté en `remitentes_comprobantes` de la «Configuración» (por ejemplo, un alias de prueba), con la etiqueta `Finanzas-Prueba`. El servicio los compara con el ERP de prueba (`datos/erp-ficticio-comprobantes.json`).

| # | Asunto | Texto para pegar | Qué debe pasar |
|---|---|---|---|
| 4 | Recibo de tu viaje (prueba) | «Gracias por viajar con nosotros. Total: US$ 23,40. Referencia: UB-7731» | `en_erp`: ya está en el ERP |
| 5 | Your ride receipt (prueba) | «Total charged: $18.75. Recibo: LY-5512» | `falta_en_erp`: hay que registrarlo |
| 6 | Recibiste un pago (prueba) | «Recibiste un pago de un cliente. Valor: USD 1,200.00. Referencia: CB-2001» | `en_erp`, como cobro |
| 7 | Viaje cancelado (prueba) | «Tu viaje fue cancelado sin cargo. Referencia: UB-0001» | `por_revisar`: no tiene importe |

Después, en el chat: «¿Llegó algún comprobante que no esté en el ERP?». El agente responde sin importes.

## Extractos en PDF (ruta `extractos`)

Los PDF están en `datos/pdf-prueba/`; se vuelven a crear con `uv run python datos/pdf-prueba/generar.py`. Se envían como el correo 1, desde un remitente permitido y con la etiqueta `Finanzas-Prueba`, o se suben a la carpeta Entrada. El nombre dice la cuenta (corriente).

| # | Asunto | Adjunto | Qué debe pasar |
|---|---|---|---|
| 8 | Extracto de la cuenta corriente, diciembre | `extracto-corriente-diciembre.pdf` | Banco con reglas fijas y saldos que cuadran: llega el correo para aprobar la copia, como con un CSV |
| 9 | Extracto de la cuenta corriente (no cuadra) | `extracto-corriente-no-cuadra.pdf` | `control_diferencia`: la fila 3 no encadena. No llega a la copia; llega un aviso con el motivo |
| 10 | Extracto de otro banco | `extracto-corriente-otro-banco.pdf` | `formato_desconocido`: llega un aviso. En el chat, «lee el extracto p-… con el modelo»: pide permiso, transcribe y el control decide |

Si el correo 8 llega mientras otra copia espera aprobación, responde `espera_turno`: se decide la otra y se reenvía.
