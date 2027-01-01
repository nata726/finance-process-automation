---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · PostgreSQL local y primera carga
---

# PostgreSQL local · IFCORE-619

[Mapa de ingeniería](../README.md) · [Operación paso a paso](01-operacion.md) · [Bitácora del piloto](02-evidencia.md) · [Siguiente corte de Finanzas](03-corte.md) · [Fuentes directas y Excel localizado](04-fuentes-directas.md)

**Implementación comprobada en el equipo local el 31 de diciembre de 2026.** Una instancia de PostgreSQL 18 aloja tres bases separadas, para pruebas sintéticas, control local y API de QuickBooks en desarrollo. El piloto recibió los recuentos operativos de Adobe de noviembre y diciembre desde el registro existente. La prueba financiera, con datos ficticios, queda separada del control real. El estado de hipótesis de la nota corresponde a la arquitectura de empresa, pendiente de Tecnología.

```mermaid
flowchart TB
    F["Ficha 8 · registro local"] -->|Solo lectura| A["SQLite · agrupar por mes de factura"]
    A -->|Solo cantidades| B["ifcore_piloto · control documental"]
    B --> V["reporting.vw_control_adobe"]
    B --> S["Copia privada y ensayo de restauración"]
    M["Muestra ficticia de los cuatro orígenes"] --> D["ifcore_pruebas · modelo e ingesta"]
    D --> Q["Contratos y controles Q01 a Q06"]
    P["Corte autorizado por identificar"] -.-> C["ERP y reporte del Project Manager con evidencia Adobe"]
    C -.-> T["Prevalidación con reversión"]
    T -.-> R["Revisión de Finanzas antes de publicar"]
```

## Qué se puede explicar hoy

- **Se hizo** la primera ingesta real de indicadores documentales. Se repitió el mismo lote, se comparó la lectura de vuelta y se verificó una restauración. La prueba no acredita acceso actual a Drive ni contenido de archivos. Las cantidades permanecen en el equipo.
- **Falta** identificar la compañía, el intervalo, el instante y los originales del corte autorizado de recibos. No se han cargado gastos reales ni una compañía real de QuickBooks. La API sigue siendo una entrada contable separada.
- **La ficha 8** mantiene el registro, cuentas, accesos, validaciones, reintentos, descargas y entrega. Se lee la salida de [Registro](../../../../agente/integraciones/cuentas/registro.py) sin instanciarlo, para evitar inicializaciones o migraciones. La semántica de entrega proviene de [entrega.py](../../../../agente/integraciones/cuentas/entrega.py). No se toca el agente.
- **P-69** sigue abierto. La responsable eligió una instalación local aislada para avanzar. No se ha designado un servidor de empresa, habilitado acceso remoto ni programado tareas. Ver [preguntas pendientes](../../../../docs/01-contexto/preguntas-abiertas.md).

## Archivos

| Pieza | Responsabilidad |
|---|---|
| [instancia.sh](instancia.sh) | Crear, iniciar, comprobar y detener el clúster privado |
| [piloto.py](piloto.py) | Verificar destino, instalar el modelo, cargar y comprobar el lote, respaldar y restaurar |
| [01-piloto.sql](01-piloto.sql) | Estructura local, permisos, bitácora, unicidad y vista documental |
| [control_adobe.sql](control_adobe.sql) | Agregación en el origen antes de transferir datos |
| [prevalidar.py](prevalidar.py) | Comprobar alcance de P1 y evaluar una entrada normalizada sin confirmar la transacción |
| [probar.py](probar.py) | Comprobar permisos, controles, rechazo y repetición en PostgreSQL real con datos inventados |
