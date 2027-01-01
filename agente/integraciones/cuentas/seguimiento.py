"""La hoja de seguimiento en Drive: dos pestañas, «Ingresos» y «Documentos», copiadas del registro por un flujo de n8n.

El registro manda y la hoja lo refleja. Cada fila tiene su identificador: repetir el envío la actualiza, no agrega otra. Si la hoja
falla, se vuelve a mandar solo eso, sin entrar a ninguna cuenta ni subir documentos. Sin dirección configurada no hace nada.
"""

import hashlib
import json
import urllib.request
from http.client import HTTPException

from .actividad import documentos, ingresos

TITULOS = {
    "Ingresos": {"corrida": "Identificador de corrida", "fecha": "Fecha", "inicio": "Hora de inicio", "fin": "Hora de finalización", "proveedor": "Proveedor",
                 "cuenta": "Cuenta", "solicitante": "Solicitante", "modalidad": "Modalidad de acceso", "autenticacion": "Resultado de autenticación",
                 "extraccion": "Resultado de extracción", "nuevos": "Nuevos", "repetidos": "Repetidos", "pendientes": "Pendientes",
                 "entrega": "Resultado de entrega", "proxima_accion": "Próxima acción"},
    "Documentos": {"documento": "Identificador de documento", "corrida": "Identificador de corrida", "proveedor": "Proveedor", "cuenta": "Cuenta",
                   "periodo": "Periodo", "tipo": "Tipo documental", "referencia": "Referencia", "extraccion": "Fecha de extracción",
                   "entrega": "Fecha de entrega", "estado": "Estado", "creado": "Creado o reutilizado", "drive": "Referencia autorizada de Drive",
                   "verificacion": "Estado de verificación"}}
LOTE = 50


def _filas(registro):
    for hoja, vista in (("Ingresos", ingresos), ("Documentos", documentos)):
        titulos = TITULOS[hoja]
        for f in vista(registro):
            if hoja == "Ingresos" and f["extraccion"] == "en curso":
                continue  # se manda cuando termine
            fila = {titulo: "" if f[c] is None else str(f[c]) for c, titulo in titulos.items()}
            yield hoja, fila[next(iter(titulos.values()))], fila


def por_mandar(registro):
    """Las filas nuevas o que cambiaron desde la última vez que la hoja las confirmó."""
    estan = registro.en_la_hoja()
    salida = []
    for hoja, quien, fila in _filas(registro):
        huella = hashlib.sha256(json.dumps(fila, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
        if estan.get((hoja, quien)) != huella:
            salida.append((hoja, quien, huella, fila))
    return salida


def _mandar(url, clave, hoja, filas):
    pedido = urllib.request.Request(url, data=json.dumps({"contrato": 1, "hoja": hoja, "filas": filas}, ensure_ascii=False).encode(), method="POST",
                                    headers={"Authorization": f"Bearer {clave}", "Content-Type": "application/json"})
    with urllib.request.urlopen(pedido, timeout=60) as respuesta:  # noqa: S310 - la dirección es la de n8n, configurada
        dato = json.loads(respuesta.read().decode() or "{}")
    return set(dato.get("escritas") or []) if dato.get("hoja") == hoja else set()


def actualizar(registro, url, clave):
    """Manda lo que falte. Solo da por escrita la fila que la hoja confirma; las demás salen la próxima vez."""
    if not url or not clave:
        return {"estado": "apagado", "motivo": "La hoja de seguimiento no está configurada."}
    faltan, escritas = por_mandar(registro), 0
    for hoja in TITULOS:
        suyas = [f for f in faltan if f[0] == hoja]
        for i in range(0, len(suyas), LOTE):
            lote = suyas[i:i + LOTE]
            try:
                hechas = _mandar(url, clave, hoja, [f[3] for f in lote])
            except (OSError, ValueError, HTTPException):
                return {"estado": "incompleto", "escritas": escritas, "pendientes": len(faltan) - escritas,
                        "motivo": "La hoja de seguimiento no respondió. Se actualiza la próxima vez, sin entrar a ninguna cuenta."}
            buenas = [f for f in lote if f[1] in hechas]
            registro.anotar_en_la_hoja((f[0], f[1], f[2]) for f in buenas)
            escritas += len(buenas)
    return {"estado": "completado" if escritas == len(faltan) else "incompleto", "escritas": escritas, "pendientes": len(faltan) - escritas}
