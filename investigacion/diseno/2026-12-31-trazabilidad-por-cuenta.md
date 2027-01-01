---
tipo: diseno
estado: hipotesis
fecha: 2026-12-31
vigencia: vigente
tarea: IFCORE-619
tareas: [T7, T10, T6]
agentes: [finanzas, cuentas, puntos]
cuentas: [adobe, amazon, uber, lifemiles]
pedido: trazabilidad de acceso y entrega por cuenta
---

# Del intento de acceso al documento entregado

## Qué resuelve

**Explícito.** El [tablero de 25 pasos](https://app.excalidraw.com/s/1j9WfGqAFYY/7Lr9A3lexIW) y el [recorrido de una cuenta](../../docs/05-orquestacion/recorrido-de-una-cuenta.md) describen el proceso. Esta nota cubre la diferencia entre el recorrido deseado y lo que se puede demostrar con los registros. La revisión corresponde a la versión de escena `48c8b8ed`. La fuente del estado operativo es el registro del servicio.

**Hallazgo.** En [registro.py](../../agente/integraciones/cuentas/registro.py), `resumen_por_cuenta` suma una unidad por fila de corridas, incluidas las fallidas y las abiertas. Su indicador de éxito corresponde a una corrida completada. Esto impide saber con precisión cuántas veces se autenticó la cuenta. En [correr.py](../../agente/integraciones/cuentas/correr.py), `con_traza` infiere el resultado de la verificación con la secuencia de pantallas. Que cambie la pantalla no demuestra por sí solo la identidad final.

**Propuesta.** Conservar el histórico y denominar su métrica «corridas registradas». Contar las entradas confirmadas desde la primera fecha con evidencia del portal y de la identidad. Indicar «sin dato» para periodos anteriores. Si el acceso tuvo éxito y más tarde falló Drive, contar una entrada y una entrega por verificar.

## Flujo

```mermaid
flowchart TD
  A["1–2 · Chat o supervisor del agente"] --> B{"¿Falta algo exigible?"}
  B -->|No| S["Omitir y seguir sin iniciar sesión"]
  B -->|Solo entrega incierta| R
  B -->|Solo entrega local validada| N
  B -->|Sí| C["3–5 · Permiso, destino y visita aislada"]
  C --> D{"¿Qué muestra el portal?"}
  D -->|Acceso aparente| I{"¿Empresa y perfil coinciden?"}
  D -->|6 · Comprobación humana| H["Pausar y avisar al responsable"]
  D -->|7 · Rechazo o bloqueo| X["14 · Cerrar con causa y siguiente acción"]
  D -->|8–13 · Verificación| H
  H -->|Persona completa el reto en el portal| I
  H -->|Vence o se cancela| X
  I -->|No o sin evidencia| X
  I -->|Sí| E["15–18 · Comparar, descargar y validar por documento"]
  E -->|Dudoso| P["17 · Separar para revisión"]
  E -->|Correcto| N["19–21 · n8n comprueba carpeta y existencia antes de subir"]
  N --> R{"22 · ¿Drive confirma archivo, carpeta y huella?"}
  R -->|Sí| V["Registrar entrega creada o reutilizada"]
  R -->|No| U["Entrega incierta · conciliar antes de repetir"]
  X --> F["23–24 · Cierre local y aviso de cierre a n8n"]
  P --> F
  U --> F
  V --> F
  F --> Q{"¿Quedan cuentas?"}
  S --> Q
  Q -->|Sí| B
  Q -->|No| Z["25 · Excel, cobertura y pendientes"]
```

Cada documento se resuelve por separado. El cierre espera el resultado de todas las piezas de la visita. Si solo se revisó Drive, cerrar la tarea de entrega sin inventar un ingreso.

## Agentes y etapas

**Lectura del árbol actual.** El [núcleo](../../agente/README.md) interpreta el pedido. El [supervisor](../../agente/nucleo/supervisor.py) separa vigilancia y agenda diaria. El [servicio](../../agente/servicio/recorrido.py) ordena Adobe, Amazon, LifeMiles, Drive y Excel. Una recuperación tras reinicio puede requerir pedir de nuevo el recorrido. El [navegador](../../agente/integraciones/cuentas/navegacion.py) reconoce pantallas y dirige la descarga. La persona atiende controles de seguridad. El modelo explica excepciones con datos filtrados. Las decisiones de permiso, cálculo, validación y entrega corresponden al código.

| Paso del tablero | Control propuesto y evidencia de aceptación |
|---|---|
| 1–2 | Resolver empresa, proveedor, cuenta, periodo, regla y vigencia. Si ya se cumplió, anotar omisión. Una revisión del supervisor no cuenta como visita. |
| 3–5 | Antes de abrir, comprobar destino y reserva. Registrar solicitante, inicio UTC y corrida. Separar visita, intento de autenticación y sesión ya vigente. Una pantalla desconocida se deriva a revisión. |
| 6–7 | Ante comprobación humana, esperar a la persona. Ante rechazo de acceso, parar sin insistir y registrar causa. Continuar con cuentas independientes. |
| 8–13 | El tablero plantea una vía por correo y una espera de 90 segundos. Se conserva como requisito pendiente de autorización y revisión. La alternativa propuesta usa n8n para avisar al responsable. La persona verifica en el portal. Registrar cada reto, actor, tiempo y resultado observable sin guardar el valor. |
| 14 | Comprobar el perfil y la empresa, incluso con sesión vigente. Si falta evidencia o la cuenta es otra, detener antes de descargar. Guardar un nombre normalizado de etapa. |
| 15–18 | Comparar con los identificadores previos. Descargar solo pendientes. Validar referencia, tipo, periodo, cuenta y contenido. Separar nuevos, repetidos y dudosos. Conservar la referencia al ingreso de origen. |
| 19–22 | Resolver el destino privado. Buscar por carpeta, identidad lógica y versión. Confirmar la huella independiente. Una respuesta perdida obliga a comprobar primero el efecto en destino. |
| 23–24 | El cierre local incluye fin, resultado, motivo y siguiente acción. Solicitar la fila de seguimiento también para errores y corridas sin novedades. Registrar por separado el envío pendiente. |
| 25 | Preparar el resumen por cuenta con corte, cobertura y faltantes. El archivo entregado aporta evidencia para conciliación. El registro financiero se revisa aparte. |

## Acceso por cuenta

**Inferido a partir del [mapa de accesos](../../docs/02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md).** A permite archivos aprobados, B requiere autorización independiente de correo, C corresponde a una integración oficial, D a un usuario propio con rol limitado y E a navegación supervisada donde esté permitida. Confirmar el nivel efectivo de cada cuenta antes de habilitarla.

| Ámbito | Evidencia y límite |
|---|---|
| Adobe | Hay evidencia de acceso y entrega. Mantener intervención humana ante retos. Validar cada par factura y recibo por referencia. |
| Amazon y Amazon Business | El tablero documenta Amazon en fase de prueba y su flujo de verificación pendiente de publicación. Distinguir pedidos, líneas y envíos. No extender acceso a Business por asociación. |
| Uber y Lyft | Por confirmar el inventario por compañía y la vía permitida. Priorizar C o A cuando estén disponibles. Un viaje y sus ajustes forman una unidad distinta a una mensualidad. |
| LifeMiles | Solo lectura supervisada. Verificar aislamiento de memoria por cuenta antes de ampliar. Las millas siguen su propio proceso. |
| Gusto, Expedia, Airbnb, Booking y aerolíneas | Proveedores en estudio. Separar nómina, soportes de viaje y puntos. Confirmar condiciones y permisos individuales antes de usar navegador. |

## Datos

**Propuesta.** Relacionar trabajo → corrida → visita → intento → reto. Asociar cada documento al ingreso de origen y cada entrega a una versión de documento y su destino. El ámbito mínimo es empresa, proveedor y cuenta interna. Un alias puede cambiar o repetirse. Conservar la versión de la regla mensual. La clave actual de entregas por cuenta y mes requiere migración en copia antes de ampliar a otro proveedor.

| Indicador | Unidad que se cuenta |
|---|---|
| Visitas | Aperturas efectivas del portal, incluso si fallan |
| Inicios de sesión | Intentos distintos, con sus éxitos y rechazos separados |
| Entradas comprobadas | Visitas con identidad y empresa verificadas, distinguiendo sesión nueva y reutilizada |
| Verificaciones | Retos distintos por intento, método, demora y desenlace observable. Presentación desconocida si no hay señal |
| Documentos y entregas | Versiones validadas y entregas confirmadas por destino, diferenciando creación de reutilización |

**Copia de seguimiento propuesta.** La hoja de n8n tendrá Ingresos con una fila por corrida de acceso y Documentos con una fila por entrega verificada. Actualizar por ID estable. Conservar corrida de origen y ejecución de entrega. La cola local guarda el aviso hasta recibir confirmación. Si solo falla la hoja, reenviar esa fila. La consulta de documentos restringe enlaces según permisos. No multiplicar ingresos al cruzarlos con archivos.

## Seguridad

**Propuesta.** Guardar exclusivamente identificadores internos, etapa, tiempos y resultados permitidos. Excluir mensajes de correo, números de verificación, credenciales, sesiones, capturas y cuerpos de error. El aviso de n8n solo identifica la solicitud y su vencimiento. Una notificación no concede acceso. Renovar la comprobación de identidad y vigencia al continuar. No iniciar lectura de buzones a partir del correo asociado a un usuario. Por confirmar la resolución de P-11.

## Operación

**Explícito.** El tablero muestra la agenda diaria apagada. Confirmar la configuración efectiva antes de tocarla. Mantener un único responsable del horario. La vigilancia periódica del supervisor no justifica entradas repetidas. El [diseño de servidor](../../docs/05-orquestacion/agente-en-servidor.md) requiere responsable, continuidad, copias y recuperación probada.

**Inferido.** El flujo mensual de [n8n](../../agente/integraciones/n8n/README.md) limita el destino organizado a Adobe. Conservar `Subscription Receipts / proveedor / AAAA-MM / alias`. Resolver por carpeta aprobada y no por el primer nombre encontrado. En [drive.py](../../agente/integraciones/cuentas/drive.py) verificar por separado si el archivo ya existía y si la huella procede del destino. Un nombre igual con contenido diferente exige revisión. Ante caída, conciliar lo enviado antes de repetir. Conservar el último corte válido. Si el servicio está caído, avisar al responsable y seguir el procedimiento manual.

## Prueba mínima propuesta

Usar las [pruebas de recorrido](../../agente/pruebas/test_recorrido.py), [registro](../../agente/pruebas/test_cuentas_registro.py), [Drive](../../agente/pruebas/test_cuentas_drive.py) y [entrega](../../agente/pruebas/test_entrega.py) como punto de partida. En una copia aislada verificar con datos ficticios lo siguiente.

1. Mismo alias en dos proveedores. Un rechazo y un acceso correcto dejan dos corridas, una entrada confirmada y ninguna mezcla de documentos.
2. Una visita con sesión vigente trae dos documentos. Se cuenta una entrada, cero autenticaciones nuevas y dos versiones.
3. Se pierde el acuse después de subir y falla la hoja. La recuperación confirma el archivo antes de reenviar solo la fila. No abre el portal ni genera una segunda copia.
4. Un reto vence y el aviso llega después. La cuenta queda en espera de revisión. El siguiente proveedor puede continuar. Ningún registro contiene el valor de verificación.

## Preguntas abiertas

**Revisión preliminar según los [ocho criterios de viabilidad](../../docs/04-automatizacion/criterios-de-viabilidad.md).** No sustituye el dictamen técnico.

| Criterio | Evidencia o decisión pendiente |
|---|---|
| Acceso | Titular y Tecnología confirman permisos por cuenta, vía admitida y revocación. |
| Integración | Reutilizar supervisor, registro, flujos y conectores del ERP y QuickBooks. Confirmar versión desplegada. |
| Datos | Finanzas define documentos exigibles, volumen, fecha y moneda por proveedor. |
| Cálculo | Contrastar contadores por ID con un corte conocido y separar decisiones humanas. |
| Seguridad | Resolver P-11, permisos de destino y retención. Verificar que los registros estén depurados. |
| Operación | Definir servidor, costos, responsable suplente, respaldo, control de caídas y acceso desde el teléfono. |
| Autonomía | Confirmar autorización de agenda y límites de revisión. Mantener pagos y envíos externos fuera del recorrido. |
| Prueba mínima | Reproducir los cuatro casos en el servicio y conservar el resultado depurado. |
