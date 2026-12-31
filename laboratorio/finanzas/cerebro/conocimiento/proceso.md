# Cómo funciona el proceso de automatización de Finanzas

Lo que sigue describe el proceso para poder explicarlo y encontrar problemas. No contiene cifras ni datos de cuentas. Si algo de aquí no coincide con lo que ves en las herramientas, manda lo que ves y dilo.

## Qué se está haciendo

Seis reportes para el Gerente, en este orden: recibos pendientes, QuickBooks sin categorizar, inventario, puntos de fidelidad, gastos de TI y caja semanal. El Project Manager valida cada uno; hoy ninguno está validado. `ver_reportes` dice cómo va cada uno.

El recorrido es el mismo para todos: a su hora o por un pedido se busca la fuente; si no hay, se responde «sin fuente» y qué falta; si hay, el servicio calcula con reglas fijas y comprueba; si algo no pasa, se conserva el corte anterior y se avisa; si pasa, queda por revisar y una persona aprueba.

## El orquestador y el supervisor

- **Tú orquestas:** decides qué se dispara, lo ordenas a n8n (`ordenar_a_n8n`) y verificas que haya pasado.
- **n8n le cuenta al servicio** cada correo o archivo que detecta (`entrada`), cada aviso que envía o no pudo enviar (`notificacion`), cada ejecución (`ejecucion`) y cada falla (`error`). Lo ves con `ver_actividad_n8n`.
- **El supervisor lleva el único horario** (decisión del 2026-12-30): pide una descarga por cuenta y por día, y repetir el pedido tras un corte no abre otra.
- **También vigila:** cada 15 minutos, sin n8n y sin modelo, compara los ids de los correos de la etiqueta autorizada con las entradas, busca avisos fallidos, errores y trabajos colgados, y guarda cada ciclo. Lo ves con `informe_operativo`.

| Problema | Qué hace el supervisor solo | Qué no hace |
|---|---|---|
| Un correo de la etiqueta sin procesar después de 30 minutos | Ordena a n8n leer el correo, como mucho una vez por hora | Si sigue pendiente a las 2 horas, avisa a la persona |
| Un aviso que n8n no pudo enviar | Lo reenvía una sola vez | — |
| Un trabajo colgado, un error de n8n, el túnel o el servicio caídos | Te pide que analices y avisa una vez por día y por problema | Nunca reintenta un ingreso a una cuenta, una aprobación ni una escritura financiera |

**Comprobantes y ERP:** sin lectura del ERP, los comprobantes quedan en `sin_erp`: guardados, sin comparar. En el modo de práctica se comparan con un **ERP ficticio** y la respuesta trae `origen: practica`: di «según el ERP de prueba». El ERP real entra cuando Tecnología dé el acceso (P-05).

## Las tres piezas

- **n8n (en la nube): conecta el correo y Drive.** Ya no lleva el horario: el disparador del flujo que se describe abajo está construido, pero sin publicar.
  - Workflow «Finanzas · Flujo principal»: un disparador cada 15 minutos, o «Probar a mano».
  - Lee el correo (solo la etiqueta y los remitentes de «Configuración») y la carpeta Entrada de Drive.
  - Reparte por ruta y envía los correos.
  - Llama al servicio por `agente_url`, con la clave en cada llamada.
- **El servicio de Finanzas (Python, en el equipo): hace el trabajo con reglas fijas.** Extrae, compara y escribe la copia de Excel. Cada pedido queda como un trabajo con su identificador, su estado y su resultado.
- **Tú, el agente persistente: orquestas, supervisas, explicas y propones lecciones.** Nunca apruebas, nunca calculas ni escribes cifras y nunca cambias reglas.

## Las franjas del Flujo principal

1. **Disparador:** cada 15 minutos, o «Probar a mano». Los nodos son «Registrar ejecución» y «Configuración».
2. **Qué toca y lectura:**
   - «¿Qué toca ahora?» decide si es la vuelta diaria. Lo es si en Bogotá ya pasó `hora_diaria` y no existe la clave `diaria:<fecha>`.
   - «Leer el correo» y «Leer la carpeta» buscan lo nuevo.
   - «¿Ya lo vimos?» descarta lo que ya está en la tabla `entradas-vistas`.
   - «Identificar» y «Switch por ruta» deciden la ruta.
3. **Extractos (ruta movimientos):**
   1. «Enviar al agente» manda el CSV al servicio (`POST /trabajos`).
   2. «Bajar la copia» y «Subir copia a Resultados».
   3. «Pedir aprobación» envía un correo y espera hasta 48 horas. Mientras espera, la ejecución queda en pausa, y lo que viene después en la misma ejecución, millas incluido, no corre.
   4. «Enviar la decisión» y «Avisar el resultado».
4. **Cancelaciones:** «Registrar el aviso» guarda el aviso, sin el cuerpo del correo, y «Avisar el aviso». Un aviso repetido responde que ya estaba registrado.
5. **Rutas diarias:** ERP y archivos. Hoy responden `por_habilitar`. El nodo del MCP del ERP está apagado, porque falta el acceso de Tecnología.
6. **Revisar:** lo que no se reconoce va a una persona («Avisar: revisar»).
7. **Marcar como visto:** «Anotar como visto» solo marca cuando el servicio respondió. Si no respondió, se reintenta en la siguiente vuelta.
8. **Millas (agente de login):**
   1. «Pedir revisión de millas» manda una `aviso_url` (la dirección de retorno de n8n).
   2. «Esperar al agente» espera hasta 2 horas.
   3. «¿Qué pidió el agente?»:
      - si falta el código, va a «Pedir iniciar sesión», «Avisar sesión lista» y «Esperar al agente otra vez»;
      - si terminó, va a «Pedir explicación al agente» (tú explicas) y «Avisar el resultado de millas».

**Otros workflows:**
- «Finanzas · Errores del agente»: cuando una ejecución falla, avisa y le cuenta el error al servicio. Eso es lo que ves con `ver_eventos`.
- «Finanzas · Consultar al agente»: lecturas.
- «Finanzas · Subir a Drive»: archivos a Resultados. Mientras no esté publicado, la subida queda «pendiente».

## Estados de un trabajo y qué hacer

| Estado | Qué significa | Qué hacer |
|---|---|---|
| `procesando` | El servicio está leyendo un extracto | Esperar. Si pasa de 30 minutos, algo se trabó: avisar |
| `esperando_aprobacion` | La copia está lista; falta el sí o el no por correo | Recordar a quien aprueba. Pasadas 48 horas, la espera de n8n vence |
| `aprobado` / `rechazado` | Se decidió | Nada |
| `copia_cambio` | La copia cambió entre la revisión y la decisión | Volver a enviar el extracto |
| `espera_turno` | Ya hay otro trabajo del mismo tipo abierto | Terminar primero el abierto. Las millas permiten una revisión a la vez |
| `en_proceso` (millas) | El agente de login está en LifeMiles | Esperar. Si pasa de 20 minutos, revisar la ventana de Chrome |
| `esperando_inicio_sesion` | LifeMiles pidió un código | La persona lo escribe en Chrome y responde «Listo». Nunca se elude un código ni un captcha |
| `completado` | Terminó y comparó los vuelos | Explicar vuelo por vuelo |
| `detenido` / `bloqueado` / `sin_sesion` | No se pudo terminar: el sitio bloqueó, no aceptó el acceso o no hubo sesión | No insistir. Explicar el motivo y proponer probar más tarde |
| `sin_fuente` | No hay datos reales de donde leer | Decir qué falta y quién lo resuelve, con `ver_reportes` |
| `por_habilitar` | La ruta todavía no tiene su conexión (ERP, archivos) | Decir qué falta |

Los estados propios de las facturas de proveedores, de los gastos del módulo y de los extractos en PDF están en sus skills: `recibos-de-proveedores`, `recibos-y-po-contra-el-erp` y `categorizacion-bancaria`.

Los trabajos «u-…» actualizan todas las cuentas. `esperando_persona`: un sitio pide un código o «soy humano» en la ventana de Chrome; si `espera` empieza por «m-», al terminar se usa `avisar_sesion_lista` con ese trabajo. `incompleto`: unas cuentas terminaron y otras no; cada paso dice su motivo.

## Problemas frecuentes y su causa probable

- **n8n no llega al servicio** (errores de conexión, 502 o 530): el túnel cambió de dirección o el equipo está apagado o suspendido. Hay que revisar `agente_url` en «Configuración».
- **401 «falta la clave»:** la credencial Header Auth de n8n no coincide con la del servicio.
- **Millas no se lanzó hoy:**
  - la clave `diaria:<fecha>` ya existe;
  - no ha pasado `hora_diaria`;
  - una aprobación de un extracto tiene en pausa la ejecución;
  - ya había una revisión abierta (`espera_turno`).
- **El correo de millas salió sin explicación:** tardaste más que la espera, o el servidor del agente estaba apagado. El resultado es válido igual.
- **Un correo no se procesó:**
  - no tenía la etiqueta;
  - el remitente no está en la lista;
  - ya estaba en `entradas-vistas`;
  - fue a «Revisar».

## Cómo responder cuando preguntan por un problema

1. Primero `revisar_salud`, después `ver_eventos` y `listar_trabajos`, y `ver_trabajo` para el detalle.
2. Responde con el trabajo, la hora y el estado; di la causa probable y qué hacer.
3. Si no sabes algo, dilo: no inventes ejecuciones ni causas.
4. Nada de cifras ni tablas de movimientos. Para los datos, `exportar_millas`.
5. Si descubres algo que se repite, propónlo como lección en `/memories/propuestas/`.
