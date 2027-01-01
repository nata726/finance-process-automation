---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · ingeniería inversa del libro maestro
---

# Ejecución y bitácora · libro maestro

[Índice](README.md) · [Reglas del modelo](01-modelo.md) · [Operación de la instancia aislada](../postgresql-local/01-operacion.md)

## 1. Revisión sin escritura

Desde la raíz del repositorio compartido, con el entorno Python existente y openpyxl. Se probó con Python 3.13. No hace falta abrir Excel. El modo `leer` no usa la base.

```sh
D="$PWD/investigacion/arquitectura/ingenieria-datos-financieros"
PY="$PWD/agente/.venv/bin/python"
LIBRO="RUTA-PRIVADA-DEL-LIBRO"
INVENTARIO="CARPETA-PRIVADA-DEL-INVENTARIO-PREVIO"
"$PY" -B "$D/excel-daniel/analizar.py" leer --libro "$LIBRO" --inventario "$INVENTARIO"
```

Las dos rutas son privadas y no se escriben en el repositorio.

El analizador reutiliza `perfil_libro.py`, comprueba la huella antes y después, compara el orden exacto de las hojas y los encabezados, y revisa las celdas guardadas en el XML. Cuenta una referencia por fórmula explícita y hoja de destino reconocida. Quedan fuera las referencias dinámicas indirectas, los nombres definidos sin nombre de hoja explícito y dependencias externas. El control de mes usa los valores guardados. No se abrió Excel para recalcular.

## 2. Preparar o comprobar el piloto

Usar solo la [instancia propia del proyecto](../postgresql-local/01-operacion.md). Las dos bases locales y el perfil ya existen en el equipo verificado. En una instalación nueva, tras instalar el piloto, registrar una vez el perfil con `"$PY" -B "$D/postgresql-local/perfil_libro.py" "$LIBRO"`. Si cambia la versión del libro, revisar el cambio antes de registrar otro perfil. No usar el registro de un perfil como aprobación financiera.

```sh
python3 -B "$D/postgresql-local/piloto.py" verificar
"$PY" -B "$D/excel-daniel/analizar.py" probar
```

`probar` abre una transacción de `ifcore_pruebas` y la revierte. Cubre la separación de fechas, signo y saldo, mes discrepante, doble carga de la misma fila, columna ajena a ChK, fecha obligatoria, inmutabilidad, compañía cruzada, enlace duplicado y permisos. El esquema de prueba creado dentro de la transacción se revierte con las filas.

## 3. Registrar estructura y contrastar

```sh
"$PY" -B "$D/excel-daniel/analizar.py" registrar --libro "$LIBRO" --inventario "$INVENTARIO"
```

El modo `registrar` repite la inspección y las pruebas. Comprueba la instancia, el entorno, la versión base y el perfil. Bajo bloqueo transaccional instala el esquema si falta. Compara las cuatro colecciones con la base en ambas direcciones y comprueba que existe cada campo destino. En una repetición con la misma huella se contrasta el contenido sin volver a insertar. Un fallo SQL revierte la transacción. Una versión del SQL distinta requiere una migración explícita. Un aviso del control de fechas se investiga antes del uso financiero aunque se pueda conservar el inventario estructural.

El registro incluye huella, fecha, actor local, nombres de hojas y encabezados, rangos, cantidades, dependencias y coordenadas con errores. No contiene fórmulas literales, filas bancarias, archivos PDF ni credenciales. Solo `ifc_revision` recibe lectura sobre `excel.v_control` entre los roles consumidores. `excel.v_periodos` y las tablas quedan para el propietario.

## 4. Consultas de comprobación

En una sesión autorizada de `ifcore_piloto`. La primera consulta es para revisión. El resto requiere el propietario. Filtrar la versión elegida si hay varios libros.

```sql
select * from excel.v_control order by registrado, orden;

select hoja, letra, titulo, tabla, campo, formulas
from excel.columnas
where huella = (select huella from excel.libros order by registrado desc limit 1)
order by hoja, orden;

select hoja, error, count(*) as celdas
from excel.errores
where huella = (select huella from excel.libros order by registrado desc limit 1)
group by hoja, error order by hoja, error;

select origen, destino, formulas from excel.dependencias
where huella = (select huella from excel.libros order by registrado desc limit 1)
order by origen, destino;

select count(*) as apuntes from excel.apuntes;
```

## 5. Evidencia local del 31 de diciembre de 2026

| Verificación | Resultado observado |
|---|---|
| Estructura | Hojas, fórmulas, columnas de las dos hojas bancarias y relaciones explícitas coinciden con el inventario privado. Los recuentos quedan en ese inventario. |
| Control mensual | En las filas con importe numérico de tarjeta y cuenta corriente, todos los meses coinciden con su regla. En algunas de tarjeta, contabilizar por D en vez de C cambiaría el periodo. |
| Errores guardados | `#DIV/0!` en Project Expenses y Travel expenses, `#N/A` en Finance DB y `#VALUE!` en Project Expenses y D&S. Revisar denominadores, referencias y fórmulas con Finanzas. No sustituir errores por cero. |
| Prueba y repetición | Pruebas sintéticas revertidas. Dos registros consecutivos devolvieron los mismos recuentos de libros, hojas, columnas, dependencias y errores, y ningún apunte. La fecha de alta se conservó. |
| Revisión y respaldo | Se comprobó `v_control` como revisor. [Control de respaldo](../postgresql-local/piloto.py) ampliado con recuento y huella de las diez tablas del esquema. Copia restaurada y contrastada en una base temporal. |

Para verificar otra copia local con el mismo procedimiento, ejecutar `python3 -B "$D/postgresql-local/piloto.py" respaldo`. Los respaldos permanecen fuera del repositorio. Ante una diferencia conservar la fuente, detener la publicación, comprobar versión y permisos y reconstruir primero en un entorno aislado. No vaciar tablas ni corregir manualmente el original.

## 6. Criterio de avance

La lectura de gastos del ERP espera el permiso de Finanzas ([P-03](../../../../docs/01-contexto/preguntas-abiertas.md)). El paso siguiente para P1 es confirmar la identificación del corte autorizado y localizar el reporte de pendientes correspondiente. El [último diagnóstico de conexiones](../postgresql-local/04-fuentes-directas.md) describe el estado observado entonces. Esta ejecución no consultó servicios externos. Registrar compañía, entorno, fuente, fecha y hora con zona, cobertura, responsable y referencia de autorización antes de comparar datos reales. El cierre requiere el acuerdo de Finanzas sobre las diferencias y una revisión de permisos para la entrega. No hay publicación de resultados financieros ni cambio de la ficha 8.
