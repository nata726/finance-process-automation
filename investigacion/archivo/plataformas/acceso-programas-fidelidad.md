---
fecha: '2026-12-10'
tipo: investigacion
tema: fidelidad
tarea: T6
estado: borrador
pedido: ../pedidos/2026-12-10-acceso-programas-fidelidad.md
validacion: pendiente
vigencia: respaldo
---

# Acceso a programas de fidelidad sin compartir contraseñas

## Pregunta y respuesta corta

Respuesta al [pedido de fidelidad](../pedidos/2026-12-10-acceso-programas-fidelidad.md).

**Explícito documental:** el acceso actual depende en algunos casos de códigos enviados a otras personas; Daniel figura como administrador de una cuenta empresarial de American Airlines. Fuente: [observación](../../../docs/02-entendimiento/sesiones/2026-12-09-observacion.md), [S 31:01–31:26], [S 38:16].

**Inferido — hipótesis para diseño:** identificar primero el producto, la titularidad y el rol permitido; priorizar roles nominales del programa y una consulta supervisada. Un gestor de secretos no sustituye la delegación del proveedor ni resuelve el control de acceso al correo.

## Opciones verificadas por programa

| Programa o vía | Hallazgo | Requisitos y límites | Fuente y etiqueta |
| --- | --- | --- | --- |
| AAdvantage Business | Existe portal de gestión para Travel Managers con seguimiento de millas y actividad empresarial, además de panel de informes | Identificar el programa real y quién puede asumir el rol; no se confirmó un rol exclusivo de lectura ni exportación por vuelo | [F1], Explícito sobre el portal; permisos concretos Por confirmar |
| Incorporación a AAdvantage Business | La inscripción se anuncia gratuita; exige representación autorizada y datos fiscales de la empresa | Las condiciones de acceso/canje y elegibilidad del viaje siguen siendo aplicables; no se cotizó una integración | [F1], Explícito; elegibilidad de la empresa Por confirmar |
| Iberia On Business | Existen Autorizador, Administrador, Agente de Viaje y Participantes | La FAQ exige que Autorizador y Administrador sean empleados, no agentes o consultores externos; nombramientos mediante su procedimiento de atención | [F2], Explícito; no asumir que una prestadora externa puede ser Administrador |
| Delegación en On Business | Se pueden designar agentes de viaje; sus capacidades incluyen acciones de gestión y reserva | No equivale a acceso inocuo de solo lectura. Confirmar elegibilidad, alcance y restricciones antes de solicitarlo | [F2], Explícito sobre roles; control mínimo propuesto Inferido |
| Puntos empresariales frente a Avios personales | On Business y el programa personal son conceptos distintos; la FAQ de socios indica compatibilidad entre acumulación empresarial y Avios personales | No tratar el medio de pago como prueba suficiente de una única cuenta de destino | [F3], Explícito en compatibilidad; conclusión de control Inferida |

## Cómo comprobar un vuelo

**Inferido — hipótesis de procedimiento de consulta:** partir del vuelo documentado y su fecha, comprobar elegibilidad y vinculación al programa, buscar la actividad acreditada en el portal autorizado y registrar «confirmado», «pendiente de acreditación» o «requiere aclaración». Conservar la referencia de la evidencia en el destino aprobado, no saldos ni credenciales aquí. Fuentes: capacidades de [F1–F3] y objetivo observado [S 37:45–39:26], [S 44:35].

**Por confirmar:** descarga de un informe por vuelo, precisión de las referencias, actualización y APIs para consultar la actividad de la cuenta concreta. Las fuentes consultadas no acreditan una API pública para leer el historial de fidelidad de estas cuentas. Esto no significa que no exista una integración contractual.

## Código por correo y gestores compartidos

| Opción de diseño | Ventaja | Riesgo o requisito | Etiqueta y respaldo |
| --- | --- | --- | --- |
| Rol nominal del proveedor | Reduce dependencia de una sesión personal | Validar que el rol exista y sea elegible; evitar permisos de reserva o canje innecesarios | Inferido de [F1], [F2] |
| Gestor empresarial de secretos | Puede centralizar acceso y revocación bajo política del equipo | No concede permiso contractual para compartir identidad ni resuelve los códigos de otra persona; producto, auditoría y política Por confirmar | Inferido; problema observado [S 31:01–31:26], [S 42:11–42:52] |
| Responsable y suplente para el reto | Permite detener y retomar una consulta supervisada | No reenviar automáticamente códigos, copiar sesiones ni autorizar lectura general de buzones | Inferido; restricciones del [protocolo](../../README.md) |
| Integración oficial acordada | Puede desacoplar consulta de navegador personal | API, contrato, scopes y costo no verificados | Por confirmar |

No se solicitan usuarios de programas, números de afiliación, contraseñas ni códigos. El metadato permitido es quién administra, qué rol se necesita y cómo se autoriza la consulta.

## Diferencias que requieren revisión

**Explícito documental:** Daniel plantea un criterio inicial ligado a la tarjeta usada [S 41:18–41:46]. **Inferido:** contrastarlo con las condiciones de acumulación empresarial y personal antes de convertirlo en regla; no corregir ni validar la regla de negocio solo a partir de esta investigación.

**Por confirmar:** producto exacto que la nota denomina «Advantage», entidad contratante, región, rol de lectura, permisos de delegación, API, informe disponible y plazo aplicable de acreditación. Hay contenido regional distinto en las FAQ; no se fija un plazo universal.

## Fuentes oficiales

Consultadas el 2026-12-10; ninguna se consultó mediante login.

- [F1: AAdvantage Business, funcionamiento y portal](https://www.aa.com/pubcontent/en_US/aadvantage-business/how-it-works.html).
- [F2: On Business, FAQ Colombia y roles](https://www.iberia.com/co/empresas/on-business/preguntas-frecuentes/).
- [F3: compatibilidad del programa empresarial y personal](https://www.iberia.com/us/faqs/iberia-club/partners/).

## Límites

Borrador de investigación, no diseño aprobado. No se verificaron cuentas reales ni se compararon gestores comerciales. La identidad del administrador observada solo corresponde a la cuenta citada, no a todos los proveedores.
