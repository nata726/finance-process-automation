---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · PostgreSQL local y primera carga
---

# 03 · Del control documental a la primera comparación de recibos

[Inicio](README.md) · [Contrato de carga](../conectores-ingesta/02-carga.md) · [Reglas de conciliación](../03-conciliacion.md)

**Estado de entrada**. La responsable informó que existe autorización para un corte. Todavía falta vincularla a los dos originales, la organización, la compañía y el periodo exactos. En la revisión local no se encontraron los originales en `~/Documents/Finanzas/Gastos`. La autorización de ese corte no demuestra acceso permanente al MCP de producción. No usar cifras de desarrollo como sustituto ni completar datos faltantes por inferencia.

## 1. Recibir y delimitar

| Responsable | Evidencia necesaria |
|---|---|
| Responsable del proyecto y Finanzas | Referencia de autorización, compañía legal, moneda y escala, intervalo, zona e instante, responsable y uso permitido |
| Tecnología | Organización ERP y canal del corte autorizado. Para MCP, acreditar entorno y paginación. Para CSV, identificar versión y alcance de la exportación |
| Project Manager | Reporte Missing Receipts con detalle del mismo corte, cantidades e importes de control, fecha y convención del signo |
| Ficha 8 | Para el mismo ámbito, entregar evidencias verificadas por factura y referencias de las parejas confirmadas. El resumen de Adobe cargado no sustituye esos vínculos |

Guardar el detalle privado fuera del repositorio. Los responsables entregan los originales, sin tener que producir JSON. El integrador construye la proyección siguiendo [las entradas](../conectores-ingesta/01-entradas.md) y [los adaptadores](../conectores-ingesta/adaptadores.py). Revisar antes la forma del reporte real. No leer la carpeta por orden de modificación ni asumir que el primer libro encontrado es el del Project Manager.

## 2. Preparar y comprobar

1. Congelar originales privados y obtener sus huellas. Registrar separadamente filtros, filas leídas, descartes, totales de control, responsable y evidencia de cobertura. Enlazar cada manifiesto con un ID opaco.
2. Construir `p1.json` de acuerdo con el contrato v1 del piloto, con `environment` igual a `desarrollo` para esta instancia aislada. El ambiente del ERP se conserva en el manifiesto del origen. Mantener el ERP y el reporte del Project Manager comparables y Adobe como evidencia. La API de QuickBooks queda separada del reporte.
3. El integrador prepara `alcance.json` de forma independiente a partir del acta. Campos requeridos por [prevalidar.py](prevalidar.py).

| Campo | Contenido |
|---|---|
| `company`, `org`, `currency`, `scale` | Identificadores, moneda de tres letras y escala entera aprobada |
| `start`, `end`, `cutoff` | Fechas inclusivas e instante con zona, iguales al contrato de carga |
| `autorizacion`, `responsable` | Referencias opacas al acta y al responsable. El programa valida el formato. La autoridad y vigencia se revisan aparte |
| `fuentes` | Objeto con `ERP`, `DANIEL` y `ADOBE`. Cada valor es la referencia del manifiesto correspondiente |
| `sha256_p1` | Huella SHA-256 del archivo normalizado exacto, comprobada contra la versión revisada |

4. Conservar ambos archivos en `~/Documents/Finanzas/Gastos` con permisos exclusivos del propietario. Desde la raíz del repositorio ejecutar la prevalidación local.

```sh
PG="$PWD/investigacion/arquitectura/ingenieria-datos-financieros/postgresql-local"
python3 -B "$PG/prevalidar.py"
```

Sin paquete completo se detiene. Con el paquete, exige referencia de autorización, alcance idéntico, fuentes completas y versión instalada. Crea las correspondencias del ensayo dentro de una transacción, evalúa el candidato mediante `ingest.load_p1` y ejecuta `ROLLBACK`. Solo muestra el estado de los controles. Las secuencias de auditoría pueden dejar huecos. El ensayo no genera aprobación ni publicación.

## 3. Criterio para una primera carga financiera persistente

Comparar con el Project Manager entre tres y cinco casos, uno excepcional, y los totales del universo por titular y moneda. Explicar cargos y abonos, casos exclusivos, duplicados, redondeos, límites de mes y comprobantes sin vínculo. No interpretar ausencia de medida como cero. Para el primer candidato Q06 puede estar pendiente de decisión. Antes de un cierre deben pasar los seis controles.

Tras acreditar el corte y revisar resultados, preparar una migración limitada a la compañía aprobada con sus claves maestras y un canal de escritura controlado. Registrar la decisión por cargo, evaluar de nuevo y sellar con identidad separada conforme al [control de publicación](../base-central/03-calidad-y-auditoria.md). Este paso sigue pendiente. El piloto no asigna permisos financieros operativos ni refresca Excel automáticamente.
