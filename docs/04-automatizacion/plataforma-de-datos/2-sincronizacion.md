---
tipo: diseno
estado: propuesto
fecha: 2026-12-29
vigencia: vigente
---

# Sincronización

**Estado:** propuesto · **Fecha:** 2026-12-29 · Parte de la [plataforma de datos](README.md)

Cómo entra un dato, cómo se repite sin duplicar, qué pasa si falla y cómo se respeta lo que corrigió una persona.

## El recorrido de un lote

```mermaid
flowchart TB
    inicio["Llega la hora programada"]
    extraer["Extraer una cuenta"]
    registrar["Registrar el lote original"]
    valida{"¿Estructura e identidad correctas?"}
    excepcion["Abrir excepción y conservar el último corte"]
    normalizar["Normalizar y comparar"]
    cuadra{"¿Cuadran filas y totales?"}
    cobertura{"¿Llegaron todas las cuentas?"}
    parcial["Rotular el corte como parcial"]
    publicar["Publicar el corte"]
    vistas["Actualizar las vistas"]
    reporte["Generar el reporte"]
    inicio --> extraer
    extraer --> registrar
    registrar --> valida
    valida -->|"No"| excepcion
    valida -->|"Sí"| normalizar
    normalizar --> cuadra
    cuadra -->|"No"| excepcion
    cuadra -->|"Sí"| cobertura
    cobertura -->|"No"| parcial
    parcial --> publicar
    cobertura -->|"Sí"| publicar
    publicar --> vistas
    vistas --> reporte
```

**El control de filas y totales** compara, por moneda, lo que llegó con lo que quedó después de normalizar. También cuenta las filas antes y después de cada unión: si aumentan, algo se duplicó.

La propuesta no publica nada si falta información. Aquí se separan dos casos, porque QuickBooks tiene avisos de conexión con frecuencia y con esa regla el reporte podría no salir:

| Caso | Qué se hace |
|---|---|
| **Lote dañado:** columnas cambiadas, vacío, identidades repetidas o de otra compañía | No se publica. Sigue el último corte válido, con su fecha |
| **Cobertura parcial:** una cuenta o compañía no se pudo leer | Se publica lo leído, rotulado «parcial», con lo que falta a la vista. Un dato viejo nunca se presenta como actual |

Que un proceso admita cortes parciales lo aprueba quien recibe el reporte.

## Cuentas y destinos

Una **corrida** es una cuenta, un proceso y una ventana de tiempo. Si una falla, las demás siguen.

| Fuente | Canal hoy | Canal propuesto | Qué falta |
|---|---|---|---|
| Módulo de gastos | Exportación a mano | Lectura directa del ERP, de solo lectura. Ya responde en desarrollo. Mientras falte el permiso, la exportación | P-74, P-65, P-03 |
| Inventario del ERP | Búsqueda, pocos equipos por consulta | Listado completo, de solo lectura | P-60, P-74 |
| QuickBooks, Pending | Pantalla, con la sesión del Project Manager | Por resolver | P-51 |
| Libros de categorización | Excel en Drive | Copia de solo lectura | PM-1.4, PM-2.2 |
| Amazon Business | Pantalla y PDF | Navegador, solo para leer, como Adobe. Riesgo aceptado el 2026-12-30: sus términos prohíben robots | El usuario (P-59) y la primera corrida real |
| Millas de la empresa | Pantalla, con captcha y código | Una persona entra y entrega la actividad | PM-4.5, TI-4.1 y un suplente |
| Adobe | Navegador, por cuenta | El mismo, ya construido | Dónde corre (P-61) |

El destino de cada documento sale de `core.account_routes`: cuenta, proceso, carpeta o libro autorizado y vigencia. Sin ruta autorizada, no se entrega. Los demás proveedores y plataformas de viaje se añaden cuando su proceso los necesite.

**Frecuencia.** La propuesta sugiere revisiones diarias y semanales. Las fuentes solo respaldan los lunes para QuickBooks. Las demás quedan **Por confirmar**: recibos (G-1.1), inventario (G-3.1) y puntos (P-T6-02).

## Un solo calendario

Hoy hay dos piezas capaces de iniciar la misma descarga: el reloj del flujo de n8n y la agenda del supervisor. El servicio impide dos descargas a la vez, pero no dos en el mismo día. No chocan porque el flujo de n8n está sin publicar.

**Recomendación:** el supervisor lleva el horario y n8n queda para avisos y entregas. Esto **cambia** la recomendación registrada en la contradicción 3 de las [decisiones](../../00-decisiones.md), que deja a n8n como disparador. Decide la responsable del proyecto con Tecnología.

La llave de `automation.jobs` (proceso, cuenta, ventana y revisión) impide el doble trabajo aunque alguien lo inicie dos veces.

## Repetir sin duplicar

| Lo que llega | Qué hace el sistema |
|---|---|
| Un registro nuevo | Lo inserta |
| El mismo, sin cambios | No hace nada |
| El mismo, con cambios | Guarda el nuevo original en `raw.records`, actualiza la fila vigente y conserva el anterior |
| Dos iguales en el mismo lote | Conserva los dos y avisa si no tienen identificador |
| Un registro que ya no viene | Lo marca «no visto en este corte». No lo borra |

En PostgreSQL, `INSERT ... ON CONFLICT DO NOTHING` sirve para reconocer repetidos. `DO UPDATE` reemplaza el valor y no deja historial ([documentación](https://www.postgresql.org/docs/current/sql-insert.html)); por eso el original anterior se conserva aparte.

Lo que cuenta como cambio debe ser un dato de negocio. En el CSV de Adobe, la fecha de descarga entra en el cálculo de la versión. El registro no la cambia al repetir una descarga, pero si se rehace, todas las facturas contarían como «modificadas». Conviene sacarla de ese cálculo.

### Cómo se cumple hoy con las facturas

Construido el 2026-12-30 para Adobe y Amazon, en el registro local. Probado con facturas inventadas; falta la corrida real.

| Regla | Qué hace |
|---|---|
| Una factura es única | Por proveedor y número, o por la huella del PDF. Si dos cuentas ven la misma factura, cuenta una sola vez |
| Ya registrada | No se descarga, aunque la página cambie de idioma. Si el PDF local se borró pero está en Drive, tampoco |
| Descargada y sin subir | Solo se sube |
| Llega con otros datos | Se conserva la primera, la otra queda como versión y va a «Por revisar» |
| Las sumas no cuadran | Se guarda, pero va a «Por revisar» y no suma en el reporte |
| Registrada antes de estas reglas | Se completa leyendo el PDF guardado, sin descargarlo otra vez |

Cada factura pasa por `descargada → leída → en Drive → sincronizada`, o queda `por revisar`, con la fecha de cada paso y su corrida.

**El Excel** es un solo libro, `Facturas.xlsx`, que se rehace después de cada corrida: Cuentas, Facturas, Detalle, Por revisar y Corridas. Antes de reemplazarlo se vuelve a leer y se comprueban la cantidad y el total por moneda. Si algo no coincide, o al registro le faltan facturas que ya estaban, se conserva el anterior.

## Entregar y comprobar

1. Buscar si el archivo ya está en el destino.
2. Entregarlo, si no está.
3. Leerlo de nuevo y comparar la huella.
4. Registrar la entrega en `automation.deliveries`.

Con las facturas ya funciona así: el flujo de n8n busca la huella en la carpeta antes de guardar, y la factura queda «en Drive» solo si la huella coincide.

El último paso importa: ya se perdió un lote que parecía guardado en Drive. La guía lo atribuye, como causa probable, a una resincronización [LLC L182]. Durante el laboratorio los CSV quedan en una carpeta local.

## Correcciones de una persona

```mermaid
flowchart LR
    propone["El sistema propone"]
    revisa["Una persona revisa"]
    guarda["Guardar la decisión con motivo"]
    carga["Llega la siguiente carga"]
    cambia{"¿Cambió la evidencia?"}
    respeta["Mantener la decisión"]
    reabre["Reabrir el caso"]
    propone --> revisa
    revisa --> guarda
    guarda --> carga
    carga --> cambia
    cambia -->|"No"| respeta
    cambia -->|"Sí"| reabre
    reabre --> revisa
```

- Las correcciones se escriben en la hoja `06_Manual_Inputs`, con el valor nuevo, el motivo, el autor y la fecha. El identificador del registro, el campo, el valor anterior y la versión de la evidencia los llena el sistema, para saber después si algo cambió.
- Nunca se escriben junto a una tabla que se actualiza: al cambiar las filas, la nota puede quedar al lado de otro registro.
- **El regreso de Excel a la base no está construido.** Primero se prueba que la nota se conserva; después se diseña la aprobación.
- El patrón ya existe en el lote de categorías: propone, espera la aprobación, comprueba que nada cambió y registra quién aprobó.

## Excepciones

Cada una lleva causa, registro afectado, evidencia, responsable, fecha y resolución.

| Causa | Qué ve el reporte | Responsable |
|---|---|---|
| La fuente no llegó o cambió de formato | Último corte válido, con su fecha | Tecnología |
| Cuenta desconectada | «Sin dato desde» la última descarga | Gerente |
| Pide captcha o código | «Pendiente de acceso» | Persona autorizada o su suplente |
| Varias parejas posibles | «Por revisar», con los candidatos | Project Manager |
| Titular, compañía o proveedor sin resolver | Fila aparte | Project Manager |
| Estado o color desconocido | «Desconocido»; no suma ni resta | Project Manager |
| Falta la fuente real | «Sin fuente». Nunca datos ficticios | Tecnología |

Ante un captcha, un bloqueo o una contraseña rechazada, el sistema se detiene y avisa. No insiste ni lo elude.

## Qué puede hacer sola cada etapa

| Etapa | Autonomía inicial |
|---|---|
| Leer una fuente autorizada | Sola |
| Normalizar, comparar y calcular | Sola |
| Proponer una pareja, categoría o resultado | Sola, marcada como propuesta |
| Confirmar un caso dudoso | Una persona |
| Escribir en el ERP, en QuickBooks o en un libro | No, en esta etapa |
| Enviar el reporte | Una persona lo aprueba |
