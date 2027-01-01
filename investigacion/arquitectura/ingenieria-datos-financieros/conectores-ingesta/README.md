---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · ingesta de datos financieros
---

# Del origen al corte de recibos · IFCORE-619

[Ingeniería financiera](../README.md) · [Base central](../base-central/README.md) · [Entradas paso a paso](01-entradas.md) · [Carga y recuperación](02-carga.md) · [Prueba y bitácora](03-prueba.md)

**Qué resuelve**. Para explicar un pendiente, Finanzas debe poder volver al gasto, a la fila del reporte del Project Manager y, cuando corresponda, a la factura respaldada. Si el gasto aparece en los tres lugares con el mismo importe, sigue siendo un solo cargo. La entrega en Drive acredita la entrega. El estado de pendiente lo determina el ERP a la hora del corte.

```mermaid
flowchart TD
    M["ERP · páginas de Finanzas por organización"] --> R["Lector de gastos y control de páginas"]
    D["Project Manager · Missing Receipts con detalle"] --> X["Lector del reporte y referencia de fila"]
    A["Ficha 8 · registro de Adobe y decisión vigente"] --> V["Evidencia por factura y cargo"]
    R --> P["P1 · mismo alcance y tres manifiestos"]
    X --> P
    V --> P
    P --> B["Bronze · referencias de origen y huella"]
    B --> S["Silver · cargos y relaciones"]
    S --> C{"Q01 a Q06 y revisión humana"}
    C -->|Pendiente| E["Excepciones · conservar último cierre"]
    C -->|Sello autorizado| G["Gold · recibos por titular"]
    G --> Q["Power Query y Excel"]
    I["QuickBooks · API por compañía"] --> J["Catálogo y mayor por cuenta"]
    J --> K["P2 · recuento contable separado"]
```

## Estado y responsables

| Frente | Confirmado en esta entrega | Para pasar a datos reales |
|---|---|---|
| ERP por MCP | Conversión propuesta de páginas, lector del proyecto y validación de cobertura con entradas simuladas | Tecnología confirma el contrato de Finanzas, organización, lectura de servicio, corte estable y sentido de los movimientos |
| Adobe | Se consumen salidas del registro y de cruces. El ensayo usa registros temporales | La ficha 8 proporciona una lectura coherente de cuentas, comprobantes validados, entrega y vínculos vigentes |
| Excel | Se leyó un XLSX ficticio de detalle | El Project Manager valida plantilla, periodo, hora, moneda, signo, responsables y totales originales |
| QuickBooks | Se ejecutó el lector del proyecto con transporte simulado. Destino independiente por ID de cuenta | Finanzas valida compañía, catálogo y cobertura del mayor en el entorno autorizado |
| Base | [Adaptadores](adaptadores.py) y [extensión SQL](sql/01-ingesta.sql) ejecutados en memoria con el modelo existente | P-69 define alojamiento. Faltan orquestación operativa, permisos separados y ensayo de recuperación |

## Límite con la ficha 8

La ficha 8 mantiene cuentas, navegador, acceso, verificación, descargas, memoria, intentos, Drive y seguimiento. Este trabajo empieza en sus salidas. No programa otra ejecución ni usa buzones, claves, sesiones, PDF o carpetas reales. Un error de ingesta se reproduce desde el lote conservado. Una ausencia documental se comunica al responsable de la ficha con la referencia del caso.

**Decisión de diseño**. Una carga de P1 entrega tres fuentes juntas. Una carga contable se puede repetir o demorar sin bloquear P1. El único punto de escritura propuesto es la base central. Excel y el agente consultan vistas autorizadas. La [operación de publicación](../base-central/02-operacion.md) sigue separada de la recepción. Los archivos de esta carpeta son una referencia ejecutable de investigación, sin despliegue ni programación automática.
