---
tipo: diseno
estado: propuesto
fecha: 2026-12-29
tarea: T6
vigencia: vigente
---

# Puntos de fidelidad: modelo automatizado

**Estado:** propuesto · **Fecha:** 2026-12-29, ajustado el 2026-12-30 con la lectura del ERP · **Validación:** pendiente del Project Manager

Cómo saldría este reporte con la [plataforma de datos](../../04-automatizacion/plataforma-de-datos/README.md). Parte del [modelo de hoy](2-modelo.md). Las tablas están en la [lista única](../../04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md#lista-de-tablas).

**Relación con el modelo anterior.** La sección 7 del [modelo](2-modelo.md) ya proponía un modelo futuro el 16 de diciembre, antes de ver el paso a paso del 21, y avisa que hay que revisarlo. Este documento lo actualiza en datos, selección y reporte. Sus invariantes siguen valiendo: sin reclamos automáticos, sin entrar a cuentas personales y sin concluir «sin puntos» con una cuenta por mirar. El Project Manager valida uno solo: este.

## 1. Qué pregunta responde

«Loyalty points report?». **Explícito.** Puede ser una confirmación vuelo por vuelo, un informe de saldos por programa o ambos: **Por confirmar** (G-4.1). Este modelo responde la primera: **qué vuelos de la empresa generaron puntos y cuáles no**.

## 2. De dónde sale

| Fuente | Qué aporta | Canal propuesto | Estado |
|---|---|---|---|
| Cargos de viaje | Fecha de compra, importe, comercio, titular de la tarjeta y marca empresa o personal | La lectura de gastos del ERP, la misma del proceso 1 | La lectura los describe; falta el acceso de servicio (P-74) y ver cuántos llegan con categoría |
| Reserva | Viajero, ruta, fecha y tiquete | La aporta el Project Manager. La agencia en línea prohíbe el acceso automatizado (P-31) | Por confirmar (P-42) |
| AAdvantage Business, cuenta de la empresa | La actividad con millas | **Una persona entra y entrega la actividad; el sistema la lee** | Propuesto |
| LifeMiles | Solo consta un intento con una cuenta personal | Sin decidir (contradicción 6) | Por confirmar |
| Otros programas | — | Fuera del primer alcance | Lista por recibir (P-T6-09) |
| Decisiones del Project Manager | «No», «N/A - Personal», «Exp» [H 17] | Hoja de entradas | «Exp», por confirmar (PM-4.3) |

La propuesta ponía estas cuentas bajo navegación automática. La aerolínea exige permiso escrito para programas y su sitio pide captcha y código. El sistema no resuelve ninguno de los dos.

### Qué aporta el ERP a este reporte

**La lista de entrada: qué cargos de viaje hay que mirar.** El resultado, si el vuelo dio puntos, sale de la aerolínea.

- **El cargo dice quién pagó, no quién voló.** El viajero, la ruta, la fecha del vuelo y el tiquete no vienen en la lectura: los da la reserva.
- **Un cargo de viaje sin categoría en el ERP** se busca por el nombre del comercio y queda «por revisar». En la muestra de desarrollo la categoría faltaba en cuatro de cada diez gastos. — Explícito (lectura)
- **Un cargo no es un vuelo.** Un tiquete puede traer varios cargos, y un cargo puede ser una silla o una maleta.

Los campos están en la [tabla común](../../04-automatizacion/plataforma-de-datos/1-modelo-de-datos.md#qué-llena-la-lectura-del-erp).

## 3. Qué se guarda como original

- El cargo y el valor previo de la columna de puntos, sin interpretarlo.
- La reserva: tiquete, viajero, ruta, fecha y estado.
- La actividad del programa tal como la entregó la persona, con el periodo que cubre.
- La consulta: qué cuenta se miró, quién entró y cuándo.

**Nunca se guarda:** contraseñas ni códigos.

## 4. Cómo se normaliza y con qué identificador

| Dato | Regla |
|---|---|
| Tiquete | Aerolínea emisora y número, como texto. Si falta el número, el viaje se guarda igual con su identificador interno. Cada tramo es una fila de `loyalty.segments` |
| Cargo | Se enlaza aparte: puede no tener tiquete o ser un servicio |
| Fechas | Compra, asiento, vuelo y abono, por separado |
| Viajero y titular de la tarjeta | Dos campos. No siempre son la misma persona |
| Canal de compra | Directo o agencia. No decide la cuenta de millas |
| **Dueño de los puntos** | Empresa o viajero. Obligatorio en cada cuenta y en cada resultado |
| Movimiento de millas | Cuenta e identificador del programa. Si no hay, huella con cuenta y número de repetición |
| Naturaleza | Acumulación, redención o reverso |

**Sin tiquete:** se buscan candidatos por viajero, fecha y ruta exactas, y solo se acepta uno único. Una línea nunca confirma dos vuelos.

## 5. Qué decide el sistema y qué decide una persona

```mermaid
flowchart TB
    vuelo["Vuelo de la empresa"]
    volado{"¿Ya se voló?"}
    porVolar["Por volar"]
    acceso{"¿Se pudo mirar la cuenta?"}
    pendienteAcceso["Pendiente de acceso"]
    aparece{"¿Aparece con puntos?"}
    propuesto["Propuesto: con puntos"]
    margen{"¿Pasó el margen y se miraron todas?"}
    pendiente["Pendiente o en revisión"]
    sinPuntos["Propuesto: sin puntos"]
    vuelo --> volado
    volado -->|"No"| porVolar
    volado -->|"Sí"| acceso
    acceso -->|"No"| pendienteAcceso
    acceso -->|"Sí"| aparece
    aparece -->|"Sí"| propuesto
    aparece -->|"No"| margen
    margen -->|"No"| pendiente
    margen -->|"Sí"| sinPuntos
```

**El sistema:**

- aplica la selección de hoy: descarta lo personal, lo comprado en la agencia en línea, otras aerolíneas y hoteles, **con su motivo**. Es la práctica del 21, sin validar (PM-4.1);
- confirma puntos solo si la actividad del programa los muestra. Comprar el tiquete no prueba nada;
- dice «sin puntos» solo si pasó el margen **y** se miraron todas las cuentas que tocan. Si falta una, queda en revisión;
- mientras no haya un margen aprobado, **no concluye «sin puntos»** (P-T6-M03);
- separa siempre las millas de la empresa y las del viajero.

**Las personas:** el Project Manager confirma cada resultado, resuelve los dudosos y decide si se reclama. El titular autoriza el uso de su cuenta. El sistema nunca reclama.

## 6. Qué reporte alimenta

`reporting.vw_loyalty` → hoja `04_Loyalty_Programs`.

- **Resumen:** vuelos con puntos y sin puntos. Los pendientes y bloqueados van aparte.
- **Detalle por tramo:** compañía, viajero, aerolínea, canal, fechas, ruta, programa, dueño de los puntos, cuenta mirada, resultado y motivo.
- **Seguimiento:** volver a mirar desde, reclamar hasta, responsable y decisión.
- **Encabezado:** fecha de corte, periodo cubierto y cuentas que faltaron.

Los saldos por programa se añaden solo si el Gerente los pide.

## 7. Qué pasa si algo falla

| Caso | Qué hace el sistema |
|---|---|
| Captcha, código o bloqueo | Se detiene y avisa. El vuelo queda «pendiente de acceso»; los demás siguen |
| La actividad no cubre la fecha del vuelo | «No se puede saber». Pide de nuevo la actividad |
| Paga una persona y viaja otra | En revisión. No elige cuenta |
| Vuelo cancelado | Sale de puntos y pasa a vuelos cancelados, sin desaparecer |
| Pagado con un crédito de viaje | No genera cargo: solo entra si alguien lo aporta |
| Millas revertidas | Conserva el abono, registra el reverso y reabre el caso |
| Movimientos repetidos | Los conserva y pregunta si es un bono |

Una mejora posible, que requiere aprobación: avisar **antes del vuelo** si la reserva no lleva el número de la empresa. Después puede ser tarde para corregirlo.

## 8. Con qué se prueba

Todos con datos ficticios. Hoy tienen prueba los casos 9 y 10, y en parte los casos 1 a 4. Los demás faltan.

| # | Entrada | Resultado esperado |
|---|---|---|
| 1 | Vuelo de empresa que aparece con puntos | Propuesto; confirmado cuando lo aprueba una persona |
| 2 | No aparece y voló hace dos días, con un margen de prueba de siete | Pendiente, con fecha para volver a mirar |
| 3 | No aparece, pasó el margen y falta mirar una cuenta | En revisión; nunca «sin puntos» |
| 4 | Igual, con todas las cuentas miradas | «Sin puntos», con fecha límite y sin reclamo automático |
| 5 | La cuenta pide captcha y nadie entra | «Pendiente de acceso»; el resto sigue |
| 6 | Cargo personal | Fuera, con motivo |
| 7 | Comprado en la agencia en línea | Fuera, según la práctica del 21. Lo confirma el Project Manager |
| 8 | Cargo pequeño de la aerolínea, sin reserva | «No es un vuelo» o en revisión |
| 9 | Dos vuelos iguales y una sola línea sin tiquete | Los dos a revisión |
| 10 | La misma actividad dos veces | Ninguna fila nueva |
| 11 | El mismo movimiento en la cuenta de la empresa y en la personal | Dos movimientos, uno por dueño. **Hoy fallaría** |

## 9. Qué existe, qué falta y quién responde

**Existe**, sin validar por el Project Manager:

- [`t6.py`](../../../laboratorio/finanzas/procesos/t6.py): aplica las reglas sobre evidencia que anota una persona. Aún no incluye la selección del 21.
- [`comprobador.html`](../../../laboratorio/finanzas/puntos/comprobador.html): compara vuelos con la actividad pegada, sin conexión ni claves. Es la base del canal propuesto.
- [`memoria.py`](../../../laboratorio/finanzas/puntos/memoria.py) y [`normalizar_millas.py`](../../../laboratorio/finanzas/puntos/normalizar_millas.py): guardan y clasifican movimientos.
- [`servicio/millas.py`](../../../laboratorio/finanzas/servicio/millas.py): trabajo que se recupera tras un corte. En LifeMiles entra con el acceso guardado y espera a la persona si piden un código. Ese ingreso automático **está sin decidir** (contradicción 6 de las [decisiones](../../00-decisiones.md)).

**Hay que corregir antes de usarlo:** la memoria no guarda la cuenta, la vía de AAdvantage trata la actividad como si fuera del viajero, y el comprobador concluye «No registrado» con plazos que nadie ha aprobado (P-T6-M03).

| Falta | Quién responde |
|---|---|
| Vuelo por vuelo, saldos o ambos; y si se quiere recuperar millas | Gerente (G-4.1, G-4.2) |
| Margen de espera y quién aprueba un reclamo | Gerente (P-T6-M03) |
| Si entran cuentas personales, hoteles y autos | Gerente (P-T6-M02) |
| Si se abandonó la revisión por la agencia en línea | Project Manager (PM-4.1) |
| Cómo se selecciona y qué significa «Exp» | Project Manager (PM-4.2, PM-4.3) |
| Lista de programas y sus administradores | Project Manager (P-T6-09) |
| Programa y número de socio de cada viaje, sin traerlos al repositorio | Project Manager (PM-4.4) |
| **Un ejemplo de vuelo con puntos en la cuenta de la empresa** | Project Manager (P-T6-01) |
| Una muestra sin datos reales de la actividad de la cuenta | Project Manager (P-42) |
| Autorización del titular de la cuenta y buzón del código | Project Manager (PM-4.5) |
| Quién entra a la cuenta si el Project Manager no está | Gerente (P-66) |
| Cada cuánto se actualiza | Por confirmar (P-T6-02) |
| Uso del código por un sistema y equipo donde corre | Tecnología (TI-4.1, TI-4.2, P-61) |
| Acceso de servicio a los gastos del ERP y la descripción original del banco, que a veces trae el tiquete | Tecnología (P-74) |
