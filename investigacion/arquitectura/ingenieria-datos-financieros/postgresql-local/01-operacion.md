---
fecha: 2026-12-31
tipo: investigacion
estado: hipotesis
vigencia: vigente
tarea: T10
pedido: IFCORE-619 · PostgreSQL local y primera carga
---

# 01 · Operar la instancia y la carga

[Inicio](README.md) · [Pruebas efectuadas](02-evidencia.md) · [Condiciones de P1](03-corte.md)

## 1. Comprobar el destino

Ejecutar desde la raíz del repositorio compartido en macOS. Se usó la instalación presente en `/Library/PostgreSQL/18/bin` y el entorno del agente para las pruebas de lectores. Los comandos de operación usan Python 3.12 o posterior sin instalar bibliotecas. El directorio del repositorio puede terminar en un espacio. Conservar las comillas.

```sh
ROOT="$PWD"
PG="$ROOT/investigacion/arquitectura/ingenieria-datos-financieros/postgresql-local"
bash "$PG/instancia.sh" estado
```

Si la instancia se apagó, usar `bash "$PG/instancia.sh" iniciar`. El primer inicio crea `~/Library/Application Support/IFCORE-619` con permisos privados. Si hay una carpeta previa ajena o sin marcador, detenerse y revisar. No borrar ni reinicializar directorios. La ubicación incluye `pg18`, `socket`, `servidor.log` y `copias`. El servidor solo usa el socket privado con identificador 56190. El operador se autentica por identidad local. El servicio no se inicia por sí solo después de reiniciar el equipo.

## 2. Instalar o comprobar el modelo

```sh
python3 -B "$PG/piloto.py" instalar
python3 -B "$PG/piloto.py" verificar
```

El instalador comprueba el directorio real del servidor, versión 18, conexión local, permisos y escucha TCP desactivada. Crea roles de grupo sin login y dos bases. Aplica en una transacción por base el [modelo](../base-central/sql/01-modelo.sql), los [controles](../base-central/sql/02-control.sql), la [ingesta](../conectores-ingesta/sql/01-ingesta.sql) y el [complemento](01-piloto.sql). La huella incluye esos archivos y la consulta de Adobe. Si cambia el SQL se exige migración revisada. La huella de versión no detecta por sí sola cambios manuales en objetos instalados.

| Rol de grupo | Alcance probado |
|---|---|
| `ifc_propietario` | Dueño técnico de las bases y funciones |
| `ifc_documentos` | Solicitar el registro de inicio, rechazo o carga mediante dos funciones. Sin lectura directa de tablas |
| `ifc_lector` | Consultar vistas de reporte concedidas. Sin acceso a originales |
| `ifc_revision` | Consultar controles, excepciones, contraste e intentos. Sin permiso de sellar |
| `ifc_ingesta` | Ejecutar las dos entradas financieras únicamente en `ifcore_pruebas` |

La instancia local usa una sola identidad de sistema como administrador. Los comandos asumen roles para comprobar permisos. La separación real de personas requiere cuentas distintas. No entregar la identidad administradora a Excel o al agente. Antes de ampliar a varias compañías falta aislamiento por compañía, gestión de credenciales, responsable de publicación y pruebas con identidades separadas.

## 3. Probar sin tocar gastos reales

```sh
"$ROOT/agente/.venv/bin/python" -B "$PG/probar.py"
```

El ensayo usa el [ejemplo existente](../conectores-ingesta/pruebas/ejemplo.py). P1 y QB se revierten. Las pruebas de control documental conservan sus intentos ficticios con identificadores diferentes en `ifcore_pruebas`. Las comprobaciones de acceso en la base del piloto están diseñadas para ser denegadas.

## 4. Consultar la carga realizada

```sh
python3 -B "$PG/piloto.py" estado
```

La primera tabla muestra lote, mes, facturas, recibos registrados, pares entregados, facturas sin ambos documentos entregados e igualdad de los dos recuentos de cuentas. La segunda resume los intentos. Cada inicio debe tener un único desenlace. Si se corta el proceso, revisar los inicios sin desenlace y verificar la captura antes de reintentar.

```sql
select i.operacion, i.lote, i.evento
from piloto.intento i
where i.resultado='inicio' and not exists (
 select 1 from piloto.intento f
 where f.operacion=i.operacion and f.resultado<>'inicio'
);
```

## 5. Repetir solo cuando haga falta

```sh
python3 -B "$PG/piloto.py" adobe
```

El comando usa `~/Documents/Finanzas/Facturas/facturas.sqlite` en modo de lectura y una sola transacción de origen. La consulta compara cantidad e identidades únicas por mes antes de cargar. Transfiere únicamente las métricas por mes. Una nueva consulta puede observar cambios posteriores de la ficha 8. El lote predeterminado `adobe-202611-202612-r1` solo acepta por segunda vez el mismo resumen. Si cambia, investigar la diferencia y abrir una revisión autorizada mediante `--lote adobe-202611-202612-r2`. Cada etiqueta representa una foto. Filtrar siempre por una sola etiqueta, sin sumar revisiones.

El inicio queda registrado antes de la extracción. Si la transacción falla se intenta registrar el rechazo aparte. Si se confirma y se pierde la respuesta, la restricción de desenlace único evita otro resultado en el mismo intento. Consultar la bitácora. Si falla la verificación posterior, la inserción ya puede estar confirmada. No repetir descargas para corregir un error en la base.

## 6. Respaldar y comprobar la recuperación

```sh
python3 -B "$PG/piloto.py" respaldo
```

Crea una copia en formato personalizado de `ifcore_piloto` en `copias`. Restaura en una base de nombre único, contrasta versión, vistas documentales, capturas, intentos y cantidad de publicaciones y lotes financieros. Retira exclusivamente esa base temporal. Ejecutar sin cargas simultáneas. Si hay diferencias, conservar la copia y revisar antes de considerar válida la recuperación. El ensayo reutiliza los roles del mismo clúster. Falta probar pérdida completa del equipo y definir cifrado, destino externo, retención y frecuencia con Tecnología. No se activaron copias automáticas.

## 7. Detener de forma ordenada

```sh
bash "$PG/instancia.sh" detener
```

Espera a que terminen las sesiones y conserva los datos. Para volver a usarlo, iniciar y verificar. Referencias oficiales de PostgreSQL 18 sobre [autenticación local](https://www.postgresql.org/docs/18/auth-peer.html), [funciones con permisos del propietario](https://www.postgresql.org/docs/18/sql-createfunction.html) y [copias lógicas](https://www.postgresql.org/docs/18/app-pgdump.html).
