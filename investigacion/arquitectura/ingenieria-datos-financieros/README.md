---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: "IFCORE-619 · Proceso 1 · conciliación de recibos por titular"
---

# Ingeniería de datos financieros · 01 Recibos pendientes

[Base central · siete puntos de ingeniería, SQL y pruebas](base-central/README.md) · Referencia de diseño probada con datos ficticios. Alojamiento pendiente de P-69.

[Conectores e ingesta · ERP, Adobe, Excel del Project Manager y QuickBooks](conectores-ingesta/README.md) · Adaptadores, controles y prueba reproducible con datos ficticios.

[PostgreSQL local · instalación y primera ingesta documental](postgresql-local/README.md) · Instancia aislada, verificación de Adobe, recuperación y preparación del corte del Project Manager.

[Excel del Project Manager · ingeniería inversa y modelo relacional](excel-daniel/README.md) · Diccionario de tarjeta y cuenta corriente, control mensual y evidencia de PostgreSQL local.

**Pregunta de Daniel** · ¿Cuántos cargos siguen sin recibo por titular a la hora del corte y por qué difiere el resultado de mi Excel?

**Respuesta corta** · Tomamos una foto del módulo de gastos y otra del reporte de Daniel, de la misma compañía y hora. Buscamos cada cargo en ambas direcciones. Para los de Adobe mostramos si ya existe evidencia y si está vinculada. Una factura y su recibo pueden respaldar un solo cargo. Si el ERP sigue esperando el recibo, ese cargo sigue visible. Cada diferencia queda con motivo, evidencia y responsable.

**Alcance** · Diseño y prueba ficticia de T10 en fase de entendimiento. Adobe (T7) aporta evidencia. QuickBooks aporta contexto contable para el proceso 2. El libro de Daniel sigue siendo la referencia operativa hasta que Finanzas valide el reemplazo. [Orden y fase](../../../docs/00-inicio.md) · [Criterios](../../../docs/00-metodologia.md) · [Alcance heredado de IFCORE-619](../../../docs/02-entendimiento/IFCORE-619-levantamiento.md).

## Cómo recorrerlo

| Para explicar o trabajar | Abrir | Resultado |
|---|---|---|
| Qué se lee y qué falta pedir | [01 · Fuentes y contratos](01-fuentes-y-contratos.md) | Campos, cobertura y límites de ERP, Adobe, libro y QuickBooks |
| Cómo queda trazado cada dato | [02 · Modelo central](02-modelo-central.md) | Identidades, capas, versiones y entrega entre equipos |
| Cómo cuadrar un corte | [03 · Conciliación](03-conciliacion.md) | Orden de los cruces, estados, ecuaciones y excepciones |
| Cómo reproducirlo en Excel | [04 · Power Query](04-power-query.md) | Consultas que ya existen y [demostración de tres fuentes](ejemplo-control.pq) |
| Qué se comprobó y qué falta aprobar | [05 · Validación y bitácora](05-validacion.md) | Pruebas, responsables y acta para el primer corte |

## Mapa objetivo

```mermaid
flowchart TB
    E["ERP · exportación actual o MCP validado"] --> K["Contratos por fuente y lote"]
    A["Adobe · salida de Playwright y entrega de ficha 8"] --> K
    D["Daniel · libro de tarjetas y Missing Receipts"] --> K
    Q["QuickBooks · API directa"] --> K
    K --> B["Bronze · originales y procedencia"]
    B --> V{"Cobertura, identidad, fecha, tipo y moneda"}
    V -->|Falla crítica| X["Incidencia y último corte válido"]
    V -->|P1| S["Silver · cargo único, titular, recibo y factura"]
    V -->|P2 separado| T["Silver · cuentas y recuentos contables"]
    S --> C["Conciliación · ERP contra Daniel y respaldo de Adobe"]
    C --> H{"Diferencias explicadas y validadas"}
    H -->|No| R["Revisión de Daniel o Tecnología"]
    R -->|Decisión versionada| C
    H -->|Sí| G["Gold · corte congelado de recibos"]
    T --> Z["Gold · sin categorizar, fuera de P1"]
    G --> P["Power Query · verifica y presenta"]
    P --> L["Excel · resumen, detalle y excepciones"]
    G --> M["Agente · solo indicadores permitidos"]
    G -.-> O["Power Automate · opcional, sin activar"]
```

El diagrama adapta la referencia de Natalia. Los cuatro orígenes comparten controles, pero no se suman entre sí. Inventario y fidelidad conservan sus propias vistas en el [modelo común](../../../docs/04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md). El servicio puede generar el reporte aun cuando nadie abra Excel.

## Para explicarlo en una reunión

> Si el módulo dice cuatro pendientes y Daniel también tiene cuatro, todavía hay que revisar cuáles son. En el ejemplo coinciden tres. Uno solo aparece en el módulo y otro solo en el libro. Incluso los dos totales en dinero coinciden. La diferencia aparece al comprobar la identidad de cada operación. Con Adobe podemos mostrarle a Daniel qué soporte ya tiene disponible sin marcar el cargo como resuelto.

**Límite con la ficha 8** · Aquí se consume el resultado de la descarga. Se mantienen en su frente la sesión, los intentos, la memoria operativa, los reintentos y la entrega a Drive. Esta carpeta no instala servicios, no crea una segunda base, no modifica el libro ni activa conexiones. Las reglas nuevas son propuestas de control.
