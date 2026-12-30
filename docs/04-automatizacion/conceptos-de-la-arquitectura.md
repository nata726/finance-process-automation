---
tipo: indice
estado: borrador
fecha: 2026-12-11
vigencia: vigente
---

# Conceptos de la arquitectura

> **Vigencia (2026-12-23).** Las definiciones siguen valiendo. No valen los ejemplos que ponen T4 primero (hoy manda el [orden del correo del Gerente](../00-inicio.md)) ni «Slack primero»: el canal está por decidir ([P-55](../01-contexto/preguntas-abiertas.md)).

**Estado:** borrador · **Fecha:** 2026-12-11

Guía corta para abordar la [propuesta agéntica](../archivo/04-propuesta-agentica/propuesta-agentica.md) y la [arquitectura mínima](../archivo/04-propuesta-agentica/arquitectura-minima.md), sobre todo en las conversaciones con Fabián. Cada concepto trae qué es, qué significa en nuestro caso y dónde se decide. Los términos del negocio, como Plaid o PO, están en el [glosario](../01-contexto/glosario.md).

## 1. El agente y sus partes

| Concepto | Qué es | En nuestro caso |
|---|---|---|
| **Agente** | Un programa que usa un modelo de lenguaje para decidir qué paso dar y llama a herramientas para darlo | El asistente de Daniel |
| **Flujo o automatización fija** | Una secuencia de pasos que siempre se ejecuta igual, sin que un modelo decida | La descarga de un extracto con un recorrido grabado |
| **Instrucciones** | El texto que le dice al agente quién es y cómo trabaja | Lo general de los MD de Daniel |
| **Skill** | Un procedimiento escrito para una tarea, que el agente carga solo cuando lo necesita | Una por tarea: T4, después T6 y T9 |
| **Herramienta** | Una función de código que el agente puede llamar, por ejemplo «leer extracto» o «registrar en el Excel» | Las cifras las calcula siempre una herramienta, nunca el modelo |
| **Subagente** | Un agente auxiliar con sus propias herramientas, al que el principal le delega una parte | El lector de correo y el navegador supervisado, los dos sin permiso de escritura |

## 2. Cómo vive 24/7

| Concepto | Qué es | En nuestro caso |
|---|---|---|
| **Agente persistente** | Un agente que no se apaga al terminar una conversación: tiene un objetivo, se despierta solo y retoma donde quedó | Que el asistente funcione aunque Daniel no esté |
| **Harness** | El armazón del agente: instrucciones, skills, herramientas, subagentes y controles | Deep Agents, de código abierto |
| **Runtime** | Lo que lo mantiene vivo: guarda el estado, lo despierta y lo deja esperando | En un servidor propio, en la nube o dentro del ERP. Se decide con Fabián y con P-03 |
| **Estado y punto de control** | Lo que el agente lleva hecho, guardado en una base de datos para no perderlo si algo falla | Es la base de datos que preguntó Fabián |
| **Pausa para aprobación** | El agente se detiene, guarda su estado y espera el sí de una persona sin gastar recursos | Daniel aprueba desde Slack antes de que se escriba nada |
| **Programación** | Una ejecución a una hora fija, por ejemplo cada día a las 8 | La revisión diaria de extractos y accesos |
| **Evento** | Algo que despierta al agente: un mensaje, un archivo nuevo, un aviso | Daniel escribe, o llega un extracto |
| **Canal** | Por dónde se habla con el agente | Slack primero; WhatsApp después, si hace falta |

## 3. Cómo se conecta a la información

| Concepto | Qué es | En nuestro caso |
|---|---|---|
| **API** | Una puerta oficial de un sistema para que otro programa lea o escriba datos | La de nómina, que está en gestión |
| **Integración** | Una conexión ya hecha entre dos sistemas | Plaid trae las cuentas de EE. UU. al módulo de gastos |
| **Exportación** | Sacar los datos de un sistema en un archivo o por API | Lo que preguntamos a Fabián sobre el módulo de gastos (P-29) |
| **MCP** | Un estándar para que un agente use las herramientas de un sistema. Lo describe el [glosario](../01-contexto/glosario.md) | El ERP ya tiene uno. Fabián revisa qué le falta |
| **Niveles de acceso** | De la A a la E: archivos, correo, integración, usuario propio y sesión supervisada | Cada cuenta tiene el suyo en el [mapa de accesos](../02-entendimiento/IFCORE-619-mapa-de-flujos-y-accesos.md) |
| **Registro de accesos** | El catálogo de cuentas habilitadas que el agente consulta antes de actuar | Así el asistente sabe qué tiene y pide lo que falta |

## 4. Credenciales y seguridad

| Concepto | Qué es | En nuestro caso |
|---|---|---|
| **Identidad de servicio** | Un usuario del propio sistema, no de una persona, para lo que corre solo | El asistente no usa la identidad de Daniel |
| **Gestor de secretos** | Un lugar protegido donde viven las contraseñas y claves; las usa el código y el modelo no las ve | Lo preguntamos a Fabián (P-30, P-32) |
| **OAuth** | Una forma de dar permiso a una aplicación sin entregarle la contraseña | Para leer un correo con el permiso de su titular (P-11) |
| **Solo lectura** | Permiso para mirar sin poder cambiar nada | Todo lo que lee el asistente, salvo el registro aprobado |
| **Instrucción inyectada** | Texto escondido en un correo o una página que intenta darle órdenes al agente | Por eso quien lee correo o navega no puede escribir |
| **Traza y registro de evidencia** | El historial de lo que hizo el agente y de dónde salió cada dato | Daniel aprueba viendo la evidencia |

## 5. El navegador supervisado

| Concepto | Qué es | En nuestro caso |
|---|---|---|
| **Navegador automatizado** | Un navegador que controla un programa: abre páginas, hace clic y descarga | Entra a las páginas para traer los extractos |
| **Entrega al titular** | El agente le pasa el navegador a una persona para que inicie sesión y luego lo recupera | El titular entra y pone su código; el modelo nunca ve la contraseña |
| **Recorrido grabado** | Los pasos de una descarga guardados como script, que se repiten sin el modelo | Descargas predecibles, sin que el modelo lea cifras |
| **Lista blanca** | Los únicos dominios a los que el navegador puede ir | Uno por cuenta; el resto se bloquea |
| **Sandbox** | Un entorno aislado donde corre algo que no se controla del todo | Separa el navegador del resto del sistema |
| **Sesión guardada** | Cookies que mantienen la sesión iniciada entre ejecuciones | No se usa por defecto; solo con la aprobación de Miki |

## 6. Dónde se instala

| Concepto | Qué es | En nuestro caso |
|---|---|---|
| **Local** | Corre en el equipo de una persona | Sirve si solo lo usa Daniel, pero no es 24/7 |
| **Servidor propio** | Un equipo de la empresa siempre encendido | La opción B de la arquitectura mínima |
| **Empaquetado** | El programa listo para instalarse sin pasos manuales | Lo que mencionó Fabián: no todo necesita Docker |
| **Docker o contenedor** | Una forma de empaquetar un programa con todo lo que necesita, para que corra igual en cualquier servidor | Según el caso, lo decide Fabián |
| **Nube gestionada** | Un proveedor lo hospeda y lo opera | LangSmith; depende de P-03 |
| **Dentro del ERP** | El agente pasa a ser parte de la plataforma | La opción C, a largo plazo (R5) |

## 7. Del método

| Concepto | Qué es | En nuestro caso |
|---|---|---|
| **Hipótesis** | Una propuesta que todavía no compromete el diseño | Toda la propuesta agéntica, hasta validar el modelo de T4 |
| **Modo sombra** | El agente propone, pero su resultado no se usa; se compara con lo que hace la persona | El primer escalón de cada agente |
| **Escalones de autonomía** | Sombra → sugerencia → aprobación previa → ejecución con revisión | Sube por tipo de caso, con los umbrales de Miki |
| **Prueba mínima** | Un ensayo con datos ficticios que demuestra la parte de mayor riesgo | Se hace en el laboratorio antes de elegir dónde vive el asistente |
