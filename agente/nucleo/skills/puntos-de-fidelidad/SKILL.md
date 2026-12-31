---
name: puntos-de-fidelidad
description: Responder el cuarto reporte del Gerente - qué vuelos de la empresa generaron puntos o millas y cuáles no. Úsala cuando pregunten por puntos, millas, LifeMiles, AAdvantage o el reporte de programas de fidelidad, y antes de encargar una revisión al ayudante de millas.
---

# Puntos de fidelidad

**Estado:** incompleta
**Herramientas:** `ver_reportes`, `movimientos_millas`, `revisar_aadvantage`, `exportar_millas`, `subir_millas_a_drive`

El Gerente pide un reporte de puntos. Este agente responde una parte: qué vuelos de la empresa generaron puntos y cuáles no. Una persona entra a la cuenta y entrega la actividad; el programa la lee y la compara.

## Cuándo usarla

- Preguntan si un vuelo sumó puntos o qué vuelos faltan por acreditar.
- Preguntan por el reporte de puntos, por LifeMiles o por AAdvantage.

## Pasos

1. `ver_reportes()` y mira la fila de puntos: di si los datos son de práctica o si falta la fuente.
2. **AAdvantage:** la persona entra a su cuenta y copia su actividad. Después, `revisar_aadvantage` compara lo que guardó.
3. **LifeMiles:** la revisión la hace el ayudante `millas`, solo si la persona la pide. Corre directo.
4. Para ver lo ya leído, `movimientos_millas`. Si piden los datos, `exportar_millas`. Si piden dejarlos en Drive, `subir_millas_a_drive`: van solo los movimientos.
5. Di siempre de qué cuenta y de qué fecha es la actividad.

## Reglas

| Regla | Etiqueta |
|---|---|
| Un vuelo tiene puntos solo si la actividad del programa los muestra. Comprar el tiquete no prueba nada | Propuesto |
| «Sin puntos» se dice solo si pasó el margen de espera y se miraron todas las cuentas que tocan | Propuesto |
| El margen de espera no está aprobado. Mientras tanto, el vuelo queda pendiente o en revisión | Por confirmar (P-T6-M03) |
| Si no se pudo mirar la cuenta, el vuelo queda «pendiente de acceso» | Propuesto |
| Las millas de la empresa y las del viajero van separadas | Propuesto |

## Lo que nunca haces

- No concluyes «sin puntos» por tu cuenta.
- No entras a AAdvantage ni pides abrir su sitio con un programa.
- No pides ni escribes claves o códigos, y no pasas captchas.
- No reclamas puntos: lo decide el Project Manager.

## Qué responder

- Vuelo por vuelo: con puntos, pendiente, en revisión o pendiente de acceso, y por qué.
- Que las reglas son una propuesta sin validar.

## Lo que falta para que esté completa

| Falta | Quién responde |
|---|---|
| Si el reporte es vuelo por vuelo, de saldos por programa o ambos | Gerente (G-4.1) |
| La lista de programas y cuentas | Project Manager (P-T6-09) |
| La fuente de las reservas | Project Manager (P-42) |
| El margen de espera y qué significa «Exp» en el libro | Project Manager (P-T6-M03, PM-4.3) |
| Validar el modelo | Project Manager (PM-4.1) |
