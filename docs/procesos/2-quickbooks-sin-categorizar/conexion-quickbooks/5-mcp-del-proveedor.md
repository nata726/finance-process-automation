---
tipo: guia
estado: propuesto
fecha: 2026-12-31
vigencia: vigente
---

# 5. El MCP del proveedor

**Estado:** propuesto, sin activar · **Fecha:** 2026-12-31 · **Validación:** pendiente de Tecnología · [Volver a la portada](README.md)

El proveedor de QuickBooks ofrece un MCP: un servidor con herramientas listas para que un agente consulte o cambie datos de QuickBooks. Está en beta desde el 2026-12-16. **No resuelve el reporte de los lunes:** ninguna herramienta publicada lee la bandeja del banco ni cuenta movimientos sin categoría. Sirve para otros reportes.

**Recomendación (Propuesta):** seguir con la [API ya conectada](1-como-funciona.md) y retomar el MCP al llegar al análisis de caja, o si el Gerente pide balances y resultados.

Todo sale de la documentación oficial, consultada el 2026-12-31. Nada se ha probado. Lo que no lleva etiqueta es **Explícito** en esa documentación.

## Qué posibilidades da

La tercera columna es **Inferida**: ningún uso está pedido ni validado.

| Área | Qué permite | Dónde podría servir |
|---|---|---|
| Reportes | Resultados, balance y flujo de caja | Apoyo al [análisis de caja semanal](../../6-caja-semanal/README.md) |
| Cuentas por pagar | Ver facturas de proveedores, vencimientos y pagos | Saber qué se debe y a quién |
| Cuentas por cobrar | Ver qué debe cada cliente y desde cuándo | Seguimiento de cobros |
| Productos | Lista con precio y existencias | [Inventario](../../3-inventario/README.md), solo si las existencias se llevan en QuickBooks. Por confirmar |
| Ventas | Crear y enviar facturas, presupuestos y enlaces de pago | Poco: ya hay una aplicación que crea facturas y presupuestos |

## Ventajas y límites

**Ventajas:**

- **Tiene permisos de solo lectura,** separados por área. En la API ese límite lo pone el código.
- **Entrega los reportes ya armados.** No hay que programar cada uno.
- **Lo mantiene el proveedor.** No se instala ningún servidor.
- **El agente descubre solo** qué herramientas hay.
- **No tiene costo adicional por ahora.** El proveedor avisa que puede cambiar.

**Límites:**

- **No tiene compañía de prueba.** Todo corre sobre datos reales.
- **Pide otra aplicación,** en un espacio de trabajo nuevo. La que ya existe no sirve.
- **Las claves llegan después de aprobar un cuestionario,** incluso para empezar.
- **Admite cinco compañías por espacio de trabajo.** Son seis.
- **Solo está en Estados Unidos, Canadá, Reino Unido y Australia,** y algunas herramientas cambian por país.
- **Está en beta.** Las herramientas y sus respuestas pueden cambiar.
- **Es para uso propio.** No se puede ofrecer a otras empresas.

## La API y el MCP, lado a lado

| Tema | La API ya conectada | El MCP |
|---|---|---|
| Bandeja del banco (P-51) | No la da | No la da |
| Contar lo asentado sin categoría | Sí | Sin herramienta. El informe de resultados quizá muestre el importe de esa cuenta, no cuántos movimientos son. Por confirmar |
| Compañía de prueba | Sí, ya responde | No hay |
| Solo lectura | La pone el código | La da el permiso |
| Estado aquí | Lee la compañía de prueba | Sin activar |

**Tres confusiones frecuentes:**

- Las «facturas por revisar» del MCP son de proveedores. No son los pendientes del banco.
- La herramienta que importa movimientos **escribe** en QuickBooks. No los lee.
- Hay tres productos parecidos:

| Producto | Dónde corre | ¿Llega a los pendientes del banco? |
|---|---|---|
| **Este MCP** | Lo aloja el proveedor | No hay herramienta para eso |
| MCP abierto | Se instala en un equipo propio y usa la misma API | No |
| Conector para el asistente del Project Manager | Dentro de ese asistente | Sí, con confirmación de la persona |

La fuente de los dos últimos es el [hallazgo del 21 de diciembre](../../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md).

## Cómo funciona

Hay dos usos, y cada uno pide un acceso distinto.

**Ver qué herramientas hay.** Basta con las claves de la aplicación; nadie tiene que entrar.

```mermaid
sequenceDiagram
    participant Agente
    participant ClavesQuickBooks
    participant McpQuickBooks
    Agente->>ClavesQuickBooks: Pide acceso con las claves de la aplicación
    ClavesQuickBooks-->>Agente: Acceso para ver la lista
    Agente->>McpQuickBooks: Pide la lista de herramientas
    McpQuickBooks-->>Agente: Nombre, descripción y datos que pide cada una
```

**Usar una herramienta.** Hace falta que una persona autorice la compañía, igual que con la API.

```mermaid
sequenceDiagram
    participant Persona
    participant Agente
    participant ClavesQuickBooks
    participant McpQuickBooks
    Persona->>ClavesQuickBooks: Autoriza la compañía y los permisos
    ClavesQuickBooks-->>Agente: Acceso y clave de renovación
    Agente->>McpQuickBooks: Llama a una herramienta
    McpQuickBooks->>McpQuickBooks: Comprueba permiso y compañía registrada
    McpQuickBooks-->>Agente: Resultado o error
```

La dirección del servidor es `https://mcp.quickbooks.intuit.com/mcp`.

## Qué herramientas hay

Son 59 al 2026-12-31. La que vale es la [lista oficial](https://developer.intuit.com/app/developer/qbo/docs/get-started/develop-your-mcp-app/mcp-tools), porque cambia.

| Área | Solo leen | Cambian o preparan algo | Permiso de lectura |
|---|---|---|---|
| Reportes y lista de productos | 16 | — | `foundations.tools.businessreports.read` |
| Compañía | 1 | 1 | `foundations.tools.companyprofile.read` |
| Importar movimientos | — | 1 | No tiene |
| Facturas de proveedores y sus pagos | 3 | 5 | `payables.tools.bill.read` y `payables.tools.billpayment.read` |
| Clientes | 1 | 1 | `contact.tools.customer.read` |
| Facturas de venta, también recurrentes | 2 | 11 | `sales.tools.invoice.read` |
| Presupuestos | 1 | 5 | `sales.tools.estimate.read` |
| Ajustes de ventas | 1 | 1 | `sales.tools.settings.read` |
| Enlaces de pago | 1 | 3 | `sales.tools.payment-link.read` |
| Catálogo de productos | 1 | 2 | `catalog.tools.item.read` |
| Documento y vista previa | 2 | — | Los de ventas |

## Qué haría falta para activarlo

Nada de esto está pedido. Va en orden:

1. Que el Gerente autorice trabajar con datos reales y diga si pueden pasar por un modelo de lenguaje (P-03).
2. Confirmar el país de cada compañía (TI-2.1) y elegir las cinco que entrarían.
3. Crear un espacio de trabajo nuevo con la opción «Only my organization» y registrar las compañías.
4. Crear una aplicación de tipo «AI app».
5. **Quitar los permisos de escritura.** Vienen marcados de fábrica.
6. Llenar el cuestionario de evaluación y esperar la aprobación.
7. Guardar las claves como las de la API: nunca en documentos, mensajes ni el repositorio.
8. Autorizar **una** compañía y empezar por `company_info`, que solo devuelve nombre, sector y región.

## Errores y topes

| Qué pasa | Qué significa | Qué se hace |
|---|---|---|
| 401 | El acceso falta o venció | Renovarlo y repetir |
| 403 | Falta el permiso o la compañía no está registrada | Revisar los permisos y la lista del espacio de trabajo |
| Responde 200 con `isError` | La herramienta falló aunque la respuesta parezca buena | Leer el contenido; nunca tomarlo como dato |
| Se pasa el tope | Más de 10 peticiones por segundo por aplicación, o de 200 por minuto por compañía | Esperar, cada vez más, antes de repetir |

Para pedir ayuda se guarda el `intuit_tid` de la respuesta, sin claves.

## Reglas del proveedor sobre los datos

- Hay que declarar si los datos van a un modelo de IA externo, cuál es, en qué región y con qué contrato.
- Está prohibido usarlos para entrenar o mejorar modelos.
- Hay que declarar si quedan en la memoria, el historial o los registros del agente, y por cuánto tiempo.
- Hay que declarar si el agente cambia algo sin aprobación. El proveedor pide confirmar con la persona antes de cada cambio.

Estas reglas se unen a P-03: sin esa autorización no se puede responder el cuestionario.

## Por confirmar

| Qué | Quién |
|---|---|
| País de cada compañía | Tecnología (TI-2.1) |
| Cómo entraría la sexta: otro espacio de trabajo, o la firma del contador externo, que registra a sus clientes | Tecnología, con el proveedor |
| Si el informe de resultados muestra las cuentas «Uncategorized» | Se ve al probarlo |
| Si las existencias se llevan en QuickBooks | Project Manager |

## Fuentes

Documentación oficial del proveedor, consultada el 2026-12-31:

- [Guía de inicio](https://developer.intuit.com/app/developer/qbo/docs/get-started/develop-your-mcp-app/mcp-onboarding-guide)
- [Herramientas](https://developer.intuit.com/app/developer/qbo/docs/get-started/develop-your-mcp-app/mcp-tools)
- [Permisos](https://developer.intuit.com/app/developer/qbo/docs/learn/scopes#current-scopes-for-quickbooks-mcp)
- [Preguntas frecuentes](https://developer.intuit.com/app/developer/qbo/docs/get-started/develop-your-mcp-app/mcp-faq)
- [Buenas prácticas](https://developer.intuit.com/app/developer/qbo/docs/get-started/develop-your-mcp-app/best-practices)
- [Errores](https://developer.intuit.com/app/developer/qbo/docs/get-started/develop-your-mcp-app/troubleshooting)
- [Requisitos para aplicaciones con IA](https://developer.intuit.com/app/developer/qbo/docs/go-live/publish-app/platform-requirements#ai-apps-and-mcp)
