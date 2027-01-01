"""Deja los movimientos de LifeMiles en la carpeta compartida: LifeMiles / mes / persona, junto a la carpeta de Adobe.

Lo hace el flujo de n8n «Finanzas · LifeMiles a Drive», gemelo del de Adobe y con su misma clave. Solo agrega: si el contenido ya está en esa carpeta,
n8n responde con el archivo que hay. El nombre de la persona sale de un archivo de este equipo, que no se versiona.
"""

import hashlib
import os
import re
from pathlib import Path

from .entrega import NOMBRE, una_salida

DESTINO = "fidelidad"  # su propia política: hoy es la misma carpeta de Adobe, por decisión de la responsable
CARPETA = Path(os.environ.get("EXPORTES_MILLAS", Path.home() / "Documents/Finanzas/Millas"))  # la misma de nucleo/exportar.py
TITULAR = Path(__file__).resolve().parents[2] / "salidas" / "real" / "carpeta-lifemiles.txt"
URL = TITULAR.with_name("lifemiles-url.txt")  # la dirección del flujo: local, no se versiona
ARCHIVO = re.compile(r"LifeMiles-(20\d\d-(?:0[1-9]|1[0-2]))-\d\d-\d{4}\.(?:csv|xlsx)")


def _titular(ruta):
    if not Path(ruta).is_file():
        return None
    lineas = [x.strip() for x in Path(ruta).read_text(encoding="utf-8").splitlines()]
    nombre = next((x for x in lineas if x and not x.startswith("#")), "")
    return nombre if NOMBRE.fullmatch(nombre) else None


def entregar(nombres, anotado, destino, carpeta=CARPETA, titular=TITULAR):
    """Sube esos archivos y dice dónde quedó cada uno. Lo que no se pudo guardar se dice y queda en la bitácora."""
    def alto(estado, motivo, tipo="necesita_persona", archivos=()):
        anotado.anotar_novedad(tipo, f"LifeMiles a Drive: {motivo}", "lifemiles", origen="entrega")
        return {"estado": estado, "motivo": motivo, "archivos": list(archivos)}

    carpeta, meses = Path(carpeta), [ARCHIVO.fullmatch(str(n)) for n in nombres]
    if not nombres or not all(meses) or not all((carpeta / n).is_file() for n in nombres):
        return alto("sin_archivos", "No están los archivos de movimientos para subir.", "falta")
    persona = _titular(titular)
    if not persona:
        return alto("sin_titular", "Falta el nombre de la carpeta de la persona, o lleva signos que no sirven.")
    motivo = destino.comprobar()
    if motivo:
        return alto("sin_drive", motivo)
    subidos = []
    for nombre, mes in zip(nombres, meses):
        huella = hashlib.sha256((carpeta / nombre).read_bytes()).hexdigest()
        # El nombre lleva la hora: lo que distingue el documento es su contenido.
        fila = anotado.preparar_salida(
            destino=DESTINO, proveedor="lifemiles", cuenta="lifemiles", periodo=mes[1], tipo="movimientos",
            referencia=f"{Path(nombre).suffix[1:]}-{huella[:12]}", clave=None, carpeta=persona, nombre=nombre, archivo=nombre, huella=huella, corrida=None)
        repetido = fila["estado"] == "confirmada"
        motivo = una_salida(anotado, fila, carpeta / nombre, destino)
        if motivo:
            return alto("incompleto", f"No quedó {nombre}. {motivo}", "falta", subidos)
        quedo = anotado.salida(fila["entrega"])
        subidos.append({"archivo": quedo["nombre"], "enlace": quedo["enlace"], "ya_estaba": repetido or quedo["resultado"] == "ya_estaba"})
    donde = f"LifeMiles / {meses[0][1]} / {persona}"
    nuevos = sum(not s["ya_estaba"] for s in subidos)
    anotado.anotar_novedad("listo", f"LifeMiles a Drive: {nuevos} archivos nuevos y {len(subidos) - nuevos} que ya estaban, en {donde}.",
                           "lifemiles", origen="entrega")
    return {"estado": "completado", "carpeta": donde, "archivos": subidos}


def entregar_guardados(nombres):
    """Con el registro, la dirección y la clave de este equipo."""
    from .correr import destino_drive, registro

    destino, motivo = destino_drive(URL)
    if not destino:
        registro().anotar_novedad("necesita_persona", f"LifeMiles a Drive: {motivo}", "lifemiles", origen="entrega")
        return {"estado": "sin_drive", "motivo": motivo, "archivos": []}
    return entregar(nombres, registro(), destino)
