---
fecha: '2026-12-10'
tipo: modelo
estado: borrador
tarea: T4
validacion: pendiente
modelo: proceso
vigencia: respaldo
---

# T4 borrador del proceso actual

## Proceso actual documentado

| Paso | Responsable o soporte | Acción y resultado | Fuente | Etiqueta |
| --- | --- | --- | --- | --- |
| P-1 | Daniel | Descarga CSV bancarios y los deja en una carpeta identificada | [S 09:49], [S 10:48] | Explícito |
| P-2 | Daniel | Inicia el proyecto de su asistente | [S 11:02] | Explícito |
| P-3 | Flujo actual del asistente | Revisa la carpeta y selecciona el CSV sin marca de procesado | [S 11:35] | Explícito |
| P-4 | Flujo actual del asistente; Excel como soporte | Abre el Excel y consulta la última fecha de contabilización de las pestañas de cuenta corriente y tarjetas | [S 11:55–12:13] | Explícito |
| P-5 | Flujo actual del asistente; Excel como soporte | Agrega las transacciones posteriores al corte de cada pestaña | [S 12:13] | Explícito |
| P-6 | Flujo actual del asistente | Busca la descripción en el historial y repite categoría/subcategoría cuando existe el antecedente descrito | [S 12:34–12:49] | Explícito |
| P-7 | Flujo actual del asistente; Excel como soporte | Marca en naranja las nuevas transacciones que categorizó | [S 13:27] | Explícito |
| P-8 | Daniel | Revisa las nuevas y corrige las categorizaciones erróneas | [S 13:43], [S 16:17–16:46] | Explícito |

## Diagrama con carriles

Inferido: representación de los ocho pasos anteriores; el carril Excel representa el soporte de datos, no un actor que decide. Las conexiones a Excel indican lectura/escritura; no añaden pasos ni mecanismos de implementación.

```mermaid
flowchart TB
    subgraph daniel ["Daniel"]
        d1["P-1 Descargar y ubicar CSV [S 09:49] [S 10:48]"]
        d2["P-2 Iniciar el proyecto [S 11:02]"]
        d8["P-8 Revisar y corregir [S 13:43] [S 16:17–16:46]"]
    end
    subgraph flujo ["Flujo actual del asistente"]
        a3["P-3 Seleccionar CSV nuevo [S 11:35]"]
        a4["P-4 Consultar fechas de corte [S 11:55–12:13]"]
        a5["P-5 Agregar posteriores [S 12:13]"]
        a6["P-6 Categorizar por historial [S 12:34–12:49]"]
        a7["P-7 Marcar naranja [S 13:27]"]
    end
    subgraph excel ["Excel"]
        historial["Historial y cortes por pestaña [S 11:55–12:13] [S 12:34–12:49]"]
        actualizado["Pestañas actualizadas y marcas [S 12:13] [S 13:27]"]
        corregido["Resultado revisado [S 13:43] [S 16:17–16:46]"]
    end
    d1 --> d2 --> a3 --> a4 --> a5 --> a6 --> a7 --> d8
    a4 -.->|"Consulta"| historial
    historial -.->|"Antecedentes"| a6
    a5 -.->|"Agrega"| actualizado
    a7 -.->|"Marca"| actualizado
    d8 -.->|"Corrige"| corregido
```

## Límites y resultado

| Elemento | Descripción | Fuente | Etiqueta |
| --- | --- | --- | --- |
| Frecuencia y disparador | No se documentó periodicidad | Sección T4 de la nota; sin marca propia | Por confirmar |
| Resultado dependiente | Las pestañas alimentan pérdidas y ganancias, panel, previsión de caja e informe | [S 15:06–15:28] | Explícito |
| Preferencia futura | Categorizar y revisar en ERP, exportar al Excel | [S 14:29–14:48], [S 10:24], [S 14:48], [S 15:37] | Explícito; fuera del diagrama actual |
| Reglas exactas | Archivos MD y blueprints pendientes; no se supone su contenido | [S 50:29–51:07], [S 51:48–52:13], levantamiento | Por confirmar |

No se añaden programación, inicio de sesión bancario ni pasos automáticos nuevos.

## Fuentes y alcance

[S] remite a la [nota de observación](../../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md); se conservan sus marcas de tiempo. El [levantamiento](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md) aporta el alcance y los faltantes; la [metodología](../../../docs/00-metodologia.md) define la forma del modelo. Son documentos de trabajo: este borrador no acredita validación de Daniel.

Ver [pedido](../pedidos/2026-12-10-modelo-T4-categorizacion.md), [borradores de T4](t4-borradores.md) y [tablero](../../tablero.base). Los cambios de documentación se proponen en [el registro existente](../../pendientes-para-documentacion.md).
