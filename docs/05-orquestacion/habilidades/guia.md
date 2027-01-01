---
tipo: guia
estado: borrador
fecha: 2026-12-31
vigencia: vigente
---

# Cómo crear y probar una habilidad

Adapta a este agente las guías públicas del formato ([qué se tomó de cada una](repositorio.md)) y suma las reglas del proyecto.

## Cuándo vale la pena

| Situación | Qué se hace |
|---|---|
| Un trabajo de varios pasos que se repite y tiene un orden que importa | Habilidad |
| El agente se equivoca en algo que no puede saber solo: un dato que engaña, un orden propio del equipo | Habilidad, o una regla más en la que ya existe |
| Otra habilidad ya cubre la mitad | Se amplía esa. Dos sobre lo mismo confunden |
| Un dato suelto o una preferencia de una línea | Lección, en `/memories/propuestas/` |
| Una regla que protege: claves, permisos, no borrar | `agente.md`, que se lee siempre |
| El agente ya lo hace bien sin que se lo digan | Nada |
| Falta la herramienta, la fuente o la decisión | Primero eso. Una guía no reemplaza lo que no existe |

## Antes de escribir

1. **Un caso real.** Una conversación, una corrección o un fallo, con su fecha. Sin eso, sale una guía genérica.
2. **Las herramientas que usará**, que ya deben existir. La lista está en [la orquestación del agente](../orquestacion-del-agente.md).
3. **Con qué habilidad se puede confundir** y dónde termina cada una.

## Cómo se escribe

**La descripción es lo más importante.** El agente decide con ella si abre la guía; lo demás no lo ve hasta abrirla.

- Empieza por lo que hace y sigue con «Úsala cuando…».
- Usa las palabras de la persona, no las del código: «¿qué falta hoy?», no «consultar pendientes».
- Dice los casos en que no se nombra el tema: «aunque no mencionen Drive».
- Tiene entre 40 y 1.024 caracteres.

**El cuerpo:**

- **Pasos en orden, con un camino por defecto.** Las excepciones van aparte. Un menú de opciones iguales hace dudar.
- **Los tropiezos conocidos valen más que los consejos generales.** Por ejemplo: `pendientes_de_drive` también cuenta facturas antiguas.
- **Se explica el porqué** cuando no es obvio: así el agente acierta en casos que la guía no previó.
- **Más detalle donde equivocarse cuesta** (entrar a una cuenta, subir un archivo) y más libertad donde no.
- **Cada regla con su fuente y su etiqueta:** Explícito, Inferido o Por confirmar.
- **Corta.** Si quitar una línea no cambia lo que haría el agente, sobra. El límite es de 500 líneas; las de hoy no pasan de 140.
- **Solo el `SKILL.md`.** El formato permite programas, pero este agente no puede ejecutarlos.

Lo que exige el proyecto (secciones, estado, sin cifras ni correos) está en [las reglas de la carpeta](../../../agente/instrucciones/skills/README.md#cómo-escribir-una).

## Cómo se prueba

### 1. La forma, sin el agente

```bash
cd agente
make habilidades     # los borradores del agente: qué les falta
make pruebas         # las que están en la carpeta
```

### 2. Que se abra cuando toca

Se escriben las preguntas **antes** de probar:

| Tipo | Cuántas | Ejemplo, para la revisión de la mañana |
|---|---|---|
| Deben abrirla | 2 o 3, dichas de formas distintas | «¿qué falta hoy?», «¿qué tengo pendiente?» |
| Parecidas que **no** deben abrirla | 2 o 3 | «¿qué falta en Drive?», «¿qué falló hoy?» |

Las parecidas son las que más enseñan. Una pregunta sin relación no prueba nada.

1. Si cambió `agente.md` u otro texto fijo, se reinicia: `make apagar-real` y `make real`.
2. Se abre una conversación **nueva** con `make conversar`. Las anteriores no ven la habilidad.
3. Se hacen las preguntas. Las pruebas no deben entrar a una cuenta ni subir nada, salvo que eso sea lo que se prueba y la responsable lo haya pedido.
4. En la hoja de la sesión se mira qué `SKILL.md` abrió en cada una.

El agente no responde siempre igual. Si una pregunta importa mucho, se repite tres veces y debe acertar en la mayoría.

### 3. Que la respuesta sea cierta

Abrir la guía correcta no basta. Se contrasta lo que dijo con el registro: cuentas, fechas, motivos. Cada acierto lleva su evidencia; «se ve bien» no cuenta.

### 4. Si falla

| Qué pasó | Qué se ajusta |
|---|---|
| No la abrió | La descripción: le falta una forma de pedirlo. Se agrega la idea general, no la frase exacta que falló |
| La abrió cuando no tocaba | El límite: «No la uses para…» y a cuál ir |
| La abrió y no siguió un paso | El paso es ambiguo o hay demasiados |
| La siguió y dio un dato que confunde | Falta un tropiezo conocido en las reglas |

Después se repiten **todas** las preguntas, no solo la que falló.

## Al terminar

- [ ] La carpeta tiene su `SKILL.md` y una fila en [`skills/README.md`](../../../agente/instrucciones/skills/README.md).
- [ ] `agente.md` la nombra en una línea.
- [ ] `test_skills.py` la espera, y hay una prueba para la regla que más importa.
- [ ] Tiene su ficha en el [registro](registro.md), con las preguntas y lo que pasó.
- [ ] La decisión está en la [bitácora](../../00-bitacora.md).
- [ ] La responsable aprobó el cambio antes de guardarlo.
