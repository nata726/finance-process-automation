---
tipo: viabilidad
diseno: "Trazabilidad por cuenta, entrega comprobada y recuperación"
tareas:
  - T10
agentes:
  - asistente de Finanzas
veredicto: viable-con-condiciones
fecha: "2026-12-31"
estado: borrador
vigencia: vigente
---

# Viabilidad: trazabilidad por cuenta

**Diseño revisado:** ficha de trazabilidad por cuenta y su material de referencia, contrastados con el código · **Veredicto:** viable con condiciones · **Estado:** borrador · **Validación:** pendiente del equipo de TI y del Project Manager

Se revisa con los [criterios de viabilidad](../criterios-de-viabilidad.md). El recorrido completo está en [el recorrido de una cuenta](../../05-orquestacion/recorrido-de-una-cuenta.md) y las tablas, en el [modelo de datos](../plataforma-de-datos/1-modelo-de-datos.md#el-registro-local-tabla-por-tabla).

## Resumen

- **Qué se construyó:** un registro que distingue pedir, visitar, autenticarse y entrar; cuentas de varios proveedores que no se mezclan; una entrega a Drive que se comprueba; y la forma de seguir después de un corte sin repetir documentos.
- **En qué va:** el registro de accesos ya está en el agente. Lo demás está construido y probado en una copia del proyecto, con datos inventados. Se instaló el 2026-12-31. Faltan la primera entrega real y lo que va en n8n.
- **Veredicto:** viable con condiciones. Lo que falta para operar depende del plan de n8n, del servidor y de decisiones de la empresa.

## Criterios

| # | Criterio | Resultado | Evidencia | Condición o motivo |
|---|---|---|---|---|
| 1 | Acceso | Con condiciones | Adobe entra con cuentas reales autorizadas | Cada proveedor nuevo necesita su autorización. Leer buzones para el código sigue sin autorizar (P-11) |
| 2 | Integración | Cumple | Usa el mismo agente, el mismo registro y los mismos flujos de n8n. El ERP sigue en solo lectura | — |
| 3 | Datos | Cumple | La migración se ensayó sobre una copia del registro real: mismos conteos, integridad correcta y vuelta atrás idéntica | Unas entregas viejas no dicen de qué proveedor son: hay que confirmarlo al migrar |
| 4 | Cálculo | Cumple | Los totales salen de los hechos anotados, no del modelo de lenguaje | — |
| 5 | Seguridad | Cumple | El registro no guarda correos completos, claves, códigos ni el contenido de los documentos. Hay una prueba que lo busca | El rol de quien consulta el resumen no se distingue todavía (escenario 22) |
| 6 | Operación | Con condiciones | Un corte se retoma sin repetir documentos | Hoy depende de un equipo personal y de un plan activo de n8n (P-61) |
| 7 | Autonomía | Cumple | El horario sigue apagado. Entrar y subir piden permiso; consultar, no | — |
| 8 | Prueba mínima | Cumple | [Los 22 escenarios](#los-22-escenarios) | Falta repetir lo principal con Drive real |

## Condiciones

| Condición | Quién | Pregunta |
|---|---|---|
| Instalar el código cuando termine la prueba en curso con las cuentas de Adobe | Responsable del proyecto | — |
| Autorizar la migración del registro real | Responsable del proyecto | — |
| Activar un plan de n8n y publicar el flujo nuevo | Responsable del proyecto y contraparte técnica | P-61 |
| Decir de qué empresa es cada cuenta | Project Manager | P-65 |
| Confirmar qué documento muestra de quién es la sesión en Adobe y Amazon | Responsable del proyecto, con la página real | — |
| Servidor y gestor de claves | Contraparte técnica | P-61 |

## Hallazgos

| Hallazgo | Riesgo | Qué se hizo |
|---|---|---|
| El resumen contaba corridas y las llamaba ingresos | Una falla antes de abrir la página sumaba como si se hubiera entrado | Cada cosa es un hecho aparte. De lo anterior se dice «sin dato» |
| Dos correos distintos se podían ver iguales al taparlos | Mezclar facturas de dos cuentas en la misma carpeta | Una marca interna las distingue, sin guardar el correo |
| La entrega de cada mes no llevaba el proveedor en su llave | Dos proveedores con el mismo nombre de cuenta se pisaban | Llave nueva y migración reversible. Mientras no se migre, el agente se niega a pisar la fila y lo avisa |
| El flujo de Drive toma la primera carpeta que encuentra | Con dos carpetas iguales, el documento podía ir a la equivocada | El flujo propuesto se detiene |
| El flujo de Drive no detecta un archivo con el mismo nombre y otro contenido | Quedaban dos archivos con el mismo nombre | El agente y el flujo propuesto lo dejan para una persona |
| «En Drive» se contaba por un solo camino de los dos que hay | El resumen decía que faltaba lo ya entregado | Cuentan los dos |
| Una cuenta con la clave rechazada no entregaba ni lo ya bajado | Documentos listos que no llegaban | Se entregan sin entrar a la cuenta |

**Corrección a la ficha:** el flujo publicado no devuelve la huella recibida sin más. La compara con la que calcula Drive. Lo que faltaba es que la respuesta diga de dónde sale; el contrato nuevo lo dice.

## Los 22 escenarios

Con datos, Drive y n8n inventados. — Probado (ficticio)

| # | Escenario | Obtenido | Estado | Riesgo que queda |
|---|---|---|---|---|
| 1 | Obligación ya cerrada | No entra; dice la próxima fecha | Pasa | Una factura extra del mismo mes se ve en la visita siguiente |
| 2 | Destino inaccesible | No entra y avisa | Pasa | — |
| 3 | Mismo alias en dos proveedores | Dos entregas separadas | Pasa | El registro real necesita la migración |
| 4 | Dos pedidos a la vez | Un solo trabajo | Pasa | — |
| 5 | Sesión que seguía abierta | Un acceso, sin autenticarse otra vez | Pasa | En Adobe queda «sin comprobar» hasta saber dónde se lee el titular |
| 6 | Código resuelto | Un reto con su desenlace, sin el número | Pasa | — |
| 7 | Código vencido o bloqueo | Se detiene esa cuenta; las demás siguen | Pasa | — |
| 8 | Aviso repetido | Solo sirve si el trabajo lo espera | Parcial | Falta el aviso con número de reto, abajo |
| 9 | Sesión de otra persona | Se detiene antes de bajar | Pasa | Necesita el mismo dato del escenario 5 |
| 10 | Dos facturas y un recibo | Mes a medias, tres entregas confirmadas | Pasa | — |
| 11 | Documento ilegible o que no cuadra | Queda por revisar | Pasa | Hoy se sube igual, marcado por revisar |
| 12 | Corte después de subir | Busca en Drive y no sube otra vez | Pasa | Con el flujo publicado vuelve a enviar, y el flujo no lo repite |
| 13 | Mismo nombre con otro contenido, o carpeta repetida | Se detiene sin reemplazar | Pasa | La carpeta repetida solo la ve el flujo propuesto |
| 14 | Huella devuelta sin prueba | Por verificar | Pasa | — |
| 15 | Reinicio con el archivo en el equipo | Entrega sin entrar | Pasa | — |
| 16 | Secretos en el registro | No hay | Pasa | — |
| 17 | Cierre incompleto | Conserva el corte anterior | Pasa | — |
| 18 | Otro proveedor en el flujo de Adobe | Rechazado sin crear carpetas | Pasa | — |
| 19 | Confirmación repetida | Una sola entrega contada | Pasa | — |
| 20 | Lista vacía sin explicación | Se dice que no cargó o no se entendió | Pasa | — |
| 21 | Permiso revocado durante la espera | — | Pendiente | Falta definir quién revoca y dónde queda |
| 22 | Alguien no autorizado consulta | La clave del servicio lo impide | Parcial | No se distingue una persona de otra ni queda el intento |

## El aviso cuando un sitio pide un código

Diseño propuesto, sin construir. — Propuesto

```mermaid
sequenceDiagram
    participant Agente
    participant Registro
    participant Aviso
    participant Persona
    participant Proveedor
    Agente->>Registro: Anota el reto y pausa la cuenta
    Agente->>Aviso: Manda reto, cuenta y vencimiento
    Aviso->>Persona: Pide resolverlo en el proveedor
    Persona->>Proveedor: Escribe el código en la ventana
    Agente->>Proveedor: Mira si ya se puede seguir
    Agente->>Registro: Anota quién, cuánto tardó y cómo terminó
```

- **El aviso no reanuda nada.** El agente sigue solo cuando ve en la página que la persona ya pasó. Un aviso repetido o de otro reto no cambia nada.
- **Qué se guarda:** número del reto, cuenta, proveedor, intento, hora, método, responsable, duración, resultado, vencimiento y motivo. Nunca el código.
- **«Soy humano» detiene esa cuenta.** Las demás siguen.
- **Antecedente:** el flujo «Finanzas · Códigos de Amazon» busca el código en el correo. Está sin publicar, le falta su credencial y depende de autorizar la lectura de ese buzón (P-11). No se amplía a otros proveedores.

## Vuelta atrás

- **Código:** se restaura la versión anterior de la carpeta del agente. El registro ampliado solo agrega tablas y columnas. La versión anterior abrió un registro ampliado, leyó y escribió bien. — Probado con datos inventados
- **Registro:** la migración nunca escribe sobre el original. Deja una copia y otra orden la revierte; si al revertir se perdería una fila, se niega.
- **Flujo de n8n:** se publica otra vez la versión anterior. El agente entiende las dos.

## Validación

Pendiente. Nada de esto se ha probado con Drive ni con cuentas reales, salvo el ensayo de la migración sobre una copia.
