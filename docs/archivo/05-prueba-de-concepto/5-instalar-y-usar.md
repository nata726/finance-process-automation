---
tipo: prueba-de-concepto
estado: borrador
fecha: 2026-12-16
vigencia: respaldo
---

# Instalar y usar el agente en un computador

**Estado:** borrador, sin validar por Finanzas · **Fecha:** 2026-12-16 · **Datos:** ficticios · **Equipo:** Mac

```mermaid
flowchart LR
    subgraph fuera["Con internet"]
        gmail["Gmail, solo lectura"]
        ventana["Ventana donde entra la persona"]
    end
    subgraph equipo["En el equipo, sin internet"]
        bandeja["Bandeja"]
        ciclo["Ciclo diario"]
        copia["Copia del Excel"]
        registro["Informe y registro"]
    end
    gmail --> bandeja
    ventana -->|"Archivo descargado"| bandeja
    bandeja --> ciclo
    ciclo --> copia
    ciclo --> registro
    registro -->|"Pendientes"| persona["La persona decide"]
    persona -->|"Su respuesta"| ciclo
```

**Recoger y procesar van separados.** Lo que tiene internet no ve el Excel ni las reglas. Lo que procesa no tiene internet. — Explícito (ensayo del 2026-12-16)

## Instalar

Hace falta un Mac con `git` y `uv`. Desde `laboratorio/finanzas/`:

```bash
./instalar-local.sh
```

Crea `~/AgenteFinanzas/` con el programa, un caso ficticio y la orden `finanzas`. Se puede repetir: actualiza el programa y conserva los datos. La primera vez descarga cerca de 1 GB.

## Usar

| Orden | Qué hace |
|---|---|
| `finanzas revisar` | Dice qué está listo y qué falta |
| `finanzas ahora` | Recoge y corre un ciclo |
| `finanzas estado` | Último resultado y pendientes, en orden |
| `finanzas abrir` | Abre el informe y la copia del Excel |
| `finanzas modo sombra` o `copia` | Propone sin escribir, o escribe la copia |
| `finanzas decidir t4 ID confirmar --quien Daniel` | Responde un pendiente. `cerrar` lo omite |
| `finanzas encender` y `apagar` | Pone o quita el arranque automático |
| `finanzas asistente` | Muestra la configuración para consultar el registro por MCP |

La orden completa es `~/AgenteFinanzas/finanzas`. El horario, los remitentes y los límites están en `caso/politica-ciclo.json`.

**Si el equipo está dormido o apagado, el ciclo no corre a su hora.** El ajuste está en Ajustes, Batería, Opciones.

## Inicio de sesión en las plataformas

`finanzas entrar chase` abre la página en un Chrome separado, sin automatización. La clave y el código los escribe la persona.

| Plataforma | Qué hace la persona | Por qué |
|---|---|---|
| Chase | Descarga los dos CSV en la bandeja | Falta revisar si se permite automatizar (P-32) |
| LifeMiles | Mira y anota con `finanzas anotar` | Rechazó un navegador automático |
| American Airlines | Mira y anota | Exige permiso escrito para herramientas de IA |
| Expedia | Descarga o anota | Prohíbe robots (P-31) |

## Correo

Está programado y probado contra un servicio inventado. Falta conectarlo con un buzón.

1. En [Google Cloud](https://console.cloud.google.com), crear un proyecto, activar Gmail API y crear una credencial de tipo «App de escritorio».
2. Usar el modo personal o el interno de la empresa. En modo «Testing», el permiso vence a los siete días.
3. Crear en el buzón la etiqueta `Extractos-Finanzas`.
4. `finanzas conectar-correo RUTA_DE_LA_CREDENCIAL` y autorizar en el navegador.

**El permiso de Google alcanza todo el buzón,** aunque el programa solo mire una etiqueta. La primera conexión se hace con un buzón de prueba. El de la empresa espera a su titular y a Miki (P-11, P-30). `finanzas desconectar-correo` retira el permiso.

## La lógica de negocio

Sale del [modelo de categorización](../../procesos/tareas-de-apoyo/T4-categorizacion/2-modelo.md), secciones 3 y 9.7, que Daniel todavía no valida. Los textos, las cuentas y los importes están en un archivo de configuración; los del repositorio son inventados.

| Parte | Reglas | Estado |
|---|---|---|
| Qué filas entran | R-001 a R-007 y R-099 | Programadas |
| Regla fija, historial, palabra clave y categoría del banco | R-101 a R-199 | Programadas |
| Proveedor | R-131 a R-133 y R-139 | Programadas. R-134 necesita el recibo |
| Marcas, unidad de negocio y colores | R-160 a R-209 y R-299 | Programadas |
| «Transferencia grande», «cargo pequeño» y «abono mínimo» | U-06, U-09 y U-10 | Esperan un valor: mientras tanto se preguntan |
| Gasto personal y contratos | R-185, R-186 y R-189 | Sin programar: falta saber si aplican |

Los cuadres I-1 a I-3 detienen el lote si fallan. I-4, que compara con el archivo principal, está programado como función, pero falta ese archivo.

**Es un supuesto:** las columnas de Chase, los encabezados del libro y los textos de las reglas (P-26, P-27, P-34).

## Quitarlo

`./instalar-local.sh desinstalar` quita el programa y el arranque. Conserva los datos en `~/AgenteFinanzas/caso`.

## Qué falta probar

- Cerrar y abrir sesión en el equipo.
- Un buzón real, un archivo real de Chase y un libro hecho en Excel.
- La consulta desde el proyecto de registro.
- Unir la navegación de Hermes, en un perfil sin acceso al Excel.
