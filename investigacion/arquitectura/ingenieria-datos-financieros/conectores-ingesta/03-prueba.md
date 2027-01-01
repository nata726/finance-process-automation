---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · ingesta de datos financieros
---

# 03 · Prueba reproducible y bitácora

[Inicio](README.md) · [Reglas de carga](02-carga.md) · [Generador ficticio](pruebas/ejemplo.py) · [Verificación SQL](pruebas/comprobar.mjs)

## Reproducir desde la raíz del repositorio

Usar el entorno preparado del agente con sus dependencias, Node.js y PGlite 0.6.4 en una carpeta temporal, fuera del repositorio. Versión ensayada de Python 3.13 y de Node.js 25.9. El primer bloque instala la dependencia de prueba únicamente en la carpeta temporal. No se necesitan cuentas, acceso a una base ni credenciales. El ensayo en sí funciona sin conexión.

```sh
ROOT="$PWD"
CASO="$ROOT/investigacion/arquitectura/ingenieria-datos-financieros/conectores-ingesta"
TEMPORAL="$(mktemp -d)"
(cd "$TEMPORAL" && npm install --ignore-scripts --no-audit --no-fund @electric-sql/pglite@0.6.4)
```

```sh
(
  set -eo pipefail
  cd "$TEMPORAL"
  "$ROOT/agente/.venv/bin/python" -B "$CASO/pruebas/ejemplo.py" "$ROOT" |
    node "$CASO/pruebas/comprobar.mjs"
)
```

El generador crea un XLSX y registros temporales. Usa respuestas en memoria para la API y las páginas. La confirmación de Adobe y el acto de revisión se simulan solamente en el ensayo. El segundo programa prepara la base en memoria con los SQL de la carpeta hermana y revisa los dos mensajes. Mantener esta prueba separada de los archivos privados. No redirigir información operativa al ejemplo.

## Qué se comprobó

| Caso reproducido | Resultado esperado |
|---|---|
| ERP con dos páginas solapadas idénticas, una organización equivocada y un total incompleto | Un único gasto válido. Las otras dos entradas se detienen |
| Sentido sin prueba o importe con tres decimales en USD | Desconocido o rechazo de precisión, respectivamente |
| Excel con control equivocado o Adobe sin pareja | Se rechaza la referencia del libro. Una factura sin pareja se conserva sin vínculo |
| Contrato desconocido, otro ambiente, otra organización o Adobe contra otro ID o monto | Rechazo sin restos de la carga en las tablas de entrada y origen |
| `P1-1` repetido, luego alterado con el mismo ID o reenviado idéntico con otro ID | Tres registros de origen una sola vez. Repetición reconocida y cambios conflictivos rechazados |
| Antes de la decisión humana ficticia | Falla Q06. No hay filas publicadas y se impide sellar |
| Después de revisar y evaluar otra vez | Un cargo pendiente por 1070 unidades menores, un vínculo y un solo titular. El respaldo no elimina el pendiente |
| `P1-2` sin sentido verificable en ERP y sin vínculo | Q03, Q04, Q05 y Q06. Se conserva `P1-1` |
| `P1-3` con cobertura incompleta del reporte del Project Manager y un centavo de diferencia en su manifiesto | Q01, Q02 y Q06. Se conserva `P1-1` |
| QB con nombres ambiguos, realm ajeno, total incorrecto o banco en cero | Rechazo. La entrada válida deja una fila contable, sin medida bancaria. La repetición no suma otra fila |

**Salida de referencia**

> OK · P1-1 conserva un cargo con respaldo. P1-2 y P1-3 en revisión. QB separado.

## Bitácora · 2026-12-31

- Se amplió el diseño T10 a partir del [mapa compartido](../README.md), el [modelo existente](../base-central/01-diccionario.md) y las implementaciones enlazadas en [entradas](01-entradas.md). Se mantuvo el trabajo de captura de la ficha 8 separado.
- Se ensayaron los lectores actuales, el contrato propuesto y los controles de base en memoria. Se verificaron los casos de la tabla. No se comprobó importación desde un ERP real, vigencia de autorizaciones, contenido de Drive, validez de PDF, refresco real de Power Query ni correspondencia con el reporte del Project Manager.
- Próxima validación propuesta para T10. Seleccionar una compañía, una moneda y un corte cerrado con el Project Manager. Tecnología confirma la lectura y P-69. Reunir evidencias de control separadas para una compra, un abono, un caso con soporte y una exclusión. Medir exclusivos de ambos lados, total por titular, antigüedad y casos sin responsable. Guardar el acta con lote, versión, excepciones, responsable y decisión. Ampliar solo tras comprobar el resultado y la repetición sin duplicados.
