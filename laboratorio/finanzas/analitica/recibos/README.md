---
tipo: laboratorio
estado: borrador
fecha: 2026-12-29
vigencia: vigente
---

# Prueba de concepto: recibos pendientes

**Estado:** borrador · **Fecha:** 2026-12-29 · **Datos:** inventados · **Validación:** pendiente del Project Manager y de la contraparte técnica

Muestra el recorrido completo de un reporte, en un entorno de desarrollo: de la exportación del módulo de gastos a un corte, un Excel y una consulta de Power Query. Cubre los pasos 1, 2 y 5 del [plan de la prueba](../../../../docs/04-automatizacion/plataforma-de-datos/4-plataformas-microsoft.md#prueba-de-concepto-con-las-pruebas-gratuitas). No adelanta la fase del proceso ni usa el libro del Project Manager.

```mermaid
flowchart LR
    exportacion["Exportación inventada"]
    programa["Programa con controles"]
    corte["Corte en CSV"]
    reporte["Reporte en Excel"]
    consulta["Libro con Power Query"]
    comprobacion["Comprobación"]
    exportacion -->|"Lee"| programa
    programa -->|"Publica"| corte
    programa -->|"Genera"| reporte
    corte -->|"Actualiza"| consulta
    consulta -->|"Compara con el corte"| comprobacion
```

## Usarla

Desde la raíz del proyecto. Los resultados quedan en `~/PruebaRecibos`, fuera del repositorio.

| Paso | Orden | Debe pasar |
|---|---|---|
| 1 | `uv run --project laboratorio/finanzas python laboratorio/finanzas/analitica/recibos/prueba_recibos.py corte 1 --desde-cero` | Se crean el corte, el reporte y las consultas para pegar |
| 2 | En un libro nuevo, crear las consultas `Recibos_Origen` y `Recibos_PorTitular` con los textos de `~/PruebaRecibos/consultas` | La segunda se carga como tabla |
| 3 | La misma orden, con `corte 2` | Hay seis cargos nuevos y cinco recibos que llegaron |
| 4 | En el libro, actualizar todo y guardar | Los totales cambian sin copiar nada |
| 5 | La misma orden, con `comprobar` y la ruta del libro | Dice «COINCIDE» |

## Qué controla

- Un corte vacío, incompleto, ilegible o más viejo no reemplaza al anterior.
- Repetir el corte o cambiar el orden de las filas no cambia el resultado.
- Dos compras iguales sin identificador se conservan como dos.
- Un estado que no se reconoce va como «Por revisar» y no como pendiente.
- Power Query rechaza un corte cuyo número de filas o de pendientes no cuadra.

## Límites

- Los cargos, las personas y los estados son inventados. Falta una exportación real del módulo (TI-1.1).
- Las consultas no se han ejecutado en Excel: las pruebas automáticas solo revisan que usen los mismos nombres que el corte.
- El corte cuenta lo que dice el módulo. No detecta falsos pendientes ni lee los colores del libro.
- Un cargo que el módulo elimine detiene la publicación. Con datos reales hará falta decidir cómo se acepta esa baja.
