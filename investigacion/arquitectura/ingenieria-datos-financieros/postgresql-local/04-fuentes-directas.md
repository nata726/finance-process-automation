---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · PostgreSQL local y primera carga
---

# 04 · Consulta directa y localización del Excel

[Inicio](README.md) · [Preparación del corte](03-corte.md) · [Modelo del proceso 1](../../../../docs/procesos/1-recibos-pendientes/2-modelo.md)

## Bitácora del 31 de diciembre de 2026

| Fuente | Evidencia local | Uso permitido por el diseño |
|---|---|---|
| ERP | El cliente de terminal registra `erp-dev`. El chequeo de conexión falló y la inicialización HTTPS expiró antes de obtener respuesta. No se leyó ninguna página nueva | Recuperar la lectura de Finanzas, verificar la organización autorizada y recorrer las páginas del corte. No interpretar el fallo como lista vacía |
| QuickBooks | La aplicación registraba una compañía de desarrollo y ninguna de producción. La API de prueba respondió a CompanyInfo, Account y GeneralLedger | Se guardó el resumen contable de desarrollo en `ifcore_qb_desarrollo`. No alimenta P1 |
| Libro maestro | Se localizó una versión de prueba en el material privado del equipo, fuera del repositorio. Se verificaron los encabezados de `CC - Bank T` | Se guardó un perfil de estructura en `ifcore_piloto`. La versión de prueba requiere confirmación antes de usarla como fuente de movimientos |
| Reporte del Project Manager | El blueprint del espacio de Finanzas, entrada del 4 de diciembre de 2026, menciona un reporte de recibos faltantes de noviembre y diciembre, y la carpeta donde se guarda | La referencia histórica no acredita que el archivo corresponda al corte autorizado. No se encontró el original de pendientes en la revisión del proyecto ni en los adjuntos locales disponibles |

## Reproducir desde la raíz compartida

```sh
PG="$PWD/investigacion/arquitectura/ingenieria-datos-financieros/postgresql-local"
LIBRO="RUTA-PRIVADA-DEL-LIBRO"
"$PWD/agente/.venv/bin/python" -B "$PG/perfil_libro.py" "$LIBRO"
"$PWD/agente/.venv/bin/python" -B "$PG/quickbooks_desarrollo.py" \
  --desde 2026-01-01 --hasta 2026-12-31 --lote QB-DEV-2026-r1
```

1. [Perfil del libro](perfil_libro.py). Abre el original en lectura y verifica que siga sin cambios. Comprueba PIC, tarjeta, fecha de transacción, fecha de contabilización, descripción, importe como encabezado, proveedor, notas, Receipt y PO#. En la columna C calcula los extremos de las fechas reconocidas. No certifica cobertura continua. El registro técnico `piloto.perfil_maestro_v1` se crea al ejecutar el perfil. Una misma huella no duplica la fila. El perfil no lee montos para agregarlos ni asigna pendientes a personas.
2. [Entrada de QuickBooks](quickbooks_desarrollo.py). Reutiliza el [cliente autorizado](../../../../agente/integraciones/conectores/quickbooks_api.py) y [adaptador contable](../conectores-ingesta/adaptadores.py). Solo admite una compañía de desarrollo. Verifica nombre y realm, consulta el catálogo y las cuentas candidatas. Convierte espacios en guiones bajos en los códigos de tipo de cuenta. La primera ejecución detectó esa incompatibilidad y se revirtió. Se corrigió el mapeo y se volvió a cargar el mismo lote.
3. `ifcore_qb_desarrollo` se instala por separado con el mismo modelo local y una referencia de compañía de prueba sin asociación con el ERP. El rol de ingesta únicamente puede invocar la función de QuickBooks. Se comprobó el primer envío, el reenvío idéntico y la omisión de una nueva llamada externa para el lote existente. Una actualización intencionada lleva otra referencia de lote. El resumen de desarrollo se puede reconstruir desde la API y queda fuera del respaldo de `ifcore_piloto`.
4. Controlar `reporting.vw_qb_posted_snapshot` por lote. El año 2026 se eligió para la prueba de integración. La consulta devolvió 89 cuentas activas, tres candidatas y cero filas fechadas en esas secciones del mayor. La bandeja bancaria permanece sin medición. Ninguna de esas conclusiones describe la compañía de producción.

## Siguiente lectura de gastos

**Este paso espera el permiso de Finanzas ([P-03](../../../../docs/01-contexto/preguntas-abiertas.md)).** Hasta tenerlo no se consultan gastos, titulares ni tarjetas, tampoco en desarrollo. Recuperar la conexión con el ERP no equivale a tener ese permiso.

Consultar el estado local de la conexión con el ERP. Con el permiso y el servicio recuperado, confirmar herramienta y alcance de la sesión. Comprobar `expense_my_organizations` y resolver con Tecnología una respuesta vacía. Con organización explícita y alcance acreditado, ejecutar `expense_finance_list` según el [contrato de páginas](../conectores-ingesta/01-entradas.md). Consultar titulares según permiso. Conservar la diferencia entre fecha de lectura y corte de negocio. La muestra parcial del 30 de diciembre no sirve como universo de pendientes.

El [diccionario del libro](../../../../docs/04-automatizacion/plataforma-de-datos/3-excel-y-power-query.md) establece que `Receipt` en la columna P indica gasto interno. La conciliación necesita el estado del ERP y el detalle comparable del Project Manager. Con el permiso de Finanzas y el ERP recuperado se puede adelantar su lectura independiente sin esperar al reporte del Project Manager. El cierre conjunto sigue sujeto a los controles de calidad. No modificar accesos, memoria ni entregas de la ficha 8.
