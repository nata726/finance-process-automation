"""Lo que pasa con un PDF recién bajado: se registra si es nuevo y nunca queda dos veces."""

import hashlib
from pathlib import Path


def guardar_descarga(registro, carpeta, temporal, proveedor, cuenta, clave, datos, nombre, lectura, validacion):
    """Devuelve lo que se cuenta como nuevo, o None si esa factura ya estaba.

    Si estaba pero su PDF se había perdido, lo repone. Si llegó con otros datos, guarda los dos y queda por revisar."""
    carpeta, temporal = Path(carpeta), Path(temporal)
    huella = hashlib.sha256(temporal.read_bytes()).hexdigest()
    previa = registro.misma(proveedor, datos.get("numero"), huella)
    if previa:
        nombre = f"{Path(nombre).stem}-{huella[:8]}.pdf"
    que = registro.registrar(proveedor, cuenta, clave, datos, nombre, lectura, validacion, huella)
    if que == "repetida":
        destino = carpeta / (previa or {}).get("archivo", nombre)
        if previa and not destino.is_file():
            temporal.replace(destino)
            registro.completar(proveedor, previa["clave"], datos, huella)
        temporal.unlink(missing_ok=True)
        return None
    temporal.replace(carpeta / nombre)
    return {"fecha": str(datos["fecha"] or ""), "numero": datos["numero"], "archivo": nombre, "lectura": lectura,
            "validacion": "requiere_revision" if que == "distinta" else validacion["estado"]}
