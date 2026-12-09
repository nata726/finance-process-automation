# Guía para la sesión de observación con Daniel

**Estado:** borrador
**Fecha:** miércoles 2026-12-09, 15:00. Se adelantó: en la reunión de arranque se había planteado para el 2026-12-10 a las 8:00 [01:01:00]. Ver [P-02](../01-contexto/preguntas-abiertas.md).
**Se graba**, con el consentimiento de Daniel (ver «Grabación»).
**Fase de la metodología:** 1, entendimiento ([metodología](../00-metodologia.md)).

## Objetivo

Entender cómo hace hoy Daniel su trabajo manual, con detalle suficiente para modelarlo después. Durante la sesión **no se proponen soluciones**: el objetivo es describir y medir.

## Antes de la sesión

- [ ] Confirmar con Daniel la forma: presencial o con pantalla compartida.
- [ ] Probar antes que la grabación capta bien el audio y, si se puede, la pantalla.
- [ ] Preguntarle si hoy tiene entregas pendientes, para no estorbarlas. El inventario se entrega los lunes y el flujo de caja los martes; hoy es miércoles.
- [ ] Pedirle los correos de tareas que le envió Miki los últimos días (encargo A2) y leerlos antes, para saber qué preguntar.
- [ ] Explicarle en dos frases qué se va a hacer y para qué: observar para entender, no para evaluarlo.
- [ ] Acordar con él las reglas para las notas (abajo).
- [ ] Llevar la plantilla de captura (una copia por tarea) y algo para medir tiempos.
- [ ] Repasar el [inventario de tareas](inventario-de-tareas.md) para reconocer cada tarea cuando aparezca.

## Grabación

La grabación permite volver sobre los detalles y citar cada hallazgo con su marca de tiempo. Pero va a contener cifras y datos personales, así que se trata como **fuente confidencial**.

1. **Consentimiento al empezar.** Antes de grabar se le pregunta a Daniel si está de acuerdo y se le explica:
   - para qué se graba: documentar su proceso, no evaluarlo;
   - quién tiene acceso: solo Natalia, y Daniel si la quiere;
   - dónde se guarda: en el equipo de Natalia, fuera de cualquier repositorio.

   Su respuesta queda en la misma grabación. Si no acepta, se trabaja solo con notas.
2. **Pausas.** Si aparece algo especialmente sensible (por ejemplo, cuentas personales de los socios), se ofrece pausar la grabación o saltarlo.
3. **Herramienta.** Usar la misma con la que se transcribió la reunión de arranque. Qué datos pueden pasar por servicios externos sigue pendiente de confirmar con Miki ([P-03](../01-contexto/preguntas-abiertas.md)).
4. **Dónde se guarda.** La grabación y su transcripción van a `fuentes/`, nunca a `docs/` ni a un repositorio.
5. **Qué pasa a la documentación.** Solo lo que describe el proceso, sin cifras, citado por marca de tiempo.

## Durante la sesión

Método que propuso Miki [01:01:00]:

1. Daniel trabaja como siempre y comparte pantalla. Natalia observa y anota **sin interrumpir**.
2. Las preguntas se anotan y se hacen en las pausas naturales o al final.
3. Se anota la hora de inicio y de fin de cada tarea, y las interrupciones y esperas. Eso da la **línea base**. Gracias a la grabación no hace falta escribirlo todo: basta con esas horas y una marca breve en cada momento clave, para encontrarlo después en la transcripción.
4. Cada vez que Daniel decide algo a criterio propio (cómo clasifica un gasto, qué considera raro, qué cifra ajusta), se anota **qué decidió y por qué**. Esas decisiones son la materia prima del modelo de reglas.
5. Se anotan los artefactos que usa (archivos, hojas, pestañas, correos, sistemas), para pedírselos después.

## Reglas de confidencialidad para las notas

Las cifras de la empresa son confidenciales incluso dentro de ella ([D1](../01-contexto/2026-12-09-reunion-arranque.md)).

- **No se anotan montos, saldos ni cifras financieras.** Se usan marcadores: «monto», «saldo de la cuenta A».
- **No se anotan números de cuenta, de tarjeta ni credenciales.** Las tarjetas se identifican por su titular.
- **Capturas de pantalla:** solo con permiso de Daniel y sin cifras visibles. Si hace falta alguna con cifras, se guarda fuera de esta carpeta y nunca en un repositorio.
- Las notas se limpian de cifras antes de pasarlas a esta documentación, en `docs/02-entendimiento/sesiones/`.
- La grabación y su transcripción contienen cifras: se guardan solo en `fuentes/` (ver «Grabación»).

## Plantilla de captura (una por tarea)

```markdown
### Tarea: <nombre>   (ID del inventario, si existe: T_)

- Qué la dispara: (correo de Miki, día de la semana, llegada de un dato, pedido puntual…)
- Pasos, en orden y con la herramienta de cada uno:
  1.
  2.
- Fuentes de datos: (archivo, hoja, sistema, banco, correo, persona)
- Resultado: (qué produce y en qué formato)
- A quién se entrega y por qué canal:
- Frecuencia:
- Tiempo medido: inicio __:__ · fin __:__ · total ___ · interrupciones ___
- Esperas o dependencias de otras personas:
- Errores, correcciones o retrabajo que se vieron:
- Decisiones a criterio de Daniel, y por qué las toma así:
- Datos sensibles que intervienen:
- Lo que más le pesa de esta tarea (en palabras de Daniel):
- «Con un clic»: cómo se vería resuelta (en palabras de Daniel):
- Ideas de automatización (solo anotarlas; no se proponen en la sesión):
```

## Preguntas para las pausas o el cierre

**Generales**
- ¿Qué haces que no está en esta lista de tareas?
- ¿Qué parte de tu trabajo no querrías automatizar? ¿Por qué?
- ¿Qué no puede fallar nunca?
- ¿Qué tarea te quita más tiempo para el valor que entrega?

**T1 — Inventario**
- ¿Qué significa «cerrar el inventario»? ¿Qué inventario es (equipos, drones, insumos)?
- ¿De dónde salen los datos y qué contiene el informe de los lunes?

**T2 — Flujo de caja**
- ¿Qué fuentes alimentan el flujo de caja?
- ¿Dónde están las lógicas y cómo las mantienes?
- ¿Qué cambia de una semana a otra?
- ¿Qué pedidos puntuales llegan y con qué plazo?

**T3 — Plan de negocio**
- ¿Cuándo se hace?
- ¿Usa las mismas lógicas que el flujo de caja?

**T4 — Registro en Excel**
- ¿Cada cuánto descargas los movimientos y de qué cuentas?
- ¿Cómo decides la categoría, la subcategoría y el PO?

**T5 — Anomalías**
- ¿Qué revisas cada día?
- ¿Qué consideras una anomalía y qué haces cuando encuentras una?

**T6 — Millas**
- ¿Cómo verificas hoy las millas?
- ¿Qué programas son y quién tiene acceso a ellos?
- ¿Cómo separas lo de la empresa de lo personal?

**T7 — Facturas**
- ¿Cuántas facturas persigues en una semana normal, a quién y por qué medio?
- ¿Qué hace tu flujo de Expedia y dónde falla?

**T8 — Históricos**
- ¿Qué hojas existen (2024–2026), dónde están y quién las mantiene?

## Al cerrar el día

Método de Miki [01:01:00]: al final del día se sale con un plan, y al día siguiente se le propone a Daniel cómo hacer cada cosa.

1. Guardar la grabación y su transcripción en `fuentes/`, por ejemplo `fuentes/2026-12-09-observacion-daniel-grabacion.*` y `fuentes/2026-12-09-observacion-daniel-transcripcion.*`.
2. Analizar la transcripción y pasar las notas, ya sin cifras, a `docs/02-entendimiento/sesiones/2026-12-09-observacion.md`, citando las marcas de tiempo de la grabación.
3. Actualizar el [inventario de tareas](inventario-de-tareas.md) con lo confirmado, lo corregido y lo nuevo.
4. Primera priorización con los [criterios](../03-restricciones-y-riesgos/restricciones-y-criterios.md) y la línea base medida.
5. Al día siguiente, revisar con Daniel que la descripción de cada tarea sea correcta. Esa es la condición para salir de la fase 1.
6. Registrar la sesión y las validaciones en la [bitácora](../00-bitacora.md).
