"""Las rutas del Switch de n8n que todavía no tienen conexión. Dicen qué falta, sin inventar resultados."""

POR_HABILITAR = {
    "erp": {
        "mensaje": "La información del ERP todavía no está disponible para el agente.",
        "falta": "Acceso de solo lectura por MCP o API, que habilita Tecnología. "
                 "El lector ya existe y se probó con un ERP de prueba.",
    },
    "millas": {
        "mensaje": "Las millas y puntos todavía no se consultan desde el servidor.",
        "falta": "Probar LifeMiles con el navegador dentro del servidor. "
                 "AAdvantage y Expedia las mira una persona hasta tener permiso.",
    },
    "archivos": {
        "mensaje": "Los archivos de 36PP, Droneview y seguros todavía no entran al agente.",
        "falta": "Que el Project Manager confirme cómo llegan y validar las reglas de cada empresa.",
    },
}

# Los avisos de cancelación sí entran: se registran, y la búsqueda del abono queda pendiente.
FALTA_CANCELACIONES = "Buscar el abono de cada aviso en los movimientos de la copia y proponer el cierre."
CAMPOS_AVISO = {"mensaje_id": 200, "aerolinea": 80, "fecha": 10, "asunto": 200}

CUENTAS = ("tarjeta", "corriente")
PISTAS = {"tarjeta": ("tarjeta", "card", "credit"), "corriente": ("corriente", "checking")}


def cuenta_por_nombre(nombre):
    """La cuenta que dice el nombre del archivo. Si no dice ninguna, o dice dos, no se adivina."""
    nombre = (nombre or "").lower()
    halladas = [cuenta for cuenta, pistas in PISTAS.items() if any(p in nombre for p in pistas)]
    return halladas[0] if len(halladas) == 1 else None
