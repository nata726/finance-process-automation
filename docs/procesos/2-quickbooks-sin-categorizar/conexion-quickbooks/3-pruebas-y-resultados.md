---
tipo: evidencia
estado: borrador
fecha: 2026-12-31
vigencia: vigente
---

# 3. Pruebas y resultados

**Estado:** borrador · **Fecha:** 2026-12-31 · [Volver a la portada](README.md)

Hay dos clases de prueba. **Con el proveedor:** la compañía de prueba, que responde de verdad. **Con datos inventados:** un QuickBooks simulado, que permite provocar fallos.

## Con el proveedor, el 2026-12-31

| Qué se comprobó | Resultado |
|---|---|
| Autorizar desde el navegador y volver al programa | Funciona, después de registrar la dirección de retorno |
| Guardar la clave y leer el nombre de la compañía | Funciona |
| Consultar de nuevo sin volver a autorizar | Funciona |
| Leer el plan de cuentas | Funciona |
| Pedir el informe de movimientos sin categoría | Responde; esa compañía no tiene ninguno |

Fuente: la salida de `conectar` y `probar`, corridas por la responsable del proyecto. — Explícito

## Lo que falta comprobar

- [ ] **Que cuente bien un movimiento sin categoría.** Un cero no demuestra que el recuento funcione.
  1. En la compañía de prueba, crear un gasto con fecha de este año en la cuenta «Uncategorized Expense».
  2. Correr `probar`. Esa cuenta tiene que subir en uno.
- [ ] **La lectura desde el chat,** con el asistente encendido.
- [ ] **La clave después de 24 horas,** cuando el proveedor la cambia: basta con repetir `probar` al día siguiente.
- [ ] **Una compañía real.** Ver las [condiciones](4-pasar-a-companias-reales.md).

## Con datos inventados

Las pruebas están en [test_quickbooks_api.py](../../../../laboratorio/finanzas/pruebas/test_quickbooks_api.py) y, las del asistente, en [test_quickbooks.py](../../../../laboratorio/finanzas/cerebro/pruebas/test_quickbooks.py). Todas pasaron el 2026-12-31.

| Requisito | De dónde sale | Prueba |
|---|---|---|
| Solo lee, y solo lo permitido | Alcance del proceso 2 | `test_solo_lee_y_lo_que_no_esta_en_la_lista_no_sale` |
| La última clave se guarda antes de consultar | Tecnología [08:29] | `test_guarda_la_ultima_clave_antes_de_consultar` |
| Dos procesos no se pisan la clave | Tecnología [09:15] | `test_dos_a_la_vez_no_se_pisan_la_clave` |
| Una clave vencida pide volver a conectar, sin mostrarla | Tecnología [08:41] | `test_una_clave_vieja_pide_conectar_de_nuevo_sin_mostrarla` |
| Desarrollo y producción no se mezclan | Tecnología [08:41] | `test_los_datos_de_desarrollo_nunca_sirven_para_produccion` |
| Una respuesta ajena no conecta | Seguridad | `test_una_vuelta_que_no_es_la_pedida_no_conecta` |
| La clave no viaja a otro sitio | Seguridad | `test_no_sigue_un_reenvio_a_otro_sitio` |
| Lo asentado no se llama «pendiente» | P-51 | `test_cuenta_lo_asentado_sin_categoria_por_cuenta_y_no_lo_llama_pendiente` |
| Un informe incompleto no es cero | Control del modelo | `test_un_informe_incompleto_no_se_lee_como_cero` |
| Si una compañía falla, las otras salen | Control del modelo | `test_leer_todas_junta_lo_leido_y_una_falla_no_es_cero` |
| No muestra importes ni claves | Confidencialidad | `test_la_orden_probar_cuenta_sin_mostrar_importes_ni_claves` |
| El asistente avisa que es la compañía de prueba | Regla de práctica | `test_el_servicio_rotula_la_compania_de_prueba_como_practica` |
| Esta lectura no cuenta como fuente del reporte | P-51, G-2.1 | `test_leer_quickbooks_no_convierte_el_reporte_de_los_lunes_en_uno_con_fuente` |

**Para repetirlas,** desde `laboratorio/finanzas`. No usan red ni cuentas:

```bash
uv run pytest -q pruebas/test_quickbooks_api.py
```
