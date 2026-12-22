---
tipo: entendimiento
estado: borrador
fecha: 2026-12-21
tarea: T17
---

# T17 — Categorías al día en QuickBooks: entendimiento y modelo

**Estado:** borrador · **Creado:** 2026-12-21 · **Número de tarea:** provisional; lo confirma el Gerente ([P-39](../../01-contexto/preguntas-abiertas.md))

Expediente de las fases 1 y 2 de la [metodología](../../00-metodologia.md). La fuente principal es la [sesión del 2026-12-18](../../02-entendimiento/sesiones/2026-12-18-sesion-erp-quickbooks.md), citada como [N#]. Nada de esto está validado por el Project Manager.

## Para validar

- **Qué es:** llevar a QuickBooks, cada semana, la categoría que cada gasto ya tiene en el módulo de gastos.
- **Quién lo pide:** el Gerente quiere las categorías al día en QuickBooks los lunes a primera hora. — Explícito (Natalia, 2026-12-21)
- **Por qué:** hoy una empresa externa categoriza en QuickBooks cada mes, sin el recibo ni el contexto, y a veces clasifica mal [N12]. — Explícito
- **Qué decidió Natalia el 2026-12-21:** la automatización propone un lote y una persona lo aprueba; solo se escribe lo aprobado.

## Corrección del 2026-12-21

La [sesión del 2026-12-21](../../02-entendimiento/sesiones/2026-12-21-reportes-del-gerente.md) [R1] cambia el alcance de esta tarea:

- Lo que se entrega hoy cada lunes es un **reporte** de los movimientos del banco pendientes de categorizar, por compañía y por mes. Mide lo que les falta a los contadores externos [15:40]; el canal está por confirmar (P-55). Aplicar las categorías es el objetivo. — Explícito
- Son seis compañías; algunas no tienen módulo de gastos y sus categorías están en el Excel. — Explícito
- La categoría del módulo puede estar mal: el Project Manager corrigió una antes de usarla [15:50–15:51]. Al lote solo deberían entrar las ya revisadas. — Explícito el caso; la regla, Propuesta
- Si el proveedor no existe en QuickBooks, hay que crearlo [15:44]. — Explícito
- Esos pendientes **no se pueden leer ni aceptar por la API** de QuickBooks. — Explícito (documentación del proveedor)
- El modelo de abajo cambia la categoría de gastos ya registrados. Sirve para corregir lo mal clasificado; no produce el reporte de los lunes. Qué camino se toma es la pregunta P-51.

## 1. Proceso

**Hoy** — Explícito [N12]:
- En QuickBooks se registra la contabilidad: se crean las facturas y se categorizan los movimientos del banco.
- Una empresa externa categoriza los movimientos cada mes. Ya puso reglas que clasifican algunos comercios, sin contexto.
- El módulo de gastos tiene la información de primera mano, el recibo, y las mismas cuentas contables que QuickBooks: mismo nombre y misma numeración.
- Ya existe una conexión con QuickBooks, hecha por el equipo técnico, para presupuestos y facturas [N12], [N13].

**Lo que quiere el Project Manager** — Explícito [N12]: que lo categorizado en el módulo se sincronice a QuickBooks cada semana, después de cargar las categorías de esa semana. Lo imagina como un botón del módulo. Presenta como posible ahorro dejar de pagar a la empresa externa; no es un ahorro conseguido.

**Propuesto:**

```mermaid
flowchart LR
    agenda["Lunes temprano"] --> preparar["Preparar el lote"]
    preparar --> leerModulo["Leer gastos del módulo (falta P-05)"]
    preparar --> leerQb["Leer gastos de QuickBooks (falta P-49)"]
    leerModulo --> comparar["Emparejar y comparar cuentas"]
    leerQb --> comparar
    comparar --> lote["Lote esperando aprobación"]
    lote --> decision{"Aprueba el Project Manager"}
    decision -->|"Sí"| escribir["Escribir solo los cambios"]
    decision -->|"No"| nada["No se escribe nada"]
    escribir --> registro["Registro de cada cambio"]
```

## 2. Datos

| Dato | De dónde sale | Etiqueta |
|---|---|---|
| Gasto del módulo: fecha, comercio, tarjeta, valor, categoría y cuenta contable | Módulo de gastos, por su MCP | Explícito que existe [N12]; el acceso, Por confirmar (P-05, P-20) |
| Gasto de QuickBooks: fecha, valor, cuenta contable y versión del registro | QuickBooks, por su API | Inferido de su documentación; el acceso, Por confirmar (P-49) |
| Plan de cuentas | QuickBooks | Explícito que coincide con el del módulo [N12] |
| Movimientos del banco que QuickBooks tiene pendientes | QuickBooks | La API no los entrega ni permite aceptarlos — Explícito (documentación del proveedor, 2026-12-21; [P-51](../../01-contexto/preguntas-abiertas.md)) |

## 3. Reglas

**Política:** lo que no es claro no se toca. Todo es Propuesto y está por validar.

| Situación | Resultado |
|---|---|
| El gasto del módulo tiene un solo registro en QuickBooks con el mismo valor y tarjeta, y fecha dentro del margen, y la cuenta es distinta | Cambiar: entra al lote |
| Igual, y la cuenta ya coincide | No se hace nada |
| El gasto no tiene cuenta en el módulo | No se propone; primero se categoriza en el módulo |
| La cuenta del módulo no existe en QuickBooks | No se toca; lo revisa una persona |
| No hay registro en QuickBooks | No se toca |
| Hay más de un registro posible, o más de un gasto para un registro | No se elige; lo revisa una persona |
| El registro cambió en QuickBooks después de preparar el lote | No se fuerza; entra en el lote siguiente |

## 4. Control

- El lote se prepara solo; la decisión es de una persona. Sin aprobación no se escribe nada. — Decisión de Natalia, 2026-12-21
- Cada cambio guarda la cuenta anterior, la nueva, quién aprobó y cuándo, para poder deshacerlo.
- Antes de escribir en la contabilidad real: empresa de prueba de QuickBooks, varias semanas comparando sin escribir, validación del Project Manager y autorización del Gerente.
- La empresa externa y esta tarea no deben escribir a la vez sobre los mismos registros. — Por confirmar cómo se coordina

## 5. Preguntas

| Para | Pregunta |
|---|---|
| Project Manager | ¿Qué semana se corta y qué día se cargan las categorías en el módulo? |
| Project Manager | ¿La categoría del módulo siempre manda sobre la que puso la empresa externa? |
| Project Manager | ¿Qué se hace con un periodo ya cerrado en QuickBooks? |
| Project Manager | ¿Por dónde prefiere aprobar el lote: correo, chat o el módulo? |
| Tecnología | ¿La conexión actual con QuickBooks se reutiliza o se crea otra? ¿Hay empresa de prueba? (P-49) |
| Gerente y Tecnología | Los pendientes del banco no se pueden leer por la API: ¿qué camino se toma para el reporte de los lunes? (P-51) |
| Project Manager y Tecnología | ¿Cada compañía tiene su propia conexión? ¿Cuáles siguen en el Excel? (P-52) |
| Gerente | ¿Autoriza escribir en la contabilidad real después de las semanas de comparación? ¿La empresa externa sigue mientras tanto? |

## 6. Estado de la construcción

La lógica está construida y probada con un módulo y un QuickBooks inventados (laboratorio de Finanzas). No hay ningún acceso real. Construir antes de validar el modelo fue una decisión de Natalia, para tener algo que mostrar al pedir los accesos; el modelo sigue sin validar.
