---
tipo: prueba-de-concepto
estado: borrador
fecha: 2026-12-16
vigencia: respaldo
---

# Conexiones y accesos

**Estado:** borrador · **Fecha:** 2026-12-16 · Nada está conectado a cuentas reales

**La regla:** cada fuente entra por un conector de solo lectura, con una lista cerrada de consultas, y permanece apagada hasta que alguien la autorice.

```mermaid
flowchart LR
    subgraph service ["Código propio"]
        ciclo["Ciclo diario"]
        fichas["Fichas de acceso"]
        lector["Conector MCP de lectura"]
        revisor["Revisor de correo"]
        navegador["Navegador de recorrido fijo"]
    end
    subgraph datastore ["En el equipo"]
        carpeta["Carpeta de entrada"]
    end
    subgraph external ["Fuentes"]
        erp["MCP del ERP (falta P-05)"]
        buzon["Buzón dedicado (falta P-30)"]
        banco["Portal del banco (falta P-32)"]
    end
    fichas -->|"Dice qué se puede usar"| ciclo
    ciclo -->|"Pide gastos"| lector
    ciclo -->|"Pide extractos"| revisor
    ciclo -->|"Pide una descarga"| navegador
    lector -.->|"Tres consultas, solo lectura"| erp
    revisor -.->|"Solo lectura"| buzon
    navegador -.->|"Descarga el extracto"| banco
    revisor -->|"Deja el extracto validado"| carpeta
    navegador -->|"Deja el extracto"| carpeta
```

## MCP del ERP

| | |
|---|---|
| **Funciona hoy** | Un conector propio contra un ERP ficticio. Conoce tres consultas: gastos, ingresos e inventario. El ciclo usa solo la de gastos |
| **Para qué sirve** | Señala cargos que no están en el ERP o con otro importe. No crea ni corrige nada: sobre el dinero manda el banco |
| **Si responde a medias** | Dice «sin concluir». No saca conclusiones con datos incompletos |
| **Para lo real** | Dirección del servidor, usuario de solo lectura, nombres de las consultas y versión del protocolo (P-05, P-20). Lo da Fabián |

Según Fabián (2026-12-14), al MCP todavía le falta exponer los cargos de la tarjeta, las millas y el inventario ([bitácora](../../00-bitacora.md)). — Explícito

Los nombres de las consultas son inventados. El conector habla con un programa local; si el del ERP es remoto, hay que agregar esa forma de conexión y su inicio de sesión.

## Correo oficial de Project Manager

| | |
|---|---|
| **Funciona hoy** | Revisa mensajes guardados en una carpeta: remitente, autenticación, adjunto, formato y repetidos. Todavía no lee ningún buzón |
| **Para lo real** | Saber si es Google o Microsoft, quién es el titular y quién autoriza (P-11, P-30). Lo decide Miki |

**Recomendación: un buzón dedicado que solo reciba extractos.** — Por confirmar

Ninguno de los dos servicios limita la lectura a una carpeta:

- **Google:** el permiso de solo lectura deja ver los mensajes y la configuración del buzón. No hay uno por etiqueta ([permisos de Gmail](https://developers.google.com/workspace/gmail/api/auth/scopes), consultado el 2026-12-16).
- **Microsoft:** un administrador puede limitar la aplicación a ciertos buzones, no a una carpeta ([control de acceso de Exchange](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac), consultado el 2026-12-16).

Conectar el correo principal daría acceso a todos sus mensajes, aunque el agente solo mirara los extractos. Lo mejor es que el banco envíe directo al buzón dedicado: un reenvío automático puede romper la autenticación del mensaje y mandarlo a revisión. Nunca se guarda la contraseña.

## Banco

- **Hoy:** Daniel descarga el archivo y lo deja en la carpeta. El ensayo descarga uno de un banco inventado.
- **Después:** las transacciones que ya llegan al módulo de gastos (P-33), o la descarga en el portal si las condiciones del banco lo permiten (P-32).
- Si el portal pide una clave, un código o un control contra robots, el ciclo se detiene y avisa. No se intenta pasar.

## Millas

Una persona entra, mira y anota. No se propone otra vía hasta resolver P-31.

## La ficha de cada fuente

Fuente, titular, quién autoriza, alcance, vencimiento y si está encendida. Si falta la ficha, venció o está apagada, el ciclo no usa la fuente y lo anota. La ficha nunca contiene credenciales.

## A quién se le pide cada cosa

| Persona | Qué se necesita |
|---|---|
| **Fabián** | Usuario de lectura para el MCP, consultas que existen, versión del protocolo, equipo donde corre y gestor de secretos |
| **Miki** | Autorizar el buzón dedicado, los datos que se pueden usar y las cuentas que entran |
| **Daniel** | Bancos y remitentes de los extractos, reglas reales y hora del ciclo |
