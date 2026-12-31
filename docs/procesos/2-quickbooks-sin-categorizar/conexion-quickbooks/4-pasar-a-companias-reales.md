---
tipo: guia
estado: propuesto
fecha: 2026-12-31
vigencia: vigente
---

# 4. Pasar a las compañías reales

**Estado:** propuesto · **Fecha:** 2026-12-31 · [Volver a la portada](README.md)

Hoy no hay ninguna compañía real conectada. Son seis, y se empieza por una.

## Primero, la decisión que lo cambia todo

| Si el Gerente elige… | Esta conexión… |
|---|---|
| Lo ya asentado en cuentas sin categoría | Sirve: es lo que lee |
| La bandeja del banco, que es lo que se cuenta hoy | **No alcanza.** Hace falta otra vía ([opciones](../modelo-automatizado.md#2-de-dónde-sale)) |

Es la pregunta G-2.1. Sin esa respuesta no conviene autorizar compañías.

## Las condiciones, en orden

| # | Condición | Quién | Estado |
|---|---|---|---|
| 1 | Definir qué se cuenta (G-2.1) | Gerente | Falta |
| 2 | Autorizar que se trabaje con datos reales, y si pueden pasar por un modelo de lenguaje (P-03) | Gerente | Falta |
| 3 | Comprobar el recuento en la compañía de prueba ([cómo](3-pruebas-y-resultados.md#lo-que-falta-comprobar)) | Responsable del proyecto | Falta |
| 4 | Pedir las claves de producción de la aplicación, con «Get production keys». El proveedor pide un cuestionario ([qué pregunta](#qué-pide-el-proveedor-para-producción)) | Tecnología y Project Manager | Falta |
| 5 | Una dirección de retorno con `https`, que el proveedor exige en producción. La daría el servidor (P-61) | Tecnología | Falta |
| 6 | Dónde se guardan las claves en el servidor: el Llavero solo existe en macOS (P-61) | Tecnología | Falta |
| 7 | Que un administrador autorice la primera compañía (P-49, TI-2.1) | Project Manager | Falta |
| 8 | Que el servicio y el asistente lean producción: hoy solo leen la compañía de prueba | Responsable del proyecto | Por construir |
| 9 | Comparar el resultado con el recuento a mano de una semana | Project Manager | Falta |
| 10 | Autorizar las otras cinco, una por una | Project Manager | Falta |

**Mientras tanto,** el recuento a mano de cada lunes sigue siendo el oficial.

## Qué pide el proveedor para producción

Fuente: [requisitos del proveedor](https://developer.intuit.com/app/developer/qbo/docs/go-live/publish-app/platform-requirements), consultados el 2026-12-31. Valen también para aplicaciones privadas. — Explícito

- **Un cuestionario de evaluación,** antes de entregar las claves.
- **Si la aplicación usa IA,** como el asistente: qué modelo recibe los datos, en qué región, con qué contrato y cuánto se guardan. Está prohibido entrenar con ellos. Depende de P-03.
- **Una revisión de seguridad cada año.**
- **Que esté disponible todo el día.** Un computador personal no lo cumple; hace falta el servidor (P-61). — Inferido

## Reglas para producción

- **Renueva un solo equipo.** Nunca el computador y el servidor a la vez: uno le invalida la clave al otro.
- **Se conserva la aplicación propia.** No se usa la que ya crea facturas y presupuestos.
- **Lo real se pide a propósito.** Las órdenes son las mismas, con `--produccion` al final.
- **Una compañía sin leer sale como «sin dato»** y el total se rotula parcial.

## Cómo se detiene

No hay una orden para desconectar. Para cortar el acceso:

1. Un administrador desconecta la aplicación dentro de QuickBooks. Dónde está esa opción: Por confirmar.
2. En el equipo, se borra del Llavero la clave de esa compañía.
3. El reporte sigue a mano, como hoy. Nada en QuickBooks cambia, porque la conexión solo lee.

Una orden que lo haga en un paso queda **Propuesta**, antes de conectar la primera compañía real.
