---
tipo: diseño
estado: borrador
fecha: 2026-12-30
vigencia: vigente
---

# El agente en un servidor, con memoria persistente

Qué cambia para que el agente trabaje cada tanto sin depender de un equipo personal, y dónde queda registrado cada paso. Lo pidió la responsable del proyecto el 2026-12-30. — Explícito

**Estado.** El recorrido y los registros ya funcionan en un equipo personal. El servidor es *Propuesto*: falta que la empresa lo autorice y lo entregue ([P-03](../01-contexto/preguntas-abiertas.md), [P-61](../01-contexto/preguntas-abiertas.md)).

## Qué significa que esté vivo

Que reciba pedidos, revise lo pendiente, recuerde dónde quedó, espere a la persona cuando haga falta y siga después, con todo registrado. Está disponible siempre, pero solo trabaja cuando algo falta. — Explícito (responsable del proyecto)

| Componente | Responsabilidad |
|---|---|
| Supervisor | Horarios, pendientes y retomar lo que se cortó, sin duplicar |
| Agente | Entender lo que se pide y coordinar los pasos |
| Servicio de reglas | Validar, conciliar y preparar los reportes |
| Navegador | Entrar a los portales autorizados y descargar |
| ERP y [QuickBooks](../procesos/2-quickbooks-sin-categorizar/conexion-quickbooks/README.md) | Dar la información financiera, solo de lectura |
| n8n | Drive, correo y avisos |
| Almacenamiento | Trabajos, documentos, decisiones y progreso |
| Monitoreo | Notar que algo dejó de responder y avisar |

## Las tres pruebas para darlo por bueno

| Prueba | Qué tiene que pasar | Estado |
|---|---|---|
| Interrumpir una entrega | Retoma donde quedó, sin documentos repetidos | *Probado* con datos inventados: el proceso se mata antes de subir, después de subir y entre dos cuentas |
| Reiniciar el servicio | El supervisor retoma el mismo trabajo, una sola vez | *Probado* con datos inventados |
| Cerrar el computador | Sigue trabajando | *Pendiente*: solo se puede probar en el servidor |

**Lo que nunca se retoma solo:** una clave rechazada, una comprobación «soy humano» o un código sin responder. Los ve una persona. Si un trabajo se corta dos veces, también.

**Una corrida a la vez.** La terminal, el chat y el horario comparten un turno. Si está ocupado, no se entra a ninguna cuenta. Vale dentro de un mismo equipo.

**Señal de vida.** `GET /salud` dice si el servicio responde y hace cuántos minutos revisó el supervisor. Un monitoreo externo puede consultarla sin clave: no trae datos.

## El flujo completo y lo que se registra

Las líneas punteadas son lo que se escribe en el registro.

```mermaid
flowchart LR
    subgraph recorrido ["Lo que hace el agente"]
        horario["Se despierta cada 15 minutos"]
        pedido["O la persona lo pide"]
        revisar{"¿Falta algo y ya es hora?"}
        dormir["Esperar la próxima vuelta"]
        entrar["Entrar a la cuenta"]
        persona["La persona pasa la comprobación"]
        bajar["Bajar factura y recibo"]
        cuadra{"¿Cuadran?"}
        subir["Guardar en Drive"]
        avisar["Avisar lo que falta"]
    end
    subgraph registro ["Lo que queda registrado"]
        trabajos["Trabajos: qué se pidió y cuándo"]
        corridas["Corridas: cada entrada y su resultado"]
        documentos["Facturas y recibos: archivo y corrida"]
        entregas["Entregas: cuenta, mes y enlace"]
        bitacora["Bitácora: cada aviso, en orden"]
    end
    horario --> revisar
    pedido --> revisar
    revisar -->|"no"| dormir
    revisar -->|"sí"| entrar
    entrar -->|"si la piden"| persona
    entrar --> bajar
    persona --> bajar
    bajar --> cuadra
    cuadra -->|"sí"| subir
    cuadra -->|"no"| avisar
    revisar -.-> trabajos
    entrar -.-> corridas
    bajar -.-> documentos
    subir -.-> entregas
    avisar -.-> bitacora
```

## Cómo se sigue el rastro de un archivo

Cada entrada tiene un número de corrida. Con él se va de un archivo de Drive hasta el ingreso del que salió, y al revés. También dice quién lo pidió y, si falló, [por qué y qué hacer](recorrido-de-una-cuenta.md#si-algo-deja-de-funcionar).

```mermaid
flowchart LR
    drive["Archivo en Drive"]
    entrega["Entrega: cuenta y mes"]
    documento["Factura o recibo"]
    corrida["Corrida: la entrada a la cuenta"]
    avisos["Bitácora de esa corrida"]
    excel["Excel de facturas"]
    memoria["Memoria del agente"]
    drive -->|"su enlace"| entrega
    entrega -->|"su clave"| documento
    documento -->|"su número de corrida"| corrida
    corrida -->|"el mismo número"| avisos
    corrida -->|"se copia para leer"| excel
    avisos -->|"la lee antes de responder"| memoria
```

Los recibos bajados antes del 2026-12-30 no tienen número de corrida: se empezó a guardar ese día. — Confirmado

## Las piezas en el servidor

```mermaid
flowchart LR
    subgraph client ["Personas"]
        projectManager["Project Manager"]
    end
    subgraph gateway ["Entrada"]
        chat["Chat del asistente"]
        supervisor["Supervisor: único horario"]
    end
    subgraph service ["Servidor de la empresa (falta P-61)"]
        asistente["Agente"]
        servicio["Servicio de reglas"]
        navegador["Navegador con sesiones guardadas"]
    end
    subgraph datastore ["Disco del servidor, con copia diaria"]
        registros["Registro y bitácora"]
        memoria["Conversaciones y lecciones"]
        secretos["Gestor de claves"]
    end
    subgraph external ["Sistemas externos"]
        portal["Adobe y demás portales"]
        drive["Drive, por n8n"]
        modelo["Modelo de lenguaje (falta P-03)"]
    end
    projectManager <-->|"Pide y aprueba"| chat
    chat <-->|"Conversa"| asistente
    supervisor -->|"Pide a su hora"| servicio
    asistente <-->|"Encarga y consulta"| servicio
    servicio -->|"Pide la descarga"| navegador
    servicio -->|"Guarda cada paso"| registros
    asistente -->|"Recuerda"| memoria
    navegador -->|"Lee la clave"| secretos
    navegador -.->|"Entra y descarga"| portal
    servicio -.->|"Sube archivos"| drive
    asistente -.->|"Redacta"| modelo
```

## Las tres memorias

| Memoria | Qué guarda | Hoy | En el servidor |
|---|---|---|---|
| De los hechos | Corridas, documentos, entregas y bitácora | Persistente, en un equipo personal | En el disco del servidor, con copia diaria |
| De las conversaciones | Lo hablado y lo que quedó a medias | En el modo de desarrollo | En una base de datos |
| De las lecciones | Lo que una persona aprobó | En el modo de desarrollo | En la misma base, con aprobación de una persona |

Lo que pasó se responde siempre con la primera, nunca con lo que el modelo recuerde.

**Las conversaciones, por decidir.** El modo de desarrollo las guarda en una carpeta local. El servidor de producción de LangGraph pide una licencia, PostgreSQL y Redis ([documentación](https://docs.langchain.com/langsmith/deploy-standalone-server), consultada el 2026-12-30). Para el piloto puede bastar el modo de desarrollo con esa carpeta en un disco persistente, porque los hechos están en el registro propio. — Inferido. La licencia se decide antes de operar.

## Cada cuánto trabaja

- Cada 15 minutos revisa si hay algo pendiente. No entra a ninguna cuenta para eso.
- Entra a una cuenta como máximo una vez al día, y solo si le falta algo. Las facturas son mensuales: entrar más no trae datos nuevos y puede causar bloqueos.
- Una clave rechazada no se reintenta.

## Qué hay que adaptar

| Pieza | Hoy depende de | En el servidor |
|---|---|---|
| Claves | El Llavero del Mac | El gestor de claves que defina Tecnología |
| Navegador | Chrome abierto en el Mac | Chrome del servidor, con una carpeta de sesión por cuenta |
| «Soy humano» y códigos | La ventana del Mac | La persona entra a esa ventana desde su equipo, por una conexión privada |
| Encendido | Una terminal abierta | Servicios que se levantan solos si el servidor se reinicia |
| Contenedor | El que hay solo trae el servicio | Sumar cuentas, agente, supervisor y navegador |
| Hora | La del Mac | Fijar la zona horaria |

## Qué está listo para esa mudanza

Revisión del 2026-12-31, sin desplegar nada.

| Tema | Hoy | Falta |
|---|---|---|
| Reinicio | Reconoce lo que quedó a medias y sigue sin repetir documentos. La parte de las entregas se instaló el 2026-12-31; falta la primera entrega real | Que los servicios arranquen solos |
| Copia y restauración | Hay copias hechas a mano | Copia diaria y ensayo de restauración. Copiar con la orden de respaldo de la base, no el archivo abierto |
| Un solo equipo a la vez | Un candado impide dos corridas en el mismo equipo | Entre dos equipos no protege: por eso el registro se muda y no se copia |
| Supervisión | Dice hace cuánto revisó por última vez | Una alerta que salga desde otro lugar, para que avise también si el servidor se apaga |
| Claves | Llavero del Mac | Gestor de claves de la empresa (P-61) |
| Navegador | Una carpeta de sesión por cuenta | Probar una cuenta desde el servidor |
| n8n | Terminó el periodo de prueba: no ejecuta flujos | Un plan activo o su versión en el servidor |
| Costos | Sin calcular | Servidor, n8n y modelo de lenguaje: los cotiza quien los administre |

## El riesgo principal

Un portal puede bloquear la dirección de un servidor, según la contraparte técnica [27:15] (P-61). Por eso se prueba antes de mudar todo:

1. Mudar el agente, el servicio y los registros. **El registro se mueve, no se copia:** desde ese momento el equipo personal deja de entrar a las cuentas. Nunca los dos a la vez.
2. Probar **una** cuenta de Adobe desde el servidor durante una semana.
3. Si entra sin comprobaciones repetidas, mudar las demás. Si no, dejar solo el navegador en un equipo de la empresa siempre encendido; el resto sigue en el servidor.

La comprobación «soy humano» la pasa siempre una persona.

## Qué falta decidir

- [ ] Autorización para tener facturas, sesiones y claves en ese servidor (P-03). La da la empresa.
- [ ] Quién provee y administra el servidor, y dónde se guardan las claves (P-61).
- [ ] Continuidad de n8n, que hoy guarda los archivos en Drive.
- [ ] Quién recibe la alerta si el servicio o el supervisor dejan de responder.
- [ ] Cómo entra una persona a la ventana del navegador, por una conexión privada.
- [ ] Cómo se identifica quien usa el chat: el filtro actual solo sirve en un equipo personal.

**Validación:** pendiente de la contraparte técnica y del Project Manager.
