"""Las herramientas del agente, una por tema. Llaman al servicio de Finanzas que corre en el equipo y leen la memoria de millas.

El servicio hace el trabajo de forma determinista (navegador, reglas, Excel). Aquí solo se pide y se lee.
Para agregar una: se escribe en su archivo, se suma a la lista de abajo y a la tabla de `docs/05-orquestacion/orquestacion-del-agente.md`.
Si cambia algo fuera del equipo, también va en `PERMISOS` (`agente.py`).
"""

from .cruces import confirmar_cruce_facturas, rechazar_pareja_factura, ver_cruce_facturas, ver_pedidos_amazon
from .cuentas import (
    actualizar_cuentas,
    entregar_a_drive,
    novedades_al_empezar,
    obtener_facturas,
    ver_actividad,
    ver_cuentas,
    ver_facturas,
    ver_novedades,
)
from .extractos import leer_extracto_con_modelo
from .gastos import ver_comprobantes, ver_recibos_pendientes, ver_reporte_gastos
from .millas import (
    avisar_sesion_lista,
    exportar_millas,
    movimientos_millas,
    revisar_aadvantage,
    revisar_millas,
    subir_millas_a_drive,
)
from .n8n import ordenar_a_n8n, ver_actividad_n8n, ver_eventos
from .quickbooks import preparar_categorias_quickbooks, ver_categorias_quickbooks, ver_quickbooks
from .reportes import decidir_reporte, preparar_reporte, ver_corrida, ver_reportes
from .vigilancia import (
    estado_finanzas,
    informe_operativo,
    listar_trabajos,
    revisar_salud,
    ver_trabajo,
    verificar_correos,
)

__all__ = ["DE_MILLAS", "GENERALES", "novedades_al_empezar"]

# Las del agente principal y las de su subagente de millas. El orden es el que recibe el modelo.
GENERALES = [
    ver_reportes, preparar_reporte, ver_corrida, decidir_reporte, informe_operativo, estado_finanzas, revisar_salud,
    verificar_correos, ver_actividad_n8n, ver_eventos, ordenar_a_n8n, ver_comprobantes, listar_trabajos,
    ver_trabajo, leer_extracto_con_modelo, movimientos_millas, exportar_millas, revisar_aadvantage,
    avisar_sesion_lista, actualizar_cuentas, ver_cuentas, ver_novedades, entregar_a_drive, obtener_facturas,
    ver_facturas, ver_cruce_facturas, confirmar_cruce_facturas, rechazar_pareja_factura, ver_pedidos_amazon,
    ver_reporte_gastos, ver_recibos_pendientes, ver_categorias_quickbooks, preparar_categorias_quickbooks,
    ver_quickbooks, subir_millas_a_drive, ver_actividad,
]
DE_MILLAS = [
    revisar_millas, avisar_sesion_lista, movimientos_millas, ver_trabajo, exportar_millas, revisar_aadvantage,
]
