---
tipo: prueba-de-concepto
estado: borrador
fecha: 2026-12-16
vigencia: respaldo
---

# Resultados y límites

> **Vigencia (2026-12-23).** Queda de respaldo. Propone seguir con la categorización (T4), que está en pausa; hoy manda el [orden del correo del Gerente](../../00-inicio.md).

**Estado:** borrador · **Fecha:** 2026-12-16 · **Datos:** ficticios

## El ensayo

Se encendió el agente y se dejó trabajar. Nadie inició los ciclos: solo se simuló lo que pasaría alrededor, es decir, llegan correos, una persona cambia el modo y el equipo se apaga.

| Hora | Qué pasó | Qué hizo |
|---|---|---|
| 12:02:43 | Se despierta solo. No hay extracto | Sigue los casos abiertos |
| 12:03:43 | Llega el extracto, en modo sombra | Propone 10 y no escribe |
| 12:04:43 | Se corta a la fuerza, ya en modo copia | Había escrito 10, sin registrarlos |
| 12:05:50 | Vuelve, revisa y continúa | Cuenta los 10 y no los repite |
| 12:06:50 | No hay nada nuevo | Lo dice y no repite |
| 12:07:50 | Llega un correo falso | Lo aparta; la copia no cambia |

- El registro quedó íntegro, con cinco ciclos encadenados. Al detenerlo no quedó ningún proceso encendido.
- Para ensayar corrió una vez por minuto. El horario diario de las 7:00 no se ha esperado.
- Se repite con `./agente.sh ensayar`, desde el [laboratorio](../../../laboratorio/finanzas/README.md).
- 285 pruebas automáticas pasan. Cubren las reglas de categorización, el correo, la bandeja, el servidor de consulta y la instalación.

**Un error que encontró el ensayo.** En la primera corrida, el corte llegó justo después de escribir la copia. Nada se duplicó, pero el registro no contaba lo que escribió el ciclo cortado. Se corrigió, se agregó una prueba y el ensayo se repitió.

## Qué modelo leería una página

El ciclo no usa un modelo. Para leer texto sin formato fijo se probaron dos, con cinco páginas inventadas y 110 movimientos. Se midió si la fecha, la ruta y las millas eran correctas. — Explícito (ensayo del 2026-12-16)

| Opción | Datos correctos | Observación |
|---|---|---|
| Modelo local de 9 mil millones de parámetros | 52 de 110 | Obedeció una orden escondida en dos páginas |
| Modelo económico en la nube | 110 de 110 | No inventó filas. Usarlo con datos reales depende de P-03 |

Es una sola prueba, con un solo texto de petición. Falta repetirla con páginas reales.

## Costo

**El modelo es la parte pequeña. Pesan el equipo siempre encendido y las horas de las personas.** — Inferido

| Componente | Qué se sabe | Quién completa el dato |
|---|---|---|
| Modelo en el ciclo diario | Ninguno: es código | — |
| Conversar con el agente | Opcional. Depende del modelo y del uso | Natalia |
| Consulta desde el proyecto de Daniel | Dentro de su plan; consumo por medir | Daniel |
| Equipo siempre encendido | La prueba usa uno que ya existe. Para operar, un equipo dedicado o un servidor | Fabián |
| Buzón dedicado | Depende del proveedor de correo de la empresa | Fabián y Miki |
| Respaldos y monitoreo | Sin estimar | Fabián |
| Revisión y correcciones | Se miden en la prueba en sombra | Daniel |
| Mantenimiento e instalación | Sin estimar | Fabián y Natalia |

**Cuándo compensa.** Cuando los minutos que ahorra por semana superan la suma de revisarlo, corregirlo, mantenerlo y la parte de la instalación. Hoy no se puede afirmar que ahorre: no se ha medido cuánto tarda cada tarea (P-09).

Los precios y el cálculo están en una hoja aparte, fuera del repositorio. No se afirma que reemplace ninguna suscripción: no se conoce el plan actual ni su uso.

## Límites

- Las reglas son inventadas y nadie de Finanzas las ha validado.
- El libro lo generó el programa. Falta probar uno hecho en Excel y comprobar que las fórmulas se recalculan.
- El correo, el portal y el ERP son ficticios.
- El servidor de consulta se probó con un cliente MCP, no todavía con el proyecto de registro de Daniel.
- No se enciende solo al reiniciar el equipo.
- El computador del ensayo está configurado para dormirse tras un minuto sin uso, también enchufado. Dormido, el ciclo no corre a su hora.
- No se ha probado en un servidor Linux.
- El archivo de decisiones no comprueba quién lo escribió.
- El aislamiento sirve para ensayar, no para operar.
- Falta que otra persona revise el código.

## Riesgos

| Riesgo | Qué se propone |
|---|---|
| **Dos herramientas escribiendo.** Daniel ya categoriza con la suya | Elegir una sola que escriba. La otra, en modo sombra, sirve para comparar |
| Reglas distintas a las que usa Daniel | Comparar en sombra los mismos lotes antes de escribir |
| Que nadie note que el agente está apagado | La lectura diaria avisa si no hay ciclos nuevos |
| Que el registro guarde datos sensibles | Definir dónde vive, quién lo lee y cuánto se conserva |

## Decisiones pendientes

| Persona | Decisión |
|---|---|
| **Daniel** | Compartir las reglas (P-34) y el Excel (P-27); cuánto tarda hoy cada tarea (P-09); elegir la hora; decir si el registro le sirve |
| **Miki** | Qué datos se pueden usar (P-03), el buzón dedicado (P-11, P-30) y qué herramienta escribe |
| **Fabián** | Acceso de lectura al MCP (P-05, P-20), equipo donde corre y quién lo mantiene; qué ruta se elige (P-40) |

**Siguiente paso propuesto:** correr en modo sombra la categorización de un lote que Daniel ya haya resuelto y comparar. Necesita sus reglas, una copia del Excel y la autorización de Miki.
