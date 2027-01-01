---
tipo: diseno
estado: borrador
fecha: 2026-12-29
vigencia: vigente
---

# 5. Recorrido de Adobe a Excel

**Estado:** borrador · **Fecha:** 2026-12-29 · **Validación:** pendiente del Project Manager y de Tecnología

Cómo llega una factura de Adobe hasta un libro de Excel, qué parte ya existe y qué falta. Parte de un diagrama de cuatro prioridades que entregó la responsable del proyecto el 2026-12-29: extraer, conectar con Excel, centralizar y distribuir con Microsoft.

**Para qué sirve esta prueba:** demuestra que el recorrido funciona. Adobe cubre solo una parte de los gastos de TI y aporta soportes para recibos; no responde por sí solo ninguna pregunta de la Gerencia. El [recuento de recibos](../../procesos/1-recibos-pendientes/datos-y-recorrido.md) sigue siendo el primer reporte.

## El recorrido

```mermaid
flowchart TB
    pedir["Pedir la descarga"] --> agente["Agente entra a Adobe"]
    agente --> entra{"¿Pudo entrar?"}
    entra -->|"No"| persona["Una persona revisa"]
    persona -->|"Pide otra vez"| pedir
    entra -->|"Sí"| validar["Leer y validar cada PDF"]
    validar --> registro["Registro SQLite"]
    registro -->|"Sube lo pendiente"| drive["Drive de Finanzas"]
    drive -->|"Devuelve el enlace"| registro
    registro --> control{"¿Pasa los controles?"}
    control -->|"No"| fallo["Anotar fallo y conservar anterior"]
    control -->|"Sí"| archivo["Archivo propio de Adobe"]
    archivo -.->|"Por probar"| consulta["Power Query"]
    consulta --> libro["Excel para revisar"]
```

## Qué existe y qué falta

| Paso | Estado | Evidencia |
|---|---|---|
| Entrar, descargar, validar y registrar | Construido | Probado con cuentas reales autorizadas |
| Subir a Drive y guardar el enlace | Construido | Ocurre después de validar y registrar, no antes |
| Publicar el archivo al terminar la descarga | Construido el 2026-12-29 | Probado con datos ficticios. Está apagado hasta que se configure la carpeta de salida |
| Anotar si se publicó, no cambió o se bloqueó | Construido el 2026-12-29 | Queda en el resumen de cada trabajo. Probado con datos ficticios |
| Mostrar el nombre de cada cuenta | Construido el 2026-12-29 | Archivo local aparte, con el nombre enmascarado |
| Abrir y actualizar en Excel | **Por probar** | Las consultas están listas para pegar; Excel aún no las ha ejecutado |
| Descarga programada | Pendiente | Falta decidir quién lleva el calendario |

El código está en [`integraciones/cuentas/correr.py`](../../../agente/integraciones/cuentas/correr.py), [`servicio/facturas.py`](../../../agente/servicio/facturas.py) y [`procesos/analitica/`](../../../agente/procesos/analitica/README.md).

## Qué pasa si algo falla

| Situación | Resultado |
|---|---|
| No hay facturas nuevas | «Sin cambios». El archivo no se reescribe |
| Una factura no cuadra | «Bloqueado», con el motivo. Excel conserva el corte anterior completo |
| Falla la publicación | La descarga queda terminada y las facturas, guardadas |
| La descarga no termina | No se publica nada |
| El código no llega a tiempo o se reinicia el servicio | Hay que pedir la descarga otra vez |

**Límite conocido:** una sola factura por revisar detiene la publicación de todas las cuentas. Es seguro, pero puede dejar el libro atrasado. Publicar por cuenta queda para una etapa posterior.

## Ajustes al diagrama original

1. **Un archivo por reporte.** El de Adobe tiene sus propias columnas; recibos, inventario y los demás no caben en él.
2. **El ERP y QuickBooks son fuentes propias.** Sus datos se consultan en vivo, según indicó la responsable del proyecto el 2026-12-29.
3. **La fuente común se busca primero en el ERP** ([decisión del 28 de diciembre](../../00-decisiones.md)). Una base propia solo si el ERP no alcanza.
4. **El segundo reporte no es la categorización:** es lo que falta categorizar en QuickBooks.
5. **Una persona valida.** El Project Manager revisa las dudas y confirma los resultados.
6. **El reporte final no depende de Excel abierto.** El libro sirve para revisar.
7. **SharePoint sería una ubicación más.** Hoy los archivos van a Drive. Se decide con Tecnología, junto con las licencias (P-70).
8. **Un solo calendario.** El supervisor y n8n pueden pedir la descarga; no deben hacerlo los dos.

## Cómo se da por probado

Primero con facturas ficticias y después con el registro real, siguiendo la [guía de Excel](3-excel-y-power-query.md#guía-de-la-prueba-en-excel):

- facturas y totales por moneda iguales a los del corte;
- actualizar dos veces no duplica;
- una factura nueva aparece una sola vez.

Superar la prueba no valida ningún proceso: eso le corresponde al Project Manager.
